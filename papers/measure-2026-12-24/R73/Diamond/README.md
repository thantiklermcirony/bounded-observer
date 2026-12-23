# Which distance lets the two routes agree?

**R73 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Momentum audit](../Audit/README.md) · [A physical record](../Record/README.md) · [Smooth limit](../Bridge/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Diamond.lean) · [Compiler](Lean-log.txt)

**Conditional rigidity theorem.** Take a two-dimensional space of field values with constant curvature, an expanding family of small lightlike cells and an additive change of gravitational scale along each edge. Allow an arbitrary increasing radial cost and an independent positive radial weight in the three symmetry currents. Requiring both routes to give the same gravitational scale and all three currents to balance selects the cost, the weight and the local wave update, up to the normalizations and branch choices below.

The cost of a link of intrinsic length $\ell$ is proportional to

$$
X_q(\ell)=4S_q(\ell/2)^2,\qquad S_q''=-qS_q,\quad S_q(0)=0,\quad S_q'(0)=1.
$$

For the plane this is $\ell^2$. For unit negative curvature it is $4\sinh^2(\ell/2)$. For the unit sphere it is $4\sin^2(\ell/2)$. All have the same leading short-distance term. The result leaves the curvature free. It explains why the Euclidean cost works at leading order and when extending it to finite separations violates the two requirements.

## 1. What is assumed

Use a local space form with line element $du^2+S_q(u)^2d\phi^2$. Work on the short branch with unique midpoints. Use the [homogeneous coordinates of the audit](../Audit/README.md). Write $C_q=S_q'$ and $P=(S_q(u)\cos\phi,S_q(u)\sin\phi,C_q(u))$. For $q\ne0$ use the bilinear form

$$
[P,Q]=q(P_1Q_1+P_2Q_2)+P_3Q_3.
$$

Then $[P,P]=1$ and $[P,Q]=C_q(\ell)$ by rotating or boosting the first point to the pole. Hence $X_q(\ell)=2(1-[P,Q])/q$. For $q=0$ use affine coordinates with third component one. In that case $X_0$ is ordinary squared separation. The variable $X=X_q(\ell)$ is a strictly increasing parametrization of small lengths. Using it in an unknown function makes no initial choice of cost.

A diamond has bottom $S$, sides $L,R$ one time step later, and top $N$. Assume the following on an open set of small triples, including the symmetric tests below.

- An oriented edge has positive time multiplier times $f(X)$. The same $C^1$ profile applies on all four edges. Take $f(0)=0$, $f$ strictly increasing and $f'(0)>0$. Derivatives at zero can be taken by a local extension. The lower to upper multiplier ratio is $\lambda>0$.
- The conserved quantities are the three components of an antisymmetric tensor, each edge carrying a positive time multiplier times $w(X) P\wedge Q$. Here $w$ is positive and $C^1$. The lower to upper multiplier ratio is $0<\rho<1$.
- The update is continuous near the symmetric triples, uses the nearby sheet, and works for arbitrary sufficiently close input points. The two routes have equal cost and the incoming **sum** of currents equals the outgoing sum. No specific stencil coefficient, action principle or midpoint rule is inserted.

The current assumption has content. If a two-endpoint current takes values in the homogeneous bivector space and transforms under all target isometries including reflections, reflection fixing the two points leaves only their wedge direction invariant. Indeed, in a basis consisting of their span and the reversed transverse direction the other two wedge components change sign. Isometries relate ordered pairs of the same distance, so the remaining coefficient depends only on that distance. In the flat affine representation the three components include two translation currents. This motivates the ansatz. Conservation and use of this representation are extra physical inputs.

Here are the two equations. Use $a,b,c,d$ for the values of $X$ on $SL,SR,LN,RN$ in that order.

$$
\lambda(f(a)-f(b))=f(d)-f(c), \tag{1}
$$
$$
\rho S\wedge(w(a)L+w(b)R)=(w(c)L+w(d)R)\wedge N. \tag{2}
$$

## 2. The ordering argument forces constant current weight

For independent homogeneous $S,L,R$ expand $N=\alpha S+\beta L+\gamma R$. The $S\wedge L$ and $S\wedge R$ components of (2) imply

$$
\rho w(a)=-\alpha w(c),\qquad \rho w(b)=-\alpha w(d).
$$

In particular $w(a)w(d)=w(b)w(c)$. If $`a<b`$, (1) implies $`d<c`$. A strictly increasing weight would make the left product smaller, a strictly decreasing one larger.

This reasoning must test **each** length locally. Fix any interior $x$ of the claimed small interval. Put $L,R$ symmetrically at squared chord $x$ on opposite sides of $S=M$. Then $a=b=x$, so $c=d$. The incoming current vanishes. The outgoing current now forces $N$ parallel to $L+R$, hence $N=M$ on the nearby branch. Move $S$ slightly towards $L$ and also off the line, keeping $L,R$ fixed. The triple is independent, $`a<b`$, and all four costs approach $x$. If $w'(x)\ne0$, continuity of the derivative gives a neighbourhood of strict monotonicity, contradicting the product identity. Thus $w'=0$ throughout the tested interval.

