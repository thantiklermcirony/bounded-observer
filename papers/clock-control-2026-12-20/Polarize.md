# Turn one of the two meters

[Guide](One-Axis-Is-Not-Enough.pdf) · [Two meters](Pair.md) · [Finite clocks](CausalMeter.md) · [Light and gravity](LightTest.md) · [Calculation](Polarize.py) · [Output](Polarize.txt)

Two models agree on the one-axis experiment. They predict the same outgoing energy and noise for a commanded quadrupole and the same reply from a second, parallel quadrupole. One field has transverse traceless tensor polarizations. The other is a scalar. **Keep the receiving meter fixed and turn the source through a right angle.** A combination of the two responses must then vanish in the tensor model. In the scalar model it survives.

This note gives two tests. One uses the phase of the reply across two separated labs. The other compares fluctuations at a single lab. They make different assumptions about which controls can be built. All numbers are conditional predictions. For established work using directions and detector patterns to test gravitational polarizations, see [Nishizawa et al.](https://arxiv.org/pdf/0903.0528#page=2).

## 1. What the original orientation cannot tell us

Use $c=1$, the free vacuum and the pulse conventions of [Pair](Pair.md). The sign of a pulse is a qubit label. The raw quadrupole for direction $a$ is $q s(t)aa^t$ times this label. The real switch $s$ has compact support and the spatial shape $W$ is nonnegative, radial and of unit integral. The tensor model uses the linear tidal coupling with kinetic coefficient $\mu=1/(32\pi G)$. The scalar has kinetic density $\dot\varphi^2/2$ and source
$$
 \sqrt{4\pi G}\left[M W_m+\frac{q}{2} Zs(t)
                 (\partial_{aa}-\nabla^2) W\right] ,
$$
with a static mass term and $\partial_{aa}=(a\cdot\nabla)^2$. Its separated static mass attraction has the Newtonian strength. See [LightTest](LightTest.md) for the gravitational interpretation. We compare the sign-dependent linear couplings. The coherent preparation of these sources and the subtraction of other interactions are inputs.

For a wave travelling along $n$ set $P=I-nn^t$, $A=a^t P a$, $B=b^t P b$ and $C=a^t P b$ for unit axes $a,b$. Strip off the common strength and frequency factors. The two angular kernels are
$$
 K_2(a,b;n)=2C^2-AB,\qquad K_0(a,b;n)=AB .
$$
The tensor projector is $`\Pi F=PFP-\tfrac12 P\,\mathrm{tr}(PF)`$. Thus $K_2=2(aa^t):\Pi(bb^t)$ with ordered entries. The scalar multiplies each port by $k^2 A$ or $k^2 B$. Both use the same response prefactor. More precisely, the commutator multiplied by $i$ in the gain of Pair, with switch weights removed, has Fourier multiplier

```math
 \frac{\pi G q_a q_b}{\hbar}\,
 \widehat W_a(k)\widehat W_b(k)\, k^4 K_j(a,b;n)
 \frac{\sin(kt)}{k},\qquad k=|\mathbf k|,\quad n=\mathbf k/k .
```

In the tensor case $1/(16\mu)=2\pi G$, and the projector contributes $K_2/2$. In the scalar case squaring the coupling contributes $4\pi G/4$. For the symmetrized free vacuum covariance replace $\sin(kt)/k$ by $\cos(kt)/(2k)$. The position phase is understood in inverse Fourier measure $d^3k/(2\pi)^3$.

The determinant of the two projected vectors' Gram matrix gives
$$
 K_0-K_2=2(AB-C^2)=2[n\cdot(a\times b)]^2 .
$$
For parallel axes the difference is zero at **every** wave vector. This explains why changing the switch duration, distance or strength alone cannot break the degeneracy of these aligned linear ports. When the axes differ, the multiplier difference contains a factor $k^2$ times a polynomial quadratic in $\mathbf k$. The static propagator cancels that $k^2$, leaving a spatial contact term. A purely static comparison of disjoint quadrupoles still misses the difference.

For comparison allow a sum of independent tensor and scalar fields with fractions $1-f,f$ of the same Newtonian strength, $0\le f\le1$. Then $K=(1-f)K_2+f K_0$ for the commutator and vacuum covariance. Here $f$ is constant across the pulse spectrum and is a fraction of **squared** couplings.

## 2. A null test with disjoint meters

Put the centres on axis 1 a distance $R$ apart. Keep A's receiving axis along $e_1$ and turn B's axis to make angle $\theta$ with it. Use the same compact radial profiles throughout, with disjoint supports. Write $u_\parallel$ for the B-to-A gain when both are axial and $u_\perp$ when B is along $e_2$. Axial symmetry and linearity in $bb^t$ imply
$$
 u(\theta)=u_\parallel\cos^2\theta+u_\perp\sin^2\theta .
$$
Adding the gains of three orthogonal B axes corresponds to the identity matrix at B. Hence $U=u_\parallel+2u_\perp$ vanishes exactly for the tensor. Equivalently $u(\theta)=0$ at $\cos^2\theta=1/3$ for that field. The two-orientation combination is stationary to first order in an error about the right angle.

**The scalar value.** Use identical time profiles and write
$$
 A_s(l)=\int s(t)s(t-l)dt,\qquad
 F(R)=\mathbb E_\zeta[A_s(R+\zeta)]/R .
$$
Here $\zeta$ is the difference of two independent axial coordinates drawn from the radial profiles. The two shell averages in [Pair, section 3](Pair.md) apply before differentiating the retarded kernel, with the radii held fixed. For the scalar the response is $Gq^2/(4\hbar)$ times the two spatial operators acting on $F$. For parallel axes the derivative is
$$
 (\partial_2^2+\partial_3^2)^2 F
 =8(F''/R^2-F'/R^3).
$$
For the right angle it is
$$
 (\partial_2^2+\partial_3^2)(\partial_1^2+\partial_3^2)F
 =2F'''/R .
$$
Both follow by expanding $F$ in transverse displacement at the axis. The sum removes the terms proportional to $A_s$ and $A_s'$. Thus for the mixture

```math
 U=f\,\frac{Gq^2}{\hbar}
 \mathbb E_\zeta\!\left[
 \frac{A_s'''(R+\zeta)}{R^2}-\frac{A_s''(R+\zeta)}{R^3}\right].
