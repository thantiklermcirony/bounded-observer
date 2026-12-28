[R331](README.md) · [R327–R333](../../papers/relay-2026-12-28c/README.md) · [Archived source](../../papers/relay-2026-12-28c/Inside-R331/Flat.md) · [Rebuild these reading pages](build.py)

# An equilibrium that lets two fields share a geometry

[Overview](README.md) · [Winding theorem](Winding.md) · [Numerical solver](../../papers/relay-2026-12-28c/Inside-R331/packing.py) · [Results](../../papers/relay-2026-12-28c/Inside-R331/packing.txt)

Can the two fields find a common speed without looking up a different multiplier for each web? Here is one sufficient rule. It supplies a geometric law, a flux law and a mass law. Each must be justified before applying it to nature.

We use established circle-packing mathematics. [Chow and Luo](https://arxiv.org/abs/math/0211256) treat convergence of combinatorial Ricci flow. [Lam](https://arxiv.org/abs/2203.03846) relates toroidal harmonic maps, their conjugates and weighted Delaunay structure. The proof below specializes these ideas to the two wave equations, including a finite residual bound. No claim of priority is intended.

## 1. Local equations on a torus

Start with a finite simplicial triangulation of a torus. Give each vertex a positive number $r_i=e^{u_i}$. Give edge $ij$ the length $r_i+r_j$. This makes a nondegenerate Euclidean triangle on every face, regardless of the positive numbers. Its inradius is

$$
\rho_f=\sqrt{\frac{r_i r_j r_k}{r_i+r_j+r_k}} .
$$

The distance along either incident side from corner $i$ to the contact point of its incircle is $r_i$. The angle at that corner is $A_i^f=2\arctan(\rho_f/r_i)$. The rule seeks a full turn at each vertex. Define the deficit $K_i=2\pi-\sum_{f\ni i} A_i^f$ and let

$$
\dot u_i=-K_i .
$$

This is an auxiliary relaxation equation with nearest-neighbor data. The right side sums to zero since $F=2V$. Fix $\sum_i u_i=0$ to remove the common scale. This scale convention cannot select an absolute time or length.

**What the rule assumes.** Flat Euclidean triangle identities and a total angle of one turn are explicit. No previous drawing, measured edge length or target speed is supplied. One interpretation is a common local distance from each vertex to the crossing on every edge it touches, and a face station equidistant from the three sides, with normal links crossing there. This prescribes tangency and additive lengths. Other geometric rules are possible. The winding theorem itself used none of these angle assumptions.

## 2. Existence, uniqueness and convergence for this rule

Differentiating the half-angle expression in a face at $j\ne i$ gives $\partial A_i^f/\partial u_j=\rho_f/(r_i+r_j)$. Common rescaling leaves angles unchanged. Hence

$$
DK=B^t C B,\qquad c_{ij}=\frac{\rho_f+\rho_g}{r_i+r_j},
$$

where $f,g$ meet at $ij$. The derivative is symmetric. Thus $K$ is a gradient on log-radius space, for example of the potential $`U(u)=\int_0^1 u^t K(su)\,ds`$. Its Hessian is positive definite on the zero-sum subspace by connectivity. We show the potential cannot escape to a finite infimum at infinity.

On any nonconstant ray $u=tv$ as $t$ grows, each triangle assigns its whole limiting angle sum $\pi$ to vertices minimizing $v$ on that face. Indeed $\rho_f^2\le r_{\min}r_{\text{middle}}$ when the three radii are ordered. For the middle vertex strictly above the minimum the half-angle tends to zero. The same holds at the largest if it is alone above two equal minima. Only the sum matters for tied minima. Therefore

$$
\lim_{t\to\infty} v^t K(tv)
=\pi\left(2\sum_i v_i-\sum_f\min_{i\in f}v_i\right)>0 .
$$

To see strictness subtract the global minimum from $v$ without changing the expression. Integrate over the upper level sets $S$ of the shifted vector. At each intermediate level the integrand is $2|S|-f(S)$ with $f(S)$ the number of faces wholly in $S$. For a proper nonempty subset it is positive. The induced simple toroidal graph has $e(S)\le3|S|$. One proof removes isolated vertices and leaves until minimum degree two, thickens the remaining drawing, and uses Euler characteristic zero. Complementary components have Euler characteristic at most one and each has at least three boundary edge occurrences since the graph is simple and has no leaves. Thus $0\le |S|-e(S)+2e(S)/3$ on the remaining graph. Restoring removed vertices preserves the bound. Since $3 f(S)\le 2 e(S)$, equality $f(S)=2|S|$ would propagate across every edge of every included face, filling the connected dual and contradicting properness.

Convexity makes directional derivatives along each ray nondecreasing. Each zero-sum unit direction thus has positive derivative at some finite radius, also on a neighborhood of that direction. A finite cover of the unit sphere supplies a common radius and positive lower bound beyond it. Hence $U$ is coercive there. The unique minimizer $`u_*`$ has $K=0$. The flow remains in a compact convex sublevel, where the zero-sum Hessian has a positive lower eigenvalue. Contracting the squared distance to $`u_*`$ gives exponential convergence for this fixed web and initial condition. No rate uniform across webs follows.

## 3. Why the speeds match

At equilibrium all angles close. Gluing the triangles gives a flat oriented torus. Its universal cover develops to the plane. In detail the compact locally Euclidean surface is complete, its simply connected flat cover is the Euclidean plane, and free orientation-preserving deck motions must be translations because every nontranslation orientation-preserving plane isometry has a fixed point. Let $L$ be the two independent period vectors as rows with $A=\det L>0$.

Join the face incenters. Their perpendicular feet on a shared edge coincide because both are at distance $r_i$ from the same endpoint. The dual link length is $\rho_f+\rho_g$. For a matrix $Z$ of developed original edge vectors, dual vectors are therefore $`Z_*=\pm CZJ`$, where $J$ rotates by a quarter turn. Both sets of differences close around faces. Closure of each makes the other harmonic for $C$ and $C^{-1}$. In particular $Z=HL$ and $`Z_*=H_*L`$ with the common periods of [the winding theorem](Winding.md).

The crossing pairing gives $`Z^tZ_*=\pm L^tJL=\pm A J`$. Substitute $`Z_*=\pm CZJ`$ and use positivity to choose the sign. Thus

$$
Z^t C Z=A I,\qquad G=A L^{-t}L^{-1},\qquad \det G=1.
$$

The geometric rule has selected **exactly the conductance matrix in the derivative of the angle deficits**. It also equals the conductance obtained by requiring the exact flux of every affine field across the dual link at unit conductivity. A change in potential along an edge equals the component of the gradient along that edge times its length. Multiply that gradient component by the perpendicular interface length to get the flux. Their ratio gives $c_{ij}$, and exchanging the roles gives $1/c_{ij}$. Identifying these response coefficients with the physical wave stiffnesses is a distinct hypothesis.

Use the mass of each face and of each dual cell under one uniform area density. In unit density the two assignments are

$$
m_f=\rho_f\sum_{i\in f} r_i,\qquad m_i=\sum_{f\ni i}\rho_f r_i .
$$

Both sum to $A$. Thus with equal overall coefficients both fields have squared acoustic form $p^tL^{-t}L^{-1}p$. The common shape and speed follow without a fitted multiplier. Only the totals enter this leading result. It therefore cannot recover the individual masses. Changing the total density in one field alone immediately breaks speed equality.

At equal radii $c=1/\sqrt3$ and a vertex has twice the mass of a face. Relative to unit couplings and unit masses these changes give a factor of six between the two bare squared-frequency scales, consistent with the independent regular count.

## 4. A stopping rule for bounded accuracy

There is no need to assume infinitely many relaxation steps for a tolerance claim. Suppose at the current zero-mean $u$ there is a certified positive lower bound $\lambda$ for the least eigenvalue of $DK(u)$ on the zero-sum subspace. One crude choice for $n$ sites is $2\min c_e/(n-1)^2$, by bounding each squared difference along a simple path and summing over all unordered site pairs.

For $`\|u'-u\|_2\le h`$, each radius changes by a multiplicative factor between $e^{-h}$ and $e^h$. The inradius is increasing in each radius and homogeneous of degree one, so it has the same bounds. Therefore each $c_e$ changes by at most a factor $e^{2h}$ in either direction. If

```math
\|K(u)\|_2 < h e^{-2h}\lambda,
```

the outward derivative of $U$ is positive on the boundary of this ball in the zero-sum subspace by integrating the Hessian along each radius. The minimizer lies inside it. The variational formula for $G$ transfers the same multiplicative bounds to its quadratic form. In two dimensions $\det G(u)$ lies between $e^{-4h}$ and $e^{4h}$ because $`\det G(u_*)=1`$. With reciprocal weights, equal mass totals and common clock this bounds the squared-speed ratio to that same interval even before exact equilibrium. It does not require assigning actual Euclidean positions to a web with residual curvature. The bounds require certified input errors for an experimental or computer-assisted proof.

## 5. What was run, and what is still missing

[The solver](../../papers/relay-2026-12-28c/Inside-R331/packing.py) uses Newton steps with a line search and a pinned potential, then removes the mean. It solves the same stationary equations. It does not simulate the local flow. On all thirty 1,600-site meshes the residual norm was below $10^{-12}$ after five Newton steps and both the determinant error and maximum entrywise paired-form difference were below $10^{-10}$. The largest within-web radius ratio was about 110. Accommodating that range is an additional practical cost. [Report](../../papers/relay-2026-12-28c/Inside-R331/packing.txt)

A dissipative relaxation is an extra law. A finite closed unitary evolution preserves distances between full states. It cannot literally contract all initial states to a single state of the whole room. One must explain any hidden records, dissipation, restricted initial conditions or finite window of approximate equilibration. The wave generator in [the finite test](Tones.md) works once the weights have been set. It has yet to account for setting them. No result here selects spin, three spatial dimensions, curvature dynamics or physical gravity.
