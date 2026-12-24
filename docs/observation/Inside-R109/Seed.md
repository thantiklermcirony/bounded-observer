[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R109/Seed.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A finite seed that leaves a record behind two departing fronts

[R109](README.md) · [Field equations](Spatial/README.md) · [Energy](Cost.md) · [Numerical controls](../../../papers/observation-2026-12-24/Inside-R109/Seed/check.py)

## 1. The model

Use Einstein gravity in four spacetime dimensions with $\kappa=8\pi G>0$, signature $(-+++)$, and scalar matter valued in a Riemannian target with line element
$$
d\Sigma^2=d\phi^2+W(\phi) h_{ij}(q)dq^i dq^j .
$$
The matter action is minus one half the spacetime integral of the metric trace of this pulled-back target metric, with the usual volume measure. There is no potential. The spacetime geometry has two translational symmetries. Compactify those directions to a torus of coordinate area $\mathcal A$. Write
$$
ds^2=e^{2B}(-dT^2+dx^2)+R^2(dy^2+dz^2),\qquad
R^2=T/T_0,\quad B=\log R+\Lambda,\quad
\phi=\frac1a\log(T/T_0),\quad a=\sqrt{2\kappa/3}.
$$
Take $T\ge T_0>0$. The spacetime metric, the matter target metric and a metric used to compare numerical errors are distinct objects.

### Which kinetic coefficient admits undistorted transport?

Take a target profile $q=\gamma(T-T_0-x)$ on a right-moving front. The equation for $q$ in divergence form contains the coefficient $C=R^2W(\phi)$ multiplying the two-dimensional derivative terms. The connection term of $h$ contracts two parallel null gradients and vanishes. The remaining equation is
$$
-C'(T)\gamma'=0 .
$$
At each time the nonconstant front has some nonzero derivative somewhere. Therefore $C$ must be constant throughout this range. Conversely that condition works for every such curve and either direction. With $W(0)=1$ this forces
$$
W(\phi)=e^{-a\phi}\qquad (\phi\ge0).
$$
The scalar source for $\phi$ vanishes by the same null contraction. Its background equation holds because $R^2\phi_T$ is constant. This is uniqueness within the specified kinetic ansatz, for the specified background and shape-preserving null transport. It gives no uniqueness among other matter laws, profiles that disperse, or backgrounds.

## 2. No incoming information from infinity

Let $F$ be any smooth nondecreasing step, zero for $s\le-D$ and one for $s\ge0$, $D>0$. Let $\gamma:[0,1]\to N$ be a smooth path from a blank value $o$ to a desired record. Define
$$
u=T-T_0-x,\quad v=T-T_0+x,\qquad
s=F(u)+F(v)-1,\qquad q=\gamma(s).
$$
Since $u+v\ge0$, at least one of the two steps is exactly one, and $0\le s\le1$. In particular the two gradients **never overlap**. On each open front the record is a function of just one null coordinate. In the central region it is constant. At the joins all derivatives match. Thus the field argument above applies globally in the future, with no cross term sourcing $\phi$. Extending the displayed formula into the past where the fronts could overlap would require another solution.

Set $`j(r)=|\gamma'(F(r))|_h^2 F'(r)^2`$ and
$$
P(r)=\kappa T_0\int_{-\infty}^{r} j(\xi)d\xi,\qquad
\Lambda=P(u)+P(v),\qquad \epsilon=P(0).
$$
The extra stress is $R^{-2}[j(u)du^2+j(v)dv^2]$ in symmetric tensor notation. Its trace vanishes. The [Ricci calculation](Spatial/README.md) gives precisely the required source, as $\Lambda_{TT}-\Lambda_{xx}=0$, $\Lambda_T=\kappa T_0[j(u)+j(v)]$ and $\Lambda_x=\kappa T_0[j(v)-j(u)]$. This includes the spatial constraints on the initial slice. There is no prescribed metric response left to choose.

* On the initial slice $s=F(-|x|)$. Both the record deviation and its velocity vanish outside $|x|\le D$. The central point already contains the sign. This is copying a prepared value.
* A stationary sample at $|x|>D$ is exactly blank before $T-T_0=|x|-D$, changes over the next $D$ units of conformal coordinate time, and equals $\gamma(1)$ for all $T-T_0\ge |x|$.
* At every time the entire slab $|x|\le T-T_0$ carries the same value as the central seed. Its spatial volume on the $\phi$ slice is $2\mathcal A R^3 e^{2\epsilon}(T-T_0)$. The additional stress of the record fields there is zero. The background scalar still gravitates. The record is in the field value, not in a local pulse of energy that stays forever.
* The incident and outgoing regions have constant offsets in $\Lambda$. The initial metric already accounts for the front energies everywhere. Every equal-speed choice of $\gamma$ has the very same metric and extrinsic curvature, including inside the seed. The finite-support claim concerns differences of matter data between messages. The homogeneous background has infinite integrated energy on the noncompact axis.
* Independent of observer motion, any two solutions with equal speed have identical fields outside the future influence of the seed. The maximum coordinate speed in $x$ is one. Sampling at a fixed $x$ during a front may require support. The bulk result holds on a region, without choosing a detector trajectory.

The expanding region can fill arbitrarily many sampling cells, but they all carry **the same message**. The construction generates no independent new bits, performs no copying of unknown quantum states, and leaves the energy of detectors and their assembly unspecified.

## 3. A record with a coordinate-independent meaning

Take a particular two-dimensional kinetic target
$$
h=dX^2+f(X)^2 dY^2,\qquad f(X)=\exp(X^3/6),\qquad
\gamma_\sigma(s)=(\sigma s,0),\quad \sigma=\pm1.
$$
Each path is a unit-speed geodesic. Indeed any path to that endpoint has length at least its change in $X$, and these attain the bound. Both signs have identical pointwise stress. The energies of $X,Y$ are positive. The metric $h$ is an additional material choice. In particular, $Y$ is constant in the solution, but its kinetic law distinguishes the two sides of $X=0$.

For $h$, the two connection coefficients up to symmetry are $\Gamma^X_{YY}=-ff'$ and $\Gamma^Y_{XY}=f'/f$. Its Gaussian curvature is
$$
K_h=-f''/f=-X-X^4/4.
$$
In the three-dimensional target let $r=e^{-a\phi/2}$. The extra connection coefficients are $\Gamma^\phi_{ij}=-rr'h_{ij}$ and $\Gamma^i_{\phi j}=r'\delta^i_j/r$. Substitution gives the two radial sectional curvatures $-r''/r=-a^2/4$ and the fibre curvature $K_h/r^2-(r'/r)^2$. Twice their sum gives
$$
\mathcal I=\mathrm{Scal}(d\Sigma^2)+3a^2/2
=2e^{a\phi}K_h .
$$
This is a scalar of the **space of possible field values**, evaluated at a physical event. It survives smooth field-coordinate changes, including mixing $\phi,X,Y$. It is zero at the blank, negative at $X=+1$ and positive at $X=-1$. Even an unknown positive scale factor cannot reverse these signs. No isometry of this kinetic target exchanges the completed records. In contrast, with $f=1$ a reflection symmetry exchanges them. That control would require a reference to interpret a sign.

The symbol at a point is thus intrinsically different in the two preparations. This distinction does not by itself provide a detector of target curvature. The [response calculation](Response.md) explains what such a test would have to interrogate. No measurement restricted to spacetime curvature and total stress can decode these records. For equal priors the best such guessing probability is $1/2$, even given the complete unperturbed histories.
