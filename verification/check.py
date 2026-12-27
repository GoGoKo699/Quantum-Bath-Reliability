"""Finite checks for the three-symbol channel. Run from the repository root."""

from fractions import Fraction
from itertools import product
from math import factorial, floor, isqrt, log2, prod, sqrt
from statistics import NormalDist
from typing import NamedTuple

import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom

P = 0.25
SYMBOLS = range(3)
KRAUS = (
    np.array([[1, 0], [0, 0]]),
    np.array([[0, sqrt(P)], [0, 0]]),
    np.array([[0, 0], [0, sqrt(1 - P)]]),
)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def close(actual, expected, tolerance=2e-12):
    np.testing.assert_allclose(actual, expected, atol=tolerance, rtol=0, equal_nan=False)


class Record(NamedTuple):
    counts: tuple
    rank: int
    failed: bool = False
    symbol: int = 0


ROOT = Record((0, 0, 0), 0)


def change(k, j, delta):
    return tuple(x + delta * (i == j) for i, x in enumerate(k))


def size(k):
    return factorial(sum(k)) // prod(factorial(x) for x in k)


def fits(k, budget):
    t = sum(k)
    return t**t <= (1 << budget) * prod(x**x for x in k)


def blocks(k):
    offset = 0
    for j, count in enumerate(k):
        if count:
            parent = change(k, j, -1)
            width = size(parent)
            yield j, parent, offset, width
            offset += width


def undo(record):
    k, u, failed, symbol = record
    if failed:
        return Record(k, u), symbol
    for j, parent, offset, width in blocks(k):
        if offset <= u < offset + width:
            return Record(parent, u - offset), j
    raise AssertionError("rank outside all predecessor intervals")


def append(parent, j, budget):
    check(not parent.failed, "attempted append after exit")
    k = change(parent.counts, j, 1)
    if not fits(k, budget):
        return Record(parent.counts, parent.rank, True, j)
    offset = sum(width for i, _, _, width in blocks(k) if i < j)
    child = Record(k, parent.rank + offset)
    # The recovered symbol clears the scratch label by XOR.
    check(j ^ undo(child)[1] == 0, "symbol failed to clear")
    return child


def check_ranks():
    # Enumerate in lexicographic order on *reversed* strings independently.
    previous = {(): ROOT}
    tested = 0
    for t in range(1, 9):
        current, seen = {}, {}
        for backwards in product(SYMBOLS, repeat=t):
            word = backwards[::-1]
            k = tuple(word.count(i) for i in SYMBOLS)
            parent, j = previous[word[:-1]], word[-1]
            u = seen.get(k, 0)
            seen[k] = u + 1
            cost = t * log2(t) - sum(x * log2(x) for x in k if x)
            budget = next(b for b in range(2 * t + 1) if fits(k, b))
            check(budget == next(b for b in range(2 * t + 1) if b + 1e-12 >= cost),
                  "threshold disagreement")
            child = append(parent, j, budget)
            check(u < (1 << budget), "rank width")
            check(child == Record(k, u), "rank disagreement")
            check(undo(child) == (parent, j), "append inverse")
            check(fits(parent.counts, budget), "prefix monotonicity")
            if budget and fits(parent.counts, budget - 1):
                failed = append(parent, j, budget - 1)
                check(failed.failed and undo(failed) == (parent, j), "exit inverse")
            current[word] = child
            tested += 1
        check(all(size(k) == count for k, count in seen.items()), "type size")
        previous = current
    print(f"ranks and inverses passed for {tested} nonempty words")


# Qubits in order S (port), M (tester memory), R (untouched reference).
H = np.array([[1, 1], [1, -1]]) / sqrt(2)
CONTROL_H = np.eye(4)
CONTROL_H[2:, 2:] = H
FEEDBACK = np.kron(np.diag([1, 1, 1j, 1j]) @ np.eye(4)[[0, 3, 2, 1]] @ CONTROL_H,
                   np.eye(2))
GHZ = np.zeros(8, complex)
GHZ[[0, 7]] = 1 / sqrt(2)


