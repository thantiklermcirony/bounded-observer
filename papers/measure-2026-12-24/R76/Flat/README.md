# Can the clock remember which way it went?

**R76 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [R75 question](../../R75/Test.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Flat.lean) · [Compiler](Lean-log.txt)

Suppose two parts of a quantum clock can tick in either order. A meter tries to retain the order after both ticks have happened. If the two ticks really are independent, a reversible meter carried along by those ticks cannot tell the two orders apart. This extends from one pair to **every pair of routes through the entire clock**, even routes that repeatedly go backwards. It also has a converse. A meter that breaks this equivalence necessarily changes the clock's spectrum in the model below. The fourth moment measures exactly how much its elementary routes disagree.

## 1. Which histories can be distinguished?

Use the [open binary clock](../../R74/Walk/README.md). Its raw state is a word of $m$ up and $m$ down slopes. Number the up slopes from left to right. Write $p_j$ for the position of the $`j`$th up slope, starting at one. The displacements
$$
r_j=m+j-p_j,\qquad m\ge r_1\ge r_2\ge\cdots\ge r_m\ge0
$$
specify the word uniquely. These are the row lengths of a downward closed set of cells in an $m\times m$ rectangle ordered by both coordinates. A permitted forward exchange adds one cell. All such additions are permitted, since increasing one row while preserving the inequalities moves a single up slope one slot left into an empty position. The underlying hardware is a spatial ring, but the clock has pinned ends. We keep the whole clock word including its idle steps. Identifying distinct words with the same clamped physical heights would change the graph.

The following result applies to the downward closed finite subsets of **any** partially ordered set. Call these subsets cuts. For a forward edge $x\to y$ let $U_{yx}$ be a unitary on a common register, with $U_{xy}=U_{yx}^\dagger$ on reversal. The tag may depend on the full cut. History dependence through the register itself is allowed. The operation assigned to a given edge is fixed. A square consists of two ways to add two distinct cells,
$$
w\to x\to z,\qquad w\to y\to z,\qquad
A=U_{zx}U_{xw},\qquad B=U_{zy}U_{yw}.
$$

**Theorem.** The following conditions are equivalent.

1. $A=B$ on every square.
2. There are unitaries $V_x$ at the cuts such that $U_{yx}=V_yV_x^\dagger$.
3. The product on every walk depends only on its endpoints.
4. Every closed walk has product equal to the identity.

To see why local equality suffices, consider two forward schedules ending at $z$. Force one to take the other's last edge. If their previous cuts differ, those cuts delete different cells from $z$. Their intersection is a cut with an edge to each. By induction force the first schedule to pass through this intersection just before its last two steps, then commute these two steps. This takes at most $|z|-1$ elementary exchanges. Repeat on the shorter schedules. Every finite cut is reachable by reversing successive deletions of maximal cells. Thus the product $V_x$ from the empty cut to $x$ is well defined. Following that route by one edge gives condition 2. Now the intermediate factors cancel on arbitrary walks and closed walks. Following one side of a square and reversing the other gives condition 1.

The proof works for noncommuting groups. With errors measured by any distance invariant under left and right multiplication, a square discrepancy of at most $\epsilon$ gives distance at most $n(n-1)\epsilon/2$ between two forward schedules of length $n$. This follows from the same induction and the triangle inequality. In the rectangle we can tighten the count. Moving the first desired cell forwards through an existing schedule and repeating on its suffix swaps each pair whose orders disagree exactly once. These pairs are incomparable. There are $\binom m2^2$ incomparable pairs in the whole rectangle, attained by comparing row order and column order. At $m=18$ this gives **23,409** possible exchanges between complete forward schedules.

In R75 two simultaneously available forward moves use disjoint slope pairs. With local gates on disjoint registers and unchanged controls for the other move, $A=B$ follows. The total number of elementary squares is $\binom{2m-2}{2}\binom{2m-4}{m-2}$ for $m\ge2$. Select two nonadjacent bonds, then fill the remaining slots. That gives **337,206,098,790** at $m=18$. The proof covers them all. A shared register acted on in incompatible ways or a remote control depending on the other tick can violate the hypothesis. Entangling two separate registers before launch does not make disjoint operations fail to commute.

## 2. Exact spectral cost

