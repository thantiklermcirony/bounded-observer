# From a first possible signal to a reliable test

**R473 · [Two windows](Turns.md) · [Exact arithmetic](counts.py) · [Transcript](counts.txt)**

In the 128-edge example a single trial reaches call 106, chooses one of two windows fairly and retains **only** the binary bright result. The two windows can end at a common site using an extra ordinary advance on the shorter branch. Assume a fresh launch each time and a fixed underlying profile. No trial is thrown away. Call the winding case the null. Declaring zero winding is a positive result.

The ideal bright probability under the null is zero. Under a balanced profile it is at least $a=\sin^2(\pi/64)/2$, with equality attained. Without equipment error, one bright event in 3,824 independent attempts suffices for a test with both errors below 1%. That estimate is sensitive to false bright events.

## A concrete noise budget

Suppose the actual bright probability differs from its ideal value by at most $\delta=0.0001$ per trial. This is an assumed absolute probability bound, including preparation, execution and readout. It is **not measured** here. Thus under the null the probability is at most $p=\delta$. Under the alternative it is at least $b=a-\delta$. Both endpoints are allowed. Accuracy in this problem depends on the gap $a-2\delta$. At $\delta\ge a/2$ the two intervals can overlap, and repeated binary observations alone cannot guarantee success.

For $\delta=0.0001$ the following fixed-length rule is sufficient.

1. Make **10,101** fresh attempts. Count bright outcomes.
2. At five or more declare zero winding. At three or fewer declare a full turn.
3. At exactly four use a separate fair draw from 10,000 labels. Declare zero winding on 3,916 of them.

The false alarm probability is at most 0.00999913 and the missed detection probability at most 0.00999607. A simpler rule at **12,000** attempts uses five or more, without a draw. The respective bounds are 0.007743 and 0.003121. The first rule pays for sample efficiency with a narrow margin against misspecification. For a bench test the second is easier to audit.

Both bounds hold under independent trials. They also hold if the per-trial bounds remain valid conditionally on every earlier retained history. Couple each result to a fresh uniform number compared with its conditional probability. A monotone count rule then has its worst errors at the two independent endpoint models. A bound only on the unconditional average rate under unrestricted drift is insufficient.

## Why 10,100 trials cannot do it

For independent endpoint models, the likelihood ratio for $k$ bright outcomes is $(b/p)^k((1-b)/(1-p))^{n-k}$, strictly increasing in $k$. Among all randomized tests on these binary records with false alarm at most 1%, the highest power comes from assigning the positive decisions to the largest ratios first. Moving any positive decision mass from a smaller ratio to a larger one at fixed null probability proves the claim. Thus one needs only the binomial count and at most one randomized tie. Let $F_c$ and $f_c$ be the binomial distribution function and point probability for rate $c$ at sample size $n$.

At $n=10{,}100$ a tie probability $r=(F_p(4)-0.99)/f_p(4)$ uses the full false-alarm budget. Yet $F_b(4)-r f_b(4)>0.01$, even when the competing rate is increased to make the task slightly easier. Fewer trials can always be padded and ignored. The [integer comparisons](counts.py) use the rational bounds $`0.001203818<a<0.001203819`$, certified by alternating series for arctangent and sine. The easier endpoint gives the impossibility result and the harder one verifies the proposed rule. This proves minimality for this binary record, the stated error model and a fixed maximum number of attempts. A richer detector, retaining the window choice, coherent reuse of the field, or a different cost objective requires a new analysis.

## What the test can establish

A hardware study must first bound the combined error on the actual profiles and control sequence. Include known uniform turns in both directions, a half-turn that returns and a profile with a single sign change inside one tested window. Randomize controls and check records for dependence across launches. Passing a few calibration profiles does not prove a uniform bound. The tested reader's common phase must be held fixed within a trial. A simulation of ideal gates cannot validate that assumption. The proposed experiment tests a specified device. Its success would not establish the observer framework as a law of the universe.
