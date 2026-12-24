[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R105/Fields/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A light signal and a rest standard that gravitate

[R105](../README.md) · [Replay](../../../../papers/observation-2026-12-24/Inside-R105/Fields/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R105/Fields/results.txt)

**An exact classical realization.** Two circular waves propagating in opposite directions can give a local light frequency independent of where the receiver sits. By themselves they push hardest in the direction of travel. A third, uniform electric field can cancel that pressure difference at every event. A pressureless material carrying an internal oscillator supplies a rest frequency. Put all three gauge fields, the material, a massless scalar and the metric into one action. The total apparatus energy on this solution is exactly

$$
E_{\rm app}=mN+kJ/a .
$$

The rest phase and the optical phase inferred from the waves advance at $m$ and $k/a$. Gravity responds to the full energy and pressure. There is no averaging over waves, expansion cycles or orientations and no assumption of high frequency.

This realizes the Einstein side of the R104 volume comparison with additional, specified classical matter. It assumes three independent Abelian gauge fields and a dust oscillator of chosen frequency. A single ordinary electromagnetic field cannot supply the required isotropic stress by itself. A mass term for ordinary homogeneous scalar oscillators also fails an exact test below. No local dynamics for the rival bouncing metric is assumed. Section 6 shows how a calibrated history can determine an unknown homogeneous gravitational law while both instruments stay on.

## 1. One local action

Take signature $(-,+,+,+)$, light speed one and a flat three-torus of unit coordinate periods. Use proper time $\tau$, metric $ds^2=-d\tau^2+a^2d\mathbf{x}^2$, volume $V=a^3$, expansion $H=\dot a/a$, and conformal time $d\eta=d\tau/a$. A dot means a proper-time derivative. Start with

```math
S=\int d^4x\,\sqrt{-g}\left[
\frac{\mathcal R}{16\pi G_{\rm N}}
-\frac12(\nabla\phi)^2-\frac14\sum_{s=+,-,0}F^{(s)}_{\mu\nu}F_{(s)}^{\mu\nu}\right]+S_{\rm rest},
\qquad F^{(s)}=dA^{(s)} .
```

The three Maxwell stresses add without cross terms. The scalar is homogeneous, with conserved $P=V\dot\phi\ne0$ and density $D/V^2$ for $D=P^2/2$. The torus is a choice of boundary conditions. Only the total stress must be homogeneous and isotropic. Individual electromagnetic waves are inhomogeneous.

For the material, let $L^\mu$ be a future timelike vector **density**, $|L|=\sqrt{-g_{\mu\nu}L^\mu L^\nu}$, $U^\mu=L^\mu/|L|$, and $n=|L|/\sqrt{-g}$. Give each flow line a pair of internal quadratures $Q,R$ with $e=(R^2+m^2Q^2)/2>0$. Use the first-order action

```math
S_{\rm rest}=\int d^4x\,\left[L^\mu(\partial_\mu\lambda+R\,\partial_\mu Q)-|L|\,e\right].
```

Variation of $\lambda,R,Q$ yields conservation $\partial_\mu L^\mu=0$ and exact equations $U\cdot\partial Q=R$, $U\cdot\partial R=-m^2 Q$. Thus $e$ is conserved along each line and $Z=R+i m Q$ rotates at $m>0$. Varying the metric at fixed $L^\mu$ gives $T_{\mu\nu}=n e U_\mu U_\nu$. Varying $L^\mu$ also requires

```math
\partial_\mu\lambda+R\,\partial_\mu Q+eU_\mu=0 .
```

The homogeneous solution has $L^\mu=(\mathcal C,0,0,0)$ with $\mathcal C>0$ constant, and $\dot\lambda=e-R^2$. All these equations hold together. The cell energy $\mathcal C e$ is constant. Pressure and momentum density vanish.

The model is a current description of dust with an internal phase. Set $I=e/m$, $\theta=\arg Z$. Then $`R\,dQ=I\,d\theta+d(I\sin\theta\cos\theta)`$. Absorb the exact differential in $\lambda$. At fixed $\mathcal C$ the integrated canonical action of the phase is $N=\mathcal C I$ and the energy is $mN$. The oscillator has no additional bare rest mass. The frequency is an input in its proper-time Hamiltonian. The phase origin on each line can be relabelled. The useful quantity is the **increment**. A coupling that actually reads the quadratures remains to be supplied. Pressureless flow is used only in the smooth comoving sector.

For the fluid variational framework see [Brown, equations 6.11–6.14](https://arxiv.org/pdf/gr-qc/9304026#page=35). The oscillator coordinates make the choice of the internal reading explicit.

## 2. A balanced set of Maxwell fields

Let $k=2\pi l$ with $l$ a positive integer, $\psi=k\eta+\psi_0$ and $C>0$. In temporal gauge the two travelling waves are

```math
\begin{aligned}
\mathbf n_\pm&=\pm\mathbf e_3,\quad \mathbf e=\mathbf e_1,\quad \mathbf f_s=\mathbf n_s\times\mathbf e,\quad
\alpha_s=k\mathbf n_s\cdot\mathbf x-\psi,\\
\mathbf u_s&=\mathbf e\cos\alpha_s+\mathbf f_s\sin\alpha_s,\qquad
\mathbf t_s=\partial_{\alpha_s}\mathbf u_s,\qquad
\mathbf A_s=C\mathbf u_s.
\end{aligned}
```

Four-dimensional Maxwell theory in these conformal coordinates has the flat transverse equation $\partial_\eta^2\mathbf A=\Delta\mathbf A$ and $\nabla\cdot\mathbf A=0$ for these potentials. The factors of $a$ cancel in the action. Both waves satisfy the equations. In the comoving orthonormal frame

$$
\mathbf E_s=-\partial_\eta\mathbf A_s/a^2=(kC/a^2)\mathbf t_s,\qquad
\mathbf B_s=\nabla\times\mathbf A_s/a^2=-(kC/a^2)\mathbf u_s .
$$

Each is a null wave of density $w=k^2C^2/a^4$, energy flux $w\mathbf n_s$ and spatial stress $w\mathbf n_s\mathbf n_s^\top$. Their fluxes cancel. The sum of the spatial stresses is $\mathrm{diag}(0,0,2w)$.

For the third field set $\mathbf A_0=-p_0\eta\mathbf e_3$ with $`p_0=\sqrt{2}\,kC`$. The homogeneous electric solution has $\mathbf E_0=p_0\mathbf e_3/a^2$, $\mathbf B_0=0$. Its density is $w$ and its stress is $\mathrm{diag}(w,w,-w)$. The total density is $3w$, total flux zero and pressure $w$ along every direction. With arbitrary component densities $w_+,w_-,w_0$ the flux along axis three is $w_+-w_-$ and longitudinal minus transverse pressure is $w_++w_--2w_0$. Exact balance requires equal densities. All three redshift as $a^{-4}$, so one initial tuning suffices.

**Why three independent fields?** For any real Maxwell fields define complex vectors $\mathbf Z_s=\mathbf E_s+i\mathbf B_s$. Zero total flux makes the imaginary antisymmetric part of $\sum_s\mathbf Z_s\mathbf Z_s^\dagger$ vanish. For isotropic stress its real part must be $(2\rho/3)I_3$ by the Maxwell stress formula, with $\rho$ the summed density. This matrix has rank three if $\rho>0$. Each independent field contributes rank at most one. This lower bound applies pointwise to the Maxwell sector with other matter separately isotropic. Adding waves in one field produces interference terms and leaves that field's rank bound unchanged. Compare the different homogeneous triplet configuration of [Tishue and Caldwell](https://arxiv.org/abs/2105.08073).

**Canonical energy.** The momentum in temporal gauge is $\boldsymbol\Pi_s=\partial_\eta\mathbf A_s$. On the travelling family the unit-cell integral of $\boldsymbol\Pi_s\cdot d\mathbf A_s$ is $`j_s\,d\psi_s`$, $j_s=kC^2$. The conformal energy is $k j_s$. For the uniform mode write $A$ for its third component and $\Pi=-p_0$. Set $j_0=\Pi^2/(2k)$ and $\psi_{\rm el}=kA/\Pi$ on a local nonzero-momentum chart. Then $`\Pi\,dA=j_0\,d\psi_{\rm el}+d(A\Pi/2)`$ and $\partial_\eta\psi_{\rm el}=k$. This is a local linear coordinate for a uniform electric flux. It need not be a periodic angle. At balance all three $j$'s are equal. With phase offsets fixed, their sum $J=3kC^2$ is conjugate to the common advancing coordinate. The proper energy is $kJ/a$. Only the travelling fields are used for the optical reading.

If every component must travel, use four independent circular waves instead. The four unit directions $(\pm1,\pm1,\pm1)/\sqrt3$ with positive product sum to zero and their outer products sum to $4I_3/3$. Take $`k=2\pi\sqrt3\,l`$ and equal amplitudes. The same energy and pressure laws follow with $J=4kC^2$. Fewer than four positive null beams cannot have zero weighted mean and full-rank second moment since the mean condition makes their directions linearly dependent.

## 3. The local reading survives the balancing

Use a **bilinear** dot product without complex conjugation on the two travelling fields. With the displayed polarizations,

$$
W=\mathbf Z_+\cdot\mathbf Z_-=-2(kC)^2a^{-4} e^{2i\psi}.
$$

Indeed $\mathbf t_s-i\mathbf u_s=e^{-i\alpha_s}(\mathbf f_s-i\mathbf e)$, and the two spatial phases cancel. The real and imaginary parts of $W$ are the mixed Maxwell invariants up to convention-dependent factors. They use field strengths and require no choice of vector potential or spatial axes at readout. The total stress has no such phase signal. Access to the two **distinct** fields matters.

Along the comoving material line,

$$
r=\frac{\mathrm{Im}(\dot W/W)}{2\mathrm{Im}(\dot Z/Z)}
=\frac{k}{ma}.
$$

The same ratio results on using any common monotonically advancing time label. In particular the massless scalar can mark both endpoints of a reading. The product used to read $W$ is an observable of the free fields. It is absent from the action, where a dynamical mixing term would change the stress test. No detector or record storage has been included.

## 4. Exact backreaction and a different kind of oscillator

Combining the stresses gives the local Einstein source

$$
\rho=\frac D{V^2}+\frac{mN}{V}+\frac{kJ}{V^{4/3}},
\qquad p_{\rm tot}=\frac D{V^2}+\frac{kJ}{3V^{4/3}} .
$$

It obeys $\dot\rho=-3H(\rho+p_{\rm tot})$. There is no residual momentum density or anisotropic stress. Therefore the flat Friedmann metric solves the local Einstein equations with $H^2=(8\pi G_{\rm N}/3)\rho$ and $\dot H=-4\pi G_{\rm N}(\rho+p_{\rm tot})$. With $\gamma=6\pi G_{\rm N}$ and $p_V$ conjugate to $V$, the proper-time constraint is

$$
0=-\gamma Vp_V^2+D/V+mN+kJ V^{-1/3}.
$$

The energies derived separately give the same pressures by volume differentiation. At fixed scalar charge and apparatus actions this is precisely the R104 homogeneous apparatus law on the Einstein branch. The gauge fields and dust add degrees of freedom outside its scalar-only classification.

**Why a collection of ordinary massive scalar oscillators cannot simply replace the dust.** Consider any finite number of homogeneous, minimally coupled, canonical real fields $\chi$ with a common mass $m>0$ and no other interactions. A complex field counts as two real fields. On an open expanding interval, constant nonzero cell energy requires zero summed pressure by energy conservation. Thus $|\dot\chi|^2=m^2|\chi|^2$ and $S=|\chi|^2$ scales as $V^{-1}$. The field equations imply

$$
\ddot S+3H\dot S=2|\dot\chi|^2-2m^2|\chi|^2=0 .
$$

But $\dot S=-3HS$ makes the left side $-3\dot H S$. This would force $\dot H=0$, incompatible with the gravitating sources above. Quadrature phases do not cure this obstruction. The rapid-oscillation approximation is useful in its own regime, as in [Turner](https://doi.org/10.1103/PhysRevD.28.1243). Here each oscillator is carried by a conserved material current, a different local action.

**Changing volume labels.** For the R104 passive map $V_B=T V_E$, $d\tau_B=T d\tau_E$ on constrained orbits, the entire constraint transforms by $1/T$. In particular

$$
E_{{\rm app},B}=\frac{mN}{T}+\frac{kJ}{a_B T^{2/3}} .
$$

The ratio of the two transformed rates is $k T^{1/3}/(m a_B)=k/(m a_E)$. A new name for the volume cannot change the field record. Keeping $mN+kJ/a_B$ instead would posit different matter dynamics. No construction of that local rival follows from this chapter.

## 5. Finite observations and an error budget

Use scalar marks $x=\sqrt{2\gamma}\mathrm{sgn}(P)(\phi-\phi_0)$, so $\dot x=2\sqrt{\gamma D}/V$. In the numerical example take dimensionless units
$$
\gamma=1/4,\quad D=\mathcal C=1,\quad V(0)=1,\quad
m=6,\quad k=2\pi,\quad mN=1/8,\quad kJ=1/5 .
$$
On the expanding Einstein branch define $\ell=\log V$ and use primes for derivatives in $x$. The exact constraint yields
$$
\ell'=\sqrt{F(V)},\qquad F(V)=1+V/8+V^{2/3}/5 .
$$

The fractional load relative to the massless scalar is $F-1$. Take three marks $-h,0,h$ with $`h=\mathrm{arcosh}\,\sqrt2`$, each read over $[x-\Delta,x+\Delta]$, $\Delta=0.01$. At each mark measure endpoint ratios

$$
r_{\rm win}=\frac{\arg(W_{\rm end}/W_{\rm start})}{2\arg(Z_{\rm end}/Z_{\rm start})}.
$$

**No phase wrapping in this example.** As long as $F-1\le1$ throughout the interval, $|\ell'|\le\sqrt2$ and hence $`1/M_*\le V\le M_*`$ with $`M_*=\exp(\sqrt2(h+\Delta))<3.528`$. But $`F(M_*)-1<0.905`$. Starting at $V=1$, a first violation is impossible. This bootstrap uses only the derivative bound, so it also holds in the conditional homogeneous comparison below.

Here $d\tau/dx=V$, $d\eta/dx=V^{2/3}$. True increments of $\arg Z$ lie between $`2m\Delta/M_*`$ and $`2m\Delta M_*`$, hence between $0.034$ and $0.424$ radians. For $\arg W$ the bounds are $`4k\Delta/M_*^{2/3}`$ and $`4k\Delta M_*^{2/3}`$, between $0.108$ and $0.583$. Both remain below $\pi$. Two endpoint samples suffice for the increments on this branch.

Suppose each complex endpoint value has additive error bounded by $\epsilon$ times its own magnitude. The disk of possible values gives at most $\arcsin\epsilon$ angular error by the tangent from zero. Put $d=2\arcsin\epsilon$. When $d$ is smaller than the arc lower bounds and cannot cause wrapping at the upper bounds, the log reading error from the endpoints is bounded by

```math
-\log\left(1-\frac{dM_*}{2m\Delta}\right)
-\log\left(1-\frac{dM_*^{2/3}}{4k\Delta}\right).
```

For $\epsilon=7\times10^{-5}$ this is below $0.00542$. This is a required precision on **processed** complex amplitudes. Preparation, matter couplings, calibration and the feasibility of that precision remain open.

### The calculated three readings

The replay evolves the coupled volume momentum and field quadratures in scalar time. It checks the constraint and apparatus loads at every integration step. Independent quadrature of $dx=d\ell/\sqrt{F}$, $d\tau=Vdx$, $d\eta=V^{2/3}dx$ checks all nine times and volumes.

| Scalar mark | Volume | Instantaneous ratio | Two-endpoint ratio |
|---:|---:|---:|---:|
| $-h$ | 0.37694973 | 1.44966440 | 1.44964847 |
| $0$ | 1.00000000 | 1.04719755 | 1.04718395 |
| $h$ | 2.95416541 | 0.72982211 | 0.72980877 |

The apparatus reaches **78.97%** of the scalar energy at the last window edge. For $\mathcal S=r_-r_+/r_0^2$, the instantaneous result is **0.96477769** and the two-endpoint result is **0.96477452**. These numbers are calculated, with no observations of cosmological data.

### How much separation remains under the R104 rival assumption?

The window ratio is a positive average of $r$ weighted by $`d\theta=m\,d\tau`$. Thus the absolute log error from using a window is at most $\sqrt2\Delta/3$ per reading. On the Einstein branch $\ell''=V/16+V^{2/3}/15\in[0,1/2]$ because $F-1\le1$. Integrating twice over the marks yields $-h^2/6\le\log\mathcal S_{\rm E}\le0$ for instantaneous readings.

For comparison **only**, suppose the zero-tail bouncing law holds in the chosen time and density units, with the same material phase laws and loads imposed on its own volume. Set the minimum $V_b=1$, so $\rho_c=F(1)$ in these units. Assume a smooth join with no waiting. Then

$$
(\ell')^2=F(V)\left[1-V^{-2}F(V)/F(1)\right] .
$$

This gives the same upper bound on $|\ell'|$ used above. For $V\ge1$ the right side also exceeds or equals $1-V^{-2}$ because $F(V)/F(1)\ge1$ and
$F(1)-V^{-2}F(V)=1-V^{-2}+(1-V^{-1})/8+(1-V^{-4/3})/5$.
Integration from the minimum gives $V(\pm h)\ge\cosh h$. Thus $\log\mathcal S_{\rm B}\le-2\log(\cosh h)/3$.

With exact scalar marks and a total additional log error at most $\sigma=0.007$ per reading, including endpoint errors, the two worst-case ranges for the log statistic are separated by at least

$$
\frac23\log(\cosh h)-\frac{h^2}{6}-8\left(\sigma+\frac{\sqrt2\Delta}{3}\right)>0.00786 .
$$

A common affine drift in log gain at the three centres cancels. Any unaccounted nonlinear drift, mistimed marks or disturbance of the chosen fields can invalidate the comparison. This separation is conditional on two proposed histories. Only the Einstein history here comes with a coupled local field solution.

## 6. Reconstructing a homogeneous law while the instruments stay on

There is a second use of the same signals. Write $s=2\sqrt{\gamma D}$ for the fixed positive scalar calibration in $\dot x=s/V$. The field phases obey

$$
\frac{d\theta}{dx}=\frac{mV}{s},\qquad
\frac{d\psi}{dx}=\frac{kV^{2/3}}{s}.
$$

Thus the two powers of volume used in the [three-pulse question](../Echo/README.md) also appear as **continuous classical phase rates** at finite loading. This supplies the response laws, without supplying a switchable quantum interaction. The clock coordinate here is always the calibrated scalar. It need not equal a momentum-based geometric time in a loaded universe.

To see how much can be inferred, suppose the *homogeneous* constraint is

$$
C=-Vg(p_V)+D/V+mN+kJ V^{-1/3}=0
$$

for an unknown smooth function $g$. Keep $s$ fixed as a clock convention even when varying $g$. Assume the apparatus constants and the absolute ratio calibration are known and the apparatus remains on the same canonical matter branch. An instantaneous record gives $V=(k/(mr))^3$. The constraint and $\dot p_V=-\partial_V C$ give a direct reconstruction

```math
\begin{aligned}
g(p_V(x))&=D/V^2+mN/V+kJ/V^{4/3},\\
p_V(x_2)-p_V(x_1)&=\frac{1}{s}\int_{x_1}^{x_2}
\left(\frac{2D}{V}+mN+\frac{4kJ}{3V^{1/3}}\right)dx .
\end{aligned}
```

The integrand is strictly positive. These two formulas fix the graph $g(p_V)$ along the measured history up to translation in $p_V$, even at a turn in $V$. They require no differentiation of noisy volume data. A full graph requires coverage of the interval. Three isolated readings alone do not supply it. Consistency can also be checked by $\dot V=-Vg'(p_V)$ if an interval of constant volume is proposed.

**A finite-resolution test.** For a candidate expanding Einstein branch $`g=\gamma(p_V-p_*)^2`$ with $`p_V<p_*`$, every ordered pair $`x_1<x_2`$ must satisfy

```math
\frac{\sqrt{g_1}}{\sqrt{g_2}+\sqrt\gamma\,\Delta p_V}=1.
```

If $|\log(\widehat r/r)|\le\zeta$ pointwise, the error in $\log V$ is at most $3\zeta$. Positivity of all source terms bounds the errors in $\log\sqrt g$ and $\log\Delta p_V$ by $3\zeta$ each. The log test ratio therefore changes by at most $6\zeta$. These estimates apply also to a piecewise constant reconstruction. A known bound $|d\log V/dx|\le L$ and a maximum bin width $b$ allow an integrated phase ratio in each bin. Since this is a weighted average, add $Lb/3$ to the log ratio error to cover every point in that bin. No sampling bound without a variation or equivalent regularity condition is implied.

The replay uses the two endpoint phases at every integrator step to reconstruct the momentum increment from the central mark in each direction. The absolute log error in its magnitude stays below $10^{-6}$ in this noiseless numerical test. The analytic bound allows observation error and can be much looser. The reconstruction presumes calibrated matter and the given form of the constraint. A canonical change that also changes the matter couplings is outside that inference.

### A second reconstruction without a wavelength calibration

Suppose instead that local energy densities are independently calibrated. The solution gives them from the material number density, the oscillator amplitude, the scalar derivative and the mixed Maxwell invariant,

$$
\rho_m=n|Z|^2/2,\qquad \rho_\phi=(U\cdot\partial\phi)^2/2,\qquad \rho_r=3|W|/2.
$$

The last equality uses exact balance. On this matter branch the same Hamiltonian derivative gives $\dot p_V=\rho+p_{\rm tot}$. Consequently

```math
g(p_V)=\rho_\phi+\rho_m+\rho_r,\qquad
m\,\Delta p_V=\int_{\theta_1}^{\theta_2}
(2\rho_\phi+\rho_m+4\rho_r/3)\,d\theta .
```

This uses the unwrapped rest phase and no absolute $V$, $k$, cell charge or wave action. With unknown $m$ the momentum scale is still unknown. Absolute density calibration is a different and potentially demanding input. The two routes therefore offer a consistency test when both forms of access are available. The replay estimates this integral by trapezoids in rest phase, with the material density and scalar derivative evaluated from the simulated solution. Its log error in momentum increment magnitude also stays below $10^{-6}$. Both reconstructions share one simulated history. Pressure terms from a detector or any unmodelled matter would have to enter the reconstruction too.

Run **python check.py** with Python 3 and NumPy for the [recorded checks](../../../../papers/observation-2026-12-24/Inside-R105/Fields/results.txt). Local tests use 256 choices of time phase, position and scale factor plus a failed balance with the uniform field removed. There are also 12,288 tests of perturbed endpoint values. The numerical agreement checks selected trajectories. The exact dynamical and observational bounds come from the equations above.
