[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Patch/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What can a local switch learn without leaving a trace?

[R106](../README.md) · [Uniform displacement](../Shift/README.md) · [Causal reach](../Reach/README.md) · [Check](../../../../papers/observation-2026-12-24/Inside-R106/Patch/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R106/Patch/results.txt)

**A clock can write a phase on itself while returning the field exactly to its initial free evolution. In this model that phase is blind to every incoming free Maxwell wave.** To read an unknown uniform electric displacement with a linear polarization, a finite observer has to leave some record in the field. The volume and time available set a quantitative limit. Reversing a pulse can remove the first term of the limit. The next terms test what the reversal missed.

This chapter studies a specified control on a prescribed geometry. The assumptions here differ from the homogeneous finite truncation. In particular we allow all radiative wavelengths, and keep the controller itself external.

## 1. What would count as learning?

Take three independent Maxwell fields as in [Shift](../Shift/README.md) on a prescribed spatially flat conformal patch, with comoving material axes fixed and $c=\hbar=1$. Use conformal time $t$ and comoving distances. In arm $j=0,1$ couple a real smooth compact function $\Theta_j$ to $\sum_{i=1}^3 F^i_{0i}$, with no change in the Maxwell kinetic term. Let $\theta=\Theta_0-\Theta_1$. The output is compared after both sources cease. For an applied uniform electric background $F^i_{0i}=d$ the part of the differential phase linear in the applied field is

```math
\Phi=3d I,\qquad I=\int\theta(t,\mathbf x)\,dt\,d^3x.
```

Operationally take half the difference between runs with $d$ and $-d$, holding the drives fixed and following the phase continuously to resolve wraps. This cancels every input-independent phase. It requires a phase reference. A uniform field on the infinite space is an ideal local background, without a finite total energy. On the torus it is a flux sector.

A pulse sensitive to the field needs $I\ne0$. A large phase in a single run does not establish this sensitivity. The previous three-pulse test used the **total** probe phase for a geometric comparison. The field-odd part isolated here is a new test, not an assumed identity for that earlier signal.

## 2. Exact outgoing record

First work on $\mathbb R^3$. Write $`\widetilde\theta(\omega,\mathbf k)=\int e^{i\omega t-i\mathbf k\cdot\mathbf x}\theta\,dt\,d^3x`$, $k=|\mathbf k|$. In Coulomb gauge the transverse drive on field $i$ is $`-P_T\mathbf e_i\,\dot\Theta_j`$, where $P_T$ projects perpendicular to the wave vector. Its associated charge obeys continuity by the polarization form of the action. Eliminating the longitudinal field contributes a scalar phase.

Each mode is a linearly driven oscillator. Integrate the interaction-picture ladder equation, or time-order the linear generator whose commutator at two times is a scalar. The unitary is a displacement times a phase. For polarization $\lambda$, the relative displacement is, up to a common phase convention,

```math
\delta\alpha_{i\lambda}(\mathbf k)=
\sqrt{\frac{k}{2(2\pi)^3}}\,
(\boldsymbol\epsilon_\lambda\cdot\mathbf e_i)\,\widetilde\theta(k,\mathbf k).
```

The factor $k$ in the numerator comes from integrating the time derivative by parts against $e^{ikt}$. Summing the polarization weights gives $`\mathrm{tr}\,P_T=2`$. Define

```math
\mathcal N=\|\delta\alpha\|^2=\int\frac{d^3k}{(2\pi)^3}k|\widetilde\theta(k,\mathbf k)|^2,\qquad
\mathcal E=\int\frac{d^3k}{(2\pi)^3}k^2|\widetilde\theta(k,\mathbf k)|^2 .
```

These are number and conformal energy of the **difference displacement**. They are ordinary radiated quantities for vacuum against an idle arm. In general the two outgoing coherent excitation energies obey $E_0+E_1\ge\mathcal E/2$ by the parallelogram identity. One arm therefore costs at least $\mathcal E/4$ even with a common incident coherent wave. Proper energy at readout is conformal energy divided by the scale factor.

For either vacuum or a common incoming coherent amplitude $z$, the field overlap has modulus $V=e^{-\mathcal N/2}$. The field-dependent relative phase is $`2\mathrm{Im}\,\langle z,\delta\alpha\rangle`$ up to orientation. Indeed $`\langle z|D(\delta\alpha)|z\rangle=\exp(-\|\delta\alpha\|^2/2+2i\mathrm{Im}\,\langle z,\delta\alpha\rangle)`$. For $`N_{\rm in}=\|z\|^2>0`$,
$$
|\Phi_z|\le 2\sqrt{\mathcal N N_{\rm in}},\qquad
V\le \exp[-\Phi_z^2/(8N_{\rm in})].
$$
A mode-matched input in the conjugate quadrature saturates this inequality. Access to part of the field may reveal much less than the optimal global measurement. Initial squeezing, joint recovery and a quantized drive are separate experiments.

## 3. A finite room gives an infinite sequence of tests

Centre the support cylinder at the origin. Its duration is $T$, spatial radius $R$, projected length $L=T+2R$, half-length $a=L/2$. Define
$$
M_t=\int t\theta,\qquad \mathbf M_x=\int\mathbf x\theta,\qquad
J=M_t^2+|\mathbf M_x|^2/3
$$
with full spacetime measure throughout. Then
$$
\boxed{\mathcal N\ \ge\ \frac{128 I^2}{\pi^2 L^4}+\frac{12288 J}{\pi^2 L^6}},\qquad
\boxed{\mathcal E\ \ge\ \frac{360 I^2}{\pi L^5}+\frac{50400 J}{\pi L^7}} .
$$
A balanced pair of opposite pulses can have $I=0$ while still giving $M_t\ne0$. Three evenly spaced pulses with weights $1,-2,1$ can also kill $M_t$. We give the entire sequence below.

**Projection.** For unit direction $\mathbf n$ write $`f_{\mathbf n}(u)=\int\theta(u+\mathbf n\cdot\mathbf x,\mathbf x)\,d^3x`$. It vanishes outside $[-a,a]$. Its Fourier transform at $k$ equals the on-shell transform along $\mathbf n$ with the positive time sign. Its integral is $I$ and first moment $M_t-\mathbf n\cdot\mathbf M_x$. Put
$$
Q_p(f)=\frac1{2\pi}\int_{\mathbb R}|k|^p|\widehat f(k)|^2dk .
$$
Reality supplies the negative half-line. Spherical integration gives $\mathcal N=\langle Q_3(f_{\mathbf n})\rangle/(2\pi)$ and $\mathcal E=\langle Q_4(f_{\mathbf n})\rangle/(2\pi)$, where brackets denote angular **mean**.

**Full expansion.** For $p=3,4$ let $`w_p=(a^2-u^2)_+^{p/2}`$ and $P_{p,m}$ the monic degree $m$ orthogonal polynomial on this interval with weight $w_p$. Let $H_{p,m}=\int w_p P_{p,m}^2$. For either $p$,

```math
Q_p(f)=\sum_{m=0}^\infty
 \frac{(m+p)!}{m!\,H_{p,m}}
 \left|\int f(u)P_{p,m}(u)\,du\right|^2 .
```

Each finite prefix is a lower bound. The residual is exactly the energy norm squared of the component omitted from the projection.

Here the operator is the whole-line Fourier multiplier on zero-extended functions. The weighted polynomial identity is a case of [Dyda, Kuznetsov and Kwaśnicki, Theorem 3](https://arxiv.org/pdf/1509.08529#page=12). For clarity, it can be obtained directly for both orders needed here.

* For $p=4$, differentiate $w_4 u^m$ four times on the interior. This gives a degree $m$ polynomial with leading coefficient $(m+4)!/m!$.
* For $p=3$, write $`Hf(u)=\pi^{-1}{\rm PV}\int f(t)/(u-t)\,dt`$. On the interior $`H\sqrt{(a^2-t^2)_+}=u`$. Indeed the substitution $t=a\cos v$ leaves the polynomial term $u$ and a multiple of $\mathrm{PV}\int_0^\pi dv/(u-a\cos v)=0$, the latter by the tangent half-angle substitution. Thus $Hw_3=3a^2u/2-u^3$. Multiplication of the input by $t$ multiplies its transform by $u$ and subtracts a constant. The multiplier $|D|^3=-\partial_u^3 H$ applied to $w_3 u^m$ inside therefore gives degree $m$ with leading coefficient $(m+3)!/m!$.
* These weighted polynomials belong to the zero-extension form domain. For order four the first derivative is continuous and the second square integrable. For order three the second derivative has at worst inverse square root edges. Splitting off endpoint strips of width $1/|k|$ and integrating by parts once on the rest bounds its Fourier transform by $O(|k|^{-1/2})$. Thus the original transform is $O(|k|^{-5/2})$. Dilation inward followed by mollification approximates each weight times polynomial in the form norm. Interior pairing extends to them without assuming regularity across an edge.
* Symmetry of the multiplier and the triangular polynomial calculation now imply $|D|^p(w_pP_{p,m})=((m+p)!/m!)P_{p,m}$ inside, since all lower weighted moments vanish. The functions $w_pP_{p,m}$ are orthogonal in the form. Completeness follows because a form-orthogonal remainder has zero ordinary moments against all polynomials, hence is zero in $L^2[-a,a]$. The form controls $L^2$ on this support by splitting the Fourier integral at a sufficiently small positive frequency and using $`|\widehat f|\le\sqrt{2a}\|f\|_2`$ below the split. This proves the expansion.

For $m=0,1$, the polynomials are $1,u$. Their squared norms are $3\pi a^4/8,\pi a^6/16$ for $p=3$ and $16a^5/15,16a^7/105$ for $p=4$. Averaging $(M_t-\mathbf n\cdot\mathbf M_x)^2$ gives $J$. This proves the displayed bounds. For $m=2$ the test polynomial is $u^2-a^2/(p+3)$. For the three identical translated pulses just described, with individual unsigned base area $B$ and separation $h$, its moment is $2Bh^2$ in every direction. Earlier cancellations still leave radiation.

The first two terms are sharp for the projected interval problems, separately for each norm. The corresponding minimizers there are $w_p$ times linear polynomials. Concentrating a spatial mollifier of unit integral near a point and taking smooth interior approximations to a temporal minimizer approaches the area-only coefficients as $R/T\to0$ by dominated convergence, taking the spatial limit first. This allows unbounded peak control. We do not assume simultaneous saturation, or optimality for every fixed cylinder.

## 4. Exactly silent controls exist

For these compact real sources on the continuum the following are equivalent.

1. The relative radiative displacement vanishes.
2. Every moment in either full sequence vanishes for every direction.
3. $\theta=\Box\chi$ for some smooth spacetime-compact $\chi$, with $\Box=\partial_t^2-\Delta$.
4. The differential phase is independent of every incident free coherent wave.

Indeed the moment identity, positivity and continuity give 1 and 2. For 1 to 3, set $\chi=G_{\rm ret}\theta$. After the source ends the spatial Fourier oscillator solution is a sum of two free waves. Their amplitudes vanish because the transform on both frequency sheets vanishes by reality and continuity. The zero frequency follows by a limit. Finite propagation then gives compact support. Conversely $\Box$ supplies the factor $k^2-\omega^2$ on Fourier transformation. Finally the coherent-input formula tests every quadrature of the relative displacement. These arguments also show that a compact nonzero source of one sign cannot be silent.

There is still a nontrivial closed cycle. Compare a single source $\theta=\Box\chi$ against idle. Its retarded transverse potential is $`-P_T\mathbf e_i\,\dot\chi`$ and the longitudinal electric field is $`-P_L\mathbf e_i\,\theta`$. The scalar phase from the specified action on this cycle is

```math
S_{\rm cyc}=\int\dot\theta\,\dot\chi-\frac12\int\theta^2
=-\frac32\int\ddot\chi^2+2\int|\nabla\dot\chi|^2-\frac12\int(\Delta\chi)^2 .
```

The transverse half-source-times-solution term includes two transverse directions. The eliminated longitudinal part includes one. Integration by parts gives the second expression. For $\chi=f(t/\epsilon)g(\mathbf x)$ with nonzero compact smooth factors, the three integrals scale as $\epsilon^{-3},\epsilon^{-1},\epsilon$. Thus this phase can be nonzero even though the field returns exactly. Adding an action for the control itself can change it. A nonzero phase alone cannot certify sensing.

## 5. The finite periodic room

Use a unit comoving three-torus and $L<1$ with the source lifted into a single cylinder. Replace the continuum integral in section 2 by the sum over $\mathbf k=2\pi\mathbf m\ne0$. A uniform harmonic flux is treated separately. Write $D=\sqrt{-\Delta}$ and form the two real data

```math
g=\int\cos(tD)\theta(t)\,dt,\qquad h=\int\frac{\sin(tD)}{D}\theta(t)\,dt
```

with the continuous zero-mode convention. Both are supported in the ball of radius $a$ at the midpoint by finite propagation. The transforms obey $\widetilde\theta(k,\mathbf k)=\widehat g(\mathbf k)+ik\widehat h(\mathbf k)$. Pairing opposite wave vectors cancels the cross terms, giving

```math
\mathcal E_T=\|\nabla g\|_2^2+\|\Delta h\|_2^2,\qquad
\mathcal N_T=\langle g,Dg\rangle+\sum_i\langle\partial_i h,D\partial_i h\rangle .
```

Thus **the energy equals the continuum energy of the lift exactly**. The two local norms see disjoint copies. Zero number also implies zero energy and vice versa, so the continuum silence test still works in this short-support regime. The nonlocal number generally differs.

Let $U=4\pi a^3/3=\pi L^3/6$. The moments give $\int g=I$, $\int \mathbf x g=\mathbf M_x$, $\int h=M_t$ by the Fourier multipliers at zero on the lift. Project $g$ onto $1,x_1,x_2,x_3$ on the ball, whose squared norms are $U,Ua^2/5,Ua^2/5,Ua^2/5$. Test $\nabla h$ against $\mathbf x$ using $\int\mathbf x\cdot\nabla h=-3M_t$. Thus

```math
B=\|g\|^2+\|\nabla h\|^2\ge (I^2+60J/L^2)/U.
```

The first nonzero wave number gives
$$
\mathcal N_T\ge 2\pi(B-I^2)\ge(12/L^3-2\pi)I^2+720J/L^5.
$$
For any cutoff $K\ge2\pi$, put $`A_K=\sum_{0<k<K}(1-k/K)`$ counting all lattice vectors. Each squared coefficient of a supported function is at most $U$ times its squared norm. Splitting the sum at $K$ gives, when $UA_K\le1$,
$$
\mathcal N_T\ge K[(1/U-A_K)(I^2+60J/L^2)-I^2].
$$
Even a cube count $1+A_K\le(1+K/\pi)^3$ suffices. For $L\le1/10$ take $K=\pi/L$. Then $U(1+A_K)\le1.331\pi/6<0.7$ and hence $\mathcal N_T\ge1.8(I^2+60J/L^2)/L^4$. The estimate uses only nonzero modes. No information in a holonomy was charged.

## 6. A resource bound for a uniform-field reading

Let $U_d=(3d^2/2)U=\pi d^2 L^3/4$ be the conformal energy of the uniform background in the midpoint ball. This amount is present there if the field is uniform throughout the ball. It excludes any extra energy required to prepare the field. Eliminating $I$ in favour of the field-odd phase yields

```math
\mathcal N\,U_d L\ \ge\ \frac{32}{9\pi}\Phi^2,\qquad
\mathcal E\,U_d L^2\ \ge\ 10\Phi^2 .
```

The first bound is for the continuum. The second also holds on the unit torus for $L<1$. For example, reading a field-odd phase $\pi$ at visibility $V\ge0.99$ in the continuum requires $U_d L\ge16\pi/[9(-\log 0.99)]$, about 556. This necessary condition allows arbitrary waveform shaping within the cylinder. On the torus for $L\le0.1$, the number coefficient $32/(9\pi)$ can be replaced by the conservative $\pi/20$ from section 5.

**A size test tied to the earlier clock.** Use the [Shift](../Shift/README.md) normalization $3d^2/2=q^{1/3}$ and choose $L=q^{-1/3}$, so the time and radius fit one unit of the scaled conformal window. Then $U_d L=\pi/(6q)$. For a prescribed linear response $\Phi=\pi$ the torus lower bounds give
$$
\mathcal N_T\ge 3\pi^2 q/10,\qquad \mathcal E_T L\ge60\pi q.
$$
With $q=2^{36}$ the overlap is at most $\exp(-10^{11})$. At least one coherent output would exceed the midpoint uniform electric energy by many orders of magnitude. The source would need to pay. These bounds reject a particular local design that tries to obtain this field-odd signal from the old flux and keep phase coherence. They do **not** assign that phase to R105, which used globally uniform controls and a geometry-dependent phase. The limit can be avoided by changing resources, measuring a different observable, recovering the emitted mode, or using different interactions. Each route requires its own physical account.

## 7. What the calculation closes

For this specified linear interaction in the continuum the entire outgoing radiative distinction is resolved by one sequence of projected moments. It separates an input-sensitive effect from a self-generated phase. The nearby [quadratic result](../Inverse/README.md) uses a different mechanism. Neither choice follows from boundedness. Which fields and controls exist, and whether a local dynamical observer can prepare, power and read them in a self-consistent geometry, remain physical questions.
