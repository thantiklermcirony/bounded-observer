[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Scalar.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The same curved universe can look flat to density waves

[Guide](README.md) · [Error proof](Bound.md) · [Realizing the disturbances](Initial.md) · [Independent checks](../../collection/Structure/resolved.py)

The potential added in [Chapter 28](../Return-Field/Repair.md) lets the phase of a unitary comparison behave like cold matter in the expansion of a homogeneous universe. Here we ask what happens where that phase has a spatial pattern. There are two surprises in this particular example.

* The three spatial reference fields, called rods below, can carry a wave. At the chosen coupling their scalar wave obeys an independent, massless equation even though their stress gravitates. If this wave is absent, a scalar disturbance obeys exactly the equations of the corresponding flat background at the allowed discrete spatial frequencies.
* Even then the phase has a response that depends on the scale of the disturbance. Under specified initial conditions, at one scale nearly half the cold response survives. At a finer scale the response **reverses sign**. The calculation controls the original rapidly oscillating linear equations all the way through the first reversal.

The equations use ordinary classical Einstein dynamics in the class studied in [Dynamics](../Return-Field/Dynamics.md). The choice of field, potential, parameters, initial pattern and absence of other material sources are physical assumptions. The mechanism by which an oscillating scalar behaves like cold matter on large scales and resists clustering on small scales is established physics. See [Hwang & Noh](https://arxiv.org/abs/0902.4738), [Passaglia & Hu](https://arxiv.org/abs/2201.10238) and the [analytical matter-era modes](https://academic.oup.com/mnras/article/478/3/3935/4995242). Here we need a derivation for the coupled rods and the specified periodic potential, a uniform error and a clock that can assign events to the comparison.

## 1. Allow the spatial reference to move

Write the unit three-sphere metric as $\gamma$. Use a real scalar harmonic $Y_n$ with $-\Delta_\gamma Y_n=\ell Y_n$, $\ell=n(n+2)$. In formulas for first variations suppress the harmonic and infinitesimal multiplier. Write $k^2=\ell/a^2=k_0^2 y^2$, $y=a_0/a$, $k_0^2=10^{-7}\ell$ in the ruler units of Chapter 28. Work first with $n\ge2$ in longitudinal gauge,
$$
 ds^2=-(1+2\Phi)dt^2+a^2(1-2\Psi)\gamma,\qquad
 \delta\alpha=q,\quad \delta S=\nabla_\gamma(rY_n)
$$
at the identity map $S$. Here $\delta S$ is a tangent vector. Define
$$
 s=m\sin\alpha,\quad \omega=m\cos\alpha,\quad v=\dot\alpha,\quad
 J=v^2+s^2=2e,\quad p=\dot q-v\Phi,\quad \delta e=v p+s\omega q .
$$
An infinitesimal change of the rest frame does not change this first variation of the homogeneous phase energy. The potential in units of $\kappa$ is $s^2/2$. Use $c_m=2$, $H^2=A+J/3$, $\dot H=-v^2$, $\dot v=-3Hv-s\omega$ throughout.

With $D$ the unit-sphere derivative, the variation of the rod pullback is $2D_iD_j(rY_n)$. In the mixed spatial Ricci equation the trace-free piece is $`a^{-2}[D^iD_j(\Psi-\Phi)]_{\rm TF}`$, and the corresponding source is $`4a^{-2}[D^iD_jr]_{\rm TF}`$. This Hessian is nonzero for $n\ge2$ by the integrated Bochner identity, with squared norm $2\ell(\ell-3)/3$ for a unit harmonic. Thus $\Psi-\Phi=4r$.

For the rod wave equation the covariant Laplacian commuted past the gradient contributes $+2$, and the target curvature in the Jacobi operator contributes another $+2$. The spatial flux density $`\sqrt{-g}\,g^{ij}`$ changes by the factor $1+\Phi-\Psi$. Consequently
$$
 \ddot r+3H\dot r+(\ell-4)r/a^2=(\Phi-\Psi)/a^2,\qquad
 \boxed{\ddot r+3H\dot r+k^2r=0}. \tag{1}
$$
In particular $d[a^2\dot r^2+\ell r^2]/dt=-4Ha^2\dot r^2$. The metric response is essential here. Freezing the metric changes the prediction.

## 2. Keep the constraints

For positive normal expansion the extrinsic curvature in mixed indices is $(H-\dot\Psi-H\Phi)I$ to first order. The spatial scalar curvature changes by $4(3-\ell)\Psi/a^2$ and the rod energy changes by $(3\Psi-\ell r)/a^2$. The momentum and energy constraints are therefore
$$
 \dot\Psi+H\Phi=vq+\dot r,\qquad
 (3-\ell)\Psi/a^2-3H(\dot\Psi+H\Phi)
 =\delta e+(3\Psi-\ell r)/a^2.
$$
Set $P=\Psi-r$, so $\Phi=P-3r$. Varying the phase equation gives $\ddot q+3H\dot q+(k^2+\omega^2-s^2)q=4v\dot P-2s\omega\Phi$. Together the equations read
$$
 \dot P=-H\Phi+vq,\quad \dot q=p+v\Phi,\quad
 \dot p=-3Hp-(k^2+\omega^2-s^2)q+3v(\dot P+\dot r)-s\omega\Phi,
$$
$$
 F=\delta e+3H(vq+\dot r)+k^2P=0. \tag{2}
$$
Direct differentiation gives $\dot{\delta e}=-6Hvp-k^2vq+3v^2(\dot P+\dot r)$ and $\dot F=-3HF$. Thus the constraint holds throughout if imposed once. With both matter equations, the constraints and the trace-free equation, the Bianchi identity forces the remaining spatial trace for the inhomogeneous mode. A residual proportional to the spatial metric would have vanishing spatial divergence, hence zero harmonic coefficient.

When $r=\dot r=0$, these are precisely the flat single-phase equations with the same $H$. The discrete spectrum, global distances and other sectors retain curvature. With a rod wave, the potential for slow motion is $P-3r$ and the arithmetic mean of the two metric potentials entering weak deflection is $P-r$. Zero initial rod data are a choice. No experiment here rules out the additional mode.

**Lowest modes.** For $n=1$ the trace-free Hessian vanishes. In zero shift gauge a residual spatial coordinate displacement $D^i(LY_1)$ with time displacement $T Y_1$, $T=a^2\dot L$, changes $r$ to $r-L$, $\Psi$ to $\Psi+HT-L$ and $\Phi$ to $\Phi-\dot T$. Set $L=r$. In this gauge the first equation in (1) imposes $\Phi=\Psi$. Equations (2) hold with zero rod displacement and still permit a relative phase disturbance. This eliminates one coordinate freedom. It does not discard the entire dipole. The homogeneous $n=0$ mode changes the background and has no such scalar momentum constraint. For other matter models see [Noh, Hwang & Barrow](https://arxiv.org/abs/2003.14108).

## 3. Remove the singular choice of clock

The naive phase delay $q/v$ fails each time $v$ vanishes. Resolve the perturbation of $(v,s)$ into a change of radius and a rotation,
$$
 d=\frac{\delta e}{J},\qquad u=\frac{vq-sp/\omega}{J},\qquad
 q=vu+sd/\omega,\quad p=vd-s\omega u.
$$
Both $J$ and $\omega$ stay positive on the chosen interval. In fact $\omega u$ is the variation of the lifted angle of $v+i s$. Use $N=\log(10600/y)$ for time, prime for $d/dN$, and set
$$
 W=Hu,\quad R=J/H^2,\quad K=k^2/H^2,\quad \eta=H/\omega,\quad
 f=v^2/J,\quad g=vs/J,\quad h=2f-1.
$$
Here $K$ is a dimensionless squared wavenumber. The angle has derivative $1/\eta+3g$. Differentiating $u$ using (2), $\dot\omega=-sv$ and $\dot s=\omega v$ gives
$$
 \dot u=\Phi+3Hh u-3g\dot\Psi/\omega+
 k^2g u/\omega+(k^2-J)(1-f)d/\omega^2 .
$$
In expansion time the complete reduction is
$$
 d=\frac{-KP-3r'-3Rf W}{R(1+3g\eta)},\qquad
 P'=-P+3r+R f W+R g\eta d,
$$
$$
 W'=P-3r+(3h-Rf)W-3g\eta(P'+r')+
 K g\eta W+(K-R)(1-f)\eta^2 d. \tag{3}
$$
Given $P,W,r,\dot r$ the constraint recovers $d$ uniquely. The denominator stays positive. The original linear flow on the constraint surface is therefore equivalent to (1) and (3), including at every turn of the phase. [The numerical check](../../collection/Structure/resolved.txt) evolves both formulations over resolved turns at smaller masses. The large-mass result uses [the bound](Bound.md).

## 4. Which density is this?

The gauge-invariant linear phase contrast is
$$
 \Delta=(\delta e+3Hvq)/e=(-k^2P-3H\dot r)/e .
$$
Indeed a time displacement $T$ adds $3Hv^2 T$ to $\delta e$ and subtracts $vT$ from $q$. When $v\ne0$ this is the phase density contrast on uniform-phase slices. At a turn it remains a well-defined linear combination. [Initial](Initial.md) describes a comparison on physical clock slices that realizes it without choosing uniform phase.
