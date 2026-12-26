# A local signal selects the mass shell

**Daniel John Murray · The Bounded Observer · R224 · Analytical draft for independent review**

[Guide](README.md) · [Signal lemma](Signal.md) · [Visibility](Visibility.md) · [Assumption tests](Limits.md)

Can the same matter do three jobs? It must scatter, admit a stable ground state for moving detectors, and appear in a local response. Here is a conditional result in any spatial dimension $d\ge2$. No shape is assigned in advance to the set of limiting velocities. The record has additive coordinates and a pairing with translations. No rotation symmetry, light speed, mass formula, two-way exchange of motions or particle creation channel is supplied.

## 1 · Inputs

**A. A band and its comparisons.** Write $X(p)=(p,E(p))$ for one species, $p\in\mathbb R^d$, with $E$ of class $C^5$ on the whole chart and Hessian $H_p>0$. Totals add. A comparison is a continuous bijection of this graph acting on each participant separately. It preserves equalities of two-particle totals locally around every momentum. A dense set of the local elastic relation suffices. This is a requirement on an entire table, much stronger than seeing a handful of collisions.

At one preparation $a$, in each of $d$ linearly independent directions $k$, there are such comparisons sending it to $a+t_j k+o(t_j)$ in momentum, $t_j\downarrow0$. The return image of that new state is unrestricted. The comparisons may vary with $j$.

**B. One ground state for the packet motions.** Pair momenta $y=(k,e)$ with displacements $x=(-r,t)$ by $y\cdot x=et-k\cdot r$. This is duality between a vector space and its dual. The tangent motion of a narrow packet has direction $n_p=(-\nabla E(p),1)$. Assume

$$
 n_p\cdot X(q)\ge0\quad\text{for all }p,q.
$$

Every excitation of the probe below also has $n_p\cdot y\ge0$ for every $p$. This is the positive-frequency condition for this ground state in all packet motions. A moving detector in a medium can fail it. An additive shift of the energy now matters.

**C. One local response.** Use a positive tempered spectral measure $\mu$ for a Hermitian observable. Put $W(x)=\int e^{iy\cdot x}d\mu(y)$ distributionally and $F(x)=W(x)-W(-x)$. Require

```math
 \mathrm{supp}\,F\subset D\cup(-D),\qquad
 D=\{x:X(p)\cdot x\ge0\ \text{for every }p\}.
```

This allows a response only where every carrier phase orders the endpoints alike, in one direction or the reverse. It speaks about a commutator. Ground-state correlations $W$ may extend beyond the signal front. No invariance of the response strengths under comparisons is required.

**D. Visibility.** The reference graph $S$ carries positive spectral weight, $\mu(S)>0$. An arbitrarily weak sharp line suffices, even superimposed on a continuum. Replacing this by a relatively open patch of $S$ on the boundary of the spectral support works too, as explained below. A smooth resonance with finite width need satisfy neither test.

## 2 · Result

Under A–D the exact band is

$$
 \boxed{E(p)=\alpha\cdot p+\sqrt{m^2+p^TGp}},\qquad m>0,\quad G=G^T>0.
$$

If the laboratory energy is also required to be bounded below, then $\alpha^T G^{-1}\alpha\le1$, by testing asymptotic rays. A finite minimum requires strict inequality. B concerns packet motions and need not include laboratory rest.

The map $y\mapsto(G^{1/2}k,e-\alpha\cdot k)$ brings the spectrum cone to the usual future cone. In the paired coordinates all the affine comparisons become **linear** Lorentz transformations. Existence of a full rotation group of actual interactions is a separate issue. The cone is already fixed if D is weakened to any nonzero response with spectral weight somewhere in the interior. The identifiable mass surface needs a link to this particular band.

The key cost is C. It ties the front to the same material whose packet velocities enter B. Together they supply a common causal and spectral ordering before the shape is known. [Relay](Relay.md) derives that ordering from a different assumption about transferring experiments across motions. See [possible failures](Limits.md).

## 3 · The cone can be built before the coordinates are fixed

Put $v_p=\nabla E(p)$ and $f(p)=n_p\cdot X(p)$. By B, $f\ge0$. At any zero, stationarity gives $H_p p=0$, hence $p=0$. If $E(0)=0$, Taylor expansion gives $f(h)=-h^T H_0h/2+o(|h|^2)<0$ for small nonzero $h$. Thus $f>0$.

