[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Local/Range.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How far can a finite set of motions reach?

**Daniel John Murray · The Bounded Observer · Mathematical research in progress**

[Guide](README.md) · [Combined theorem](../../collection/Inside-Local/ReachLaw.lean#L45) · [Sharp examples](../../collection/Inside-Local/loops.py) · [Checks](../../collection/Inside-Local/loops.txt) · [Imperfect data](Precision.md)

The usual local circuit question is how soon a message can arrive. Here we ask how many independent states the two preparations must visit for a message to arrive **at any time**. Repeating an identical local operation forever does not necessarily extend its reach.

## 1. The bound

Use a finite system, a fixed unitary pulse $W$, and a normalized reference vector $\Omega$ with $W\Omega=\Omega$. Prepare $X$ at Alice's location and $Y$ at Bob's. The two alternatives are $Y\Omega$ and $XY\Omega$. The preparations on the reference are normalized. The inputs are selectable, for example by local unitaries. Let $d$ be the separation in links. Every pulse and its inverse enlarge support by at most $n$ links. Assume reference expectations factor on the two disjoint neighbourhoods used below. A product blank suffices.

Define $r$ as the dimension of the span of $X\Omega,WX\Omega,W^2X\Omega,\ldots$ and define $s$ from $Y\Omega$ alone. These are dimensions of the two cyclic subspaces, sometimes called Krylov dimensions. For a unitary, each equals the number of **distinct eigenphases with nonzero weight in that preparation**. Indeed powers only rescale the spectral components, and polynomial interpolation on distinct phases recovers each component. The count can be far smaller than the dimension of the apparatus. It need not be the period, the number of stored bits or the number of observations already made.

**Theorem.** If any measurement confined to Bob's site can distinguish the two alternatives at any pulse, then

$$
\boxed{d\le n\left\lfloor\frac{r+s}{2}\right\rfloor.}
$$

Equivalently, for $n>0$ the preparations together need at least $2\lceil d/n\rceil$ independent directions, counting their spans separately. There is also the ordinary timing restriction $d\le kn$ for a signal at pulse $k$ when the sender changes the input by a localized unitary. The new bound is independent of $k$. It is necessary, with no general guarantee of signalling inside the bound.

The proof uses graph neighbourhoods in both time directions. There is no coordinate grid, continuum limit or external Euclidean distance. Finite propagation and a stable reference are physical assumptions.

## 2. Recover the dimensions from return readings

Use the same coupled apparatus for both isolated inputs. With $x=X\Omega$, read the **complex return amplitude** $g(t)=\langle x,W^t x\rangle$ and form

```math
G_{ij}=\begin{cases}g(j-i)&i\le j,\\ \overline{g(i-j)}&i>j.\end{cases}
```

This is the Gram matrix of the vectors $W^i x$. Use indices $0,\ldots,r$. Test whether its last column is in the span of the first $r$ columns. The residual vector $`W^r x-\sum_{j<r} c_j W^j x`$ then lies in the span of all columns' states and is orthogonal to every one of them. It must vanish. The converse is immediate. Multiplication by $W$ propagates a relation to every later time. The first successful order is the dimension. Any successful order gives a valid upper bound for the distance test.

[Lean checks the entries and equivalence](../../collection/Inside-Local/LagTest.lean#L31) and [the extension to all times](../../collection/Inside-Local/LocalCycle.lean#L12). No determinant threshold is needed in exact arithmetic. Return probabilities alone lose phase. Obtaining the amplitude may require a coherent reference and global access to the ready state. Bob's final message measurement, in contrast, is confined to his site. This distinction limits what an internal observer could certify without assistance.

## 3. Why half the sum appears

Let $p=\lfloor r/2\rfloor$. Every $W^k x$ can be written as a combination of $W^j x$ for $-p\le j\le r-1-p$. Apply the recurrence to $W^{k+p}x$ and multiply by $W^{-p}$. Because $\Omega$ is stationary, this gives an operator $A_k$, a linear combination of $W^j X W^{-j}$, with

$$
A_k\Omega=W^kX\Omega,\qquad
\mathrm{radius}(A_k)\le pn,\qquad
\mathrm{radius}(W A_k W^\dagger)\le \lceil r/2\rceil n.
$$

[Formal construction](../../collection/Inside-Local/LocalCycle.lean#L29) · [support under powers](../../collection/Inside-Local/ConeOrbit.lean#L66)

Likewise use operators $B_k$ for Bob, of radius at most $\lfloor s/2\rfloor n$. These representatives need only work on the reference. They may be nonunitary. In particular, merely knowing $A_k\Omega$ does not justify replacing $A_k$ on an arbitrary state.

Choose the orientation with the smaller of $\lceil r/2\rceil+\lfloor s/2\rfloor$ and $\lfloor r/2\rfloor+\lceil s/2\rceil$. The minimum is $\lfloor(r+s)/2\rfloor$. Suppose $d$ exceeds the bound and take the first orientation. Write $\alpha(A)=WAW^\dagger$. Since both $A_{k+1}$ and $\alpha(A_k)$ commute with $B_{k+1}$,

$$
W A_k B_k\Omega
=\alpha(A_k) B_{k+1}\Omega
=B_{k+1}\alpha(A_k)\Omega
=A_{k+1}B_{k+1}\Omega .
$$

At time zero the same commutation lets us replace the representatives by the original inputs. Induction gives $W^kXY\Omega=A_k B_k\Omega$ for every $k$. [Lean proof in both orientations](../../collection/Inside-Local/TwoCycles.lean#L47)

For any local effect $P$ at Bob's site, commutation and factorization yield

$$
\langle A_k B_k\Omega,P A_k B_k\Omega\rangle
=\langle\Omega,A_k^\dagger A_k\Omega\rangle
 \langle\Omega,B_k^\dagger P B_k\Omega\rangle
=\langle W^kY\Omega,P W^kY\Omega\rangle.
$$

The first factor is exactly one by unitarity of $W$ and normalization of $X\Omega$. [Formal reading](../../collection/Inside-Local/FarRead.lean#L23) · [observable distance test](../../collection/Inside-Local/LagTest.lean#L59). The state-vector identity before taking expectations uses no product-state assumption. The conclusion about Bob uses it only for the two radii $\lfloor r/2\rfloor n,\lfloor s/2\rfloor n$. Initial correlations between them can invalidate that step.

## 4. When two returns suffice

For a normalized input with real first value $a$ and second value $2a^2-1$, the first two lags give the relation

$$
W^2x=2aWx-x .
$$

Its orbit therefore has dimension at most two. The same conclusion follows from just the real part of the second return by the norm identity in [Shield](Shield.md). Lean uses the full complex equality. Apply this on each side to $X\Omega$ and to the receiver's changing state $y$. The receiver may actually prepare $Y\Omega=c\Omega+t y$, so its orbit has dimension at most three, with annihilating polynomial $(z-1)(z^2-2bz+1)$. Since $\lfloor(2+3)/2\rfloor=2$, communication at **any** pulse requires $d\le2n$.

[Lean proof](../../collection/Inside-Local/FiniteRange.lean#L63) · [Connection to the prior two-laboratory model](../../collection/Inside-Local/SiteLaw.lean#L51)

This is stronger than ruling out joint saturation for large separations. No joint return law has been assumed in this implication. Conversely, an apparatus reaching arbitrarily distant sites at fixed depth cannot have uniformly bounded orbit dimensions for both preparations and meet the other hypotheses. Bounded memory in a reader and a bounded dynamical orbit of everything touched by its preparation are different restrictions.

## 5. Attaining equality for every equal rank

For each integer $r\ge1$ take a line of $d=r$ links with a cyclic rail of $r$ qubit registers on each side. Put left register $j$ at site $\min(j,r-j)$ and its partner at the reflected site, $`0\le j<r`$. Distinct registers may share a site. Shift both register labels by one modulo $r$ each tick. After the shift negate the state precisely when the two registers numbered $\lceil r/2\rceil\bmod r$ are both occupied. For even $r$ they are at the same site. For odd $r$ they are adjacent, and the selected labels have just made a stationary hop.

This is a radius-one reversible update in both directions. The shift sends every register at most one site away. The sign gate couples two shifted registers whose preimages and destinations remain within one link of each other. It meets the abstract layer condition in [PathTime](../../collection/Inside-Reuse/PathTime.lean). For each input neighbourhood, extend its partial register permutation into the next neighbourhood to a full permutation of that next region. If the sign touches a moved input, include the sign gate there too. The remainder of the update after removing this local factor fixes the original operator algebra by conjugation. Apply the same construction to the inverse. The count here is **one causal update**. Synthesizing it with a specific hardware schedule of disjoint gates can cost more than one layer.

Start Alice's register 0 either empty or occupied. Bob starts register 0 in a plus state. All other registers are empty. Alice's isolated orbit visits $r$ orthogonal positions. Bob's isolated orbit spans $r$ directions since projection to its one-packet sector already gives $r$ independent vectors and the sequence repeats at $r$. The occupied alternatives meet once during the circuit. At tick $r$ Bob's register returns to plus or minus according to Alice's bit. His first perfect reading occurs at $d=r$, so the coefficient in the bound cannot be reduced in this model. Separate the rails by one extra link and omit the now forbidden meeting gate. There is no signal.

[Exact permutation checks for 32 sizes and separated controls](../../collection/Inside-Local/loops.txt) · [Source](../../collection/Inside-Local/loops.py). The leading Gram blocks are $I_r$ and $(I_r+\mathbf 1\mathbf 1^\top)/2$, with $\mathbf 1$ a column of ones. The script checks the exact lag entries and scores, cross-checks ranks numerically and tests 81 pairs of centered recurrences. The all-size construction is a paper proof.

## Relation to prior results

[Godsil's survey](https://arxiv.org/abs/1102.4898) discusses spectral support and state transfer for evolution generated by graph adjacency. Here the two inputs travel under a repeated interacting unitary and the test asks about any change to a receiver's probabilities. A continuous local Hamiltonian generally has an [effective propagation cone with tails](https://arxiv.org/abs/quant-ph/0603121). The exact support assumptions used here require separate justification in that setting. No claim of priority or direct experimental confirmation is made.
