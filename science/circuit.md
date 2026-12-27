# A repeated unitary for empirical entropy

Fix any environment basis in the [model](model.md). Let $`f_t`$
be the frequencies of the first $`t`$ ideal Kraus labels. For each
horizon $`n\ge1`$ and integer $`L\ge0`$ there is one repeated unitary
with a pure bath of dimension $`D`$ satisfying

```math
\log D\le L+O_r(\log(n+1)).
```

For **each** adaptive tester, its simulated and ideal final states obey

```math
\tfrac12\|\rho_{\rm sim}-\rho_{\rm id}\|_1
\le \Pr_{\rm id}\{nH(f_n)\gt L\}.
```

The ideal probability uses that same tester. The circuit needs no knowledge
of its conditional input states.

## Which histories to keep

Call a word live when $`tH(f_t)\le L`$, including the empty word at
cost zero. Concavity applied to the old frequencies and a point mass
shows that appending a symbol never decreases the cost. An ideal
trajectory exits by time $`n`$ exactly on the event in the bound.

On a live word the device applies the dilation, appending label
$`j\in\{0,\ldots,r-1\}`$ with port operator $`K_j`$. If the child
exceeds the cutoff, the device retains the entire first-exit word,
including its last symbol. It returns the dilation output on this call
and acts as the identity on every later port. A clock advances on all
branches. The labels are coherent and inaccessible to the tester.

At every depth the live words and all distinct first exits so far have
orthogonal records. To see the error consequence, purify the tester and
expand the joint state in these records. Each live component evolves
by the same port operators and tester operations as its ideal counterpart.
Tracing the bath therefore gives a common positive contribution $`S`$
from all final live words. In the ideal expansion we may group every
rejected continuation by its first exit. Subsequent operations preserve
the total trace of each such group in either experiment. Thus

```math
\rho_{\rm sim}=S+B,\qquad \rho_{\rm id}=S+A,\qquad
A,B\ge0,\qquad \mathrm{Tr}\,A=\mathrm{Tr}\,B=\Pr_{\rm id}\{nH(f_n)\gt L\}.
```

The triangle inequality gives the stated half trace distance directly.
Discarding any extra tester registers preserves the bound.

## Encoding and updating the records

Write $`k=(k_0,\ldots,k_{r-1})`$ for the counts of a word of length
$`t=\sum_j k_j`$. Use a zero-based rank within its type. For $`t\gt0`$ the
number of ranks is

```math
M(k)=\frac{t!}{\prod_j k_j!}\le 2^{tH(k/t)}.
```

Indeed, under independent sampling from $`k/t`$, every word of this
type has probability $`2^{-tH(k/t)}`$. Set $`M(0)=1`$ and take
$`M(k)=0`$ if any coordinate is negative. Order words first by the
last symbol, then recursively by the preceding word. In a child type
$`m`$, the interval for last symbol $`j`$ starts at

```math
B_j(m)=\sum_{i\lt j} M(m-e_i)
```

and has length $`M(m-e_j)`$. Here $`e_i`$ is the unit count vector.
The intervals partition all ranks of the child type.

The bath starts at all zeros. Its data registers are a clock $`t`$ and
$`r`$ counts of $`b=\lceil\log(n+1)\rceil`$ bits each, a rank $`u`$
of $`w=\min\{L,\lceil n\log r\rceil\}`$ bits, and a symbol $`J`$ of
$`a=\lceil\log r\rceil`$ bits. Zero-bit fields have one value. Capping
the cutoff at $`w`$ leaves all decisions unchanged.

At clock $`t`$, a live record has count sum $`t`$ and blank symbol
zero. A first exit on call $`s\le t`$ has count sum $`s-1\lt t`$,
the rank of that live parent, and the rejected symbol in $`J`$.
This distinguishes even an exit with symbol zero. The count sum and
clock encode the failure flag.

The following four stages form a fixed circuit. All tests of time are
controls on the bath clock. Stages 1 through 3 include all times
$`0\le t\lt n`$ in the gate list.

1. For each live count tuple $`k`$ of sum $`t`$, conditioned on that
   tuple and time, apply the supplied unitary on the port and $`J`$
   taking $`|\psi\rangle|0\rangle`$ to
   $`\sum_j K_j|\psi\rangle|j\rangle`$.
2. For every such $`k`$ and symbol $`j`$ with live child
   $`m=k+e_j`$, transpose the two count strings $`k,m`$ controlled
   on time $`t`$ and $`J=j`$. At fixed time and symbol the pairs
   are disjoint because the two layers have different sums and
   $`k\mapsto k+e_j`$ is injective. A new exit keeps its old counts.
