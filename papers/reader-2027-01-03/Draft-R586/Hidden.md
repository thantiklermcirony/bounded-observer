# What exactly can stay hidden until the fifth visit?

**Bounded Observer R586 · Written classification and four resolving measurements**  
[43-setting reconstruction](Plan.md) · [Previous example](../Draft-R585/Five.md) · [How to infer the dynamics](Three.md) · [Calculation](hidden.py) · [Results](hidden.txt)

The parity example in R585 is one member of a larger family. In the same five-mode chain **112 independent differences between preparations escape every experiment using four visits to the end**. Stationarity leaves four of those differences. Total parity detects one of the four. Three other five-visit comparisons detect the rest.

These numbers count real dimensions of a space of state differences. Each direction can be realized at sufficiently small amplitude around the completely mixed state. Many independent repetitions are needed to estimate the expectations.

## 1. The laboratory

Use the [number-conserving chain](../Draft-R585/Chain.md) with energies $1+2\pi j/n$, $`0\le j<n`$, and endpoint weights $1/n$. We compare states restricted to its $n$-mode matrix algebra. The observer may apply instantaneous operations on the end spin with a finite independent memory. Times may depend on classical outcomes. Between visits the system evolves freely. No coherent superposition of schedules, continuous coupling or final free port readout is included.

At a visit the two Majorana signs $x(v),y(v)$ for the annihilation row $v$ are the exposed Pauli $X,Y$. A known phase of $v$ rotates just these axes. We allow phase-calibrated controlled Pauli gates, including operations that change parity. For $n=5$ remove the common phase $e^{-it(1+4\pi/5)}$ and combine the frequency pairs about the center into a real basis. The row becomes

$$
 f(t)=\tfrac1{\sqrt5}(1,\sqrt2\cos u,\sqrt2\sin u,\sqrt2\cos 2u,\sqrt2\sin 2u),
 \qquad u=2\pi t/5 .
$$

The same real form exists for even $n$ using half-integer offsets and no central component. Any $n$ rows with times distinct modulo $n$ are independent by the Vandermonde determinant in the original frequency basis.

**Observation lemma.** At $k$ fixed visits with independent rows one can test the expectations of a basis of the entire algebra of those $k$ complex modes, using separate specimens. Apply a time-ordered product, choosing one of $I,X,Y,Z$ at each visit on one arm of a coherent pointer. Comparing the arms in two quadratures reads the real and imaginary parts of its expectation. At highest degree these are all exterior products of subsets of the $2k$ independent Majorana directions. Reordering creates only lower degrees since anticommutators are scalar. The $4^k$ products span by triangularity. Conversely every history effect lies in the algebra. This proof needs coherent control. Projectively reading each sign can erase relevant information.

## 2. The invisible subspace

Let $\Delta$ be the difference of the two preparations and $\Pi$ total parity. Expand $B=\Pi\Delta$ in ordered Majorana monomials. Regard the coefficients as an exterior tensor. Contraction $\iota_z$ deletes direction $z$ with its exterior sign in an orthonormal basis containing it.

For $n-1$ independent visit rows let $w$ be their real unit normal. Put the accessible modes first and the missing one last by a mode rotation. The only terms in $B$ which contribute to the partial trace of $\Delta=\Pi B$ over the last mode contain both $x(w)$ and $y(w)$. The last parity sign kills a lone identity or off-diagonal factor in the trace. A pair cancels that sign and leaves an invertible multiplication by the other parity signs. Thus invisibility means

$$
 \iota_{y(w)}\iota_{x(w)} B=0 .
$$

It suffices to impose this for **every real $w$**, and this is necessary. To prove necessity choose $n+1$ times distinct modulo $n$. Take the first $n$ rows as a basis and write $w_j$ for the dual basis. The extra row has all coefficients nonzero. Normals from the $(n-1)$-subsets include every $w_j$ line and a combination of each pair $w_i,w_j$ with both coefficients nonzero. Their rank-one matrices span all symmetric matrices. The condition is quadratic in $w$, proving necessity. Fewer or repeated rows lie in subspaces of the already covered hyperplanes. Fixing an adaptive branch fixes its rows and effect. Summing branches preserves the result.

For example, use six times $0,5/6,10/6,\ldots,25/6$ and all fifteen four-subsets. Each schedule uses 256 word settings before selecting pointer quadratures. This is a finite exact procedure. An estimated near-zero value needs a separate statistical analysis.

### Count by degree

In the basis $x_i,y_i$ first take $w=e_i$. No surviving term contains both orientations of one index. For $w=e_i+e_j$ the mixed constraint equates coefficients obtained by interchanging an $x$ and a $y$ between indices $i,j$, with indices written in increasing order. The relative minus sign comes from interchanging the contractions. Thus on each set of $p$ distinct indices the coefficient depends only on how many carry $y$. These conditions suffice by expanding the contraction. They give, degree by degree,

$$
 \Lambda^p(\mathbb R^n)\otimes\mathrm{Sym}^p(\mathbb R^2),\qquad
 d_p=(p+1)\binom np,\qquad \sum_p d_p=(n+2)2^{n-1}.
$$

