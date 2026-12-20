# How much of the input can a meter keep?

[Illustrated guide](What-a-Meter-Keeps.pdf) · [Original comparison](Observed.md) · [Recoil](Recoil.md) · [Calculation](ParityRead.py) · [Results](ParityRead.txt) · [Lean](Motion.lean)

Suppose someone can see a device's readout, the movement of its casing, or even a stray pulse it has sent out. Can they tell whether two input switches had the same setting? A measurement on a different preparation limits what **any record that can coexist with that measurement** could tell them.

We can see the distinction in a published experiment. Four comparisons give a change in response between 0.9285 and 0.9680, on a scale where 1 is maximal. In the corresponding trials with definite inputs, just reading the two reported bits gives an estimated **51.3% to 53.1%** chance of guessing whether the inputs matched, using the best rule fitted on those same frequencies. Half would be chance. This small excess could include sampling noise. The interesting inference is about **another record**, even one the experimenters did not read. Under the preparation and sampling assumptions below, a record held separately from the readout choice would have a one-sided 95% upper confidence limit of **71.9%** for the same guessing task.

That last number is a bound under a model. No one measured a hidden copy. The spin experiment does not test the gravity of the device.

## 1. A measurement geometry that can be earned

Use two preparation coordinates. The first, $u$, is the strength of the coherent input in one lab. The second, $v$, is the bias toward matching definite labels. Start with two independent binary labels. At the centre every combination is equally likely. At $(0,1)$ the two matching combinations are equally likely, at $(0,-1)$ the two different combinations are equally likely. At $(1,0)$ we prepare one specified superposition and independently choose the other label by a fair coin. Its opposite superposition gives $(-1,0)$. Random mixtures have their usual affine meaning. No distance in physical space enters.

**What makes a circle?** Suppose the accessible set $K$ in this exact two-dimensional family is closed, bounded and convex. Assume the four axis preparations are maximal on their axes. Suppose independent sign reversals and interchange of the axes preserve the set. Give the set one further reversible linear operation of infinite order that stays in the family. Then $K$ is the unit disk.

To prove it use the auxiliary matrix $`J=\int_K xx^{\mathsf T}\,d^2x`$. The axis preparations enclose a diamond of positive area. Reflections kill the cross term and interchange makes the diagonal terms equal, so $J$ is a positive multiple of the identity in the calibrated coordinates. Every reversible linear operation $A$ has $|\det A|=1$ by preservation of area. Changing variables gives $AJA^{\mathsf T}=J$. Thus $A$ is orthogonal. An orientation-reversing orthogonal map of a plane squares to the identity. The infinite-order operation therefore rotates through an irrational fraction of a turn. Its powers are dense on a circle. Indeed among sufficiently many powers two phases are arbitrarily close, and repeating the nonzero difference gives an arbitrarily fine net. Closedness and convexity fill the disk from the unit axis point. A point outside would rotate arbitrarily close to a longer axis point, contradicting maximality. Area here is an integration device in two preparation coordinates. The conclusion concerns the allowed mixtures, without a postulate about physical rulers.

**Where this can fail.** Finite access alone allows the diamond $|u|+|v|\le1$. For signs $o,x$ the probabilities $(1+ou+xv)/4$ are then legal. At the coherent preparation the score $o$ is always positive. At the two parity preparations $x$ tells the parity perfectly. This device has only four outcomes. Finite cyclic symmetries also allow polygons. The extra reversible operation is substantive. No finite data set certifies infinite order. For a finite alternative it suffices to verify a set of unit-radius preparation directions with maximal angular gap $2\gamma<\pi$, including both signs of $u$ at each $v$ in the set. The right side of the disk inequality below becomes $\sec^2\gamma$ by projection onto the nearest tested direction. Those calibrations must hold as preparation identities for the measurement under study.

**The route used for the data.** Quantum preparations give a disk directly. In the axes of [Observed](Observed.md), take $`X=X'_A`$ and $Z=Z_A Z_B$, or interchange the labs. The four-dimensional density matrix is
$$
 \rho(u,v)=\tfrac14(I+uX+vZ).