```

This is a finite-time effect. If the compact pulses end before a causal signal can travel between the supports all these derivatives vanish too.

### Size of the effect

Take $s(t)=b_4(t/T)$, the convolution of four unit boxes evaluated at $t/T$. Put $x=R/T=1/2$ and $\Lambda=2Gq^2T/(\hbar R^5)$. Both radii are at most $R/10$. Then $z=(R+\zeta)/T$ lies in $[0.4,0.6]$. Use
$$
 A_s(Tz)=T a(z),\qquad
 a(z)=151/315-z^2/3+z^4/9-z^6/36+z^7/144 .
$$
In the following expressions derivatives act on $a$ before averaging,

```math
 u_\parallel=\Lambda\,\mathbb E[3a-3x a'+x^2 a''],\qquad
 U=f\,\frac{\Lambda x^2}{2}\,\mathbb E B(z),\quad B(z)=x a'''(z)-a''(z) .
```

[The checker](Polarize.py) uses Bernstein coefficients on the whole interval to establish $`1.52<u_\parallel/\Lambda<1.54`$ and $`-4.1<B''<0`$. The normalized shift $\zeta/T$ has zero mean and variance at most $1/600$ by isotropy and the radius bound. Taylor's theorem gives
$$
 \frac{169}{192}-\frac{4.1}{1200}\le\mathbb E B\le\frac{169}{192}.
$$
The specific six-shell profiles of [Drive](Drive.md) give $\mathbb E B\simeq0.879693474$ by exact moments of twelve independent uniform projections.

## 3. Reading the difference without knowing the local phase

Use four preparations. For each orientation $j=\parallel,\perp$ put A in plus and B in a definite sign $\sigma=\pm1$. In independent repetitions measure the real and imaginary quadratures
$$
 z_{j,\sigma}=\langle X_A\rangle_{+,\sigma}
               -i\langle Y_A\rangle_{+,\sigma}
             =e^{-2v_A}e^{i\theta_j+2i\sigma u_j}.
$$
This uses Pair's prescribed linear interaction with scalar commutators. The local phase $\theta_j$ may change when the instrument rotates, but must be common to the two signs in that orientation. Build
$$
 P_j=\frac{z_{j,+}\overline{z_{j,-}}}
             {|z_{j,+}\overline{z_{j,-}}|},\qquad
 {\cal P}=P_\parallel P_\perp^2=e^{4iU}.
$$
This cancels the local phases and avoids taking a branch of an angle. An additional interaction depending on the two signs will generally survive.

| Strength | Ideal tensor | Ideal scalar phase of $\mathcal P$ for six shells |
|---|---|---:|
| $\Lambda=1/2$ as in Pair | $+1$ | $0.21992337$ radians |
| $\Lambda=7$ | $+1$ | $3.07892716$ radians |

The second choice increases both raw pulse amplitudes by $\sqrt{14}$. It is a new prescribed-source setting. The material mass and coherence margins for the original example must be rechecked before applying this setting to a device.

**Error allowances.** Take the parallel run, A's axis and the centre line as calibrated. In the other run allow at most two degrees of error in B's right angle, so $\cos^2\theta\le1/800$. Allow a multiplicative error $|\eta|\le0.01$ in B's pulse amplitude there. Keep the profiles, delay and receiver fixed. Then
$$
 \widetilde u_\perp=(1+\eta)[u_\perp+(u_\parallel-u_\perp)\cos^2\theta] .
$$
Since $0\le U\le u_\parallel$, the change in $4U$ is bounded by

```math
 4(1.54)\Lambda\,[0.01+3(1.01)/800].
```

This treats a relative strength error between runs. An error in the common strength or other geometry would require a further allowance.

From [Pair, section 4](Pair.md), $`v_A\le\Lambda\,72\log(4/3)/(480\pi)`$ in either model. The common radius of the complex quadratures is therefore above $r=0.986$ at the first setting and above $r=0.80$ at the second. If each estimated complex number is within distance $`e<r`$ of its ideal value for that run, its phase changes by at most $\arcsin(e/r)$. The product costs at most six times this error. Include any additional loss of visibility or sign-dependent offsets in the complex error budget.

| Strength | Allowed $e$ | Total phase error below | Tensor prediction | Scalar prediction |
|---|---:|---:|---|---|
| $1/2$ | 0.005 | 0.074 radians | $\lvert\mathrm{Im}{\cal P}\rvert<0.074$ | $\mathrm{Im}{\cal P}>0.14$ |
| $7$ | 0.02 | 0.750 radians | $\mathrm{Re}{\cal P}>0.71$ | $\mathrm{Re}{\cal P}<-0.65$ |

The bounds hold for the full range of radial profiles above. The checker uses $\sin t\ge t-t^3/6$ and $\cos t\ge1-t^2/2$ on the requisite small angles. For a mixture the ideal distance of $\mathcal P$ from phase zero around the unit circle is $f\Lambda\mathbb E B/2$ in both settings, since even the largest value is below $\pi$. Use circular distance when combining errors near the negative real axis.

If the entire complex error allowance is statistical, independent bounded $\pm1$ shots with fixed laws give one sufficient sample size. For $N$ shots in each of the eight real quadrature estimates, the probability of any complex error exceeding $e$ is at most $16\exp(-Ne^2/4)$ by Hoeffding's inequality and the union bound. Taking $N=24/e^2$ makes this below 4 percent. This gives 960,000 or 60,000 trials **per real quadrature**, respectively. It is a conservative design estimate. Drifts, losses, other channels of influence and the accuracy of the axes require separate checks.

## 4. A second test in one lab

Use identical radial smearing and timing for two superposable quadrupole patterns in the same place. Let $V(a)$ denote the vacuum variance of one integrated coupling. Write $V(a\pm b)$ for the variance with both dyads $aa^t\pm bb^t$ applied, keeping each coefficient fixed. These symbols do not mean a source along the vector $a\pm b$. The symmetrized covariance is $[V(a+b)-V(a-b)]/4$. In the ideal vacuum experiment one can extract each variance as $-\tfrac12\log |z|$ from the visibility of a single sign qubit. This procedure requires independent accounting for any apparatus dephasing.

Isotropic angular averaging gives $\langle K_j(a,a)\rangle=8/15$. For $d=a\cdot b$, the covariance divided by the solo variance $V$ is
$$
 \rho_2=\frac{3d^2-1}{2},\qquad
 \rho_0=\frac{3+d^2}{4}.
$$
Indeed $\langle(a\cdot n)^2(b\cdot n)^2\rangle=(1+2d^2)/15$ and $\langle[n\cdot(a\times b)]^2\rangle=(1-d^2)/3$. Orthogonal axes give the following distinct results. The trace column uses three equal orthogonal drives.

| Field | $\rho$ | $V(a+b)/V$ | $V(a-b)/V$ | $V(\text{trace})/V$ |
|---|---:|---:|---:|---:|
| Tensor | $-1/2$ | $1$ | $3$ | $0$ |
| Scalar | $3/4$ | $7/2$ | $1/2$ | $15/2$ |

The sign of the sum-minus-difference test already distinguishes the two pure cases. The trace null holds mode by mode for the tensor, without any assumption on the pulse shape beyond identical weighting at the three ports. There is a separate resolved-direction comparison. For a wave normal to the two orthogonal probe axes, the two tensor projections are exact negatives and the two scalar ones coincide. The normalized covariance there is $-1+2f$ for the mixture. The isotropic orthogonal result is $-1/2+5f/4$. These are different observables. See [LightTest](LightTest.md) for comparison with light propagation.

## 5. What can be forced without choosing either field?

The following reconstruction is conditional on **mode-resolved** calibration. An integrated solo variance in one instrument is too little information. Fix a propagation direction and frequency and remove the common strength. Assume the response to a real symmetric source matrix $Q$ is linear into a complex amplitude space with positive norm, and that for every real $a$

```math
 \|L(aa^t)\|^2=(a^t P a)^2 .
```

Homogeneity extends measurements of unit axes to this equation. Then the real part of the cross inner product has to be a convex combination of $K_2$ and $K_0$ at that mode. This conclusion requires no prior choice of the number of polarizations.

**Proof.** The norm condition gives $L(nn^t)=0$. Put $a=n+t e$ for transverse $e$. The squared norm starts at order $t^4$, so $L(ne^t+en^t)=0$ as well. Choose two orthogonal unit transverse axes and let $e_\theta$ denote a direction in their plane. Linearity gives
$$
 L(e_\theta e_\theta^t)=v_0+v_c\cos(2\theta)+v_s\sin(2\theta).
$$
Equate the four nonconstant real Fourier coefficients of its squared norm to zero. The three vectors are mutually orthogonal in the **real** inner product $`\mathrm{Re}\,\langle\cdot,\cdot\rangle`$, and

```math
 \|v_0\|^2=f_k,\qquad \|v_c\|^2=\|v_s\|^2=1-f_k,\qquad 0\le f_k\le1 .
```

The real overlap for two transverse unit directions is consequently $f_k+(1-f_k)\cos(2\theta-2\theta')$. Restoring the transverse lengths gives exactly $f_k K_0+(1-f_k)K_2$. A rotationally invariant scalar port at fixed $n$ has $v_c=v_s=0$, since it cannot respond to turning a transverse dyad around $n$.

**What the null earns.** The trace amplitude is $2v_0$. With an isotropic common positive spectral weight the trace variance divided by solo variance equals $(15/2)\langle f_k\rangle$ even if $f_k$ varies with direction and frequency. Thus a vanishing trace variance forces $f_k=0$ almost everywhere on the sampled spectral support. A measured upper limit on the ratio gives $2/15$ times that limit on the corresponding weighted mean. The real transverse correlations are then fixed to the same precision in the weighted sense. This inference uses positivity. Cancellation of a signed response integral alone would not give it.

**What the null leaves open.** Even at $f_k=0$ a single complex amplitude $e^{2i\theta}$ has the same real angular overlaps as two real tensor components. Its imaginary cross term differs. To require two independent complex polarization amplitudes one can additionally measure the complex overlap of transverse dyads at $0$ and $\pi/4$. If both norms are one and this overlap vanishes, the Hermitian Gram matrix has rank two. Reflection invariance of that Gram matrix also kills the imaginary term by reversing the sine component. These statements concern a linear source-to-mode map at a resolved mode. [TensorChoice](TensorChoice.md) gives further restrictions across frequencies from the global causal spectrum. They do not prove nonlinear Einstein dynamics, universal matter coupling or a microscopic origin of spacetime.

[Polarize.py](Polarize.py) checks 750 tensor contractions, the angular averages, the independent radial derivative formulas on the polynomial basis, the finite-size and error bounds and the trial counts. The reconstruction argument is a written proof.
