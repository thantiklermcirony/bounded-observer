# How a finite observer can check the finer clock

**R523 · A prospective four-level experiment**  
[Check the constants and examples](readout.py) · [Transcript](readout.txt)

Three fine steps may make exactly one coarse step **and still take an extra turn**. Can we check the size of a step using only repeated calls, stored carriers and discrete tests? The clock can act on the whole four-level device including the partner.

## A finite guarantee

Take the known coarse unitary $A$ of R522, with two eigenvalues of multiplicity two at angular separation $2\pi/3$. Choose its phase so they are $e^{\pm i\pi/3}$. Let $N=3^J$, $J\ge1$, and let $T=\exp((\log A)/N)$ use the principal logarithm. The target $T$ specifies the shortest subdivision. The reader never needs a physical copy of $T$.

Assume repeatable calls to one fixed, otherwise unknown four-level unitary $G$, a coarse button $A$, storage, discrete event counting and the joint measurement below. There is **no commutation premise** on $G$ and $A$. Write $`d_P(U,V)=\min_{|z|=1}\|U-zV\|_{\rm op}`$. For $0<\delta\le1/20$ the test has two guarantees.

| Actual device | Probability of acceptance |
|---|---:|
| $d_P(G,T)\le\delta/(400N)$ | At least 95% |
| $d_P(G,T)>5\delta/N$ | At most 5% |

Inside the gap there is no guarantee. At fixed confidence the worst-case number of fine calls has order **$N/\delta$**, necessary even with arbitrary additional processing independent of the device. A button compiled from $L$ elementary operations costs $L$ per call. The procedure gives no duration in seconds.

## One bit both observers can read

Prepare the unique totally antisymmetric state $|\Omega\rangle$ on four distinct four-level slots. Apply a word $W$ to one slot, store the other three, then test membership in that same line. The single-slot reduced state is $I/4$, so rejection has probability

```math
q(W)=1-|\mathrm{tr}\, W|^2/16
=\tfrac14\sum_{a<b}\sin^2((\theta_a-\theta_b)/2)
```

for eigenangles $\theta_a$. Preparing $I/4$ independently on four slots and projecting onto the line succeeds with probability $1/256$. A joint projection and fresh mixed inputs are physical requirements. No continuously adjustable reference state, controlled unknown gate or precision timing pulse is used.

The line and its complement survive any common change of basis $V^{\otimes4}$ and any permutation of slots. Alice can read the bit projectively without destroying the sectors, then send those same four slots to Bob. He obtains the identical bit with the same sector test, even with unknown ordering and common orientation. A lossless full-collector latch and an automatic return of all four slots cost eight one-way traversals per bit, with no shared time origin. Independent changes on different slots can spoil the inference. The common action here concerns transport **after** Alice's reading. During the word the three idle slots must supply a stable comparison.

## Two tests, one decision

Allow at most $0.001$ absolute error in each conditional rejection probability, given past results and any chosen word, including preparation, storage, implementation and readout. This is a bound on the **whole trial**, to be supported independently. The numerical guarantees concern the recorded bits. Perfect agreement of both readers holds in the ideal transport model.

1. **Coarse return.** Let $R=A^2G^N$. The two coarse calls implement the inverse projectively. Choose the smallest power of two $K\ge4/\delta$. On each of 16 fresh trials draw an independent uniform $k$ from $1$ to $K$ with $\log_2 K$ fair bits and test $R^k$. Require zero rejections.
2. **Extra turns.** For each $j=1,\ldots,J$ test $U_j=G^{N/3^j}$ on $r_j=\lceil\log(40\cdot 2^j)/(2\cdot0.12^2)\rceil$ fresh trials using natural logarithms. Require a rejection frequency below $0.24$ at every level. All these words reuse the same fine button. No library of separately calibrated intermediate settings is presumed.

Accept only if both conditions hold. For $B=16+\sum_jr_j$ trials, allow at most $M=\lceil256\log(400B)\rceil$ fresh source attempts per trial and count exhaustion as a failed test. Under the specified independent mixed-source model the chance of any exhaustion is at most $B(255/256)^M\le0.0025$. Imagine unlimited preparations and then charge this probability for the cap. Unreliable preparation flags must be included in the error budget.

There are at most $16KN+\sum_jr_j N/3^j$ fine calls, $32K$ coarse calls, $BM$ source projections, $B$ local readings and optionally $B$ remote readings. Since $r_j=O(j+1)$ the sum of fine calls in the second test is $O(N)$. A serial controller can count calls, attempts, levels, trials and rejections with $O(\log N+\log(1/\delta))$ bits, given the schedule or its counting rule. Recording every outcome and chosen $k$ separately adds $B+16\log_2 K$ bits. Inputs, failed attempts and record clearing require a supply or a reset mechanism. Event counting assumes a finished call can trigger the next one.

## Why it works

**Coarse return.** Let $D=\max_{a,b}|z_a-z_b|/2$ for the eigenvalues of $R$. If $D\ge\delta$, at least three pairs have half chord at least $\delta/2$. Use a maximal pair and, for each remaining point, a farther endpoint. For such a pair of angular difference $t$, the finite geometric sum gives

$$
\mathbb E_k \sin^2(kt/2)\ge\frac{1-1/(K|\sin(t/2)|)}2\ge\frac14 .
$$