Take a finite cut graph, a tag dimension $d$, positive real edge weights $g_{yx}=g_{xy}$ and real diagonal costs $v_x$. Write $H_U$ for the Hermitian generator whose block from $x$ to $y$ is $g_{yx}U_{yx}$ on edges and $v_x I$ on the diagonal. Write $H_0$ for the scalar clock with the same costs and weights. This includes [R75 feedback](../../R75/Feedback/README.md) after fixing the flux and removing the known circuit gates. It excludes independent nontrivial tag motion on the diagonal.

For a flat assignment, $W=\bigoplus_x V_x$ conjugates $H_0\otimes I$ to $H_U$. At a definite starting cut every time-dependent cut probability is unchanged. The tag at a given cut can still depend on the cut. Coherent inputs across multiple cuts with fixed phase references can test relative frames. The theorem concerns route dependence between the same endpoints.

**Converse.** For each square let $g_\square=g_{zx}g_{xw}g_{zy}g_{yw}$. Then

```math
\boxed{\displaystyle
d\,{\rm Tr}(H_0^4)-{\rm Tr}(H_U^4)
=4\sum_\square g_\square \|A-B\|_F^2 .}
```

Expand the trace into closed walks of length four. Diagonal stays contribute scalars. Immediate reversals cancel the two tags. The graph has no triangles, since every genuine edge changes parity. A simple four-cycle must toggle two distinct cells alternately to restore the set, so it is precisely one of our squares. For each square there are four starting vertices and two orientations. Cyclicity makes their combined tagged trace $8g_\square\mathrm{Re}{\rm Tr}(B^\dagger A)$. Use $`\|A-B\|_F^2=2d-2\mathrm{Re}{\rm Tr}(B^\dagger A)`$. The first three moments agree automatically. The fourth agrees exactly when every square is flat, which recovers the full unitary equivalence. A zero edge weight could hide a defect and would change this inference.

There is a local counterpart. Start at $w$ with a normalized tag $\psi$ and query $z$ at small time $t$. The first amplitude there is $-t^2(aA+bB)\psi/2$, with $a=g_{zx}g_{xw}$ and $b=g_{zy}g_{yw}$. Higher amplitudes are $O(t^3)$. The probability deficit from the scalar clock is

```math
p_0(t)-p_U(t)=\frac{t^4}{4}ab\,\|(A-B)\psi\|^2+O(t^5).
```

Averaging over a tag basis gives the squared Frobenius norm divided by $d$. A particular input may miss a defect. Even when $A=-B$ gives identical isolated output rays, the amplitudes interfere destructively at equal weights. The difference is then visible in the clock alone.

These are configuration-space statements. The [signed scale equation](../../R75/Geometry/README.md) is a different condition. Its cancellation of the two incident hopping contributions uses their support and equal allocation on one exchange. It does not compare the products of two successive exchanges. Adding a scalar phase to an individual hop preserves the support and the local norm. It need not preserve the four-step trace. Thus equality of additive scale differences by itself does not grant equality of quantum route amplitudes.

## 3. Stability in the funded clock

A useful bound for evolution avoids counting arbitrary backward walks. Choose one linear order extending the partial order on the $N=m^2$ cells. Define $V_x$ by visiting the cells of $x$ in that order. The canonical route to $x$ followed by $x\to y$ differs from the canonical route to $y$ by moving the new cell past at most $N-1$ incomparable cells. If every square has operator norm defect at most $\epsilon$, every edge differs from $V_yV_x^\dagger$ by at most $(N-1)\epsilon$ in that norm. By bounding the norm of each output block by the corresponding sum of norms of input blocks, the generator discrepancy is at most
$$
(N-1)\epsilon\max_x\sum_{y\sim x}g_{yx}.
$$
Indeed the scalar majorizing matrix is symmetric and its operator norm is bounded by its maximum row sum. Integrating the difference of the two unitary evolutions multiplies this bound by at most $|t|$.

