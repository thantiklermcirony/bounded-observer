# What can be reproduced?

Use a clean checkout with Python 3.12, the [recorded numerical library versions](wcheck/requirements.txt) and Node 20 or later. Run from this directory. Leave assertions enabled. The default check needs only the Python standard library. It verifies release bytes, local links, the archive containers and selected numbers including the graph and the bit calculation.

```sh
python -B verify.py
python -B verify.py --replay
```

The second command also runs numerical and interaction checks in a temporary copy, including the morning notebook, the AI essay calculations, the original 47-job analysis, the 35-table order study, the publicly included subset of the biology replay and the archived judgement and AI checks. It does not run any AI agent, load pickled networks or submit jobs. For individual steps use the local guides.

| Material | What you can check | What remains external |
|---|---|---|
| [Morning lab](morning/README.md) and [AI essay](ai-essay/README.md) | Check the notebook examples and network perturbations. | The general arguments need independent mathematical review. |
| [Controller manuscript](one-bit/README.md) | Verify the three recorded SHA-256 values. Source, pulse templates, mock data checks and the later simulations are in the separate archives. | Fresh hardware, completed registration, physical order and independent validation of the timestamp authority. |
| [Qubit paper](Qubit_81_Witness_Audit.pdf) | Page 1 uses [one row per job](wcheck/main/geometry_jobs.csv), page 2 [variants](wcheck/main/variants.csv) and [job intervals](wcheck/precision/resampling.csv), page 3 the [matrix derivation](wcheck/main/README.md), page 4 the [forecast table](wcheck/transfer/README.md) and [list design](wcheck/design/README.md). | Per-shot trace, actual execution order and interventions. The count reductions share source material. |
| [Circuit audit](circuits/README.md) | Rebuild the forecasts from the supplied inputs. [Order audit](wcheck/README.md) uses another implementation and tolerance checks. | Re-extraction from the original hardware archives and execution logs. |
| [Eight earlier reports](biology/RESEARCH_MAP.md) | The conjecture calculations run locally. Each evidence ZIP includes its own guide and recovery notes. | The full working archives contain additional source files. Reacquire the omitted inputs before empirical replay. |
| [Eight follow-ups](biofinal/README.md) | Replay the bundled comparisons and score checks. | Consult [data access](biofinal/SOURCES.md) for the additional local inputs needed for full replay. |
| [Judgement](studies/observer-claim/README.md) | Scoring code on artificial cases and a simulated design. | The historical participant estimates are transcribed, with source access required for empirical replay. |
| [Networks](studies/catcher/README.md) and [review tests](studies/ledger-test/README.md) | Check labels, locks, thresholds and tallies against saved records. | Network inference, historical timing and new AI responses. No external validation follows from reproducing a tally. |

A release check establishes internal consistency. It cannot establish that the explanatory model is unique or that a result will survive new data.
