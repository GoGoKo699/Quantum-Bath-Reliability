# From a purification to a memory bound

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The section numbers here follow the [author's 2018 prepublication manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Read the indicated passages as you reach the corresponding [milestones](MILESTONES.md).

## Start with one call

**M01–M05.** In §§2.1.3 and 2.2.2, follow a purification through a Stinespring isometry. In our [notation](../science/model.md), the input is the port, the reference is kept by the tester and the isometry is W. Trace out the environment to obtain the port channel Φ. Trace out the returned port instead to obtain C on the environment. For a purified input, the joint reference and returned port have the same nonzero spectrum as that environment.

For example, feed the excited state to the [qubit channel](../science/example.md). The two possible return values have probabilities one quarter and three quarters. A pure dilation must provide two orthogonal environmental directions to distinguish those outcomes. A single bath level could only leave the port pure.

## Turn dimension into a measurement

**M06–M12.** Read §3.1.1 on binary state discrimination, then §3.3.1 on retaining a reference during channel discrimination. Imagine archiving every returned port. With a pure initial bath of dimension D and a pure tester, the archive together with the tester's other registers has rank at most D. Measure the projection onto that support. The simulated experiment passes with certainty. For the ideal experiment, even the most favorable support of that size can include only the D largest eigenvalues' worth of probability.

Sections 5.1, 5.2 and 5.3.1–5.3.2 explain the entropy, classical typical strings and quantum source compression behind this spectral argument. The eigenvalue list for independent purified probes acts as a classical source distribution. Its mean surprisal locates the first-order threshold. Its variance determines the width of the transition.

## Bridge the causal gap

**M13–M20.** A source encoder can see a complete block. This device must return the current port before receiving the next input. Take the three strings 001, 010 and 100. Their counts agree, but a reversible memory has to distinguish them. In the [circuit's order](../science/circuit.md), 100 and 010 occupy the two ranks ending in zero, followed by 001. The final rank determines the last symbol, so the temporary label can be cleared without erasure. If a string first crosses the budget, the device keeps the parent rank and symbol separately.

**M21–M24.** In the textbook source model the letters can be independent. Here even the conditional variance may change after feedback. The [ten-call example](../science/example.md#feedback-can-increase-finite-overflow) shows why one cannot use the probability of a fixed schedule as an upper bound. The [Gaussian argument](../science/fluctuations.md) controls the variance specifically on paths that can cause error. Its appended fair signs are mathematical comparison variables. The physical bath never receives extra randomness.

**M25–M30.** For exponentially small error, a central quantile no longer measures the relevant spectral mass. The [reliability proof](../science/reliability.md) tilts an attainable spectrum until the tilted entropy equals the chosen rate. The attainable spectrum defines a legal input. The tilted one defines a type class for counting. Confusing those roles would assume that the tester can prepare an arbitrary environment state.

The [literature comparison](../references/RELATED_WORK.md) separates the textbook background from the repeated-channel results and the new arguments used here.
