# A clock that moves mass without changing the exterior gravity

[Guide](One-Axis-Is-Not-Enough.pdf) · [Source](Mass.md) · [Forces](BalanceSheet.md) · [Two probes](Pair.md) · [Radiation](Radiate.md) · [Numbers](Charge.py) · [Output](Charge.txt)

A spherical machine transfers energy from its middle to its outer layers and brings it back. A distant observer measures the energy in any escaping wave. No analysis of the wave's polarization is needed.

**This tests a specific ambiguity in the axial experiments.** A massless scalar can reproduce every separated linear exchange of the parallel axial sources, including Newton's static mass terms. The same scalar with the same linear rule makes a different prediction on a spherical redistribution. In the linear gravitational calculation the transient exterior curvature vanishes. In the scalar calculation the process radiates **7.5 times** the energy of one calibrated axial pulse.

| One prescribed source, same amplitude per active diagonal | Energy reaching infinity in units of $\hbar/T$ |
| --- | ---: |
| One axial drive in either calculation | 0.020346453985 |
| Spherical redistribution in linear general relativity | 0 |
| Spherical redistribution with the specified scalar rule | 0.152598404887 |

The possibility of spherical radiation in scalar gravity is established background, for example [Shapiro and Teukolsky, 1993](https://doi.org/10.1103/PhysRevD.47.1529). Here the tests are the calibrated ratio, the size of a charge correction needed to hide the signal and an identity that survives a class of changes in the supporting stress.

These are predictions for complete **prescribed leading stresses**. We assume neither a working spherical switch nor a demonstration of the gravitational origin of the interaction. In particular, a purely axial device need not implement the spherical command. Extending the coupling to that command is an explicit hypothesis that can be tested.

## 1. Why the axial comparison is so hard to break

Set $c=1$, use signature $(-,+,+,+)$ and write $L=\partial_t^2-\Delta$. A static density supplies the ordinary mass term. Let $S$ be a symmetric change of the material stress, conserved in flat spacetime and compact in space and time. The entire support and the stores belong in this change. For the axial family only entries 00, 01, 10, 11 are nonzero.

**The axial potential is general for this class.** At fixed transverse coordinates, conservation and compactness give zero integral of $S^{00}$ and $S^{01}$ along axis 1. The first moment of $S^{00}$ is constant because its time derivative is the integral of $S^{01}$, hence is zero too. Consequently

```math
 f(t,x)=\int_{-\infty}^{x_1}(x_1-y)S^{00}(t,y,x_2,x_3)\,dy
```

is compactly supported. The two conservation equations now give
$$
 S^{00}=\partial_1^2 f,\qquad S^{01}=-\partial_t\partial_1 f,\qquad
 S^{11}=\partial_t^2 f.
$$
The integration constants vanish by compactness. This construction can fill gaps along axis 1. When invoking absence of contact below, require the two resulting potential supports to be disjoint as well.

For a scalar with Newton normalization, the Lorentz scalar charge linear in the stress without derivatives and positive for rest mass is $`J_{\rm tr}=-S^\mu{}_\mu`$. On the axial source,
$$
 J_{\rm tr}=(\partial_1^2-\partial_t^2)f,\qquad
 J_{\rm ax}=(\partial_1^2-\Delta)f=J_{\rm tr}+Lf.
$$
A compact $Lf$ contributes only $f$ to the retarded inverse. It changes neither a separated response nor the outgoing wave. For a local Lorentz-invariant linear scalar made from the stress alone and finitely many derivatives, the only tensor contractions in momentum space are the metric and $k_\mu k_\nu$ times polynomials in $k^2$. The latter contraction vanishes by conservation. The nonconstant trace terms are also wave-operator terms. A preferred frame, material labels, independent charges and extra fields go beyond that statement.

There is a second identity. In Fourier space the axial changing stress is proportional to $v^\mu v^\nu$, $v=(k_1,\omega,0,0)$. At a given frequency and momentum the other parallel axial stress has the same tensor factor. Thus
$$
 S_A^{\mu\nu}S_{B,\mu\nu}-\tfrac12\mathrm{tr}(S_A)\mathrm{tr}(S_B)
 =\tfrac12\mathrm{tr}(S_A)\mathrm{tr}(S_B)
$$
in the exchange pairing, with the arguments of one factor reversed. The same equality holds against a static mass at $\omega=0$. The gravitational receiving action of [BalanceSheet](BalanceSheet.md) has coefficient $8\pi G$ multiplying the trace-reversed pairing and retarded inverse. The scalar therefore gives the same receiving action with $4\pi G J_A L_{\rm ret}^{-1}J_B$. This equivalence includes finite flight times and axial impulses at fixed shapes. It does not identify local self energies or an entire matter theory.

**Constraint on a clock monopole.** At leading order an isolated compact body with no matter crossing its boundary has constant total $\int T^{00}$, from the flat conservation equation. An internal store may have any time dependence consistent with the rest of that equation. Giving just that store a varying gravitational charge while fixing the remaining stress generally fails the linearized Einstein constraint $\partial_\mu G^{(1)\mu\nu}=0$. A clock performing work on the field can change its total matter energy at the next order. That calculation must then include the appropriate interaction and field contributions, as in [BalanceSheet](BalanceSheet.md). The comparison below already separates the theories at the leading order, without relying on such a correction.

## 2. A compensated transfer with zero exterior curvature

Use $f_{ij}=\delta_{ij}F$, $F(t,x)=Q(t)W(x)/2$, with $W$ a normalized nonnegative radial profile and $Q$ compact. For same-scale comparison the single axial drive has $f_{11}=F$ alone. The spherical stress is
$$
 S^{00}=\Delta F,\qquad S^{0i}=-\partial_t\partial_i F,\qquad
 S^{ij}=\delta_{ij}\partial_t^2 F .
 \tag{1}
$$
It is exactly conserved. Its total energy and dipole changes vanish, and its raw second moment change is $Q(t)\delta_{ij}$. For the shape used below $\Delta W$ is negative inside one radius and positive outside. Thus (1) explicitly describes taking energy from an inner store and putting it in an outer one, with a current and pressure during the transfer.

The retarded linearized Einstein field of the change is
$$
 h_{\mu\nu}=16\pi G\left[-\tfrac12 F\delta_{\mu\nu}
                    +\partial_\mu\xi_\nu+\partial_\nu\xi_\mu\right],
 \qquad \xi_0=\partial_t L_{\rm ret}^{-1}F,\quad \xi_i=0 .
 \tag{2}
$$
Here $\delta_{\mu\nu}$ is the componentwise identity. Indeed applying $L$ to the bracket gives the lower-index trace-reversed stress. The 00 component is $-LF/2+2\partial_t^2 F$, the mixed components are $\partial_i\partial_t F$, and the spatial components are $-\delta_{ij}LF/2$. The derivative terms have zero linearized curvature. The other term has compact support. **Every curvature measurement outside the support sees zero change.** A common static gravitational field can still be present.

The scalar trace charge is $\Delta F-3\partial_t^2 F$. Alternatively add the three axial scalar rules linearly for equal diagonal potentials to get $-2\Delta F$. These two charges differ by $3LF$ and have the same outgoing field. In both cases the retarded profile is equivalent outside the source to $-2\partial_t^2 F$. This is why counting only the total mass misses the signal.

### Positive reference for both experiments

Take the six-shell $W$ of [Mass](Mass.md) with radius $d=T/20$ and $`Q(t)=q\, b_4(t/T-1)`$, $q=m_{\rm P}T^2/\sqrt{128}$, $m_{\rm P}=\sqrt{\hbar/G}$. In particular the duration is $4T$. We give a single resting density that works at either sign for the axial and the spherical experiments. This is a stress-level check. Constructing a material body that realizes the histories causally is separate.

Let $G_W$ be the largest absolute eigenvalue of the spatial Hessian of $W$. The [profile bounds](Mass.md) give $`d^3\|W\|_\infty<4.3`$ and $d^2\int G_W<42$. In addition

```math
 d^2\|\Delta W\|_1<33,\qquad d\|\nabla W\|_1<18.
```

To see the first inequality put $k=3/d$, $z=kr$ and $P(z)=-b_6'(3+z)$. The density is $k^3 P(z)/(2\pi z)$ and its Laplacian is $k^5P''(z)/(2\pi z)$. There is no point mass at zero since $P(0)=0$ and the central density is regular. The three successive unit intervals have
$$
 P''(z)=-6z+5z^2,\qquad
 (-15+18z-5z^2)/2,\qquad (z-3)^2/2.
$$
The only interior sign change is at $(9-\sqrt6)/5$. Integrating $18z|P''|$ gives the first bound. For the second use $`\int|\nabla W|^2=-\int W\Delta W\le\|W\|_\infty\|\Delta W\|_1/2`$ and the support volume.

A sufficient common density is
$$
 \rho_0=\frac q3\max(G_W,|\Delta W|)
         +\frac{2q}{3T}|\nabla W|+\frac{q}{T^2}W .
$$
This covers the density change, twice the current magnitude and the spatial stress operator norm using the spline derivative bounds. Consequently the total stress has future causal energy flux for timelike observers. Since $|\Delta W|\le3G_W$, the maximum is bounded by $G_W+2|\Delta W|/3$. The total reference mass is below $22q/d^2<800m_{\rm P}$. Positive stationary ballast may fill the balance. This gives a concrete comparison on the mass scale of [Recoil](Recoil.md). It does not assert that its ring clock drives (1).

## 3. Energy and a surviving interference test

Use a canonically normalized scalar coupled with magnitude $\sqrt{4\pi G}$ and no incoming radiation. Define the retarded charge

```math
 b_n(u)=\int J(u+n\cdot x,x)\,d^3x.
```

The outgoing field times radius is $\sqrt{G/(4\pi)}b_n$ up to sign, by the retarded Green function. Integrating its outward energy flux gives

```math
 E_{\rm sc}=G\,\mathbb E_n\int |b_n'(u)|^2du,\qquad
 {\cal K}=\int_{\mathbb R}\omega^6|\widehat Q(\omega)\widehat W(|\omega|)|^2
                \frac{d\omega}{2\pi}.
```

Here $\mathbb E_n$ averages uniformly over directions. For (1) the charge transform on the wave cone is $\omega^2\widehat Q\widehat W$. For the single axial source multiply this by $(1-n_1^2)/2$. Its squared angular average is $2/15$. Therefore
$$
 E_{\rm sc,round}=G{\cal K},\qquad
 E_{\rm sc,axial}=E_{\rm GR,axial}=(2G/15){\cal K},\qquad
 E_{\rm GR,round}=0 .
$$
The gravitational axial expression follows independently from [BalanceSheet](BalanceSheet.md). These energies concern changes from the common static reference, with no accompanying outgoing disturbance from other sources. Restoring the machine's other degrees of freedom requires an energy account at radiative order.

In a free vacuum field driven by prescribed sources the scalar mean occupation $N$ for the spherical displacement obeys

```math
 N=\frac{1}{128\pi}\int_0^\infty y^5
       \mathrm{sinc}^8(y/2)\mathrm{sinc}^{12}(y/120)\,dy
       =0.051390932509\ldots .
```

Opposite drives create displacements differing by a factor two in amplitude relative to one drive. The modulus of the overlap is $e^{-2N}\simeq0.902323780397$. Thus a coherent sign qubit loses nearly ten percent of its visibility to this radiation alone. In the linear gravitational calculation the outgoing radiative modes acquire no record of this spherical change. Both statements leave the apparatus, recoil and other interactions to be accounted for. A loss of visibility alone cannot identify its cause.

**Reproducing the integrals.** Define $a_j$ by grouping the coefficients $(-1)^{l+k}{8\choose l}{12\choose k}$ at $j=|60(4-l)+6-k|$ over $0\le l\le8$, $0\le k\le12$. The product of the sinc powers above times $y^{20}$ equals $60^{12}\sum_j a_j\cos(j y/60)$. Let $I_p$ integrate that product of sinc powers times $y^p$ over the positive half-line. Integration by parts fourteen and twelve times, respectively, gives

```math
 I_5=\frac{\sum_{j>0}a_j j^{14}\log j}{60^2\,14!},\qquad
 I_6=-\frac{\pi\sum_{j>0}a_j j^{13}}{2\cdot60\cdot13!}.
```

The boundary terms vanish by the order-twenty zero at the origin and bounded trigonometric derivatives at infinity. Use the cosine differences from [Pair, section 4](Pair.md). For $I_5$ the zero-frequency term vanishes on differentiation. The code also checks $I_6$ independently via the mean absolute displacement in [Reserve](Reserve.md). The energy in the spherical case in units of $\hbar/T$ is $I_6/(128\pi)$.

## 4. Could a changing clock charge cancel the signal?

A useful test tolerates a continuing change of the clock mass after the run. Take the common static background out of the retarded profile. Write $b_n=b_0+c_n$ for the spherical prediction plus an extra retarded charge and suppose $|c_n(u)|\le m$ in the window used below. This holds for a term $\mu(t) W_m(x)$ with a fixed nonnegative normalized profile and $|\mu|\le m$ at the contributing times. Several such terms cost the sum of their bounds. A bound only on the total instantaneous mass of an arbitrarily rearranged distribution is insufficient because the measurement samples different times across the source.

The main signal $b_0$ is minus the second derivative of the axial average of $Q$. Its first two moments vanish and its second moment about the centre is $-2qT$. It fits in the retarded interval $[-D/2,D/2]$ centred at $3T$, with $D=4.1T$. For an extra profile of radius $33T/640$ all the required source times lie between 0 and $6T$. On this interval use

```math
 P(u)=20(u/D)^3-5u/D,\qquad
 \int P^2\,du=10D/21,\qquad \int|P'|\,du=20/(3\sqrt3)<4.
```

Here $u$ is measured from the interval centre. The polynomial vanishes at both ends. Integration by parts gives $\int P b_0'=120qT/D^3$. The extra piece changes this by at most $4m$ even when it oscillates very quickly. Cauchy–Schwarz now gives a lower bound on the scalar flux in that window,

```math
 \boxed{\displaystyle E_{\rm window}\ge
 \frac{21G}{10D}\left(\frac{120qT}{D^3}-4m\right)_+^2 .}
```

The explicit pulse requires **more than 0.0384 Planck masses** of additional retarded charge amplitude to erase the signal entirely. At $m\le10^{-6}m_{\rm P}$ the surviving scalar energy exceeds $`0.012\,\hbar/T`$. These are conditional amplitude tests. An unknown stress with a large scalar trace can violate the small-charge premise while keeping its mass fixed.

For a compact compensating term $\mu(t) W_m(x)$ alone an exact cancellation would additionally require
$$
 \int \mu=0,\qquad \int t\mu=0,\qquad \int t^2\mu=2qT .
$$
A mass swing can cancel the scalar waveform mathematically. With $W_m=W$, taking $\mu=Q''$ does so. Treating this as a net change to a closed body's material monopole at leading order would violate conservation. Any supporting current and compensating stress must be included.

The window bound uses the classical positive outgoing flux. For a quantum source the total free outgoing energy, when defined relative to vacuum, is at least the energy of its mean displacement, by positivity of mode variances. The window estimate on the mean waveform then bounds that **total** energy. This argument does not assert positivity of a vacuum-subtracted quantum flux restricted to a short interval. A proof for operator-valued sources would still need to establish the stated mean waveform and charge bound on each preparation.

## 5. A genuine escape and a joint test

Even with the **same** mass and current history there is a way to remove spherical scalar radiation. Add a spatial stress
$$
 K_{ij}=\lambda(\partial_i\partial_j-\delta_{ij}\Delta)F,\qquad
 K_{0\mu}=0.
$$
It is separately conserved. It changes the trace charge by $2\lambda\Delta F$. At $\lambda=1$ the new spherical trace charge is $-3LF$, giving no outgoing scalar signal. Its gravitational field has no radiative part either. In fact this stress is spherically symmetric and its spatial transform is pure transverse trace on the wave cone. It is compatible with positive total energy at small enough amplitude. For $|\lambda|\le1$ add $2qG_W/3$ to the reference density to cover the extra pressure. The resulting bound is $50q/d^2$. At one third of the stated drive amplitude this again fits within $800m_{\rm P}$.

This escape motivates measuring two energies on the same calibrated machine. Suppose the rule is linear and rotation invariant, and the spherical drive is the simultaneous sum of three otherwise identical axial changes on perpendicular axes. The scalar axial profile at frequency $\omega$ has the form
$$
 A(\omega)n_1^2+B(\omega),\qquad
 A(\omega)=-\omega^2\widehat Q(\omega)\widehat W(|\omega|)/2 .
$$
Here the coefficient $A$ is fixed by the specified axial model. Allow *any* isotropic correction $B$, including a delayed charge or a transverse stress correction, common under rotation and added linearly. The spherical profile is then $A+3B$. Since $\mathbb E_n n_1^2=1/3$ and $`\mathrm{Var}_n(n_1^2)=4/45`$,
$$
 \mathbb E_n|A n_1^2+B|^2=\frac4{45}|A|^2+|A/3+B|^2 .
$$
Integrate against the positive energy weight. Relative to the gravitational energy of one axial pulse the predicted scalar energies $r$ for one axis and $s$ for the sphere satisfy
$$
 \boxed{s=9r-3/2,\qquad \max(|r-1|,s)\ge3/4.}
$$
The last inequality follows by splitting at $r=1/4$. Matching axial energy forces the factor 7.5 for the sphere. Cancelling the sphere leaves one sixth of the required axial energy. For example, assigning one third of $K_{ij}$ to each axial source gives $r=1/6+5(1-\lambda)^2/6$ and $s=15(1-\lambda)^2/2$. That stress changes no static separated monopole interaction since its extra trace is a spatial Laplacian.

One extension explains which calibration matters. A rotation-invariant, local, linear scalar formed directly from the input tensor $f_{ij}$ and finitely many derivatives has, in Fourier space, an isotropic trace coefficient and a coefficient of $-k_i k_j f_{ij}$. Call the latter $a(\omega,|\mathbf k|^2)$. A static trial with a separated spherical mass and the same Newton charge fixes $a(0,0)=1$ by the axial $1/R^3$ term. A constant trace coefficient would also give a $1/R$ contribution and must be tested separately. Higher spatial Laplacians at zero frequency give contact terms. For any such fixed polynomial $a$, smooth switches stretched to long duration at fixed spatial size make the energy-weighted mean of $|a(\omega,\omega^2)|^2$ approach one by rescaling frequency and dominated convergence. The same sum rule then holds in the slow limit, with an error tending to zero. At a finite duration with unspecified derivatives replace $3/2$ by $3/2$ times that weighted mean. The exact finite test above assumes the specified $A$.

**Limits of the comparison.** An apparatus that changes its supporting stress depending on the complete command, a nonlinear source, a new direction-dependent response, or another radiating field need not obey the sum rule. A nonspherical leak in the actual gravitational source can also spoil the zero prediction. To apply the test one must verify the current, stresses and angular response, check additivity and include the apparatus in the energy accounting. Comparing stored clock energy alone is insufficient.

[Charge.py](Charge.py) checks the radial transfer bounds, the two spectral integrals, sample stress changes and the finite-window margin using rational arithmetic. The conservation argument, the general energy identity and the physical identification of the sources are separate from those calculations.
