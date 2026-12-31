# When must both readers know what happened?

**Daniel John Murray · Bounded Observer R527 · Research draft**  
[One-reader calculation](both.py) · [Expected results](both.txt) · [Joint information](necessity.py) · [Formal coverage](Kernels.md)

There is a finite quantum task in which maximum performance forces **each reader separately** to possess an exact classical record of the source decision. A near-maximal score bounds the error of each reader's best reconstruction using just their own classical information. The proof uses the achieved score. It does not require a certificate that the readers optimized their controls.

## 1. What the experiment assumes

A preparation bit $F$ has probability $\mu$ of one. Conditional on zero, emit $|00\rangle$. Conditional on one, emit $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$. Each reader receives one qubit. Write $W_A,W_B$ for all usable classical information before the questions, including controller state, schedules, clocks, history, labels and classical randomness. These finite variables may be correlated with each other and with $F$. Given $F$, the quantum pair is exactly the indicated pure state, independent of the records. Exclude additional shared quantum resources and any preparation-dependent quantum side channel. Allow arbitrary local binary measurements, independent private apparatus ancillas and local randomization.

Use the six-edge chained Bell test. The three observables on each side return signs. Sum the correlations of successive vertices in $A_0,B_0,A_1,B_1,A_2,B_2,A_0$, reversing the final sign. Call the population sum $Y$. Choose one edge uniformly and independently of all earlier variables per fresh preparation. Each reader sees only their own input. They cannot communicate until committed. No discarded rounds. A win requires the specified parity. Its probability is $1/2+Y/12$.

| Classical information for a fair source | Best possible sum | Win rate |
|---|---:|---:|
| Neither reader has information, even jointly | 4.265421 | 85.5452% |
| One knows the bit, the other has no information about it | 4.488739 | 87.4062% |
| Each knows the bit | 4.598076 | 88.3173% |

The devices can use different controls in different rows. An independent record with the correct marginal distribution gives the first row when no other channel leaks the decision. A label alone without the quantum pair cannot exceed the classical sum of four.

## 2. Both and neither

For a known product preparation the maximum is four. For a known Bell pair it is $3\sqrt3$ by the triangle calculation below. Define

$$
J(p)=4+(3\sqrt3-4)p .
$$

