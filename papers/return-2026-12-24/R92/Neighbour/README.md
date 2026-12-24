# Is the light-speed mode safe near the expanding solution?

[Overview](../README.md) · [Medium](../Medium/README.md) · [Signal speeds](../Sound/README.md) · [Exact replay](check.py) · [Results](results.txt)

**The original medium admits faster-than-light characteristics arbitrarily close to its locked state.** A small axial stretch suffices. With any positive dust component, a slightly slower phase clock also suffices.

There is a local repair that leaves the locked solution, stress and linear waves unchanged. In the precise strain and rate variables below, order four is necessary and sufficient among additions starting at order three. This is a classical statement about principal wave speeds. It supplies neither a preferred nonlinear action nor a cutoff or a quantum completion.

## 1 · The added interaction

Use the notation of [Medium](../Medium/README.md). At a point choose orthonormal material and spacetime axes, with metric signature $-+++$. Assume $b>0$, $D,F\ge0$ and $W=D b^3+4F b^4/3>0$. Denote the radiation fraction of enthalpy by $f=4F b^4/(3W)=3c_a^2$ throughout this note. This local symbol is distinct from the clock inertia ratio in Sound.

Define dimensionless deviations

```math
d=y/b-1,\qquad
w=b^{-1}B^{-1/2}(\partial\chi\cdot\partial\alpha),\qquad
S=\mathrm{dev}(B/b^2),\quad
P=w^\top w=Y^2/b^2,\quad R=\mathrm{tr}\, S^2.
```

Here $\mathrm{dev}$ subtracts a third of the trace times the identity. The equality for $P$ follows by projecting onto the three spatial gradients in the material rest frame. The lock is $d=w=S=0$. The proposed Lagrangian and one successful correction are

$$
\mathcal L_0=-\rho+W\left(\frac{d^2}2-\frac P4-\frac{5-3f}{48}R\right),
$$

$$
\boxed{\displaystyle
\Delta\mathcal L=W\left[
\frac{5+3f}{16}d^3-\frac{1+f}{8}dP
+\frac{7f-15}{96}dR+(d^2+P+R)^2\right].}
$$

The first two variations of the addition vanish everywhere on lock. **The homogeneous dynamics off lock do change.** For isotropic, comoving data with $P=R=0$, the phase momentum per proper volume changes from $Wd/b$ to

$$
\frac Wb\left[d+\frac{3(5+3f)}{16}d^2+4d^3\right].
$$

Even the cubic piece alone changes the momentum. A quantization using the original quadratic homogeneous law therefore needs a separate justification for any state sampling nonzero deviations. The same classical linearized cone does not fix the quantum dynamics.

## 2 · A null test for signal speeds

Work in the material rest frame with $\partial_i\chi^I=A^I_i$ and $\partial_0\chi=0$. Use a rank-one gradient perturbation $s(Au,b\gamma)\otimes(-v,e)$ for field order $(\chi,\alpha)$, unit spatial direction $e$ and speed $v$. Let $H_v$ denote the second derivative of the Lagrangian in $s$ at zero divided by the unperturbed $W$. Write $\sigma=e\cdot u$ and $u_\perp=u-\sigma e$.

On lock the result for either action is

$$
H_v=\left(\frac{v^2}2-\frac{5-3f}{12}\right)|u_\perp|^2+
\left(\frac{v^2}2-\frac49\right)\sigma^2
-\frac v3\sigma\gamma+\left(v^2-\frac12\right)\gamma^2 .
$$

The longitudinal determinant is $(v^2-1)(v^2-4/9)/2$. The transverse squared speed is $(5-3f)/6$. The kinetic matrix is positive and the zero-frequency matrix negative, uniformly in direction and $0\le f\le1$. These strict signs persist locally.

For these signs, causality of the frozen symbol is equivalent to $H_1\ge0$ in all directions and polarizations. Reversing $e$ covers $H_{-1}$. For each fixed polarization the upward quadratic in $v$ has one root on each side of zero. Nonnegative values at both ends of $[-1,1]$ exclude any roots outside. Conversely a negative null value implies a zero eigenvalue beyond that endpoint by continuity. Reality and diagonalizability follow by linearizing the symmetric pencil $v^2K+vM-N$ with positive $K,N$. The symmetric block matrix with rows $(-M,\sqrt N)$ and $(\sqrt N,0)$ has positive generalized mass $\mathrm{diag}(K,I)$.

At $v=1$ the only null line has $u=\sigma e,\ \gamma=\sigma/3$. Take $\sigma=1$. In aligned axes the first variation of the uncorrected null test at this polarization is

```math
H_1=\frac49(1-f)d-\frac49(1+f)w_1+
\frac{7f-15}{18} S_{11}+O\big((|d|+|w|+\|S\|)^2\big).
```

Thus either $w_1>0$ or $S_{11}>0$ alone suffices at arbitrarily small size. A volume-preserving axial strain may use $B/b^2=\mathrm{diag}(e^\epsilon,e^{-\epsilon/2},e^{-\epsilon/2})$. For $w=S=0$, put $\gamma=1/3+g$. The exact uncorrected result is

$$
H_1=\frac{g^2}2+\frac{1-2f}3dg+\frac{4-3f}{18}d^2+
\frac49(1-f)d .
$$

Minimizing in $g$ gives $(1-f)d[8+(3+4f)d]/18$. This is negative for $`-1<d<0`$ and $f<1$. The pure radiation limit keeps a zero on this particular slice.

## 3 · Why stopping at cubic order fails

