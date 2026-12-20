# Can a tidal detector read the six controls?

[Illustrated guide](What-the-Sensor-Keeps.pdf) · [Matched source](Relay.md) · [Quiet detectors](Quiet.md) · [Circuit bound](Range.md) · [Constrained states](Sector.md) · [Calculation](Tides.py) · [Results](Tides.txt)

A small detector sensitive to relative acceleration measures tidal curvature. Is that the observable used in the quiet-detector proofs? In the free model, yes, up to a known sign and normalization. While an applied source overlaps the detector, the two readings can differ. In one example the extra reading is **two** in units where the desired long-wave signal goes to zero. We can avoid that contribution by separating the pulses in time.

## 1. The vacuum identity

Keep the unshifted, calibrated linear law of [Relay](Relay.md) with $p=(-1,1,1,1)$ and step scales $\alpha=(2,1,1,1)$. Use the [staggered differences and curvatures](Conserve.md). Set
$$
 D h=H_{i0,j0}(h),\qquad E_{ij}(h)=K_{0i,0j}(h),\qquad W=W(h).
$$
Both tensors on the left have spatial indices. $D$ uses only the spatial part of $h$. Both readings are local and invariant under a symmetrized gradient of the spacetime field, since the differences commute. Summing the complementary pairs gives

```math
 W^{00}=\mathrm{tr}(Dh),\qquad W_{\rm sp}=-Dh+I\,\mathrm{tr}(E)-E .
```

The spatial trace then gives
$$
 Dh=-E-W_{\rm sp}+\tfrac12 I\big(\mathrm{tr}(W_{\rm sp})+W^{00}\big).
$$
Thus in vacuum $Dh=-E$. In the ordered symmetric tensor pairing a mixed entry occurs twice. The six [Quiet](Quiet.md) ports read $\sqrt{\mu\tau/\hbar}$ times $-E_{ii}$ or $-2E_{ij}$ for $`i<j`$, with $\tau=1/2$ and $h$ the free field in [Quanta](Quanta.md). This requires no transverse projection by the detector. Gauge invariance is a statement at linear order about this flat background.

## 2. Drive and read the same tidal component

**[P]** Let $f$ be a compact symmetric spatial pattern including its time dependence. Repeated spatial indices are summed below. The original drive is $`J^{ij}=(Df)_{ij}`$ with zero time entries. A second, conserved drive is

$$
 T^{ij}=d_0^2 f_{ij},\qquad
 T^{0i}=-d_0 d_j f_{ij},\qquad
 T^{00}=d_i d_j f_{ij}.
$$
Every divergence cancels by commutation. Summation by parts in the full ordered pairing gives $\langle T,h\rangle=-\langle f,E(h)\rangle$ and $\langle J,h\rangle=\langle f,Dh\rangle$. For unit spatial cell size, use the actual staggered spatial coordinates $x$, so $d_i x_j=\delta_{ij}$. On the unwrapped grid the mass and dipole sums of $T^{00}$ vanish. Its raw second moment is
$$
 \sum_x x_a x_b T^{00}(x)=2\sum_x f_{ab}(x)
$$
at each time, by two summations by parts. This is a signed change in the mass quadrupole. A nonzero signed change with zero total mass is insufficient as an isolated positive mass distribution.

Write $`\mathcal R f=f-I\,\mathrm{tr}(f)/2`$ and let $A$ be the spacetime tensor with spatial block $\mathcal R f$, $A_{00}=-\mathrm{tr}(f)/2$ and $A_{0i}=0$. Section 1 gives $\langle T-J,h\rangle=\langle A,W(h)\rangle$. The [reciprocal law](ORDER.md) is self-adjoint, hence
$$
 T-J=W(A).
$$
If $W(h_J)=J$ with zero past, then $h_J+A$ is a solution for $T$ with zero past before the complete preparation. Every other such solution gives the same curvature. The difference is a vacuum solution, so its curvature obeys the homogeneous scalar wave recurrence of [ORDER](ORDER.md), with zero past.

Consequently the driven tidal reading is

```math
 -E(h_T)=Dh_J+\mathcal R Df-E(A),\qquad
 -E_{ij}(A)=(\mathcal R d_0^2 f)_{ij}-\tfrac12 d_i d_j\mathrm{tr}(f).
```

Both correction terms are local. The result compares solutions of the classical source equation with matched source units. The undriven quantum commutator of the free probe already uses $Dh=-E$ and needs no such addition.

## 3. What happens to the first tick?

Take a unit impulse of $f_{11}$ centred at tick zero, with wave number $\kappa$ along axis 2 and $m=2-2\cos\kappa$. The original 11-to-11 response at tick one is $m^2/8$. The driven tidal reading at that tick is
$$
 m^2/8+2 .
$$
Indeed $d_0^2$ has coefficients $(4,-8,4)$ across adjacent ticks, and $`(\mathcal R f)_{11}=f_{11}/2`$ for this input. The added two has zero spatial displacement, so subtracting the observed uniform response cancels it. A source using only the traceless part of the pattern gives the same free coupling but a different contact value. For a matched traceless 11 pattern $F=e_1e_1^{\mathsf T}-I/3$, the extra term is $4 F:\mathcal R F=8/3$.

The temporal impulse of $f$ needs physical source terms from tick $-1$ to tick $+1$. Dating it by its centre requires advance preparation. At lag two or later the local correction vanishes completely. With the original drive $J$ and a tidal receiver the only correction is $\mathcal R Df$, already absent at tick one.

