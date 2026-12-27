# A test at two times

Daniel John Murray · Bounded Observer · R294 · 27 December 2026 UTC

[Guide](README.md) · [Proof](Error.md) · [Exact arithmetic](trial.py) · [Cutoffs](trial.txt) · [Alternative clock](half.py)

**Question.** Can a four-position clock both advance reliably and avoid the opposite position halfway through? This test needs a bound on the energy range. It places no restriction on which positions may be coupled.

## Specify the model first

Use four mutually orthogonal readings of the same dimension, filling the whole isolated system. Fix their cyclic order before collecting data. Take one time-independent Hermitian generator over both durations. Its spectral width multiplied by the chosen tick time $T$ and divided by $\hbar$ must be at most $2\pi$. Establish this budget independently. The same four displayed answers on an apparatus with fresh external controls do not establish this premise.

For each trial prepare a uniformly random starting position and the maximally mixed state within it. Sampling uniformly from a complete orthonormal basis there suffices. A single favored hidden input is inadequate. Use fresh preparations and a private random choice of duration, with no duration-dependent changes to the generator. Read the position only at the selected endpoint.

| Random choice | Probability | Count a flag if |
|---|---:|---|
| One full tick | 9/10 | The position fails to advance by one |
| Half a tick | 1/10 | The position is opposite its start |

The run type is sampled independently on each trial. Fixing the exact number of trials of each type would change the tail calculation. Keep every result and specify missing-read handling before the test.

## Why very few flags would matter

Let $p$ be full advancement probability and $r$ the half-time opposite probability. At $B=2\pi$ the two-residue [bound](Error.md) has $s=\pi/4$, $D=1$, $w_2=w_3=7\pi/4$. Its constant $c=\sqrt{4-2\sqrt2}$ exceeds 1.08. The coefficient $H/\sqrt2$ is less than 9 using $\sin(\pi/16)>0.194$. The [code](trial.py) verifies the rational comparisons by squaring positive quantities. Thus

$$
 \sqrt r +9\sqrt{1-p}\ge 0.27 .
$$

By Cauchy–Schwarz the pooled flag probability satisfies

$$
 f=\frac{9(1-p)+r}{10}\ge \frac{0.27^2}{100}=0.000729.
$$

The sharp bound for perfect advance alone would give a much larger floor. The weaker joint bound allows occasional missed ticks.

**Choose one design before the run.** Under ideal independent sampling, 10,000 trials with at most **one flag** reject the combined model at 1%. At the least allowed flag probability the exact binomial lower tail is about 0.0056451. With two flags it reaches 0.0237524. Other preselected options are in [the arithmetic table](trial.txt). Looking repeatedly and reporting whichever design crosses its cutoff would invalidate this rule.

## One explicit tolerance budget

Allow each inspection to miss the chosen time by up to $0.001T$ with the same generator continuing to act. This bound must apply to each selected input and duration. Center $K=HT/\hbar$ so $`\|K\|_{\rm op}\le\pi`$. For any unit input the change in state vector in that phase convention is at most $\pi/1000$ by integrating the evolution. Projection onto the flagged outcomes cannot increase it. Take the direct sum over the randomized trials and starting vectors weighted by square roots of the probabilities. The reverse triangle inequality gives an actual flag amplitude of at least $0.027-\pi/1000$.

If all other preparation and reporting errors together can further lower flag probability by at most $10^{-5}$, the remaining floor exceeds 0.000559. This second allowance is an assumption to calibrate separately. For a **preselected 20,000-trial study**, at most **three flags** then reject at 1%, with lower tail at most 0.0042835. The next count is outside the rule. A uniform conditional lower bound on the flag probability given the past also suffices, by coupling each indicator through a fresh uniform variable. Estimated calibration bounds require their own error allowance.

## A control with a different budget

The eight-state [clock construction](Half.md) has width $7\pi/2$, advances perfectly and never appears opposite at half time. It produces zero flags ideally and fails the narrower-budget test. This is an explicit alternative within finite quantum mechanics. The test can reject the combined restrictions, including the energy bound. It cannot single out the cause, rule out quantum theory, or verify the Bounded Observer programme as a whole. No experimental data were collected.
