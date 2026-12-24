# When the picture costs the observer information

Daniel John Murray · Bounded Observer programme · R89

[Overview](../README.md) · [All times](../Lens/README.md) · [Lean bounds](Witness.lean) · [Numerical construction](check.py) · [Results](results.txt) · [Spin realization](../Device/README.md)

**A detector that sees just a clock photograph and a detector that still has the clock can agree perfectly about every accepted reading. Count the rejected runs as well, and the two can be told apart.** This is a proposed controlled comparison. There are no experimental observations in this note.

## 1 · Fix the task before choosing a detector

Use one copy of the pure, phase-referenced outward [clock](../Clock/README.md) of depth 16. Randomly choose an unannounced setting $s=0$ or $s=1/8$. Require the accepted count to have the binomial distribution one would obtain at $2s$. In both cases this is a change of odds by a factor of four. Here are the relevant probabilities.

| Hidden setting | Raw $p$ | Desired $p'$ | Raw chance of layer 0 | Desired chance of layer 0 |
|---|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 1 |
| 1 | $1/65$ | $1/17$ | $r=(64/65)^{16}$ | $`p_*=(16/17)^{16}`$ |

A single fixed detector outputs failure or a layer from 0 to 16. Allow total variation distance at most $e=0.001$ on the accepted distribution **at each setting**. Maximize the smaller of the two acceptance probabilities. No input label, second copy, timing cue, stored side information or shared cause correlated with the setting is allowed. The counted class sees only the layer and can use arbitrary private randomness. The coherent class can measure the input state before it has been reduced to a layer. Both classes know the design and the two possible preparations.

| Task | Counted optimum | Coherent optimum |
|---|---:|---:|
| All outward times, exact gain 4, minimum over both endpoints by limits | $4^{-16}$ | $4^{-16}$ |
| Two settings, exact conditional distributions | $`(1-r)p_*/[r(1-p_*)]`$ | $0.303537496$ |
| Two settings, tolerance 0.001 | $0.172901733$ | $0.325020515$ |

For the first row see [the endpoint proof](../Lens/README.md). Changing the task to just two times releases a constraint. The optimal two-setting detector will fail to reproduce the requested law at other times. The two rows must never be compared as if the device had been given the same task.

## 2 · The immediate check on raw data

Let $B_i$ include **all** outcomes including failure, conditional only on the preparation $i$. A counted device must obey

$$
B_1=r B_0+(1-r)B_+ .
$$

Here $B_+$ is the outcome law on the positive raw layers. Thus $B_1(A)\ge rB_0(A)$ for each output event $A$. Conversely these componentwise inequalities are sufficient for the ideal pair. Use $B_0$ at layer zero and $(B_1-rB_0)/(1-r)$ at every positive layer.

For $A$ equal to accepted and reported zero, write $Z_i=B_i(A)$. The exact coherent construction below has $Z_0=0.303537496$ and $Z_1=0.115066612$. Consequently

$$
r Z_0-Z_1\ \simeq\ 0.121786025>0.
$$

The sign rules out the fixed counted channel under the preparation and isolation assumptions. The event uses all trials. There is no conditioning on a rare success in this comparison.

## 3 · Best possible after counting

Let $u,v$ be acceptance at settings zero and one. Then $`r u(1-e)\le v(p_*+e)`$ by the event inequality, and $v\le 1-r+ru$. Therefore for either tolerance in the table

```math
u\le c=\frac{(1-r)(p_*+e)}{r(1-p_*-2e)} .
```

Let $L$ be the desired conditional distribution on the positive tail for setting one. At raw layer zero accept with probability $c$, and on success output zero with probability $1-e$, otherwise draw from $L$. At raw positive layers always accept and draw from $L$. Then $u=c$, $v=1-r+rc\ge c$, and the accepted zero masses are $1-e$ and $`p_*+e`$. Both total variation errors equal $e$. This proves optimality even against any randomized processing of the recorded layer.

## 4 · Best possible with coherent access

For two input vectors the magnitude of their inner product is at most the sum of square roots of the products of outcome probabilities. Insert the positive measurement effects summing to identity and apply the triangle inequality and Cauchy–Schwarz to each effect. Here the input overlap is $F=\sqrt r$. Combining positive layers into one outcome can only increase the sum by Cauchy–Schwarz.

For the accepted distributions the zero probabilities satisfy $b\ge1-e$ and $`d\le p_*+e`$. Since $b>d$, the two-outcome overlap $\sqrt{bd}+\sqrt{(1-b)(1-d)}$ is largest when the two are closest. This follows by writing each as the squared cosine of an angle in $[0,\pi/2]$. Thus the overlap is bounded by

