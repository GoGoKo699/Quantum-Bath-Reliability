# Finite checks

Run [check.py](check.py) from the repository root with Python 3.10 or newer,
NumPy and SciPy. The recorded run used Python 3.12.16, NumPy 2.3.5 and
SciPy 1.17.0. The checks are deterministic and remain active under Python
optimization.

```sh
python3 verification/check.py
```

Expected output, up to rounding in the last digit

```text
ranks and inverses passed for 9840 nonempty words
five calls, L=3   half distance 0.07322129   first exit 0.49209595
ten calls, L=13   fixed 1683/2048   feedback 27297/32768
R=1.56   optimized     s 1.382693   exponent 0.04269579
R=1.56   fixed input   s 1.406504   exponent 0.04320026
raw cutoff   n=1000000   distance lower bound 0.13810034   limit 0.15319420
```

## Encoding and repeated service

For each ternary word through length eight, an independent enumeration
orders the reversed strings lexicographically within their type. It checks
the [circuit's](../science/circuit.md) interval rank, inverse, width and
integer entropy cutoff. The test also decrements the smallest accepting
budget to check first exits whenever the parent stays live.

The five-call experiment uses the [three Kraus operators](../science/example.md)
in label order 0, 1, 2 and a budget of three bits. The program verifies a
permutation of all 131,072 clock, count, rank and symbol encodings, including
the unused ones. It checks a unitary extension of the dilation and applies
the same controlled dilation and permutation five times, tracing the bath
only at the end. These are logical register operations. The check covers
neither elementary gate synthesis nor asymptotic resource estimates.

The tester starts the port, memory and reference in
$`(|000\rangle+|111\rangle)/\sqrt 2`$. Before each later call it uses the
previous output to control a Hadamard on memory, uses memory to control
a bit flip on the port, then applies the phase gate
$`\mathrm{diag}(1,i)`$ to the port. The reference stays untouched.
An independent density-matrix recursion keeps whole label strings and
uses real-valued entropy. It runs both ideal service and identity service
after first exit. The latter must match the coherent simulation, including
off-diagonal entries.

### Hand calculation for the test

In the ideal recursion each post-call branch has definite port and memory
bits. After call one the pairs 00, 01, 11 have weights 1/2, 1/8, 3/8.
The following table gives the next pair and conditional probability for
each label. A dash means probability zero.

| Current pair | Label 0 | Label 1 | Label 2 |
| --- | --- | --- | --- |
| 00 | 00 with 1 | — | — |
| 01 | — | 01 with 1/4 | 11 with 3/4 |
| 10 or 11 | 01 with 1/2 | 00 with 1/8 | 10 with 3/8 |

At call three the only exits of positive weight are 120, 201 and 210,
each of weight 3/64. At lengths four and five only constant words
survive. Their combined weight at length $`t`$ is

```math
\tfrac12+\tfrac18(\tfrac14)^{t-1}+(\tfrac38)^t.
```

Thus the first-exit masses at calls three through five are
$`9/64,1383/4096,453/32768`$. Their sum is $`16125/32768`$.
The script checks both output reference marginals, the ideal diagonal,
the common accepted state and positivity and trace of each residual.
Half the sum of singular values of the output difference must be bounded
by the total exit probability.

## Feedback and reliability

The ten-call check enumerates all basis schedules up to order and all
outcomes of the [feedback rule](../science/example.md) with rational
weights. This compares overflow probabilities only.

At rate 1.56 the script solves the [tilted entropy equation](../science/reliability.md)
by a scalar root search. It checks the dual value against relative entropy
and checks the supporting moment on both basis inputs. Holding the
entropy-maximizing input fixed gives the second, larger source exponent.

For the [raw surprisal example](../science/example.md), a binomial tail
gives the chance of crossing the Gaussian budget by call 999,969 under
all-one inputs. Subtracting the ideal chance of 31 final ones gives the
reported lower bound. The last column is the limit of this lower bound.
The empirical entropy cost on these inputs is at most one bit per call.

Matrix checks use absolute tolerance $`2\times10^{-12}`$. The exponent,
tail and limiting-value comparisons allow $`10^{-9}`$. The finite tests
cover this channel and the specified tester. The uniform conclusions
require the analytical proofs.