$$
The two traceless binary operators anticommute. Squaring $uX+vZ$ gives $(u^2+v^2)I$, proving the claim. A realization uses a random spectator sign $b$ and a spin prepared with components $(u,bv)$ along the two chosen axes. The archive supplies the required endpoint preparations under a trusted calibration. We use the quantum disk for the intermediate directions. We have not inferred it from the four endpoints.

Compare the reconstruction literature on [reversible bits](https://doi.org/10.1088/1367-2630/15/5/053040) and [Englert's visibility and which-way inequality](https://doi.org/10.1103/PhysRevLett.77.2154). The purpose here is to apply that type of constraint to two preparations, a measured baseline and a physical momentum. No priority claim is made.

## 2. The record inequality

A score $o$ takes values $+1,-1$. A second record $x$ can be read alongside it. A bounded score can also be randomized to a sign with the same conditional expectation. Require a common, normalized affine measurement for all preparations, with no extra notice of which preparation was used. Retain all outcomes. For a bin $x$ write the joint probabilities as

```math
 p(o,x\mid u,v)=m_{ox}+u\,a_{ox}+v\,b_{ox}.
```

These coefficients need not describe a reversible measurement. Let $m_x=\sum_o m_{ox}$, $`r_x=\sum_o o\,a_{ox}/m_x`$ and $b_x=\sum_o b_{ox}/m_x$. Omit null bins. Positivity at $(-ou,-v)$ for each score and summation imply $u r_x+v b_x\le1$ throughout the disk. Consequently $r_x^2+b_x^2\le1$. For continuous readings use densities relative to their central law, or refine finite partitions. A countable dense set of directions suffices to take the inequalities simultaneously almost everywhere.

Write $d$ for the mean score at $(1,0)$ and $\mu$ for the mean at the centre. Let $P,Q$ be the distributions of the record for equal and unequal inputs. Then
$$
 D=d-\mu=\mathbb E_m r,\qquad m=(P+Q)/2,\qquad b=(P-Q)/(P+Q).
$$
By nonnegative variance and the bin bound,
$$
 \boxed{D^2+\mathbb E_m b^2\le1},\qquad
 p_{\rm guess}=\tfrac12(1+\mathbb E_m|b|)
 \le\tfrac12(1+\sqrt{1-D^2}).
 \tag{1}
$$
The guess assumes equal prior odds. It applies to an optimally chosen readout of a separate quantum memory as long as it can be measured jointly with the score. The output labels may change. A different experiment with an incompatible reading, or a copy made by the input programmer before the agreed input boundary, need not obey it. A constant positive score gives $d=\mu=1$ and tells us nothing about other records. Subtraction matters.

A refinement uses the individual joint bins $(o,x)$. On those bins $a_{ox}/m_{ox}$ has zero central mean. Its covariance with $o$ is $D$. Applying Cauchy–Schwarz and then averaging the squared parity biases within each $x$ gives $D^2\le(1-\mu^2)(1-\mathbb E_m b^2)$. We use the simpler (1) throughout.

**How wide must a visible kick be?** For any scalar function $Y$ of the record with finite second moments, write $\Delta=\mathbb E_P Y-\mathbb E_Q Y$ and $`V=(\mathrm{Var}_P Y+\mathrm{Var}_Q Y)/2`$. Since $\Delta/2=\mathbb E_m[(Y-\mathbb E_mY)b]$ and $`\mathrm{Var}_m Y=V+\Delta^2/4`$, Cauchy–Schwarz gives
$$
 \boxed{ D^2\Delta^2\le 4(1-D^2)V. } \tag{2}
$$
This applies to every linear combination of jointly available currents. It limits how well a pattern can be read in a single run even if many runs give a precise mean shift. For $Y$ the final momentum the variance includes the initial preparation spread. An attempted measurement of the initial momentum could change the input.

The constants are sharp. For signs $o,x$ take probabilities $(1+oc u+xf v)/4$, with $c^2+f^2=1$, and $Y=l x$. Then $D=c$, $\Delta=2lf$ and $V=l^2(1-f^2)$. Both bounds are attained. [Motion.lean](Motion.lean) checks the disk step, finite weighted inequalities, variance conversion, binary equality and selected numerical implications. The physical identification of preparations and records is separate.

## 3. A second look at the silicon archive

Use the [Mądzik et al. processor](https://arxiv.org/abs/2106.03082) and the [Figure 3 archive](https://doi.org/10.6084/m9.figshare.14898978.v1). In each of four settings take the two control circuits from [Observed](Observed.md) with the phase gate on. Add four baseline circuits. In left-to-right order the baseline has prefix empty, GixGix, GxiGxi or GxiGxiGixGix, then Gcz, then the indicated last gate. These prepare 00, 01, 10 and 11 under the ideal pulse convention. Score unequal output bits $+1$ and equal bits $-1$. First take the mean in each circuit, then mix preparations with equal weights irrespective of shot counts. This gives $d$ and $\mu$. For the two-bit record, average the normalized rows 00 and 11 to obtain $P$, and 01 and 10 for $Q$.

| Last gate | $d$ | $\mu$ | $D$ | Guess using both reported bits | $D^2+\mathbb E_m b^2$ | Guess ceiling from $D$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gyi | .96239 | .02770 | .93469 | .51278 | .87468 | .67774 |
| Giy | .91870 | −.03982 | .95851 | .51751 | .92062 | .64252 |
| Gxi | .95531 | .02679 | .92853 | .53144 | .86621 | .68563 |
| Gix | .95443 | −.01356 | .96799 | .52426 | .93978 | .62550 |

Every entry uses observed frequencies as probabilities. In particular the rule for guessing from the two bits is chosen and evaluated on the same counts. The last column is a plug-in ceiling, with no allowance for sampling error. There are **7,729 additional outcomes in 16 new rows**. Including the eight previously used controls gives 11,608 outcomes in this calculation. The union with the earlier study has 40 distinct rows and 19,357 outcomes. These studies overlap.

**Sampling uncertainty.** Condition on row totals and assume independent shots with fixed row probabilities. For a contrast with row weights $w_j$ and sample sizes $n_j$, the one-sided Hoeffding margin at tail probability $\alpha$ is
$$
 \sqrt{2\log(1/\alpha)\sum_j w_j^2/n_j}.
$$
This follows from the range $2|w_j|/n_j$ of each signed summand. Use weights $1/2$ for the two controls and $-1/4$ for the other four. Taking $\alpha=0.05/4$ gives simultaneous lower limits for $D$ of 0.8177, 0.8418, 0.8122 and 0.8517 rounded down. For example Gix then bounds the guessing probability by 76.2% rounded up using the unrounded result.

**A separate pooled inference.** If a single external record has the same two conditional laws $P,Q$ across the four choices, the average $D$ also satisfies (1). The bound holds for each measurement of that external system compatible with all score choices. Use all 24 rows with each weight divided by four, $\alpha=0.05$, and no selection of the best setting. The mean is 0.947429 and its one-sided lower limit is 0.899254 to six decimals. The corresponding guessing limit is 0.718714. This requires a common record before the choice of final readout. The two reported bits themselves depend on that choice. The two confidence analyses are separate.

Preparation error, leakage, a gate depending on the input circuit, readout drift and selection on successful initialization can invalidate the interpretation. This retrospective interval has the stated coverage for the fixed comparison and sampling model. It does not adjust for searching across possible research questions. If the mean score in each row has an additional known preparation bias of at most $\delta$, decrease the lower limit by $2\delta$ and floor it at zero. Arbitrary preparation side information admits a perfect copy. Measurement error describable by the same final instrument is already allowed.

**A direct next experiment.** Randomize the six preparations, include unsuccessful attempts as a registered outcome and use a meter that can retain a variable amount of the input parity. Freeze calibration and decoding before a test set. Record the meter and the score together. Test (1) with a held-out guessing rule and (2) with a separately calibrated mechanical observable. A violation after uncertainty allowances would put the shared preparation geometry or common measurement description in question. The silicon comparison by itself cannot select between theories that share those premises.

**Data credit.** Serwan Asaad and Mateusz Madzik, Figure 3 – Two-qubit GST (2021), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [script](ParityRead.py) selects and reduces their processed counts. Run `python -B ParityRead.py` offline or add `--verify-data` for a bounded read of the source archive. See the [transcript](ParityRead.txt).
