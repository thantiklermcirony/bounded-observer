[All studies](../../ORDER.md) · [Original source](../../collection/Return-Field/Matter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What does a real pion force us to add?

[Guide](README.md) · [Weak-decay control](Weak.md) · [Quadratic trace law](Composition.md) · [Calculation and input tables](../../collection/Return-Field/matter.py) · [Results](../../collection/Return-Field/matter.txt)

**A failed identification and a conditional reconstruction.** The two-channel trace metric has the same leading kinetic form used for pions. If we try to explain the measured neutral pion with this kinetic term, ordinary vector coupling to light and inversion-even masses alone, its two-photon decay width comes out exactly zero. The measured width is about 7.8 eV. What is missing carries information which ordinary charged motion cannot see.

With further assumptions about how matter generates two different responses, the observed decay and 18 published collision measurements can be compared without putting in the usual fractional charges or choosing the number of repeated copies. Three copies survive over a calculable range of model errors. The calculation gives the range and exhibits an alternative as soon as the range is exceeded. The assumptions about these responses are substantial. The measurements do not establish a derivation of QCD from finite returns.

## 1. Why the unmodified assignment fails twice

Here we test a proposed identification in **four spacetime dimensions**, using signature $(+---)$, natural units and local particle kinematics. It differs from a spatially homogeneous rotor or a field with two exact spacetime symmetries. Let $U$ take values in $U(2)$ and consider

```math
 \mathcal L=\frac{F^2}{4}\mathrm{Tr}\,D_\mu U^\dagger D^\mu U
 -V(U)-\frac14F_{\mu\nu}F^{\mu\nu},\qquad
 D_\mu U=\partial_\mu U-ieA_\mu[Q,U].
```

Here $F$ is a decay constant and $F_{\mu\nu}$ the electromagnetic field strength. The real diagonal matrix $Q$ has entries $u,d$, in units of the positron charge. Write $U=e^{i\eta/F}S$, $S=\exp(i\pi^a\tau_a/F)\in SU(2)$ locally, with Pauli matrices $\tau_a$. The names of these fields are part of the trial.

**First failure, the extra scalar.** With $V=0$, the central phase is locally free because $\mathrm{Tr}(S^\dagger D_\mu S)=0$. The quadratic spectrum about $I$ has four massless modes. Give all four a mass with the simple degenerate light-quark term $`V_m=(F^2 m^2/2)(2-\mathrm{ReTr}\, U)`$. Then
$$
 V_m=\tfrac12 m^2(\eta^2+\pi^a\pi^a)+O(\text{fields}^4).
$$
The equal singlet and triplet masses at this order fail even in a two-flavour comparison. In the physical-light-quark ensemble cA2.09.48 of [Dimopoulos et al., Table II](https://arxiv.org/pdf/1812.08787#page=11), the charged pion mass in lattice units is $0.06211(6)$, and the two singlet determinations are $0.361(14)$ and $0.369(10)$. The corresponding ratios are **5.81 and 5.94**. All five ensembles separate the quoted bands. This compares to simulations of two-flavour QCD, with one lattice spacing and correlated methods. The simulated singlet $\eta_2$ is not the physical three-flavour $\eta'$.

QCD already supplies an explanation. Its singlet axial current has a gluonic anomaly even with massless quarks. The light two-flavour theory can retain only the three Goldstone modes. See [Kaiser, §§2–3](https://arxiv.org/pdf/hep-ph/0011377#page=5). In a model retaining $\eta$, adding $`V_A=F^2 M_A^2(1-\mathrm{Re}\,\det U)/4`$ gives a singlet mass squared $m^2+M_A^2$ at quadratic order. This illustrates an allowed extra scale once central shift invariance is lost. It does not calculate $M_A$ or establish the full anomalous Ward identities.

**Second failure, a forbidden decay.** For either $U(2)$ or $SU(2)$ suppose $V(U^\dagger)=V(U)$, the regulator and measure respect the internal transformation $U\mapsto U^\dagger$ at fixed $A_\mu$, and the vacuum preserves it. The vector covariant derivative respects the adjoint operation. Cyclicity of trace makes the action invariant. One pion about $I$ is odd and two photons are even. Acting with this transformation on the matrix element sends it to its negative. Thus
$$
 \Gamma(\pi^0\to\gamma\gamma)=0 .
$$
This holds even with the two even mass terms and symmetry-preserving quantum corrections. The transformation leaves spacetime untouched. It is stronger than physical parity. The combined PrimEx determination is $7.802\pm0.052_{\rm stat}\pm0.105_{\rm syst}$ eV, from [Larin et al., Science 368, 506](https://doi.org/10.1126/science.aay6641) and the [collaboration's numerical summary, slide 26](https://www.jlab.org/sites/default/files/user-liaison/jluo2020/primakoff-Gan-2020.pdf#page=26). The nonzero width rejects this limited identification. Dropping to $SU(2)$ alone does not cure it.

The electromagnetic anomaly is a separate issue from the gluonic singlet mass. The low-energy response includes a term proportional to $\pi^0 F_{\mu\nu}\widetilde F^{\mu\nu}$, with the dual defined using spacetime orientation. It violates the internal inversion above while respecting physical parity. [Kaiser](https://arxiv.org/abs/hep-ph/0011377) derives the two-flavour anomalous effective action. The chiral kinetic term may remain the correct leading term in a **larger** action.

## 2. A comparison that can see the common charge

The covariant derivative sees $u-d$ alone. Adding $cI$ to $Q$ changes no commutator. There is a precise way to identify the extra information carried by a pair of insertions of the same charge.

Suppose an extensive signed response $B(T,Q)$, in every finite dimension, is real-linear in the Hermitian selector $T$, homogeneous of degree two in the Hermitian charge $Q$ for real rescalings, unchanged by simultaneous changes of basis, and additive on block sums of pairs. Then for one constant $k$,
$$
 B(T,Q)=k\mathrm{Tr}(TQ^2).
$$
Diagonalize $Q$. Average the selector over all diagonal signs, which preserve $Q$. Linearity leaves only the diagonal. Direct-sum additivity reduces the problem to dimension one, where $B(t,q)=tq^2 B(1,1)$. This also proves the formula for noncommuting inputs. The coefficient may be zero. If only normalized block averages are allowed, the same proof gives $k\mathrm{Tr}(TQ^2)/\dim Q$ instead.

There is a direct mathematical link to [the normalized trace cost](Composition.md). Tilting $Q$ to $e^{zT/4}Q e^{zT/4}$ and differentiating that quadratic cost at zero gives precisely the normalized expression up to scale. The tilt is a relative gain change. Identifying the derivative with a physical anomalous amplitude requires more input. Counting an unnormalized total across distinguishable copies is another assumption. Normalized traces alone cannot count copies.

For $T=\mathrm{diag}(1,-1)$ and $u-d=1$, the unnormalized response per copy is $u^2-d^2=u+d$ in units of $k$. A common charge offset $c$ changes it by $2c$. Thus a theory that discards every common charge offset, but also demands a response of this kind on all such pairs, must set $k=0$. The distinction is between a relative charge comparison and access to a second response. It does not require that the central phase of $U$ itself be a light particle.

## 3. Counting copies using different responses

The following is an inverse problem with imported physical structure. Assume a positive integer $N$ of equal contributions per flavour. This is a proposed species multiplicity, distinct from the two flavour indices of the return matrix. The symbol $d$ here denotes the down charge. Assume also a charged pion with unit charge fixes $u-d=1$, the strange and down charges agree, and the charm and up charges agree. Adopt the usual leading anomaly normalization for the two-photon **amplitude** and the electromagnetic parton counting rule for the hadronic **cross section**. In an amplitude the signed contributions add before squaring. In the inclusive rate orthogonal outcomes are summed. The three ideal numbers are
$$
 A=N(u^2-d^2),\qquad
 R_3=N(u^2+2d^2),\qquad R_4=2N(u^2+d^2).
$$
The pion width measures $|A|$ at this order, via $\Gamma_0 A^2$ with $\Gamma_0=\alpha^2 m_\pi^3/(64\pi^3 F_\pi^2)$. Use a rounded reference of $7.75$ eV throughout, consistent with $F_\pi=92.28$ MeV, $m_\pi$ near $134.977$ MeV and $\alpha^{-1}$ near $137.036$. See [the decay-constant convention](https://arxiv.org/pdf/1710.00824#page=1), [the width formula and PrimEx numbers](https://arxiv.org/pdf/2203.01639#page=3) and [Bär and Wiese on the charge factor](https://arxiv.org/pdf/hep-ph/0105258#page=4). The calibration is held fixed across the inverse problem. A change in the underlying strong theory could itself change $F_\pi$ and $m_\pi$.

For $R$ use the measured ratio of the hadronic production cross section in electron–positron annihilation to the lowest-order muon-pair cross section. The indices count active flavours in the leading model. The standard parton expression and corrections are described by [CLEO, Eqs. (1)–(2)](https://arxiv.org/pdf/0706.2813#page=3). The assignments of the light and charm windows already use knowledge of the spectrum. The scalar theory of §1 supplies neither quarks nor the parton rule.

Eliminate the charges by $u=(1+A/N)/2,\ d=u-1$. Then
$$
 \boxed{R_4=N+A^2/N,\qquad R_3=3R_4/4-A/2.}
$$
Hence in the ideal experiment $A=3R_4/2-2R_3$ and $N$ solves $N^2-R_4N+A^2=0$. The positive integer restriction is meaningful here. With $A=1$ the ideal $R_4=10/3$ would allow $3$ and $1/3$ as real roots. Only $3$ is an admissible copy count. In contrast, the pion width alone is identical at this order for **every** $N$ if $u=(1+1/N)/2$ and $d=u-1$. The point that the decay cannot independently count colours with consistent charge assignments is established by [Bär and Wiese](https://arxiv.org/abs/hep-ph/0105258). Our inverse problem allows even counts and other charges as algebraic candidates. They need not extend to anomaly-free electroweak theories.

## 4. What the measurements can actually separate

The check uses the combined PrimEx value above and the following rows, transcribed in [matter.py](../../collection/Return-Field/matter.py).

| Measurement | Rows | Leading comparison |
|---|---:|---|
| [BESIII, Table II](https://arxiv.org/pdf/2112.11728#page=7) | All 3 at $2.2<\sqrt{s}<3.0$ GeV | $R_3$ |
| [KEDR, Table 13](https://arxiv.org/pdf/1610.02827#page=8) | All 8 in the same window | $R_3$ |
| [CLEO, Table VII](https://arxiv.org/pdf/0706.2813#page=15) | All 7 from 6.964 to 10.538 GeV | $R_4$ |

This is a retrospective sensitivity exercise. Give each central value a box of half-width equal to the **sum** of its quoted absolute statistical and systematic components. For the pion, take square roots of the two width limits after dividing by $7.75$ eV. These are descriptive boxes, with no probability interpretation. The detector analyses use corrections and theoretical assumptions. We use their published estimates and do not reanalyze events or estimate a covariance matrix.

Let every leading value $z$ in $`\{|A|,R_3,R_4\}`$ have an additional independent fractional discrepancy bounded in magnitude by a common $\rho$. A row fits if its box intersects $[(1-\rho)z,(1+\rho)z]$. In a given set of rows it is necessary and sufficient that
$$
 (1+\rho)z\ge L,\qquad (1-\rho)z\le H
$$
where $L$ is the largest lower edge and $H$ the smallest upper edge. The rows may receive different corrections in this exercise.

| Quantity | $L$ | $H$ |
|---|---:|---:|
| Normalized pion amplitude | 0.993203 | 1.013394 |
| Three-flavour ratio | 2.241 | 2.290 |
| Four-flavour ratio | 3.487 | 3.608 |

**Result.** The minimum common tolerance for any copy count is approximately **11.7431%**, attained by three copies and a positive $A$. The usual charges $u=2/3,d=-1/3$ with $N=3$ first fit at **12.05%**. The first rival count, four, enters at **14.8829%**. Thus there is an interval in which only three copies with positive $A$ fit. Many charges still fit. No exact fractional charge has been extracted.

The percentages are thresholds of the stated decision rule. They are **not** percent errors estimated for QCD, significance levels, or probabilities of the models. Radiative, threshold, quark-mass and resonance corrections are energy dependent. The framework has not bounded them. Doubling the experimental half-widths already allows $N=4,A=1$ at $\rho=0.13$, where the original boxes single out $N=3$. Dropping charge repetition entirely lets two copies give the same leading three numbers as the conventional assignment. Take $u=3/4,d=-1/4$, with squared strange and charm charges $3/8$ and $2/3$. This example also gives up the conventional charge difference in that second pair. It tests the hidden input in the counting argument.

## 5. Why the thresholds are sharp

The printed statements are rounded. The [replay](../../collection/Return-Field/matter.txt) uses rational comparisons inside the bisections. Write $g_- = 7.645/7.75,\ g_+=7.959/7.75$. For $\rho\le0.15$ the pion box forces
$$
 0.8< \frac{\sqrt{g_-}}{1+\rho}\le |A|\le
             \frac{\sqrt{g_+}}{1-\rho}<1.2 .
$$
With five or more copies even the largest downward correction gives $(1-\rho)N>3.608$. One or two undershoot the required $3.487$ even at $|A|=1.2$ and the maximum upward correction. With three or four copies, $A<0$ gives $R_3\ge 2.81$, too high even allowing 15% downward. This disposes of every other positive integer and sign in the range of interest.

For $N=3$, $R_3=2+(A-1)^2/4$. The point farthest from one in the allowed positive interval is the upper endpoint $b=\sqrt{g_+}/(1-\rho)$. Indeed the midpoint exceeds one at zero tolerance and increases with tolerance. The first possible fit is therefore bounded below by the unique crossing
$$
 (1+\rho)(2+(b-1)^2/4)=2.241.
$$
At that crossing $`1.148<b<1.149`$ and all the other inequalities hold. The script bounds the root between 0.1174308721 and 0.1174308722 by isolating and squaring the positive root.

For $N=4$, $R_3$ decreases and $R_4$ increases on the allowed positive range. The larger of the required fractional reductions $1-H_3/R_3$ and $1-H_4/R_4$ is minimized where $R_3/R_4=2.290/3.608$. The solution is $A\simeq0.977477$. It satisfies the amplitude and the other row constraints at the resulting tolerance, between 0.1488287866 and 0.1488287867. This proves attainability as well as exclusion below the threshold. Every larger tolerance admits that same witness. No search cut on the integer count is used.

## 6. What this asks of a fundamental account

The ordinary trace kinetic cost and a physical anomalous response have distinct content. The first leaves the common charge invisible to the gauged field's motion. The second can make that charge measurable. A conditional link to particle physics would have to explain why the latter exists, why its normalization matches the parton counting scale, how the charges repeat, and why this spectrum occurs. It would also have to control the errors in the comparison independently of these data.

The positive result is a way to test such a bridge using real measurements. The negative result is already decisive for the restricted pion identification in §1. This work leaves the broader finite-return principle open.
