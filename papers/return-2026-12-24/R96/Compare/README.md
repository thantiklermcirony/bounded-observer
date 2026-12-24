# An internal count and an external mass measurement

[Map](../README.md) · [Internal apparatus](../Exchange/README.md) · [External reconstruction](../Lines/README.md) · [Lean](Compare.lean) · [Log](Lean-log.txt) · [Replay](check.py) · [Results](results.txt)

**Compatibility theorem.** Suppose the finite exchange apparatus and the radiating clock are the same system. The four internal click probabilities measured at independent exponential stopping times and the four external mass fractions of the designated transitions satisfy

$$
\boxed{
\frac{(p_G-p_A)(p_B-p_{AB})}{(p_G-p_B)(p_A-p_{AB})}
=\left[\frac{(1/\rho_A^- -1)(1/\rho_A^+ -1)}
{(1/\rho_B^- -1)(1/\rho_B^+ -1)}\right]^2 .}
$$

The two experiments have no shared unit of time or energy in this formula. They do need the **same preparations, dynamics and physical identification of the levels**. The equality can be tested without choosing either proposed mechanism in advance.

## 1 · Why they agree

Use the [mediator model](../Exchange/README.md). Denote its four transition strengths by $x,x-a,x-b,x-a-b$ with $a>b>0$. For example, the real four-mode construction gives $a=24,b=16$ and the complex three-mode construction gives $a=108,b=24$. The rectangle of strengths is essential.

For any fractional linear function $f(t)=(At+B)/(Ct+D)$ with nonzero determinant and finite values, each difference is

$$
f(t)-f(u)=\frac{(AD-BC)(t-u)}{(Ct+D)(Cu+D)} .
$$

Multiplying the four differences as on the left cancels every denominator and determinant. The rectangle gives $(a/b)^2$. The exponential time average, a common coupling and a common affine detector response with nonzero gain give exactly such an $f$. Only the ensemble click probabilities enter. Single realizations cannot supply them.

On the other side, $`M_s^\pm=M_*+(\Delta\pm\Omega_s)/2`$ and $\Omega_s^2=\Delta^2+4g^2\xi_s$. The final mass is $M_G^->0$. The [two external products](../Lines/README.md) are $g^2a/(M_G^-)^2$ and $g^2b/(M_G^-)^2$. This proves the equality. The [formal composition](Compare.lean) uses the independently proved product identity in [Lines](../Lines/Lines.lean).

## 2 · What this tests

| Question | Criterion in the model |
|---|---|
| Are the four exterior masses even compatible with the proposed level assignment? | The smallest and largest inferred gaps must add to the same amount as the middle two. |
| Are the two readouts compatible? | The boxed equality must hold, independently of the value of $a/b$. |
| Which of the two reference implementations fits? | The common statistic is $9/4$ or $81/4$, respectively. |
| Did the register actually implement equal strengths? | Use the extra [degeneracy control](../Exchange/README.md). A ratio alone leaves multiple mechanisms. |

For noisy data the safer statistic is the difference after cross multiplication. Check first that the two denominators are resolved away from zero. A nearly flat detector can make both products small and hide an error. The [calculation](results.txt) varies the coupling, detuning and stopping rate across 96 parameter settings. It also changes the stopping rule and the fourth strength separately. Both changes can spoil the comparison. A fixed pulse can come close numerically while violating the exact identity.

There is a wider ambiguity. Any device whose four input values form the same rectangle and whose readout is fractional linear will pass the internal test. The ratio could be reproduced by a classical table of probabilities. Likewise the mass products follow from a pair of symmetric splittings. Observing agreement would constrain the proposed identification. To prefer the specific model one would also need preparation and selection tests, a measured dependence on settings, competing models, and evidence for the mediating interaction. The external comparison assumes rest-energy coupling and available transitions. Its algebra is independent of whether the mass inference uses gravitational memory or another calibrated form of spectroscopy.

## 3 · An experimental priority

A realistic near-term mathematical test is to construct the two finite quantum channels in a controlled simulator, preselect four states and a fifth strength control, then vary a single readout rate without refitting the ratios. A stronger physical experiment would need an identified material system and independent probes of both dressed branches. Neither has been supplied here. A discrepancy could reject the combined model under verified conditions. It would not by itself refute the premise that observers have finite records.
