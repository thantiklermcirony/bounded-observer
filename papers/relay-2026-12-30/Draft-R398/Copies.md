# How far can one law carry the same mark?

**Daniel John Murray · Bounded Observer R398 · 30 December 2026 · Spectral width theorem**

[One memory](Price.md) · [Thermal tradeoff](Tails.md) · [Construction and tests](copies.py) · [Log](copies.txt)

A record can be copied to several places in one step if a single physical term is allowed to change them all. What does it cost when it cannot? Here the answer is exact. It also applies to the distance a mark must travel through any graph of allowed transitions. No spatial metric is required.

## 1. The result

Use a finite complex Hilbert space and a fixed Hamiltonian, in units $\hbar=1$. Let $P$ be a nonzero launch subspace, $F$ the subspace where the mark has arrived and $U=e^{-iTH}$ with $T>0$. Write the same letters for projections. For integers $L\ge2$, $m\ge1$ assume

```math
 U^kP=FU^kP\quad (1\le k<L),\qquad
 P H^r F=0\quad(0\le r<m). \tag{1}
```

The tests are first inspections, with no intervention on the way. For instance, suppose $m$ binary readings are initially all blank and at each possible inspection they have all changed. If $H$ has no matrix element between joint answer spaces differing on two or more labels then (1) holds. Each multiplication by $H$ can change at most one label. [Steps.lean](Steps.lean) gives the matrix support argument. More generally if at most $b$ labels can change directly, take $m=\lceil n/b\rceil$ for $n$ readings. On a network of orthogonal configurations, the absence of walks shorter than $m$ steps from launch to arrival suffices. Cancellations could make (1) hold even with shorter walks.

Let $W$ be the spectral width of $H$, $\Delta=2\pi/(LT)$ and $M=m(L-1)$. Then
$$
 \boxed{W\ge M\Delta,\qquad WT\ge 2\pi m(1-1/L).} \tag{2}
$$
The bound does not assume a cyclic return or supply an energy lattice. With equality, every unit vector in $P$ has the same distribution of measured energy. Up to the energy origin its values are $0,\Delta,\ldots,M\Delta$, with probabilities

```math
 \boxed{p_n=L^{-m}[z^n]\,(1+z+\cdots+z^{L-1})^m .} \tag{3}
```

These are the probabilities for the sum of $m$ independent uniform rolls on $0,\ldots,L-1$. Independence of the physical carriers was never imposed. Either a product of independent clocks or a single line of $M+1$ sites can attain this distribution and the bound. At fixed $W,T$ the integer part of $WT/[2\pi(1-1/L)]$ bounds the number of required single transitions. A speed in metres per second would require a separately justified length per transition.

## 2. From the task to many zeroes

For a unit launch vector take its energy distribution and write $s=(E-E_{\min})/\Delta$. Condition (1) implies

```math
 \mathbb E\left[s^r e^{2\pi i k s/L}\right]=0
 \quad(0\le r<m,\quad 1\le |k|\le L-1). \tag{4}
```

Indeed $\langle v,H^r U^k v\rangle=0$ for positive $k$ and conjugation gives the other sign. Changing the energy origin only mixes lower powers. In terms of the return amplitude these are zeroes of order at least $m$ at all prescribed positive and negative times. They also hold under a common shift of $s$.

We need to exclude measures supported on short **continuous** intervals. Assuming integer values at this point would bypass the main difficulty.

## 3. A nonnegative test on the whole interval

Suppose the support fits in $[0,M]$. Put $D(t)=(1+t+\cdots+t^{L-1})^m$. For $`0<s<M`$ define

```math
 f(s)=\frac{\sin^2(\pi s)}{\pi}
       \int_0^\infty\frac{t^{s-1}}{D(t)}\,dt .
```

The integral is strictly positive and finite. It grows at most like $1/s+1/(M-s)$ by splitting at one. Thus $f$ extends by zero to both endpoints and vanishes precisely on the integers in that closed interval.

We show that $f$ on this interval is a linear combination of the functions in (4). The roots of $D$ are $-z_j$, where $z_j=\exp(i(2\pi j/L-\pi))$ for $`1\le j<L`$, each of multiplicity $m$. Partial fractions use terms $(t+z_j)^{-h}$ for $1\le h\le m$. Initially take $`0<s<1`$. For each term the integral equals
$$
 z_j^{s-h}\frac{\pi}{\sin\pi s}
   \frac{\prod_{r=1}^{h-1}(r-s)}{(h-1)!}.
