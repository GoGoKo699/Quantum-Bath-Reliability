# The fixed-error memory cost

In the [closed-bath model](model.md), let $`p`$ be the spectrum of the
maximum-entropy output $`\sigma_*`$ of the complement $`C`$. Write
$`h=H(p)`$, $`V=\sum_j p_j(-\log p_j-h)^2`$, and let $`G`$ be the
standard normal distribution function. Logs are base two.

**Theorem.** For a fixed channel and fixed $`0\lt\varepsilon\lt1`$,

```math
\log D_n(\varepsilon)
=nh+\sqrt{nV}\,G^{-1}(1-\varepsilon)+o(\sqrt n).
```

For $`V=0`$ the remainder is bounded. For $`V\gt0`$ we prove the
following error limit for every fixed real $`z`$ and integer sequence
$`d_n`$ satisfying $`\log d_n=nh+z\sqrt{nV}+o(\sqrt n)`$.

```math
\lim_{n\to\infty}\delta_n(d_n)=1-G(z).
```

The key is to estimate the variance **on histories that overflow**.
For some channels a tester can change the conditional variance while
keeping the mean at its maximum. Empirical entropy constrains both on
the histories relevant to the error.

## A product test gives the lower bound

Purify an input attaining $`\sigma_*`$ independently on every call and
archive all references and outputs. By the [rank bound](model.md), a
bath of dimension at most $`d_n`$ can capture at most the sum of the
largest $`d_n`$ probabilities in $`p^{\otimes n}`$. For any $`b\gt0`$
the error is therefore at least

```math
\Pr\!\left\{\sum_{i=1}^n -\log p_{J_i}
  \gt \log d_n+b\right\}-2^{-b},
\qquad J_i\ \text{independent with law }p.
```

Indeed, each probability in this tail is at most $`2^{-b}/d_n`$.
For $`V\gt0`$, take $`b=n^{1/4}`$ and use the ordinary central limit
theorem. This gives the desired lower limit.

If $`V=0`$, full support implies $`p_j=1/r`$. The same test requires
$`D_n(\varepsilon)\ge(1-\varepsilon)r^n`$. For exact simulation, initialize
a tape of $`n`$ pure $`r`$-level cells. Apply a unitary extension of the
channel dilation to the port and first cell, then rotate the tape one
place so the used cell goes to the back. Repeating this single unitary
exposes a fresh cell on every call. Hence $`D_n(\varepsilon)\le r^n`$,
including $`r=1`$.

## What overflow forces

Assume $`V\gt0`$. Use the [history circuit](circuit.md) in an eigenbasis
of $`\sigma_*`$. Choose the integer cutoff
$`L=\lfloor\log d_n-c_r\log(n+1)\rfloor`$ with $`c_r`$ large enough
to cover the circuit overhead. This is positive for large $`n`$. For
any adaptive tester the error is bounded by the probability of
$`F=\{nH(f)\gt L\}`$, where $`f=f_n`$ is the empirical distribution
of the full ideal label sequence.

Write $`\mathbb E_{i-1}`$ for expectation given the preceding labels.
By the [entropy supporting inequality](model.md), the variables
$`X_i=-\log p_{J_i}`$ have $`\mu_i=\mathbb E_{i-1}X_i\le h`$.
Define the centered sum $`M=\sum_i(X_i-\mu_i)`$ and the nonnegative
deficit $`A=\sum_i(h-\mu_i)`$. The identity

```math
nH(f)=nh+M-A-nD(f\Vert p)
```

follows by subtracting relative entropy from cross entropy. Also put
$`Y_i=(X_i-h)^2`$ and $`B=\sum_i(Y_i-\mathbb E_{i-1}Y_i)`$.
Both $`M`$ and $`B`$ are sums of bounded martingale differences.
Their second moments are $`O(n)`$ by orthogonality. Thus outside a
set of probability $`O(n^{-1/3})`$ both absolute values are at most
$`n^{2/3}`$, uniformly over testers.

On the remaining histories in $`F`$, the identity and the cutoff give
$`A+nD(f\Vert p)=O(n^{2/3})`$. Pinsker's inequality then gives
$`\|f-p\|_1=O(n^{-1/6})`$. The predictable variance of $`M`$ satisfies

```math
\begin{aligned}
Q&=\sum_i\mathbb E_{i-1}(X_i-\mu_i)^2\\
 &=n\sum_j f_j(-\log p_j-h)^2-B-\sum_i(h-\mu_i)^2\\
 &=nV+O(n^{5/6}).
\end{aligned}
```

Here the last sum is $`O(A)`$ because the deficits are bounded and
nonnegative. Consequently, for a fixed sufficiently large $`K`$,

```math
\Pr\{F,\ |Q-nV|\gt K n^{5/6}\}=o(1).
```

## A Gaussian comparison without conditioning on overflow

Keep the differences of $`M`$ up to, but excluding, the first one
whose conditional variance would raise the running total above $`nV`$.
After that, use zeros through time $`n`$. This rule is predictable.
Call the retained variance $`Q'\le nV`$. Append $`\lceil nV\rceil`$
independent fair signs multiplied by predictable weights in $`[0,1]`$
whose squares sum to $`nV-Q'`$. Use unit weights, then the square
root of the fractional part, then zeros. The resulting martingale sum
$`T`$ has deterministic total predictable variance $`nV`$.

For clarity, normalize its differences by $`\sqrt{nV}`$ and denote
them by $`U_k`$, with conditional variances $`v_k`$. There are
$`O(n)`$ slots, $`|U_k|=O(n^{-1/2})`$ and $`\sum_k v_k=1`$. For fixed
real $`t`$, Taylor expansion gives

```math
\mathbb E_{k-1}\exp(itU_k+t^2v_k/2)=1+O_t(n^{-3/2}).
```

Successive partial products of these exponentials have modulus at
most $`e^{t^2/2}`$. Telescoping their expectations thus gives
$`\mathbb E\exp(itT/\sqrt{nV})=e^{-t^2/2}+O_t(n^{-1/2})`$.
The normal limit holds for every sequence of testers, hence uniformly
at any fixed threshold by continuity of $`G`$.

It remains to compare $`M`$ to $`T`$ on
$`W=\{|Q-nV|\le K n^{5/6}\}`$. The removed sum and the appended sum
are martingales with total predictable variances $`Q-Q'`$ and
$`nV-Q'`$, respectively. If a crossing occurred, $`nV-Q'`$ is smaller
than one bounded variance increment. Otherwise $`Q'=Q`$. Thus on
$`W`$ both variances are at most $`K n^{5/6}+O(1)`$.
Stop each of these two sums separately before its variance exceeds
that deterministic bound. Each stopped sum agrees with its original
on $`W`$ and has unconditional second moment $`O(n^{5/6})`$. For
every fixed $`\eta\gt0`$ this proves

```math
\Pr\{W,\ |M-T|\gt\eta\sqrt{nV}\}=o(1).
```

Overflow implies $`M\gt L-nh`$. Combining the last comparison with
$`\Pr(F\setminus W)=o(1)`$ bounds the upper limit of the worst
overflow probability by $`1-G(z-\eta)`$. Let $`\eta\downarrow0`$ to
obtain the error limit. Finally, taking dimensions at fixed quantiles
just above and below $`G^{-1}(1-\varepsilon)`$ and using monotonicity
in dimension proves the theorem.

The [reliability law](reliability.md) treats rates a fixed distance
above $`h`$. See [related work](../references/RELATED_WORK.md) for
the supporting inequality and the source-coding comparison.
