# An isolated completion and the strength at which it fails

[Source and torus obstruction](README.md) · [Arithmetic](check.py) · [Output](results.txt)

Here we replace the rectangular torus by $\mathbb R^3$ with one asymptotically Euclidean end. This is an alternative initial-data problem for the compact matter left in a laboratory, with no homogeneous cosmological stress added. It tests the full three-dimensional constraints with the pulse's momentum retained. It does not identify the isolated solution with the late cosmological spacetime.

## 1. A maximal slice carrying the specified wave

Use the source $u,v$ from [the main note](README.md), $G=|\nabla u|^2$, $j=v\nabla u$, $`\phi=\sqrt\lambda\,u`$ and $`\sqrt{\det\gamma}\,n\phi=\sqrt\lambda\,v`$. Require $\gamma=\psi^4\delta$, $\psi\to1$ at infinity, trace $\theta=0$ and
$$
\Theta_{ij}=\lambda\psi^{-2} S_{ij},\qquad S=\mathcal L W .
$$
We set the freely specifiable transverse traceless part to zero. Below $W$ denotes the vector potential of the constraint, distinct from the scalar wave giving $u,v$.

The momentum equation reduces to $`\Delta W+\nabla\mathrm{div}\, W/3=j`$. A decaying solution is given by convolution with
$$
K(z)=-\frac{7 I+NN^\top}{32\pi |z|},\qquad N=z/|z|.
$$
Indeed the inverse is $\Delta^{-1}I-\nabla\nabla^\top\Delta^{-2}/4$ with kernels $-1/(4\pi|z|)$ and $-|z|/(8\pi)$ for the scalar inverses. Differentiating the displayed matrix kernel, the kernel for $S$ applied to a vector $b$ is
$$
\frac{3}{16\pi |z|^2}
\left[Nb^\top+bN^\top+(NN^\top-I)(N\cdot b)\right].
$$
The bracket has Frobenius norm at most $`\sqrt6\,|b|`$. The zero total momentum cancels the leading term at infinity, although a decay bound of order $|X|^{-2}$ already suffices.

For the energy constraint put

```math
C_\lambda=\lambda v^2+\lambda^2 |S|^2,\qquad
P q(X)=\frac{1}{32\pi}\int\frac{q(Y)}{|X-Y|}\,dY .
```

The remaining equation and its integral form are
$$
-8\Delta\psi=\lambda G\psi+C_\lambda\psi^{-7},\qquad
\psi=1+P(\lambda G\psi+C_\lambda\psi^{-7}). \tag{4}
$$
The two forms agree by the fundamental solution and uniqueness of a harmonic function vanishing at infinity. Any positive solution is at least one. If $\psi=1+m_{\rm geom}/(2|X|)+o(1/|X|)$ the ADM energy in $8\pi G_{\rm Newton}=1$ units is
$$
E_{\rm ADM}=8\pi m_{\rm geom}
=\tfrac12\int(\lambda G\psi+C_\lambda\psi^{-7}).
$$
This follows equally from the asymptotic surface integral $`-4\lim\int\partial_r\psi\,dS`$ with the flat surface element. The ADM momentum vanishes by $\int j=0$.

## 2. Exact existence threshold

For a fixed pulse with $G$ nonzero, put $`K_0=\sqrt{G}\,P\,\sqrt{G}`$ on $L^2$ of the source ball. The nonnegative symmetric kernel is square integrable there. It defines a compact self-adjoint operator with largest eigenvalue $\Lambda>0$ equal to its norm. Indeed replacing a test vector by its absolute value bounds the absolute quadratic form by the form at that nonnegative vector. Take a nonnegative normalized maximizing eigenfunction $e$ and set $\lambda_c=1/\Lambda$.

**For this choice of data a smooth positive solution exists exactly for $0\le\lambda<\lambda_c$, and is unique in this class.**

For necessity pair (4), after multiplication by $\sqrt G$, with $e$. Then

```math
(1-\lambda\Lambda)\langle e,\sqrt G\,\psi\rangle\ge\langle e,\sqrt G\rangle>0.
```

Equality at the critical coefficient is already impossible. This direction still holds for additional nonnegative right-hand sides.

For sufficiency, consider the positive linear resolvent of $I-\lambda P G$ on bounded continuous functions. To solve $U=b+\lambda P(GU)$ for $b\ge0$, first solve

```math
q=\sqrt G\, b+\lambda K_0 q
```

in $L^2$ of the ball by the convergent geometric series. Its terms are nonnegative. Then $`U=b+\lambda P(\sqrt G\,q)`$, and $`\sqrt G\,U=q`$. The potential of this compact $L^2$ source is bounded and continuous because $|X-Y|^{-1}$ has uniformly bounded local squared integral and translations are continuous in that norm.

