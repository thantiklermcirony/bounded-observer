# The smallest matter geometry consistent with the observations

**R62 · Local inverse problem in Einstein gravity**  
[Guide](README.md) · [Remote launch](Launch.md) · [Recovering the two control directions](Median/README.md) · [Four independent directions](Rank/README.md)

Suppose the observer can determine the curvature of spacetime throughout a small open region. What would it take for that record to be explained by a set of massless scalar fields, with their interactions specified entirely by a metric on their possible joint states?

There is an exact local test. There is also a trap. With enough independent fields the apparent success of fitting their equations to the same gravitational observations can be automatic.

## 1. What is assumed

Let $g$ be a smooth four-dimensional spacetime metric of signature $(-+++)$ on an open patch. Take $8\pi G=1$ and zero cosmological constant. Assume for this test that the only gravitating matter is a wave map $X$ into a Riemannian target $(P,H)$. The matter Lagrangian density relative to volume is $-\tfrac12 g^{ij} H_{ab}(X)\partial_i X^a\partial_j X^b$. This hypothesis excludes a scalar potential, unknown extra stress, nonminimal couplings and indefinite target metrics.

Write

```math
 Q=\mathrm{Ric}(g),\quad
 T=X^*H-\tfrac12\mathrm{tr}_g(X^*H)g .
```

Trace reversal of the Einstein equation gives $`Q=X^*H`$. Positivity below concerns $Q$ as a bilinear form on **all** vectors. It cannot be tested just by diagonalizing the Lorentzian endomorphism $g^{-1}Q$ as though it were a symmetric matrix in an ordinary positive inner product.

## 2. Local recognition and uniqueness at minimum dimension

Suppose $Q$ has constant rank $m>0$. The following two statements are equivalent after restricting to a small neighborhood.

1. This spacetime solves the stated Einstein–wave map system for some $m$-dimensional target and a map of rank $m$.
2. $Q$ is positive semidefinite and for every vector field $V$ in its kernel,
$$
 \mathcal L_V Q=0 . \tag{1}
$$
The target metric on the observed patch is then unique up to local isometry. No smaller positive target can work. The equality tests how the entire bilinear form changes along an invisible direction. A zero eigenvalue alone does not imply it.

**Proof.** Positivity of $H$ gives $\ker Q=\ker dX$ and $`\mathrm{rank}\, Q=\mathrm{rank}\,dX`$. Flow along $V$ preserves $X$ and hence $Q$. This argument applies even to a larger target. Conversely, for kernel fields $V,W$,
$$
 0=(\mathcal L_V Q)(W,Y)=-Q([V,W],Y)
$$
for every $Y$. The kernel is involutive. In local coordinates $(y,z)$ adapted to its leaves, $Q$ contains only $`dy\,dy`$ terms, and (1) makes their coefficients independent of $z$. Those coefficients form a positive metric $H(y)$, and $X(y,z)=y$ has the required pullback.

There is a dynamical requirement left. Define $`\tau_g X=\mathrm{tr}_g\nabla dX`$ with the source and target Levi-Civita connections. Metric compatibility and the symmetry of $\nabla dX$ give
$$
 \nabla^i T_{ij}=\langle\tau_g X,\partial_j X\rangle_H.
$$
In differentiating the first term, the derivative on $\partial_j X$ cancels the derivative of the trace term. The left side vanishes by the contracted Bianchi identity since $T$ is now the Einstein tensor. Because $dX$ is onto, $\tau_g X=0$. This is exactly the wave map equation. The divergence calculation is the familiar stress identity for maps, valid here with the Lorentzian trace.

Any second minimal representation is constant on the same local leaves. It therefore factors through the same $y$ by a local diffeomorphism, and equality of pullbacks makes that diffeomorphism an isometry. The lower bound on dimension follows from rank. At constant rank zero one has vacuum with a constant map. No conclusion across a rank change is assumed.

A higher-dimensional target can contain this measured metric as an immersed submanifold. Its unvisited normal geometry is generally not determined, and the normal wave map equation is an extra condition on such an immersion. Conversely failure of positivity or (1) rules out every regular positive wave-map-only realization, even a larger one.

## 3. The danger of fitting the answer afterwards

When $Q$ is positive definite of rank four, (1) imposes nothing at all. One can take the same coordinate patch as the target, give it the Riemannian metric $H=Q$ and choose the identity map. The equations are then satisfied. This is an exact construction. It has no claim to predict the observations from which it was built.

For example the local product of a time interval with a round three-sphere, $g=-dt^2+d\Omega_3^2$, has $Q=2d\Omega_3^2$. Here $m=3$ and the kernel is time. The minimal target is a round sphere of sectional curvature $1/2$. The data do not determine an arbitrary extension of the target into extra dimensions. In a spatially flat expanding patch $g=-dt^2+t^2 d\mathbf x^2$ with $t>0$ one again finds $Q=2d\mathbf x^2$ with time kernel, now flat. Both pass. In contrast the flat slicing $g=-dt^2+e^{2t}d\mathbf x^2$ has $Q=3g$ and fails the positivity test under the stated zero cosmological constant.

The observer's question should therefore be which **independently specified** laws survive the observations. In this package we require the same two-dimensional base and transport law over repeated preparations. The [three-direction test](Median/README.md) extracts a base curvature if a unit symmetry exists. The [four-direction calculation](Rival/README.md) makes a different restriction on the target metric. The unrestricted fit above does not guarantee either structure.

## 4. Which object is measured?

When $m=3$, on any three-dimensional slice transverse to the kernel, the **restriction of spacetime Ricci** is a positive metric $q$. Its intrinsic geometry is locally that of $H$. It generally differs from both the induced spatial metric of the slice and that spatial metric's own Ricci tensor. At $m=4$ use all four directions of $Q$ as a positive metric in their own right. At $m=2$ a transverse two-surface already measures the metric of the two independent fields. Its identification as the geometry of specific controls requires knowing which fields were active.

Finite sampling cannot certify a differential identity exactly on a continuum. The [meter analysis](Meter/README.md) treats finite errors for curvature extraction conditional on the class, scale and derivative bounds. Both the class and its operational calibration need independent checks.
