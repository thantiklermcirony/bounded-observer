# Which geometric prices can survive a change of resolution?

[Local insertion](Insert.md) · [An interference test](Flip.md) · [Code](neutral.py) · [Numerical checks](neutral.txt)

## 1. A conditional cancellation rule

One can add a site to a triangular web in a way that preserves every original angle total, as well as all static linear responses on the old sites after eliminating the new one. This uses the calibrated reading $d_0$ in [Insertion](Insert.md). It works for one face on any background. No change to the original readings is needed.

Suppose that the **total** price is required to be unchanged by these insertions and takes the form

$$
E=\mu V+\alpha\sum_i q_i+\beta Q,\qquad q_i=6-\deg(i),\qquad Q=\sum_i q_i^2 .
$$

A split puts a new site of deficit three into the web and lowers each of the three original corner deficits by one. The sum of deficits stays fixed. The change in the square is

$$
\Delta Q=12-2(q_a+q_b+q_c).
$$

On a regular triangular torus the first split gives 12. Split one of the new faces next. Its old deficits are $-1,-1,3$, so the change is 10. Invariance requires both $\mu+12\beta=0$ and $\mu+10\beta=0$. Consequently **$\mu=\beta=0$**. The linear term survives, since it is $6\alpha\chi$ at fixed topology. Even allowing a universal constant cost per insertion still forces $\beta=0$.

If two sectors contribute such prices their quadratic coefficients must therefore cancel under this extra invariance requirement. Arbitrary interactions, a dependence on the newly chosen readings, or a price outside this class can evade that inference. A fixed-radius comparison made only with every radius equal would miss the effect of recalibrating the inserted site.

## 2. Why the requirement is optional

For the specific potential with gradient $K$ in [the relaxation model](Settle.md), the difference in potential before and after a neutral split is independent of the three original readings. The chain rule gives zero derivative because each old deficit is unchanged and the center derivative is zero. With the same local potential per face and the same linear site term the shift is one universal constant, so it can be absorbed in a per-site convention. The potential need not be a physical energy.

For an independent check use the two reciprocal weighted graph Laplacians on the torus. Let $Z_P,Z_D$ be the Gaussian integrals with one coordinate fixed to zero in each graph and every remaining coordinate integrated with measure $dx/\sqrt{2\pi}$. The exponent is minus one half of the graph energy. Their values are $\tau_c(P)^{-1/2}$ and $\tau_{1/c}(D)^{-1/2}$ by the reduced matrix-tree formula. Define

$$
A=\log(Z_P/Z_D)+\frac12\sum_e\log c_e
  =\frac12\log\det G .
$$

The last equality uses [the winding theorem](R331/Winding.md). Since a single neutral insertion preserves the cost for all old boundary values on that triangular disk, it preserves the minimum cost for every winding. Thus $A$ stays fixed. At angle equilibrium it is zero for every such torus. These are Gaussian **ratios** with a chosen measure term. Two independent ordinary fluctuation systems contribute a product of partition functions. This comparison supplies no reason to replace the product by the ratio when computing a total physical energy.

In fact the original reduced Laplacian determinant is multiplied by the sum of the new spoke weights, by the scalar Schur complement with an old base site fixed. Also, a positive mass at the new site gives a detectable frequency dependence. Consequently static agreement cannot by itself establish that two descriptions are the same physical world or that all flat worlds should be equally likely.

## 3. A converse fails on a whole web

The one-face converse in [Insertion](Insert.md) might suggest that global agreement of all old static responses implies local equilibrium. Here is an exact counterexample.

Start with a regular triangular torus. Give every old vertex reading one. Split **every** face, giving all upward faces inserted reading $a$ and all downward faces reading $b$. For one original face with inserted reading $x$, define

$$
g(x)=\sqrt{\frac{x}{2+x}}\left(1+\frac4{3(1+x)}\right).
$$

The three spokes have equal weight $2\sqrt{x/(2+x)}/(1+x)$. Eliminating that center contributes half of $g(x)$ to each old edge, including the direct weight on that face. The centers do not touch one another, so reduction on all old vertices gives a uniform weight $(g(a)+g(b))/2$. In the original web it is $1/\sqrt3$.

Take $a=0.08$. The function $g$ is continuous and the desired $2/\sqrt3-g(a)$ lies strictly between $g(0.16)$ and $g(1)$. Choose $b$ in that interval giving equality, numerically $b\simeq0.281184499$. Every static response on the old sites is identical. The winding form is identical, hence so is the long-wave speed ratio at equal total masses. But neither inserted reading is the equilibrium $2/\sqrt3-1$. The largest absolute deficit in [the check](neutral.txt) is approximately **0.910128 radians**. An exploratory check initially required more than one radian and failed. The saved regression interval records the observed value. Nonzero defect follows analytically from strict monotonicity at the centers.

The old **shares** or angle totals need not be preserved by this paired change. Agreement of the reduced derivative matrices is weaker than preservation of every share under every individual split. Testing a single face at a time or using a dynamic response is therefore important.
