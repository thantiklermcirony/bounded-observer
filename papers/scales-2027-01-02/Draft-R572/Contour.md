# What a finite scale measurement would see

**R572 · Conditional prediction and an obstacle.** The model is the periodic flat strictly Delaunay case of [the index theorem](Global.md). Here we specify a convergent integral and what is measured in it. The first finite-scale correction below is a property of a stiffness eigenvalue. There is no assumed time or claim of a new particle.

## 1. Choose an integration rule

On $Q=\mathbb R^E/\ker K$ write $H=\mathbf1^\perp$ in vertex coordinates. With $C$ from [the scale calculation](Conformal.md), set

```math
W=\{x\in Q:C^\top Kx=0\},\qquad Q=CH\oplus W .
```

The scale restriction $C^\top KC=c_d L$ is positive on $H$, where the graph Laplacian has energy $\sum_e w_e(\Delta_e u)^2$ with $`w_e=|e^*|/\ell_e`$. The [inertia](Global.md) makes the complementary form negative definite. The real coordinate of $x$ in $H$ is $(c_dL)^+ C^\top Kx$, with $+$ the Moore–Penrose inverse. This is unchanged by adding any null variation. It depends on the web through the projection.

For the formal weight $\exp(K[x,x]/2)$ the real integral diverges when $N>1$. As an **extra choice**, rotate precisely the scale amplitudes, $x=iCu+y$ for $u\in H,\ y\in W$ real. Extend $K$ complex bilinearly. The exponent becomes

$$
-\tfrac12 c_d u^\top Lu+\tfrac12 K[y,y] .
$$

The oriented volume form acquires $i^{N-1}$. In a fixed real volume basis on $Q$ the integral is $i^{N-1}(2\pi)^{\dim Q/2}/\sqrt{|\det K_Q|}$, using compatible orientation. Indeed the real change-of-basis determinant cancels against its square in the transformed Hessian determinant. The phase cancels in ratios at fixed $N$, even across allowed changes of connectivity. It need not cancel between different $N$. Choosing the opposite rotation conjugates it. Reversing the sign in the exponent changes which subspace needs rotation. Null modes, their volume and any normalization across different edge counts need separate prescriptions.