Use $b=1+P C_\lambda$ to obtain $U\ge1$. The right side of (4) maps $1\le\psi\le U$ into this same closed convex order interval in the sup norm. It is continuous, with relatively compact image. Indeed the sources are bounded by a fixed integrable envelope decaying as $O(|X|^{-4})$. The Newton potentials tend uniformly to zero at infinity and have uniformly bounded gradients by splitting the gradient kernel at unit radius. The compact-map fixed point theorem now gives a solution. Equivalently, approximate the image by a finite convex combination of points of a finite net using continuous distance weights, use the finite-dimensional fixed point theorem on their convex hull and take a convergent subsequence of the approximate fixed points. The equation first gives local Lipschitz regularity, then classical regularity by the Poisson equation with locally Hölder right side, iterated for the smooth source.

For uniqueness let $z=\psi_1/\psi_2\to1$. Direct subtraction gives
$$
-8\mathrm{div}(\psi_2^2\nabla z)=C_\lambda\psi_2^{-6}(z^{-7}-z).
$$
Test against $`(z-1-\delta)_+`$, compactly supported for every $\delta>0$. The gradient integral is nonnegative and the right side nonpositive. Thus $z\le1$ on taking $\delta\downarrow0$, and reversing the pair gives equality.

### What happens as the threshold is approached?

The projection inequality forces $E_{\rm ADM}\to\infty$ as $\lambda\uparrow\lambda_c$. In fact $`e=\sqrt G\,P(\sqrt G\,e)/\Lambda\le C\sqrt G`$ with a finite constant by the same compact $L^2$ estimate. Hence $\int G\psi$ diverges at least as fast as $(1-\lambda\Lambda)^{-1}$.

There is a geometric warning before failure. Put $L=(32\pi)^{-1}\int(\lambda G\psi+\lambda v^2\psi^{-7})$, which diverges. At radius $r=L/2$ the compact part of the potential is $L/r+O(L/r^2)$, with radial derivative $-L/r^2+O(L/r^3)$ uniformly in angle by fixed support. The remaining source is bounded independently of $\lambda$ by a constant times $(1+r)^{-4}$. Splitting its potential and gradient integrals at distance $r/2$ from the evaluation point gives $O(1/r)$ and $O(1/r^2)$ there. Thus $\psi=3+o(1)$ and $\partial_r\psi=-4/L+o(1/L)$.

On a coordinate sphere the future outward null expansion for normal $n+\nu$ is
$$
\theta_+=\psi^{-2}\big(2/r+4\partial_r\log\psi\big)
          -\lambda\psi^{-6} S_{NN}.
$$
The first term is the conformally transformed mean curvature and the last is the tangential trace of the expansion tensor. At $r=L/2$ this gives $-4/(27L)+o(1/L)<0$ for all sufficiently near-critical solutions. There is a strictly **outer** trapped sphere. This does not prove a future trapped surface with both expansions negative or an event horizon. At fixed $\lambda$ very distant spheres have positive outward expansion.

The loss of this maximal conformal branch depends on how the free scalar data and metric are prescribed. It is no upper bound on the gain of arbitrary quantum instruments.

## 3. A checked weak solution for a smooth switch

Take any nonnegative smooth time pulse allowed in [Work](../Work.md). For each unit cube, let $d$ be Euclidean distance to it. Start with a radial collar in this distance. It equals one for $d\le0.61$ and zero for $d\ge0.99$. In between use $1-3z^2+2z^3$, $z=(d-0.61)/0.38$. Convolve with a nonnegative radial smooth mollifier of unit integral supported in radius $0.01$. Subtract the two translated profiles. The result satisfies the original plateaus and support. The first profile before smoothing has weak gradient norm at most $1.5/0.38<4$ and Hessian operator norm below $42$. To check the latter, the radial second derivative is bounded by $6/0.38^2$, and each tangential term by $4/0.61$ on the smooth faces, cylinders and corner spheres of the offset cube. The gradient matches continuously across the joins. Convolution preserves the bounds, with $|\Delta h|<56$.

The support shell of each unsmoothed gradient lies between the $0.6$ and $1$ offsets. The volume inside offset $d$ is $1+6d+3\pi d^2+4\pi d^3/3$, by faces, edges and corners. The two shells and the derivative estimate give $\int|\nabla h|^2<400$. For the free wave at time $r$, the cosine propagator is the spherical average of $h(X+rN)+r N\cdot\nabla h(X+rN)$ over unit $N$. Its derivative is $r$ times the spherical average of $\Delta h(X+rN)$. These formulas follow by differentiating the sphere integral and applying the divergence theorem. The pulse averages these waves at $`0<r<1/4`$. Energy conservation of each free wave and convexity of the squared norm therefore yield
$$
|\nabla u|<15,\qquad |v|<14,\qquad \int(G+v^2)\le400 .
$$

There is actual momentum to solve for. At distance $0.70$ along the outward normal through the center of a positive cube face, the entire backward cone stays within the planar part of the collar, including mollification. For the one-dimensional free solution at each $`0<r<1/4`$, the spatial derivative is the average of the initial slopes at $d+r,d-r$, and the velocity is half their difference. Before smoothing the slope magnitude is a clipped parabola about $0.80$. For any center within $0.01$ of $0.70$, the right endpoint lies inside the transition and is closer to $0.80$ than the left endpoint. The right slope is strictly more negative. Averaging over the mollifier and the pulse keeps both the derivative and velocity negative. Thus $j\ne0$ on an open set.

