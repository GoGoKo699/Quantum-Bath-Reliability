# One device, many calls

Imagine a noise source that takes a qubit, returns it, then accepts another. An experimenter can keep the first output, entangle it with the next input and finally test the whole record. Matching every single-call marginal can fail this test. For instance, apply either identity or a phase flip according to one fair coin shared across all calls. On plus-state probes, measurements in the X basis always agree. Independent fair flips give agreement on all $`n`$ calls with probability $`2^{1-n}`$.

## The experiment

Fix a known channel $`\Phi`$ on a finite-dimensional port of dimension $`d`$. The ideal experiment applies it independently on each call. A simulator for horizon $`n`$ begins with one **pure** bath independent of the tester. It repeats a fixed unitary on port and bath, giving the port back immediately after each call. The unitary and initial state may depend on the channel, horizon and budget. Count every clock, flag, work register and parked record. There are no intermediate discards, resets, external randomness, fresh ancillas or outside controls. There is no requirement to restore the bath.

The tester may use arbitrary finite quantum memory, references, intermediate channels and feedback. A final half trace distance compares its entire accessible states. Define

```math
\delta_n(D)=\inf_{\dim B\le D,\ U,\ |b\rangle}
\ \sup_{\mathcal T}\ \tfrac12
\|\rho_{\mathcal T}^{\rm sim}-\rho_{\mathcal T}^{\rm id}\|_1.
```

Write $`D_n(\varepsilon)`$ for the smallest integer budget with error at most $`\varepsilon`$. The infimum is attained by compactness for each dimension and lower semicontinuity of a supremum of continuous functions. Purifying a tester and keeping its discarded registers can only increase its distinguishing power. We impose no energy, locality or gate-speed constraint. All logarithms are base two.

## The environment and its labels

Take a minimal Stinespring isometry $`W`$ with environment dimension $`r`$, the Kraus rank. In any orthonormal environment basis,

```math
W|\psi\rangle=\sum_{j=0}^{r-1}K_j|\psi\rangle|j\rangle,
\qquad C(\rho)=\mathrm{Tr}_{\rm port}(W\rho W^\dagger).
```

Here $`C`$ is complementary to $`\Phi`$. Changing the basis rotates the Kraus operators while preserving the channel and all complementary spectra. Minimality makes $`C(I/d)`$ positive definite since it is a scaled Gram matrix of linearly independent operators.

In the ideal process, imagine reading each fresh environment in this basis. Those environments never interact again. Conditional on the earlier labels, the current port has some density matrix $`\rho_i`$, possibly obtained by tracing a much larger entangled state. Thus

```math
\Pr(J_i=j\mid J_1,\ldots,J_{i-1})
=\langle j|C(\rho_i)|j\rangle .
```

Only positive-probability histories matter. These hypothetical readings leave all tester statistics unchanged when averaged. The [circuit](circuit.md) works coherently, and the tester has no access to the labels.

## The entropy supporting inequality

Let $`\sigma_*`$ maximize von Neumann entropy $`S`$ on the compact convex image of $`C`$. Strict concavity gives a unique maximizing *output*. It has full rank. Indeed, mixing in a small weight $`t`$ of $`C(I/d)`$ would raise each zero eigenvalue to at least a positive constant times $`t`$, while all eigenvalues change by at most $`O(t)`$. The entropy gain of order $`t\log(1/t)`$ dominates any loss on the original positive spectrum.

Write $`p`$ for its spectrum, $`h=S(\sigma_*)=H(p)`$ for its entropy and $`V`$ for the variance under $`p`$ of $`-\log p_j`$. Here $`H`$ denotes Shannon entropy. Differentiating entropy toward any feasible output gives the [supporting inequality](../references/RELATED_WORK.md)

```math
-\mathrm{Tr}\big(C(\rho)\log \sigma_*\big)\le h.
```

In its eigenbasis the conditional mean of label surprisal is at most $`h`$ after **any** history. Conditional variances can still differ. The [qubit example](example.md) shows why this distinction matters. For distributions we write $`D(f\Vert p)=\sum_{j:f_j\gt0} f_j\log(f_j/p_j)`$ for relative entropy.

## The rank test

Supply an independent purification of the same input $`\rho`$ on every call. Keep each reference and archive the returned systems coherently, without measuring or discarding anything. The complete real joint state with the bath stays pure, so the tester's final state has rank at most $`D`$. The ideal tester state has the same positive eigenvalues as $`C(\rho)^{\otimes n}`$ by Schmidt decomposition.

A test for the support of the real state succeeds there with certainty. In the ideal state its probability is bounded by the sum of the largest $`D`$ eigenvalues, since in the eigenbasis the diagonal of a rank-$`D`$ projection lies in $`[0,1]`$ and sums to $`D`$. With zero padding and decreasing eigenvalues this yields

```math
\delta_n(D)\ge 1-\sum_{i=1}^D
\lambda_i^\downarrow\big(C(\rho)^{\otimes n}\big).
```

The support measurement may depend on the simulator, as allowed by the order of optimization. The input may be fixed in advance. Choosing it by [entropy](fluctuations.md) or by [Rényi order](reliability.md) gives two distinct sharp bounds. A mixed bath could have an additional purifying system and would invalidate this rank count.