3. For each live $`m`$ of sum $`t+1`$, control on time $`t`$ and
   counts $`m`$. First add $`B_j(m)`$ to $`u`$ modulo $`2^w`$
   for each $`J=j`$ with $`m_j\gt0`$. Then XOR each $`j`$ into
   $`J`$ controlled by membership of the updated rank in interval
   $`j`$. On a valid child the addition fits and the interval recovers
   its symbol exactly, restoring the blank.
4. Increment the clock modulo $`2^b`$.

Previously exited records skip the first three stages. New exits skip
the rank operation, so even an oversized child class needs no extra rank
bits. Induction proves the record invariant and orthogonality used above.
Every gate is unitary also on unused encodings. The device has no reset,
measurement, external time signal or discarded workspace.

**Why the clock matters.** Consider computational-basis dephasing on a
qubit with $`n=3,L=0`$. The word 0 is live and 01 exits. Omitting time
while fixing every frozen record would require both
$`|1\rangle|0\rangle_{\rm live}`$ and
$`|1\rangle|01\rangle_{\rm exit}`$ to map to the latter state.
Both inputs occur, on calls two and three respectively. This violates
orthogonality. In the circuit the two output clocks differ.

## Gates, workspace and compilation

Use ideal NOT, CNOT and Toffoli gates and a fixed exact singly controlled
extension of the chosen dilation, including its environment rotation and
any padding of the symbol space. Count that supplied finite block as one
gate, or expand its supplied fixed decomposition. Its control can be
computed into one clean bit and uncomputed since the time and count
controls stay unchanged. The port is the given external wire. All extra
bits used by the circuit belong to the bath.

A NOT with $`q`$ controls costs $`O((q+1)^2)`$ elementary reversible
gates and $`O(\log(q+2))`$ reusable bits. For $`q\ge3`$ split the
controls into groups of sizes $`\lceil(q+1)/2\rceil`$ and the remainder.
Toggle a spare bit by the first conjunction, toggle the target by the
spare bit and the second conjunction, then repeat both toggles. This
restores the spare and gives the desired product control. In each
of the four recursive calls the new control count minus one is at most
$`\lceil(q-1)/2\rceil`$. One spare suffices per level. Negative controls use conjugating NOT gates.

A transposition follows a path changing one differing bit at a time,
then retraces all edges except the last. Each edge swap is one controlled
NOT with all other tuple bits fixed. A constant addition takes
$`O((w+1)^2)`$ such controlled toggles. For each set bit $`i`$ of
the constant, increment the substring starting at bit $`i`$, toggling
targets from high to low conditioned on all lower bits down to $`i`$
being one. Interval membership is the XOR of two strict comparisons
with constants. Each comparison splits into at most $`w+1`$ disjoint
prefix tests by the first differing bit, including the trivial endpoints.
These operations never copy the rank. The clock uses the same increment.

There are at most $`(n+1)^r`$ count tuples, each determining its time
or parent time. At fixed $`r`$ each needs $`O_r((n+1)^2)`$ controlled
toggles with $`O_r(n+1)`$ controls. Thus a conservative gate count per
call is $`O_r((n+1)^{r+4})`$, multiplied by $`n`$ for the full run.
Total bath width is

```math
w+(r+1)b+a+O_r(\log(n+1)).
```

A classical compiler takes $`n,L,r`$ and the supplied controlled block.
It enumerates tuples in each stage, skipping sums above the horizon.
Compute $`\lceil n\log r\rceil`$ as the bit length of $`r^n-1`$
using zero bits for zero. The live test is the exact integer inequality
(with $`0^0=1`$)

```math
t^t\le 2^w\prod_j k_j^{k_j}.
```

Powers, factorials and exact divisions for a tuple need only
$`O_r(n\log(n+1))`$-bit integers and $`O_r(n+1)`$ schoolbook
arithmetic operations. Generating the gate list with binary wire indices
and even linear bookkeeping per emitted gate fits
$`O_r((n+1)^{r+6}+\log(L+2))`$ bit operations for a fixed block.
All constants enter as gates. There is no lookup over words or quantum
random-access memory.

The bounds exclude optimizing the basis, choosing the cutoff and
synthesizing arbitrary real matrix entries. For a supplied approximate
dilation within operator norm $`\eta`$ on blank-symbol inputs, the
disjoint controls give one-step vector error at most $`\eta`$ on ideal
reachable states. Telescoping over purified tester operations adds at
most $`n\eta`$ to the half trace distance. Alternatively, approximating
each of $`g`$ gates per call within operator norm $`\xi`$ costs at most
$`ng\xi`$. A vanishing added error suffices for the Gaussian limit.
For a target exponent $`E\gt0`$, an added error at most $`2^{-nE}`$
suffices. These are accuracy requirements for the implementation,
with no search or synthesis complexity assumed.
