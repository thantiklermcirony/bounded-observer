# Which changes can a finite gas make?

**Proof note · 20 December 2026** · [Exact calculation](streams.py) · [The four-row theorem](Locality.lean)

A single finite transport rule can produce every signed first difference allowed by the four conservation equations, at sufficiently small amplitude near a positive background. The construction works over an arbitrary **prescribed finite** spacetime box. It does not require an unbounded affine density. It is a model for the availability of matter inputs. It makes no assumption that a real gravitational field reads only those inputs.

## One update and twelve stream labels

Number the spatial axes 1,2,3. With unit hop length and unit tick, take the twelve labels $c=u/4$ for

```math
u\in\{0,\ e_i,\ 2e_i,\ e_i+e_j\ (i<j),\ (1,1,1),\ (1/2,1/2,1/2)\}.
```

Each label has nonnegative components, sum at most $3/4$ and length at most $1/2$ in the chosen spatial coordinates. Put $q_c=(1,c_1,c_2,c_3)^T$. A packet of stream c stays at its site with probability $1-\sum_i c_i$ and moves by $-e_i$ with probability $c_i$. Stream labels are conserved. Its expected motion per tick is $-c$. For nonnegative mean weights w define

$$
w_c(t+1,x)=(1-\textstyle\sum_i c_i)w_c(t,x)+\sum_i c_i w_c(t,x+e_i),\qquad
S(t,x)=\sum_c w_c(t,x)q_c q_c^T .
$$

Each stream's total is conserved on a periodic grid. The table is symmetric. Writing $S_i$ for row i, the zeroth row of each term is $w_c q_c^T$ and row i is $c_i w_c q_c^T$. Consequently at **every** site and every update

$$
S_0(t+1,x)-S_0(t,x)=\sum_{i=1}^3 [S_i(t,x+e_i)-S_i(t,x)] .
$$

The sign convention matches the project's lower-index stress table. These are ensemble expectations. The per-tick hop velocity of an individual packet need not equal its label.

**A finite reversible realization.** For a horizon of N ticks, a packet carries an initially uniform tape of N independent three-bit digits. Use the first digit to choose a hop by allocating $8c_i$ of its eight possible values to axis i, and the remaining values to staying. Translate the packet and rotate the tape. The resulting step is a permutation. To undo it, rotate back and undo the hop selected by that digit. The next unused digit is independent of the previous path. Thus the mean update above is exact for N ticks. No such independence is claimed after the tape recurs. Rational weights can also be implemented by a finite ensemble after clearing denominators and enumerating the tapes.

## The control map is onto

Use $g_{cd}$ for a density slope of stream c along axis d. On an affine patch the time slope is $c\cdot g_c$. Write $B_d$ for spatial table differences and A for the time difference. The linear map is

$$
B_d=\sum_c g_{cd} q_c q_c^T,\qquad
A=\sum_c(c\cdot g_c)q_c q_c^T .
$$

Its image satisfies $`A_0=\sum_d(B_d)_d`$. Thus the three whole symmetric spatial tables and the spatial three-by-three block of A specify all the outputs. There are $3\times10+6=36$ independent target entries. The following inverse works for all real targets.

Write $M_d(P)=\sum_c g_{cd}P(4c)$. Its values on $1,u_i,u_i u_j$ are known from $`(B_d)_{00},4(B_d)_{0i},16(B_d)_{ij}`$ respectively. The six remaining equations are $64A_{ij}=\sum_d M_d(u_d u_i u_j)$ for spatial indices. Subtract the following known terms.

```math
\begin{aligned}
R_{ii}&=64 A_{ii}-3M_i(u_i^2)+2M_i(u_i)-\sum_{d\ne i}M_d(u_i u_d),\\
R_{ij}&=64 A_{ij}-M_i(u_i u_j)-M_j(u_i u_j)\quad(i\ne j).
\end{aligned}
```

Every residual polynomial vanishes on the first ten points. This follows from $u_i(u_i-1)(u_i-2)=0$, $u_i(u_i-1)u_j=0$ for distinct indices, and $u_1u_2u_3=0$ there. Denote slopes at the half triple and full triple by h and f. Substitution gives

$$
8R_{ii}=4h_i-\sum_d h_d,\qquad
8R_{ij}=-h_i-h_j+h_k+8f_k
$$

for distinct i,j,k. Hence $`h_i=2(R_{ii}+\mathrm{tr}\,R)`$ and $f_k=R_{ij}+(h_i+h_j-h_k)/8$. Subtract these contributions from all lower moments. On the remaining ten points, $u_i u_j$ for $`i<j`$ isolates the pair point, and $u_i(u_i-1)/2$ isolates $2e_i$. The first moments then determine the single steps and the constant moment determines the origin. This proves the inverse without searching for an optimum.

Twelve labels are minimal **for independent slopes of fixed rank-one streams with this time update**. Each label supplies only three slope parameters. This says nothing about minimality among all interacting microscopic systems.

## A bounded causal box

For integers $R\ge0,H\ge1$ set $L=2R+2H+1$ and use a torus of side lengths $(2L,L,L)$. At tick $-H$ choose the initial cube $[-R,R+2H]^3$. On this cube set

$$
w_c(-H,x)=\beta_c+\epsilon g_c\cdot(x-Hc),\qquad \beta_c>0 .
$$

