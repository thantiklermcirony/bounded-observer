[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R135/Ticks/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A clock with a finite gap and an exchange with zero net energy

**Daniel John Murray · Bounded Observer R135 · Conditional written argument**

[Independent checks](../../../../papers/signal-2026-12-25/Inside-R135/Ticks/check.py) · [Saved numbers](../../../../papers/signal-2026-12-25/Inside-R135/Ticks/check.txt)

A clock built from two moving levels can fail the R134 three-clock test **even for the relativistic energy law**. An alternative test exchanges the same levels with opposite recoils. It has an exact finite relation, requires no absolute energy zero and can compare a discrete list of materials. Here are the two different measurements and what each can establish.

## 1. What a two-level reading measures

Use one signed affine momentum coordinate and set $\hbar=1$. Begin with a translation-invariant, freely propagating two-level system. At momentum $k$, energies are $E_\pm(k)=E(m\pm h,k)$, where $m$ labels the central rest energy and the measured rest splitting is $2h>0$. The rest convention is $E(m,0)=m$. Only differences within this ladder will enter the final comparison. Assume a common ruler, a calibrated time reference and ideal phase preparation and recombination. Use the same momentum distribution $\mu$ in both levels, supported on $|k-p|\le \sigma$. This idealization requires a negligible net impulse or an independently characterized compensation for it.

Consider equal coherent amplitudes, a lab interval $T$ and a readout that does not sort the momentum. Free evolution multiplies each level by $\exp(-iTE_\pm(k))$. On tracing out the momentum, the complex interference coefficient, normalized to unity at launch, is

```math
C(T)=\int e^{-iT\Delta(k)}\,d\mu(k),\qquad \Delta(k)=E_+(k)-E_-(k).
```

Two quadrature measurements on fresh runs give its real and imaginary parts relative to the calibrated reference phase. With negligible spread the beat per rest beat is $r_h=\Delta(p)/(2h)$. This is a **secant** of the energy. No individual carrier frequency has been identified with a clock reading.

For position $X=i\partial_k$ and regular packets with vanishing boundary terms, differentiation of the free phase gives the exact velocity of the mean position

```math
v_{\rm packet}=\int (E_+'(k)+E_-'(k))/2\,d\mu(k).
```

This uses a particular position operator and a momentum-independent internal basis. The sharp-limit group velocity here is $v_h=(E_+'(p)+E_-'(p))/2$. Concurrently following the peak of an interfering signal or postselecting one level can give another definition.

Write $D=\sup|\Delta'|$ and $A=\max_\pm\sup|E_\pm''|$ over the occupied interval. If $T D\sigma<\pi/2$, the phasors lie in an arc of half-width $T D\sigma$ about the central phase. Hence visibility is at least $\cos(T D\sigma)$. On a correctly unwrapped phase branch the inferred rate error is at most $D\sigma/(2h)$. The velocity error is at most $A\sigma$. Resolving the branch and estimating two quadratures with finite samples require independent budgets.

If a smooth interpolating material family actually exists, central Taylor differences give

$$
|r_h-E_m|\le h^2\sup|E_{mmm}|/6,\qquad
|v_h-E_p|\le h^2\sup|E_{pmm}|/2,
$$

with suprema over the level interval at fixed momentum. Thus the partial derivative used by R134 has a route through the small-gap limit under explicit hypotheses. If bounds for both velocity and rate errors are $e_v,e_r$, $r=E_m>e_r$ and $u=E_p/r$, direct division gives $|\widehat u-u|\le(e_v+|u|e_r)/(r-e_r)$. A finite list of atomic levels alone does not supply the interpolant or derivative bounds.

### A false rejection

Take $E(m,p)=\sqrt{(m+d)^2+p^2}-d$ with $m+d>h$. Let $A_\pm=\sqrt{(m+d\pm h)^2+p^2}$. Then $r_h=2(m+d)/(A_++A_-)$ and

$$
\frac{v_h}{r_h}
=\frac{p}{m+d}\left[1+\frac{(A_+-A_-)^2}{4A_+A_-}\right].
$$

The factor in brackets depends on momentum. For $d=0,m=1,h=1/8$, a finite-gap clock defined this way gives a three-tracer sum at $0.8,-0.4,-0.4$ of **−0.00472331**. The infinitesimal sum is exactly zero. A symmetric 21-point momentum quadrature with $\sigma=0.001,T=8$ gives −0.00472322 and minimum visibility above 0.9999998. The discrete quadrature integrates phases and velocities. Spatial wavefunctions are outside the numerical model. High visibility alone does not remove the error.

Those phase calculations assume a usable reference. A state on a single total energy shell has only a global phase under total time evolution. A physical closed implementation must specify its internal phase standard or use a comparison of energy records. The next test uses the latter.

## 2. An exchange that pays for its recoil

Label the two configurations

$$
A=(m+h,p-q;\ {\rm support}\ +q),\qquad B=(m-h,p+q;\ {\rm support}\ -q).
$$

Both have total momentum $p$. The support carries the opposite change of the tracer. Assume its two energies are equal or their difference has been independently measured. Assume asymptotically separated, additive energy channels, with equal binding and all other costs returned or accounted for. The difference in tracer energies is

$$
R=E(m+h,p-q)-E(m-h,p+q).
$$

An energy-conserving transfer with exactly unchanged reservoir energy and equal support energies certifies $R=0$. To see why, enclose source, reference, support, control and record in the same energy ledger. A unitary preserving the total Hamiltonian has zero matrix elements between unequal energy eigenvalues. The same holds for disjoint energy bands by spectral projection. A record stored in a degenerate label can mark the outcome. Any access to an unmeasured energy source would invalidate the inference.

A finite witness is a battery with eight energies $0,\ldots,7$ in units of a step. If branch A exceeds B by $D$ steps, swap $|A,j\rangle$ with $|B,j+D\rangle$ wherever both labels exist. Leave the other states unchanged. This is a permutation within joint energy and momentum sectors. An initially sharp battery can certify a successful return to the same level only at $D=0$. The model illustrates allowed transitions. Engineering a coupling that can find a resonance of an unknown law is an additional problem. **Failure to transfer is inconclusive.** No readout is guaranteed by the conservation law.

For finite resolution, suppose the absolute support mismatch is at most $s$, all other changes including the energy reservoir and readout are bounded in total by $b$, tracer momentum spread in the two channels is bounded by $\sigma_\pm$, and slopes are bounded by $V_\pm$. A successful transfer implies

$$
|R|\le \Gamma=s+b+V_+\sigma_++V_-\sigma_-.
$$

This assumes actual bounded supports. A small standard deviation alone cannot guarantee the bound. Correct a known signed mismatch first. The finite bound concerns the remaining uncertainty. The synthetic example in the code sets each spread to 0.001, each slope bound to 1, and $s=b=0.001$. The resulting budget is 0.004. At $m=1,h=1/8,p=0.8$ the shifted example with $d=0.25$ resonates at $q=0.1953125$, where the unshifted formula at those same fixed labels misses by 0.0480315. This distinguishes the formulas **only if** the rest labels have an independent common origin. Relabelling all rest energies can absorb a common offset.

### The connection to three clocks

For a smooth family let $M_3$ bound $|(h\partial_m-q\partial_p)^3E|$ on the segment joining the two tracer endpoints. Taylor expansion gives, for $q\ne0$ and $E_m>0$ at the centre,

$$
\left|\frac hq-\frac{E_p}{E_m}\right|\le
\frac{\Gamma+M_3/3}{2|q|E_m}.
$$

Small recoil magnifies unresolved detuning. The finite exchange is a secant of an equal-energy path. It is a different observable from the ratio of a packet's mean velocity and its internal beat.

There is an exact statement for the full R134 candidate class $F(E)=F(m)+p^2/2$ with $F$ strictly increasing. On resonance,

$$
2pq=F(m+h)-F(m-h),\qquad
\frac hq=\frac{p}{[F(m+h)-F(m-h)]/(2h)} .
$$

Thus fixed levels give a launch-independent product $pq$ and the split $p,-p/2,-p/2$ requires $q,-2q,-2q$. The sum of the three ratios $h/q$ is exactly zero at finite gap whenever those configurations are accessible. For the shifted shell above $pq=(m+d)h$. By contrast $F(m)=m^3/3$ on positive energies also passes this test while retaining a curved inverse rest response $w(m)=m^2$. A single split cannot select a shell.

## 3. A finite ladder test with no assumed function F

The steps below start again, directly from observed equal-energy matches. They use no continuous rest-energy family. Order a ladder of rest levels by positive measured gaps $L_{ij}=m_j-m_i$ for $`i<j`$. Check additivity of the gap calibration. Write $w_i>0$ for the **independently** determined near-rest slope of momentum against lab speed. A smooth branch with zero rest velocity has $w_i=1/E_i''(0)$ when velocity is $E_i'$. Establishing the limiting slope at finite resolution requires extrapolation bounds. Inferring the slope from the energy law under test would be circular.

Choose one momentum branch and a highest level $H$ at rest. Match every lower level $i$ to that common energy, obtaining momenta $p_{iH}$, and set

$$
z_i=p_{iH}^2/2,\qquad z_H=0.
$$

Opposite support momenta allow a direct comparison with the top at rest by taking $p=q=p_{iH}/2$. Any two matched momenta differ in $z$ by $2pq$, where $p$ is their arithmetic mean and $q$ half their difference. This is one signed coordinate. No spatial metric is used. The choice to test the product of these impulses is a substantive kinematic hypothesis.

**Trapezoid test.** Compare the gap-normalized difference with the mean endpoint inertia,

$$
\left|\frac{z_i-z_j}{L_{ij}}-\frac{w_i+w_j}{2}\right|\le\delta .
$$

Only the pairs $i,H$ and $0,j$ are needed at the top energy, with $0$ the lowest level. For $N$ levels there are $2N-3$ distinct comparisons built from $N-1$ moving-to-rest matches. The normalized tolerances must cover errors in all calibration and comparisons. For example, when a moving channel of central momentum $p_{iH}$ misses the true match by energy at most $\Gamma_i$, an independently established lower speed $`v_*>0`$ along the path to an existing true match gives momentum error at most $`e_i=\Gamma_i/v_*`$. This costs at most $|p_{iH}|e_i+e_i^2/2$ in $z_i$. Small slopes need their own inverse bound. An uncertain gap must stay bounded away from zero.

**What follows.** Write $z_i-z_j=L_{ij}[(w_i+w_j)/2+\epsilon_{ij}]$. Subtract the direct $0,H$ difference from the sum through $i$. The left side cancels exactly. With $g=(w_H-w_0)/L_{0H}$ this gives

$$
w_i-w_0-g L_{0i}
=2\left[\epsilon_{0H}-\frac{L_{0i}\epsilon_{0i}+L_{iH}\epsilon_{iH}}{L_{0H}}\right],
\qquad |w_i-w_0-g L_{0i}|\le4\delta .
$$

Here and below the endpoints have zero line error by definition. The inequalities use the same matched $z_i$ values throughout. Independently prepared unmatched totals need an additional cycle-error budget.

To extend coverage, repeat the moving-to-rest comparison at each lower top $j$ for the desired $`i<j`$. Then $K=L_{ij}$ is the measured energy gain and the additional test is $|p_{ij}^2/(2K)-(w_i+w_j)/2|\le\delta$. Substitution yields

$$
\boxed{|p_{ij}^2-2w_i K-gK^2|\le10\delta K .}
$$

In the exact case with $g>0$, this is $(w_i/g+K)^2=(w_i/g)^2+p_{ij}^2/g$. It has the relativistic form in terms of measured inertia and energy **differences**. The offset $w_i/g-m_i$ is common within the connected tested ladder and remains arbitrary in absolute units. The test does not force $g>0$. A constant inertia gives a quadratic kinetic law. A negative slope remains possible on a bounded patch. Conversely, affine inertias and the exact quadratic-in-$`K`$ identity on the sampled matches imply all the stated comparisons by subtraction.

For the earlier cubic $F$, the normalized discrepancy is $-L_{ij}^2/6$ at every pair. The trapezoid test removes a freedom the three-ratio test leaves untouched. It is an **extra test**. Conservation alone leaves this freedom intact. For a dense ladder with continuous monotone branches, the identities extend by continuity only on the covered energy interval. If no actual common top can be reached, no such extension is licensed.

## 4. What remains invisible

In the synthetic integer example the nine inertias are 16, 25, 33, 39, 52, 56, 60, 63 and 65. Rest labels are each one less. At the top energy the momenta are exactly the reversed list with the largest entry removed, followed by zero. All 36 pair comparisons pass. These numbers were constructed to demonstrate consistency.

A smoothness warning survives every measured level. For the lowest tracer write $z(K)=16K+K^2/2$. Add $0.01K^2(9-K)^2$ on $[0,9]$ and zero elsewhere. The correction is continuously differentiable with zero slope at both ends. Its derivative magnitude is below 3.65, so $z$ stays strictly increasing. The initial inertia and every measured match are unchanged. Yet the excess in $z$ at $K=4.5$ is **4.100625**. Measuring at smaller gaps or adding justified regularity bounds changes what can be concluded.

Run **python -B check.py** from this folder. The script checks the finite-gap bias, packet quadrature, two exact resonances up to floating precision, a finite energy-preserving permutation, a nine-level example, 1,701 rational perturbations of the line estimate and two different rivals. All numbers are synthetic. This is a conditional mathematical model. No signal, material transition or human subject was measured.