def direct(freeze):
    """Uncompressed density-matrix recursion on entire label strings."""
    states = {(): np.outer(GHZ, GHZ.conj())}
    for t in range(1, 6):
        new = {}
        for word, rho in states.items():
            if t > 1:
                rho = FEEDBACK @ rho @ FEEDBACK.conj().T
            counts = [word.count(j) for j in SYMBOLS]
            cost = sum(x * log2(len(word) / x) for x in counts if x)
            if freeze and cost > 3:
                new[word] = rho
                continue
            for j, k in enumerate(KRAUS):
                a = np.kron(k, np.eye(4))
                new[word + (j,)] = a @ rho @ a.conj().T
        states = new
    return sum(states.values())


def compile_step():
    """Fixed n=5, L=3. Each output slot stores the index it gathers from."""
    # Clock, three counts, rank, symbol. Include every padded basis state.
    shape = (8, 8, 8, 8, 8, 4)
    slots = np.arange(prod(shape)).reshape(shape)
    controls = []
    for k in product(range(6), repeat=3):
        t = sum(k)
        if t >= 5 or not fits(k, 3):
            continue
        controls.append((t, *k))
        for j in SYMBOLS:
            m = change(k, j, 1)
            if fits(m, 3):
                a, b = (t, *k, slice(None), j), (t, *m, slice(None), j)
                slots[a], slots[b] = slots[b].copy(), slots[a].copy()

    for m in product(range(6), repeat=3):
        t = sum(m) - 1
        if 0 <= t < 5 and fits(m, 3):
            block = slots[(t, *m)]
            for j, _, offset, width in blocks(m):
                block[:, j] = np.roll(block[:, j], offset)
            for j, _, offset, width in blocks(m):
                rows = slice(offset, offset + width)
                block[rows] = block[rows][:, np.arange(4) ^ j]

    permutation = np.roll(slots, 1, axis=0).ravel()
    check(np.array_equal(np.sort(permutation), np.arange(slots.size)), "permutation")

    # Householder extension in (symbol, port) order. Column zero already agrees.
    blank = np.vstack((*KRAUS, np.zeros((2, 2))))
    v = np.eye(8)[:, 1] - blank[:, 1]
    dilation = np.eye(8) - 2 * np.outer(v, v) / (v @ v)
    close(dilation[:, :2], blank)
    close(dilation.T @ dilation, np.eye(8))
    return shape, tuple(np.array(controls).T), dilation, permutation


def coherent():
    """Apply the same unitary five times, then trace out the entire bath."""
    shape, controls, dilation, permutation = compile_step()
    psi = np.zeros((prod(shape), 8), complex)
    psi[0] = GHZ
    for t in range(5):
        if t:
            psi = psi @ FEEDBACK.T
        # Combine the symbol and S into one index, leaving M,R untouched.
        view = psi.reshape(*shape[:-1], 8, 4)
        view[controls] = dilation @ view[controls]
        psi = view.reshape(-1, 8)[permutation]
        close(np.vdot(psi, psi), 1)
    occupied = np.flatnonzero(np.any(psi, axis=1))
    clock, a, b, c, _, symbol = np.unravel_index(occupied, shape)
    length = a + b + c
    check(np.all(clock == 5) and np.all(length <= 5), "clock or count")
    check(np.all(symbol[length == 5] == 0), "uncleared live symbol")
    rows = psi[occupied]
    accepted = rows[length == 5]
    masses = [np.linalg.norm(rows[length == t - 1])**2 for t in range(1, 6)]
    return rows.T @ rows.conj(), accepted.T @ accepted.conj(), masses


