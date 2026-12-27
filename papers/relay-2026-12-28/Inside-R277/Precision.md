# How long does a calibration last?

[Guide](README.md) · [Setup and exact theorem](Test.md) · [Finite optimization](Tables.md) · [Replay](feedback.txt)

## 1. From counts to a bound on one use

Use the normalized source, fixed repeatable instrument, coherent access and candidate basis of [the exact test](Test.md). Assume the trial preparation, resets, bypass and interference optics have the stipulated behavior. A confidence interval for a click rate cannot distinguish a bad device from a bad calibration of the test itself.

Let $p\le\bar p$ and let $A$ collect the additional linear readings on $H=F^\dagger F-I$ with $`\|AH\|_2\le\beta`$. Choose enough to make $(\Delta,A)$ injective on Hermitian matrices with $H_{00}=0$. Use Frobenius norms on matrices and the direct-sum Euclidean norm on lists. Write $\sigma$ for its smallest singular value on this real domain. Put

$$
 e_R=\frac{\sqrt{Z\bar p}}{s_{\min}(S)},\qquad
 b_0=4e_R^2/\sigma^2,\qquad
 \delta=\frac{b_0+\sqrt{b_0^2+4b_0+4(\beta/\sigma)^2}}{2}.
$$

For $d=1$ take $\delta=0$ directly. Then the stacked residual $E_{ay}=T_{ay}F-FK_{ay}$ has combined Frobenius norm at most $e_R$, and $`\|H\|_F\le\delta`$.

**Proof.** The observed sum of squares is $`\sum_{ay}\|E_{ay}S\|_F^2`$. Right multiplication by $S^{-1}$ gives the first bound. For a setting stack the matrices $T_{ay}F$ as $X$ and $FK_{ay}$ as $Y$. Both have operator norm at most $`\|F\|`$. Completeness gives $H-\Psi_a(H)=X^\dagger X-Y^\dagger Y$. Expand as $X^\dagger(X-Y)+(X-Y)^\dagger Y$ and sum squared bounds over settings. With $`z=\|H\|_F`$,

$$
 \sigma^2 z^2\le 4e_R^2(1+z)+\beta^2 .
$$

Take the positive root. [Lean](Record.lean) checks the scalar implication. Small singular values of either map can make this bound uninformative. Redundant direct measurements may improve conditioning even if the exact count $h$ is zero.

For $N$ independent trials with no click a one-sided upper confidence limit at error probability $\alpha$ is $1-\alpha^{1/N}$, since the no-click probability is $(1-p)^N$. With additional anchors, allocate error probability to every estimated expectation and sum the allocations. For example a sample mean of $n$ independent readings in an interval of width $w$ has variance at most $w^2/(4n)$, so a radius $w/(2\sqrt{n\alpha_i})$ suffices by Chebyshev. Add each radius to its observed absolute discrepancy and take the Euclidean norm for $\beta$. Fix the candidate, measurements and sample plan before the validation data or use fresh independent data after fitting.

## 2. Any outside reader for a bounded time

Let $L$ be the number of calls, with synchronized idle slots allowed. Define

$$
 a=\sqrt{\max(0,1-\delta)},\quad b=\sqrt{1+\delta},\quad
 c=(a+b)/2,\qquad r=(b-a)/2.
$$

For every common reader the outside trace distance, and hence every resulting total variation distance, is at most

$$
 \min(1,L e_R+r).
$$

After a specified outside success event of ideal probability $p_0>0$, the conditional bound is

$$
 \min\left(1,\frac{L e_R/\sqrt{p_0}+r}{c}\right).
$$

The latter requires actual success probability positive. A sufficient condition is $`L e_R<a\sqrt{p_0}`$, which also follows whenever the displayed untruncated bound is below one.

**Proof.** Purify the reader including its adaptive choices. Write $x,y$ for ideal and actual joint vectors. Tensor identity factors on the reader are implicit. Initially $y=Fx$. A real call changes the norm discrepancy $`\|y-Fx\|`$ by at most $e_R$, since its stack is an isometry and the one-use residual operator norm including control labels and spectators is at most $e_R$. Outside operations commute with $F$. Iteration gives $`\|y-Fx\|\le Le_R`$.

Use $F=J|F|$, extending $J$ to an isometry in an enlarged comparison space if necessary. The singular values of $F$ lie in $[a,b]$, so $`\|F-cJ\|\le r`$. Project $y$ orthogonally away from $Jx$. The component $cJx$ disappears. The remaining norm is the pure-state trace distance and is bounded by $Le_R+r$. Discarding hidden memory cannot increase it. For the selected subnormalized vectors, instead project $cJx_{\rm pass}$ orthogonally away from $y_{\rm pass}$. The upper bound on the projected length is $Le_R+r\sqrt{p_0}$. Divide by $c\sqrt{p_0}$. This explains the loss of assurance for rare records.