Consider all rotationally invariant corrections exactly homogeneous of degree three in $(d,w,S)$, with arbitrary smooth coefficients depending on $b$. Their general form after division by $W$ is

```math
a d^3+c dP+j dR+p\,w^\top S w+l\mathrm{tr}\, S^3 .
```

These exhaust the scalar contractions of a scalar, a vector and a symmetric traceless tensor at degree three. Antisymmetric contractions vanish. This notion of degree fixes the nonlinear variables. A nonlinear change of strain coordinates can hide higher terms in an apparently cubic formula.

For a nonnegative null test through a two-sided neighborhood, every first variation at the null line must vanish. The derivatives of $(d,w,S)$ in that wave direction are $(-2/3,4e/3,2\mathrm{dev}(ee^\top))$. Contracting twice with the cubic and canceling §2 gives

$$
a=\frac{5+3f}{16}-4p-3l,\qquad
c=-\frac{1+f}8+2p,\qquad
j=\frac{7f-15}{96}+\frac23 p+\frac32 l.
$$

These identities must hold for nearby $b$ as well. Test the axial path

```math
d=hD_1,\quad w=h(-2D_1+r)e,\quad
S=h\,\mathrm{diag}(-2D_1,D_1,D_1),\quad
u=e,\quad\gamma=1/3+h g .
```

Here $D_1,r,g$ are arbitrary real numbers. The trace part of $B/b^2$ is determined by unit determinant near the identity. In the coefficient of $h^2$ the dependencies on $l$ and on the derivatives of both free functions cancel. The remaining quadratic form is

```math
\begin{aligned}
&\frac{11f-7}{8}D_1^2+\frac13 D_1g+\frac12g^2
+\frac{-27f+512p-11}{36}r^2\\
&\hspace{1em}+\frac{11f-416p+14}{9}D_1r+\frac{2f-32p-1}{3}gr .
\end{aligned}
```

Its $(D_1,g)$ minor is $(99f-67)/144$. Below $f=67/99$ the form is indefinite. Above this fraction the full determinant is negative for every $p$. Indeed it is quadratic in $p$, with leading coefficient $-32(99f+509)/81$ and discriminant

$$
-\frac{2(99f-67)(1305f^2+2000f+983)}{6561}.
$$

At equality the mixture has both $D,F>0$, so changing $b$ slightly changes $f$. No open neighborhood survives. The proof concerns the unrestricted local gradient test. It does not require that every deformation be another homogeneous cosmological solution.

## 4 · Why the quartic repair works

Here are the exact calculation and positivity argument. By rotations use $e=e_1$, align the material axes by polar decomposition, and normalize $\sigma=1$ near the null line. Put $u=e+h(0,u_2,u_3)$, $\gamma=1/3+hg$, $d=hD_1$, $`w=h\,w_*`$ and

$$
C=A^\top A/b^2=I+hX+h^2 I\mathrm{tr}(X^2)/6+O(h^3)
$$

for arbitrary symmetric traceless $X$. This fixes $\det C=1$ to second order, sufficient for a complete tangent test. The twelve variables are $D_1$, three components of $`w_*`$, five of $X$, and $g,u_2,u_3$.

For the null wave define $J=(1+s)^2-s^2|u|^2$, $\beta=J^{1/6}=b(s)/b$, $M_s=I+s(ue^\top+eu^\top)$. Direct substitution gives

```math
\begin{aligned}
1+d(s)&=[(1+s)(1+d)+s(u\cdot w-\gamma)]\,\beta^{-4},\\
P(s)&=[|w|^2-(1+d)^2+2s\gamma(1+d+w_1)]\,\beta^{-2}+(1+d(s))^2,\\
R(s)&=\beta^{-4}\left[\mathrm{tr}(CM_sCM_s)
-\tfrac13(\mathrm{tr}\,CM_s)^2\right].
\end{aligned}
```

In the axial calculation of §3 the component $S_{11}(s)$ is $[C_{11}(1+2s)-\mathrm{tr}(CM_s)/3]\beta^{-2}$. The vector stays axial. These identities are also a way to reproduce the restricted cubic obstruction.

With $p=l=0$ and the displayed quartic, expand in $s,h$ through bidegree $(2,2)$. Every coefficient is affine in $f$ since the two enthalpy contributions scale as $(1-f)\beta^3$ and $f\beta^4$. The constant and linear coefficients in $h$ of $H_1$ vanish. The coefficient of $h^2$ is a positive definite 12-variable quadratic form at **both** $f=0$ and $f=1$. The [verifier](check.py) constructs it by polarization with exact fractions. Elimination gives twelve positive pivots in each case, the smallest respectively $1/12$ and $1/3$. These pivots certify definiteness by symmetric elimination. Convex interpolation proves positivity throughout the mixture.

The Taylor remainder is uniformly smaller than that quadratic form sufficiently close to the null line by smoothness and compactness of the unit sphere of variations and the fraction interval. Away from the null line compactness of the normalized polarization sphere and the strict locked inequalities suffice. Thus the repaired action is causal in a full neighborhood and strictly subluminal at nonzero deviations sufficiently close to lock. This is local principal stability. No finite radius, global stability or nonlinear evolution bound is claimed.

Run **python -B check.py** with Python 3.10 or later. The [results](results.txt) include coefficient and determinant checks by polynomial interpolation. The determinant has degree at most three in the free coefficient before cancellation. Four values suffice to verify the reduction to a quadratic. The discriminant has degree at most six in $f$, checked at seven rational fractions. No parameter scan is used as a proof of positivity.
