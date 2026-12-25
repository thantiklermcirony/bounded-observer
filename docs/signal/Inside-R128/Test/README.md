[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Test/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can we predict the fifth setting from the lamps alone?

**Follow-up.** [Reuse three loads](Triangle.md) to remove the between-setting gain drift under a matched transfer assumption. A floating weak slot restores the ambiguity.

**Daniel John Murray · Bounded Observer R128 · 25 December 2026 · Synthetic challenge**

[Forward cell](../Cell/README.md) · [Nine readings](../Ladder/README.md) · [Curvature law](../Scale/README.md) · [Full run](../../../../papers/signal-2026-12-25/Inside-R128/Test/bridge.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R128/Test/bridge.txt)

**Yes, under a specified model of the controls.** This test starts with 45 simulated lamp probabilities, only nine per background. The inverse step receives the count labels, equally spaced setting labels, error budget and an angle range. It never gets the absolute background, angle, preparation or readout coefficients. The simulated data were designed using the square root, so recovering it here checks the proposed experiment. No measurement of nature has been made.

## Make the example realizable in the stipulated cell

Use $u_i=1+i/2$ for $i=0,\ldots,4$. Choose $\alpha=1/5$ and $\beta=6\sqrt2/J$ for a leading angle $\theta_i=1.2u_i^{-3/2}$. For every tested explanation require $0<|\theta_i|<\pi/2$. In the cell an independently warranted bound $0<|\alpha\beta|\le0.1$ suffices. An integer ladder cannot verify this branch for an unknown rival.

Let $X$ swap the meter states and $S$ flip the memory conditional on meter 1. Use tag $\tau=\pi/2$, preparation generator $\pi X/4$ followed by zero, then the echo, then generators $-\pi X/4$ and $\pi(I-S)/2$. Read the memory 1 projection. The preparation and its undo convert the phase into meter amplitude of magnitude $|\sin(\pi/(2\sqrt{u_i}))\sin(n\theta_i)|$. The conditional memory flip has success probability $\sin^2(\pi/(2\sqrt{u_i}))$ on that branch. The ideal central probabilities are therefore

```math
 y_{in}=\sin^4\!\left(\frac{\pi}{2\sqrt{u_i}}\right)\sin^2(n\theta_i).
```

All the ordinary generators are fixed across settings. The sensitivity of the readout drops to about 39% of its original value, an effect the inverse procedure must tolerate. Use the matched reverse controls at the far end. With $L=2^{28}$ and mismatch at most $10^{-7}$, the full stationary calculation bounds the error in probabilities by $10^{-5}$.

## Predict, then try to break it

Allow $10^{-4}$ total error in each probability, including the stationary error. Any observation within this tolerance of the ideal, and any rival fitting that observation to the same tolerance, can differ by up to **twice** the tolerance. Add one part per million for representing the ideal centres. The script works with this wider box. The result therefore covers every joint perturbation inside the two budgets. For the fifth row we compute its interval separately and compare only after forming the prediction from the earlier rows.

| Setting | Admissible angle magnitude in radians, outer bounds |
|---:|---:|
| 0 | 1.199896 to 1.200105 |
| 1 | 0.653092 to 0.653303 |
| 2 | 0.424098 to 0.424429 |
| 3 | 0.303294 to 0.303863 |
| 4, original | 0.230467 to 0.231411 |
| 4, changed | 0.242561 to 0.243438 |

For a square root, $z_i=|\theta_i|^{-2/3}$ is affine. Hence $z_4=(4z_3-z_0)/3$. Using only the outermost two training rows predicts **0.230697 to 0.231183 radians** after transforming back, with outward rounding. The original test row is compatible and the changed one is excluded. Every point in the changed row follows a new harmonic trace with angle 0.243.

Over all five original rows, every fit in the [power family](../Scale/README.md) has $`0.65<x<0.68`$, so the generator power satisfies $`0.4615<p<0.5295`$ using $p=2-1/x$. A logarithm ($x=1/2$) fails. With the changed row, at $x=0.68$ one triple requires an increase and another requires a decrease. By monotonicity the entire family, including its exponential limit, fails. Either the law or one of the measurement assumptions would need revision. These are conservative exclusions using outer intervals, with no claim that all surviving parameters correspond to realizable instruments.

## How to fool the whole comparison

A logarithmic generator with a different affine background can give nominal angles

```math
 b_i=\frac{1.2\,(0.973)}{(1+0.32i)^2}.
```

Give the sensor a setting-dependent multiplier $d_i=\theta_i/b_i$. Then **every** original angle, and thus every ideal lamp probability with the same readout coefficients, is copied exactly. The script checks $1/1.029\le d_i\le1.029$ by squaring positive rational expressions. With drift bounded instead by a factor 1.025, even the widened angle intervals rule out a logarithm. The two numbers bracket a vulnerability for this example. They bound each multiplier relative to its common calibration. The change between extreme settings can be larger.

This imitation concerns the response and unknown readout model. It is not a second construction of the full gravitational cell. In addition, arbitrary count-dependent changes can fake the oscillation itself. A check of the background increment and common product of load gains by a genuinely different route is the next physics requirement. Forcing a preferred answer by assuming those controls perfect would miss the point of this exercise.

## Precision has a price

The calculation uses integer interval bounds for the harmonic constraints, rational Taylor bounds for cosine, checked rational powers and outward checks on inverse angles. The angle limits are computed by the [ladder script](../../../../papers/signal-2026-12-25/Inside-R128/Ladder/check.py). The fit is certified by transformed intervals, with the same criterion as the independent five-setting example in [Scale](../Scale/README.md). That example uses different backgrounds. The numerical error budget is deterministic. No assumption of independent errors enters it.

If one separately assumes independent identically prepared Bernoulli trials within each setting, a sufficient simultaneous 95% design by Hoeffding and a union bound is
$$
 N=\left\lceil\frac{\log(2\cdot45/0.05)}{2(\eta-10^{-5})^2}\right\rceil
$$
per entry. The fine budget $\eta=10^{-4}$ costs more than 20 billion trials. **For the simpler question of excluding the stable logarithm**, rerunning all five fits at $\eta=0.005$ still excludes it, reducing the sufficient count to 150,513 per entry or 6,773,085 total. These counts are conservative. Repeated looks at the same stationary record are not independent trials. Nothing here builds the reset, preparation or gain verifier for that many trials.

## Related techniques

[Robust phase estimation](https://arxiv.org/abs/1502.02677) and [spectral quantum tomography](https://arxiv.org/abs/1904.00177) already recover rotation or spectral information despite imperfect preparation and measurement. Here the particular questions are whether the finite stationary cell supplies the needed harmonic structure, how to test all counts simultaneously and which background laws survive when a common gain is unknown. A classical oscillator with a suitable readout can pass the harmonic test too.
