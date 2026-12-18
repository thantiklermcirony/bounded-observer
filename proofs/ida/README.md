# IDA · What can a record tell us?

[IDA research branch](../../branches/ida/README.md) · [All 28 declarations](../ida.md) · [Local verification](../receipts.md) · [Workflow](../../.github/workflows/echo-proof.yml)

**Three questions need three different assumptions.** Does the extra record change the best decision? Can two readings identify what happens next? How long can a conclusion drawn from follow-up hold? These conditional results sit outside the programme ledger.

## When is a measurement worth taking?

Start with occasions that look identical to the baseline observer. A new measurement separates them into groups. For each group take the mean utility of option 1 minus that of option 0, weighted by the group's share. Use common integer units. Assume observing the extra information leaves the options and outcomes unchanged.

Suppose the two weighted advantages are +3 and −3. Either fixed choice gives the same total. Choosing separately gains 3. If the baseline already distinguishes those groups, the extra gain is zero.

- [The exact gain](IDAGain.lean#L41) is the smaller of the total positive advantage and the magnitude of the total negative advantage. [Both signs must occur within a baseline group](IDAGain.lean#L84).
- [A fitted rule wins](IDAGain.lean#L149) only when that gain exceeds the measurement cost plus the advantages lost on mistaken choices. The proof takes the true group advantages as inputs. How to estimate them from noisy records is a separate problem.

## What fixes the next reading?

Suppose the present excess is the sum of fast and slow components. Under quiet, each component retains a fixed fraction of its value per step. [Known positive, ordered rates](ReturnModel.lean#L33) determine both components from two exact readings. The calculation uses rational arithmetic.

**Try previous 10, present 6.** With rates 0.4 and 0.8, components 2 and 4 predict 4 next. With rates 0.5 and 0.7, components 2.5 and 3.5 predict 3.7. [Both fit](ReturnModel.lean#L79). Even knowing the quiet forecast can leave [opposite action effects](ReturnModel.lean#L90) when the rates coincide.

For distinct rates the proposed action rule adds a fixed cost and removes a fixed fraction of the slow component. [Eliminating that component](ReturnModel.lean#L61) shows that, at fixed parameters and current value, identical quiet forecasts force identical effects. This restriction comes from the chosen model. The calculation supplies no evidence for its physiological interpretation.

## What can finite follow-up settle?

Grant even an ideal observer both binary outcomes at every time, one for each option. Ask whether eventually the first option always succeeds while the other always fails.

[Every finite record has opposite continuations](FollowUp.lean#L23). From the next time onward, one continuation always favours the first option and the other always favours the second. [Any yes-or-no verdict](FollowUp.lean#L40) based only on that record must be wrong on at least one continuation. Evidence about a specified finite horizon remains possible.

**What would make a finite run enough?** Suppose the complete joint state has at most K possibilities, each state has a fixed successor and the readout is fixed. If all first K paired outcomes favour the first option, [that pattern continues forever](FollowUp.lean#L54). Among K + 1 states one must repeat. From then on the system retraces an already observed cycle.

A finite sensor display gives no bound on the number of underlying states. Neither model identifies a change in a disease process or establishes a cure.

## How far can two groups diverge by a later date?

A [sharp bound](FollowUp.lean#L108) gives both extreme differences if each group can vary independently. The proof uses rational quantities and exhibits witnesses for both endpoints. It cannot tell us how many people might experience a later event. [Work through the two-group example](../../branches/ida/horizon.md).

## Run the checks

From the repository root with Python 3.10+ and Lean 4.37.0-rc2, run

```sh
python proofs/build_index.py --check --verify-ida
```

The checker verifies the generated index and replays each file independently with warnings treated as errors. It audits 26 public declarations and two private helpers, allowing only `propext`, `Classical.choice` and `Quot.sound`. Each file imports only `Std`. Elan uses the pinned version. Set `LEAN_BIN` to a direct Lean executable if needed.
