# From retained noise to a memory law

A fresh environment for every call is an exact simulator. It costs one full Kraus label per call. Can a single isolated register do better, even when the experimenter feeds outputs back into the device?

The device has two obligations. It must keep enough mutually orthogonal records to make the accessible output mixed. It must also fit each new record into the space still available, before it sees the next input. These obligations lead to matching bounds at two scales.

| Question | Argument | What to look for |
|---|---|---|
| [What can a tester observe?](model.md) | Purify an input and archive the outputs. | The support of the final state has dimension at most that of the bath. |
| [Which records can coexist?](circuit.md) | Group histories by symbol counts and index their order reversibly. | The simulation error is at most the mass of first exits, even with coherent feedback. |
| [Why does the Gaussian limit survive feedback?](fluctuations.md) | Compare the centered cost to a martingale with fixed total variance. | Only paths that overflow need to have the right variance. |
| [How fast can error fall?](reliability.md) | Use a Rényi optimizer for both a conditional moment bound and a spectral test. | A single tilted distribution matches the rate to the size of a type class. |
| [Can the simpler rule really fail?](example.md) | Inspect the last outputs after the raw cost runs out. | Their measurement distinguishes two rules at the same leading memory budget. |

## Interpreting the result

Quantum feedback can radically change the sequence of noise records. The proof never replaces that sequence by independent samples. It builds a device that accommodates every tester and finds, for each claimed limit, an independent input strategy that forces it. Equality is asymptotic at the scales proved here. It does not imply a product tester is optimal at each finite horizon.

At zero error the rank test with a maximally mixed, purified input already needs the full dimension $`r^n`$, since the complementary output has full rank. The rotating tape in the [fixed-error proof](fluctuations.md) attains it. Any positive constant error can therefore change the leading cost whenever $`h\lt\log r`$. The [exponent](reliability.md) describes the interval between these costs. Below $`h`$ the product test and the law of large numbers force error to approach one.

[Prior results](../references/RELATED_WORK.md) · [Reproduction](../verification/README.md) · [Project overview](../README.md)
