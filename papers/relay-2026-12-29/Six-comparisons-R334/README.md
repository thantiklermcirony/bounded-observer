# Six comparisons test whether three separate dials suffice

**After R334 · Local working paper · 28 December 2026** · [Lean](Local.lean) · [Checked statements](Local-log.txt) · [Enumeration](local.py) · [Results](local.txt) · [Seven-label counterexample](Pairs.md)

Three sites each turn a dial to one of two settings and send a real number. A recorder reports which number is in the middle. How well could each site do if it knew only its own setting, even if all three shared an arbitrary source of randomness beforehand?

This question matters because the same parameter that allows a new site to fit between old ones in the R333 geometry also decides whether this simple mechanism can ever supply the readings. On the side where an insertion is possible, **there must be a failure of at least one premise of the separate-dial mechanism**. A finite test exposes it. The proof of its bound uses only order.

## 1. A bound without a metric

Call the settings large and small. A shared random seed is independent of the setting choices. Each site can apply any rule to its setting and the seed to yield a real reading before comparison. Encode private randomness in the seed too. The rules need not be identical, linear, monotone, continuous, finite precision or independent of each other. A single run uses one of six settings, chosen uniformly.

* If exactly one site is set small, score a win when its number is strictly between the other two.
* If exactly one is set large, score a win when its number is **not** strictly between the other two.

Write $Z$ for the average chance the lone small site is middle and $V$ for the average chance the lone large site is middle. Within the class just defined,

$$
3(Z-V)\le2,\qquad \Pr(\mathrm{win})=(1+Z-V)/2\le5/6.
$$

**Proof.** Fix the seed. There are six numbers, the large and small score at each of the three sites. If at most two lone-small tests hit the middle, the bound follows. If all three hit, the three large numbers are distinct. Name the sites in their large order $`a<b<c`$. The small number replacing $a$ lies above $b$ and the one replacing $c$ lies below $b$. Thus $b$ must hit the middle in its lone-large test. At least one hit has to be deducted. Average over seeds. Equal scores count as failed strict-middle events. The large tuple $(0,3,6)$ and small tuple $(1,2,5/2)$ attain the bound.

[Local334.six and margin](Local.lean) prove the deterministic and finite-mixture bounds. For an arbitrary seed the six indicators take only finitely many joint patterns, so their probabilities give such a mixture. The [separate enumeration](local.txt) checks all 720 strict orderings and 46,656 assignments on six levels including ties. The latter cover every weak order of six numbers.

## 2. A necessary and sufficient condition at one pair of settings

Take the R334 family with sides squared $a^2+b^2+2Iab$, $0\le I\le1$. The middle label at a site has probability equal to its angle divided by $\pi$. The two settings have ratio $t>1$. Denote by $z$ and $v$ the lone-small and lone-large middle probabilities. Symmetry splits the other two labels equally. When all settings agree all three probabilities are one third. For complete rankings take both polarities equally likely for each middle. This last convention is an additional prediction about the ranks.

**At this fixed ratio an exact separate-dial simulation of the eight setting distributions exists if and only if $z-v\le2/3$.** The bound above is necessary. For sufficiency note $0\le v\le1/3$ and $v\le z\le1$. Let $h=3(z-v)/2$ and $r=3v$. Draw two independent bits $H,R$ of respective means $h,r$. Use one of the following score lists.

| $H$ | $R$ | Large triple | Small triple | Lone-small hits | Lone-large hits |
|---:|---:|---|---|---:|---:|
| 0 | 0 | 5, 4, 3 | 2, 1, 0 | 0 | 0 |
| 0 | 1 | 5, 4, 2 | 3, 1, 0 | 1 | 1 |
| 1 | 0 | 5, 4, 1 | 3, 2, 0 | 2 | 0 |
| 1 | 1 | 5, 3, 0 | 2, 1, 4 | 3 | 1 |

Permute sites uniformly, applying the same permutation to both triples, and independently reverse all signs with probability one half. All these choices are made before settings are selected. The mean hit counts are $2h+r=3z$ and $r=3v$. The symmetries fix the remaining rank probabilities. This proves sufficiency even for the full ordering with the prescribed symmetry. It does not reproduce a specified continuous distribution of raw scores.

**How much of the table must change?** Within convex mixtures of these local tables and arbitrary setting-dependent ranking tables, the smallest weight of the latter is

$$
f=\max(0,3(z-v)-2).
$$

The bound follows by allowing the arbitrary part at most three net hits. For $`0<f<1`$ use a component with $z=1,v=0$ there. The remaining normalized rates $(z-f)/(1-f),v/(1-f)$ differ by $2/3$ and the second lies in $[0,1/3]$ since $z\le1$. The construction above applies. Take the arbitrary component alone at $f=1$. This is a property of a convex decomposition. It does not estimate the actual frequency of communication or identify a causal mechanism in an experiment.

## 3. The two signs in the same formula