Apply this to a separate degenerate tag added to the [funded design](../../R75/Streams/README.md). It acts identically across the data labels, leaving the processing gates and detector unchanged. In a fixed flux sector the known data dressing can still be removed. At $T'=\pi/(2\gamma')$ the state error is bounded by $323\cdot35\cdot18\cdot\pi\epsilon/2<319642\epsilon$ for positive error allowance. Starting at a definite cut, the ideal dressed state has missing amplitude at most $4\nu T'$. Projecting off the final cut and using the triangle inequality bounds the new missing amplitude by $4\nu T'+319642\epsilon$. The conditional data on arrival are unchanged because the tag and clock evolve independently of the data in dressed coordinates. For $\epsilon\le10^{-10}$, $T'<102000$ and $\nu=10^{-8}$ this gives
$$
\Pr(\text{absent, invalid or wrong})\le
(4\nu T'+319642\epsilon)^2+2\cdot10^{-18}<16.909\cdot10^{-6}.
$$
This conservative tolerance is sufficient. It presumes unchanged weights, diagonal costs, input preparation and data calibration. A meter drawing extra energy or reading the data directly needs its own calculation.

## 4. Where a phase becomes visible

Change the apparatus. Put four internal states $0,1,2,3$ **at the same site**, with two routes $0\to1\to3$ and $0\to2\to3$. All four hopping magnitudes are $g>0$. Put a phase $e^{i\phi}$ on $2\to3$, its conjugate on reversal and unit factors elsewhere. This is a local four-state Hamiltonian. Each hopping term can be given a positive semidefinite budget by adding $gI$, so the four terms cost a common offset $4gI$. The bias, initial preparation and readout are specified inputs. This circuit permits an interaction between two alternatives that would be forbidden between independent separated clock gates.

Start at 0 and ask only whether the system is at 3. With $x=gt$, $u=\sqrt{(1+\cos\phi)/2}$,
$$
p_\phi(x)=\frac14\left[
\cos(x\sqrt{2-2u})-\cos(x\sqrt{2+2u})
\right]^2 .
$$
Remove the common offset. The squared generator on the subspace of 0 and 3 in units of $g^2$ has diagonal 2 and off-diagonal magnitude $|1+e^{i\phi}|=2u$. Only even powers connect these two states. When $u>0$, both eigenvectors have equal coordinate magnitudes, giving the displayed difference of cosines. At $u=0$ the squared block is scalar and there is no arrival at 3. At zero phase the probability is $\sin^4 x$.

**Two readings at a single time recover the phase modulo $2\pi$.** Write $D(u)$ for the cosine difference. For $`0<x<\pi/2`$, differentiation gives
$$
D'(u)=x^2\big[\mathrm{sinc}(x\sqrt{2-2u})+\mathrm{sinc}(x\sqrt{2+2u})\big]
\ge 2x^2\mathrm{sinc}(2x)=k>0 .
$$
Here $\mathrm{sinc}(r)=\sin(r)/r$, extended by continuity. It decreases up to $\pi$ since $\sin r-r\cos r$ starts at zero and has derivative $r\sin r$. For $u\ge v\ge0$ the difference and sum of $D(u),D(v)$ are at least $k(u-v)$ and $k(u+v)$ respectively. Therefore the probability as a function of $z=2u^2-1$ has secant slope at least $k^2/8$. At $x=1$ this exceeds $0.1033$.

First invert the monotone relation for $\cos\phi$. Introduce a separately calibrated bias $-\pi/2$ and repeat to obtain $\sin\phi$. At $x=1$ the predictions are

| Phase | No bias | With bias |
|---|---:|---:|
| $0$ | 0.501368 | 0.247289 |
| $+\pi/3$ | 0.373475 | 0.466931 |
| $-\pi/3$ | 0.373475 | 0.032739 |
| $\pi$ | 0 | 0.247289 |

For absolute probability errors at most 0.001 including systematic effects, clip each estimate to the allowed interval before inversion. The reconstructed plane vector lies within $\sqrt2\cdot0.001/0.1033$ of the unit vector. The tangent from the origin to this error disk bounds the angular error by the arcsine of that distance, below 0.014 radians. This assumes the measurements achieve that precision. The table contains calculations only.

The phase is identifiable in this modified apparatus. Its relation to the R75 signed response coefficient $\lambda$ remains undetermined. Programming a phase equal to $\lambda$ would assume the identification. A useful experiment needs a mechanism that fixes the relative coupling independently. In the original clock a family of meters respecting disjoint independent updates cannot create the needed route phase by merely adding more reversible labels.

## Scope and checks

[Lean](Flat.lean) establishes the order-ideal intersection, reachability, quantitative bound for forward routes, existence of a frame, arbitrary forward and backward transport and the closed-loop equivalence. It also checks scalar steps in the trace, opposite-corner, positivity and inversion arguments. The matrix trace expansion, clock identification, tighter rectangle count, dynamical perturbation estimate and trigonometric calculation are written proofs.

[The replay](check.py) builds 27 small tagged clocks including noncommuting gates, tests all their squares against full matrix calculations, checks the R75 tolerance with rational arithmetic and evolves the four-state probe. [Results](results.txt) include a two-setting inversion on 501 phases with 2,004 extreme error pairs. The continuous error bounds come from the argument above.
