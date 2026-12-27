# The short test and the four-preparation test

[Guide](README.md) · [Interactive calculations](index.html) · [Source](Motion.md) · [Checks](Checks.md)

These tests answer different experimental questions. Both use three preparation modes and two output doublets as described in [Records](Records.md). Retain a start counter independent of the detector. Calibrate the detector before validation, including its classification of losses, and select measurement settings independently after the source has fixed its output. A rejected model could indicate bad controls. It does not identify the true Hamiltonian.

## 1 · If one-particle outcomes can be identified

Send the **second path alone**. Whenever one particle lies in each doublet, choose $XX,YY,-ZZ$ uniformly at random on the two local qubits. Count a positive product as correct, otherwise wrong. Also distinguish events with just one particle on A and B combined. The fourth category includes every other start, including those without detections.

| Category | Score | Evidence factor | Ideal source probability |
|---|---:|---:|---:|
| Correct AB | 2 | 4/3 | 1/2 |
| Wrong AB | −1 | 1/3 | 0 |
| One particle | 1 | 1 | 1/4 |
| Everything else | 0 | 2/3 | 1/4 |

For every Gaussian rival the expected score is at most one. Let $r$ be the AB probability, $f$ the unconditional wrong AB probability and $o$ the one-particle probability. The population inequality is

$$
 2r-3f+o\le1.
$$

**Proof.** The random wrong operator on AB is $2(I-|\Psi^+\rangle\langle\Psi^+|)/3$ where $\Psi^+=(01+10)/\sqrt2$. For one refined pure branch let $a,b,c,d$ be the four AB amplitudes, $u,v$ the AA and BB amplitudes, $w,z$ empty and full. Then the contribution to $2r-3f$ is $|b+c|^2$. Gaussianity gives $bc=ad+wz-uv$. The triangle inequality and $2|ij|\le |i|^2+|j|^2$ bound $|b+c|^2$ by the full squared norm of that branch before any upper selection. Sum over branches and add the separately recorded odd mass, using the unit budget. The proof requires that success on AB not selectively conceal wrong outcomes. A missing whole start cannot be removed from the denominator.

[Lean](Record.lean) proves **bell_direct** and **branch_score** on finite complex amplitudes, taking the detector identity and total budget as hypotheses. The odd category can also be a different certified disjoint outcome outside the even branches. Counting censored upper events as odd would break the budget.

**What changes.** In the explicit source $r=1/2$, $f=0$, $o=1/4$, independent of marker overlap. Thus its score is $5/4$. Uniformly replacing a fraction $1-\eta$ of ideal starts by unclassified events distinct from a measured vacuum gives $5\eta/4$. This test distinguishes the source above 80% retention. Below or at that value it is inconclusive. [The matching construction](Instrument.md) shows that the threshold is sharp for the enlarged data when the marker triangle also permits imitation. With the odd category hidden the original test still applies. The two tests are complementary.

### A stopping rule with a 5% error guarantee

Start with evidence one and multiply by the table factor after each trial. Reject when evidence reaches 20. For counts $g,f_c,o_c,h$ in table order the current product is

$$
 E=(4/3)^g(1/3)^{f_c}(2/3)^h .
$$

