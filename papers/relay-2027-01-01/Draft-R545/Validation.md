# A forecast an observer could check before the next count

**Daniel John Murray · Bounded Observer R545 · Prospective validation**

[Exact interval](Interval.md) · [Comparison model](Paths.md) · [Calculation](validate.py) · [Replay](validate.txt)

An exact table of comparisons may cost too much to estimate. It is also easy to fit ordinary noise. Here is a way of checking a proposed bound on fresh trials without trying to infer the exact rank of any matrix. No trial in the validation phase needs the count being predicted.

## 1. Three comparisons using only a two-path control

Let $a_j=SU^j\psi$ and $b_j=U^jS\psi$ with the same operations and fixed source as in [Paths](Paths.md), using a mathematical purification for mixed states. Take positive counts $M,j$ with $j\le M$. To predict the order failure at count $M+j$, randomly choose one of the following three pairs with equal probabilities.

| Pair of paths | What it checks |
|---|---|
| $a_M,a_0$ | Does the first path return to its start? |
| $a_j,b_j$ | How far apart are the two paths after $j$ steps? |
| $b_M,b_0$ | Does the other path return to its start? |

Use a fresh source. Interfere the two paths at equal phase, and record the negative outcome. Denote its **average** probability over the three choices by $q$. Then

```math
 p_{M+j}\le
 \begin{cases}
 q(3-4q)^2,&0\le q\le1/4,\\
 1,&q>1/4.
 \end{cases}
```

No dimension ceiling, stationary state, spectrum or trusted duration is required. The controls must implement the same operations, with stable relative phases including the padding of unequal paths. The first comparison can drop the common final $S$. All three tests can be chosen after source preparation.

**Proof.** Consider the path of four unit vectors $a_{M+j},a_j,b_j,b_{M+j}$ on the real unit sphere. The endpoint links have exactly the first and third tested lengths since a common shift of indices in one family preserves comparisons. Let twice $\theta_i$, $0\le\theta_i\le\pi/2$, be the three spherical distances. The negative probabilities are $\sin^2\theta_i$. Half the angular distance between the first and last vectors is at most the sum of the $\theta_i$, by the spherical triangle inequality.

If $\sum_i\sin^2\theta_i<3/4$, every pair of angles sums to less than $\pi/2$. Otherwise the two probabilities alone sum to at least one. Replacing two angles by their mean cannot increase the sum of probabilities, since
$$
 \sin^2 x+\sin^2 y-2\sin^2((x+y)/2)=\cos(x+y)(1-\cos(x-y)).
$$
Averaging the largest and smallest repeatedly preserves the total angle and contracts the range by at least a factor two. Thus $\sin^2((\sum_i\theta_i)/3)\le q$. It follows that the endpoint half-angle is at most $3\arcsin\sqrt q\le\pi/2$. The triple-angle identity proves the inequality. At $q=1/4$ it is automatic.

**Sharpness across schedules.** For $M=2j$, take a planar rotation by $\theta/j$ with $0\le\theta\le\pi/6$, a reflection about the starting vector as probe, and a pure starting vector on the reflection axis. The two families rotate by opposite angles. All three tested probabilities equal $\sin^2\theta$ and the future probability equals $\sin^2(3\theta)$. Thus the formula cannot be improved uniformly over all permitted schedules. The bound need not be optimal at any one other schedule.

**What is being tested?** A failure of the earlier order comparison is not needed for the new test to raise a warning. An internal timer can pass that comparison and still have poor return to its starting state. The two additional comparisons expose that possibility. A high $q$ does not itself predict a high future failure rate.

## 2. A direct check of a fitted prediction

A more costly coherent control can validate **any** proposed coefficients $c,d$ for the next count, including those from the [interval calculation](Interval.md). For either sign the three terms of $D_\sigma(c,d)$ are lengths of real linear combinations $v_i=\sum_l w_{il}\phi_l$ of paths of length at most $M$ in repetitions. Combine repeated labels within each row and discard zero weights. Define $L_i=\sum_l |w_{il}|$ and $L=\sum_i L_i$.

Prepare a control with amplitudes $\sqrt{|w_{il}|/L_i}$, execute the branches with their prescribed signs, undo the initial control preparation and count a return of the control to its starting state. The unnormalized target amplitude on this outcome is $v_i/L_i$, so its probability is $`\|v_i\|^2/L_i^2`$. The same formula holds on a purification. For implementation context see [Childs and Wiebe on linear combinations of unitaries](https://arxiv.org/abs/1202.5822). All other route information has to be erased coherently.

Sample row $i$ with probability $L_i/L$ and let $Q$ be the measured probability of that outcome. Cauchy–Schwarz gives

```math
 D_\sigma(c,d)^2\le L\sum_i\|v_i\|^2/L_i=L^2Q .
```

Thus $p_{M+1}\le L^2Q/4$ for the positive sign and $p_{M+1}\ge1-L^2Q/4$ for the negative sign. Spending a separate validation budget for each sign and splitting the error probability permits a two-sided interval. A large coefficient sum can make this test useless. Selecting coefficients for the estimated accuracy **and** the size of $L$ before validation is allowed. Testing many fits on the same validation data and reporting only the best one invalidates the advertised confidence.

## 3. A frozen decision and a held-out challenge

For the first protocol take $M=20,j=10$. The largest earlier count is 20. The target count is 30. For any null $p_{30}\ge a$ in $[0,1]$, the ideal negative probability obeys
$$
 q\ge q_0=\sin^2((\arcsin\sqrt a)/3).
$$
The actual conditional probability on each fresh trial must therefore be at least $q_0-b$ if an independent calibration bounds downward error in the whole trial by $b$. If $q_0\le b$ the test loses this exclusion. With $a=1/4$, $q_0=\sin^2(\pi/18)$. Freeze $b=0.002$ as a **hypothetical** allowance. On 200 validation trials, at most one negative outcome gives the binomial lower-tail guarantee of 2.248 percent or less in the [transcript](validate.txt). The allowance includes any readout, alignment, source and padding effects. It is not an empirical estimate. The chance of passing the threshold can be poor when model errors are appreciable.

A stronger prospective check reserves 200 more trials at the actual target count 30. If the validation exclusion passes but at least 66 of those fresh trials fail, flag inconsistency. Under any fixed ideal model either $p_{30}\ge1/4$ or $p_{30}<1/4$. In the first case the validation tail controls the chance of a false flag. In the second case the target upper tail at $1/4+b$ controls it, requiring the corresponding upward error allowance. The held-out upper tail is below 0.817 percent. Taking the larger of the two bounds gives at most 2.248 percent for the false flag. Fresh independent trials suffice. The same tail dominance follows from conditional probability floors or ceilings by comparison with independent uniforms. Do not revise the counts, threshold, handling of missing trials or tested schedule after examining validation data.

The second stage is a challenge of the shared model, not part of the advance prediction. A failed challenge could signal a drifting operation, a hidden timing channel, broken calibration or another violated assumption. The protocol is a finite quantum consistency test. Neither a pass nor a failure on its own discriminates the full programme from quantum mechanics. No laboratory data are reported here.
