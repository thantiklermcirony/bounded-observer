# Three ways to challenge the result

**R518 · Prospective protocol · [Exact calculations](trials.py) · [Output](trials.txt)**

Choose the primary endpoint before collecting data. The alternatives below use different measurements and null hypotheses. Trying several and reporting only the smallest probability would invalidate the quoted error rates. No trials have been run on a physical apparatus.

## 1. The mirror and reference comparison

Calibrate the three frames, the four derived combinations and the control from [Mirror](Mirror.md). Select one of the twelve combinations of part, axis and sign uniformly and independently. Submit the corresponding mixed record to the same operation without a separate setting label or side channel. Compare its output with an independently prepared opposite probe. Record both signs of the comparator across the sample, including every unsuccessful attempt under a predeclared loss rule.

Under the model the probability of plus is at least $13/24$. A perfect one-sided reflection would give $1/2$. That is a benchmark for a forbidden alternative.

| Readout | Rejection rule | Maximum null rejection | Miss probability at benchmark |
|---|---|---:|---:|
| One comparison sign on each trial | At most 833 plus out of 1,600 | 4.8152% | 4.6952% |
| Direct calibrated wrong-sign detector instead | No errors in 17 trials | 4.5074% | 0% |

For the second route choose the part, axis and sign exactly as above. Directly read the corresponding labeled sign of the output. A wrong sign has mean probability at least $1/6$ by [the detector relation](Mirror.md). The relation to the comparator needs its own calibration. The 17-trial test is powerful only against an almost perfect forbidden operation. A single error means no rejection by that rule.

These binomial upper bounds on false rejection remain valid when the conditional success probability given the full past satisfies the null bound at every trial. One may use an independent uniform number per trial to couple each Bernoulli outcome to a threshold trial at the null boundary. The stated miss probabilities require the benchmark law. Rejecting would challenge the combination of source calibration, sampling, admissible joint comparisons and the action of the gate. These tests do not discriminate the framework from ordinary quantum channels that also obey the bound.

**If the neutral control changes**, use the lower probability $(1+\beta/3)/2$ in place of $13/24$, with a justified lower bound on $\beta$. If the four extra combinations can each be replaced by a physical record to within error $\epsilon$ in the *resulting paired mean after the actual operation*, then $Q\ge-\epsilon$ in the identity of [Mirror](Mirror.md). With exact product frames the plus threshold falls by at most $\epsilon/12$. An input-only distance estimate is insufficient to license this correction. A finite-sample claim must reserve error probability for any fitted controls.

## 2. A test for a changing apparatus

The pooled rival in [Four](Four.md) and the fixed model have identical single observations of all eleven settings. Compare inputs 0 and 1 twice on independent preparations under a common configuration. Keep the indicator that the two signs agree. Repeat across fresh configurations. Under the specified classical rival the conditional agreement probability is $9/16$, versus $65/128$ for the stipulated fixed table.

At most **536 agreements in 1,000 trials** rejects that rival at a false rejection probability of at most 4.8930%. Under independent fixed-table repetitions the miss probability is 3.4739%. This addresses one rival. Another changing model may require a different repeated setting.

For any fixed target $a$ and conditional mean $g$ of a sign statistic, use fresh independent within-context repetitions $S,S'$. Then $\mathbb E[(S-a)(S'-a)]=\mathbb E[(g-a)^2]$. The third-order statistic requires six fresh leaves for this version. For a nonzero tolerance $d$, the probability of a context outside the interval of radius $d$ is at most $\mathbb E[(g-a)^2]/d^2$. Add the bounds for individual settings to control the fraction of bad contexts under a common sampling law. Upper confidence bounds on these expectations are required before using the result with data.

## 3. Cost of certifying the four-source intervals

Here is one conservative fixed-context design for Section 6 of [Four](Four.md), assuming independent samples and the exact comparison laws. Allocate $0.05/18$ per tail, four one-sided self checks plus seven two-sided estimates. For a self test require all plus on 5,884 trials. If the true mean were below 0.998 this event would have probability at most $0.999^{5884}$. For a bounded sign mean use the one-sided Hoeffding bound $\exp(-nd^2/2)$. Take 470,889 trials for each pair with half-width 0.005 and 117,723 for the sign product with half-width 0.010. Accept a sufficient interval certificate only if all intervals lie inside the stated ranges, intersecting with known model bounds first.

This conservative plan costs **2,966,593 trials**. The familywise risk of a false certificate is bounded by 5%. Power depends strongly on actual device quality. A failed certificate is inconclusive. More efficient methods could use variance information or an explicitly justified noise model. The contrast with 17 direct trials shows why a quick challenge to one implication cannot establish an entire reconstruction.
