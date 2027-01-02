# Why Gaussian readings can arise at a pair of terminals

**R573 · An operational route to the law used by [Four](Four.md).**  
[Network calculation](noise.py) · [Results](noise.txt) · [Exact finite experiments](finite.py) · [Finite results](finite.txt)

The previous argument began by assigning a Gaussian to scale readings. Here is a different way to obtain that same distribution, using operations on a linear network. A bounded observer can look only at the ends of a link. The substantive hypothesis is that the observer cannot distinguish certain replacements even by repeating the measurement. We specify how much this demands and give a failure with limited sources.

## 1. Allowed devices

At one common sampling convention a two-terminal link has positive conductance $w$. Given terminal drop $v$ its oriented current is $wv-J_w$, with a real additive random source. Draws from separate links are mutually independent. The law depends only on $w$ under the shared preparation. The network obeys current conservation at internal vertices. Assume the following equalities of **whole terminal laws**.

1. Two length-two series strings of identical links in parallel can replace one such link, using four fresh independent sources. The total conductance is $w$ in each description.
2. Two links in parallel with conductances $a,b$ are equivalent to one link of conductance $a+b$, for every $a,b>0$.

Terminal measurements can be at zero imposed drop. The deterministic current law specifies the dependence at other drops. We assume equality in distribution as an idealization, far stronger than statistical agreement in a finite test. There is no prior mean or variance assumption.

**Claim.** These rules hold precisely for independent centered Gaussian sources $J_w$ of variance $\tau w$ with a common $\tau\ge0$, including the silent case. A nontrivial comparison requires $\tau>0$.

## 2. Proof from one replacement at each conductance

Conservation makes the two currents in a series branch equal. Eliminating the midpoint gives current $wv/2-(J_1+J_2)/2$. Summing the two parallel branches therefore gives the distributional equation

$$
 J\ \stackrel{\rm law}=\ (J_1+J_2+J_3+J_4)/2
$$

for four independent copies of $J=J_w$. Iteration gives a normalized sum of $4^k$ copies divided by $2^k$. This is the Gaussian fixed point of normalized addition. Here are details to exclude hidden tail assumptions.

Let $\phi$ be the characteristic function, $J'$ an independent copy, and $D=J-J'$. Pick $h\ne0$ small enough that $|\phi(h)|>0$. Independence gives

```math
 4^k\,\mathbb E[1-\cos(hD/2^k)]
 =4^k\big[1-|\phi(h)|^{2/4^k}\big]\ \longrightarrow\
 -\log |\phi(h)|^2<\infty .
```

By Fatou's lemma the expectation of $h^2D^2/2$ is finite. Integrating first over $J$ shows that for some real $v$ the expectation of $(J-v)^2$ is finite. Thus $J$ has a second moment. The fixed point now forces $\mathbb E J=2\mathbb E J=0$. Expanding $\phi(h/2^k)=1-h^2\mathbb E[J^2]/(2\cdot4^k)+o(4^{-k})$ for any fixed $h$ and raising to $4^k$ gives the Gaussian characteristic function.

For two different parallel links the source currents add. Independence implies that the variance function $v(w)$ is additive. Nonnegativity makes it increasing in the weak sense and hence $v(w)=w v(1)$ by rational approximation. Conversely the Gaussian family with this variance obeys both rules. It also respects series reduction for different conductances. The voltage noises $J_a/a,J_b/b$ then add, with total variance $\tau(1/a+1/b)$.

## 3. What the network produces

For a finite connected graph let $D$ now be an incidence matrix with one row per edge, $W$ the positive diagonal matrix of conductances, and $L=D^\top W D$. With one vertex pinned, drop that column of $D$. With no external current the remaining potentials solve

$$
 Lu=D^\top J,\qquad
 \mathrm{Cov}(u)=L^{-1}D^\top(\tau W)D L^{-1}=\tau L^{-1}.
$$

The solution is jointly Gaussian. On a mean-zero gauge replace the inverse by $L^+$. Voltage differences agree in both gauges. Eliminating any hidden sites by Gaussian marginalization leaves the same law on retained differences as replacing the hidden region by its Schur complement with the same noise constant. This follows by completing the square. Uniform scaling of all conductances commutes with this reduction.