The inequalities with $q$ equal to each signed coordinate vector bound every component of $v_p$. Therefore $h(k)=\sup_p v_p\cdot k$ is finite and continuous. Convexity along each ray gives $E(tk)/t\to h(k)$ as $t\to\infty$. Indeed integration gives the upper limit and the supporting plane at each $p$ gives the lower limit. The quotient decreases strictly by $f>0$ and starts at positive infinity. Thus

```math
 K=\overline{\mathbb R_{>0}S}=\{(k,e):e\ge h(k)\}=\bigcap_p\{y:n_p\cdot y\ge0\},\qquad D=K^\vee .
```

Every interior ray hits $S$ once. The velocity image is open by the Hessian test, so $K$ is pointed and each $n_p$ lies in the interior of $D$. Conversely every interior ray of $D$ is one of these. Normalize its last component to one and write it as $(-v,1)$. Its pairing with $K$ bounds $E(k)-v\cdot k$ below by a positive constant times $|k|$. Minimizing gives $v=v_p$. Norms used for compactness have no physical calibration.

## 4 · From the comparison table to homogeneity

Here are the details, including why no reverse exchange or unequal reaction count is needed.

**Affine step.** For a scalar component $u$ of the relabelled $X$, $u(p)+u(q)$ is locally constant on fibres of $(p+q,E(p)+E(q))$. Away from $p=q$ the totals map is a submersion. Smooth the continuous function of the totals in local coordinates, differentiate tangentially and pass to distributions. The result is

$$
 (v_p-v_q)\wedge(\nabla u(p)-\nabla u(q))=0 .
$$

On a smaller ball in $p$ average in $q$ against unit-integral bumps in a disjoint sub-ball. Subtract two averages. The wedge of $\nabla u(p)$ with the difference of the two averaged velocities is affine in $v_p$. Those differences can span, since the velocity image is open. The collective wedge maps are injective for $d\ge2$. Hence $\nabla u=A v_p+B$ is continuous. Substitution makes $Az$ parallel to $z$ for all small $z$, forcing $A$ scalar. Integration, uniqueness on overlaps and connectedness give $gX=LX+b$, with $L$ invertible by affine spanning and surjectivity. This recalls the argument of R223. The count never changes here.

**Control of the matrices.** Take the closure of the generated group in the invertible affine group. It preserves $S$ in both directions, hence also its closed convex hull, the epigraph of $E$. To see the hull equality, take the average over two opposite displacements from a fixed momentum. The mean energy increases continuously to infinity by strict convexity along the line. The recession cone of that epigraph is $K$, since the directional increment per unit step is bounded by $h$, and testing an infinitesimal step at all momenta gives the converse. Consequently $LK=K$ even in the presence of $b$.

For $gX(a)=X(p)$ the conormals and tangent derivatives $J$ in momentum coordinates obey

$$
 n_p^T L=\lambda n_a^T,\qquad J^T H_p J=\lambda H_a,\qquad \lambda>0 .
$$

The first relation follows from the supporting planes with inward orientation. The second follows by differentiating twice and pairing with $n_p$ to kill tangential terms.

If $p$ stays in a compact set, $L/\lambda$ and its inverse are bounded. On $K$, the forms $n_p$ are uniformly comparable with a norm by compactness on the unit section. Use $n_p^T(L/\lambda)=n_a^T$ and evaluate on a fixed basis in $K$, then reverse the calculation. Thus $J/\lambda$ and its inverse are also bounded by the graph parametrizations. The Hessian equation bounds $\lambda$ above and away from zero. Finally $b=X(p)-LX(a)$ is bounded.

**The orbit.** A sequence with converging images of $a$ now has a subsequence of maps converging to an invertible member of the closed group. The orbit is closed. It is locally a submanifold at $a$. For detail, use the closed subgroup theorem for matrix groups and the constant rank theorem on the orbit map near the identity. Any sequence of orbit points tending to $a$ yet outside this local patch has a subsequence of maps tending to a stabilizer element. Right composition by its inverse puts the subsequence in the identity chart, a contradiction. The $d$ independent limiting directions are therefore tangent vectors. This makes the orbit open at $a$, hence everywhere on itself. Connectedness gives the full graph.

The inverse transposes carry the $n_p$ rays transitively. By section 3, $D$ is homogeneous after allowing a common dilation. So is $K$. For the last assertion, one direct proof uses

