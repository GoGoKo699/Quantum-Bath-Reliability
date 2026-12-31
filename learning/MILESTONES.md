# How a finite bath imitates fresh noise

The first twelve questions build the language for comparing an experiment with its simulation. The remaining eighteen follow the construction and the two accuracy regimes. More space goes to the second phase because the same reversible circuit needs two different probability arguments.

Section numbers refer to [Watrous and the reading bridge](BRIDGE.md). The middle column of each table names the earlier steps needed and the inference they support.

## Background and preliminaries

| Question | Understanding target and dependencies | Read |
|---|---|---|
| M01 · What leaves the device? | Separate the returned port, the inaccessible bath and the tester's retained memory. | §2.1 · [Experiment](../science/model.md#the-experiment) |
| M02 · What does discarding the bath do? | From M01, obtain a mixed accessible state by tracing one side of a pure state. | §2.1.3 · [Rank test](../science/model.md#the-rank-test) |
| M03 · Why keep a reference? | From M02, use a pure state on a larger space to supply a mixed input and preserve its correlations. | §2.1.3 · [Rank test](../science/model.md#the-rank-test) |
| M04 · How can a unitary make noise? | From M02, expand an isometry in an environment basis to identify the port operators and the complementary output. | §2.2.2 · [Labels](../science/model.md#the-environment-and-its-labels) |
| M05 · Which label choices are physical? | From M04, change the environment basis while keeping the observable channel fixed. Identify the role of minimal rank. | §2.2.2 · [Labels](../science/model.md#the-environment-and-its-labels) |
| M06 · What does error measure? | From M03, translate a difference of event probabilities into a lower bound on trace distance. | §3.1.1 · [Experiment](../science/model.md#the-experiment) |
| M07 · Why examine a whole sequence? | From M06, distinguish a single shared random flip from fresh independent flips by keeping all outcomes. | §3.3.1 · [Shared coin](../science/model.md) |
| M08 · What is a type? | From M04, group label strings by their frequencies and relate the size of each class to its entropy. | §§5.1, 5.3.1 · [Encoding](../science/circuit.md#encoding-and-updating-the-records) |
| M09 · Where is the spectral uncertainty? | From M02 and M04, take the eigenvalues of the complement and interpret entropy as mean surprisal. | §5.2 · [Entropy](../science/model.md#the-entropy-supporting-inequality) |
| M10 · How much probability fits? | From M03, M06 and M09, bound what a rank-limited state can cover using the largest eigenvalues. | §5.3.2 · [Rank test](../science/model.md#the-rank-test) |
| M11 · How do the two scales differ? | From M08–M10, distinguish a central quantile near mean cost from a rare class at a fixed excess rate. | §5.3 · [Results](../science/README.md) |
| M12 · What would certify an optimum? | Combine M05–M11. A universal device must meet the budget for every tester. A single legal tester can force the reverse inequality. | [Model](../science/model.md) · [Bridge](BRIDGE.md) |

## Narrative and innovation

| Question | Understanding target and dependencies | Read |
|---|---|---|
| M13 · How can a label be used without being read? | From M04 and M12, condition on hypothetical records and identify the possible next-label laws despite feedback. | [Labels](../science/model.md#the-environment-and-its-labels) |
| M14 · Which mean survives adaptation? | From M09 and M13, differentiate entropy toward every attainable output to bound the conditional mean. | [Supporting plane](../science/model.md#the-entropy-supporting-inequality) |
| M15 · Why does the obvious cutoff fail? | From M06 and M14, compare two inputs with equal mean and different variance. Use the final outputs to expose overflow. | [Qubit test](../science/example.md#turning-overflow-into-an-observable-error) |
| M16 · Can the device decide online? | From M08 and M15, use concavity to show that empirical entropy times length never decreases. | [Live histories](../science/circuit.md#which-histories-to-keep) |
| M17 · Where is the order information? | From M08 and M16, partition a type by its last symbol and recover that symbol from its rank interval. | [Encoding](../science/circuit.md#encoding-and-updating-the-records) |
| M18 · What happens at first exit? | From M13 and M17, retain the parent and rejected symbol. Use the clock to distinguish exits from live records. | [Registers](../science/circuit.md#encoding-and-updating-the-records) |
| M19 · How does one unitary serve every step? | From M17–M18, follow the controlled swaps, translations and symbol clearing. Count all auxiliary bits and compilation work. | [Costs](../science/circuit.md#gates-workspace-and-compilation) |
| M20 · Why is the probability bound linear? | From M06 and M18, trace orthogonal records, cancel the shared accepted state and bound two positive residuals. | [Error](../science/circuit.md#which-histories-to-keep) |
| M21 · Which fluctuations are dangerous? | From M14, M16 and M20, split the entropy cost into a centered sum and two nonnegative penalties. | [Overflow](../science/fluctuations.md#what-overflow-forces) |
| M22 · When is variance pinned down? | From M21, bound the frequency deviation and mean deficit on overflow, then recover the predictable variance there. | [Variance](../science/fluctuations.md#what-overflow-forces) |
| M23 · Why stop and add random signs? | From M22, construct a comparison sum with deterministic variance while controlling its discrepancy on the relevant event. | [Gaussian comparison](../science/fluctuations.md#a-gaussian-comparison-without-conditioning-on-overflow) |
| M24 · How does the quantile become optimal? | From M10 and M23, match the product spectral tail to the circuit's error and handle the flat spectrum separately. | [Fixed error](../science/fluctuations.md) |
| M25 · What changes at a fixed excess rate? | From M11 and M14, select a fractional-power optimizer and use its eigenbasis for conditional exponential moments. | [Moment bound](../science/reliability.md#a-conditional-moment-bound) |
| M26 · Why tilt the probabilities? | From M16 and M25, charge a cross entropy that dominates the empirical cost and iterate the conditional bound. | [Moment bound](../science/reliability.md#a-conditional-moment-bound) |
| M27 · Who supplies the hardest probe? | From M25–M26, differentiate the optimized exponent and identify a tilted spectrum of entropy equal to the rate. | [Product test](../science/reliability.md#choosing-the-product-test) |
| M28 · Why perturb the tilted type? | From M08, M10 and M27, enforce strict excess entropy so that a rank-limited projection misses nearly the entire class. | [Missing weight](../science/reliability.md#spectral-weight-outside-the-available-dimension) |
| M29 · How far can the equivalence be pushed? | From M15, M24 and M28, distinguish finite overflow from optimal error, and a fixed Shannon probe from a rate-dependent one. | [Feedback](../science/example.md#feedback-can-increase-finite-overflow) · [Checks](../verification/README.md) |
| M30 · What bath should be built? | Combine M19, M24 and M27–M29. Given a target, choose its basis and budget, account for precision, and state where a mixed bath or varying channel changes the problem. | [Synthesis](../science/README.md) · [Inverse law](../science/reliability.md#sizing-a-bath-for-a-specified-exponent) |

[Return to the project](../README.md)

## Applying the final milestone to [biased phase histories in a thermal bath](../science/biased-histories.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) (Cambridge, 2018) for entropy, relative entropy and the cost of compressing a distribution. Split the history at the midpoint. Track the two independent label lists in incompatible bath bases without delaying any returned qubit. Compare your calculation with the [finite check](../verification/check_biased_histories.py).