The spaces here count real coordinates. Multiply a degree $p$ monomial preceded by parity by $i^{p(p+1)/2}$ to make it Hermitian. Complexification gives the same dimensions over the complex numbers. All differences are traceless, since degree $2n$ in $B$ is absent. The count for five is $1+10+30+40+25+6=112$. A superselection rule forbidding odd state differences would change the unrestricted count.

## 3. Only four remain stationary

Suppose the difference commutes with the five-mode Hamiltonian. In the real form, time translates act as rotations on the two sine and cosine planes with frequencies $\delta,2\delta$ for $\delta=2\pi/5$, and a common rotation of the orientation pair $x,y$ at frequency $c=1+2\delta$. On degree $p$ the first part gives sums of $p$ distinct weights from $-2,-1,0,1,2$, times $\delta$. The second part gives one copy each of $-p,-p+2,\ldots,p$ times $c$. This follows by diagonalizing the two real rotation actions over the complex numbers and taking exterior and symmetric products. Since $c/\delta$ is irrational, stationarity needs both weights zero. Thus $p$ must be even. The zero-sum subsets contribute one at degree zero, two at degree two and one at degree four.

For an explicit basis let the real coordinate indices of $f$ be $0,1,2,3,4$. Define for increasing even-sized sets

```math
 F_I=i^{|I|/2}\int_0^{2\pi}
 \prod_{j\in I}(\cos\theta\,x_j+\sin\theta\,y_j)
 \frac{d\theta}{2\pi}.
```

The four differences are $\Pi F_I$ for $I=\varnothing,12,34,1234$. The two- and four-index products use whole rotating planes. The integral supplies the invariant orientation. They are independent and all have zero energy expectation as perturbations, because $\Pi F_I$ has Majorana degree at least six, orthogonal in trace to the constant and quadratic terms. The code uses an exact nine-point Fourier average for these degree-four or lower trigonometric polynomials, subject to floating arithmetic.

This produces explicit alternatives even if one reference is the full-rank Gibbs state. Add a sufficiently small multiple of any of the last three directions to the R585 preparation with stored work. The state retains stationarity, mean energy, every shorter record and the ideal total parity contrast.

## 4. The four five-visit experiments

Take times $0,1,2,3,4$. Write $X_k=x(f(k))$ and $Y_k=y(f(k))$ in the phase-corrected frame. These are five orthogonal modes. On one pointer arm apply $Z_k=-iX_kY_k$ at every visit except where indicated. The product is ordered with the last gate on the left. Use the real or imaginary comparison quadrature including the shown phase.

| Hermitian observable | Replace $Z$ by $Y$ at | Actual ordered product |
|---|---|---|
| $O_0=\Pi$ | none | $O_0$ |
| $O_1=i\Pi X_0X_1$ | 0 and 1 | $-iO_1$ |
| $O_2=i\Pi X_0X_2$ | 0 and 2 | $-iO_2$ |
| $O_3=\Pi X_0X_1X_2X_3$ | 0 through 3 | $O_3$ |

These signs follow by reordering anticommuting factors. The [matrix calculation](hidden.txt) checks the phases independently. Put $\tau=\mathrm{tr}/32$. In the ordered basis of section 3 the matrix $\tau(O_j\Pi F_I)$ is block diagonal by degree. The first entry is one. The two-index block is

```math
 \tfrac15\begin{pmatrix}
 \sin(2\pi/5)&\sin(4\pi/5)\\
 \sin(4\pi/5)&-\sin(2\pi/5)
 \end{pmatrix}.
```

It uses the oriented two-row minors of $f$ on each rotating plane and the coefficient $1/2$ of $xx$ in the average. The last entry has absolute value $3/(8\sqrt5)$ since the four-row minor of the orthogonal five-row matrix is a cofactor of the omitted constant coordinate, and the average of $\cos^4\theta$ is $3/8$. Thus all four coordinates are determined. Four scalar linear comparisons are minimal on this four-dimensional space with an open set of physical differences. One setting with several recorded outcomes may supply more than one scalar.

**Conditional stability.** The squared norms $\tau(F_I^2)$ are $1,1/2,1/2,3/8$, by averaging the orientation overlap to the power $|I|$. In an orthonormal basis the smallest singular value of the comparison matrix is $\sqrt{3/40}$. For data $d_j=\mathrm{tr}(\Delta O_j)$ this gives

```math
 \tfrac12\|\Delta\|_1\le \tfrac12\sqrt{\tau((32\Delta)^2)}
 \le \sqrt{10/3}\,\|d\|_2 .
```

This bound presumes exact membership of the difference in the stationary invisible subspace. If the model or the shorter tests have error, the unmeasured remainder must be controlled separately. A complete check in the specified algebra is possible with all $4^5$ unit-spaced words. Their phases reduce them to an orthogonal Hermitian basis. If the $1024$ real contrasts relative to a proposed difference have errors bounded by $\epsilon_j$ then its trace-distance error is at most $\sqrt{\sum_j\epsilon_j^2}/2$ by Parseval and Cauchy-Schwarz.

The [continuous pointer](Clock.md) approximates the first observable with one static coupling. It has no automatic guarantee for the other three. The [mixing example](Sectors.md) shows how far the visit count can change when the free dynamics change.
