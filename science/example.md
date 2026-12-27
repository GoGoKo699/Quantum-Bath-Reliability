# A qubit that exposes the wrong cutoff

A natural implementation gives every noise event a fixed cost and stops when the sum exhausts the available memory. Even if that cost has the right mean, this rule can miss the desired error. Here a nominal 10% design has worst-case error **at least 15.3% in the limit**. The [empirical entropy circuit](circuit.md) passes the same input without ever overflowing for sufficiently large horizons.

## Three possible records

Take $`b=1/4`$ and the following Kraus operators in label order.

```math
K_0=|0\rangle\langle0|,\quad
K_1=\sqrt b\,|0\rangle\langle1|,\quad
K_2=\sqrt{1-b}\,|1\rangle\langle1|.
```

They are linearly independent and their effects sum to the identity. Coherences in the input disappear from the port. For input population $`y=\langle1|\rho|1\rangle`$, the complementary output has diagonal

```math
\ell(y)=(1-y,by,(1-b)y).
```

Pinching this output in the label basis gives exactly the complement of the diagonal input with that population. Pinching is an average of diagonal unitary conjugations. Concavity therefore shows that diagonal inputs suffice both for entropy and for maximizing the trace of a fractional power.

Let $`h_{\rm b}(b)`$ denote **binary Shannon entropy** on this page. Maximizing $`h_{\rm b}(y)+yh_{\rm b}(b)`$ gives

```math
B=2^{h_{\rm b}(b)},\qquad x=\frac B{1+B},\qquad
p=\ell(x),\qquad h=\log(1+B).
```

In particular $`x\simeq0.636993`$ and $`h\simeq1.461929`$. For $`c_j=-\log p_j`$, both $`c_0`$ and $`bc_1+(1-b)c_2`$ equal $`h`$. The first basis input has zero variance. The second has variance

```math
v=b(1-b)\log^2\!\frac{1-b}{b},
\qquad V=xv\simeq0.300036.
```

The second identity follows by averaging the variances at equal means. It is $`V`$ that governs the [optimal memory law](fluctuations.md).

## Turning overflow into an observable error

Set $`z=G^{-1}(0.9)`$ and $`L_n=nh+z\sqrt{nV}`$. Consider a rule that exits when accumulated $`c_j`$ first exceeds $`L_n`$, gives the correct output on that call, then returns every further input unchanged. The rule can store all surviving histories with $`L_n+O(\log n)`$ bits. Each has product probability at least $`2^{-L_n}`$ under $`p`$, so at most $`2^{L_n}`$ survive per depth. Keeping a separate label for every first exit and clock value costs a polynomial factor in dimension.

Feed $`|1\rangle`$ every time. Let $`m=\lfloor n^{1/4}\rfloor`$ and $`t=n-m`$. Since every cost is positive, the probability of exit by $`t`$ equals

```math
\Pr\{tc_2+(c_1-c_2)N_t\gt L_n\},
\qquad N_t\sim\mathrm{Binomial}(t,b).
```

Upon such an exit, all last $`m`$ outputs are ones in the computational basis. The ideal probability of that event is $`(1-b)^m`$. Subtracting this from the exit probability lower-bounds the half trace distance. The central limit theorem and $`m=o(\sqrt n)`$ make the lower bound tend to

```math
1-G(z\sqrt x)\simeq0.1531942.
```

The lower bound is already about 0.13810 at one million calls. Any shift of $`o(\sqrt n)`$ in the cutoff preserves the limiting discrepancy. The counterexample concerns this specific stopping rule and continuation. With empirical entropy, the same input generates only labels 1 and 2, so its cost is always at most $`n`$. This leaves a linear amount of room at the proposed budget.

## Feedback can increase finite overflow

Set $`n=10`$ and $`L=13`$. Consider testers that prepare computational basis inputs. With a fixed schedule using $`a`$ zeros, the label counts have distribution $`(a,J,10-a-J)`$, where $`J`$ is binomial with parameters $`10-a`$ and $`1/4`$. Summing the probabilities with $`10H(f_{10})\gt13`$ for each of the eleven choices gives a maximum of $`1683/2048`$ at $`a=4`$.

Send six ones first and measure the outputs. If both outcomes occurred, send four zeros as before. Otherwise send two more ones and two zeros. The first six output bits identify labels 1 and 2 on these calls. The original schedule never overflowed on the all-equal branches. Now it overflows there if both extra outcomes are opposite to the first six. The resulting probability is

```math
\frac{1683}{2048}
+\frac{3^6+3^2}{4^8}
=\frac{27297}{32768}.
```

This is an ideal-history overflow probability. It need not equal the distinguishing error, especially when overflow occurs on the last call. The asymptotic theorem allows this finite feedback effect.

## The hardest input changes with the rate

For the [reliability problem](reliability.md), put $`a=1/(1+s)`$. Differentiating the strictly concave function $`(1-y)^a+y^a(b^a+(1-b)^a)`$ gives the maximizing population

```math
B_a=(b^a+(1-b)^a)^{1/(1-a)},\qquad
x_a=\frac{B_a}{1+B_a}.
```

For $`R=1.56`$, solving the tilted entropy equation gives the following rounded results. The input is independently purified on every call.

| Input used in the spectral converse | Population | Optimizing s | Exponent in bits per call |
|---|---:|---:|---:|
| Chosen for this rate | 0.653512 | 1.382693 | 0.04269579 |
| Held at the Shannon maximizer | 0.636993 | 1.406504 | 0.04320026 |

The larger value in the second row gives a weaker constraint on how fast the error can decay. The first row agrees with the simulator's guarantee. For either row the stationary point is globally optimal. At fixed spectrum the log-sum-exp perspective is convex in $`s`$, and taking a maximum over spectra preserves convexity. Subtracting this function from $`sR`$ gives a concave objective.

[Run the checks](../verification/README.md) for both rows, the binomial tail and a separate five-call experiment with coherent feedback.