```math
 B(y)=\log\int_D e^{-x\cdot y}\,dx,\qquad y\in\mathrm{int}\,K .
```

The negative gradient is an interior point of $D$, transforms by inverse transpose, and is injective since the Hessian is a positive definite covariance. For two interior $y$'s use transitivity on $D$ to match their gradients. Equivariance and injectivity match the $y$'s. No identification of the vector space with its dual was used.

## 5 · Where a flat face would contradict a signal

Suppose a proper face of $K$ contains independent $y_1,y_2$. Take a nonzero common supporting $v\in D$ annihilating them, obtained by supporting at $y_1+y_2$. In the open region where $y_1\cdot x>0$ and $y_2\cdot x<0$, neither orientation is possible in C. The entire line $x+\mathbb R v$ stays in that region.

The [signal lemma](Signal.md) now forces $\widehat F$ onto $y\cdot v=0$. This contradicts the positive spectral weight on $`S\subset\mathrm{int}\,K`$. For the boundary version of D there is also support in the interior, which is enough. So $K$ is strictly convex in the cone sense. By [Ito and Lourenço, Theorem 7](https://arxiv.org/abs/1701.05801), a proper homogeneous cone of this kind in dimension at least three is linearly equivalent to the Lorentz cone. This is the external classification step. The [four-factor alternative](Leak.md) already fails by the line argument without invoking any classification theorem.

## 6 · From the cone to the particle

A Lorentz cone by itself permits other energy surfaces inside it. In the Lorentz coordinates let $Q(y)=y_0^2-|\mathbf y|^2$. The graph is real analytic. Indeed the transitive affine action is analytic as a matrix group action, and the orbit map has full rank on the graph by section 4. Restriction to a transverse parameter slice and projection to momentum give a local analytic inverse.

The [visibility argument](Visibility.md) gives two routes.

* In a timelike region the measure is smooth along each boost flow in the sense of a finite sum of smooth densities in the flow parameter times transverse measures. A hypersurface transverse to such a flow carries zero weight there. Hence at $\mu$-almost every point of $S$, every axial boost is tangent. Their tangent span at a timelike point is the tangent plane of $Q=\text{constant}$.
* For the boundary version, the support is a union of complete future hyperboloids in the timelike region. If $Q$ varied on an open boundary patch, its image would contain an interval, putting some of those points inside the support. Thus $Q$ is constant on an open piece and, by analyticity, on the connected graph.

For the first route one more detail is essential. Any subset of a hyperboloid of zero surface measure need not give a conclusion about an arbitrary singular measure in the ambient space. Instead use the **analytic tangency functions** on $S$. The measure puts no weight on any analytic submanifold of $S$ of dimension less than $d$. At each such point some axial boost is transverse to that submanifold, and in a small flow box each orbit meets it at most once. Countably many boxes suffice. If $`Q|_S`$ is nonconstant, some first derivative in the graph chart is analytic and nonzero somewhere. Its zero set is covered by countably many regular analytic hypersurface patches in $S$. At each zero choose a lowest nonvanishing derivative of finite order and take the preceding derivative, which has a regular zero there. There are countably many derivative choices and charts. This would give the whole critical set weight zero, contradicting D. So in either version $`Q|_S=m_0^2>0`$ is constant.

The original vertical vector lies in the interior of $K$. Normalize $Q$ on it and complete the square in energy. Its orthogonal complement for $Q$ is negative definite, so $Q/Q(0,1)=(e-\alpha\cdot k)^2-k^T Gk$ with $G>0$. The future root gives section 2, with $m^2=m_0^2/Q(0,1)$. Each affine comparison preserves the cone through its linear part, so $Q(Ly)=cQ(y)$ for $c>0$. This follows by testing the pulled-back quadratic on every $(1,\mathbf u)$ with $|\mathbf u|=1$ in Lorentz coordinates. On the shell the remaining cross term $2Q(Ly,b)$, in bilinear notation, must be constant. Affine spanning gives $b=0$ and then $c=1$.

## 7 · What has changed

The earlier R223 route used reversals of motions and a count-changing channel to remove affine freedom. This route replaces those conditions with B–D. Small one-way comparisons suffice. The physical inputs are different, so neither proof subsumes the other. A local, stable observable constrains which kinematics can be attached to the apparatus. The proof leaves the masses, reaction amplitudes, forces, and the origin of the apparatus open.