## 4. A measurement with finite duration

**[P]** Use real matched weights $s_u$ supported in $-b\le u\le b$ with $\sum_u s_u=1$. Apply them to the source pattern and to the receiver. Separate their centres by $n\ge 2b+2$ ticks so all contact terms vanish. For the matched 11 component, the exact axial response is

$$
 \chi_s(n,\kappa)=\frac{m^2}{8}
 \sum_{u,v}s_u s_v P_{n+v-u-1}(1-m/8)
 =\frac n8\kappa^4+O(\kappa^6).
$$
Here $P$ is the recurrence in [Quiet](Quiet.md). At zero wave number $P_{j-1}(1)=j$. The weighted terms $v-u$ cancel. Thus the fourth coefficient survives independently of the switching shape. A zero-sum filter would lose this coefficient. The exact polynomial has spatial radius at most $n+2b+1$. This is a finite polynomial comparison. A fit based on a handful of small, noisy frequencies alone does not establish the coefficient exactly.

To apply [Range](Range.md) to an attempted register implementation, require that the calibrated response after separation be the commutator response of the same free probes. In linear order, the effective probe is $\sum_u s_u B(u)$. It inherits the zero-variance controls by stationarity and Cauchy–Schwarz. It also inherits the sector identities when the tick and probes preserve that sector. A full tensor-product unitary with forward growth $\ell$ has inverse growth at most $\ell$. A distant single-cell operator evolves to commute with the original operator, hence the inverse image commutes with the whole outside algebra.

The new probe radius is at most $r+b\ell$, and one comparison step has growth at most $n\ell$. Put $R=2(r+b\ell)+n\ell$. On a periodic cube of side $L>2(n+2b+1)$, the profile proof of Range applies with the new target polynomial. It requires a nonzero fourth coefficient and enough frequencies for interpolation. Hence the preparation or encoding radius in that argument satisfies
$$
 h\ge (L-2R-2)/4.
$$
Under the separate hypotheses of [Sector](Sector.md), $L>4R$ also precludes a zero-variance trace on every cell. For $L=128$, $r=2$ and $\ell=1$, the integer lower bound on $h$ is 29 for $b=0,n=2$, and 27 for $b=1,n=4$. These are necessary bounds for the prescribed readings.

## 5. Physical interpretation and normalization

In the smooth limit replace the differences by derivatives, take $c=1$ and use $g=\eta+h$ with signature $(-,+,+,+)$. With the curvature convention of [Pitelli and Perche, equations 12 and 15](https://arxiv.org/pdf/2106.15641#page=3), $`E_{ij}=2R^{(1)}_{0i0j}`$. Their model uses a nonrelativistic tidal interaction $`H_{\rm int}=Q^{ij}R^{(1)}_{0i0j}/2`$ with mass second moment $Q$. In these units that is $Q:E/4$. Equivalently, take the matter action term $\langle T,h\rangle/2$ and use section 2 with $`Q=2\int f\,d^3x`$ when the field varies negligibly across the source. This gives the action coupling $-Q:E/4$. Here $Q$ denotes a material moment, distinct from the mode coordinates in Quanta. The overall conversion from physical stress to the right side of $W(h)=T$ still has to be supplied. For example, importing $G^{(1)}=8\pi G_{\rm N}T_{\rm phys}$ would give $W=16\pi G_{\rm N}T_{\rm phys}$ with both source indices raised. That coupling is extra input.

**Finite size also matters in the quiet state.** Take a continuum free transverse traceless field normalized by kinetic density $\mu\dot h:\dot h/2$ and ordered orthonormal polarizations. Here $\mu$ is per unit volume. Its equal-time vacuum spectrum is $\hbar\Pi/(2\mu |k|)$ in measure $d^3k/(2\pi)^3$. Smear $-E_{11}$ with a unit-integral isotropic Gaussian of standard deviation $\sigma$ per coordinate. For the vacuum, $E=|k|^2 h$ on each mode. The angular average of $\Pi_{11,11}=(1-\hat k_1^2)^2/2$ is $4/15$. Therefore

```math
 \mathrm{Var}(-E_{11,\sigma})=
 \frac{\hbar}{2\mu}\frac{4}{15}\frac1{2\pi^2}
 \int_0^\infty k^5 e^{-\sigma^2 k^2}\,dk
 =\frac{\hbar}{15\pi^2\mu\sigma^6}.
```

This continuum illustration gives no finite point variance as the width tends to zero. A Gaussian has tails and cannot be used for the exact compact-support theorem in section 4. A finite material detector also brings switching, gain, back reaction and detector fluctuations. Recovering the free field statistics requires a model and calibration of all of them. The calculation identifies a coupling and a measurement issue. It supplies no evidence for a physical lattice or a recorded gravitational vacuum signal.

[The checker](Tides.py) uses the original doubled-cell loops on all ten metric and six source components. It checks conservation, quadrupole normalization, the retarded identity after applying the scalar wave operator, first-lag contacts and 105 switching examples. The angular factor is exact. The continuum interpretation and general range argument are written derivations.

**Next measurement.** [Two meters](Pair.md) compares the joint test with separate controls. [Actuator](Actuator.md) gives a positive source history and [Radiate](Radiate.md) tracks the escaping record. [Soft](Soft.md) treats bounded probes at minimum noise without a restriction on preparation depth.
