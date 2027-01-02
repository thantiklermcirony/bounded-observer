# Revealing a hidden current with a balanced array of collisions

**R594 · A local observable and an inverse theorem for a patterned source**

[The original blind spot](../Draft-R593/Moments.md) · [Conventions](../Draft-R593/Seven.md) · [Exact checks](grating.py) · [Output](grating.txt)

Four particle streams aim at the corners of a tetrahedron. Reverse every stream. In the homogeneous model the geometry cannot see the change. Now let an array of switches deflect the same fraction of each of the four incoming streams, with that fraction varying from place to place. The deflections preserve local energy, momentum and pressure. The particles fly into neighbouring cells, and the pressure begins to change. A signed scalar built from the gravitational response recovers the original imbalance at **any point**. A second spatial harmonic in the switch pattern is essential to this particular readout.

The operation is an ideal preparation under Einstein gravity. It uses two-body momentum exchanges and a prescribed local control field. The source changes. A finite detector that resolves derivatives of curvature and a microscopic realization of the switches remain to be supplied.

## 1. A switch that does not need to know the answer

Use a flat spatial torus of periods $2\pi$ with $dt^2-h_{ij}dx^i dx^j$, initial $h=I$, $B=h^{-1}\dot h/2=HI$, positive expansion and no cosmological term. The spatial canonical momentum $p$ points along the velocity, so initially $dx/dt=p/E$. For unit masses with $p_i=\pm1$, $E=2$. Write $\sigma(p)=p_x p_y p_z$. Before the operation take the eight comoving weights
$$
 w_p=(1+\beta\sigma(p))/2,\qquad -1\le\beta\le1 .
$$
The four directions with each sign form one quartet. The moving gas has number density four, energy density eight, zero net momentum and spatial pressure $2I$. Include pressureless matter at rest of total density one. Thus $3H^2=9\kappa$, giving $H=1$ for the R593 calibration $\kappa=1/3$.

In each quartet group together the two particles with the same $p_x$. These have opposite $p_y$ and opposite $p_z$. Exchange just their $p_z$ values. This is its own inverse. Each particle stays on shell and each pair keeps its four-momentum. Performing both exchanges maps the quartet to the other quartet with exactly the same total pressure. The pairing rule is independent of the unknown weights. Within the coincident streams the operation requires no net momentum transfer to the controller.

Split every incoming stream into two lanes, with common fractions $(1+g(x))/2$ and $(1-g(x))/2$. Leave the first alone and apply the exchanges to the second. The resulting total weights are
$$
 w_p(x)=(1+\beta\sigma(p)g(x))/2 .
$$
This follows from the reversible map on the quartet sign and retained lane flag, $(\sigma,f)\mapsto(f\sigma,f)$. Reversibility does not permit discarding the flag for free. The required local mixture and pairing are part of the preparation.

For one timing convention use a comoving dust congruence. Its density immediately before switching is falling at rate $-3H$ in these units. Its passage through density one selects a local trigger hypersurface, common across the homogeneous prehistory. The two fractions can be encoded in the relative abundances of equal-mass dust types with constant total density on that surface. This accounts for a rest mass and a material timing reference in the equations. It assumes a prepared spatial pattern, perfectly sharp local control and no additional switch stress. The calculation concerns right derivatives of the ensuing collisionless solution.

## 2. Removing the phase ambiguity

Define $A$ as the normal tidal matrix $R_{0i0j}$ with the curvature convention of R593. Use an orthonormal frame carried along geodesics normal to the initial slice. Write $T$ for the **right normal derivative of the trace-free part of $A$** evaluated there. The initial expansion, intrinsic geometry, energy density and pressure are identical for every $\beta$. Consequently all anisotropic first changes in tidal force come from the incoming pressure flux. Section 4 gives the general argument. Here
$$
 T_{ij}=-\frac{\kappa}{E^2}\sum_p p_i p_j(p\cdot\nabla)w_p(x).
$$
This vanishes on the diagonal. For $i\ne j$ it equals $`-\kappa\beta\,\partial_\ell g`$ where $\ell$ is the remaining coordinate. The sign follows from translating a free stream by $+tp/E$ while sampling it at a fixed position.

Take $\theta=x+y+z+\phi$ with unknown offset $\phi$. With a pure sine pattern, changing $\beta$ to $-\beta$ is equivalent in the outgoing gas to a half-period translation. A detector using only geometry cannot label that phase. Choose instead
$$
 g=(2\sin\theta+\sin 2\theta)/3,\qquad
 T=C(\cos\theta+\cos 2\theta),\qquad
 C_{ii}=0,\quad C_{ij}=-2\kappa\beta/3\quad(i\ne j).
