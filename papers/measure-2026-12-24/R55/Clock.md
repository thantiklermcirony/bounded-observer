# What an internal clock can bound without locating every mass

[Programme guide](README.md) · [Constrained calculation](Stress/README.md) · [Lean](Stress/Trace.lean) · [Axiom report](Stress/Lean-log.txt) · [Numerical bounds](budget.txt)

In the three-dimensional calculation a carrier changes both the clock rate and the local expansion. These are large near a concentrated source in some gauges. The combination an observer compares is the expansion at a fixed reading of the material clock. For a class of backgrounds its response to any one mode has a bound **independent of wavelength**. We can use this to bound what a finite observer reads even from a set of point masses.

## 1. Which background properties matter?

Take a flat expanding FLRW background with a barotropic perfect fluid, allowing a constant vacuum term. Write $h=\dot b/b>0$, $y=\log b$, $\rho=h^2$, $K=-h_y>0$, $w=\rho+p=2hK/3$. Let $c_s^2=dp/d\rho\ge0$, $a=c_s/b$ and $\lambda=3hc_s^2$. Energy conservation gives
$$
 \dot w/w=-3h-\lambda,\qquad \dot K=(K-3h-\lambda)K .
$$
Here $q$ is the perturbation in the log scale read from the fluid density of conserved particles. Work with an extra weak stress of energy density $e$ and spatial trace $T$ in the fluid frame. There is no sign drive in this calculation. Its response is added separately at linear order. Put $s=(e+T)/2$. The clock congruence is the original fluid, which separately obeys its Euler and work equations. The extra stress is conserved on the background. We assume linear perturbations, compatible constraint data and the comoving lapse convention specified below.

The fluid Euler equation gives $h\phi=\lambda q$ with this choice for the homogeneous lapse. Let $u$ be the perturbation of the expansion divided by three at equal coordinate time. Then $\dot q=u+\lambda q$. For the trace take the [Raychaudhuri equation, Ellis and van Elst, equation 29](https://arxiv.org/pdf/gr-qc/9812046#page=10). The spatial divergence of the acceleration contributes $\Delta\phi/(3b^2)$. The shear and vorticity squares have no linear term about FLRW. The fluid contributions to $-(\delta\rho+3\delta p)/2$ are $(hK+\lambda K)q$. The lapse correction on the left is $-\phi\dot h=\lambda Kq$. This leaves
$$
 \dot u=-2hu+hKq+a^2\Delta q-s .
$$
A time shift changes $u$ and $q$ separately. Their combination $L=u+Kq$ is the change of expansion at **equal local material clock**, and is invariant under that shift. Differentiate it to obtain
$$
 \dot q=L+(\lambda-K)q,\qquad
 \dot L=(K-2h)L+a^2\Delta q-s.
$$
The cancellation uses the background identity for $\dot K$. Anisotropic stresses and fluxes can affect other observables and initial conditions. They do not add another local source to this linear trace equation.

## 2. A bound that does not grow with spatial frequency

For a real mode of wave number $k$, set $\mathcal E=L_k^2+a^2 k^2 q_k^2$. Then
$$
 \tfrac12\dot{\mathcal E}=(K-2h)L_k^2+
 a[\dot a+a(\lambda-K)] k^2 q_k^2-L_k s_k .
$$
If $K\le2h$ and $\dot a+a(\lambda-K)\le0$ throughout the interval, integration gives

```math
 |L_k(t)|\le\sqrt{\mathcal E(t_i)}+\int_{t_i}^t |s_k|\,d\tau .
```

One may differentiate $\sqrt{\mathcal E+\epsilon}$ and let $\epsilon$ decrease to zero. The [formal theorem](Stress/Trace.lean) includes zero initial energy and zero frequency. For complex coefficients apply the real estimate to the phase projection that attains the final modulus. For $a>0$ outside the two sign conditions, the integrating factor with rate $\max(0,K-2h,\dot a/a+\lambda-K)$ gives the same bound multiplied by the exponential of its time integral. The sign restrictions suffice for contractivity of this norm. They are also necessary for pointwise nonincrease for **all** unforced mode states at $k>0$, $a>0$, since one can set either component to zero.

For a single constant equation of state $p=w_0\rho$ with $w_0\ge0$, $K/h=3(1+w_0)/2$ and $\lambda/h=3w_0$. If $w_0>0$, the two rates divided by $h$ are $(3w_0-1)/2$ and $(3w_0-5)/2$. The first crosses zero at the radiation value $w_0=1/3$. The dust case has zero sound speed and only the first rate matters. This is a threshold for the proposed energy estimate. It does not forbid stiffer matter.

## 3. A point mass and a finite reading

In the worked example $v=b^3$, $h=1+2/v$, $\lambda=K=6/v$. The speed $a=\sqrt{2/(v+2)}/b$ decreases, and $2h-K=2-2/v\ge0$ from launch $v=1$. Use the [classical launch data](Stress/README.md) $q_i=\zeta_i=0$, $L_i=e_i/(2h_i)$. For a collection of causal massive trajectories of total proper-frame energy at most $E$, each complex Fourier coefficient of density has modulus bounded by $E/(\mathcal A v)$. The same holds for the spatial trace, since each classical particle contributes its energy times speed squared. Hence

```math
 |L_k|\le\frac{E}{\mathcal A}\left(\frac16+\int_0^\infty\frac{d\tau}v\right)
 =\frac{1+\log3}{6}\frac{E}{\mathcal A}
 <0.35\,E/\mathcal A .
```

Here $\dot v=3(v+2)$. The launch term is essential. On the torus with side length $1/5$, $k=10\pi |n|$. For any test profile $P$,
$$
 \sum_{n}|P_n|\le|\bar P|+\frac{\sqrt{52}}{31^2}
 \sqrt{\langle|\Delta P|^2\rangle}.
$$
This follows from Cauchy–Schwarz, shell counting $24j^2+2$ vectors at $\max_i|n_i|=j$, and $\sum j^{-2}\le2$. Thus $\langle P L\rangle$ has an absolute bound even for point sources. These equations can first be applied to smooth mollifications and then passed to the limit mode by mode, with an absolutely summable majorant for the reading.

For a signal of strength $`q_*`$ with pulse $f$ as in the [wave calculation](Wave/README.md), the relative phase shift is at most

```math
 |\beta|\le\frac{0.35}{8}|q_*|\,\frac{E}{\sqrt{\mathcal A}}\sum_n |P_n|.
```

For $E/\sqrt{\mathcal A}=10^{-12}$ the signed receiver with $`|q_*|=1/200000`$ and Fourier sum below 1048576 has $|\beta|<2.3\times10^{-13}$ radians. The [adjoint calculation](Stress/README.md) gives a separate trajectory formula. At the other extreme, if $E/\sqrt{\mathcal A}$ grows with the resolution, the estimate need not stay small.

Only a **smeared observable** was bounded. We did not bound the local curvature at a point mass or the quantum state of the field there. The [point-source obstruction](Stress/README.md) shows why a finite phase can coexist with a divergent norm of the load's quantum displacement. The [quantum calculation](Recorder.md) uses finite spatial profiles and a separate perturbation estimate. It does not assume common classical paths.