Write $X=\sin(\pi v/2)$ and $Y=\sin(\pi z/2)$. In the equal-pair triangles

$$
X^2=\frac{1+I}{2(t^2+1+2It)},\qquad Y=tX.
$$

In particular $4XY<1$. The [two-setting inversion in R333](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Intersection.md) precedes this use of the two readings. Two different questions have thresholds that differ only by the sign of one term.

| Question | Exact criterion within this family |
|---|---|
| Can we insert a fourth site while preserving the old shares? | $X^2+XY+Y^2>3/4$ |
| Can these settings exclude all separate-dial scalar mechanisms? | $X^2-XY+Y^2>3/4$ |

The first inequality is $(2I-1)(t-1)^2>0$ after clearing positive factors, the insertion test of [R333](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Intersection.md). For the second, $z-v>2/3$ means $\cos(\pi(z-v)/2)<1/2$. The cosine is $\sqrt{(1-X^2)(1-Y^2)}+XY$. Subtract $XY$ and square the nonnegative sides. The result is the minus-sign inequality. In terms of settings it becomes

$$
(2I-1)(1+t^2)>(2+8I)t.
$$

No finite ratio works for $I\le1/2$. Every $I>1/2$ fails the separate-dial test at some finite ratio. At $I=1$ the exact crossover is $t=5+2\sqrt6$. This is a different experiment from the two-bit memory task of R334. The scale needed to see a distinction depends on the test.

## 4. One fixed mechanism for every positive triple

An obstruction at some scale is enough to disprove a mechanism covering all scales. The converse needs more than a different codebook for each pair of settings. There is a single construction.

Take three centred jointly Gaussian unit-variance scores $G_i$ with common off-diagonal covariance $-I$. The covariance has eigenvalues $1+I,1+I,1-2I$. Thus it exists on the entire closed interval $0\le I\le1/2$, including a singular source on the boundary. At site $i$ output only $a_iG_i$ for local setting $a_i>0$.

The mean squared difference between any two outputs is $a_i^2+a_j^2+2Ia_i a_j$. Equivalently write $G_i$ as inner products of one standard Gaussian vector with three fixed unit vectors of pairwise dot product $-I$. The three output scores are projections of the scaled vectors. The two differences from vertex $i$ have opposite signs precisely when $i$ lies in the middle. Rotational symmetry on the plane of the two difference vectors gives probability equal to their angle divided by $\pi$. Reversing the Gaussian vector pairs the opposite rankings. Thus one seed law works simultaneously for **all** positive triples. It uses a continuous ideal source. A finite apparatus has a separate precision problem.

Consequently the following are equivalent in this family.

1. Every triple admits a positive neutral insertion.
2. Some finite two-setting experiment rules out any separate-dial scalar mechanism for the median.
3. There is no single such mechanism for the entire continuum of settings.
4. $I>1/2$.

This is stronger than excluding a common inner-product placement of four given points. The negative direction places no dimension, linearity or distributional restriction on the scalar sources. It still assumes a single joint assignment independent of settings and one fixed comparison rule. A mechanism with interactions, a setting-dependent preparation, or a central device computing the three outputs need not respect that assumption.

## 5. A test someone could try to break

For the hypothetical tangent response at $t=512$ the predicted success is **0.979501314**. The minimum arbitrary component in the decomposition above is about 0.877008. The independent values in [the report](local.txt) come from rational interval bounds on the two angles. No laboratory observations enter.

Choose the six settings uniformly after preparation. Register each local output before combining the ranks. Ensure the source cannot learn the settings and a site's reading cannot depend on either other setting. Predefine ties, retain all trials and count any missing trial as a loss. A declared criterion of at least **113 wins in 120** gives a false rejection probability below 0.000338 under the local bound and a miss probability below 0.003443 under the ideal independent model. The script sums the binomial tails, rounding the ideal win probability down to 0.9795. The null tail also holds for arbitrary adaptation to past trials provided each next setting is freshly uniform and independent of the current hidden state and the same response restriction holds conditional on the past.

This comparison cannot establish a violation of physical locality by itself. A routine interaction among instruments can break the model. The [seven-label supplement](Pairs.md) proves a perfect score compatible with unchanged remote pair distributions. There is no demonstration here that an isolated quantum device attains the target. A decisive next question is whether a specified dynamics can produce these ranks with the assumed isolation, or whether a particular interaction is indispensable. No claim of novelty is made. Related methods include [multi-outcome Bell inequalities](https://arxiv.org/abs/2202.06606) and [signs of Gaussian projections](https://arxiv.org/abs/1805.00533).

**Reproduction.** Run **python -B local.py** with assertions enabled. [angles.py](angles.py) contains the rational interval routines from R334. Use **lake env lean -j3 -DwarningAsError=true** followed by the absolute path to [Local.lean](Local.lean) in the Lean 4.37.0-rc2 environment with Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. The six Lean statements cover the order bound, sharpness and mixtures. The exact simulation, geometric equivalence and statistical interpretation are written mathematics.
