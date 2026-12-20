# The Rare Readout After Reset

E05 · 2026-12-19 · Reanalysis of hardware archives

[Read the paper](source/release/The-Rare-Readout-After-Reset.pdf) · [Download the original kit](Hardware-Forecast-Records.zip) · [Reproduction guide](source/README.md)

**Does keeping the preparation command alongside the first reading improve forecasts after reset?**

On the second IBM Kingston archive collection, keeping both inputs reduced mean squared forecast error by 32.61 millionths against the first reading alone. The selected one-bit rule increased error by 8.93 millionths. A three-group rule found afterwards recovered nearly all the gain.

**Limits.** Changing the calibration threshold reversed the smaller result. The three-group rule needs independent testing. A separate delay archive lacks twelve joint counts. These scores measure forecast accuracy, leaving physical reset fidelity unresolved.

**Where to check.** Pages 1–2 give the Kingston results and sensitivity checks. Page 3 covers other archives. Page 4 bounds the missing counts and records the follow-up prediction.

## Follow the evidence

Compare the [original design](source/direct-plan/design.md) with the [score by calibration threshold](source/kingston_summary.csv) and [later exploration](source/extra_summary.csv). For the still missing observations see the [frozen question](source/replication/question.md), [twelve cells](source/joint_template.csv), [bounds](source/delay_bounds.csv) and [input checks](source/receive.py). A blank cell has no measured value.

Related reading · [Which Bit Should a Qubit Controller Keep?](../handover/README.md) · [What Should a Qubit Controller Remember?](../../2026-12-18-records/one-bit/README.md)

[All 21 papers](../../../papers/records-2026-12-20/README.md) · [Results and corrections](../../../papers/records-2026-12-20/FINDINGS.md) · [Verification](../../../papers/records-2026-12-20/CHECKS.md)
