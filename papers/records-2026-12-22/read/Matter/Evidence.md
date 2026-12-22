[All studies](../../ORDER.md) · [Original source](../../collection/Matter/Evidence.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which alternatives does the laboratory distinguish?

[Overview](README.md) · [Theory](Selection.md) · [Inputs and calculation](../../collection/Matter/tests.py) · [Results](../../collection/Matter/tests.txt)

The comparisons below use published summaries. They use the same physics that informed the proposed assumptions. They are retrospective consistency checks, with no independent discovery or refit of collider events.

## 1. Counting channels is different from identifying a force

The [earlier W-decay test](../Return-Field/Weak.md) used the [CMS value](https://arxiv.org/pdf/2201.07861#page=21) $b=0.6732\pm0.0002_{\rm stat}\pm0.0023_{\rm syst}$ for the hadronic branching fraction under lepton universality. With three light lepton channels and two accessible rows of quark mixing of total squared weight two, $3b/[2(1-b)]$ measures the number of colours times a relative correction. Its value is 3.090. If the correction lies between 0.8 and 1.2, a box three times the sum of the quoted errors admits only three colours. This sensitivity exercise assumes the channel assignment and the extraction remain valid. It does not distinguish groups having the same dimension of the particle representation.

**The internal ordering of the interactions matters.** In a simple gauge theory let $C_F$ be the quadratic Casimir on the particle representation, $C_A$ that on the force carriers, and $T_F$ the trace index per flavour. Write $x=C_A/C_F$, $y=T_F/C_F$. Taking the trace of the summed generator squares gives
$$
 d_F C_F=d_A T_F,\qquad d_A=d_F/y.
$$
For a three-dimensional matter representation a central value of $y=0.37$ points to about 8.1 generators. This is a noisy inverse estimate. Rounding it to eight would discard its uncertainty.

For $SU(n)$ in the defining representation, projection onto traceless matrices gives $\sum_a T^a_{ij}T^a_{kl}=(\delta_{il}\delta_{jk}-\delta_{ij}\delta_{kl}/n)/2$. Contraction gives $C_F=(n^2-1)/(2n)$. The double commutator on a traceless matrix gives $C_A=n$. For the vector representation of $SO(3)$ the particle representation is the adjoint, so $C_F=C_A=T_F$. With five active Dirac flavours the leading running coefficient divided by $C_F$ is $(11x-20y)/3$.

| Model for the interacting sector | $x$ | $y$ | Running coefficient divided by $C_F$ |
|---|---:|---:|---:|
| Three colours, $SU(3)$ fundamental | 2.250 | 0.375 | +5.750 |
| Two colours, $SU(2)$ fundamental | 2.667 | 0.667 | +5.333 |
| Three colours, $SO(3)$ vector | 1 | 1 | −3 |
| OPAL joint central estimate | 2.25 | 0.37 | — |

[OPAL Table 2](https://arxiv.org/pdf/hep-ex/0101044#page=12) gives statistical errors 0.08 and 0.04, correlation 0.90. [Table 7](https://arxiv.org/pdf/hep-ex/0101044#page=17) gives systematic errors 0.136 and 0.060, correlation 0.38. Adding the two covariance matrices yields standard deviations 0.158 and 0.072 and correlation 0.526. The central point is close to the three-colour prediction. The alternative real triplet also gives the opposite sign of running for this matter content. Its inclusion here is a comparison outside the proposed unitary class.

[The arithmetic](../../collection/Matter/tests.txt) reports quadratic distances to the published central point. No significance is assigned to distant extrapolations. The fit uses specific hadronization, perturbative templates, scale settings and active flavours. A change in light field content could change the extraction itself. For conventions and running see [OPAL eqs. 12–13](https://arxiv.org/pdf/hep-ex/0101044#page=20) and [PDG, QCD review](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf#page=2).

## 2. How many repeated families?

The theorem uses an excess repeated at least three times. **Three is an input lower bound.** It propagates the excess into all the other chiral weights. It does not explain why the repetition began at three. The upper bound of five comes from the weak interaction, independent of a hypothesis that mixing is maximal. The [earlier maximal quark-mixing assignment](Matter.md) remains rejected.

A [reanalysis of the LEP luminosity](https://arxiv.org/abs/1912.02067) gave an effective light-neutrino number $2.9963\pm0.0074$. Under the assumption of one light active neutrino with the usual coupling per family and no other invisible widths, this selects three. A heavy fourth neutrino need not contribute to the width.

**A complementary test survives that loophole in the sequential model.** Assume one ordinary Higgs doublet, two additional heavy Dirac quarks per additional family, their masses proportional to the same vacuum value $v$, and no compensating coloured loops. Each heavy quark has $\partial\log m_q/\partial\log v=1$. In the heavy-mass approximation relative to a top-dominated amplitude, $\kappa_g\simeq1+2(g-3)$ and tree-level $\kappa_Z=1$. See [Aparici et al., p. 6](https://arxiv.org/pdf/1104.4068#page=6) on the corresponding factors of nine and twenty-five in rates and [Anastasiou et al.](https://arxiv.org/abs/1003.4677) on corrections. Use the coupling ratio $\lambda_{Zg}=\kappa_Z/\kappa_g$ so that an overall change in the unobserved Higgs width cannot by itself absorb the discrepancy.

| Heavy sequential interpretation | Approximate $\lambda_{Zg}$ |
|---|---:|
| Three families | 1 |
| Four families | 0.333 |
| Five families | 0.200 |
| [CMS Table 12](https://arxiv.org/pdf/2602.18611#page=52) | $`1.10^{+0.09}_{-0.08}`$ |
| [ATLAS Table 12](https://arxiv.org/pdf/1909.02845#page=45) | $`1.12^{+0.15}_{-0.13}`$ |

The measured ratios favor the ordinary three-family case by a wide margin under the stated assumptions. Even the illustrative lower comparison $1.10-3(0.08)=0.86$ would require multiplying the four-family prediction by 2.58. This is a sensitivity comparison using published intervals, without a joint likelihood. A dedicated [earlier four-family fit](https://arxiv.org/pdf/1209.1101#page=5) made its own choices about mixing and perturbative validity. Extra scalar fields, nonperturbative Yukawa couplings, light thresholds, vectorlike masses or cancelling loops change the calculation.

None of these measurements directly tests whether the unobserved charge directions are exchangeable before their separation. They check consequences of assigning observed fields to this representation. The [alternative charge assignment](History.md) demonstrates how the mathematical conclusion can fail outside that hypothesis.
