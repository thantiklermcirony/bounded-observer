# IDA · When can one more measurement improve a decision?

[IDA programme](README.md) · [Everyday prompting](headband.md) · [Clinical proposal](clinical.md) · [Sound or quiet](https://thantiklermcirony.github.io/bounded-observer/ida-return.html)

**[H]** In a specified setting, a frozen rule that can see one extra record improves a later, independently scored outcome by more than a declared margin over the strongest eligible rule without that record, after charging for measurement and action. The claim concerns one outcome, horizon, decision set and target population. For an individual the target can be future eligible occasions for that same person.

This is a mathematical proposal with synthetic checks. It supplies no evidence of benefit in people. It needs no claim about awareness, brain state, hyperbolic geometry or a universal recovery law.

## What IDA already distinguishes

Source paths below start at the Bounded Observer repository root.

- `docs/2-state.md` lines 14–18 and 39–50 define sufficiency across admissible futures and discuss measurement error. A reproducible difference in the future distribution of one outcome under one choice can refute sufficiency. Agreement for that outcome cannot establish full sufficiency.
- `branches/ida/README.md` separates the current instrument from the open action question. `apps/ida-live/docs/IDA_EVOLUTION.md` lines 35–44 and 103–126 distinguish reading from acting. A useful treatment interaction can escape a preliminary screen based on predicting one common future.
- `apps/ida-live/docs/GATE.md` lines 8–36 score answers to attention probes. Its AUC criterion is specific to that task. Passing it would leave recovery, causal benefit and the value of curvature open.

## One decision and two different quantities

Let B contain everything a strong comparator can use at decision time, including permitted history, prior actions, costs, time and signal quality. Z is the proposed extra record available by **that same time**. Both are noisy observations. For each abstract choice a in {0,1}, let Y(a) be the later outcome under that choice, higher being better, and U(a) that outcome less any action cost in the same units. Assume bounded utility. Use the same future scoring rule in both cases.

Choose an outcome that can be scored without reading the controller’s signal or its choice. Independence here means **a separate criterion**. Statistical dependence on the signal is precisely what prediction tests. A claim about lasting recovery needs a corresponding later measure of function. A smoother trace, a drift toward a fitted reference or a good score while assistance continues supports a narrower statement.

### Read

Write mₐ = E[U(a) | B,Z] and bₐ = E[U(a) | B]. For each action, the best mean squared prediction error using B falls by Gₐ = E[(mₐ − bₐ)²] on adding Z. Expand the squared error and condition on B,Z to cancel the cross term. For a binary outcome with zero costs this is a Brier score gain. Define G = (G₀ + G₁)/2 by giving each action equal weight. This compares predictions **within actions**. Pooling records while hiding the action changes the question.

### Act

Assume recording Z leaves the choices, their timing and potential outcomes unchanged. Initially take Z to be free. Put τ = m₁ − m₀. The best expected utility available with the extra record exceeds the old optimum by

    Δ = E[max(m₀,m₁)] − E[max(b₀,b₁)]
      = ½ E[|τ| − |E[τ | B]|]
      = E[min(E[max(τ,0) | B], E[max(−τ,0) | B])].

The first identity uses max(x,y) = (x+y+|x−y|)/2 and the tower property. The last one splits positive and negative advantages. Thus **Δ is positive exactly when both signs occur with positive conditional probability at the same B, on a set of B values of positive probability**. Ties alone cannot help. For finitely many choices the equivalent zero-gain condition is that a B-only maximiser remains optimal almost surely after seeing Z.

There is a sharp check connecting the two questions. Put δₐ = mₐ − bₐ. By the triangle inequality, Cauchy–Schwarz and (x−y)² ≤ 2(x²+y²),

    0 ≤ Δ ≤ ½ E[|δ₁ − δ₀|] ≤ ½ √E[(δ₁ − δ₀)²] ≤ √G.

A gross gain d requires G ≥ d². These are **oracle** values, attained with exact conditional means. The difference between the scores of two fitted predictors gives no such upper bound. A weak learner can miss available information or make the baseline look worse.

With a constant measurement cost c the net oracle gain from always measuring is Δ − c. If the decision to measure may depend on B, buy the record only where the conditional minimum in the last expression for Δ exceeds c. If measurement changes the situation or delays a choice, compare the complete strategies including acquisition. The free-information identity cannot price that change.

## Exact counterexamples

In each synthetic world B is constant and Z takes two equally likely values. Entries are probabilities of later success with no costs. All rows use the same scoring scale.

| World | m₀ across Z | m₁ across Z | G₀ | G | Δ |
| --- | --- | --- | ---: | ---: | ---: |
| Prognostic only | .2, .6 | .4, .8 | .04 | .04 | 0 |
| A common future misses the switch | .5, .5 | .8, .2 | 0 | .045 | .15 |
| Symmetric switch | .2, .8 | .8, .2 | .09 | .09 | .30 |

- In the first world, choice 1 wins everywhere. In the second, predicting choice 0 cannot reveal the value of adapting. In the third, averaging both actions equally gives .5 at each Z. Ignoring the action erases the distinction. The upper bound is attained.
- If the second world reports the wrong Z with independent probability .2, its best gain falls to .09. At .5 it vanishes. With perfect Z but the learned rule reversed, the rule scores .35 against .50 for a fixed choice. More available information need not improve a fitted controller.
- If all records use choice 0, reversing the two entries under choice 1 in the second world leaves the complete observed law unchanged and reverses the useful decision. Replacing both by .5 removes all value. No amount of such recording can settle the action claim.
- Suppose a fixed latent level is measured with independent errors of mean zero. Selecting a low first reading produces a higher expected second reading even if nothing changes. A controller that directly raises its own displayed score can also leave Y unchanged. Both cases defeat a before/after trace as evidence of recovery.

The following exact arithmetic check passed on all 14,641 tables with entries in tenths, constant B and two equiprobable Z values. The general proof is above.

```python
from fractions import Fraction
from itertools import product

for values in product(range(11), repeat=4):
    a, b, c, d = (Fraction(i, 10) for i in values)
    gain = (max(a, c) + max(b, d) - max(a + b, c + d)) / 2
    G = ((a - b)**2 + (c - d)**2) / 8
    assert (gain > 0) == ((c - a) * (d - b) < 0)
    assert gain >= 0 and gain**2 <= G
```

## A falsifiable comparison

1. **Freeze the question.** Specify B, Z, the timestamp, admissible choices, separate outcome, horizon, costs, target occasions, missingness rule and meaningful margins before scoring. If Z is computable from B it can improve a restricted model’s efficiency, but its oracle information gain is zero. Compare feature maps on identical inputs and budgets.
2. **Check reading on untouched groups.** Compare static, time/quality, lagged-history and simple return-curve models with and without Z under each supported action. Exclude future-derived normalisation, overlapping outcome windows and tuning on evaluation sessions. Hold out later sessions for personal claims and entire people for transfer. A fixed session count alone gives no precision guarantee.
3. **Check decisions directly.** Score frozen rules on identical synthetic worlds with known potential outcomes, including the nulls above. Compare the best fixed choice, a strong B-only rule, a schedule matched for cost and a replay that preserves action frequency but breaks its link to Z. A replay comparison alone can confound timing and distribution shifts. Charge for measurement, errors, delays and abstentions. Count every eligible occasion under each rule.
4. **Separate identification from fitting.** The value identity needs no action assignment model. Estimating it from logs requires consistently defined choices, overlap and exchangeability conditional on recorded pre-choice information, or another justified causal design. Matching noisy signals cannot establish these. For repeated decisions with carryover, compare whole policies from a common starting distribution. Per-step gains need not add.
5. **Call the result within scope.** For each frozen comparison report a dependence-aware interval for the paired mean improvement. A lower bound above the margin supports the claim. An upper bound at or below the margin rules out that target for this rule and setting. Otherwise the result is unresolved. Address multiple comparisons and selection. For binary outcomes, bound missing results both ways before claiming benefit.

No latent-state reconstruction, exact matching, common geometric chart, Markov dynamics or statistical independence of adjacent samples is required by the decision identity. A successful comparison would establish a specific useful decision under the tested conditions. It would leave mechanism, wider applicability and subjective experience open.
