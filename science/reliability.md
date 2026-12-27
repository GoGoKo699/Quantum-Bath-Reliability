# The error exponent above the entropy rate

Fix the [closed-bath model](model.md) and a rate
$`h\lt R\lt\log r`$. For $`0\lt a\lt1`$, use the Rényi entropy
$`H_a(\sigma)=\log(\mathrm{Tr}\,\sigma^a)/(1-a)`$ in bits.

**Theorem.** The optimal error at dimension
$`d_n=\lfloor 2^{nR}\rfloor`$ obeys

```math
\begin{aligned}
\lim_{n\to\infty}-\frac1n\log\delta_n(d_n)&=E(R),\\
E(R)&=\sup_{s\gt0}s\left[R-
  \max_\rho H_{1/(1+s)}(C(\rho))\right].
\end{aligned}
```

A single purified product input, chosen for the rate, certifies the
converse against every simulator. The same optimization selects an
environment basis for the construction against adaptive testers.

## A conditional moment bound

Fix $`s\gt0`$, put $`a=1/(1+s)`$ and let $`\sigma_s`$ maximize
$`\mathrm{Tr}\,\sigma^a`$ over the compact convex output set of $`C`$.
Write

```math
Z_s=\mathrm{Tr}\,\sigma_s^a,\qquad
\ell_j=\lambda_j(\sigma_s),\qquad q_j=\ell_j^a/Z_s.
```

The maximizer is unique by strict concavity. To see strictness, use
an eigenbasis of a nontrivial mixture of two states. Apply scalar
concavity first to their diagonal entries and then to each diagonal
entry as a convex combination of eigenvalues. Equality requires both
states to be diagonal in this basis with the same entries.

The maximizer also has full rank. There is a feasible state
$`\tau\ge bI`$ for some $`b\gt0`$ by minimality of the complement.
Mixing weight $`t`$ of $`\tau`$ into a singular candidate raises each
zero eigenvalue to at least $`tb`$ and retains at least a fraction
$`1-t`$ of every ordered positive eigenvalue. The gain of at least
$`(tb)^a`$ dominates the possible $`O(t)`$ loss as $`t\downarrow0`$.

For any feasible $`\sigma`$, the directional derivative at
$`\sigma_s`$ towards $`\sigma`$ is nonpositive. Differentiating the
trace gives $`\mathrm{Tr}(\sigma_s^{a-1}\sigma)\le Z_s`$. In the
eigenbasis of $`\sigma_s`$, let $`u`$ be the diagonal of $`\sigma`$.
Because $`-as=a-1`$,

```math
\sum_j u_j q_j^{-s}
 = Z_s^s \sum_j u_j\ell_j^{a-1}\le Z_s^{1+s}.
```

This applies after every ideal history of the [circuit](circuit.md),
since the next label law is such a diagonal. Iterating conditional
expectations bounds the moment of $`2^{s\sum_i(-\log q_{J_i})}`$ by
$`Z_s^{n(1+s)}`$. For empirical frequencies $`f`$,

```math
\sum_i -\log q_{J_i}=nH(f)+nD(f\Vert q)\ge nH(f).
```

Choose $`L=\lfloor\log d_n-c_r\log(n+1)\rfloor`$ to fit the circuit
in the budget, with a sufficiently large constant $`c_r`$. Applying
Markov's inequality for each tester $`\mathcal T`$ and taking the
supremum gives

```math
\delta_n(d_n)\le \sup_{\mathcal T}\Pr_{\mathcal T}\{nH(f)\gt L\}
 \le 2^{-sL} Z_s^{n(1+s)}.
```

As $`L/n\to R`$, the lower limit of the exponent is at least
$`g(s)=sR-(1+s)\log Z_s`$. Optimizing over $`s`$ gives $`E(R)`$.

## Choosing the product test

The optimum occurs at a finite positive $`s_*`$. Indeed,
$`g(s)/s\to R-h\gt0`$ as $`s\downarrow0`$. The convergence of
$`H_a`$ to von Neumann entropy is uniform on the finite-dimensional
state space, since $`x^a\log x`$ extends continuously to zero for
$`a`$ near one. As $`s\to\infty`$, $`Z_s\to r`$ by evaluating at
the full-rank $`\tau`$ and using $`Z_s\le r`$. Thus $`g(s)\to-\infty`$.

For $`s\gt0`$, compactness and uniqueness make $`\sigma_s`$ continuous
in $`s`$. To differentiate the optimized value, bound the increment
of $`Z_s`$ from below by freezing the old optimizer and from above by
freezing the new one. Both difference quotients have the same limit
by continuity of the partial derivative. Since $`a'=-a^2`$, this gives

```math
\begin{aligned}
\frac{d}{ds}\log Z_s&=-a^2\sum_j q_j\log\ell_j,\\
g'(s)&=R-\log Z_s+a\sum_j q_j\log\ell_j=R-H(q).
\end{aligned}
```

Hence at $`s_*`$ the associated vectors satisfy

```math
H(q)=R,\qquad D(q\Vert\ell)=s_*H(q)-(1+s_*)\log Z_{s_*}=E(R).
```

## Spectral weight outside the available dimension

Use independent purifications of an input attaining $`\sigma_{s_*}`$
and archive every output. The [rank bound](model.md) compares the
available dimension with the spectrum $`\ell^{\otimes n}`$.

Take a distribution $`w`$ with $`H(w)\gt R`$, and round its frequencies
to types $`w_n\to w`$ with denominator $`n`$. The corresponding type
class has size $`m_n=n!/\prod_j(nw_{n,j})!`$, so Stirling's formula
gives $`\log m_n=nH(w_n)+O_r(\log n)`$. All its eigenvalues are equal
to $`2^{-n[H(w_n)+D(w_n\Vert\ell)]}`$. A projection of rank at most
$`d_n`$ captures at most a fraction $`d_n/m_n=o(1)`$ of this class's
weight. Consequently

```math
\delta_n(d_n)\ge(m_n-d_n)\,
2^{-n[H(w_n)+D(w_n\Vert\ell)]}
```

for all sufficiently large $`n`$. This bounds the upper limit of the
exponent by $`D(w\Vert\ell)`$. Mix $`q`$ with any positive fraction
of the uniform distribution to obtain such a $`w`$, since
$`H(q)=R\lt\log r`$. Sending that fraction to zero gives $`E(R)`$ by
continuity, proving equality.

The optimizing input can differ from the one used for
[fixed error](fluctuations.md). For the connection to the exponent of
a fixed quantum source, see [related work](../references/RELATED_WORK.md).

## Sizing a bath for a specified exponent

For $`\alpha\gt0`$, the operational inverse is

```math
\lim_{n\to\infty}\frac{\log D_n(2^{-n\alpha})}{n}
=\inf_{s\gt0}\left[\max_\rho H_{1/(1+s)}(C(\rho))+\frac{\alpha}{s}\right].
```

Denote the right side by $`A`$. It lies between $`h`$ and $`\log r`$ by monotonicity of Rényi entropy and the large-$`s`$ limit above. Any interior rate strictly above $`A`$ has exponent strictly greater than $`\alpha`$ by testing a suitable $`s`$. For an interior rate below $`A`$, attainment at finite positive $`s_*`$ gives an exponent strictly below $`\alpha`$. Rates below $`h`$ fail even at fixed nontrivial error, and a tape of dimension $`r^n`$ is exact. Squeezing from the applicable sides gives the formula, including the flat case.
