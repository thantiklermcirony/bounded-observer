# Three waiting lengths, two unknown frequencies and an unknown clock

**R357 · Calibration without a switch**

[Clock model](Ticks.md) · [Proof using the calibrated phase theorem](Three.lean) · [Check](three.py) · [Report](three.txt) · [An extra level that fools this experiment](Four.md)

Prepare one site and ask how often the signal returns after one, two and three clock bells. Suppose its launch overlaps exactly two distinct eigenphases of the underlying microscopic step. Their gap phase is $z$ with $|z|=1$ and $z\ne1$. The weights are $p,1-p$ and $`0<p<1`$. The independent waiting rule takes two steps with unknown probability $0\le q\le1/3$ and one otherwise. No measurement is made until the chosen number of bells.

These three probabilities determine **all** of $q$, the unordered weights, and the gap phase up to conjugation. The common phase of the two frequencies cannot be recovered from returns. Two waiting lengths, one and two, do not suffice in general.

## Derivation

Write $h=2p(1-p)$ and $w=(1-q)z+qz^2=a+it$. Let $s_k=1-h(1-\Re w^k)$ be the probability of return at bell $k$, and let $\ell_k=1-s_k$. Define $R=\ell_2/\ell_1$ and $S=\ell_3/\ell_1$. Since $a<1$, $\ell_1>0$. Direct expansion gives

$$
R=1+a+t^2/(1-a),\qquad S=1+(3R-2)a-2a^2 .
$$

Only one root of the quadratic is admissible. If $a,b$ were two candidates, then both would be below one and at most $R-1$. Therefore $3R-2-2a-2b\ge1-(a+b)/2>0$. Subtracting the equations for $S$ forces $a=b$.

Now $h=\ell_1/(1-a)$ and $t^2=(R-1-a)(1-a)$ are fixed. The two visible weights are $(1\pm\sqrt{1-2h})/2$. Both candidates $a\pm i|t|$ give the same $q$ by conjugation and the [unique calibration](Calibrate.lean). The microscopic phase is determined up to the same conjugation. [Three readings](Three.lean) formally joins this algebra to the calibration theorem, conditional on the two-phase return formula. This identifies a distribution parameter within a family. It does not certify that the clock is independent or that there were only two frequencies.

## Two matching answers

Take a balanced launch, $q=1/4$ and $\Re z=-4/5$. The first three probabilities are exactly $0.235$, $0.6184$ and $0.460621$. A perfectly regular clock with $q=0$, gap cosine $-319/425$ and $h=867/1984$ gives the same first two values. Its third answer is about 0.80785. Every stated $h$ is realized by an actual pair of weights. Both gaps have representatives of absolute angle below $\pi$.

The [four-probability theorem](Four.md) shows why the two-frequency premise matters. A three-dimensional coherent model can match all three answers exactly. A single additional sign experiment excludes the entire pure rank-one unitary explanation for this target, in any dimension. These are statements about ensemble probabilities. A single run at each waiting length would yield just three bits.
