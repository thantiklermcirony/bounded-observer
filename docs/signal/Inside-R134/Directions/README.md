[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R134/Directions/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How many directions must a finite observer test?

**Bounded Observer · R134 · Conditional theorem on a bounded patch**

[Exact calculation](../../../../papers/signal-2026-12-25/Inside-R134/Directions/check.py) · [Saved output](../../../../papers/signal-2026-12-25/Inside-R134/Directions/check.txt)

**Ten in three dimensions.** Three coordinate directions and six pair directions can all declare a perfect match even when a strictly convex law contains an interaction among all three coordinates. One more direction exposes it. In dimension $d$ the sharp number of fixed directions for this mirror test is

$$
\binom{d+2}{3}.
$$

Each direction represents a family of translated comparisons. A finite grid gives a separate quantitative result below. The direction count alone is not a sample size.

## The test and the claim

Use a connected open region of an affine space with $d$ independent, commuting displacement controls. Fix the unit of each control by choosing a basis $e_1,\ldots,e_d$. No lengths, angles, or background metric are required. Nonlinear changes of the control dial need not preserve this experiment.

Let $k$ be a locally bounded scalar mean charge on the region. For a step $u$ prepare either the centered moves $(+3u,-u)$ or their reflections $(-3u,+u)$, assigning weights $1/4,3/4$ in each case. The difference in their mean charges at launch $x$, first minus second, is

$$
G_u(x)=\frac{k(x+3u)-3k(x+u)+3k(x-u)-k(x-3u)}4.
$$

The two experiments use the same weights and mirrored displacements. **Equal mean charge is an extra requirement.** The proof assumes this one function describes both costs, up to common offsets and a common nonzero gain. If the controller itself charges different amounts, those differences must first be bounded or included in the model. No conclusion about coherence or the cost of memory reset follows from this identity.

Test the following directions, allowing scaled copies and translated launches in each small box.

* $e_i$ for every $i$.
* $e_i+e_j$ and $e_i-e_j$ for each $`i<j`$.
* $e_i+e_j+e_k$ for each $`i<j<k`$.

If $G_u=0$ for all those settings whenever the segment fits in a sufficiently small box around each point, then throughout the region

$$
k(x)=c+\ell(x)+A(x,x).
$$

Here $\ell$ is linear and $A$ is a constant symmetric bilinear form in these affine coordinates. Conversely every such function passes. Testing the equality alone does not determine any coefficient. For instance, positive charge on a bounded patch permits a downward curvature as well as an upward one. Separate convexity would give $A$ positive semidefinite. Strict convexity gives positive definiteness for this quadratic. Neither isotropy nor a particular tensor is selected.

The R132 interior operator test used a different resource. It combined a lower bound with arbitrarily many repeated phases in both directions. There, $d(d+1)/2$ settings could suffice. On a bounded patch, a nonzero cubic can stay positive and convex. The present result is about one charge function in displacement space. It does not identify an operator kernel on a position chart.

## Why fewer directions fail

The space of homogeneous cubic polynomials in $d$ variables has dimension $\binom{d+2}{3}$. One fixed direction $v$ imposes one linear condition $P(v)=0$. For any homogeneous cubic $P$, at every center,

$$
G_{tv}(x)=12t^3 P(v).
$$

The third difference cancels all dependence on the center. Thus any fewer fixed directions leave a nonzero invisible cubic. Add a sufficiently small multiple to a strictly convex quadratic on a bounded box and adjust the constant. Both laws can be positive, strictly convex, and fit a common finite charge range after rescaling. The example also defeats adaptive choices with fewer directions if the algorithm sees only mirror differences. Follow its all-zero transcript and choose the invisible cubic afterwards.

In three dimensions take $1+x^2+y^2+z^2+xyz/8$ on the box $[-2,2]^3$. Its second derivative matrix has diagonal 2 and absolute off-diagonal row sums at most $1/2$, so it is positive definite. The polynomial lies between 1 and 14 since $|xyz|\le x^2+y^2$. Every launch on every coordinate and pair direction passes. At the origin with $u=(1,1,1)/2$ the gap is **$3/16$**. Simultaneous absolute errors strictly below $3/32$ per arm preserve its sign when the moves are exact.

The frame above contains exactly $d+2\binom d2+\binom d3=\binom{d+2}3$ directions. To see its conditioning for cubics write $p_i=P(e_i)$, $p_{ij}^{\pm}=P(e_i\pm e_j)$ and $p_{ijk}=P(e_i+e_j+e_k)$. The coefficients of $x_i^3$, $x_i^2x_j$, $x_ix_j^2$ and $x_ix_jx_k$ for increasing indices are respectively

$$
p_i,\quad (p_{ij}^+-p_{ij}^-)/2-p_j,\quad
(p_{ij}^++p_{ij}^-)/2-p_i,\quad
p_{ijk}-p_{ij}^+-p_{ik}^+-p_{jk}^++p_i+p_j+p_k .
$$

An absolute reading error $\eta$ in each $p$ therefore costs at most $\eta,2\eta,2\eta,7\eta$ in these coefficients. Inferring $p$ from a cubic gap divides the gap error by $12|t|^3$. Taking a tiny step can be expensive. Even full rank can hide severe instability. In two dimensions replace the difference direction by $(1,1+\delta)$ for small positive $\delta$. The cubic $x^2y-xy^2$ vanishes on the other three directions and has value only $-\delta(1+\delta)$ on that last one. The bounds refer to the chosen control units. General nonpolynomial functions require the following argument.

## From pure to mixed differences on a finite table

Take one grid spacing $s>0$ and write $U_v k(x)=k(x+sv)$, $\Delta_v=U_v-I$. Each required pure third difference is one mirror reading,

$$
\Delta_v^3 k(x)=4G_{sv/2}(x+3sv/2).
$$

The endpoints are on the grid, while some launch centers require half steps. Assume the absolute pure differences used below are bounded by $D$. If every observed absolute gap is at most $g$ and simultaneous errors per arm are at most $e$, use $D=4(g+2e)$ in charge units. A known displacement error can be included in $e$ if an independent bound on the resulting charge error is available.

For brevity write $i,j,k$ in operator subscripts for distinct basis vectors. Set $A=U_i-I$, $B=U_j-I$, $C=U_k-I$. Their actions commute. The letters in this calculation denote differences, unrelated to the tensor above. For a pair form

$$
P=\frac{\Delta_{i+j}^3-U_j^3 A^3-B^3}{3U_j},\qquad
M=\frac{U_j^3\Delta_{i-j}^3-A^3+B^3}{3}.
$$

Division by a translation means an oppositely shifted starting point. By expansion $P=U_j A^2B+AB^2$ and $M=-A^2B+AB^2$. Since $(3-U_j)(1+U_j)=4-B^2$,

$$
A^2B=\frac{3-U_j}{4}(P-M)+\frac{A^2}{4}B^3.
$$

Collect the coefficients of the four measured pure differences in $12A^2B$. In order $\Delta_{i+j}^3,\Delta_{i-j}^3,A^3,B^3$ these are

$$
3U_j^{-1}-1,\quad U_j^4-3U_j^3,\quad (3-U_j)(1-U_j^2),\quad
1+U_j-3U_j^{-1}-6U_i+3U_i^2 .
$$

The absolute coefficients sum to $4+4+8+14=30$. Thus the pair difference has absolute value at most $5D/2$. Reversing a direction needs no extra measurement since $\Delta_{-v}^3=-U_v^{-3}\Delta_v^3$.

For three distinct indices use $\Delta_{i+j+k}=A+U_iB+U_iU_j C$. Its cube gives

```math
\begin{aligned}
6U_i^2U_j ABC={}&\Delta_{i+j+k}^3-\Delta_{i+j}^3-U_i^3\Delta_{j+k}^3+U_i^3 B^3\\
&-3U_iU_j A^2 C-3U_i^2U_j^2 AC^2 .
\end{aligned}
```

The resulting bound is $(4+6\cdot5/2)D/6=19D/6$. No derivative limit enters. The direction count is sharp. No optimality of these error bounds is claimed.

### A finite measurement plan

Take desired nodes $x_0+s n$ with $0\le n_i\le N_i$, each $N_i\ge2$. A sufficient guard is three extra grid spacings on each face. Acquire every listed direction's pure difference whose four nodes fit in the padded box, or just those needed in the identities. To check the guard, a pair $A^2 B$ at a starting point uses offsets in $[0,3]$ along $i$ and $[-1,4]$ along $j$. In the triple identity undo the factor $U_i^2U_j$. Required offsets then lie in $[-2,4]$ along $i$, $[-1,2]$ along $j$ and $[-1,4]$ along $k$. Each is within three steps of the desired difference's own box. The guard counts command coordinates only. Intermediate control costs and physical access to every padded launch must also fit.

Define $f(n)=k(x_0+s n)$ and set

```math
Q(n)=f(0)+\sum_i n_i\Delta_i f(0)
 +\sum_i\binom{n_i}2\Delta_i^2 f(0)
 +\sum_{i<j}n_i n_j\Delta_i\Delta_j f(0).
```

Here each difference advances one index. The values needed to set the coefficients are the $\binom{d+2}2$ nodes of total index at most two. For example $2s^2 A(e_i,e_j)=\Delta_i\Delta_j f(0)$ for a genuine quadratic charge, also when $i=j$. These anchor charges require a separate reading if the coefficients themselves are wanted.

Write $L=\sum n_i$, $a=\sum_i\binom{n_i}3$, $`b=\sum_{i<j<k}n_i n_j n_k`$. Then

$$
|f(n)-Q(n)|
 \le D\left[a+\frac52\left(\binom{L}3-a-b\right)+\frac{19}6 b\right]
 \le \frac{19}6 D\binom{L}3 .
$$

To prove this, write a word of length $L$ containing $n_i$ unit moves of type $i$. Expand the product of translations as a product of $I+\Delta_i$. Terms with zero, one, or two selected differences give $Q$. Group all higher terms by the **last three selected positions**. Choices before those positions sum to the translation by the prefix before the earliest of the three, and all other unselected factors are identities. Each triple thus contributes one translated third difference. Exactly $a$ triples have identical indices and $b$ have three different indices. This proves the count and the bound.

If each anchor measurement has additional absolute error at most $\xi$, add $\xi(1+2L\max(0,L-2))$. The interpolation weights at $0,e_i,2e_i,e_i+e_j$ are $(L-1)(L-2)/2,n_i(2-L),\binom{n_i}2,n_i n_j$. Summing their absolute values gives that factor. For $n=(2,2,2)$ the total allowance is $166D/3+49\xi$. A short, accurately measured box can be much easier to assess than a long extrapolation. With no control between sampled nodes a smooth perturbation supported strictly in an unmeasured gap remains invisible.

### The alternative 2 to 1 mirror

If only $(+2u,-u)$ and $(-2u,+u)$ with probabilities $(1/3,2/3)$ are available, let $R_u(x)$ be three times their signed mean difference. Direct expansion gives

$$
\Delta_v^3 k(x)=R_u(x+2u)+2R_u(x+3u)+R_u(x+4u),\qquad u=sv/2.
$$

This variant needs intermediate half-grid values and a bound $D=12(g+2e)$ with that convention. Using only integer multiples of a single step as launches and endpoints could leave an alternating residual. Both procedures still require the stated directional coverage.

## Passing from the finite result to the open patch

First, local boundedness suffices to recover continuity under the exact tests. Along one coordinate choose any small signed increment $r$ and nodes $x+jr e_i$ from $-m$ through $m$, with $m\ge2$ large enough that the segment stays in a box where the charge range is bounded by $B_0$. Take $m$ growing like the inverse of $|r|$ as $r$ tends to zero. By the direct third-difference identity at every admissible start these node values are quadratic in $j$. Calling them $p(j)$ gives

$$
p(1)-p(0)=\frac{p(m)-p(-m)}{2m}
+\frac{p(m)+p(-m)-2p(0)}{2m^2}.
$$

The absolute change is bounded by $B_0/(2m)+B_0/m^2$. The estimate is uniform on a smaller interior box. Moving one coordinate at a time now gives joint continuity.

Around each point choose a small closed coordinate cube with room for a three-step guard even on a coarse grid of two intervals per side. This is possible locally by shrinking the cube. Halve its spacing successively. The exact finite result on each grid makes the values restrictions of a single quadratic per grid. These quadratics agree on the coarse anchors, which determine all coefficients. They are therefore one and the same polynomial. The refined grids are dense, so continuity completes the cube. Polynomials agreeing on open overlaps have identical coefficients. Connectedness completes the region.

**Check scope.** Run **python -B check.py** in this folder. The script verifies ranks through dimension seven, the 27 ordered third differences on three indices, orientation, support, the 2 to 1 identity, reconstruction as a linear functional for 125 endpoints, and the strictly convex rival's exact gap. The general proofs are written arguments. There is no Lean or physical measurement claim for this folder.