```math
G=\sqrt{(1-e)(p_*+e)}+\sqrt{e(1-p_*-e)} .
```

Writing $q=\min(u,v)$ and including failure gives

```math
F\le\sqrt{uv}\,G+\sqrt{(1-u)(1-v)}
\le1-\tfrac{u+v}{2}(1-G)\le1-q(1-G).
```

The upper bound $q=(1-F)/(1-G)$ is attainable. Choose the two conditional laws with the displayed extremal zero probabilities and common tail shape $L$. Construct two real unit output vectors by taking the square roots of these probabilities times $\sqrt q$ and appending the same failure amplitude $\sqrt{1-q}$. Their inner product is $F$. The map taking the two input rays with positive inner product to these outputs is an isometry on their span since their Gram matrices agree. Extend it to a measurement on the rest of the space. Reading the output index realizes the optimum.

This is an application of known probabilistic separation of two states. [Chefles and Barnett](https://arxiv.org/abs/quant-ph/9808018) The count restriction, tolerance, endpoint law and proposed comparison specify which question is being tested here. [Lean](Witness.lean) proves the counted ceiling below 0.173 and coherent ceiling below 0.326 from their scalar inequalities, plus the raw event implication. The exact extrema and achievability are written arguments. [Python](results.txt) constructs a complete measurement and checks its action.

## 5 · Proposed blinded experiment

The minimum signal can be two-dimensional. Compress the two probes to $|0\rangle$ and $\sqrt r|0\rangle+\sqrt{1-r}|1\rangle$. Their Gram matrix is unchanged. In this encoding the raw distinction is zero versus positive. On a positive count an independent random draw can recover the correct positive tail. For $e=0$ a three-outcome device suffices. Map these two vectors to

```math
(\sqrt q,0,\sqrt{1-q}),\qquad
(\sqrt{q p_*},\sqrt{q(1-p_*)},\sqrt{1-q}).
```

A three-mode unitary can be obtained by mapping the two orthonormalized input vectors to the corresponding output vectors and completing the basis. Read zero, positive or failure. If needed, split the positive output using $L$. The two-dimensional version tests the two-state information distinction only. It cannot establish that a physical 16-stage clock saturated a speed bound.

**Protocol.** Before examining data, fix the two settings, event $A$, sample sizes and a detector independent of the hidden preparation. Use fresh independent preparations and randomize the order of settings and calibration trials. Keep labels inaccessible to the detector, including launch time, intensity, source ports, electronics and auxiliary records. Count every scheduled trial, including loss and missing clicks. Predefine a rule for multiple clicks. A side channel can also violate the inequality. Audit isolation and compare to deliberately dephased inputs and a physical count-first control, using exactly the same downstream decision rule. Retain the full joint count table by setting, including all failures. Inspect the entire accepted histogram separately if claiming the requested accuracy.

**Conservative test with calibration.** In separate raw measurements let $r_0,r_1$ be each setting's chance of a zero raw result. A fixed counted channel with response $k$ at zero satisfies $Z_0\le r_0 k+1-r_0$ and $Z_1\ge r_1 k$, hence

$$
Z_1\ge r_1\max(0,Z_0+r_0-1).
$$

Use 12,000 trials per setting in each of the raw and detector arms, 48,000 in total. For each of the four frequencies take one-sided bounds at offset 0.02, lower for $r_0,r_1,Z_0$ and upper for $Z_1$, clipped to $[0,1]$. Reject only if the lower right side exceeds the upper left. Under independent stable Bernoulli trials the family error is at most $4e^{-2(12000)(0.02)^2}<0.000271$. For completeness, the centered Bernoulli log moment generating function has second derivative equal to a tilted Bernoulli variance, at most $1/4$. Its value and slope vanish at zero. Integrate twice, multiply independent moment bounds, apply exponential Markov at parameter $4(0.02)$ and sum the four tail bounds.

At the ideal expected frequencies the margin after these offsets is about **0.0653**. This is a design calculation, not a measured significance or a power guarantee. The sample size tests the event inequality. It does not certify conditional TV accuracy of 0.001. Detector drift, channel changes across arms or leaked labels compromise the interpretation. A successful experiment would challenge the specified count-only representation. Standard quantum mechanics supplies the coherent prediction.

Run `python -B protocol.py` for [design checks](protocol.txt). To score real counts under this fixed design use `python -B protocol.py --counts /path/to/counts.json` with a JSON object containing the four integer event counts `r0`, `r1`, `z0`, `z1`, each out of exactly 12,000 launches. [Scoring code](protocol.py) cannot verify blinding, arm sizes, independence or stability.
