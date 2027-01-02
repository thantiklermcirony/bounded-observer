# A quantum record written by the expansion of its own material

**R595 · Six histories, one local law and a persistent final reading**

[Geometry and numbers](fluid.py) · [Certified histories](fluid.txt) · [Optimal spectral range](Spectrum.md) · [Pressure cost](Pressure.md) · [Independent coordinate test](readout.txt)

## 1. What is being solved?

The [R594 clock](../Draft-R594/Signal.md) received a colored light stripe at a scheduled moment. Its last step assumed a local copying rule. Here we replace the resting dust with gravitating material whose internal state evolves continuously as its density falls. At a specified **density** the internal energy splittings close. Relative phases then stop changing, leaving a record. No arrival label, gate time, axis selector, sensor that measures a curvature derivative, or external time-dependent Hamiltonian enters this model.

The preparation remains special. Retain the twisted coframe, collisionless streams, common initial expansion $H=9/8$, transverse difference parameter $s=3/4$, twist $k=2$, $\kappa=1/3$ and unmarked axial radiation of density $45/64$ in [Signal](../Draft-R594/Signal.md). The hidden variable is the initial directional bias

```math
 \beta\in\{-1,-1/2,-1/3,0,1/2,1\}.
```

All cases have identical initial energy, momentum, pressure and geometry, including the reader. The initial expansion and the gas have the same relative twist as before. The clock material has an explicitly chosen equation of state. We assume Einstein evolution with **expectation stress** for that material. The internal register is quantum, the spacetime and the gas populations are classical, and the continuum fluid has no stochastic fluctuations in its gravitational source. This is a coupled hybrid model. We do not use it on coherent superpositions of spacetimes.

## 2. A local action

Let $X^1,X^2,X^3$ label the worldlines of a fluid. The oriented pullback of their material volume form defines an identically conserved particle current

```math
 J^\mu=\frac{n_*}{\sqrt{-g}}\epsilon^{\mu\nu\rho\sigma}
 \partial_\nu X^1\partial_\rho X^2\partial_\sigma X^3,
 \qquad n=\sqrt{g_{\mu\nu}J^\mu J^\nu},\quad
 u^\mu=J^\mu/n,\quad D=n/n_*.
```

