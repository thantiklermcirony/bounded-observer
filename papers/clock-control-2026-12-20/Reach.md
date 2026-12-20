# Which local geometric changes are available?

**The signed balance test is complete on the geometry side of the released model.** Prescribe a symmetric Einstein table at a centre and each of its four forward neighbours in the linearized four-direction model. The four conservation equations are necessary and sufficient for realization. For zero central change, 36 real controls on 20 sites suffice. Every control changes a diagonal spatial step. No unbounded affine field is needed.

Run python -B reach.py with ordinary Python 3. The [checker](reach.py) uses only the standard library. The [output](reach.txt) records its exact determinants and reconstruction tests. The argument below works over the reals.

## 1. Conventions and source

Let $e_a$ increment coordinate $`a\in\{0,1,2,3\}`$, write $\Delta_a f(x)=f(x+e_a)-f(x)$ and use $\sigma=(-1,1,1,1)$. Direction 0 is time. Denote the central geometric Einstein table by $C=G(0)$ and the neighbours by $T^k=G(e_k)$. Here $T^k$ denotes a target for geometry.

The equations are
$$
\sum_{a=0}^3 \sigma_a(T^a_{aj}-C_{aj})=0,\qquad j=0,1,2,3 .
$$
The four entries $T^0_{0j}$ occur separately and are determined by the others. This leaves 36 independent neighbour entries and 10 central entries.

The following Lean files specify the released model.

* In papers/one-law-2026-12-17/formal/InsideKernel/Balls.lean, lines 54–72 and 610–656 give the sign table, contractions, face, gap and solution for turns. The theorem what_goes_in_comes_out at line 705 gives the signed identity with coupling one.
* In papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean, theorems loops_from_links, turns_keep, no_gap and ein_alike give the face formula and symmetry. Theorem any_steps_are_lawful at line 1358 realizes any step field in the capped-room model with enough movers.

## 2. Reduction to three fields

Take step changes $h_{ac}=\delta_{ac}h_a$ with $h_0=0$. Substitution in the released formula for the unique gap-free turn gives $u_{acb}=\Delta_b h_{ac}-\Delta_c h_{ab}$ for symmetric steps. The face is
$$
K_{abcd}=\Delta_a\Delta_d h_{bc}-\Delta_a\Delta_c h_{bd}
-\Delta_b\Delta_d h_{ac}+\Delta_b\Delta_c h_{ad}.
$$
For distinct $i,j$, put $N_{ij}=\sum_{a\ne i,j}h_a$. The released signed contractions give
$$
G_{ij}=-\Delta_i\Delta_j N_{ij}\quad(i\ne j),
\qquad
G_{ii}=\sigma_i\sum_{k\ne i}\sigma_k\Delta_k^2 N_{ki}.
$$
For the diagonal formula the trace subtraction cancels all curvature terms touching $i$ in the scalar contraction. Every surviving step component has positive spatial sign. The trace term vanishes off the diagonal.

## 3. Zero centre

Write $ijk$ for the lattice site $e_i+e_j+e_k$, in any order. Set $h=0$ outside those 20 sites. Then $G(0)=0$. At each $e_d$, a double forward difference uses only its furthest site, so $\Delta_i\Delta_j N_{ij}(e_d)=N_{ij}(dij)$. Unspecified components below are zero.

**Three distinct indices.** Take a triple $P$ of distinct directions and let $m$ be the omitted one. At its site the three desired off-diagonal entries impose $v_k=h_k+h_m$ for $k\in P$, where $v_k=-T^k_{ij}$ and $`\{i,j\}=P\setminus\{k\}`$. If $m=0$, set $h_k=v_k$. Otherwise set $h_m=v_0$ and $h_k=v_k-v_0$ for each spatial $k\in P$. This sets 12 entries on four sites.

**Repeated indices.** Fix $d$. For each spatial $k$ different from $d$, choose the lowest spatial $b$ distinct from $k$ and $d$ and put
$$
h_b(kkd)=-T^k_{kd}.
$$
When $d$ is spatial choose the lowest spatial $b\ne d$ and put

```math
h_b(ddd)=-T^d_{00}+\sum_{k\in\{1,2,3\},k\ne d}T^k_{kd}.
```

These three controls per $d$ set 9 mixed and 3 time-time entries altogether.

**Spatial diagonals.** For each spatial $i$ put

```math
r_i=\sum_{k\in\{1,2,3\},k\ne i}N_{ki}(kkd)-T^d_{ii},\qquad
h_i(00d)=\frac12\sum_{j=1}^3r_j-r_i.
```

This gives $N_{0i}(00d)=r_i$ and delivers all 12 remaining spatial diagonal entries. Each three-by-three system has off-diagonal ones and zero diagonal, with determinant 2. The four entries $T^0_{0j}$ follow by conservation.

The 36-dimensional minor has determinant −16 in the checker's ordering. Its absolute value also follows from the four factors of two and the preceding triangular systems. The inverse has half-integer entries. Its exact maximum row sum of absolute values is 4, so scaling the desired changes keeps the controls small.

## 4. Nonzero centre

First use only sites $ij=e_i+e_j$. For each $`i<j`$ choose the lowest spatial $b$ distinct from both and set $h_b(ij)=-C_{ij}$. Put $h_2(11)=-C_{00}$. Fill $00$ by the spatial diagonal formula above, omitting $d$ and replacing $T^d$ by $C$. The ten-by-ten determinant is 2. Subtract this field's four neighbour readings from the targets. The residual has zero centre and is balanced. Section 3 supplies the adjustment. The combined determinant is −32.

These fields have compact support on the integer lattice. For just the five measurements, they can also be repeated with period at least four per coordinate. Different nonnegative offsets of total coordinate sum at most three remain distinct. The periodic calculation concerns the local formula. The released realization theorem is on the integer lattice. Compact support in coordinates does not imply causal local preparation.

## 5. What follows

Every symmetric balanced input to the four-row test is available **as geometry** within this kinematics. Here the geometric contraction is fixed before the test.

Suppose one symmetric matter table is read from the local geometric tensor alone by the same function at every site, and the reading obeys signed conservation on the constructed fields. Subtract its constant reference reading. Section 3 proves the preservation hypothesis of Locality.lean for this response from geometry to matter. With continuity along one calibration, the response must be a single real multiple $\lambda$ of $G$. With zero reference and positive $\lambda$, $G=T/\lambda$ for the matter table $T$, corresponding to rate $\eta=2\pi\lambda$ in the released normalization.

In the opposite direction, geometry from matter, the four-row argument still needs matter reachability or a justified inverse relation. The construction leaves open clock sufficiency, the dynamics, physical preparation of independent changes, a continuum limit and the origin of the four directions. An equation of motion could restrict the allowed step fields.
