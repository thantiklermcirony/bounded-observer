# Can a weak route return a whole message?

**Daniel John Murray · The Bounded Observer · R261 · 27 December 2026 UTC · Ongoing research**

[Try the three experiments](index.html) · [Reproduce the work](Checks.md) · [Selected Lean proofs](Record.lean)

A link reaches further in one tick than the main wave can travel. If someone waits long enough and saves every arrival, can they recover what was sent? A concrete model gives a quantitative answer. The fastest path gets through. Even a perfect receiver may learn almost nothing.

## Start with the moving receiver

Launch a single excitation with two possible internal directions. A receiver starts four sites ahead and moves away at half a site per tick. The main wave moves at up to 0.4 sites per tick. A direct path can move at one. It catches the receiver in eight ticks.

The probability that **anything** is collected in this experiment, over the entire future, is at most $1/16384$. Even exploiting silence, a receiver deciding between two equally likely messages cannot exceed about 50.0031% correct. The proof applies to a specified class of local scattering rules. For a particular constant rule we also calculate the leading probability for the hardest and easiest inputs. At large distance each extra site divides both by about sixteen.

| Question | Result | Paper |
|---|---|---|
| How much can ever cross a receding cut? | At most $`4\,16^{-L}`$ for a source at depth $L$ under the stated coin constraint | [Lifetime bound](Walk.md) |
| Could the exponential scale be an artefact of the estimate? | Both extremal inputs have that exponent. Their polynomial factors differ. | [Signed moments and leading constants](Rates.md) |
| How much can escape with free internal mixing and fresh outputs? | Exact optimum over all input directions, with a construction using two directions at a time | [One-pass transfer](Ports.md) |
| What if each wave can return? | Equal contact strengths can produce full transfer, exact cancellation or a small irreversible record | [Feedback](Feedback.md) |

## What this changes

The earlier finite studies distinguished a programmed launch, all possible inputs and the information available to different receivers. R260 used a genuine causal barrier in a prescribed collapse. Here the barrier leaks. The calculation distinguishes existence of a path from its ability to carry a reliable unknown message. For the optimal fresh-output device, keeping the arrival phases permits exact recovery whenever the receiver detects the excitation.

These are three different setups. A final snapshot of energy in a wave simulation does not supply per-contact probabilities, and a receiver who absorbs a wave changes its later motion. The clean comparison for another proposed dynamics is to specify the source, collect the complete output map under a stated receiver protocol and examine its smallest and largest singular values under a physically justified normalization.

No temperature measurement, gravity law, evaporation mechanism or empirical discovery follows from these models. A physical source may be driven repeatedly, and a temporary boundary may disappear. The theorem presupposes the prescribed receding cut throughout the measurement.

[Verification scope](Checks.md) · [Inventory](SHA256SUMS.txt)