$$
The bound $|g|\le1$ guarantees nonnegative weights. Let $\Delta$ be the spatial rough Laplacian on the initial flat slice with negative Fourier eigenvalues. The two frequencies have eigenvalues $-3$ and $-12$ in the chosen units. Form
$$
 U=(12T+\Delta T)/9,\qquad V=-(3T+\Delta T)/9,\qquad
 U_i=\nabla_i U/\sqrt3,\qquad V_i=\nabla_i V/(2\sqrt3).
$$
Thus $U=C\cos\theta$ and $V=C\cos2\theta$. The following scalar is independent of the phase, the spatial axes and the location of the reading.
$$
 J=\mathrm{tr}\left[\left(U^2-\sum_i U_i^2\right)V+
                       2U\sum_i U_i V_i\right]
   =\mathrm{tr}(C^3)=-16\kappa^3\beta^3/9 .
$$
Indeed the two terms contribute $C^3\cos^2 2\theta$ and $C^3\sin^2 2\theta$ before taking the trace. The sums are metric contractions, and a simultaneous orthogonal change of frame conjugates the matrix products. All quantities are jets at **one event**. No global spatial average, absolute origin or external spatial handedness enters $J$. The preparation fixes the relative polarity of the switch pattern and velocity axes. Reversing both the sign and the pattern gives the same outgoing gas. The expanding direction and the wavelength calibration are inputs.

**Resolution.** For $\beta=-1,-1/2,0,1/2,1$ the five values of $J/\kappa^3$ are $16/9,2/9,0,-2/9,-16/9$. Each of the eight filtered matrices has spectral norm at most $a=4\kappa/3$. If each differs from its exact value by at most $\delta$ in this norm, the error of $J$ is at most $90(a+\delta)^2\delta$. Expand the ten weighted cubic terms, telescope each product one factor at a time and bound each trace by three times the spectral norm. Taking $\delta=\kappa/2000$ gives a bound below $\kappa^3/9$, half the smallest gap. This tolerance applies **after** filtering. A curvature difference estimated with noisy samples need not provide such accuracy through three spatial derivatives and one normal derivative.

## 3. The mathematics of a general grating

Now use any fixed momentum radius $P>0$, mass $m>0$ and $E=\sqrt{m^2+P^2}$. The outgoing distribution is

```math
 \mu_x=\mu_0+g(x)\nu,\qquad
 \mu_0(-dp)=\mu_0(dp),\qquad \nu(-dp)=-\nu(dp),\qquad
 \int p\,d\nu=0 .
```

The even part $\mu_0$ is known with isotropic second moment. The positive measures $\mu_0\pm\nu$ ensure positivity for $|g|\le1$. Use an identical rest background. The homogeneous expansion is fixed by the resulting common density. A reversal of a selected fraction of an entire balanced gas would make this pattern. The pairwise implementation above is established only for the quartet.

Let two choices of $\nu$ have identical moments below odd degree $d\ge3$. Put $n=d-2$ and $`M_d=\int p^{\otimes d}\,d(\nu_1-\nu_2)`$. This tensor is trace-free because its trace is $P^2$ times the vanishing lower moment. Denote by $\delta$ the first solution minus the second. For sufficiently smooth solutions of the synchronous Einstein and collisionless transport equations, prior to any caustic,

```math
 \begin{aligned}
 F_{ij}(x)&=\frac{(-1)^n}{E^{n+1}}\int p_i p_j(p\cdot\nabla)^n g(x)\,d(\nu_1-\nu_2),\\
 \partial_t^n\delta S_{ij}(0)&=F_{ij},\qquad
 \partial_t^n\delta A_{ij}(0)=\kappa F_{ij},\\
 \partial_t^{n+1}\delta B(0)&=\kappa F,\qquad
 \partial_t^{n+2}\delta h(0)=2\kappa F .
 \end{aligned}
```

All lower derivatives of the corresponding differences vanish. $S$ is spatial pressure. These are derivatives, without division by factorials. The formulas give the first possible difference. A grating can miss particular tensors.

## 4. Why self-gravity leaves the first difference intact

