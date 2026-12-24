# A calibrated record selects the coherent exchange law

[R82](../README.md) · [Combined proof](Synthesis.lean) · [Axioms](Lean-log.txt) · [Exact history sum](check.py) · [Design calculations](results.txt)

## What the observer supplies

Use three ordered rapidity lines with positive gaps $a,b$. Prepare a singlet on 12 or 23 with equal probability and a mixed remaining spin. Choose the collision order independently with equal probability. At each encounter use a fresh [sector-preserving pair channel](../Null/README.md) depending only on the positive rapidity gap $u$. Its exchange probability $p(u)$ for opposite labels gives its magnitude $f(u)=\sqrt{(1-p(u))/p(u)}$. The remaining coordinate $h(u)\in[-1,1]$ controls coherence.

Assume $`0<p(u)<1`$ at every positive gap and a continuous magnitude tending to zero at threshold. Use the odd extension of the magnitude for the proof. This is a convention on unobserved negative arguments. The theorem constrains the positive branch. Give the outer-pair singlet statistic a known gain $G(a,b)>0$ about $1/4$. Direct reading has unit gain. An example of reduced gain is [Meter](../Meter/README.md).

**Claim.** The expected reading equals its [calibrated baseline](../Mirror/README.md) at every positive gap pair if and only if some $c>0$ and one common $`\sigma\in\{-1,1\}`$ give the internal channel

$$
\rho\ \longmapsto\ R(\sigma c u)\rho R(\sigma c u)^\dagger,\qquad
R(t)=\frac{tI-iP}{t-i},\quad p(u)=\frac1{1+c^2u^2}.
$$

In particular this implies full order independence in the chosen class. We did not assume the Yang–Baxter matrix equation. We assumed a particular composition of two-body channels and an exact statistical property of their records. Neither property follows from a finite memory size.

## Why the reverse inference works

Abbreviate $x=f(a),y=f(b),z=f(a+b)$ and $h=h(a),k=h(b),l=h(a+b)$. With $D=(1+x^2)(1+y^2)(1+z^2)$ the expected detector excess is $3G W/(8D)$ where

$$
W=(lz-hx-ky)^2+x^2(1-h^2)+y^2(1-k^2)+z^2(1-l^2)+2z^2xy(1-hk).
$$

The first four terms are the mean square of the signed additive error, split into its squared mean and three independent variances. The last term is the average penalty for opposite signs on adjacent gaps. [Summing all eight histories](check.py) gives the identity exactly. At equal gaps it reduces to [the quarter test](../Null/README.md).

Every term is nonnegative. Vanishing forces all three absolute coherences to be one, the two adjacent signs to agree, and then the outer sign to agree by positivity. The remaining equation is $f(a+b)=f(a)+f(b)$. Letting $a=1$ shows the sign is constant throughout the positive domain. The [continuous classification](../Bridge/README.md) yields $f(u)=u f(1)$. Conversely a common sign and this linear law make every summand zero.

[The Lean theorem detection_iff](Synthesis.lean) proves the entire equivalence **from the real-valued excess formula**, including the continuous functional equation. Its inputs are printed in the file. The identification of this formula with measured spin probabilities relies on the matrix and environment arguments in the companion notes and exact symbolic scripts. The theorem does not formalize the underlying quantum field theory or certify data.

A single setting also gives a local error budget. For example, if the expected excess is at most $\epsilon$ then $1-h^2\le 8D\epsilon/(3G x^2)$, and there are corresponding bounds for $k,l$. An average over untagged settings needs its own weighting analysis.

## How to try to break it

1. Independently calibrate singlet preparation and the analyzer with a known singlet and a maximally mixed pair. At mixed input the target reading is $1/4$. At input singlet the detector target is $1/4+3G/4$. A dead instrument that always gives $1/4$ fails the second control.
2. Freeze pair exchange calibration, spin symmetry checks and timing windows. Check for memory by varying launch spacing and randomizing previous inputs. An undetected memory can invalidate the inference about individual channels.
3. Measure a balanced order and source mixture at equal spacing. Compare a new set of runs at unequal spacing with the jointly tagged baseline. Include failed and unclassified launches in uncertainty bounds. Preserve settings to audit matching.
4. On new trials with source 12, check the original pair's singlet **return** at adjacent exchange $1/2$, outer exchange $1/5$. The target gives $17/20$ and the specified [charge-only rivals](../Rival/README.md) give $13/20$ or $9/20$. Check [the protected transfer](../Packet/README.md) to 23 as a separate control for three-body contamination.
5. Treat a reproducible disagreement outside the error budget as evidence against the joint model. A positive excess excludes exact saturation for that setting. A negative one questions the channel class, calibration, preparation or sampling. A pass on a finite grid cannot establish the universal quantifier.

## A concrete power calculation

Freeze two simple hypotheses at $x=y=3/2,z=3$. One uses full coherence throughout. The other flips independent fair signs, implementing a random swap at each collision. Both predict exchange $4/13$ on adjacent pairs and $1/10$ on the outer pair. Let $\Delta$ be the separation of the two predicted rates. Choose the midpoint as the threshold. For independent binary launches with absolute rate bias at most $e<\Delta/2$, the one-sided bounded-sum inequality gives either error probability at most $\exp[-2n(\Delta/2-e)^2]$. It follows by bounding the centered log moment generating function by $t^2/8$ per trial, since its second derivative is a tilted Bernoulli variance at most $1/4$, then optimizing the exponential tail bound.

| One statistic per independent launch | Coherent | Random swap | Midpoint | Sufficient launches for each error ≤ 1% | With $e=0.005$ |
|---|---:|---:|---:|---:|---:|
| Direct outer pair | 0.25000 | 0.44172 | 0.34586 | 251 | 279 |
| One of the two passive detector pairs | 0.25000 | 0.28787 | 0.26893 | 6,423 | 11,858 |

The two detector pairs can be correlated. Counting them as two independent trials is unsafe. The bounds compare these two fixed ideal hypotheses with the stated bias control. They exclude calibration runs, multiple-testing corrections and any apparatus design. No observations have been collected.

## What persists outside the theorem

A sign shared across an entire run can defeat the independent interpretation. Relaxing the symmetry admits [other unitary matrices](../Rival/README.md). Scalar phases remain completely invisible to the statistic. [Crossing](../Cross/README.md) can fix the scale and sign given a specific multiplet, yet timing still has freedom. The physical problem is to explain why a substrate should realize the supplied channels and attain this bound.