This step uses two independent internal directions and symmetry tests at every stated radius. A one-axis observation law alone supplies neither. [Lean](Diamond.lean) checks the component identity, reversal, local monotonicity contradiction and mean-value argument in **weightFlat**, conditional on the close tests just constructed.

## 3. The forced update

With constant weight (2) gives

$$
(L+R)\wedge(N+\rho S)=0.
$$

Let $M$ be the normalized midpoint of $L,R$. Write $L=C_V M+V$, $R=C_V M-V$ and $S=C_W M+W$ for tangent vectors at $M$, with $C_V=\sqrt{1-q|V|^2}$ and similarly for $W$. The positive branch yields

```math
\boxed{N=\sqrt{1-q\rho^2|W|^2}\,M-\rho W.} \tag{3}
```

The flat limit reads $N=(1+\rho)(L+R)/2-\rho S$. Thus the midpoint description follows from current balance. The step is injective in $S$ for fixed $L,R$ on its regular domain, with inverse tangent map $W=-W_N/\rho$.

## 4. Why the cost is forced too

Fix $W$ with $r=|W|>0$. Vary $V$ along $W$ through zero, setting $z=2W\cdot V$. With $X(r)=2(1-\sqrt{1-qr^2})/q$ and $X(r)=r^2$ when flat, the four link values have the form

$$
a=A(z)-z,\quad b=A(z)+z,\quad c=B(z)+\rho z,\quad d=B(z)-\rho z .
$$

The functions $A,B$ are smooth and even near zero with $A(0)=X(r)$, $B(0)=X(\rho r)$. For example $A=2(1-C_W C_V)/q$ on curved targets. Differentiating (1) at zero gives

$$
\lambda f'(X(r))=\rho f'(X(\rho r)).
$$

Let $r\downarrow0$. The nondegenerate normalization forces $\lambda=\rho$. Iteration of the identity now gives $f'(X(r))=f'(0)$ because $\rho^n r\to0$. Integration and zero cost at coincidence prove $f(X)=f'(0)X$ on the interval. Conversely the four expressions above with arbitrary tangent directions give $d-c=\rho(a-b)$, so the selected cost satisfies (1).

The [Lean theorem **costShape**](Diamond.lean) starts after matching the time ratios. It takes these symmetric perturbation identities and the radial range as hypotheses, differentiates, proves contraction of the arguments and obtains the normalized cost. The geometric reduction, symmetry assumptions and matching of time ratios are paper arguments.

## 5. Existence on every subsequent diamond of the experiment

Assume both incoming intrinsic lengths are at most $D$, with $D<\pi/(2\sqrt q)$ for a sphere. The short midpoint $M$ is within $D$ of $S,L,R$. For the first assertion the ball of radius $D$ around $S$ is geodesically convex. This follows on a sphere by normalizing positive combinations of the endpoints, on a hyperboloid by normalizing future combinations, and on the plane by linear interpolation. On the sphere the normalization increases the positive inner product with the center. On the hyperboloid it decreases the corresponding hyperbolic cosine. The other two distances equal half the length $LR$.

Geodesic reflection of $S$ about $M$ exchanges the roles of $L,R$ and preserves distances. Both that reflected point and $M$ therefore lie inside the balls of radius $D$ around each side. Formula (3) places $N$ on the connecting geodesic between them. Its two distances are again at most $D$. The edge bound propagates indefinitely under these hypotheses. [Record](../Record/README.md) uses $D=0.1$ and alters the material clock at the write event, leaving this wave update intact.

## 6. How to defeat the theorem

**No expansion.** If $\lambda=\rho=1$, the reflected point exchanges the two costs exactly. Every increasing profile works. The static sphere reflection is already present in Section 3 of [Brzeźniak and Jendrej, Statistical mechanics of the wave maps equation in dimension 1+1](https://arxiv.org/pdf/2206.13605#page=11). Their convergence result refers to their equation. The [expanding smooth-data estimate](../Bridge/README.md) has a different proof and scope.

**No current test.** In the plane take $f(x)=x+2x^2$ and $N=M-kW$. For $|W|^2=1/50$, $|V|^2=1/100$, $\rho=\lambda=3/4$ the route equation holds for the unique positive solution

$$
k[1+4(k^2|W|^2+|V|^2)]=\rho[1+4(|W|^2+|V|^2)].
$$

It lies between 0.771 and 0.773. On a curved target a different solution uses $f(x)=x-qx^2/4=S_q(\ell)^2$ and $k\sqrt{1-qk^2|W|^2}=\rho C_W$. For small data that root exists near $\rho$. It violates constant-weight current balance. Even taking weight $w=f'$ leaves a transverse current defect proportional to $2q(W\cdot V)(\rho+k^2) W\wedge V$. The [symbolic and interval checks](results.txt) exhibit both failures.

What survives is a local selection result inside a specified family. The theorem does not determine the target dimension, curvature, spacetime expansion law, symmetry content, vacuum, or a unique universal dynamics. No claim of priority over the mathematical literature is needed for the test.
