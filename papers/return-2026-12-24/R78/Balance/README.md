# What thermal balance hides and two energy gaps reveal

**R78 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Earlier signed law](../../../measure-2026-12-24/R75/Orientation/README.md) · [R77 calibration problem](../../../measure-2026-12-24/R77/README.md) · [Lean](Balance.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

A thermometer can give exactly the right answer even when the proposed phase response is doubled, reversed or removed. There is a more informative test. Let a two-state pointer exchange energy with a source, one energy unit at a time in one experiment and two at a time in another. Compare each transition against a reference. Combine the results around triangles of energy levels.

**For unit positive phase gain, a fourth difference calculated from those triangles must equal 16.** This number survives an unknown energy origin, different strengths on every measured transition, arbitrary phase conventions attached to individual levels and an unknown reference angle for each gap. The test requires specified relations between the two parts of each transition and between the reference settings. It checks those premises jointly with the gain.

The question has two parts. Equilibrium alone leaves the gain free. The extra observations below can recover it within the interaction family. The argument never infers a universal numerical coupling from thermal equilibrium.

## 1. An autonomous probe with exact detailed balance

Use units in which $\hbar=1$ and the spacing between neighboring source energies is one. Take $n$ nondegenerate levels $E_j=j-(n-1)/2$, $`0\le j<n`$, with free Hamiltonian $H$. An overall additive shift is allowed. Let $Z$ be a Hermitian involution. The numerical example uses the reflection $Z=I-2\mathbf1\mathbf1^T/n$. The source has Gibbs populations $w_j\propto q^j$, $q=e^{-\beta}>0$. The pointer has gap $g=1$ or $2$.

The [response family](../../../measure-2026-12-24/R77/Covariance/README.md) under test acts on this same source Hamiltonian,

```math
J^\lambda_Z(H)=\frac{ZH+HZ-i\lambda(ZH-HZ)}{2},\qquad
J^\lambda_Z(H+dI)_{j,j+g}=Z_{j,j+g}\left(E_j+g/2+d-i\lambda g/2\right).
```

The unknown $d$ includes the operative energy offset. Applying this response to the full generator is an extra physical hypothesis. In the original clock some local prices differ from the full generator.

For each gap and one of the four settings $c=1,-1,i,-i$, use the fixed joint generator

```math
G_c=\begin{pmatrix} H&V_c^\dagger\\ V_c&H+gI\end{pmatrix},\qquad
V_c=\sum_{j=0}^{n-1-g}(A_{jg}+cR_{jg})|j\rangle\langle j+g|.
```

$A$ is the sensed transition and $R$ is a reference transition. A unitary on the pointer supplies the relative quadrature only if it affects one of these paths selectively. The ability to set the four relative phases is assumed. Each run has no time-varying drive. The pointer starts in the ground state for the forward test or the excited state for the reverse test. The source is prepared afresh. The block interaction commutes with the sum of the bare energies. These exact resonances and the absence of other matrix elements are part of the design. A constant can make the total generator positive without affecting any transition.

Each sector $|j+g,0\rangle,|j,1\rangle$ has identical diagonal energies. Its Hamiltonian after subtraction of that common energy squares to $|A_{jg}+cR_{jg}|^2 I$. At time $t$ the pointer and final energy have joint probabilities
$$
p_{jg}(c)=w_{j+g}\sin^2(t|A_{jg}+cR_{jg}|),\qquad
p^\leftarrow_{jg}(c)=w_j\sin^2(t|A_{jg}+cR_{jg}|).
$$
Here $p$ counts arriving at $|j,1\rangle$ and $p^\leftarrow$ counts arriving at $|j+g,0\rangle$, divided by **all** respective launches. The unpaired levels stay put.

Consequently $p=q^g p^\leftarrow$ for every gain, every reference and every time. Wherever $p+p^\leftarrow>0$ the bounded contrast is
$$
\frac{p^\leftarrow-p}{p^\leftarrow+p}=\tanh(\beta g/2).
$$
For the double gap this is the [original bounded sum](../../../measure-2026-12-24/R76/Bridge/BoundedObserver/Einstein.lean) of the single-gap value with itself. Even perfect agreement at both gaps supplies no evidence for a particular $\lambda$. If the pointer also starts in the Gibbs state at the same temperature then the joint product state is constant because it is a function of the conserved bare energy. The pointer preparation used here is a resource.

## 2. Getting phase information from probabilities

Assume $t|A_{jg}+cR_{jg}|<\pi/2$ for all settings. Define $L(c)=[\arcsin\sqrt{p_{jg}(c)/w_{j+g}}]^2$. For each line form
$$
C_{jg}=\frac{L(1)-L(-1)+i[L(i)-L(-i)]}{4}
=t^2 A_{jg}\overline{R_{jg}}.
$$
This follows by expanding the four squared moduli. The scale of time cancels in the later ratios. If the populations are unknown but repeatable, repeat the measurement at twice the duration. The same normalized value $p(t)/w_{j+g}$ equals $1-p(2t)/(4p(t))$ when $p(t)>0$. A zero reading is assigned zero under the branch bound and strictly positive populations. Very small readings make this substitution sensitive to noise. This approach needs no Gibbs assumption for the inversion itself. Detailed balance can still be tested separately.

There is an exact alternative to the branch bound. Use three positive durations with pairwise irrational ratios and known populations. Equality of $\sin^2(tu)$ and $\sin^2(tv)$ at each duration implies $t(u-v)$ or $t(u+v)$ is a multiple of $\pi$. Some sign occurs at least twice. The irrational ratio forces the corresponding sum or difference to vanish, so $u=v$ for nonnegative amplitudes. This argument does not provide a stable inversion at finite precision for unbounded amplitudes.

Take the following explicit restriction on the pickup and reference,
$$
\boxed{C_{jg}=a_{jg} e^{i(\theta_j-\theta_{j+g}+\phi_g)}
        (E_j+g/2+d-i\lambda g/2).} \tag{1}
$$
Here $a_{jg}$ are arbitrary nonzero **real** numbers. For example, one can take $A_{jg}$ proportional to the corresponding entry of $J^\lambda_Z(H+dI)$ and $R_{jg}$ proportional to $Z_{j,j+g}$ with the opposite reference phase. The two proportionality magnitudes may vary independently from line to line. Their product, $t^2$ and $|Z_{j,j+g}|^2$ enter $a_{jg}$. Only the phase of their relative calibration is restricted. A mere rephasing of the common energy eigenbasis would cancel in $A\bar R$ already. The $\theta_j$ allow extra relative phase shifts on one path.

Equation (1) requires that the same pickup factor multiply the symmetric and commutator parts on a given line. An unknown relative factor $h$ affecting only the commutator replaces $\lambda$ by $h\lambda$. No observation of this apparatus separates these two numbers.

## 3. A smaller test when a single gap shares a reference

First suppose $\theta_j=0$ and $g=1$. Write $C_j=a_j e^{i\phi}(x_j-iy)$, $x_j=E_j+1/2+d$, $y=\lambda/2$. Then
$$
D_{jk}=\mathrm{Im}(\overline{C_j}C_k)=a_j a_k y(k-j).
$$
All these determinants vanish for zero gain. For nonzero gain, the first three lines determine $a_1/a_2=2D_{01}/D_{02}$. Therefore
$$
\frac{C_1}{2D_{01}C_2/D_{02}-C_1}=x_1-iy .
$$
A fourth line, excluded from the inference, must satisfy
$$
D_{02}D_{13}-4D_{01}D_{23}=0.
$$
A fourth-line error can falsify the model. Passing one such test cannot certify the reference.

**Two lines can fail.** For central means $-1/2,1/2$ the two complex factors at $d=0,\lambda=1$ are $u_\pm=\pm1/2-i/2$. Take $d=3/10,\lambda=4/5$ instead, giving $v_\pm=\pm1/2+3/10-2i/5$. The two ratios $v_\pm/u_\pm$ have the same phase. Rescale each pickup by $|u_\pm/v_\pm|$ and rotate the common reference by that shared phase. All four probabilities at both lines agree at every time. The extra line has real identifying power.

**Five-level calculation.** Take $q=4/5$, $t=9/10$, $d=1/5$. Multiply the signed entries by $(1,0.9,1.1,0.8)$ and the reference entries of $Z$ by $(0.9,1.1,0.8,1)(3+4i)/5$. At $\lambda=1$ the probabilities are as follows.

| Final level | $c=1$ | $c=-1$ | $c=i$ | $c=-i$ |
|---|---:|---:|---:|---:|
| 0 | 0.018791 | 0.121223 | 0.105206 | 0.041120 |
| 1 | 0.008195 | 0.057921 | 0.031775 | 0.036914 |
| 2 | 0.028955 | 0.027743 | 0.000430 | 0.052663 |
| 3 | 0.052995 | 0.029179 | 0.005499 | 0.069605 |

At the nominal examples $\lambda=\pm1$, uncertainty of $10^{-4}$ per raw probability with exact populations gives gain error below $0.049$ and offset error below $0.026$. The fourth-line residual using $C/t^2$ has magnitude below $0.000025$. Multiplying the final reference alone by $(4+3i)/5$ at $\lambda=1$ raises the residual above $0.00075$ at the same precision. These are deterministic bounds from [interval arithmetic](check.py).

If the source energy cannot be read out, one can instead change the preparation. For three levels the two unconditional pointer probabilities at $q=1$ and $q=1/2$ are $(s+t')/3$ and $(2s+t')/7$ where $s,t'$ are the two transition probabilities for the respective occupied upper states. They recover both. In general the total for gap $g$, multiplied by $\sum_j q^j$ and divided by $q^g$, is a polynomial of degree at most $n-g-1$. Thus $n-g$ known distinct positive population ratios suffice with unchanged interactions in exact arithmetic.

## 4. Two gaps remove all level phases

Allow every $\theta_j$ in (1) to vary independently. Use the same level phases in both gap experiments. Form a triangle for each triple of levels,
$$
T_j=C_{j,1} C_{j+1,1}\overline{C_{j,2}},\qquad x_j=E_j+1+d .
$$
The level phases cancel around this triangle. Only the common phase $2\phi_1-\phi_2$ survives. Each $T_j$ is a nonzero real multiplier times that common rotation applied to

```math
\begin{aligned}
 &(x_j-1/2-i\lambda/2)(x_j+1/2-i\lambda/2)(x_j+i\lambda)\\
 &=R(x_j)-iB,\qquad
 R(x)=x^3+(3\lambda^2-1)x/4,\qquad B=\lambda(1+\lambda^2)/4 .
\end{aligned}
```

The imaginary part inside the rotation has become **constant along the ladder**.

Define $K_j=\mathrm{Re}(\overline T_j T_{j+1})/\mathrm{Im}(\overline T_j T_{j+1})$, and write $u=x_j+1/2$. The rotation and both real multipliers cancel. Two polynomial identities give

```math
\begin{aligned}
B[R(u+1/2)-R(u-1/2)]&=3B(u^2+\lambda^2/4),\\
R(u-1/2)R(u+1/2)+B^2 &=(u^2+\lambda^2/4)Q(u),\\
Q(u)&=u^4+\frac54(\lambda^2-1)u^2+
       \frac{4-\lambda^2+4\lambda^4}{16}.
\end{aligned}
```

For $\lambda\ne0$ all denominators are nonzero. For zero gain all the imaginary products vanish. This gives a separate zero test provided all required couplings are present. A mixture of zero and nonzero denominators would contradict the exact family.

Thus $K_j=Q(u)/(3B)$. Neighboring values of $u$ are one apart. The fourth forward difference of a monic quartic with unit step is 24, so

```math
\boxed{
 (K_{j+4}-4K_{j+3}+6K_{j+2}-4K_{j+1}+K_j)\,\lambda(1+\lambda^2)=32 .
} \tag{2}
```

This determines the real gain uniquely. The difference of $a(1+a^2)$ and $b(1+b^2)$ is $(a-b)(1+a^2+ab+b^2)$ with strictly positive second factor. The convention for which controlled setting is $+i$ still matters. Conjugating all contrasts reverses the inferred sign.

Eight source levels give six triangles and five $K_j$. The ninth level gives a second test. The two fourth differences overlap, so their errors should not be treated as statistically independent. An additional test uses the entire quartic shape. Once the leading term is fixed, the coefficient of $j^3$ fixes the offset of $u$ and the remaining coefficients must agree with the displayed $Q$. A common fourth difference alone is only necessary.

### A finite calculation

For a nine-level case choose $d=1/2$, $q=9/10$, $t=1$, and $Z$ as in section 1. Use $s_{jg}=[9+((2j+g)\bmod3)]/10$ on the signed entry and $r_{jg}=[9+((j+g)\bmod3)]/10$ on the reference entry. With $v_j=[(4+3i)/5]^{j^2}$ the reference also carries the phase
$$
[(3+4i)/5]^g(v_{j+g}/v_j)
$$
and a further factor $i$ only at gap two. The gain estimator receives none of these phase or strength values. Its use of the principal arcsine branch needs an independent bound on amplitudes. The simulation checks that bound directly.

At $\lambda=1$ the six values of $K$ are
$$
(10.95833,\ 0.95833,\ 0.29167,\ 0.95833,\ 10.95833,\ 54.29167)
$$
to the displayed precision. Both fourth differences are exactly **16**. Multiplying the final gap-two reference alone by $(4+3i)/5$ preserves the first five entries but the second fourth difference becomes approximately **−37.008**. Every forward to reverse thermal ratio still agrees. The phase change violates the shared triangle convention, and the held-out comparison detects it.

At the nominal untampered table, allowing each of the 60 joint probabilities to change by $10^{-6}$ in absolute value gives a first fourth difference within $0.204$ of 16 and confines any compatible gain to
$$
0.993<\lambda<1.007 .
$$
The second difference of order four exceeds 13. In the altered table that same reading is below $-36$. These bounds assume known populations and include the arcsine inversion. With unknown repeated populations the two-duration inversion gives respective fourth differences within $0.248$ and $0.867$ of 16 at $10^{-7}$ error per probability. The [less precise examples](results.txt) show rapid loss of resolution near small denominators. All tolerances refer to the nominal tables. Stability of the source, achievable precision and number of trials require separate investigation.

## 5. Exact failure with unrestricted line phases

Take a nonzero measured line $A$ and let a proposed different gain give $A'$ before adjusting its real pickup. Provided $A'\ne0$, choose the new pickup factor $|A/A'|$. Then $|A/A'|A'=u A$ with $|u|=1$. A reference $R'=uR$ gives
$$
|uA+cR'|^2=|A+cR|^2 .
$$
If these changes can be applied independently to every line, **all pointer populations in both directions agree for every time and every temperature**. This equality concerns energy-basis launches and readouts. Interference between different total energy sectors could break it. In the two-gap test such arbitrary changes generally violate (1). Agreement with (2) cannot independently establish the phase calibration. Conversely, a failure of (2) calls for checks of the pickup, the level spacings and the coherence of the two controls before drawing a conclusion about the signed response.

## 6. A second route using the mean energy cost of a flip

The ladder need not be available. Here is a different experiment for an arbitrary finite source. It requires a calibrated quadrature reference and access to moments of the full interacting energy. This section uses no resonant selection.

Write $D=\kappa J_Z^\lambda(H)+bZ$, with unknown nonzero real $\kappa$ and real $b$, and $H_\pm=(H\pm ZHZ)/2$. Then
$$
ZD=\kappa H_++bI-i\kappa\lambda H_- .
$$
For a Gibbs state at inverse temperature $\beta$ write $U_\beta=\langle H\rangle_\beta$ and $W_\beta=\langle ZHZ-H\rangle_\beta$. The latter is the mean energy change if the orientation operation $Z$ is applied. Since $|Z_{jk}|^2=|Z_{kj}|^2$, each pair $`E_j<E_k`$ contributes $(w_j-w_k)(E_k-E_j)|Z_{jk}|^2$ to $W_\beta$. Hence for positive $\beta$ the work is strictly positive exactly when $H$ and $Z$ do not commute.

The complex comparison $C_\beta=\langle ZD\rangle_\beta$ obeys
$$
C_\beta=\kappa(U_\beta+W_\beta/2)+b+i\kappa\lambda W_\beta/2.
$$
One idealized readout uses the block generator in section 1 with $V_c=D+cZ$ and the pointer initially in its ground state. Its second energy moment is $\langle H^2+V_c^\dagger V_c\rangle_\beta$. Taking the same four differences as in section 2 recovers $C_\beta$. This measurement includes the apparatus interaction. Projecting to resonant lines would give a different experiment.

At $\beta=0$ the source is maximally mixed and $W_0=0$. Provided both denominator factors are nonzero,

```math
\lambda=\frac{2\mathrm{Im}\,C_\beta\,(U_\beta+W_\beta/2-U_0)}
 {W_\beta\,(\mathrm{Re}\,C_\beta-\mathrm{Re}\,C_0)} .
```

The energy offset and the common gain have canceled. This denominator condition has a structural explanation. Differentiating finite Gibbs sums at zero gives

```math
\left.\partial_\beta\mathrm{Re}\,C_\beta\right|_0
  =-\kappa\mathrm{Var}_0(H_+),\qquad
\left.\partial_\beta\mathrm{Im}\,C_\beta\right|_0
  =\kappa\lambda\langle H_-^2\rangle_0 .
```

Indeed conjugation by $Z$ leaves $H_+$ fixed and reverses $H_-$, forcing $`\mathrm{Tr}\,H_-=\mathrm{Tr}\,H_+H_-=0`$. If $H_+$ is nonscalar and $H_-\ne0$, every sufficiently small positive inverse temperature works in exact arithmetic. Near zero the signal also tends to zero.

If $H_+=aI$, a continuum of triples $(\kappa,b,\lambda)$ with $\kappa a+b$ and $\kappa\lambda$ fixed gives **exactly the same operator $D$**. For example $H=\sigma_x$, $Z=\sigma_z$ and $b=0$ allow $(\kappa,\lambda)=(1,1)$ or $(2,1/2)$. If $H_-=0$, every gain is invisible. Thus a nontrivial mixture of the two parts of the source has a calibration role.

## 7. Proof scope

[Lean](Balance.lean) checks 27 statements. These include exchange and detailed-balance algebra, quadrature and timing inversions, the three-line gain formula, phase cancellation, the real and imaginary triangle polynomials, the adjacent identities, the fourth difference and uniqueness, the drift identity and the mean-work inversion. The Hamiltonian constructions, matrix arguments and interpretation also use written proofs. [Python](check.py) directly exponentiates 224 ten-state and 56 eighteen-state systems, checks explicit rivals and computes nominal interval bounds with 192-bit Arb arithmetic. A separate set of 64 finite thermal examples checks the work and energy-moment argument.

The calibrations remove several unknowns within an assumed family. None establishes that a physical clock senses its own Hamiltonian according to this law or that the reference shares its coupling. No thermal argument here chooses unit gain. An independent physical identification of that interaction remains essential.
