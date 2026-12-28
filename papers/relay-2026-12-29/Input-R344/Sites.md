# What if the observer cannot read a whole bank?

**Daniel John Murray · R344 companion · Finite access and noise**

[Guide](README.md) · [Input criterion](Sharp.md) · [Rational checks](sites.py) · [Output](sites.txt)

Fresh preparations allow a different subset of positions to be inspected each time. How many of the 120 spins must a single reading reach? **31 suffice in exact expectation. With bounded scores, 61 suffice for a finite-trial design.** We also give matching lower bounds for a specified estimation task. They do not establish the minimum for all possible diagnostic strategies.

## 1. A comparison with room for approximation

Use the [scan and input assumptions](RatioTrials.md). Set $t=0.06541990$, $m=0.20191930/2$ (a cap on half the mean), $g=t/m$, $s=(m-t)/t$. Write $a^2=r_O r_F$, $b^2=r_A r_B$ for the products of the four extreme-string probabilities. Always $b\ge2t$. Consider the score

$$
D=a^2-k b^2,\qquad k=0.29514.
$$

A positive partial transpose (PPT) yes effect gives $a\le sb$, so $D\le0$ since $`s^2<k`$. A PPT input gives $a\ge2t$ and $a\ge gb$, hence $D\ge4t^2(1-k/g^2)>0.005085$. These are the [two necessary inequalities](Sharp.md).

Suppose estimates $q_i$ obey $|q_i-r_i|\le e(1-r_i)$ with $e=0.003182$. Clip them to $[0,1]$ if necessary. For each product the first-order error is bounded by $e(r_i+r_j-2r_i r_j)$ and the remaining term by $e^2$. Thus the error in $D$ is at most

$$
e[1-(1-k)4t-2a^2-8kt^2]+(1+k)e^2.
$$

Here the four probabilities sum to at most one, $r_A+r_B\ge4t$ and $b^2\ge4t^2$. Dropping the negative $a^2$ term gives an upper bound on the estimated score for a PPT effect of 0.002577. Retaining $a^2\ge4t^2$ for a PPT input gives a lower bound of 0.002618. **At or above 0.00260 declare a non-PPT yes effect. Below it declare a non-PPT input.** Both can be non-PPT. The rule identifies at least one.

## 2. A precise estimation task

For a chosen extreme string $i$ count disagreements $j$ among $d$ distinct uniformly sampled positions, without replacement. Return a real score $f_j$. Require a score of 1 on a perfect match, and an expected score of absolute value at most $e$ on **every other string**. If the true distance is $x$, the conditional mean is

$$
P(x)=\sum_{j=0}^d f_j
\frac{\binom{x}{j}\binom{120-x}{d-j}}{\binom{120}{d}}.
$$

Occupation readout is diagonal. Averaging over the input distribution therefore gives the required error $e(1-r_i)$, including for a coherent input. Compute all four scores from the same sample. This uses neither a phase reference nor the output of the original reader on these extra launches.

The function $P$ is a polynomial of degree at most $d$. Conversely every such polynomial is realized. Solve for $f_j$ successively at $x=0,\ldots,d$. The matrix is triangular with nonzero diagonal and agreement at these $d+1$ points determines the polynomial. Symmetrizing any classical algorithm reading at most $d$ positions over a uniform permutation of the mismatch bits gives the same form. Even if later positions depend on earlier bits, unvisited bits are exchangeable under this permutation. Pad early stops by unused queries. This preserves the worst-case guarantee for an individual target and any bound on the scores.

## 3. Exactly 31 with unrestricted scores

Choose the 32 integer nodes in [sites.py](sites.py) in increasing order. For their Lagrange basis $L_j$ indexed from zero, put

$$
Q(x)=\sum_{j=0}^{31}(-1)^j L_j(x),\qquad P(x)=Q(x)/Q(0).
$$

The rational check gives $\max_{1\le x\le120}|P(x)|<0.003182$ on the integers, and independently verifies the resulting hypergeometric means at all 121 distances. At degree 30 or below take the second list of 31 nodes in the same script. Since $P(0)=1$, interpolation there forces

$$
\max_{x\ne0}|P(x)|\ge 1/\sum_j |L_j(0)|>0.0041051
$$

on the same domain. This excludes every estimator in this class reading 30 positions or fewer.

The signed scores for 31 positions reach about 110,000 in magnitude. Their expectation is mathematically informative. A small experimental error can overwhelm it.

## 4. Exactly 61 if the score must stay in the range from −1 to 1

At 60 positions a string with just one mismatch gives $P(1)=(1+f_1)/2$. With two mismatches,

$$
P(2)=(59+120 f_1+59 f_2)/238 .
$$

If the worst off-target error is $u$, then $f_1\le2u-1$, $f_2\le1$ and $P(2)\ge-u$. Substitution gives $u\ge1/239>e$. Any smaller sample could be padded to size 60.

For 61 positions, use the following numerators divided by a million for mismatch counts 0 through 8, and zero afterwards.

~~~text
1000000  -965328  959766  -975648  992309  -947629  755901  -421533  117533
~~~

A linear program suggested these numbers. Direct rational substitution checks every distance and gives off-target error below 0.000959. No optimization software is needed to verify either certificate. The lower bounds concern this fixed tolerance, exact normalization and the specified worst-case approximation problem.

## 5. A conservative noisy design

Suppose each of four mean scores suffers at most 0.00005 systematic error, including subset selection, missing trials, measurement and any preparation change. With four million independent launches and fixed rules, the probability of any of the four sampled means differing from its expectation by more than 0.002 is at most $8\exp(-8)<0.004$. Indeed a variable in $[-1,1]$ has variance at most one under every exponential tilt. Integrating the second derivative of its log moment generating function gives a centered log bound of $\lambda^2/2$. Independence, exponential Markov and the two choices of sign give the claimed bound after a union over scores. The scores within each launch need not be independent.

This time the total per-endpoint error bound is **absolute**, $z=0.000959+0.00005+0.002$. The bound on score error becomes $z[1-(1-k)4t]+(1+k)z^2<0.00248$. Thus the same threshold 0.00260 still separates the two cases on simultaneous coverage. A full-input [five-category design](RatioTrials.md) takes fewer launches under different access and calibration assumptions. Neither experiment has been performed.
