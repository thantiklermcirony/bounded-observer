# A detector with one bit per window

[Overview](../README.md) · [Try it](../Demo/index.html#silence) · [Pairing example](../Witness/README.md) · [Lean](Blank.lean) · [Log](Lean-log.txt) · [Replay](check.py) · [Results](results.txt)

A detector can discard energies, times and counts after each window and keep just **empty** or **nonempty**. If it can change the filter before measuring, repeated trials suffice to recover a whole joint energy table in the model below. The choice of settings, their calibration, the window labels and the accumulated counts are also resources.

Varying efficiencies for joint photon statistics has precedent in [Brida et al.](https://arxiv.org/abs/quant-ph/0606201). [Defienne, Reichert and Fleischer](https://arxiv.org/abs/1801.09019) model the relation between detector correlations and the incoming pair law. Here we use a uniform attenuation comparison to eliminate an unknown common response, and derive a two-setting test of the six-photon ambiguity.

## 1. What a blank window measures

Let $P_{ij}$ be the probability for a randomly ordered pair to occupy bins $i,j$. It is symmetric, nonnegative and sums to one. A setting assigns each photon in bin $i$ a known probability $a_i$ of being missed. Assume independent detection for the two opportunities conditional on their bins, a common gate containing both opportunities, and no response to other sources except a setting-independent independent background. Then one pair leaves the detector blank with probability

$$
Q(a)=\sum_{i,j}P_{ij}a_i a_j.
$$

Suppose each window contains an unknown finite number $N$ of independent draws from this same pair law. It can be zero. No Poisson assumption is needed. Assume the law of $N$ is the same across settings and $\Pr(N>0)>0$. With independent background clear probability $\beta>0$,

```math
p_{\rm empty}(a)=G(Q(a)),\qquad G(x)=\beta\,\mathbb E[x^N].
```

This is strictly increasing on $[0,1]$, including an empty window's factor $x^0=1$. The observer measures a nonlinear function of the joint law even when the expected number detected is determined by the individual spectrum. A detector that sometimes clicks spontaneously for reasons correlated with the setting can spoil this comparison.

## 2. Two settings for the three-event example

Choose a law A or B from [Witness](../Witness/README.md). Each emitted pair is an independent uniform draw from its three possibilities. This assumption differs from forcing one copy of every row in each gate. Denote the four ordered energy levels by 0 to 3. Take $`0<e\le1`$.

* Setting I accepts only level 0 with efficiency $e$.
* Setting II accepts levels 0 and 3 each with efficiency $e/2$.

Each gives mean detected count $e/3$ per incident pair for either law. A never puts the two extremes together. In B one third of events do. The one-pair probabilities of an empty result are

| Law | I | II |
|---|---:|---:|
| A | $1-e/3$ | $1-e/3$ |
| B | $1-e/3$ | $1-e/3+e^2/12$ |

The last term is the correction for two detection opportunities in the same event. An unknown common strictly increasing $G$ preserves equality for A and strict inequality for B. Control C also gives equality. The result concerns a chosen binary alternative.

For a prospective example use Poisson mean three, $e=0.8$, no background and independent gates. The probabilities are 0.449329 in both settings for A. In B the second rises to 0.527292. With $\Delta$ the predicted difference, use threshold $\Delta/2$ on the observed second minus first proportions. For $N_{\rm gate}$ independent windows per setting, the [one-sided Hoeffding bound](https://doi.org/10.1080/01621459.1963.10500830) on a wrong decision for either stipulated model is $\exp(-N_{\rm gate}\Delta^2/4)$. **3,031 per setting** suffice for a bound below 1%. This numerical guarantee uses the stipulated rates. An unrestricted $G$ can make the probability gap arbitrarily small.

**False identification.** A Poisson A source at mean three during I and 2.4 during II reproduces the two rates of a stationary B source exactly. Randomly interleave settings independently of the source, test against sham changes, calibrate the masks and monitor backgrounds. A common window law does real work here.

## 3. Recover the entire table without a flux model

Apply a uniform mask of miss probability $x$. Its empty fraction is $G(x^2)$. For any other mask $a$, find the uniform setting giving the same population empty fraction. Then $x^2=Q(a)$ by strict monotonicity. The comparison is possible if the available miss range for each bin includes the same interval $[b,1]$ and all settings used lie there. Indeed $b^2\le Q\le1$.

Starting with $a=b\mathbf1$ and $`0<h\le(1-b)/2`$, write $e_i$ for the coordinate vectors. The finite difference is exact,

$$
Q(a+h e_i+h e_j)-Q(a+h e_i)-Q(a+h e_j)+Q(a)=2h^2P_{ij}.
$$

This includes the diagonal. The [Lean file](Blank.lean) checks the comparison from an injectivity hypothesis, the difference identity and the two-mask separation. The interpretation as independent photon counting requires the assumptions above.

For two distinguishable detector arms use separate masks $a,c$ with $Q=a^\top P c$. Change one coordinate on each side. The corresponding mixed difference is $h^2P_{ij}$ without symmetrization. A common mask alone would lose the antisymmetric part. At small efficiency the quadratic signal is weak. If each reconstructed $Q$ is within $\epsilon$, the cell error is at most $2\epsilon/h^2$ in the symmetric version and $4\epsilon/h^2$ for two arms. Inferring $\epsilon$ from finite counts needs a measured inverse-response slope or calibrated bracketing intervals.

## 4. Check with recorded coincidences

The [archived photon matrix](../Camera/README.md) supplies two measured delay axes. A virtual mask that misses only the early half in each arm gives a one-pair empty fraction of **0.068168**. Sampling the measured marginals independently gives **0.247105**. This calculation acts on previously selected coincidences.

Group the 800 bins of each arm into ten contiguous bins each. The [replay](results.txt) computes virtual blank probabilities for 121 mask combinations under a synthetic common count law plus a uniform scan. It reconstructs the binned table to within $10^{-12}$ using those exact input probabilities. This tests the algebra and implementation. It is neither a new detector run nor an independent validation of the assumed detector model. The replay also tests 176 additional synthetic symmetric tables at four available efficiency ranges.

A distant receiver that cannot collect both photons with the assumed joint acceptance has a different experiment. That is why the [sky calculation](../Sky/README.md) uses diffuse intensity alone.