Give the translated cube $L e_1$ the opposite perturbation at corresponding sites. This keeps every stream total equal to its uniform background value. The entire backward dependence region of $|x_i|\le R,\ |t|\le H$ is in the first cube, since each backward step adds at most one positive coordinate unit. The update translates affine functions exactly. Induction gives

$$
w_c(t,x)=\beta_c+\epsilon g_c\cdot(x+t c),\qquad
S(t,x)-S_{\rm ref}=\epsilon\left(tA+\sum_d x_d B_d\right)
$$

throughout the observed box. At the initial time each component of $x-Hc$ has absolute value at most $R+2H$. Both cubes remain positive if

```math
|\epsilon|(R+2H)\max_c\|g_c\|_1<\min_c\beta_c .
```

The update is a convex average, so the initial lower bound persists. For independent target entries of magnitude at most one, [streams.py](streams.py) gives the exact induced bound $`\max_c\|g_c\|_1\le3648`$. For each stream it maximizes over the eight sign choices on its three inverse rows, taking the sum of absolute values of their signed combination. With unit backgrounds, $|\epsilon|\le1/[7296(R+2H)]$ therefore keeps every weight at least one half. This sufficient amplitude depends on the chosen horizon.

## What positivity changes

At a fixed positive background the construction yields an entire neighbourhood of balanced increments. A local version of the single-multiplier argument suffices there. The symmetric row lifts preserve the maximum entry norm. Use small row values v,w for which v, w and v+w stay inside the neighbourhood. The scalar function obtained by the row and symmetry tests obeys local additivity. Integer subdivision gives rational scaling in the interval, then continuity gives real scaling there.

For a continuous absolute response F on the cone generated by the twelve stream tables, assume the same pointwise response rule and the output conservation test for all these positive preparations near **every** uniform background. Any interior table has a representation with all weights positive. Indeed subtract a sufficiently small multiple of the sum of the generators, represent the remainder in the cone, then add back that multiple on every stream. The input cone has interior because the first ten moments span symmetric tables. The increment $X\mapsto F(S+X)-F(S)$ therefore satisfies the local four-row test at every interior S. It follows that F is locally affine with a scalar slope. On overlaps the slopes and intercepts agree. The interior is convex, so a single law $F(S)=\kappa S+C$ holds there, and continuity extends it to the closed cone. Conservation alone cannot see a constant background C. The extra condition $F(0)=0$ removes it.

At a zero-density vacuum there is no full neighbourhood of signed changes preserving positivity. Vanishing energy density forces all the nonnegative weights at that site to be zero. The argument using overlap and continuity requires a response well defined across backgrounds. A law restricted to one vacuum is a different problem.

## Which assumptions are physical?

For continuum free beams of velocities $-c$, the same first differences follow from transporting a locally affine density by $w(t,x)=w(0,x+t c)$. A positive bounded continuation can always be chosen outside the initial region of dependence. With light speed one, each velocity is timelike. For equal rest mass particles the positive energy factor can be absorbed in the weight, giving precisely the lower-index dust table $w q_c q_c^T$. This continuum construction uses familiar relativistic stress as input. It does not recover the velocity law or the metric from observers.

A single common speed s imposes $\sum_i S_{ii}=s^2 S_{00}$, with i spatial. This includes trace-free massless radiation at speed one. Accordingly the four first differences lose at least four dimensions. If all directions on the sphere of that speed are available in the continuum, the span for $s>0$ is exactly 32. To see this, a linear functional annihilating all jets is described by quadratic polynomials $a_\mu(c)=q_c^T H_\mu q_c$ satisfying $a_i(c)+c_i a_0(c)=0$ on the sphere. Any polynomial vanishing on the sphere is divisible by $|c|^2-s^2$, by dividing in the last coordinate and testing both roots over the open disk. Comparing cubic terms shows that the quadratic part of $a_0$ is a multiple of $|c|^2$, because $c_i$ and $|c|^2$ have no common factor. On the sphere $a_0$ is therefore affine, and $a_i$ is fixed there. The annihilator has four affine parameters and four independent trace multiples, leaving $40-8=32$ dimensions. This count concerns signed slopes. The positive one-hop discrete rule at unit speed allows only the three unit axes, so that rule does not realize the full angular massless case.

If all 32 balanced differences on a fixed-speed slice are available, the scalar conclusion still holds on that slice. When lifting a row i and checking a second row j, restore the trace by altering only the diagonal entry of a spatial index distinct from i and j. Such an index exists, and neither row changes. The two-row and additivity steps then proceed unchanged, with continuity on a trace-corrected calibration. The result leaves the response to other matter types open.

The finite example has a chosen grid, chosen streams and expectation-value observables. A microscopic theory of gravity would still have to supply a common geometric response, justify dependence on the local stress rather than independent variables, and identify the relevant physical probes.

## Reproduction

Run Python 3.10 or later with assertions enabled on [streams.py](streams.py). It uses the standard library. The projected matrix has determinant $2^{-122}$ with the row and column order in the script. All 1,440 basis entries agree. For $R=1,H=2$ the test verifies positivity, constant totals and every table entry at all 135 observed spacetime points with $\epsilon=1/36480$. The general extension, continuity and sphere arguments above are written proofs.
