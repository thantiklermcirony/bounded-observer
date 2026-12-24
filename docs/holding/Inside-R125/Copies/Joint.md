[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Copies/Joint.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When quantum mechanics forces observers to make some mistakes together

**Daniel John Murray · Bounded Observer R125 · 25 December 2026 · Ongoing research**

[Overview](../README.md) · [One question](README.md) · [Axis selection](../Selection/README.md) · [Lean steps](../../../../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean) · [Matrix replay](../../../../papers/records-2026-12-25/Inside-R125/Copies/joint.py)

## 1. A laboratory distinction

One qubit goes into a fixed device. One group of 16 readers answers the $X$ question and a separate group of 16 answers the $Z$ question. On each trial the source prepares one of the four signed eigenstates with equal probabilities. Score the appropriate group. Nothing in the source reveals its choice except the qubit itself. The two groups may have shared randomness or entangled hardware. The writing operation cannot change according to the source setting.

Suppose individual sign accuracy, averaged over both groups, signs and members, is **75%**. Then the average chance that **two different members of the scored group are both wrong is at least $`7/60=11.6667\ldots\%`$**. Independent identical 75% readers would give $`1/16=6.25\%`$. We derive the exact lower boundary and an apparatus attaining it. The difference is a prediction about **two-record statistics** from a single qubit and a specified choice of measurement access.

With one question alone, independent errors are perfectly possible. Even the [always-correct majority with four-wise independence](README.md) is possible. Requiring a second incompatible question in the same physical experiment changes the answer.

## 2. From a channel to two numbers measurable on each word

Let the two groups have $n$ readers each. Each of their answers is $\pm1$. Write $S,T$ for the respective signed sums. The distinct registers can be read jointly. Pull the joint measurement back through the channel to the input. An effect for outcome $w$ has the form
$$
 G_w=\pi_w(I+u_w X+v_w Z+y_wY),\quad
 \sum_w\pi_w=1,\quad u_w^2+v_w^2\le1 .
$$
The weighted Bloch vector averages to zero. Positivity supplies the disk constraint. After averaging the two preparation signs the input is $I/2$ for either question. Thus both ensembles average to this same distribution $\pi$. In the $X$ tests, the posterior sign bias for the entire word is $u_w$, and in the $Z$ tests it is $v_w$.

Let $d=2p-1\ge0$ be the overall individual contrast. For $n\ge2$ let $c$ be the mean product of two distinct answers from the relevant group, with an ordered random pair and equal group weights. Multiplication by the prepared sign cancels in this product. Let $b$ be the probability both are wrong. With expectations over $\pi$,
$$
 2nd=\mathbb E(Su+Tv),\qquad
 \mathbb E(S^2+T^2)=2n[1+(n-1)c],\qquad b=(1-2d+c)/4.
$$
These relations require no common individual accuracy. Put $R=\sqrt{S^2+T^2}$. Cauchy–Schwarz twice gives
$$
 2nd\le\mathbb ER\le\sqrt{\mathbb ER^2},
 \qquad \boxed{2nd^2\le1+(n-1)c.} \tag{1}
$$
In particular $c-d^2\ge(nd^2-1)/(n-1)$. For identically calibrated readers with equal reliability on both signs this excess is the average conditional covariance of their signed correctness scores. Under heterogeneous calibration the directly measured bound on $b$ remains valid. A pooled excess alone need not imply statistical dependence at every fixed setting.

At $n=16,d=1/2$, (1) gives $c\ge7/15$ and $b\ge7/60$. If every within-group pair has product errors at the same accuracy, $c=d^2$, so $d\le1/\sqrt{n+1}$. The exact integer constraint below is even stronger.

## 3. The sharp boundary including integer effects

Let the allowed radii be the distinct values

```math
 \mathcal R=\{\sqrt{s^2+t^2}:s,t\in\{-n,-n+2,\ldots,n\}\}.
```

Let $M=2n[1+(n-1)c]$ and let $a,b'$ be consecutive allowed radii bracketing $\sqrt M$. If $\sqrt M$ is itself allowed, use its own value as the bound. Otherwise the sharp condition is
$$
 \boxed{2nd\le\frac{M+ab'}{a+b'}.} \tag{2}
$$
Indeed $(R-a)(R-b')\ge0$ always, giving (2). Values of $M$ outside the allowed range are impossible. For $n=1$ the only radius is $\sqrt2$, so $d\le1/\sqrt2$ and the pair statistic drops out.

**Construction.** Mix two signed-count orbits at the bracketing radii with probabilities making $\mathbb ER^2=M$. Uniformly randomize swapping the two counts and the two signs independently. This specifies $\pi$. At every nonzero radius use $(u,v)=(S,T)/R$ and $y=0$. At radius zero use zero vector. The effects are positive and sum to identity by symmetry. The achieved contrast is $\mathbb ER/(2n)$. Shorten all Bloch vectors by the same factor to attain any smaller nonnegative contrast. Finally distribute each prescribed count uniformly over words within its group. This is a legitimate measurement followed by classical copying, or an isometry with Kraus amplitudes $\sqrt{G_w}$ and mutually orthogonal outcome labels. It uses one common device. The symmetry makes the individual accuracy and pair product the same for both input signs, both groups and every member or pair. When $c=d^2$, the two binary means and their product determine the full pair law, proving exact pairwise independence in that case.

At $n=16,d=1/2$ the radius 16 is available. An especially simple optimal apparatus measures either $X$ or $Z$ with a fair internal coin. Give its eigenvalue to every reader in the corresponding group and a uniformly random balanced word to the other group. On a scored trial half the time everyone is correct and half the time exactly eight are correct. The both-wrong probability is $\tfrac12\binom82/\binom{16}2=7/60$. A qubit plus ordinary classical postprocessing suffices.

For three readers per axis at 75% with pairwise independent errors we would require $M=9$, between 2 and 10 in squared radius. The greatest possible $2nd$ at that $M$ is $(\sqrt2+7\sqrt{10})/8<3$, so even **three per group** fail despite equality in (1). Two per group can pass. The [replay](../../../../papers/records-2026-12-25/Inside-R125/Copies/joint.txt) gives the maximum common reliability under pairwise independence for a range of group sizes. Bisection is valid because adding independent extra sign flips to every reader preserves pairwise independence and reduces the contrast continuously to zero.

## 4. More than pairwise tests

One can test the entire symmetric finite problem without enumerating quantum channels. For each pair of counts $s,t$, use three real variables $w_{st},a_{st},b_{st}$ for the weight and its two weighted Bloch components. Impose
$$
 \sum w_{st}=1,\qquad \sum a_{st}=\sum b_{st}=0,\qquad
 \sqrt{a_{st}^2+b_{st}^2}\le w_{st}.
$$
To demand independence through order $k$ for a group, for each sign $j=\pm1$ require the first $k$ moments of $(n+js)/2$ under $w_{st}+ja_{st}$ to equal those of a binomial with reliability $p$. Do the same for $(n+jt)/2$ under $w_{st}+jb_{st}$. These are linear equations. They give a finite second-order cone feasibility problem, necessary by grouping the effects and sufficient by constructing the effects and uniformly permuting each word. The formulation covers different group sizes, reliabilities and audit orders with the appropriate counts. Thus further questions of this type have a finite decision criterion.

**If one group gets a guaranteed majority, the other group must be blind to the complementary question.** A perfect binary postprocessing in the first group makes its two coarse effects the two rank-one input projections. Every positive joint effect inside either projection is supported on that same one-dimensional subspace. Consequently its probabilities are identical for the two complementary input states. No statistic of the second group distinguishes their signs.

A quantitative version uses the two full word distributions $P_\pm$ for the first group under $X$. The best possible $Z$ contrast at a separate receiver is at most
$$
 \sum_w\sqrt{P_+(w)P_-(w)} .
$$
For each refined outcome positivity bounds its $Z$ coefficient by the geometric mean of its two diagonal entries in the $X$ basis. Sum and use Cauchy–Schwarz when forgetting the refinement. Conversely take the two diagonal entries for each word and split the effect into two equal diagonals with opposite real off-diagonals of magnitude half the geometric mean. This attains the bound with one additional binary record. For $k$ independent symmetric readers of accuracy $p$ the overlap is $(2\sqrt{p(1-p)})^k$. This holds for the specified marginal regardless of what further readers see.

## 5. A coincidence that can be stated exactly

The [one-question count theorem](Threshold.md) changes branch at a test fraction $2(1-p)$. There the guaranteed correct fraction tends to $d^2$. That fraction equals one half at the same $d=1/\sqrt2$ that limits two complementary single answers. Equivalently, at that point the sign contrast $d$ equals the complementary contrast allowed by one symmetric answer, $\sqrt{1-d^2}$. In the [selection theorem](../Selection/README.md) this is the boundary above which every redundantly readable score can be met by copying one sharp bit.

These are exact relations between dimensionless bounds. The one-question theorem is classical and needs no Bloch sphere. The joint question theorem relies essentially on that sphere. Equal constants alone cannot turn the classical theorem into a derivation of quantum mechanics.

## 6. An operational test

Randomize axis and input sign independently on fresh trials. Select an ordered pair of distinct readers uniformly from the scored group. Record the individual correctness, joint failure, and all discarded or unreadable outcomes with a fixed scoring rule. A valid bound on the actual contrast and an upper confidence limit for joint failure can be tested against (1) or (2). Independence between different pairs in the same shot cannot be assumed. If the true preparation differs from the ideal by trace distance at most $\eta$ on every setting, the change in each event probability is at most $\eta$. For a conservative test use a lower bound on contrast reduced by $2\eta$ and an upper bound on joint failure enlarged by $\eta$, checking monotonicity in the range of interest. In general minimize the joint-failure bound over the entire admissible contrast interval.

For example, (1) gives $b\ge [1-2d+(2nd^2-1)/(n-1)]/4$, increasing for $d\ge(n-1)/(2n)$. Under ideal calibration a reproducible violation challenges at least one of the qubit, compatible-readout, fixed-channel or preparation assumptions. A second copy of the input or a leaked axis label changes the task. A pass is consistent with ordinary quantum mechanics. See [Busch and Heinosaari](https://arxiv.org/abs/0706.1415) for approximate joint measurement of two qubit observables and [this related work on cloning and simultaneous spin readings](https://arxiv.org/abs/quant-ph/0601098).

[Python](../../../../papers/records-2026-12-25/Inside-R125/Copies/joint.py) · [Numerical checks](../../../../papers/records-2026-12-25/Inside-R125/Copies/joint.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R125/Copies/Joint-log.txt)
