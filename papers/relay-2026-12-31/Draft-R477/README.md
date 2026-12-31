# R477 · Two signs and a missing clock

**Daniel John Murray · Bounded Observer · 31 December 2026 · Research draft**

[Plain-language overview](../Where-we-stand-R477.md) · [Interactive guide](When.html) · [R452–R477](../R452-R477.md) · [Replay report](../R477-replay.txt)

A finite device copies a relative sign to two displays with no switches after launch. Hiding the read time can remove all the information available on those displays. The papers address different parts of that statement.

| Question | Argument | Evidence |
|---|---|---|
| What moves, and what counts as a record? | [Main paper](Main.md) | [Selected operator and scalar algebra](Static.lean) and [14 reports](Static-log.txt) |
| How soon is there any evidence? | [Earliest signal and numerical scan](Direct.md) | [Physical matrix and spin optimization](direct.py) with [output](direct.txt) |
| Which readings are guaranteed? | [Finite calculation](Finite.md) | [Selected times](short.py) with [integer brackets](short.txt) |
| Can all the phases meet? | [Number-theoretic argument](Angles.md) | [Arithmetic and long waits](phases.py) with [output](phases.txt) and [candidate search](search.py) with [output](search.txt) |
| What happens when the time is hidden? | [Channel equality and a finite bound](Time.md) | [Gap and matrix test](dephase.py) with [output](dephase.txt), [selected Lean steps](Time.lean) and [10 reports](Time-log.txt) |

## Reproduce

Extract the complete bundle for local links. In this directory run `python -B verify.py` for the [manifest](SHA256SUMS.txt), links and saved Lean reports. Add `--numeric` for all five calculation transcripts. Run `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` for full replay. The [R452 guide](../Draft-R452/README.md) describes the prepared formal tree. The reference environment uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and Lean 4.37.0-rc2 with pinned Mathlib. No dependencies are fetched by the scripts.

The selected-time brackets, rational square tests and gap comparisons use integer arithmetic. The long-wait candidate search uses decimal arithmetic. The dense matrices and global scan are floating-point checks, with transcripts sensitive to numerical libraries. The 24 Lean statements verify selected pieces. The spectral reduction, field extension, measurement and limiting channel arguments remain written proofs. No hardware or human data enter the study.
