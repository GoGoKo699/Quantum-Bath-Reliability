# Quantum bath reliability

**How much memory does a closed device need to supply fresh quantum noise, call after call?** An experimenter can retain every output, entangle future inputs with past ones and adapt the experiment. For a fixed channel and a pure initial bath, independent probes with reference systems already force the optimal memory cost through the square-root term. They also determine the exact error exponent above the entropy rate. The probe for that second task can depend on the memory budget.

[Results and proofs](science/README.md) · [Qubit example](science/example.md) · [Learning map](learning/MILESTONES.md) · [Finite checks](verification/README.md)

## [Biased phase histories in a thermal bath](science/biased-histories.md)

At half-entropy energy resolution, the optimal adaptive simulation error for biased phase flips equals the largest one-sided gap between the bath and history information distributions, up to vanishing error. The [joint analysis](science/biased-histories.md) connects this model with [Thermal-Dephasing-Resolution](https://github.com/GoGoKo699/Thermal-Dephasing-Resolution).

## Two ways to size the bath

The device applies one repeated unitary, returns the port after every call and never resets or discards anything. Count the entire bath in qubits, including the clock and temporary work. The error is the worst final half trace distance over all adaptive testers.

For a channel with minimal complementary channel $`C`$, let $`p`$ be the spectrum of the highest-entropy output of $`C`$. Write $`h=H(p)`$, $`V`$ for the variance of $`-\log_2 p_j`$ under $`p`$ and $`G`$ for the standard normal distribution function.

**Fixed error.** For $`n`$ calls and fixed $`0\lt\varepsilon\lt1`$, the [minimum bath dimension](science/fluctuations.md) satisfies

```math
\log_2 D_n(\varepsilon)
=nh+\sqrt{nV}\,G^{-1}(1-\varepsilon)+o(\sqrt n).
```

**Exponentially small error.** For $`h\lt R\lt\log_2 r`$, where $`r`$ is the Kraus rank, the [optimal error](science/reliability.md) with dimension at most $`\lfloor 2^{nR}\rfloor`$ is $`2^{-nE(R)+o(n)}`$, with

```math
E(R)=\sup_{s\gt0}s\left[R-\max_\rho H_{1/(1+s)}(C(\rho))\right].
```

Here the entropy inside the maximum is Rényi entropy in bits. If $`V=0`$ the fixed-error remainder is bounded and the interval for the second formula is empty.

## Why the way we count events matters

In the [three-record qubit example](science/example.md), adding fixed costs for individual noise events can give at least **15.3%** limiting error at a nominal **10%** target. A different input changes the fluctuations without changing the mean. The [reversible circuit](science/circuit.md) instead counts how many histories share the observed frequencies and stores the history's position among them. This leaves enough space for the troublesome input.

The circuit uses a polynomial number of ideal gates at fixed Kraus rank, given the selected controlled dilation. Its memory bound includes all auxiliary registers. Selecting the optimal basis and synthesizing real rotations are separate costs. The results concern discrete calls of a known fixed channel with a pure bath. [Related work](references/RELATED_WORK.md) explains the leading-rate result, the distinction from mixed baths and the connection to source coding.

## Reproduce the checks

Run the following from the repository root with Python, NumPy and SciPy.

```sh
python3 verification/check.py
```

The [verification guide](verification/README.md) gives versions, expected output and finite coverage. The [source bridge](learning/BRIDGE.md) introduces the argument through a textbook. The [reading guide](llms.txt) maps specific questions to the proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