For historical context see [Gibbons, Hawking and Perry](https://doi.org/10.1016/0550-3213(78)90161-X) on the conformal factor. There is no convergent original real integral here from which a unique contour has been deduced. A microscopic law selecting a contour or a different measure could change the interpretation.

## 2. A test using only retained differences

Read the **real coefficient of the rotated scale amplitude** $u$. For a contrast $b$ with $\mathbf1^\top b=0$, the normalized Gaussian gives

$$
 \mathrm{Var}(b^\top u)=\frac1{c_d}b^\top L^+ b .
$$

Thus the variance of $u_i-u_j$ is the network effective resistance divided by $c_d$. A common overall coupling in the exponent cancels in ratios. The claim depends on which coordinate is read. Reading the original complex coordinate $iu$ would change a bilinear second moment by a minus sign. Observing a raw edge also involves $W$.

Retain a nonempty proper set $A$ of vertices and forget $B$. Pin one retained vertex to remove constant shifts, an equivalent gauge for differences. The hidden block of $L$ is positive definite because a field vanishing on $A$ with zero energy vanishes everywhere. Completing the square gives the unpinned effective matrix on $A$,

$$
 L_{\rm eff}=L_{AA}-L_{AB}L_{BB}^{-1}L_{BA}.
$$

It has zero row sums. Its energy is the minimum of the full energy over extensions. Gaussian integration adds only an amplitude-independent factor. Every retained contrast has exactly the same variance computed with $L_{\rm eff}^+$ as with $L^+$. In general elimination creates new couplings. Merely deleting the hidden vertices would give a different prediction.

## 3. The first correction to a smooth reading

Let $V$ be the physical volume of one period. Write $p_e$ for the physical edge vector in a chosen orientation including any lattice shift. Then

$$
 \sum_{j\sim i} w_{ij}(p_j-p_i)=0,\qquad
 \sum_e w_e p_e p_e^\top=V I .
\tag{1}
$$

The first is the vanishing area-weighted outward normal of the Voronoi cell around $i$. For the second integrate $(x-p_i)n^\top$ over each cell boundary. Divergence gives the cell volume times $I$. On each shared facet the two integrals combine to $`|e^*|p_e p_e^\top/\ell_e`$. This works across seams by translation, and includes loops as two incidences. Equivalently, any constant imposed gradient has energy $V$ times its squared norm, and adding a periodic correction cannot lower it because the cross term vanishes by local balance. The Euclidean metric is used in obtaining (1).

Choose a physical unit direction $\nu$, $a_e=\nu\cdot p_e$. In the Bloch matrix $L(t)$ use the energy $\sum_e w_e|e^{ita_e}v_j-v_i|^2$. This is the physical plane-wave basis, unitarily equivalent to placing phases only on seams. Give all vertex amplitudes equal norm weight. Let $\lambda(t)$ be the least eigenvalue of $c_d L(t)$. Define

$$
 m_i=\tfrac12\sum_{e\ni i} w_e a_e^2,\qquad
 r=m-(V/N)\mathbf1 .
$$

The incident sum counts both ends of a loop. The following expansion holds for each fixed mesh,

$$
\boxed{\displaystyle
 \lambda(t)=\frac{c_d V}{N}t^2
 -\frac{c_d}{N}\left(\frac1{12}\sum_e w_e a_e^4+r^\top L^+ r\right)t^4
 +O(t^6).}
\tag{2}
$$

In particular the coefficient of $t^2$ is independent of direction, whereas the coefficient of $t^4$ is **strictly negative** and can depend on direction. A smooth quadratic law overestimates the lowest stiffness. In fact for any $t\ne0$ the constant trial vector gives the strict upper bound $\lambda(t)< c_d V t^2/N$ by $`2(1-\cos z)<z^2`$ for nonzero $z$ and (1).

**Proof.** Let $q=\mathbf1/\sqrt N$ and project perpendicularly to $q$ with $\Pi$. The zero eigenvalue is simple. The matrix is analytic in $t$ and conjugation sends $t$ to $-t$, so this eigenvalue is analytic and even locally. On the constant block,

$$
 q^\dagger L(t)q=\frac1N\sum_e 2w_e(1-\cos(ta_e)).
$$

The mixed column has no term linear in $t$ by (1), and $\Pi L(t)q=t^2 r/\sqrt N+O(t^3)$. On $q^\perp$, the inverse of the compressed $L(t)-\lambda(t)/c_d$ tends to $L^+$ there. The scalar Schur complement subtracts $t^4 r^\top L^+r/N$ to fourth order. Evenness removes odd terms, giving (2). For $N=1$ the mixed block is empty. At least one $a_e$ is nonzero by (1), so even a perfectly balanced mesh cannot remove the fourth-order effect.

## 4. Checks and possible failure

[The test](response.py) builds four irregular webs and computes the variance independently from the scale restriction of the angle Hessian, a pinned solve and the three-vertex reduced network. It checks both identities in (1), then tests (2) along five directions per web. There is no fitted stiffness. At $t=0.06$ the relative error in the leading correction is below 0.002 on all twenty trials. At $t=0.01$ the quadratic prediction alone is within $2\times10^{-5}$ in relative units. On the 13-site four-dimensional example the predicted relative fourth-order coefficient ranges from 0.020027 to 0.028465 in the chosen units. [Transcript](response.txt).

A higher precision test on a purported instance of this model can compare each coefficient directly against the independently measured geometry. An opposite quartic sign in the small-wave limit would contradict these assumptions taken together. An experiment would first have to identify the scale coordinate, vertex norm, couplings and the physical scale of the web independently. Replacing the norm by vertex volumes, interpreting stiffness as speed, or fitting a new mesh separately to each reading changes the question. The tests here are synthetic.

An [independent rational test](quartic.py) expands the characteristic determinant directly through fourth order on 42 balanced graphs, including loops. These isolate the spectral algebra from the geometric balance hypothesis. On two vertices take the oriented edges with (weight, projected step) equal to (2, 1) and (1, −2) and a self-loop (3, 2) at the first. The linear flux cancels, the moment is 18 and the relaxation term is 12. After removing the overall factor the expansion is $9t^2-(35/4)t^4+O(t^6)$. [Exact output](quartic.txt).
