# Counting a hidden boundary from one station

Working note and fully local model checks · 19 December 2026

Read the PDF first. For the next research branch, go directly to pp. 6–7. The question is whether an observer can choose the next observation from what it already knows. A memory of every previous single-excitation response can leave that choice unresolved.

## Reproduce

Run in this directory using ordinary Python 3.10+ without optimisation. The checked environment was Python 3.12.14. No network, credentials, accelerator, third-party library or quantum hardware is required. Choose new output directory names if repeating.

    python check.py new-results
    python choices.py
    python trials.py
    python menu.py new-results/shell-checks.csv new-cases
    python score.py always-wait.csv

The first command runs exhaustive checks and can take a few minutes. Only Python's standard library is used for the calculations. The supplied logs and tables in confirmed and experiments are outputs. Exact tables use rational arithmetic. The displayed percentages and score summaries are rounded. Rerun using the tested Python version for the same seeded choices.

- echo.py propagates door states with integer numerators and implements a separate trace expression for the 14-site family.
- recover.py infers a cut from five exact local readings. It assumes the hypotheses of the theorem. A valid-looking result cannot certify those premises.
- shells.py groups labelled arrangements into coloured paths and cycles. The degree bound ensures these are all possible components. L, R and shared membership are distinguished, with extra colours for missing edges. Additional wiring outside the ball cannot affect any of the five readings.
- check.py verifies the original obstruction, two-excitation result, exhaustive shells, 80 frozen masks and counterexamples. It tests the local decoder against a graph-distance count. A separate failure at d=7, printed in final-checks.txt, illustrates why the relaxed degree bound is stated only at d=5.
- choices.py evaluates the two pairs of maps in Section 5. trials.py computes the binomial tails on the original map. menu.py builds the separate decision exercise of Section 6. score.py checks submitted choices.

## The decision exercise

Each item offers two possible maps with equal prior probability. Pick one of two binary measurements to maximise the absolute probability difference between the maps. Both measurements cost one trial. This is the optimal one-trial binary classification objective with equal priors. No physical device is involved.

1. **pair** — Start with one excitation on each connected root door and ask whether both return to those doors together at tick five.
2. **wait** — Start with one excitation in the equal superposition of all five root doors. At tick six project onto the same superposition.

In both maps the root is vertex 0. All connected doors are indexed in increasing neighbour order, followed by walls. Each site has five doors. The meeting applies 2J/5 minus the identity to exactly one excitation at a site. It fixes every other local sector. Each ordinary link then swaps its two incident door bits. Walls stay in place. The observer can reset the experiment. Score probability separation, without drawing an outcome.

For a demonstration pass only one of the two following files to a participant. Withhold the solutions and other files until forecasts are committed. Treat the IDs only as bookkeeping, never as features, and remove or randomise them if scoring a model. The tasks and keys have been generated together. This set is unsuitable for a claim of independent scientific performance.

- experiments/history-only.json contains the five launch columns, each giving ticks 0 through 5 and the five returned amplitudes at each tick. Each exact history occurs for multiple possible exterior arrangements. A response can explicitly explain the ambiguity. For forced-choice scoring require one common policy per identical record. The scoring script does not enforce blinding.
- experiments/candidate-pairs.json gives both possible maps as lists of undirected edges. It adds the information needed to compute the event probabilities. This is the informed comparison. No model has been tested on either version.
- experiments/answers.csv is the key. The four probabilities are exact fractions. shared_left and shared_right indicate whether the generator permitted several outward links to meet at the same exterior vertex. Distinct labelled ordered pairs are counted once. This sampling is constructed and deliberately selects ambiguous initial histories.
- always-wait.csv illustrates the expected submission format and supplies the strongest fixed-action baseline. It has columns id,choice. Submit every case exactly once.

## What to try next

Generate fresh pairs in which the first record fits at least two causal models. Have the agent predict the outcomes under each candidate before measurement. Include cases where no available measurement helps, and charge for delay, a second excitation and access to a map. Compare with an explicit model-based design rule, extra memory alone and always waiting. Require a separate preregistered validation on unseen cases before making any comparative AI claim.

## Provenance

The motivating model and original single-excitation example come from Daniel John Murray's [Bounded Observer](https://github.com/thantiklermcirony/bounded-observer/blob/4753353cbbaead0b7f61842c146f1b14f03e9bf1/observatory/echo/README.md). The question about independent physical measurements is [Kind 5, item 11](https://github.com/thantiklermcirony/bounded-observer/blob/4753353cbbaead0b7f61842c146f1b14f03e9bf1/papers/from-inside-2026-12-17/WHAT_IS_LEFT.md). This draft is AI-assisted and awaits outside review. The theorem is a claim about a specified walk. It does not establish an empirical law, a physical theory of gravity or a requirement for consciousness.

The editable manuscript is local.tex, proof.tex and decision.tex. Build local.tex with pdfLaTeX using the included vector two-stations.pdf. Only optional figure regeneration with figure.py needs ReportLab.
