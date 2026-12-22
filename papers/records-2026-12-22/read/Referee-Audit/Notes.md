[All studies](../../ORDER.md) · [Original source](../../collection/Referee-Audit/Notes.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which note should a future reader receive?

**21 December 2026 · [D] Extension of [SelfMap §4 and §8](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/clock-control-2026-12-20/SelfMap.md)**

[Audit](README.md) · [Exhaustive calculation](../../collection/Referee-Audit/examples.py) · [Output](../../collection/Referee-Audit/example-results.txt)

## What the original proposal did not claim

For 20 steps and a 15% shared reversal risk, the best calibration comes after five readings in the stated cumulative payoff model. Replaying every step gives 87.4, 87.5 and 87.45 points above guessing for checking after four, five and six readings. Skipping gives 73.5. At a six-step horizon the best choice is to skip. This is an optimum. The source does not assert that people cluster at five. Predicting the exact entry asks people to resolve a **0.05-point** advantage over six. A matched Bayesian optimum cannot be outperformed in its own expected reward problem. A test of behaviour needs a separate hypothesis.

## Replace two endpoints with a moving boundary

The original note asks a writer facing two paths to send one binary sign. A stranger reading it may face the other way. Write the directions as signs $X,R$ for the correct path and a visible rock in the writer's frame. They are independent and fair. The reader wants $XF$, sees $RFD$, and receives $M=E f(X,R)$. Here $F$ reverses the frame, $D$ misreads the rock and $E$ corrupts the sign. The error signs may be correlated with one another but are independent of $(X,R)$. The codebook is fixed before the trial.

Put $U=\mathbb E[EF]$, $V=\mathbb E[ED]$. For any deterministic encoder $f$ put $u=\mathbb E[X f]$ and $v=\mathbb E[XR f]$. For a mark $m$ and rock report $y$, expand the two sign indicators. The unnormalized signed advantage is

```math
 \mathbb E[XF\,1_{\{M=m,RFD=y\}}]=\tfrac14 m(Uu+yVv).
```

Summing absolute values over the four reports and using $|a+b|+|a-b|=2\max(|a|,|b|)$ gives optimal accuracy

```math
 \tfrac12\{1+\max(|Uu|,|Vv|)\}.
```

The best possible accuracy is therefore $(1+\max(|U|,|V|))/2$. A literal sign $X$ attains the first alternative and the relational sign $XR$ the second. If one magnitude is strictly larger its code is the unique deterministic optimum up to renaming the signs. At a positive tie both codes work. Randomizing over tables cannot improve the optimum.

With independent error rates $e,p,d$ for copying, reversal and rock reading, respectively, all below one half, this reduces to

$$
 1-e-(1-2e)\min(p,d).
$$

Thus **switch from literal to relational when reversal risk exceeds landmark error**. The switch is independent of copying noise as long as it is independent and below 50%. With 10% copying error and a 5% landmark error the scores tie at 86% when reversal risk is 5%. At 2% risk literal wins with 88.4%. At 8% risk relational wins with 86% versus 83.6%. The original 90% versus 86% and 50% versus 86% endpoints follow as special cases.

The numerical audit enumerated all 16 writer and 16 reader tables in each of 330 settings. It also tested a counterexample. Make copying and reversal always happen together, each with probability 10%. Keep rock error independent at 5%. The literal code becomes perfect. Just knowing the three marginal error rates is insufficient.

## A more informative behavioural test

The original hypothesis is a directional difference in writer choices between two conditions. Retain this as its own test. The following is a new proposed test, neither registered nor conducted.

* **Training** uses a shared convention and practice with the two encodings at extreme reversal risks. Give equal-cost examples and verify comprehension. Freeze instructions, randomization, participant exclusions and scoring in advance.
* **Hold out** pairs of risks bracketing several different landmark error rates. Match the joint distribution of copying errors to the stated independent design. Use previously unseen objects and labels. Choose one fixed codebook per block before the path is revealed.
* **Measure** the fraction of writers choosing the relation against $p-d$, separately from correct decoding. Compare the location of the switch as $d$ changes. A constant preference, a fixed reversal threshold and an expected-reward choice model are distinct rivals. The last predicts the same optimum as the framework.
* **Pre-specify** a behavioural model such as logistic choice with a participant intercept and common sensitivity to the expected accuracy difference $(1-2e)(p-d)$. Fit on practice conditions only. Judge predictive log loss on held-out participants and settings. Report a participant-level interval on differences. Do not count repeated trials or identically prompted runs as independent people.
* **Loss condition** for a directional claim is a confidence interval wholly on the wrong side. For a claimed predictive advantage choose a meaningful minimum improvement before collecting data. A confidence interval spanning zero is inconclusive about the sign. A significant failure to track the moving switch challenges the behavioural hypothesis, while the arithmetic optimum is unaffected.

A conventional decision theorist obtains this same result. Its value is a sharp boundary, a counterexample at unchanged marginal error rates and a test that separates learning the mechanism from memorizing one answer.