Each factor is one plus one third of the score excess over one. Provided the rival and measurement assumptions hold conditional on each history, its conditional mean is at most one. The product is a nonnegative supermartingale. Stop at the first crossing or any fixed horizon, whichever comes first. Its expected value is still at most one by iterated conditional expectations. Thus the chance of a crossing by that horizon is at most $1/20$. Letting the horizon increase proves the anytime guarantee. [Related sequential testing methods](https://arxiv.org/abs/2204.05680)

A predictable bet $0\le b\le1/2$ can instead multiply by $1+b(\mathrm{score}-1)$. The fixed $b=1/3$ targets the ideal source. For the feasible one-input Gaussian boundary law $(3/8,0,1/4,3/8)$ the factors on its support are precisely the likelihood ratios of the ideal source. Realize this boundary with an AB Bell amplitude of mass $3/8$, empty and full masses $3/16$ each with the product phase chosen for the Gaussian identity, plus $1/4$ odd. This also proves optimal expected log growth under the ideal distribution among single-step factors valid for all these rivals, by applying Jensen to the factor divided by the likelihood ratio on the support. The useful distinction here is between an impossible population table and how rapidly a chosen test can detect it.

For independent uniform erasure with retention $\eta$ and no wrong signs, the expected log increment at fixed bet $b$ is
$$
 (\eta/2)\log(1+b)+(1-3\eta/4)\log(1-b).
$$
The table bet has positive growth only above about 90.518% retention. If retention is known in advance and above 80%, maximizing this concave expression gives $b=(5\eta-4)/(4-\eta)$. Its growth is strictly positive throughout that interval. At 90% retention and 400 starts the calculated crossing probability rises from 55.4% to 77.0%. For unknown retention a prespecified weighted average of products for different bets, with nonnegative weights totalling one, remains valid. Taking their maximum after viewing the data would require a multiplicity correction.

If an external calibration bounds the conditional probability of any score corruption by $\epsilon$ per trial, the expected score could rise by at most $3\epsilon$. For the table bet divide each factor by $1+\epsilon$. For general $b$ divide by $1+3b\epsilon$. A small average over all trials does not justify a per-history bound. Keep a separate error budget for calibration and for any additional tests run on the same claim.

### How long could this take?

[Dynamic programming](watch.py) propagates the probability of each still-active pair of correct and other counts under the specified independent, zero-sign-error model. A one-particle event leaves both counts unchanged. Probability disappears at first crossing. These are **calculated detection probabilities**, using floating-point arithmetic. No experiment has run.

| Starts | Ideal | 95% retained | 90% retained | One Gaussian boundary example |
|---:|---:|---:|---:|---:|
| 72 | 63.6% | 39.6% | 20.1% | 2.8% |
| 150 | 91.1% | 67.8% | 36.3% | 4.1% |
| 200 | 96.1% | 77.0% | 42.5% | 4.2% |
| 400 | 99.8% | 92.2% | 55.4% | 4.4% |

At the synthetic tally $(36,0,18,18)$ evidence is 21.29. Reclassifying one other event as a wrong AB gives 10.64. The current product alone does not say whether an earlier crossing occurred. For the tabulated mild losses, independent erasure replaces trials by the other category. This example does not authorize ignoring sign-dependent inefficiency.

## 2 · If the missing category cannot be resolved

Now use all four preparations. First send each basis input. On AB test the first and third against 00 and 11 by occupation. Test the second as above. Count AA errors on all three. Next send the coherent sum $(1,1,1)/\sqrt3$. On AB test the product ray

$$
 q_\theta=(1,e^{i\theta},e^{-i\theta},1)^T/2,\qquad
 \theta=\pm\pi/3
$$

with a fresh fair sign. The arms use opposite local phases. This choice assigns equal amplitude to all three columns because $2\cos\theta=1$. Let $P$ be the unconditional probability of passing this fourth setting. In the calibrated marker family

$$
 48P=3+2\Re(G_{12}+G_{13}+G_{23}).
$$

For a rival with ideal basis rays, every refined branch has at most two active coefficients. Its squared sum is bounded by twice the sum of their squares. At the prescribed absolute rates this gives $P\le1/8$. Equal real overlaps give $P=(1+2v)/16$, so the local measurement reaches exactly the $v=1/2$ boundary. At a lower common efficiency scale both sides consistently using the basis probabilities.

For general complex overlaps, the single score can miss a difference. Measuring all local Pauli pairs on the same fourth input reconstructs the unnormalized AB matrix. The [triangle test](Records.md) then applies under the ideal basis hypotheses. The [calculation](gram.py) verifies reconstruction with complex phases. A reliable finite-sample decision needs error bounds.

**Noisy setting.** The opening proof in [robust.py](robust.py) gives two explicit error allowances and a fixed-horizon decision rule. It bounds the effects of wrong AB rays and AA leakage separately. At arbitrary common attenuation the amplitude allowance scales as the square root of wrong AB mass plus the fourth root of AA mass. Near saturation of the second input a stronger constraint on the unseen BB column improves the AA exponent to a half at exact saturation. The script constructs perturbations testing these powers. Thirteen one-sided binomial bounds and a union bound cover all inputs under fixed, independent sampling. Do not apply the sequential threshold from part 1 to this statistic.

[The synthetic validation](robust.txt) rejects at $v=0.90$ with one million starts per preparation, two wrong and one AA event per basis arm and a stipulated event-amplitude error bound 0.0005. It remains inconclusive at $v=0.50$ with the same settings. This more demanding experiment tests whether **one operation explains several coherent preparations** when the short test's extra count is unavailable.