def check_test():
    close(FEEDBACK.conj().T @ FEEDBACK, np.eye(8))
    ideal = direct(False)
    simulated, common, masses = coherent()
    close(simulated, direct(True))
    close(ideal, np.diag([16384, 4443, 0, 5044, 0, 2745, 0, 4152]) / 32768)
    close(common, np.diag([16384, 0, 0, 16, 0, 243, 0, 0]) / 32768)
    close(masses, [0, 0, 9/64, 1383/4096, 453/32768])
    failure = sum(masses)
    for rho in (ideal, simulated):
        close(np.trace(rho.reshape(4, 2, 4, 2), axis1=0, axis2=2), np.eye(2) / 2)
        close(np.trace(rho - common), failure)
        check(np.linalg.eigvalsh(rho - common).min() >= -2e-12, "negative residual")
    distance = np.linalg.svd(simulated - ideal, compute_uv=False).sum() / 2
    check(0 < distance <= failure + 2e-12, "half trace distance")
    print(f"five calls, L=3   half distance {distance:.8f}   first exit {failure:.8f}")


def check_feedback():
    # Enumerate the outcomes on one-input calls. Zeros have deterministic label 0.
    def overflow(ones):
        total = Fraction(0)
        for word in product((1, 2), repeat=ones):
            if not fits((10 - ones, word.count(1), word.count(2)), 13):
                total += Fraction(3**word.count(2), 4**ones)
        return total

    fixed = [overflow(10 - a) for a in range(11)]
    check(max(fixed) == fixed[4] == Fraction(1683, 2048), "basis schedules")
    adaptive = Fraction(0)
    for first in product((1, 2), repeat=6):
        extra = 2 if len(set(first)) == 1 else 0
        for suffix in product((1, 2), repeat=extra):
            word = first + suffix
            if not fits((4 - extra, word.count(1), word.count(2)), 13):
                adaptive += Fraction(3**word.count(2), 4**len(word))
    check(adaptive == Fraction(27297, 32768) > max(fixed), "feedback overflow")
    print(f"ten calls, L=13   fixed {max(fixed)}   feedback {adaptive}")


def entropy(p):
    return -p @ np.log2(p)


BINARY = np.array([P, 1 - P])
B = 2 ** entropy(BINARY)
X = B / (1 + B)


def spectrum(y):
    return np.array([1 - y, y * P, y * (1 - P)])


def tilt(s, fixed):
    alpha = 1 / (1 + s)
    b = sum(BINARY**alpha) ** (1 / (1 - alpha))
    law = spectrum(X if fixed else b / (1 + b))
    z = sum(law**alpha)
    return law, law**alpha / z, (1 + s) * log2(z)


def check_rates():
    rate = 1.56
    for fixed, target in [(False, 0.0426957900), (True, 0.0432002641)]:
        s = brentq(lambda u: entropy(tilt(u, fixed)[1]) - rate, 0.01, 10)
        law, tilted, penalty = tilt(s, fixed)
        exponent = s * rate - penalty
        close(entropy(tilted), rate, 1e-9)
        close(tilted @ np.log2(tilted / law), exponent, 1e-9)
        close(exponent, target, 1e-9)
        if not fixed:
            moments = tilted ** (-s)
            close(moments[0], BINARY @ moments[1:])
            close(log2(moments[0]), penalty)
        name = "fixed input" if fixed else "optimized  "
        print(f"R={rate}   {name}   s {s:.6f}   exponent {exponent:.8f}")


def check_raw_cost():
    law = spectrum(X)
    costs = -np.log2(law)
    h = entropy(law)
    close([costs[0], BINARY @ costs[1:]], [h, h])
    variance = law @ (costs - h)**2
    close(variance, X * P * (1 - P) * log2((1 - P) / P)**2)
    normal = NormalDist()
    z = normal.inv_cdf(0.9)
    limit = normal.cdf(-z * sqrt(X))
    close(limit, 0.1531942006, 1e-9)
    n = 1_000_000
    m = isqrt(isqrt(n))
    t = n - m
    budget = n * h + z * sqrt(n * variance)
    threshold = floor((budget - t * costs[2]) / (costs[1] - costs[2]))
    lower = binom.sf(threshold, t, P) - (1 - P)**m
    close(lower, 0.1381003379, 1e-9)
    check(lower > 0.1 and budget > n, "counterexample separation")
    print(f"raw cutoff   n={n}   distance lower bound {lower:.8f}   limit {limit:.8f}")


if __name__ == "__main__":
    check_ranks()
    check_test()
    check_feedback()
    check_rates()
    check_raw_cost()
