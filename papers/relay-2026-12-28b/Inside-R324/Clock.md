# When a state count can also price a change of geometry

**Daniel John Murray · The Bounded Observer · R324 · Conditional theorem and synthetic test**

[Guide](README.md) · [Two-angle test](Factor.md) · [Matrices](turns.py) · [Output](turns.txt) · [Formal algebra](Cut.lean)

There are two distinct claims to test. One states how many labels occur when we cut a link. The other states what energy difference an observer encounters when a physical device connects two configurations. Identifying the two claims imposes strong restrictions.

## 1. A conditional route to one

Suppose a positive step operator $T_t^0$ in a fixed geometry is multiplied by $w(t)^c$, where $c$ is a fixed nonzero excess square count per spatial slice. Use a consistent normalization across geometries, or compare two geometries using their nonzero difference in $c$. Assume the original and modified operators compose for a subdivision of the same time interval into $k$ identical smaller intervals **at fixed spatial resolution**. The operators have nonzero transfer. Division by the original evolution then gives

$$
 w(t)=w(t/k)^k.
$$

Suppose in addition that at both resolutions the coefficient is the same kind of extra local state count certified by the [independent-factor hypothesis](Factor.md) at three and five blocks. Therefore $D=w(t)$ and $m=w(t/k)$ are positive integers.

**If $2^k>D$, both counts equal one.** Indeed $m\ge2$ would give $D=m^k\ge2^k$. The conclusion also holds for arbitrarily fine equal subdivision without an assumed bound on the coarse count, since each individual count is finite. Only one sufficiently fine subdivision is needed. If the two exact integers $D$ and $m^k$ are known to differ by less than one, the conclusion is unchanged. These arithmetic implications are [checked in Lean](Cut.lean).

A particularly strict case is that the same local count applies at both resolutions. Even a split in two gives $D=D^2$, hence $D=1$. If just a known bound $D\le64$ is available and the count may change, seven equal steps suffice.

**What could fail?**

* A fundamental step can forbid finer physical subdivisions. At a single step every integer is possible in the split model. One split in two alone permits coarse count four and fine count two.
* If a real parameter in an action is allowed, $w(t)=\exp(\lambda t)$ composes for every positive time for any real $\lambda$. Such factors need not count physical states.
* Subdividing time alone can destroy the equal-angle geometry used to interpret three and five blocks as the two moments. Subdividing space as well can change $c$. The original equal-block lattice does not guarantee this test.
* A degeneracy at a single cut need not be paid on every step. Summing a conserved label once around a closed history gives $D$. Summing a fresh independent label at each of $k$ steps gives $D^k$. They are different physical prescriptions.

A positive operator in an imaginary-time model does not by itself establish that the physical world implements this clock, that an observer can change between the sectors, or even that each coefficient has a separate physical meaning. This is a test for a proposed identification, with a way for it to fail.

## 2. A measurable consequence at fixed resolution

Suppose an independently justified transfer rule does give the physical Hamiltonian through

$$
 T_a^0=e^{-aH^0},\qquad T_a=w^c T_a^0,\qquad
 H=H^0-\frac{\log w}{a}cI .
$$

Here $a>0$ is the step used in the transfer relation. The last equality follows by diagonalizing the positive definite matrix. Observing an isolated geometry at any real time loses this offset as a global phase. A coherent switch between geometries supplies a relative reference. We test this additional hypothesis using the switch from R323.

Use three closed arrays of the same topology and four-volume. A square mesh with $\ell$ subdivisions on each edge of a cube surface supplies a sphere with $s=6\ell^2$ faces, $2s$ edges and $s+2$ vertices. Take its product with a spatial circle of $p$ cells and a time circle of $q$ cells. Write $B=spq$ for the number of four-cells. The number of squares is

$$
 N_2=s(pq)+(2s)(2pq)+(s+2)(pq)=6B+2pq .
$$

Each four-cell contributes 24 incidences with squares. If $r_f$ is the incidence count at a square then $\sum_f(4-r_f)/4=N_2-6B$. Relative to the volume term the excess per time slice is $c=2p$.

| Array | $\ell$ | $p$ | $q$ | Four-cells | Squares | Excess per slice |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 36 | 4 | 864 | 5,472 | 72 |
| 1 | 2 | 9 | 4 | 864 | 5,256 | 18 |
| 2 | 3 | 4 | 4 | 864 | 5,216 | 8 |

Each spatial array has 216 cubes. The example uses the scalar graph Laplacian on these cubes. Every row sums to zero, so the uniform normalized vector has known bare energy zero on all three. At the switch take a common identification of the sites and hopping strength $g$. Only the uniform state matters to the experiment, so any permutation between the two site lists gives the same conclusion. Building such a switch locally in an underlying spacetime is a separate problem.

For orientations $(0,1),(1,2),(0,2)$ use a common unknown switch bias $b$ and put $x_{ij}=c_j-c_i$. The restriction to the uniform mode has, up to a scalar, the matrix

```math
 K_{ij}=\begin{pmatrix}0&g\\ g&\delta_{ij}\end{pmatrix},\qquad
 \delta_{ij}=b+x_{ij}\eta,\qquad
 \eta=-\log(w)/a .
```

Start in arm 0. Measure arm 1 probability $P$ and the switch Pauli $X$ expectation $X_s$ on separate repetitions. Energy conservation gives

$$
 \delta_{ij}=-g X_s/P\qquad(P>0).
$$

Two different contrasts fix the bias and slope. Reserve the third to check the assumed linear dependence. A switch that never changes arms gives no information. The probability alone cannot give the sign, since $P=g^2\sin^2(\Omega t)/\Omega^2$ with $\Omega^2=g^2+\delta^2/4$. If the estimates have errors bounded by $e_P,e_X$ and $\hat P>e_P$, a conservative error on $\hat\delta$ for known $g$ is

$$
 \frac{|g|e_X+|\hat\delta|e_P}{\hat P-e_P}.
$$

The numerator follows by substituting the estimated detuning into the exact conservation equation. Unknown bias changes between orientations could mimic any slope.

## 3. Cross-check the proposed equality

At the same resolution let $P_-$ be the independent two-copy probability for a flat extra factor, measured as in [Factor](Factor.md). If **exactly the same** count supplies the transfer weight and there is no other shift linear in $c$, the prediction is

$$
 \boxed{a\eta=\log(1-2P_-).}
$$

For $a=1$ the count one gives zero on both sides. Two labels predict a slope of $-\log 2$ with antisymmetric probability $1/4$. Three predict $-\log 3$ with probability $1/3$. Matching does not establish the mechanism. An independent energy term proportional to $c$ can shift or imitate any value.

The [test](turns.py) uses $g=4$, duration 0.27, $b=0.19$ and $a=1$. It constructs the actual cell counts and diagonalizes nine 432-dimensional Hermitian matrices. The matching examples impose the relation as an input and check its recovery. Three competing examples deliberately break it. They keep the measured transfer exactly linear in $c$, so all three pass the reserved geometry. Their independent edge predictions miss the inferred slope by about 0.6931, 0.2000 and 0.6931. The replay also checks zero transfer at a revival and 120 pairs of opposite detunings.

These controls show why we need an independent edge measurement. The arrays here are mathematical comparators. No gravitational dynamics, gauge vacuum or physical data were reconstructed by this calculation. A real test needs a physical realization of the two sectors and the copy operation with separately assessed errors.
