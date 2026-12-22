[All studies](../../ORDER.md) · [Original source](../../collection/Scattering/Inverse.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much of an interaction can an observer reconstruct?

**A conditional inverse result for a quantum memory, its outgoing signals and a gravitating reference**

Daniel John Murray’s Bounded Observer research programme · 22 December 2026 · Research draft for independent review

[Guide](README.md) · [Interactive calculation](../../collection/Scattering/index.html) · [Scattering conventions](Source.md) · [Clock equations](Bridge.md) · [Reproduce](Checks.md)

## Abstract

Suppose a proposed physical law describes both the device that makes predictions and the matter whose behavior it predicts. How much of that law could its records identify? In a specified two-dimensional elastic scattering theory, a classical random process reproduces all final measurements on a retained internal record for the preparations considered. Access to the departing particle gives a Bell test. Even those joint measurements miss a common momentum-dependent phase. Spatial periodicity converts its derivative into a stress, and an independent material clock can register that stress in a homogeneous gravitational model.

Our main result is an **inverse bound**. In a class of regular analytic scalar modifications, the excess phase derivative inferred at a single momentum equals an integrated squared difference of amplitudes over *all* real momenta, with a specified weight. Equality at the lower limit fixes the entire scalar modification up to a constant. We give a pair of laws with identical internal measurements and initial energy but different clock responses. We also give a counterexample outside the analytic class.

The scattering theory and the gravity model have different domains. The link uses an explicit energy function for a homogeneous source. Its derivation from the full quantum field in a changing spacetime remains open.

## 1. Start with the possible observations

The working principle is reciprocal. The world must permit the observer and its records. The records constrain what can be inferred about the world. An observer here uses an internal state to model a relation between events outside it. We assume no general implication from limited information to any particular particle, symmetry or law.

Consider repeated preparations, and ask three increasingly demanding questions.

1. Can a retained record distinguish two ways of generating a sequence?
2. If the observer can also measure the outgoing carrier, can it rule out a local random explanation?
3. Can it recover anything still hidden by **all** the internal measurements at fixed momenta?

The third question is essential. Discarding the environment is one source of lost information. A common phase is invisible even if every internal degree of freedom is measured at fixed momentum. The external motion is part of the experiment.

We use the following **inputs**. A massive relativistic multiplet in one space dimension, an internal $O(4)$ symmetry, elastic factorization, unitarity, crossing, and the nontrivial exchange branch give a particular matrix structure. We use ordinary quantum probabilities. Later we add periodic spatial boundary conditions and an effective stress source for Einstein gravity. Each step below identifies which input is doing the work. A flat metric is an explicit idealization in the scattering calculation. No conclusion depends on the world being Euclidean or on Euclidean mathematics being invalid.

## 2. Recover the part of the interaction that moves information

Here is a short reconstruction of the known matrix ratios. It explains how much structure the calculation imports. See [Babujian, Foerster and Karowski, §2](https://arxiv.org/pdf/1308.1459#page=5) and [Balog and Weisz, §2](https://arxiv.org/pdf/hep-th/0701202#page=4).

In a real vector basis write the two-body amplitude, up to a scalar, as $I+f(\theta)P+g(\theta)K_0$. Here $\theta$ is physical rapidity difference, $P$ exchanges vector labels, and $K_0$ contracts the equal labels and sums over the common output. Assume the identity coefficient is generically nonzero. For three distinct labels the contraction vanishes in every ordering. Equating the two factorizations of a three-body exchange gives

$$
 f(u)f(v)=f(u+v)[f(u)+f(v)] .
$$

Thus $1/f$ adds. Continuity on the positive axis for the nonvanishing branch gives $f=c_0/\theta$ and analytic continuation extends it. Crossing interchanges exchange and contraction, so $g=c_0/(i\pi-\theta)$. The symmetric traceless and antisymmetric eigenvalues have equal modulus only for imaginary $c_0=i a$. Comparing the singlet modulus squared with the symmetric one yields

$$
 |1+f+4g|^2-|1+f|^2=\frac{8a(\pi+a)}{\theta^2+\pi^2}.
$$

The nontrivial branch gives $a=-\pi$. The explicit unitary solution is the [standard two-index amplitude](Source.md). One can check the remaining factorization equations using its two commuting rational exchange factors. The common phase has dropped out. The assumption of a four-component real vector matters here. Another dimension changes the singlet equation.

Keep tensor slots labeled by momentum, and write $P_L,P_R$ for exchanges of the two internal indices. Apart from the common phase, each collision is

```math
 U=(\sqrt r\,I-i\sqrt{1-r}\,P_L)(\sqrt r\,I-i\sqrt{1-r}\,P_R),\qquad
 r=\frac{\theta^2}{\theta^2+\pi^2}.
```

This argument supplies a conditional explanation for the same number appearing below. In particular, requiring consistent factorizations of real scattering is a physical hypothesis. Associativity of an observer's reports alone does not imply it.

## 3. A record that learns and forgets

Give the incident particle the signs $(hx,hy)$ on the two indices. Here $x,y=\pm1$ are a cue and its answer. A new fair sign $h$ is shared between the indices and independent across uses. The pair has product $s=xy$ and both individual means vanish. Its state is $\rho_s=(I+s Z_L Z_R)/4$ with $Z$ the usual Pauli matrix. A common random sign is a real resource and the preparation already encodes the relation in the joint distribution. Two independent masks would erase it.

For the retained particle let $C=\langle Z_L Z_R\rangle$. Conditional on the fresh signs the reduced action on each old $Z$ in the Heisenberg picture is $Z\mapsto rZ+(1-r)h x I$ or its $y$ counterpart. The exchange commutator vanishes for this observable because the incident factor is a $Z$ eigenstate. Multiply the two maps and average over $h$. The cross terms vanish even for a coherent old state. Hence

$$
 C'=r^2 C+(1-r)^2 s,\qquad
 g=C/V,\qquad V=\frac{1-r}{1+r},\qquad
 g'=\lambda g+(1-\lambda)s,\quad \lambda=r^2 .
$$

Starting blank, $g$ is a weighted mean. Given a new cue $`x_*`$, the prediction of its answer is $`x_*g`$. A measurement gives a sign, with mean $C$, so estimating $g$ requires calibration and repetitions. Initial errors in the mean shrink by $\lambda^n$ after $n$ common examples. The response to continuous agreement no longer wraps around as in the [earlier rotation model](../Adaptation/README.md). Starting at $g=1$, a switch to steady disagreement gives $-1+2\lambda^n$.

**What the retained record cannot tell.** Starting diagonal, draw the fresh signs. Independently on each index keep the old sign with probability $r$, else take the new sign. For distinct old and new signs the two outgoing alternatives on that index have orthogonal departing states. Equal signs give the same sign with certainty. Thus tracing the departing system yields precisely this classical sampler on diagonal states. The balanced family stays $\rho_C$. Every final measurement on the retained internal state can be sampled using its diagonal probabilities, including histories with intervening diagonal parity projections. Coherent interventions or access to the outgoing signal change the experiment. At one collision the four old/new cross-index expectations after scattering sum to $C+s$, because each index's total sign operator is conserved. Global unitary dynamics and local forgetting coexist.

The channel is exact at specified rapidities. A sequence of equal parameters is a limit for a finite ordered train of distinct wave packets. [The ordering and error estimate](Source.md) explain why this does not supply a localized stationary device or a free intermediate measurement. Partial-swap relaxation itself is established work, for example [Ziman and Bužek](https://arxiv.org/abs/1006.2794).

**Different apparatus, same forecast.** At $\lambda=3/5$, the continuous source has $r=\sqrt{3/5}$ and $V=4-\sqrt{15}$. Instead use $r=1/4$ and send a pair independently with probability $32/75$, leaving both indices alone otherwise. Then $\lambda=1-(32/75)(1-r^2)=3/5$ and $V=3/5$. The calibrated mean agrees for every history from blank. Its measurement variance changes. The incident energy per slot in units of rest mass in the slow frame falls from 169.13 to 1.34, excluding preparation, switching, spacing, reading and transport. The [retrospective check](Retrospective.md) quantifies the readout cost. The joint predictions below use a sent pair at a specified gap, without averaging over empty slots.

## 4. What leaves the record

Prepare a retained pair with parity $+1$ and an incoming pair with parity $-1$, each otherwise uniform and independent. Put $e_a=(a,a)$, $o_b=(b,-b)$ with fair signs $a,b$. Each preparation differs at exactly one index, so the joint output, up to phase, is

```math
 \sqrt r\,|e_a,o_b\rangle-i\sqrt{1-r}\,|o_b,e_a\rangle .
```

Use logical observables $Z'=Z_L Z_R$, $X'=I_L X_R$, $Y'=Z_L Y_R$ in each output. Let $D$ be the retained expectation of $Z'$ after this reversal. Directly,

$$
 D=2r-1,\qquad \langle Z'\otimes Z'\rangle=-1,\qquad
 \langle X'\otimes Y'\rangle=k=\sqrt{r(1-r)} .
$$

Only $a=b$ contributes to the last expectation, with value $2k$ on that half. Keep every sign pair. On independent repetitions take settings $A_0=Z'$, $A_1=X'$ and $B_\pm=(-Z'\pm k Y')/\sqrt{1+k^2}$. The [CHSH](https://doi.org/10.1103/PhysRevLett.23.880) combination is

$$
 S=\langle A_0(B_++B_-)+A_1(B_+-B_-)\rangle
 =2\sqrt{1+k^2},\qquad \boxed{S^2+D^2=5}.
$$

This is a specified score, with no assertion of global optimality. For local preassigned signs the expression is $\pm2$ on each trial since one bracket vanishes. The assumed state and measurements give $S>2$ for $`0<r<1`$. Dephasing the outputs in the sign basis gives exactly the same retained statistics and $S=2/\sqrt{1+k^2}$ on these axes. At $\theta=\pi$ the retained record is maximally mixed and $S=\sqrt5$. These are *alternative measurements on repeated preparations*. Reading the parity before testing coherence can destroy the signal.

For packets whose momenta are discarded, with rapidity-independent internal preparation, replace $D,k$ by their averages and use $\bar k$ in the settings. Then

$$
 \bar S^2+\bar D^2=5-\mathrm{Var}(D)-4\mathrm{Var}(k).
$$

A finite spread lowers the sharp-gap sum whenever the gaps are genuinely different. This gives a control on an apparent failure. A physical Bell experiment would need suitable separated detectors, independent settings, correct accounting of all trials and quantified errors. The [matrix checks](../../collection/Scattering/collision.txt) are computations. No experimental violation is claimed here.

## 5. How an invisible phase reaches a clock

A transformation $U(\theta)\mapsto F(\theta)U(\theta)$ with $|F|=1$ leaves every fixed-momentum internal probability unchanged. It also cancels in momentum-discarding observations with elastic momentum labels. Interferometry across momenta, time delays and periodic levels need not agree.

Consider a large spatial circle of circumference $L$. In the center of momentum let $p=m\sinh(\theta/2)$, $e=m\cosh(\theta/2)$, $v=p/e$. Use the phase $\delta_j$ of the full two-body eigenvalue, not a half phase shift. In channel 0 both indices are symmetric under the respective exchanges. In channel 1 one is antisymmetric. Then

$$
 \delta_1-\delta_0=2\arctan(\pi/\theta)\pmod {2\pi}.
$$

The [asymptotic Bethe–Yang spectrum, Eqs. 5–6](https://arxiv.org/pdf/0812.5091#page=8) gives $pL+\delta_j(\theta)=2\pi n$ and $E=2e$. Our rapidity is $\pi$ times the scaled rapidity used there. All finite-$`L`$ formulas in this section are exact **within this level model**. Applying them to the field theory requires control of finite-size corrections and their derivatives.

The integrated negative longitudinal trace, with vacuum energy subtracted consistently, is $\mathcal D=E+L\partial_L E$. The pressure is $-\partial_L E$ in one space dimension. See also [the energy derivative formula, Eq. 3.1](https://arxiv.org/pdf/1412.8436#page=7) with its alternative trace convention and normalization. Differentiate at fixed level index, mass and transverse area **before** comparing gaps. Writing $`w_j=\delta'_j(\theta)`$ gives

$$
 p_L=-\frac{p}{L+2w_j/e},\qquad
 B_j=\mathcal D_j-2m^2/e=\frac{4v^2 w_j}{L+2w_j/e},\qquad
 \boxed{w_j=\frac{L B_j}{4v^2-2 B_j/e}} .
$$

Use nonzero momentum and a regular level with $L+2w_j/e>0$. The free subtraction uses each level's own energy. For equal gaps, choose the appropriate circumference separately in each channel or take a matched large-volume limit. Subtracting at the same integer without matching can introduce a term of the same order as the signal. Define $R=-\pi(w_1-w_0)/2$. The common phase cancels. Thus

$$
 \boxed{R=1-r,\qquad \lambda=(1-R)^2,\qquad D=1-2R,\qquad S^2+D^2=5.}
$$

Three protocols now check the same interaction. The absolute phase slope still contains information absent from all four numbers. An energy spectrum measured at nearby lengths is already enough to recover it. Gravity offers another readout under an additional matching assumption.

### Let geometry and a material clock disagree

An exactly frozen transverse area forbids the required classical stress in the [earlier plane geometry](Bridge.md). Keep an independent relative phase $\chi$ of the matrix field, and measure how it departs from its former relation to area. For a homogeneous periodic metric with proper longitudinal length $L$, transverse area $\mathcal A$, proper time $\tau$, and $d=\log(\mathcal A/\mathcal A_0)-\chi/c$, the [Einstein and clock equations](Bridge.md#4-let-the-phase-clock-and-area-disagree) give

$$
 \frac{d}{d\tau}(L\mathcal A\dot d)=\frac{\mathcal D}{2K},\qquad
 \mathcal D=L\mathcal A(\rho-p_\parallel).
$$

The free homogeneous clock has $\rho_\chi=p_{\parallel,\chi}=\kappa\dot\chi^2/2$ with $\kappa=4K$. Its trace contribution vanishes, while its energy gravitates. If $\dot d=0$ initially then $\mathcal D=2KL\mathcal A\ddot d$. A monotone clock also gives $`\ddot d=\dot\chi^2\,\partial_\chi^2 d`$ at that instant, where the last derivative means curvature of the discrepancy as a function of the tracked phase.

**The added physical assumption.** In a homogeneous truncation take a matter action $`-\int N E_j(L,\mathcal A)\,dt`$ with lapse $N$ and the level energy above, at a fixed integer and channel. Varying it gives $\rho_m=E/(L\mathcal A)$, $p_{\parallel,m}=-E_L/\mathcal A$, $p_{\perp,m}=-E_{\mathcal A}/L$. These obey energy conservation, including work on both directions. This supplies the required $\mathcal D$. It is an effective constitutive law. It omits transitions, vacuum corrections, higher modes and possible curvature-dependent terms. The [obstruction to holding the quantum gap constant](Bridge.md#3-a-focusing-test-for-that-limit) remains. The ring and the scattering train are separate experiments within the proposal.

For clarity, $H=\dot L/L$, $h=\dot{\mathcal A}/(2\mathcal A)$ and $w=\dot\chi$ satisfy, with total pressures and density,

$$
 h^2+2Hh=\rho/(2K),\qquad
 2\dot h+3h^2=-p_\parallel/(2K),\qquad
 \dot H+\dot h+H^2+h^2+Hh=-p_\perp/(2K),\qquad
 \dot w=-(H+2h)w .
$$

Thus one can satisfy the initial constraint with $h>0$, $w=2ch$ and $H$ determined by the density. The smooth regular-level equations admit local evolution. This is how the [numerical model](../../collection/Scattering/clock.py) compares two otherwise identical initial geometries.

## 6. One local reading constrains an entire phase function

Choose a reference amplitude with the fixed matrix ratios of §2. Denote an alternative by $S_{\rm alt}(\theta)=F(\theta) S_{\rm ref}(\theta)$. This $S_{\rm alt}$ is a scattering matrix, distinct from the Bell score. Assume the ratio is holomorphic throughout $`0<\mathrm{Im}\,\theta<\pi`$, is analytic through the real line, is unitary on real rapidities, and satisfies scalar crossing $F(i\pi-\theta)=F(\theta)$. Also assume a polynomial growth bound in $z=\sinh\theta$ throughout the closed strip and regularity at the boundary. These are assumptions on the **ratio**, stronger than elastic unitarity. In particular, poles from zeros of the reference require investigation.

Crossing makes $F(\theta)=f(\sinh\theta)$ single valued on the upper half-plane. The two inverse branches agree by reflection about $i\pi/2$. At the branch point the Taylor series is even in $\theta-i\pi/2$, so $f$ is regular there. Real boundary values have modulus one. The growth assumption implies $|f|\le1$ inside. Apply the maximum modulus principle on large upper half-disks to $f(z)/(1-i\epsilon z)^N$ with $N$ larger than the polynomial degree, then let $\epsilon$ decrease to zero.

**Conditional sum rule.** Let $`u=\sinh\theta_*`$ for a positive matched gap. Infer the absolute slope $w_j$ from the pressure or, conditionally, the clock in §5. In the same channel and at the same gap set $`\eta=(w_{j,\rm alt}-w_{j,\rm ref})/\cosh\theta_*`$. Then

```math
 \boxed{\displaystyle
 \eta=\frac{1}{2\pi}\int_{-\infty}^{\infty}
 \frac{|f(t)-f(u)|^2}{(t-u)^2}\,dt .}
```

*Derivation.* The bounded harmonic function $1-\mathrm{Re}[\overline{f(u)}f(z)]$ on the upper half-plane has boundary values $|f(t)-f(u)|^2/2$. Use the Poisson integral at $z=u+i y$ and divide by $y$. Its left side tends to $\mathrm{Im}[f'(u)/f(u)]$ by analyticity. Its right side has the displayed integrand with denominator $(t-u)^2+y^2$. Take $y\downarrow0$ by monotone convergence. The real-axis phase derivative and the change of variable give exactly $\eta$. This is a form of the classical boundary kernel norm identity for inner functions, related to [Ahern–Clark theory and its extensions](https://arxiv.org/abs/0802.0792). The application here is the inference from the level stress.

The consequences are stronger than a fit at one momentum.

* **Negative excess** rules out the joint assumptions at that gap, if errors and finite-size corrections are controlled.
* **Zero excess** forces $f$ constant everywhere by continuity and the Poisson representation. With $F(-\theta)F(\theta)=1$ the constant is a sign. A known value at one gap, e.g. from the absolute matched level, settles that sign.
* **Positive excess** fixes an integral, not the shape of the phase. If $0\le\eta\le\varepsilon$, then over $|t-u|\le a$ the mean squared difference from $f(u)$ is at most $\pi a\varepsilon$. The fraction on which the difference exceeds $q>0$ is at most $\min(1,\pi a\varepsilon/q^2)$. This follows by bounding $(t-u)^2$ above by $a^2$. Divide by the interval length $2a$. The measure here is uniform in $\sinh\theta$, not uniform in speed. A measurement of $f(u)$ itself is needed to compare to a specific absolute normalization.
* **Finite accuracy matters.** At fixed $e,L,v$ the inversion slope is $dw_j/d\mathcal D=4Lv^2/(4v^2-2B_j/e)^2$. Use the upper endpoint of a measured trace interval for an upper bound, provided the interval stays on the regular branch. The other calibration errors, including those in the reference, must also be propagated. Sensitivity to trace error grows with $L$ at fixed gap.

The class cannot be suppressed in reporting the conclusion. For instance $(z+i b)/(z-i b)$ with $b>0$ has unit modulus on the real axis and negative slope there. Its pole invalidates the sum rule. Conversely, for $B_a(z)=(z-i a)/(z+i a)$ the allowed products $B_a(z-3)B_a(z+3)$ can have arbitrarily small slope at $u=1$ and approach a difference of two in amplitude at $t=3$ as $a\to0^+$. A small integral does not supply a pointwise guarantee. [Direct quadrature and controls](../../collection/Scattering/sumrule.txt)

### A pair of preparations that isolates the effect

Take the standard scalar in [Source.md](Source.md), and compare it with that scalar multiplied by

$$
 F(\theta)=\left(\frac{\sinh\theta-i b}{\sinh\theta+i b}\right)^4,
 \qquad b=\sinh\pi .
$$

This is a pole-free scalar factor in the physical strip, of the usual CDD type. It preserves crossing, unitarity and factorization. At $`\theta_*=\pi`$ its value is one. Its extra slope is $4\coth\pi$. Thus the two laws give the **same** energy at the chosen circumference, internal probabilities at every gap, memory coefficient, Bell score and relative phase slopes. The absolute pressure differs. Whether this modified scattering amplitude has a satisfactory ultraviolet completion as a local field theory is a separate question.

Use channel 0 with phase branch $\pi+\delta(\theta)$ from [the integral in §2](Source.md#2-fixing-the-phase-sign-and-order). For the alternative add $2\pi-8\arctan(b/\sinh\theta)$, zero at the target. Set $n=20$, $K=m_0=\mathcal A_0=1$, $h_0=0.02$, $c=1/2$, $\chi_0=0$ and $w_0=0.02$. The initial constraint gives $H_0=1.19804745$ in both cases.

| Quantity in model units | Reference | Modified |
|---|---:|---:|
| $L$ | 52.35974769 | 52.35974769 |
| $E$ | 5.01835696 | 5.01835696 |
| $w_j$ (phase slope) | 0.34327875 | 4.35824625 |
| $\mathcal D$ | 0.81901828 | 1.05971259 |
| Initial $\ddot d$ | 0.00782107 | 0.01011953 |
| $d$ after 0.5 proper time units, illustrative evolution | 0.00080000 | 0.00095259 |

The initial acceleration differs by **29.39%** in this example. For the finite evolution alone we specified $m(\mathcal A)=m_0(\mathcal A/\mathcal A_0)^{1/5}$ to check work in the transverse directions. This illustrative function is not inferred from the quantum field. Its derivative does not enter the initial longitudinal reading. The [numerical check](../../collection/Scattering/clock.txt) differentiates the implicit spectrum by independently resolving nearby lengths, verifies the pressure inversion and evolves the homogeneous equations. These are model outputs, not measurements.

## 7. What would count as a decisive failure?

Start with the absolute pressure test before invoking gravity. A controlled independent calculation of the two level spectra, including the finite-size terms omitted by Bethe–Yang, can test the proposed inference without using the same phase formula to generate and recover the data. In the gravity model, calibrate the material clock and the initial volume independently and compare the inferred longitudinal trace with the one from pressure. A mismatch there would isolate the matching assumption even if the scattering predictions work.

The main scientific limitation is that the flat scattering law and the effective homogeneous source have been connected by specifying an energy function. A full derivation must supply the renormalized stress in the evolving geometry, including the actual detector and state preparation. A result about one scalar ambiguity cannot select the field content, dimensionality, initial state or underlying substrate of our universe. It also cannot establish a necessary transition to biological observers or conscious experience.