$$
For positive $z$ this is the [Euler beta integral](https://dlmf.nist.gov/5.12#E3) with the [gamma recurrence and reflection formula](https://dlmf.nist.gov/5.5). Both sides are analytic in $z$ away from the nonpositive real axis using the principal logarithm, giving the stated complex values. After multiplying by $\sin^2(\pi s)/\pi$, the remaining factor $\sin(\pi s) z_j^s$ has frequencies $2\pi j/L$ and $2\pi(j-L)/L$. The polynomial degree is at most $m-1$.

The sum and the original integral expression are analytic in $s$ on $`0<\mathrm{Re}\,s<M`$ by local domination. Equality therefore extends throughout that strip and by continuity to the endpoints. This argument continues the **sum**, since individual partial fractions need not have convergent integrals for large $s$.

Equation (4) now gives $\mathbb E f=0$. Positivity forces the entire measured distribution onto the integer nodes. Let $B(z)=\sum_{n=0}^M p_n z^n$. The moments in (4) mean that $`(z\,d/dz)^r B`$ vanishes at every nontrivial $`L`$th root for $`0\le r<m`$. Those roots are nonzero, so $B$ is divisible by $D$. Its degree is at most $M$ and $B(1)=1$, giving (3). Both endpoint weights are strictly positive. A shorter interval is impossible. This proves the theorem including the nonperiodic case.

## 4. Two realizations and the equality case

First take $m$ independent copies of the $L$-state clock in [Price](Price.md). Put one binary reading on each, blank only at its initial position. The sum of the clock generators changes at most one reading directly. Each clock moves to a nonblank position at every required time. Their spectral widths add, giving equality. These carriers allow all joint words.

There is also a connected realization without the tensor product. Start with the measure (3). Orthonormalize $1,s,\ldots,s^M$ in the weighted inner product of that measure, with positive leading coefficients. Multiplication by $\Delta s$ in this basis is a real symmetric nearest-neighbour matrix. Indeed for indices differing by more than one, move the multiplication to the lower-degree polynomial and use orthogonality. Each first off-diagonal is nonzero by comparing leading coefficients. This is the [three-term recurrence for orthogonal polynomials](https://dlmf.nist.gov/18.2#iv).

Launch at site zero. At each prescribed time the first $m$ site amplitudes vanish, since each is an integral of a polynomial of degree below $m$ times the oscillating phase in (4). Hence the state lies entirely at sites $m,\ldots,M$. The $`j`$th binary reading, $1\le j\le m$, asks whether the position is at least $j$. A link changes at most one reading. These nested readings can all be interrogated, but they are not independently addressable memories. Counting distinct copies requires checking that physical distinction. The same construction works with any finite positive distribution satisfying (4), using its actual number of nodes.

At the minimum width let $`d=\mathrm{rank}\,P`$. Since (3) holds for every unit vector in $P$, compression of each spectral projection to $P$ equals $p_n P$ by polarization. The projected images are therefore scaled isometries into orthogonal energy spaces. The smallest invariant space containing $P$ has dimension exactly $d(M+1)$. On that space the generator and launch are equivalent to the single line construction with a multiplicity of $d$. The individual questions and interactions in physical coordinates need not be equivalent as accessible resources.

For a uniform launch on $P$ with no unused states, the cost of [Price](Price.md) at this width is
$$
 D(\rho\Vert\gamma_H)=
 \log\frac{\sinh((M+1)\beta\Delta/2)}{\sinh(\beta\Delta/2)} .
$$
Indeed the mean energy is $M\Delta/2$ above the bottom and each of the $M+1$ levels has multiplicity $d$. Extra thermal states or a nonuniform launch increase this value at the same width. These are charges for the specified finite system, including any levels that were retained. The product realization has many additional states relative to the invariant span of a single launch, and pays $m C_L(\beta/T)$ for its pure launch. The alternative problem of optimizing the price without fixing width is addressed in [Tails](Tails.md).

## 5. How the bound could fail in use

A term changing two answers at once can invalidate the claimed distance. For example one two-state transition connecting the all-blank and all-written configurations flips all labels and suffices for $L=2$ at width $\pi/T$. No rule based solely on the number of printed labels can justify multiplication by $m$. Measurements between the prescribed times, uncharged changes to $H$, or a ready distribution with part of the mark already written can also evade the premises. Exact arrival, the operator $H$ and the meaning of independent access are essential.

The case $m=1$ is the orthogonal-state bandwidth problem discussed by [Margolus](https://arxiv.org/abs/2111.00297). Prescribed zeroes with multiplicity are related to work on [positive-definite bandlimited functions](https://doi.org/10.1137/0514024). We give the interval argument for the precise zero pattern used here, without asserting historical priority. These equations concern a finite, fully specified transition task. They do not infer a universal propagation speed or a spatial dimension.
