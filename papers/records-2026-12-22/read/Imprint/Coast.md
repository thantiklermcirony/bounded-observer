[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Coast.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can relativistic tracers coast into the observed motion?

[Guide](README.md) · [Linear bound](../Origin/Stream.md) · [Survey recovery](../Selection/Multipoles.md) · [Code](../../collection/Imprint/coast.py) · [Replay](../../collection/Imprint/coast.txt)

**Yes, as a deliberately prepared collisionless test population.** One common spectrum of subluminal trajectories reproduces the two angular power summaries at the chosen tolerance. The same example requires many velocities at the same early position, strong correlations between position and direction, and a large kinetic energy per particle. Its mean initial energy is 5.04 times its rest energy. It would spoil the [cold expansion](../Return-Field/Repair.md) if it replaced a substantial part of that matter.

This is an existence test at a single observation time. The initial state is chosen backwards from the desired outcome. It gives neither a mechanism to prepare the state nor a realistic realization of the galaxy survey. Sections 1–2 apply more broadly than the constructed example.

## 1. Free flight fixes both momentum and distance

Keep the homogeneous closed background of Repair with $Y=10600$, observation $y=1.61$, present radius $R=10^{7/2}$ rulers, $H_c^2(z)=A+Cz^3$ and $|H^2-H_c^2|\le0.00003Cz^3$. Here $z$ denotes the intermediate scale factor ratio $a_0/a$, including the one. Ignore the gravity of the tracers and all perturbing forces. Set light speed to one.

For each massive particle put $T=Y/y$, $\mathbf S=T\mathbf v_f$ and $`s=|\mathbf S|<T`$. The norm of physical momentum scales as $1/a$ and its direction is parallel transported along a spatial geodesic. Indeed the spatial geodesic equation with proper time $\tau$ gives $D_\tau(a^2 dx/d\tau)=0$ for the fixed reference spatial metric. For the kinetic conventions see [Ma and Bertschinger, §§4–5](https://arxiv.org/pdf/astro-ph/9506072). The initial momentum per rest mass, Lorentz factor and comoving travel in present rulers are

```math
 q(s)=\frac{s}{\sqrt{1-(s/T)^2}},\qquad
 \gamma_i=\sqrt{1+q^2},\qquad
 L(s)=\frac{s}{Y}\int_y^Y\frac{z\,dz}{H(z)\sqrt{1+s^2(z^2-y^2)/Y^2}}. \tag{1}
```

The last expression integrates physical speed against $dz/H$. It increases with $s$, while $L(s)/s$ decreases. Numerically $L'(0)=1.03801$ for the cold curve, and even a photon covers fewer than 81.44 rulers.

Retain the **linear late-time** angular interpretation and squared covariance tolerance 36 of [Stream §3](../Origin/Stream.md). The band rms lower bounds 3.34 north and 2.28 south apply to $\mathbf S$. The full volume rms dominates its band projection. A single terminal velocity field therefore requires at least the following somewhere, with the same implication for at least one particle if the field is a local velocity mean.

| Region | $q$ | $\gamma_i$ | Initial speed | Travel, rulers |
|---|---:|---:|---:|---:|
| North | 3.34 | 3.486 | 0.9579 | 2.47 |
| South | 2.28 | 2.489 | 0.9157 | 1.87 |

These are lower bounds on extrema or essential suprema. They do not give a lower bound of that magnitude on the **particle-weighted** mean. A low-density region can carry a large volume-weighted velocity.

## 2. Can the trajectories stay a single smooth flow?

There is a local obstruction even on the closed spatial geometry. Assume a differentiable potential flow at observation, so $D\mathbf S$ is symmetric. At one terminal point let $e=\mathbf S/s$. The map back to an earlier slice is the exponential map with displacement $-L_z(s)e$, with $L_z$ obtained by changing the upper integration limit in (1) to $z$. In parallel frames with first axis $e$, its spatial derivative is

```math
 \mathrm{diag}(1,\cos d,\cos d)
 -\mathrm{diag}(L_z',R\sin d/s,R\sin d/s)\,D\mathbf S,
 \qquad d=L_z/R.
```

This follows by varying the initial displacement. Along the geodesic the separation varies linearly, while each transverse separation obeys the Jacobi equation $J''+J/R^2=0$ in arc length. The second diagonal matrix is positive for $z>y$. Divide on the left by that matrix. The result is symmetric and starts positive definite as $z$ increases from $y$. To avoid a singular spatial projection it must remain positive definite, in particular

```math
 t^T D\mathbf S\, t < (s/R)\cot(L/R) \le s/L \quad(t\perp e,\ |t|=1),
 \qquad e^T D\mathbf S\,e<1/L'(s). \tag{2}
```

At a zero of the velocity all eigenvalues must be below $1/L'(0)$. Failure means a smooth single flow cannot persist throughout the interval. The phase-space flow can remain regular.

**A statistical check.** Suppose the entire terminal field is an isotropic, homogeneous Gaussian gradient in the measured band, with vector rms $\sigma$ between the Stream lower bound $\sigma_0$ and $T/1.5$. Conditional on $\mathbf S$, its derivative remains centered Gaussian with unchanged covariance by reflection symmetry. Choose a transverse unit vector from $\mathbf S$ alone. The standard deviation of its directional derivative is at least $0.447 b_l\sigma$, where $b_l=0.025s_V$ and $s_V=100.8530$. This uses the angular fourth moment $1/5$, or the [closed-space factor](../Lightcone/Carriers.md) $(3\ell-4)/(15\ell)$ with $\ell=b^2R^2$.

For $x=1.5$, the event $s\le x\sigma$ has Maxwell probability $`p_x=\mathrm{erf}(x\sqrt{3/2})-\sqrt{6/\pi}\,x\exp(-3x^2/2)`$. There the right-hand transverse threshold is at most $x\sigma/L(x\sigma_0)$. Hence the probability at a random terminal point of a forced singularity somewhere on its backward path is at least

```math
 \frac{p_x}{2}\,\mathrm{erfc}\!\left(\frac{x}{\sqrt2\,0.447 b_l L(x\sigma_0)}\right).
```

This exceeds **31% north and 27% south**. This is an ensemble expectation under an idealized Gaussian extrapolation. A Gaussian has unphysical tails, so the calculation counts only the subluminal subset above. Conditioning an entire realization on a speed cut, adding long waves or changing the derivative statistics can change the result.

## 3. A counterexample for collisionless matter

Use the same local large-degree and distant-observer mapping as [Power](../Origin/Power.md). Combine the two recovered data vectors by inverse covariance weighting, ignoring cross-cap covariance. Fit a common positive density power $P_g$ at eight nodes and a constant coherent ratio $u/g=\beta$ using [the archived DR12 extracts and response](../Selection/Multipoles.md). Linear interpolation continues to zero at $k=0.015,0.105$ in $`h\,\mathrm{Mpc}^{-1}`$, with zero power beyond. This taper is a choice for the example. The fit yields $\beta=0.283729$.

Draw **one** wave per realization with uniform direction $\hat k$, uniform phase and wavenumber probability proportional to $`k^2P_g(k)\,dk`$. Set $b=s_V k$, $\theta=b\hat k\cdot x+\phi$ in present ruler coordinates, and

```math
 a^2=2\int\frac{k^2P_g(k)}{2\pi^2}\,dk,\qquad
 g=a\cos\theta,\qquad
 \mathbf S=-S_b\sin\theta\,\hat k,\qquad
 bS_b=a\beta YH_c(y)/y^2.
```

Here $a=0.860034$ is a wave amplitude. The phase average of two cosines contributes $1/2$, giving exactly the prescribed isotropic density covariance in this local model. The density $1+g$ stays positive. The scaled divergence $`-y\,D\cdot\mathbf v_f/H_c(y)=\beta g`$ gives the requested angular response. The maximum terminal speed is below 0.00474. The band rms of $\mathbf S$ is 5.47.

Prescribe that positive terminal density with a delta distribution in velocity at the indicated field. Transport it backwards along (1). Reversibility gives nonnegative initial phase-space data with speeds strictly below one. The displacement at speed peaks ranges from 3.01 to 9.41 rulers over the wave family. At a velocity zero of positive slope, $bS_b L'(0)=48.91$. In a periodic local wave the backward spatial derivative therefore reaches both signs at the initial time, forcing multiple streams. A narrow smooth terminal spread approximates the same angular powers and avoids singular cold sheets. The phase-space construction works on a sphere too, for instance by smoothly tapering a local terminal wave outside a patch. The plane-wave spectra are local approximations.

### Keeping the nonlinear displacement in the observation map

For line of sight $\hat n$ set $\mu=\hat k\cdot\hat n$ and $\epsilon=a\beta\mu^2$. The usual coordinate displacement $`\hat n\, y(\hat n\cdot\mathbf v_f)/H_c(y)`$ gives $\theta_{\rm obs}=\theta-\epsilon\sin\theta$. Its derivative is positive. By number conservation the $`j`$th positive Fourier coefficient is

$$
 c_j=\int_0^{2\pi}(1+a\cos\theta)e^{-ij(\theta-\epsilon\sin\theta)}\frac{d\theta}{2\pi}
     =(1+a/\epsilon)J_j(j\epsilon).
$$

The equality follows from the integral for the Bessel function and integration by parts, with the continuous limit at zero. The exact power for this displacement prescription is

$$
 P_{\rm obs}(k,\mu)=\sum_{j\ge1}j^{-3}\left|2c_j/a\right|^2 P_g(k/j),
$$

where the volume factor accounts for moving each wave to the $`j`$th harmonic. The replay projects angles, applies each survey response on its fine grid, repeats the same 25-node recovery and scores only the eight fitted nodes for multipoles 0, 2 and 4.

| Squared covariance distance | North | South |
|---|---:|---:|
| First order $(1+\beta\mu^2)^2 P_g$ | 19.32 | 22.14 |
| Full displacement in this map | 19.53 | 22.17 |

The supplied response uses only those three input multipoles. The largest sampled $|P_6/P_0|$ in band is 0.00060. This does not bound every window or modeling error. No full relativistic light cone, evolution through the bin, independent shot correction or anisotropic distance stretch is included. This single-wave ensemble is extremely nonergodic. A typical realization would fail a many-mode survey. The covariance is a metric borrowed from the data, with no likelihood claim for this ensemble. The example establishes a degeneracy of the **mean two-point summaries** only.

## 4. The cost in directional information

Can an initially direction-independent momentum distribution reproduce the fundamental number current of one such wave? Work in the same local Fourier geometry with periodic volume and normalize particle number to one. At the final slice the scaled current along the wave is $(1+g)\hat k\cdot\mathbf S$. Its complex fundamental coefficient obeys $b|J_1|=b S_b/2=23.56$. The product $g\mathbf S$ contributes only a second harmonic.

Allow arbitrary positive initial loading in position and momentum magnitude. If directions are uniform at **each** position and magnitude, free streaming averages the phase factor against the directional cosine $u$,

```math
 \frac12\int_{-1}^1 u\,e^{-ibL u}\,du=-i j_1(bL),\qquad
 j_1(x)=\frac{\sin x-x\cos x}{x^2}.
```

Positivity and the triangle inequality imply $b|J_1|\le\langle b s|j_1(bL)|\rangle_N$. Since $|j_1(x)|\le1/2$ and $|x j_1(x)|\le\sqrt{1+x^{-2}}$, splitting at $x=2.2$ gives $|xj_1(x)|\le1.1$. Thus for $s\le31.2$ as in the example,

```math
 b|J_1|\le 1.1\,\frac{31.2}{L(31.2)}<3.66 .
```

For any initial distribution respecting the individual wave cap $s\le S_b$, replacing its conditional directions by uniform changes $bJ_1$ by at most $2bS_b$ times the total variation distance between the two normalized phase-space measures. Matching the target therefore costs **at least 0.211 in total variation** from that replacement.

Even removing the cap, for $b\ge1.5$ the replay bounds

$$
 b s|j_1(bL)|\le 8+0.014(\gamma_i-1).
$$

To check it, divide $[0,T]$ at 250 geometric endpoints from 1 through $T$. On $[l,r]$ bound $s/L$ by $r/L(r)$ and $|xj_1(x)|$ by the smaller of 1.1 and $\sqrt{1+[1.5L(l)]^{-2}}$. Subtract $0.014(\sqrt{1+l^2}-1)$. Lower sums for $L$ on 8192 logarithmic intervals use the upper expansion bound and opposite endpoints for numerator and denominator. The largest resulting intercept in double precision is 7.704. Direction-independent initial loading would require **mean initial Lorentz factor above 1112** even to match this one current. That last bound continues the current calculation to high terminal speeds where the survey mapping itself could fail. These costs concern this proposed current, not every interpretation of the survey.

## 5. Back reaction

The particle-weighted average at observation can be used for the initial momentum magnitudes by number conservation. Weight the wave draws by $1+a\cos\theta$ in phase. Its cosine term integrates to zero for functions of $\sin^2\theta$. For the constructed population,

```math
 \langle\gamma_i\rangle_N=5.04194,\qquad
 \frac{\mathrm{tr}\,P_i}{3\rho_i}
 =\frac{\langle q^2/\gamma_i\rangle_N}{3\langle\gamma_i\rangle_N}
 =0.31313 .
```

These are spatial and ensemble averages of particle energy and stress. A single wave also has anisotropic stress. If a rest-mass fraction $f$ of the reference $CY^3$ is replaced by these particles with the same rest mass, their kinetic excess alone is $f(\langle\gamma_i\rangle_N-1)$ in units of $CY^3$. Keeping that contribution within the illustrative $3\cdot10^{-5}$ cold tracking scale requires $f<7.43\cdot10^{-6}$. The tracking scale is internal to Repair. It is **not** a measured abundance limit. Local stress and gravity may be more restrictive. The construction takes the negligible-mass limit and makes no claim of a self-consistent gravitating population at finite abundance.

Run `python coast.py` with NumPy and SciPy in the chapter directory. The adjacent Origin and Selection directories supply the constants, fit and data. Doubling quadrature order from 48 to 96 changes the reported mean energy, pressure ratio and covariance distances by less than $10^{-8}$.