Use $L=h^{-1}$, $D_h=(\det h)^{-1/2}$, and the Hamiltonian $\mathcal E=\sqrt{m^2+p^TLp}$. Spatial covariant pressure has kernel $D_h p_i p_j/\mathcal E$ against the canonical phase-space density. The energy density and normal momentum kernels are $D_h\mathcal E$ and, up to sign, $D_h p_i$. The other matter is comoving dust. The inhomogeneous mixed evolution is

```math
 \dot h=2hB,\qquad
 \dot B=-(\mathrm{tr}\,B)B-\mathrm{Ric}^{(3)}
 +\kappa\left[S+(\rho-\mathrm{tr}\,S)I/2\right],
```

where $S$ here has one index raised by the positive spatial metric. The spatial Ricci term uses $h$ and spatial derivatives through second order. The initial constant density, vanishing momentum, flat slice and $B=HI$ solve the constraints. Initial pressure is homogeneous and isotropic. In particular $L$ is spatially constant and scalar through time degree two. This last fact is crucial.

First fix a common metric path with those initial jets. Assign an angular degree bound $q$ to sums of polynomials in $p$ of degree at most $q$ times smooth radial functions of $p^2$, allowing spatially varying coefficients. A momentum derivative raises the bound by at most one. At time order $j$, both $\mathcal E$ and $1/\mathcal E$ have degree at most $2\lfloor j/3\rfloor$. Expand in the deviation of $L$ from the common scalar polynomial through degree two. Each insertion costs at least three powers of time and contributes only two momentum factors. The pressure kernel therefore costs at most $2+2\lfloor j/3\rfloor$ angular degrees. The energy and momentum kernels start with at most one instead of two.

Transport acts on test functions by
$$
 \mathcal L=\partial_p\mathcal E\cdot\partial_x-
             \partial_x\mathcal E\cdot\partial_p .
$$
Its time coefficient $j$ increases degree by at most $2\lfloor j/3\rfloor+1$. This bound includes the geodesic force and the derivatives of radial denominators. In the time-ordered expansion of a transported observable each such operator consumes $j+1$ time powers, including its integration. This follows by iterating

```math
 \frac{d}{dt}\int a\, f_t\, dx\,dp=\int (\mathcal L a)\, f_t\,dx\,dp
```

for a time-independent test function $a$, applying it separately to each time coefficient of a kernel multiplied by a spatial test function. The argument is valid for smooth streams tested weakly, including discrete momentum measures. It only uses finite jets.

For $j>0$, $`2\lfloor j/3\rfloor<j`$. Thus a pressure coefficient at time order $r$ uses moments only up to $r+2$. The only way to reach that degree is the time-zero kernel with $r$ copies of $\mathcal L_0=(p/E)\cdot\partial_x$ on the shell. Moving the spatial derivatives onto the initial density yields the factor $(-1)^r$. Energy and momentum differences at order $n$ vanish. The pressure difference has exactly the stated $F$, with zero trace by the lower moment condition.

Finally, comparing actual solutions order by order permits the common path. Through order $r$ the matter jets require metric jets only through $r$ because the Hamiltonian uses spatial derivatives and no time derivatives of the metric. At $`r<n`$ the direct matter difference vanishes. Equal lower $B$ and $h$ jets then give equal next ones through $\dot B$ and $\dot h$, including the spatial Ricci terms. Consequently $B$ agrees through $n$, $h$ through $n+1$. At $n$ the only new term in the evolution of $B$ is $\kappa F$. In $A$ the differing part is the same since the normal tidal matrix equals $\dot B+B^2$ in a parallel frame with the stated convention. Frame changes through the required order agree. This proves the formulas even when already matched lower odd moments have created common inhomogeneous metric terms.

## 5. One patterned preparation for every odd degree through a chosen cutoff

Choose integer $D\ge3$, $N=2D+1$. A single superposition on the torus suffices:
$$
 k_a=(1-a^2,2a,D(1+a^2)),\quad 0\le a\le2D,\qquad
 g(x)=\frac1N\sum_a\sin(k_a\cdot x).
$$
Here $|g|\le1$. For this general reconstruction we need an origin and oriented axes **relative to the prepared pattern**. A possible label system uses twelve comoving rest densities proportional to $1\pm\epsilon\sin x_j$ and $1\pm\epsilon\cos x_j$ for $j=1,2,3$, with $0<\epsilon<1$ and a common normalization. Their sum is constant. The cosine maxima locate zero and the sine gradients there specify the axes. If the rest matter also carries the grating flags, split each density in the same flag proportions. Equal-mass distinguishable populations and access to their labels are additional assumptions. Without a material reference, a simultaneous change of coordinates must be quotiented out.

