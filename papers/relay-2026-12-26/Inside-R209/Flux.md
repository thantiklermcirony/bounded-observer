# A twelve-charge test with two missing entries

**Daniel John Murray · The Bounded Observer · R209 · Research comparison**

[Guide](README.md) · [Explore the two unknowns](index.html) · [Input](TableB2.csv) · [Calculation](flux.py) · [Output](flux.txt) · [Lean bounds](Twelve.lean)

## 1 · Why this table?

Athenodorou and Teper report continuum extrapolations from lattice computations in pure $SU(N)$ gauge theory in two spatial dimensions. Flux winding around a periodic direction carries a charge $k$ modulo $N$. A separated pair of long tubes is a variational competitor to the cheapest configuration carrying their sum, if the interaction per unit length can be made negligible. This uses precisely the **addition of costs at separation** in a setting with actual published numbers. The cost here is tension per unit length. It has different dimensions from a particle mass. A center charge of an extended flux tube is also different from a label of a local vacuum operator in [Channels](Channels.md).

The [paper's discussion of stability](https://arxiv.org/pdf/1609.03873#page=10) identifies the lightest channels. [Table B2](https://arxiv.org/pdf/1609.03873#page=28) reports **square roots** of tension ratios. The [input](TableB2.csv) retains the needed entries and their printed errors. Use the columns 2A, 3A and 4 where available. Square the central values to obtain $m_k=\sigma_k/\sigma_f$, set $m_0=0$, $m_1=1$ and $m_{N-k}=m_k$. The zero label uses the option of **no flux**. The table's excited $k=0$ entry would be the wrong cost. The data are numerical estimates of gauge theory, not measurements of particles in our universe.

We test two increasingly restrictive statements.

* **Addition.** $m_{a+b}\le m_a+m_b$ for every pair modulo $N$. The operational premise is the separated competitor described above.
* **Independent increments.** Ask whether these tensions can also be the exact decay rates of a symmetric independent-increment center process per unit area. As in [Memory](Memory.md), the inverse Fourier jump rates $r_z$ must all be nonnegative. This is a model assumption. The related inversion for Poisson-distributed center vortices is due to [Del Debbio and Diakonov](https://arxiv.org/pdf/hep-lat/0205015#page=3). A long-area slope alone cannot establish the assumption or a microscopic vortex interpretation.

## 2 · Controls with complete charge lists

For $N=4,6,8$ all symmetry-independent charges are present. The two sizes reported for 4 are kept separate. To stress the conclusion, vary each printed square root independently by up to three times its reported error **before** squaring. This rectangular sensitivity calculation is not a simultaneous confidence interval. Common uncertainties, correlations and additional systematics could change its interpretation. The tests are linear in the squared entries, so checking all corners controls the full box.

| Dataset | Smallest addition slack | Smallest inferred jump rate |
| --- | ---: | ---: |
| 4, medium | 0.63531 | 0.15883 |
| 4, large | 0.63531 | 0.15883 |
| 6 | 0.35673 | 0.08816 |
| 8 | 0.23429 | 0.05523 |

The slack excludes pairs containing the identity. For $N=8$ all four classes of nonzero charge up to reversal are strictly cheaper than any decomposition into two nontrivial charges. In an additive description by independently available tubes, the [minimum list calculation](Realization.md) would require all four. One species of unbound fundamental flux with no other elementary configuration cannot reproduce this table. This agrees with the authors' analysis of binding.

**Wrong-label control.** Replacing 2A by the higher 2S reading violates $m_2\le2$ in all five rows where 2S is given, even at the lower end of each rectangular range. This is a deliberately wrong input, anticipated from the paper. The test diagnoses confusing an excited state with a minimum.

**Hidden memory control.** At the $N=8$ central values the independent walk exists. A second ergodic model uses two hidden modes as in [Memory §4](Memory.md), with reset rate 0.1 in normalized units. It has exactly the same asymptotic tensions. At unit interval it predicts $C_1(2)-C_1(1)^2=0.0119149$ while the independent walk gives zero. Those numbers compare two effective register models. To turn this into a lattice measurement one would have to define a center-valued observable for successive regions, check its symmetries and subtract or bound boundary effects. Generic Wilson loop expectations with perimeter terms are not automatically these character correlations.

## 3 · The prediction for the two missing charges

Table B2 reports the first four costs but omits charges five and six for $N=12$. Keeping the labels in order and using the inverse cosine transform gives the exact identities

$$
 12 r_3=m_6-2(m_4-m_2),\qquad
 6(r_3+r_6)=m_5-2m_4+m_3+1.
$$

Thus independent increments require

$$
 \boxed{m_6\ge 2(m_4-m_2),\qquad m_5\ge 2m_4-m_3-1.}
$$

The first bound doubles the elementary lower bound $m_6\ge m_4-m_2$ from separated configurations. [Twelve.lean](Twelve.lean) checks the linear identities after the trigonometric coefficients have been evaluated, their consequences, and conservative decimal bounds using rational arithmetic over the reals.

| Normalized tension | Addition only, central inputs | Both requirements, central inputs | Both, three-error box |
| --- | ---: | ---: | ---: |
| $m_5$ | 2.02238–4.02238 | 2.51030–4.02238 | 2.37357–4.07687 |
| $m_6$ | 1.16570–4.87906 | 2.33141–4.83252 | 2.19228–4.94911 |

The table gives rounded coordinate projections, not a rectangle of jointly feasible pairs. The script optimizes every unknown separately using all linear inequalities, with primal feasibility, dual signs, stationarity and objective agreement checked to numerical tolerance. At $N=16$ adding the jump conditions makes **no change** in these single-coordinate ranges. That negative result is retained.

With central inputs $m_5=2.45,\ m_6=2.00$ is an explicit counterexample to treating the two tests as equivalent. It leaves addition slack at least 0.1433 but requires a negative third jump rate. It is a hypothetical completion.

**Proposed decision rule.** In the same theory and continuum limit, estimate ground tensions for the fully antisymmetric five- and six-charge sectors while checking for lower competitors. Use ratios to the fundamental tension. Compare estimates jointly with the two inequalities, preferably updating the first four inputs and their covariance in the same run. If their quoted three-error box is retained as a hard premise, an upper bound below **2.37356** for $m_5$ or **2.19227** for $m_6$ rejects the independent-increment model. Passing both does not verify the model. The two missing values have not been measured here. The test discriminates additional dynamics and cannot reject the entire Bounded Observer programme.