### Potential estimates

For $0\le f\le M$ and $\int f\le4\pi M R^3/3$, filling the ball around the evaluation point maximizes the integral against any decreasing radial kernel. This follows by replacing the kernel by its boundary value when comparing the missing mass inside to the mass outside. In particular

```math
\|P f\|_\infty\le M R^2/16,\qquad
\|\nabla P f\|_\infty\le M R/8.
```

Use $R=2/3$ in all the estimates below. For $|j|$ the bounds $225$ pointwise and $200$ in integral suffice, as $|j|\le(G+v^2)/2$. The two vector kernels give

```math
\|W\|_\infty\le50,\qquad
\|S\|_\infty<300,\qquad
\int |S|^2=-2\int W\cdot j\le100\int|j|\le20000.
```

The integral identity uses tracelessness and integration by parts.

The envelope test applies to $G+v^2$ with $M=450$, and $|S|^2$ with $M=90000$. Write $`s=\|P(\lambda G+C_\lambda)\|_\infty`$. For $0\le\lambda\le1/4000$,
$$
s\le(450\lambda+90000\lambda^2)/36<0.0033.
$$
On the interval $1\le\psi\le1/(1-s)$ the map (4) stays within the interval and is Lipschitz with constant at most $7s<1$. Thus ordinary iteration also supplies the solution. The same estimates and the integrated formula for energy give, for positive $\lambda$ in this range,

```math
1\le\psi<1.004,\quad |\nabla\psi|<0.010,\quad
|\Theta|_\gamma<0.0751,\qquad
0.972<\frac{E_{\rm ADM}}{\lambda E_h}<1.017,\quad E_{\rm ADM}<0.051 .
```

For the ratio use $1.004^{-7}$ below and $1.004+50\lambda$ above. This controls the initial change of lengths and the global mass, with a physical pulse stress differing from the prescribed flat one in frame components by $O(\lambda^2)$ as $\lambda\to0$. It does not control the full future evolution.

### No enclosing outer trapped surface in this weak range

For positive outward expansion it suffices that $4r|\nabla\psi|+\lambda r|S|<2$. The bounds already prove this for $r\le10$. At $r\ge10$ the support of $j$ is inside radius five. Its kernel gives $|S|\le120/r^2$. For $|Y-X|\le r/4$ the distance to this support is at least $r/4$, so $|S(Y)|\le480/r^2$. The scalar data vanish there. The full right side of (4) under $P$ has integral below $0.102$, by the energy estimate. Splitting at this distance gives
$$
r|\nabla\psi|\le
\frac{\pi(480\lambda)^2/r^2+16(0.102)/r}{32\pi}<0.002.
$$
Thus every centered sphere has strictly positive outward expansion. At a farthest point of any smooth closed embedded surface bounding a compact region, its outward normal agrees with the touching sphere and its outward mean curvature is at least that of the sphere by the second derivative test. The tangential trace term is the same. Therefore such a surface cannot have nonpositive outward expansion everywhere.

## 4. Where the read sits relative to the threshold

For the lower bound on $\lambda_c$, the eigenfunction equation makes $P(\sqrt G e)$ a bounded nonzero eigenfunction of $P G$ with eigenvalue $\Lambda$. Thus $`\Lambda\le\|PG\|_\infty\le450/36`$. For the other direction use a test equal to one through radius five and $5/r$ outside. Its Dirichlet integral is $20\pi$ and cutoff at infinity by approximation is allowed. Integration by parts using $-8\Delta(PG)=G$ gives

```math
\left(\int G\right)^2\le8\left(\int G\,P G\right)(20\pi)
\le160\pi\,\Lambda\int G .
```

In the last step use the Rayleigh quotient at $\sqrt G$. With the two-cube bound this gives
$$
0.08\le\lambda_c<14.2.
$$

For the [specified writer](../../R59/Writer.md) at $\eta=10^{-8}$, its signal lower bound is $0.000854$. Its upper bound follows from the same integral estimate with $|Y|\le0.16/(1-0.0432)$, support area $0.02\cdot0.04$ and coefficient at most $100\sqrt{1.16}$. The variance bound and the independent probe give
$$
7.29\times10^{-7}< C_P
\le1.16\left(\frac{100(0.02)(0.04)(0.16)}{1-0.0432}\right)^2
+(2.4^2/2+5/8)\eta<0.000211 .
$$
The unit-gain loop strength is therefore in the weak range in the limit. For that limiting profile the critical gain $\sqrt{\lambda_c/C_P}$ lies between 19 and 4500. These conservative bounds do not predict a detector failure at a specified trial or a universal gravity limit. At every fixed positive gain the winding strength in [Work](../Work.md) eventually exceeds the isolated threshold. In particular, extrapolating the test-field reduction of probe noise by unlimited gain would leave this gravitational family before reaching zero added noise.

[The arithmetic](check.py) uses exact rational upper and lower bounds. It verifies the constants, not the elliptic existence argument. The geometry here is an isolated maximal completion with specified coordinate profiles. The [torus analysis](README.md) gives different conditions when the distant geometry is retained.