At the labelled origin take the mixed derivatives $\partial_z^{2q}\partial_t^n A$ for $q=0,\ldots,N-1$. The spatial derivatives act on the initial-slice tensor of time derivatives. By Section 3 the differences at the first unmatched odd degree are
$$
 \frac{-\kappa(-1)^{(n-1)/2}}{NE^{n+1}}\sum_a
 (-k_{az}^2)^q M_d[\cdot,\cdot,k_a^{\otimes n}] .
$$
The $N$ numbers $-k_{az}^2$ are distinct. Vandermonde inversion separates the matrices. Contracting each with two more copies of $k_a$ yields $M_d[k_a^{\otimes d}]$. The polynomial $M_d[x^{\otimes d}]$ is harmonic by trace freedom.

**Why these integer directions suffice.** Divide each $k_a$ by $1+a^2$. The resulting points have distinct longitudes on the circle of radius one at height $D$. To see that no harmonic component is lost there, write $u=x+iy$, $v=x-iy$. The Laplacian is $4\partial_u\partial_v+\partial_z^2$. Each nonnegative azimuthal mode $m\le d$ of a homogeneous harmonic polynomial has form
$$
 u^m\sum_{j=0}^{\lfloor(d-m)/2\rfloor} c_j(uv)^j z^{d-m-2j},
\qquad
 c_j=-\frac{(d-m-2j+2)(d-m-2j+1)}{4j(m+j)}c_{j-1}.
$$
Negative modes interchange $u,v$. On the specified circle, successive terms of a nonzero mode have ratio in magnitude at most $d^2/(4D^2)\le1/4$. Hence no nonzero mode vanishes there. The restriction is a trigonometric polynomial of degree at most $d$. Multiplying by the $`d`$th power of the unit complex longitude gives an ordinary polynomial of degree at most $2d$. Its values at $2d+1$ distinct longitudes determine it. Thus the measured values recover the entire trace-free difference.

Starting at degree three, the lower moments set the traces at the next step. To obtain absolute moments one may evaluate the finite recurrences with any trial tensor of the prescribed trace, subtract the predicted jets and solve the resulting trace-free problem. The angular bound shows that all remaining terms depend only on previously determined data. A trial tensor need not be a positive distribution. This proves injectivity and gives a triangular inverse for all odd moments through $D$ from one calibrated preparation. Full jets are ideal data. The largest spatial derivative here is $4D$, and the conditioning of the inversion can be poor.

If the known even part lies on $s$ distinct unoriented lines, odd degrees through $2s-1$ suffice for every sign imbalance. For unit representatives $u_i$, use the odd polynomial
$$
 \frac{u_i\cdot p}{P}\prod_{j\ne i}
 \frac{1-(u_j\cdot p)^2/P^2}{1-(u_j\cdot u_i)^2}.
$$
It evaluates to opposite unit signs on line $i$ and zero on all others. The first moment is known to vanish. Combined with the ideal even-part recovery of R593, this provides finite-order identification on that restricted support, with separate preparations. For arbitrary support one needs unbounded order in this argument. Taking all degrees determines the full measure by polynomial approximation on a compact sphere.

## 6. What the computation establishes

The [standalone program](grating.py) uses exact rational arithmetic. It verifies reversible exchanges and 105 controlled mixtures, evaluates the local scalar at 305 bias and phase pairs, and checks the translation ambiguity in 300 pure-harmonic controls. For a separate cutoff-nine experiment, it recovers the leading unmatched tensors of degrees 3, 5, 7 and 9 from the local mixed derivative formula using the same 19 wavevectors.

For each of those four tests, unit momentum directions $u_j=(1-j^2,2j,0)/(1+j^2)$ have signed weights proportional to $(-1)^j\binom{2d-3}{j}(1+j^2)^{d-2}$, $0\le j\le2d-3$, with opposite weights at the antipodes. All lower odd moments vanish by the alternating difference of order $2d-3$ applied to polynomials of degree at most $2d-4$. Adding the absolute weights on these lines and two perpendicular companion lines per node supplies an isotropic second moment and positivity. The code compares the inverse to independently summed angular moments. It uses the leading formula on four separate sources. It does not integrate the inhomogeneous Einstein equations or numerically implement subtraction of the nonlinear lower terms.

The physical lesson is specific. A switch can leave the instantaneous stress unchanged yet change which data subsequent transport places in curvature. The cost is a spatially organized operation and a sufficiently precise record. Existence of an autonomous finite gravitating device that carries both tasks remains open.