Thus average rejection is at least $3/16$, and with the error allowance the chance of passing all 16 is at most $(1-3/16+0.001)^{16}<0.05$. In the close case $d_P(G,T)\le\delta/(400N)$, telescoping gives $d_P(R^k,I)\le k\delta/400<0.02$. Rejection is the squared norm outside the target line and is at most $0.02^2$. The chance of any recorded rejection is at most $16(0.02^2+0.001)=0.0224$.

**A wrong turn has a large signal.** Suppose $D<\delta$. Choosing one eigenvalue of $R$ as a phase reference gives a phase $x$ with $`\|X-A\|_{\rm op}<2\delta`$, $X=xG^N$. Every eigenvalue of $X$ is within $2\delta$ of the spectrum of $A$, by applying $A-zI$ to an eigenvector of $X$ of eigenvalue $z$. Every eigenangle $\theta_a$ of $X$ therefore lies within $2\arcsin\delta<\pi/24$ of one of $\pm\pi/3$. Exactly two lie in each cluster. Otherwise the span of three eigenvectors in one cluster would intersect the opposite eigenspace of $A$. On a unit vector in that intersection the triangle inequality would imply $\sqrt3\le4\delta$, impossible.

In the eigenbasis of $G$, start with the angles $\theta_a$ of $X$. As long as all cube-root choices are the same up to a common phase, the $`j`$th angles are $\theta_a/3^j$ projectively. At the first departure the eigenvalues of $U_j$ have, up to a common phase, the form

```math
\exp(i\theta_a/3^j+2\pi i b_a/3),\qquad b_a\in\{0,1,2\}
```

with at least two different digits.

* If one cluster splits, its two members are separated by a principal angular gap at least $2\pi/3-(\pi/12)/3=23\pi/36$. The sum of that pair has magnitude at most $2\cos(23\pi/72)$. Adding the other pair gives $q(U_j)\ge 1-((1+\cos(23\pi/72))/2)^2>0.409$.
* Otherwise both clusters are intact and their digits differ. All four cross pairs have gap at least $2\pi/3-(3\pi/4)/3=5\pi/12$. The pair sum for $q$ gives $q(U_j)\ge\sin^2(5\pi/24)>0.370$.

With an exact coarse endpoint the first-departure bound sharpens to $\min(7/16,\sin^2(2\pi/9))=\sin^2(2\pi/9)$. Equality occurs by shifting the lower-angle cluster up by $2\pi/3$ at the first level.

Thus the recorded probability at the first departure exceeds $0.36$. Conversely in the close case the ideal failure amplitude is $\sin(\pi/(3\cdot3^j))$. Telescoping the word changes the amplitude by at most $\delta/(400\cdot3^j)$. Even with the error allowance every recorded probability is below $0.12$.

For conditional Bernoulli probabilities bounded above by $0.12$ or below by $0.36$, the respective wrong tail at $0.24$ costs at most $\exp(-2r_j\cdot0.12^2)\le 1/(40\cdot2^j)$. Couple the successive trials to independent Bernoulli draws at the bounding probability via independent uniform variables. For each bounding draw the log moment generating function has second derivative at most $1/4$ since its exponential tilt is still Bernoulli. Centering, integrating twice and applying the exponential Markov bound at $4\cdot0.12$ gives the stated estimate for either sign. The total across levels is below $0.025$. The close-case rejection budget is at most $0.0224+0.025+0.0025<0.05$.

**What if neither obstruction occurs?** No departure occurs, so $G$ is projectively $\exp((\log X)/N)$. For $c=1/2-2\delta$ the Hermitian parts of $A,X$ are at least $cI$. The integral for the difference of their logs follows by integrating the scalar resolvents in each spectral basis. The resolvent identity then bounds its norm by

```math
\|\log X-\log A\|_{\rm op}
\le\int_0^\infty \frac{\|X-A\|_{\rm op}}{(t+c)^2}\,dt
< 2\delta/c\le5\delta .
```

Interpolating the two skew-Hermitian exponentials gives $d_P(G,T)\le5\delta/N$. Consequently a far device either fails the coarse condition or has at least one wrong turn. In each case its chance of passing is below 5%. The probabilities are guarantees conditional on the device model, never posterior probabilities for a particular device.

## Why the expense is real

Even the exact promise $G^N=A$ leaves aliases. Shifting the eigenphase on just one eigendirection of $T$ by $2\pi/N$ leaves the endpoint perfect and passes every residual test. The extra-turn test detects it. Conversely $G=T^{-1}$ has exactly the target rejection probabilities on all the size tests, while its endpoint runs backwards. This shows why both comparisons matter. For the cost lower bound drop that exact promise, as in the experiment. Compare $T$ with a commuting device obtained by multiplying its two blocks by opposite phases $e^{\pm i6\delta/N}$. Their projective distance is $2\sin(3\delta/N)>5\delta/N$, and their ordinary operator distance is at most $6\delta/N$. Replacing one call can change any event probability by at most this last quantity. Purify the input, use the vector norm bound on output difference, then discard unused systems. Independent processing cannot increase distinguishability. Replacing $Q$ calls one by one therefore gives $`0.90\le Q\,6\delta/N`$`. Thus **`$Q\ge0.15 N/\delta$**, also for adaptive strategies bounded by $Q$ and auxiliary systems independent of the device. The lower bound counts every copy acted upon and excludes extra signals such as a device-dependent timing side channel.

A controller can defeat any finite protocol by behaving exactly as the target until its call budget is exhausted and then changing. A changing device violates the fixed-unitary premise. These tests neither verify that premise indefinitely nor imply an infinite clock or physical continuity. They show how costly a specific finite comparison would be if the apparatus and the coarse standard are available. No physical data have been taken.
