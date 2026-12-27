# Where the memory laws come from

[Proofs](../science/README.md) · [Bibliographic data](references.bib)

## Repeated service

[Rybár and Ziman](https://arxiv.org/abs/0808.3851) study repeated use of a unitary memory device with a prescribed channel on each individual input. Their random-unitary construction helps explain why checking one output at a time can be misleading. The [shared-coin experiment](../science/model.md) tests a joint output.

The closest comparison is [Seth Douglas, *Bath dimension and initial entropy for closed repeated use of a quantum channel*](https://finite.works/papers/closed-memory-v1.1.1.pdf), especially Definitions 1.1–1.3, Theorem 2.1, Section 6 and Lemma A.1. We adopt the repeated-unitary setup, complete adaptive error and accounting of all internal memory. Douglas gives the first-order region for dimension and initial entropy under vanishing error. The zero-initial-entropy-rate boundary has dimension rate equal to maximum entropy exchange. Zero entropy rate permits sublinear initial entropy. A flat initializer of subexponential rank can be purified in the device at sublinear extra log dimension. This gives no control at the square-root scale.

The entropy supporting plane, hypothetical readings of spent environments and the conditional mean bound are already used in Lemma A.1. Its concentration estimate controls a positive rate slack. A central-limit approximation based on the maximizing spectrum alone would require more information about the conditional variances. The [qubit example](../science/example.md) demonstrates the failure of a particular raw-cost implementation at that scale.

Here the initial bath is strictly pure. The [online encoding](../science/circuit.md) converts an empirical entropy tail directly into a bound on final trace distance. The [fixed-error proof](../science/fluctuations.md) localizes variance on overflow paths and supplies a Gaussian comparison without conditioning a martingale on its future. The [reliability proof](../science/reliability.md) rotates the environment using an optimizer that depends on the requested rate. The results leave open the corresponding general mixed-initializer problem.

## Source coding and implementation

- [Hayashi, Theorem 2, equations (2)–(4)](https://arxiv.org/pdf/quant-ph/0202002) gives the fixed-source error exponent in terms of Rényi entropies and relative entropy of atypical types. Once the rate-dependent input is selected, the same spectral calculation appears in the lower bound here. The upper bound has to hold for every adaptive input with one causal device.
- [Datta and Leditzky, Section 5.1, Theorem 5.8](https://arxiv.org/pdf/1403.2543) obtain the second order for visible fixed-length quantum source coding and bounds for blind coding. Our purified product test reduces to a classical spectral tail. The error of a complete sequence of channel calls has a different operational definition from the fidelity criteria for compression.
- [Cleve and DiVincenzo](https://arxiv.org/abs/quant-ph/9603009) develop reversible circuits for Schumacher compression. [Blume-Kohout, Croke and Gottesman](https://arxiv.org/abs/0910.5952) develop streaming reversible concentration of entanglement. We use the established idea of indexing words within count classes. Here an unknown next input must receive its output immediately. One reversible update must cover live records, the call on which a record first exceeds its budget and every subsequent call.
- [Watrous](https://cs.uwaterloo.ca/~watrous/TQI/) provides the channel representations, purifications, discrimination formulas and entropy background used throughout. See the [reading bridge](../learning/BRIDGE.md). The probability arguments also use the classical central limit theorem, the continuity theorem for characteristic functions, Pinsker's inequality and Stirling's formula. The specific martingale comparison is proved directly.

## Different resources

[Li and Yao](https://arxiv.org/abs/2112.04475) study channel simulation with shared entanglement, classical communication and channel purified distance. The rate here counts a device's internal Hilbert space and there is no external assistant.

[Autonomous Markovian Noise](https://github.com/GoGoKo699/Autonomous-Markovian-Noise/blob/3d743d7a740fff773b9b95a4bbc4f3a2afcc3785/science/memory_bound.md) uses a probe archive and rank obstruction for a closed dephasing bath. That argument allows a mixed bath and the probe intervals shrink with the contact budget. We use the same rank principle for a pure bath, a fixed channel at every call and input spectra selected by the desired accuracy. Our repeated circuit has no continuous Hamiltonian strength or bandwidth guarantee.

These comparisons identify the ingredients and assumptions of the proofs. They do not establish a priority claim over all formulations of channel simulation.