## 3. Classical stopping times

Suppose stopped transcripts remain in disjoint classical blocks and never interfere again with live paths. Let $\tau$ count actual calls prescribed by the reader on the ideal process, with finite ideal mean. Include nontermination as an outcome. Then the unconditional transcript distance is at most

```math
 \min(1,b e_R\,\mathbb E_{\rm ideal}\tau+\delta/2).
```

Compare the true state at each tick to the ideal state with $F$ applied on both sides. Earlier discrepancies contract under a common true step. On a live ideal pure vector of squared norm $m$, the two proposed next vectors have norms at most $b\sqrt m$ and discrepancy at most $e_R\sqrt m$. Their half trace-norm difference as unnormalized rank-one operators is at most $b e_R m$ by adding and subtracting a cross term. Sum by convexity. A stopped block has no further cost. The sum of the live ideal masses is the expected number of calls. At the end, tracing out memory in the ideal comparison inserts $F^\dagger F$ instead of identity, with half trace-norm cost at most $\delta/2$ by duality against outside contractions. First truncate with a live flag. Taking increasing truncations retains the true nontermination mass even if the true mean is infinite. The claim concerns halted records and a single nontermination flag. Coherently recombining different stopping times needs the preceding fixed-horizon treatment.

## 4. A qubit can spend the entire error budget

Take a one-dimensional candidate with two controls, turn and read, each giving output zero with amplitude one. Give the actual device a hidden qubit initially at zero. A turn rotates its real plane by $\theta$ and returns mark zero. A read moves the qubit coherently to the outside output and resets memory to zero, with blocks $|0\rangle\langle0|,|0\rangle\langle1|$. Here $Z=10$, $p=4\sin^2(\theta/2)/10$, $e_R=2|\sin(\theta/2)|$ with exact calibration and $\delta=0$.

After $k$ turns and one read the outside trace distance is $|\sin(k\theta)|$, or $\sin^2(k\theta)$ for the unrotated bit test. The ratio to $(k+1)e_R$ approaches one for $k$ large and $k\theta$ small. For $\theta=\pi/(2k)$ the final outputs are opposite even as the diagnostic rate tends to zero. The signs $\pm\theta$ give identical Gram tables through one call. Attenuating only output zero by $\sqrt{p_0}$ on the successful path gives conditional distance

$$
 \frac{|\sin(k\theta)|}{\sqrt{p_0\cos^2(k\theta)+\sin^2(k\theta)}} .
$$

This also attains the inverse square-root dependence for small rotations. If the reader takes a long path only with probability $w$ and never halts after bit one, one can get true nontermination of probability $w$ while the ideal mean is $w(k+1)$.

## 5. An independent-trial lower bound

Compare the same hidden-qubit implementation at zero angle and at $\theta>0$. A diagnostic allowed at most $s$ forward uses on a fresh source has final pure-state angle at most $s\theta$ by the triangle inequality. For identical inputs a call has real overlap at least $\cos\theta$ for small angles, including coherent bypass, turn or read. The two readers then use the same external operations. Assume $s\theta<\pi/2$.

For any measurement, the sum of square roots of paired probabilities is at least the absolute pure-state overlap by Cauchy–Schwarz on its effects. With $N$ fresh trials carrying only classical data between trials, this coefficient is at least $\cos^N(s\theta)$ by conditioning on the common previous transcript, even with adaptive choice of the next diagnostic. Any decision accepting the zero model with certainty when true must therefore also accept the rival with probability at least $\cos^{2N}(s\theta)$, again by Cauchy–Schwarz on accepted outcomes.

To rule out an outside distance of order $\epsilon$ after $L-1$ turns and one read, take $\theta$ of order $\epsilon/(L-1)$. For fixed short $s$, a zero-false-rejection test needs order $(L-1)^2\log(1/\alpha)/(s^2\epsilon^2)$ trials in this family. The pooled diagnostic attains that scaling for $s=1$. There is no such claim for coherent memory shared across trials, a different access model or an unconstrained horizon. See [the replay](feedback.py) and [its counts](feedback.txt).

Related finite-prediction work includes [Huang, Flammia and Preskill](https://arxiv.org/abs/2204.13691) and [Fanizza et al.](https://arxiv.org/abs/2312.07516). The explicit source calibration, accessible branch interference, complete marked updates and conditioning constants matter in applying the present bounds.