If both know the bit, $J(\mu)$ is attained. This is an upper bound even with imperfect classical information. If the pair of records is independent of $F$, average over the pooled state $(1-\mu)|00\rangle\langle00|+\mu|\Phi^+\rangle\langle\Phi^+|$. Its two leading correlation strengths are $1,\mu$. By the [published mixed-state formula, appendix A](https://advanced.onlinelibrary.wiley.com/doi/10.1002/adpr.202500105) the exact optimum is

$$
s(\mu)=2(2-r)\sqrt{(1+r)/(1-r)},\qquad
r=\frac{\mu^2}{1+\sqrt{1-\mu^2+\mu^4}} .
$$

The following one-reader proof needs neither the longer-chain theorem in R526 nor this formula for $s$.

## 3. One informed reader

Fix Bob's classical information and let $p$ be his posterior probability of a Bell preparation. Grant Alice all the records including the true preparation. Bob still has only one set of three binary measurements for both preparations. Each effect can be chosen extreme because the objective for any fixed Alice strategy is affine in each effect. A nonprojective eigenvalue could be perturbed either way. Thus we can work with projections.

If any setting returns a constant, cut the cycle there, moving the sign reversal to the end by local relabelling. The marginal mismatch probabilities along the path sum to at least one because the endpoints are opposite constants. The score cannot exceed four. Otherwise Bob has three spin directions. After flipping the middle direction and absorbing signs on Alice's side, her three settings are paired with differences of consecutive Bob vectors around a triangle of unit vectors.

On the Bell preparation the largest sum is the perimeter. Indeed its correlation matrix acts by an orthogonal reflection, so Alice can align each direction with the image of the corresponding difference. On the product preparation it is the sum of absolute differences of the three $Z$ coordinates, or twice their range. If $d$ is the longest side, the latter is at most $2d$.

The two remaining sides sum to at most $2\sqrt{2+2\sqrt{1-d^2/4}}$. To see it, their squared lengths add to four minus four times the dot product of the third unit vector with the midpoint of the longest side. The midpoint has norm $\sqrt{1-d^2/4}$. Apply Cauchy–Schwarz to the sum of lengths. Both bounds are attained together by placing the longest chord parallel to $Z$ and choosing the third direction opposite its midpoint. For a diameter choose a perpendicular third vertex.

Set $d=2\sin\theta$, $u=\sin(\theta/2)$, $0\le\theta\le\pi/2$. The optimal weighted sum is

```math
G(p)=\max_\theta [2(2-p)\sin\theta+4p\cos(\theta/2)]
=4\sqrt{1-u^2}\,[(2-p)u+p]
```

at $(2-p)(1-2u^2)=pu$. The positive root is $2(2-p)/(p+\sqrt{p^2+8(2-p)^2})$. It lies in $[1/2,1/\sqrt2]$, so the designated chord is indeed at least as long as both other sides. The objective increases then decreases, allowing an endpoint maximum at zero Bell weight. [Both.factor](Both.lean) gives a second proof by factoring the squared objective gap.

This establishes $G(1/2)=4.4887394194$. It is achievable if Alice has the preparation and Bob has no preparation information. The roles are interchangeable by reflecting the test and moving the seam sign.

## 4. The cost of being wrong about the past

For $i=A,B$ let $e_i$ be the minimum probability of misclassifying $F$ from $W_i$ alone before receiving an input. Define

$$
\Delta=J(\mu)-Y,\qquad \gamma=2[J(1/2)-G(1/2)]=0.2186735839\ldots
$$

**Theorem.** For each reader separately,

$$
e_i\le\min(\mu,1-\mu,\Delta/\gamma).
$$

The function $G$ is convex as a maximum of affine functions of $p$. Hence $J-G$ is concave, nonnegative and zero at both ends. The two line segments joining its endpoints to its middle give the lower bound $\gamma\min(p,1-p)$. Average the conditional upper bound $G(p)$ over one reader's records, using $\mathbb E p=\mu$. The mean of $\min(p,1-p)$ is exactly that reader's error. Equivalently the bound follows from averaging the deficits of a single strategy on product and Bell trials, as in [Both.necessary](Both.lean).

The bound is sharp for each reader individually. For any $0\le e\le\min(\mu,1-\mu)$ give that reader one ambiguous label of mass $2e$ and posterior $1/2$, plus two revealing labels of masses $\mu-e$ and $1-\mu-e$. Give the other reader the label and $F$. Attain $G(1/2)$ on the ambiguous branch and the preparation optima elsewhere. This gives error $e$ and deficit $\gamma e$. Simultaneous sharpness for two noisy readers does not follow.

Let $h_2$ denote binary entropy in bits. Concavity gives $H(F|W_i)\le h_2(e_i)$ by averaging the conditional binary entropies. Each record therefore contains at least $h_2(\mu)-h_2(e_{\max})$ bits of mutual information with the preparation, where $e_{\max}$ is the displayed bound. For a fair source, $Y=4.59$ forces error at most 3.70% and at least 0.7719 bits per reader. At $\Delta=0$ both records determine $F$ almost surely. Their encodings may be unrelated. For a constant preparation this statement is vacuous.

## 5. A second bound for the joint record

Now condition on $W=(W_A,W_B)$ with posterior $p$ and allow both readers all its information. Their six-edge score cannot exceed $s(p)$. The conditional state has a physically copied $Z$ label. If the actual endpoint always reads this label, [the auxiliary-system argument](Extra.md) also gives the same ceiling with arbitrary additional entanglement independent of the preparation conditional on $W$. To apply it, purify the pooled state with the preparation tag outside. The two conditional outside vectors have overlap $p/2$, hence outside advantage $\sqrt{1-p^2}$. A separate resource independent of this ensemble cannot change that advantage. This extension concerns the joint-record bound only.

The derivative of $s$ with respect to $p$ is $2(1+r)\sqrt{r(2-r)}$, and

$$
2\le s''(p)=\frac{2(1+2r-2r^2)(1-r^2)^{3/2}}{1-r+r^2}\le4 .
$$

For the lower inequality use $(1-r^2)^{3/2}\ge1-3r^2/2$ and $1+2r-2r^2\ge1+r$. For the upper use $1+2r-2r^2\le3/2$ and $1-r+r^2\ge3/4$. Apply Jensen to the concave function $s(p)-2p^2$. This gives $Y-s(\mu)\le2\mathrm{Var}(p)$. Binary relative entropy in natural units is at least $2(p-\mu)^2$ by its second derivative $1/[p(1-p)]\ge4$ and its zero and zero derivative at $\mu$. Consequently

$$
I(F;W)\ge\max(0,Y-s(\mu))/\ln 2\quad\text{bits}.
$$

Also $s(p)-p^2$ is convex, so $J(p)-s(p)\ge p(1-p)$. Thus the optimal classification error from both records together is at most $2\Delta$. This can be combined with the entropy argument above. [Calculations](necessity.txt) cover both bounds. Information in two records together need not be present in either alone.

## 6. Experimental reading

**Primary proposed test.** Precommit to 20,295 fresh fair preparations, independent uniform edges and fixed response definitions. Retain every response with missing signs assigned by an advance rule. Reject the hypothesis that at least one reader has no preparation information from their classical record at **17,849 or more wins**. The exact upper-tail probability under the one-informed limit is at most 0.009990. Under independent ideal full-record performance the power is 0.95003. This rule needs the stated source and access contract. More generally a conditional win ceiling on every attempt suffices for size by coupling to independent coins. Pooling records across drifting regimes without that contract does not justify the bound.

The [joint-record calculation](necessity.txt) gives a different prospective option for testing an information budget. The [randomized replacement design](Exchange.md) can check for record use under weaker assumptions. These are distinct tests. Register one primary claim or allocate a simultaneous error budget before testing more than one. No experiment in this paper has been run.

**Sensitivity.** If the conditional state including all accessible systems is within trace distance $\epsilon$ of the stipulated state at each preparation and label, a given success probability can change by at most $\epsilon$. Use the conservative deficit $J(\mu)-Y+12\epsilon$ in the individual bound and add $\epsilon$ to the null win ceiling before computing a new rejection threshold. The ideal separation in win rate is only about 0.00911. A bound on the trace distance of the emitted qubits alone cannot exclude side channels. Preparation verification itself has error and requires separate controls.

**Why this matters.** The law here is about necessity for a specified performance. It does not force the material form of memory, awareness, or the emergence of life. A large score can instead expose a broken premise. For example a separate shared Bell pair lets both readers ignore the source and attain $3\sqrt3$ without any knowledge of its history. The [two-sided comparison](Flags.md) gives another way to see the danger of confusing an achieved score with a capacity.
