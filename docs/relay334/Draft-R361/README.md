[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/README.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# How much can the observers verify from inside?

**Daniel John Murray · Bounded Observer · R361 · Review draft · 29 December 2026**

[Programme through R360](../../../papers/relay-2026-12-29/Programme-overview-R360.md) · [Previous study](../../../papers/relay-2026-12-29/Inside-R360/README.md) · [Manifest](../../../papers/relay-2026-12-29/Draft-R361/SHA256SUMS.txt)

Two people separately answer questions chosen by their equipment. Their answers agree in the distinctive pattern predicted for a quantum pair. How can they exclude a shared advance plan if the same equipment also chooses the questions?

**Read [the physical comparison](Path.md) and [the proposed test](Trial.md) first.** Each laboratory sometimes lets two paths recombine, sometimes reverses one sign, and sometimes records which path was taken. Those three choices connect two apparently separate questions. How well could the past predict the questions? How often could a pair of local devices win using only that past?

At the ideal quantum score, a sum of local audit defects below 0.0279160058 to rounding rules out the specified separable explanation. At the exact boundary a shared plan reproduces the entire conditional answer table. The intervention itself must be protected. A [device told about the audits in advance](ContactClock.md) can imitate even flawless records.

## Read in order of dependence

| Question | Finding and limits | Checks |
|---|---|---|
| [What can a shared past fake?](Path.md) | A sharp inequality for two physical selectors. [The full curve](Frontier.md) includes a change to unequal biases. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/path_check.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/path_check.txt) |
| [Which records count?](Trial.md) | A prospective 48,000-launch rule. Every launch counts. Under its stated null the chance of false rejection is below 48 per million. | [CSV scorer](../../../papers/relay-2026-12-29/Draft-R361/score.py) · [Synthetic checks](../../../papers/relay-2026-12-29/Draft-R361/score.txt) |
| [Where do the controls come from?](Support.md) | Exact capacity for distinguishable mode histories and sufficient energy bounds for guarded selectors. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/support.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/support.txt) |
| [Can a clock certify isolation?](ContactClock.md) | An autonomous construction works at marked ticks. A different preparation can reproduce the visible records. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/contact_clock.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/contact_clock.txt) |
| [How much contact might remain?](Leak.md) | A lower bound with a budget for contact after question generation, for specified instruments. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/leak.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/leak.txt) |
| [What if the shared past predicts part of the question?](Bias.md) | A separate model of classical prediction with sharp examples. Individual fairness is insufficient. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/bias.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/bias.txt) |
| [Can a device save correlations for later?](Cost.md) | A sequential test with retained quantum memory and charged preparation. Requires uniform protection on product inputs. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/cost.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/cost.txt) |
| [What if both devices receive a whole list?](Many.md) | An exact global preparation cost. Bounded interaction rank forces a cost growing with list length even for imperfect mean scores. Requires fresh independent strings. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/many.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/many.txt) |

## What carries over to the gravity question?

A measurement may accidentally remove the very difference it seeks. A proposed local rule for empty energy also needs to survive changes to the network that leave local counts intact. These are separate tests of **specified** network models. They provide no derivation of a gravitational law.

| Question | Finding | Checks |
|---|---|---|
| [Can local weights remove all sensitivity to shape?](Flat.md) | Two flat periodic networks with identical degree lists have different total energies. | [Intervals](../../../papers/relay-2026-12-29/Draft-R361/flat.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/flat.txt) · [Matrix check](../../../papers/relay-2026-12-29/Draft-R361/torus.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/torus.txt) |
| [What about fixed periods?](Fixed.md) | Moving two identical defects changes the plain energy for every positive degree weight. Cancellation by signed fields remains open. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/fixed.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/fixed.txt) |
| [Which source was applied?](Response.md) | A compensated disturbance has zero mean response for all whole-network observables. A covariance separates it from a local disturbance. | [Calculation](../../../papers/relay-2026-12-29/Draft-R361/response.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/response.txt) |
| [What is uniform under corner weighting?](Wilson.md) | A return probability controls the second moment. The proposed one-percent slope bound fails on a seven-site three-sphere. | [Certificate](../../../papers/relay-2026-12-29/Draft-R361/join.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/join.txt) · [Other checks](../../../papers/relay-2026-12-29/Draft-R361/wilson.py) · [Results](../../../papers/relay-2026-12-29/Draft-R361/wilson.txt) |

## Formal boundary and reproduction

The 28 Lean statements include supporting lemmas. The physical premises, optimal constructions, general entropy estimates and network proofs are on paper. No measured data, independent experimental replication, or claim of an entire theory follows.

| Compile in order | Number | What Lean checks |
|---|---:|---|
| [Path](../../../papers/relay-2026-12-29/Draft-R361/Path.lean) · [Report](../../../papers/relay-2026-12-29/Draft-R361/Path-log.txt) | 10 | Path vectors, Boolean responses and the mixed inequality. |
| [Reserve](../../../papers/relay-2026-12-29/Draft-R361/Reserve.lean) · [Report](../../../papers/relay-2026-12-29/Draft-R361/Reserve-log.txt) | 6 | Capacity and energy implications. |
| [Trial](../../../papers/relay-2026-12-29/Draft-R361/Trial.lean) · [Report](../../../papers/relay-2026-12-29/Draft-R361/Trial-log.txt) | 9 | Conditional mean to adaptive finite-tree false rejection bound, including the numerical cutoff. |
| [Weighted](../../../papers/relay-2026-12-29/Draft-R361/Weighted.lean) · [Report](../../../papers/relay-2026-12-29/Draft-R361/Weighted-log.txt) | 3 | Discounted tree bound with the node inequality and event discount as premises. |

From this folder, run any Python file with Python 3.11 and assertions enabled. With no arguments it reproduces the matching text report. NumPy 2.3.3 was used. The scorer, fixed-period, flat-interval and response calculations use only the standard library. Each script is standalone except torus.py which uses flat.py. Small differences in numerical libraries can change final digits.

For a clean formal replay, use the [reference project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal) with its Mathlib dependencies available. From that project set DRAFT to the absolute path of this folder, then run the following in a POSIX shell. The temporary directory takes the build products.

```sh
set -eu
build=$(mktemp -d)
export LEAN_PATH="$build${LEAN_PATH:+:$LEAN_PATH}"
for n in Path Reserve Trial Weighted
do
  lake env lean -j3 -DwarningAsError=true -R "$DRAFT" -o "$build/$n.olean" "$DRAFT/$n.lean" > "$build/$n-log.txt"
  diff -u "$DRAFT/$n-log.txt" "$build/$n-log.txt"
done
```

Keep the sibling studies when following local links. The research copy contains no private field records. Numerical results here are mathematical tests of models. The test design has yet to be implemented on a physical apparatus.