Use $+---$, positive density and the expanding proper-time direction. For background on comoving-coordinate actions see [Effective perfect fluids in cosmology](https://doi.org/10.1088/1475-7516/2013/04/001). Add a unit vector $\psi$ in a fixed complex internal space at each material element. Choose a Hermitian operator $A$, a mass scale $M$, and

```math
 c=3/8,\quad m=999/1024,\quad f(D)=(D-c)_+^2,\qquad
 H(D)=M[m I+f(D)A],\qquad n_*M=1 .
```

The dimensionless numerical choice $`M/\hbar=320\,000\,000`$ uses the time unit of this model. We assign no laboratory scale. Take the matter action
$$
 S_r=\int\sqrt{-g}\left[
 \frac{i\hbar}{2}J^\mu(\psi^\dagger\partial_\mu\psi-
             (\partial_\mu\psi^\dagger)\psi)
 -n\psi^\dagger H(D)\psi\right]d^4x .
$$
Vary $\psi^\dagger$ with unit initial norm. Conservation of $J$ gives $i\hbar u^\mu\partial_\mu\psi=H(D)\psi$ and preserves the norm. An explicit norm multiplier changes only a common phase on shell. The current density $\sqrt{-g}J^\mu$ is metric independent. Varying the metric while holding the labels fixed gives
$$
 T_{\mu\nu}^{r}=(\rho_r+p_r)u_\mu u_\nu-p_r g_{\mu\nu},\quad
 e=m+af(D),\quad a=\langle A\rangle,\quad
 \rho_r=De,\quad p_r=D^2 a f'(D).
$$
For instance $\delta n=\tfrac n2(g_{\mu\nu}-u_\mu u_\nu)\delta g^{\mu\nu}$, which gives this result directly. The internal expectation $a$ is conserved on each worldline since $H$ commutes with $A$.

Use the coordinate labels $X^i=x^i$ modulo the torus periods, with the globally defined differentials understood. Then $u=\partial_t$ and $D=1/(a_1a_2a_3)$ in the notation of R594. Let every cell have the same initial internal vector and mean $a=1/16$. Pressure is uniform, acceleration is zero and
$$
 \dot\rho_r=-\theta(\rho_r+p_r),\qquad \theta=B_1+B_2+B_3 .
$$
This also solves the material label equations. Diffeomorphism invariance gives their residuals contracted with $\partial_\mu X^i$ as the stress divergence once the internal equation holds. The three gradients are independent. Thus recoil vanishes by uniformity, while the material contributes pressure and does work. In an inhomogeneous reader this argument would no longer eliminate the forces.

Initially $\rho_r=1$ as before, but $p_r=5/64$. Every eigenvalue $\alpha$ used below lies in $(0,1/8)$. For any transported fixed population with $0\le a\le1/8$ and $`c<D\le1`$, $0\le p_r<\rho_r$ and
$$
 0\le\frac{d p_r}{d\rho_r}=
 \frac{4aD(D-c)+2aD^2}{e+2aD(D-c)}<1 .
$$
Below cutoff the pressure vanishes. At the junction use one-sided derivatives. These are the fixed-composition sound speeds. They do not establish nonlinear stability of an arbitrary microscopic medium. [Lean checks](Matter.lean) cover the inequalities and conservation algebra.

## 3. Solving both directions of influence

Use the full kinetic evolution of [R594](../Draft-R594/Signal.md#2-the-equations-and-their-reduction). Its gas and axial radiation equations are unchanged. In each expansion equation $\dot B_i$ add

```math
 \frac{\kappa}{2}\{D(e-1)-p_r\}
```

to replace the resting dust. This is the pressure source plus half the change of stress trace. The Hamiltonian constraint uses $De$ in place of $D$. The six initial data still satisfy it because $e(1)=1$. Also evolve the scalar
$$
 \dot S=f(D),\qquad S(0)=0 .
$$
The material equation therefore has the exact solution $\psi(t)=e^{-i Mm t/\hbar}\exp[-i(M/\hbar)AS(t)]\psi(0)$. The reader changes the metric through $a$ and the metric changes the reading through $D$. This is a useful solvable special case because we can vary the spectrum at fixed mean without changing the histories. It would be unjustified to optimize a reader against the dust metric and assume its calibration survived.

**Why the memory stops.** The constraint is
$$
 \theta^2=\sum_i B_i^2+(n_1-n_2)^2/2+2\kappa\rho,
$$
where $n_1,n_2$ here are the two spatial structure variables of R594. Every term is nonnegative and $\rho\ge mD$. Since $\theta$ starts positive it cannot vanish at positive $D$. Thus $\dot D=-\theta D<0$. Crossing $c$ is irreversible on the regular expanding solution, and the internal Hamiltonian afterwards is proportional to identity. Over any finite positive time, Raychaudhuri bounds $\theta$ from above by its initial value because $\rho+\sum P_i\ge0$. The constraint then bounds each $B_i$, and the scale factors stay positive and finite. The transverse momenta have constant squared norm, their longitudinal derivatives are bounded on finite intervals and the reduced system continues. The clock stays frozen in the ideal expanding model. This does not give protection against external interactions or dephasing.

**Why the sign appears.** The first odd pressure terms in the transverse directions are $\pm 2k\beta t$. They give opposite $t^2$ terms $\pm\kappa k\beta$ in $B_1,B_2$. For the stream with initial sign product $\sigma$, the coefficient of $\sigma t^2$ in its squared energy is $-2ks$. Indeed the transverse squared momenta have first derivatives $\pm k\sigma$, and the longitudinal squared momentum has second-order coefficient $2ks\sigma$. Hence the sign terms in $E$ and $1/E$ are $-ks\sigma/2$ and $ks\sigma/8$ at second order. The sign coefficient in $\rho+\sum P_i$ is $-9ks\beta/2$ at this order. The matter momentum and stress equations remain diagonal. In $\dot\theta=-\sum B_i^2-\kappa(\rho+\sum P_i)/2$ the squared expansion term contributes $-4\kappa ks\beta$. The isotropic material and radiation terms through the relevant orders are common. It follows that
$$
 D_\beta(t)-D_0(t)=\frac{7\kappa ks}{48}\beta t^4+O(t^5).
$$
For our data the coefficient is $7\beta/96$, [checked exactly](fluid.py). In the family with a cutoff approaching one, unit initial material energy, fixed mean coupling and $\delta=1-c$, this gives
$$
 S_\beta-S_0=\frac{7\kappa k s\beta}{720(3H)^5}\delta^6+O(\delta^7).
$$
To see this, use $D_0-c=\delta-3Ht+O(t^2)$ and integrate the cross term up to $\delta/(3H)$. The different endpoints affect only higher orders because the integrand vanishes quadratically. The analytic active equations and nonzero initial expansion give a regular moving endpoint. A short response window loses six powers of its width in this family. The actual calibration below uses the full equations.

## 4. The certified actions

| Bias | Proper time at cutoff | $S$ at cutoff, rounded |
|---:|---:|---:|
| −1 | 0.40355018252 | 0.03382138836422 |
| −1/2 | 0.40356997103 | 0.03382215656782 |
| −1/3 | 0.40357679536 | 0.03382241449299 |
| 0 | 0.40359078697 | 0.03382293313283 |
| 1/2 | 0.40361263354 | 0.03382371807542 |
| 1 | 0.40363551406 | 0.03382451141203 |

[The interval solver](fluid.py) uses outward fixed-point arithmetic with denominator $10^{32}$. For a step of length $1/128$, enlarge the initial box by ten step lengths in every direction. Verify that adding the derivative range over this box times the interval from zero to the step length gives a strict interior enclosure. This first-exit test also checks positivity. Use normalized Taylor coefficients through order 13 at the starting box and enclose the order 14 coefficient everywhere on the enlarged box. The final step continues the active polynomial for root bracketing only. Monotonicity and two directed bisections enclose the first threshold. The physical continuation uses $f=0$. The solver checks the constraint and auxiliary identities against the enclosures.

The [action intervals](fluid.txt) are narrower than $1.7\times10^{-20}$ in model units. Their smallest gap exceeds $2.57925\times10^{-7}$. These widths quantify arithmetic uncertainty only. In the [independent coordinate calculation](readout.py) all eight trajectories are evolved with the covariant spatial metric and canonical momenta. Each action agrees within $5\times10^{-14}$. Removing the twist or setting both initial transverse expansion rates equal hides the difference between the two pure signs.

For the next step see [The energy range of six records](Spectrum.md). The proposed material law is an input, motivated by a solvable readout problem. No theorem in this edition selects it uniquely.