This construction uses neither positions nor a dimension. With $`w=|e^*|/\ell_e`$ and $\tau=1/\kappa$ it gives precisely the scale covariances of [Metric](Metric.md). A source law, a conductance law and the identification with a gravitational observable are separate claims. An embedded analogue can give the answer even when the substrate has no relation to gravity. A physical implementation must specify bandwidth, response and calibration. For context see the measurements of [Johnson](https://doi.org/10.1103/PhysRev.32.97), the argument of [Nyquist](https://doi.org/10.1103/PhysRev.32.110) and the graph Gaussian field of [Ding, Lee and Peres](https://arxiv.org/abs/1004.4371). We claim no priority for the fixed point or the network covariance.

One route to the weights assumes a separate flat-space experiment. If an affine scalar field produces local flux proportional to its normal derivative per unit area and the two sample sites lie on the normal to the common face, their scalar difference divided by separation is exactly that derivative. Integrating over the facet gives the target ratio up to a common factor. This explanation imports a flat spatial calibration. The [inverse test](Metric.md) asks whether a measured network can consistently admit one.

## 4. Where it breaks

**Only uncorrelated.** Draw a shared variance factor taking values $1/2,3/2$ with equal probability. Conditional on that factor run the independent Gaussian construction at that temperature. The full terminal replacements still hold when the temperature is shared throughout. Currents on different links have zero covariance, yet a unit link has fourth moment $15/4$ instead of 3. Independence carries real information. A factor held fixed across an entire matched block can cancel in a ratio. A changing factor can break the test.

**Only second moments.** Independent fair signs with magnitude $\sqrt{\tau w}$ have the correct covariance for every network and every replacement. For a unit sign link one replacement puts mass $3/8$ at zero, with fourth moment $5/2$ instead of one. The [six-edge calculation](noise.txt) verifies all six replacements for the full pinned covariance in rational arithmetic. Covariance alone cannot justify a race of squared readings.

**Only finitely many source states.** Exact nonzero invariance is impossible with bounded support, since a nondegenerate Gaussian has unbounded support. Starting from independent unit signs, replace to depth $j$. The observed source is a sum of $4^j$ signs divided by $2^j$, with unit variance at every depth. Its law tends to the required Gaussian. For a race between two such scaled sources, the probability of equality tends to zero because the limiting squared sums have continuous densities. Use an independent fair bit to break ties.

| Depth | Independent signs per scalar | Probability of a tie | Fluctuation win probability | Four-bit mean |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 | 0.120000000 |
| 1 | 4 | 0.138427734 | 0.686889648 | 0.009559802 |
| 2 | 16 | 0.057389920 | 0.667021270 | 0.000170164 |
| 3 | 64 | 0.020243992 | 0.667354689 | 0.000330080 |
| 4 | 256 | 0.006531485 | 0.666781616 | 0.000055171 |

Here the variance ratio is 2 and the separate volume sampler supplies odds 4. All probabilities in the [finite enumeration](finite.txt) were calculated as exact fractions before rounding. The Gaussian target for the fluctuation win is $2/3$. No finite depth can attain it with only a fixed finite number of fair source and tie bits, since every event then has a dyadic probability. The volume sampler is independently supplied. A fixed finite budget of fair bits alone would also fail to produce $4/5$ exactly.

The errors need not fall at each step. Depth three is worse than depth two despite fewer ties. The ratio of variances already has its prescribed value at depth zero. This separates an exact second-moment prediction from a comparison that probes more of the distribution. A finite observer may read a few bits from a continuous source. Whether the **source itself** has finitely many states is an additional hypothesis.

The [threshold procedure](Gate.md) corrects this failure at every depth for a second-moment test by changing what the instrument reports.

## 5. An independent test to attempt

Before a geometry trial, record one link at fixed conductance, then its two-branch replacement at the same ports. Calibrate the gain once. Compare held-out source distributions, including the mass in the tails at prespecified thresholds. Use independent repetitions of neighboring links to check squared-current correlations and repeated measurements to check persistence. If either check fails, the simple independent law lacks support even when the variance passes. Next compare a new network's difference variances to predictions from measured conductances, then test the four-bit balance using a separately calibrated volume sampler. This order prevents a fit to the desired exponent from serving as its own calibration.
