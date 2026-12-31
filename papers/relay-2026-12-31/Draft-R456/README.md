# The energy cost of a local record

**Daniel John Murray · Bounded Observer R456 · 30 December 2026 · Local mathematical draft for review**

[Plain language](../Where-we-stand-R456.md) · [Main theorem](Main.md) · [Verification](../R456-replay.txt) · [Earlier stream law](../Draft-R455/Stream.md)

![Energy in the stream and the finite count bound](Cost.svg)

## Review route

| Question | Written argument | Reproducible calculation |
|---|---|---|
| Why does minimum memory pin the final mean energy? | [Entropy, transport and passive sorting](Main.md) | [Selected Lean deductions](Edge.lean) · [Reports](Edge-log.txt) |
| How close to an edge can the mean lie? | [Sharp bound for bipartite sites](Edges.md) | [Noncommuting matrices and unequal rings](edges.py) · [Output](edges.txt) |
| What if the web contains odd cycles? | [A bounded number of colours](Colour.md) | [Coefficient and collective checks](colour.py) · [Output](colour.txt) |
| Which count would strongly contradict the assumptions? | [Finite test and controls](Reject.md) | [Integer and rational arithmetic](reject.py) · [Output](reject.txt) |
| Can all three adjusted minima be attained? | [Storage constructions](Build.md) | [Signed counts and shell dimensions](build.py) · [Output](build.txt) |
| What if every cell has a fixed energy ceiling? | [Disjoint cells and their full rate region](Cells.md) | [Spectra, ranks and finite blocks](cells.py) · [Output](cells.txt) |
| Can the exchanges be local? | [Reversible circuit with supplied scheduling](Operate.md) | [Four-bit charge routing](operate.py) · [Output](operate.txt) |
| Which ingredients are established? | [Primary references](Context.md) | [Earlier context](../Draft-R455/Context.md) |

The finite test is about an entire run of 10,000 inputs. The comparison of energy minima is asymptotic. Cells uses base-two logs and its own cap. Build allows fixed local scales chosen for the specified law. Operate uses an external sequence of pulses. It tests the predicates for the small example by table lookup. It does not simulate synthesis of the control circuitry.

## What the formal checks cover

The [nineteen Lean statements](Edge.lean) include positivity and normalization of sign weights, correlation and marginal identities, binary regression, endpoint inequalities, a support shortfall, a rank estimate, cost implications, the two-state constant and a finite induction combining squared local estimates into the transport bound. The last statement takes the local inequalities as hypotheses. The quantum operator inputs, entropy arguments, global sign construction, asymptotic converses, circuits and empirical applicability are written arguments. The Lean file does not formalize the entire theorem.

## Replay

Keep the five study directories together with their sibling receipts and summaries. In this directory use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2, with the optional Lean and Mathlib environment specified in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), local links and the declaration reports. The last two options run the calculations and recompile Lean. Saved numerical output is compared at printed precision. Last digits can vary across library versions. Run the other verifiers in their own directories for the earlier studies. No private data, biological experiments or hardware measurements enter this study.
