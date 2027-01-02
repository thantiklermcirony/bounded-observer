# Is the instrument answering this question or the previous one?

**R579 · A scheduling obstruction and a test for the immediate response**  
[Recorded-data reader](fresh.py) · [Calculations](fresh.txt) · [Lean lemmas](Fresh.lean) · [Compiler output](Fresh-log.txt) · [Paired protocol](Paired.md)

The question determines which experiment is valid. A paired comparison measures a difference between responses **as acquired together**. To ask what the current setting changes given the same past, the observer must still have a choice at the moment of assignment. Here is a counterexample where a fair coin for the order of each pair fails completely.

## 1. An exact ambiguity, even with perfect records

Use two settings, vacuum V and precursor P. Each pair starts with a positive response no matter which setting is used. Consider two laws for the second response.

| Law | When the second response is positive |
|---|---|
| Immediate | The second setting is V |
| Delayed | The first setting was P |

In the delayed law, the current setting has zero effect at every history. In the immediate law, switching the current setting changes the second response deterministically. The experiment chooses VP or PV in each pair. On VP both laws give (+,−). On PV both give (+,+). The entire ordered records coincide, even if the observer chooses the order adaptively. No statistic of those records can separate these laws. More repetitions of this design cannot help.

The two laws **differ exactly on VV and PP**. A single scheduled repeat distinguishes these two particular noiseless laws. With independent fair choices for each setting, the probability of seeing no repeat within any of $n$ designated two-attempt blocks is $2^{-n}$. This conclusion concerns this pair of deterministic laws only. The [Boolean proof](Fresh.lean) checks the exact switch condition and its extension to finite lists.

**How convincing can the wrong interpretation look?** Pick the two orders with independent fair coins. Under either law a VP pair earns 1.5 and PV earns 1 in the [half-stake comparison](Paired.md). Twelve VP pairs suffice to exceed 100. Within 32 pairs the exact probability is

$$
 2^{-32}\sum_{k=12}^{32}\binom{32}{k}
 =4058348603/4294967296=0.9449079174\ldots .
$$

That is the chance of detecting a genuine *scheduled* difference in this example. It would be a misinterpretation to call it an effect of the current question. The paired conditional null is false. Its 1% bound remains intact.

## 2. Change the assignment and the question together

Before every attempt, given the entire prior history, independently choose V or P with equal probability. No reordering, selective retries or anticipatory access to the schedule. Let $p,q$ be the respective conditional probabilities of the positive raw sign for the two possible current settings. They may depend on the past. Test the null $p\le q$ at **every** history. A causal reading also needs consistency between assignment and execution and well-defined potential responses. Randomization alone cannot prove that the apparatus implements a prescribed quantum observable.

Choose fixed planning values $1>P>Q>0$ before looking, and set

$$
 a=(P-Q)/(P+Q),\qquad b=(P-Q)/(2-P-Q).
$$

Multiply the current score, initially one, by the appropriate factor.

| Assignment | Positive | Negative | Missing sign |
|---|---:|---:|---:|
| V | $1+a$ | $1-b$ | $1-b$ |
| P | $1-a$ | $1+b$ | $1-a$ |

For complete observations the conditional mean factor is exactly $1+(a+b)(p-q)/2\le1$ under the null. Each missing observation gets the smaller possible factor. When signs exist but can be erased arbitrarily, this rule cannot improve a path's score. Even if a failed attempt has no underlying sign, the same calculation tests the observable null

$$
 \Pr(+\text{ observed}\mid V,\text{past})\ \le\
 1-\Pr(-\text{ observed}\mid P,\text{past}).
$$

The right side counts every missing P as positive, the left treats every missing V as negative. This inequality is equivalent to existence of a completion of the missing signs satisfying $p\le q$, since these assignments minimize $p$ and maximize $q$. A known setting and a record of every attempt are essential. If settings or entire attempts vanish from the audit log, abstain. The [one-step lemmas](Fresh.lean) and [finite crossing account](PairCounts.lean) cover the arithmetic. Conditioning and passage to arbitrary horizons are the [written argument](Paired.md). The probability of ever crossing 100 is at most 1% for one prespecified comparison under its null. Failure to cross is inconclusive.

**Why these numbers?** In the complete ideal model let $L$ be the joint law with conditional sign probabilities $P,Q$, and $L_0$ the law with common probability $(P+Q)/2$. Both use fair assignment. Every factor above equals $L/L_0$ on its cell. Any other nonnegative one-step factor $F$ valid for the whole null must have $\mathbb E_{L_0} F\le1$. Jensen gives

$$
 \mathbb E_L\log(F/(L/L_0))\le\log\mathbb E_{L_0}F\le0.
$$

This maximizes expected log growth for that alternative, given the allocation and full observations. It need not minimize expected time or remain optimal for other alternatives. With the [planning values](BellCost.md), log growth is 0.016093211 nats per attempt. Summing the expected increments through the first crossing truncated at any horizon, the stopped log is at most $\log(100)+\log(1+b)$. Hence the **uncapped** expected crossing time is at most 309.514 individual attempts in the independent ideal model. Constant, arm- and sign-independent loss changes log growth to $(1-r)g+r\log((1-a)(1-b))/2$, positive up to about 4.519% loss here. The type-I guarantee requires no such loss rate. This timing calculation gives no power guarantee at a fixed cap.

## 3. Reproduce and try to disprove it

[Generate or verify both streams](assign.py) · [First stream](ibm_heron_fresh.json) · [First result](ibm_heron_fresh_result.json) · [Second stream](quantinuum_fresh.json) · [Second result](quantinuum_fresh_result.json) · [Replay log](assign.txt)

~~~text
python -B fresh.py
python -B fresh.py ibm_heron_fresh.json
python -B assign.py
~~~

The reader accepts one ordered file of up to 4,096 attempts. It uses rational factors and compares exact integers. Set bits to JSON null for a known attempt with no sign. The raw sign layout is the [8-bit Bell convention](Paired.md). The supplied simulation schedules use fixed pseudorandom seeds for reproducibility. Stateless Aer streams were generated by arm and interleaved according to the schedule. This is **only** a simulator check. It cannot validate the chronology required on equipment with memory. A live test would need a logged setting decision on each attempt before execution and a valid source of random assignment. The declarations in a file do not authenticate that process.

The 1,024-attempt examples first crossed at 178 and 122. Each is a separate demonstration. Combining tests or searching schedules requires an explicit error budget. The [test script](fresh.py) also checks 3,696 conditional distributions with erasures, known carry-over, malformed records and complete losses. An independently useful negative control is to feed in a system whose response depends only on the preceding setting, then compare forced switches, repeats and fresh assignments.

For context, sequential assignment and time-dependent effects have a literature in [time-series experiments](https://arxiv.org/abs/1706.07840), and time-uniform inference by betting is established in [Waudby-Smith and Ramdas](https://arxiv.org/abs/2010.09686). The contribution here is a specific indistinguishable pair of laws, its exact cost for this proposed comparison, and an executable alternative for the immediate question. No general priority claim is made.
