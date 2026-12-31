# R501–R545 · What can a record tell us about the next trial?

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/relay-2027-01-01/)

The studies ask how much a reader can establish from comparisons of finite records. R542–R544 examine shared information, physical storage and the identification of parts. R545 asks when earlier comparisons determine a later one. Each Lean statement has its own premises.

[Reading guide](../papers/relay-2027-01-01/README.md) · [Reproduction](../papers/relay-2027-01-01/CHECKS.md) · [File index](../registry/studies-R501-R545.json) · [Earlier studies](relay452.md)

## Guides and checks

**1,279 distinct declarations in 155 Lean files.** The 45 study folders contain 1,525 named reports. Eleven repeated files account for 250 of those reports. The index checks their sources and reports against the earlier versions and counts each original once. The [separate R517 supplement](../papers/relay-2027-01-01/Radius.lean) contributes four additional [reports](../papers/relay-2027-01-01/Radius-log.txt). R508 is an arithmetic example. R518 Settings is a helper with no named result.

Read the [R545 argument](../papers/relay-2027-01-01/Draft-R545/Paths.md) alongside the [formal statements](../papers/relay-2027-01-01/Draft-R545/Archive.lean). The index checks names, source files and saved axiom reports. It does not rerun Lean or establish the surrounding physical assumptions.

| Study | Overview | Reports in folder | First indexed here | Checks |
|---|---|---:|---:|---|
| [R501](../papers/relay-2027-01-01/Draft-R501/README.md) | [What can one detector learn by waiting?](../papers/relay-2027-01-01/Where-we-stand-R501.md) | 20 | 20 | [Replay](../papers/relay-2027-01-01/R501-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R501/Kernels.md) |
| [R502](../papers/relay-2027-01-01/Draft-R502/README.md) | [Can an observer check its own clock?](../papers/relay-2027-01-01/Where-we-stand-R502.md) | 11 | 11 | [Replay](../papers/relay-2027-01-01/R502-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R502/Kernels.md) |
| [R503](../papers/relay-2027-01-01/Draft-R503/README.md) | [When do local records settle a joint question?](../papers/relay-2027-01-01/Where-we-stand-R503.md) | 18 | 18 | [Replay](../papers/relay-2027-01-01/R503-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R503/Kernels.md) |
| [R504](../papers/relay-2027-01-01/Draft-R504/README.md) | [Can an observer make its own reference?](../papers/relay-2027-01-01/Where-we-stand-R504.md) | 24 | 24 | [Replay](../papers/relay-2027-01-01/R504-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R504/Kernels.md) |
| [R505](../papers/relay-2027-01-01/Draft-R505/README.md) | [When does one record determine the motion of two?](../papers/relay-2027-01-01/Where-we-stand-R505.md) | 19 | 19 | [Replay](../papers/relay-2027-01-01/R505-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R505/Kernels.md) |
| [R506](../papers/relay-2027-01-01/Draft-R506/README.md) | [How much motion can observers recover when every record moves?](../papers/relay-2027-01-01/Where-we-stand-R506.md) | 25 | 25 | [Replay](../papers/relay-2027-01-01/R506-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R506/Kernels.md) |
| [R507](../papers/relay-2027-01-01/Draft-R507/README.md) | [How can an observer check its own memory?](../papers/relay-2027-01-01/Where-we-stand-R507.md) | 27 | 27 | [Replay](../papers/relay-2027-01-01/R507-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R507/Kernels.md) |
| [R508](../papers/relay-2027-01-01/Draft-R508/Comparison.md) | [Which part of a comparison has to be a law?](../papers/relay-2027-01-01/Draft-R508/Comparison.md) | 0 | 0 | [Replay](../papers/relay-2027-01-01/Draft-R508/comparison.txt) |
| [R509](../papers/relay-2027-01-01/Draft-R509/README.md) | [How can observers check a comparison from within?](../papers/relay-2027-01-01/Where-we-stand-R509.md) | 28 | 28 | [Replay](../papers/relay-2027-01-01/R509-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R509/Kernels.md) |
| [R510](../papers/relay-2027-01-01/Draft-R510/README.md) | [A reference every record can share](../papers/relay-2027-01-01/Where-we-stand-R510.md) | 27 | 27 | [Replay](../papers/relay-2027-01-01/R510-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R510/Kernels.md) |
| [R511](../papers/relay-2027-01-01/Draft-R511/README.md) | [Can a comparison create a distinction that separate probes miss?](../papers/relay-2027-01-01/Where-we-stand-R511.md) | 5 | 5 | [Replay](../papers/relay-2027-01-01/R511-replay.txt) |
| [R512](../papers/relay-2027-01-01/Draft-R512/README.md) | [Can observers check whether their measurements are enough?](../papers/relay-2027-01-01/Where-we-stand-R512.md) | 42 | 15 | [Replay](../papers/relay-2027-01-01/R512-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R512/Kernels.md) |
| [R513](../papers/relay-2027-01-01/Draft-R513/README.md) | [Can many observers share one description?](../papers/relay-2027-01-01/Where-we-stand-R513.md) | 6 | 6 | [Replay](../papers/relay-2027-01-01/R513-replay.txt) |
| [R514](../papers/relay-2027-01-01/Draft-R514/README.md) | [Can an observer test the rules that make a shared record possible?](../papers/relay-2027-01-01/Where-we-stand-R514.md) | 77 | 50 | [Replay](../papers/relay-2027-01-01/R514-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R514/Kernels.md) |
| [R515](../papers/relay-2027-01-01/Draft-R515/README.md) | [How much can a finite observer rule out?](../papers/relay-2027-01-01/Where-we-stand-R515.md) | 33 | 33 | [Replay](../papers/relay-2027-01-01/R515-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R515/Kernels.md) |
| [R516](../papers/relay-2027-01-01/Draft-R516/README.md) | [What survives a change of instrument?](../papers/relay-2027-01-01/Where-we-stand-R516.md) | 56 | 56 | [Replay](../papers/relay-2027-01-01/R516-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R516/Kernels.md) |
| [R517](../papers/relay-2027-01-01/Draft-R517/README.md) | [A clock from three preparations](../papers/relay-2027-01-01/Where-we-stand-R517.md) | 110 | 33 | [Replay](../papers/relay-2027-01-01/R517-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R517/Kernels.md) |
| [R518](../papers/relay-2027-01-01/Draft-R518/README.md) | [What a shared reference forces](../papers/relay-2027-01-01/Where-we-stand-R518.md) | 135 | 28 | [Replay](../papers/relay-2027-01-01/R518-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R518/Kernels.md) |
| [R519](../papers/relay-2027-01-01/Draft-R519/README.md) | [Can an observer discover where one system ends?](../papers/relay-2027-01-01/Where-we-stand-R519.md) | 60 | 60 | [Replay](../papers/relay-2027-01-01/R519-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R519/Kernels.md) |
| [R520](../papers/relay-2027-01-01/Draft-R520/README.md) | [How many observations belong together?](../papers/relay-2027-01-01/Where-we-stand-R520.md) | 44 | 44 | [Replay](../papers/relay-2027-01-01/R520-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R520/Kernels.md) |
| [R521](../papers/relay-2027-01-01/Draft-R521/README.md) | [What can two observers establish from separate records?](../papers/relay-2027-01-01/Where-we-stand-R521.md) | 39 | 39 | [Replay](../papers/relay-2027-01-01/R521-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R521/Kernels.md) |
| [R522](../papers/relay-2027-01-01/Draft-R522/README.md) | [A finite clock, a continuous set of controls, and a message](../papers/relay-2027-01-01/Where-we-stand-R522.md) | 37 | 37 | [Replay](../papers/relay-2027-01-01/R522-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R522/Kernels.md) |
| [R523](../papers/relay-2027-01-01/Draft-R523/README.md) | [A clock the observer can build](../papers/relay-2027-01-01/Where-we-stand-R523.md) | 26 | 26 | [Replay](../papers/relay-2027-01-01/R523-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R523/Kernels.md) |
| [R524](../papers/relay-2027-01-01/Draft-R524/README.md) | [What two readings can tell us](../papers/relay-2027-01-01/Where-we-stand-R524.md) | 42 | 42 | [Replay](../papers/relay-2027-01-01/R524-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R524/Kernels.md) |
| [R525](../papers/relay-2027-01-01/Draft-R525/README.md) | [What makes two records the same evidence?](../papers/relay-2027-01-01/Where-we-stand-R525.md) | 51 | 47 | [Replay](../papers/relay-2027-01-01/R525-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R525/Kernels.md) |
| [R526](../papers/relay-2027-01-01/Draft-R526/README.md) | [What an outside record costs](../papers/relay-2027-01-01/Where-we-stand-R526.md) | 33 | 33 | [Replay](../papers/relay-2027-01-01/R526-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R526/Kernels.md) |
| [R527](../papers/relay-2027-01-01/Draft-R527/README.md) | [When both readers need the past](../papers/relay-2027-01-01/Where-we-stand-R527.md) | 48 | 40 | [Replay](../papers/relay-2027-01-01/R527-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R527/Kernels.md) |
| [R528](../papers/relay-2027-01-01/Draft-R528/README.md) | [Can two readers be forced to know the same thing?](../papers/relay-2027-01-01/Where-we-stand-R528.md) | 30 | 30 | [Replay](../papers/relay-2027-01-01/R528-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R528/Kernels.md) |
| [R529](../papers/relay-2027-01-01/Draft-R529/README.md) | [What does agreement force three observers to carry?](../papers/relay-2027-01-01/Where-we-stand-R529.md) | 41 | 41 | [Replay](../papers/relay-2027-01-01/R529-replay.txt) · [Scope](../papers/relay-2027-01-01/Draft-R529/Kernels.md) |
| [R530](../papers/relay-2027-01-01/Draft-R530/README.md) | [Can an observer verify more than it remembers?](../papers/relay-2027-01-01/Where-we-stand-R530.md) | 23 | 23 | [Replay](../papers/relay-2027-01-01/R530-replay.txt) |
| [R531](../papers/relay-2027-01-01/Draft-R531/README.md) | [When do matching answers prove a shared record?](../papers/relay-2027-01-01/Where-we-stand-R531.md) | 29 | 29 | [Replay](../papers/relay-2027-01-01/R531-replay.txt) |
| [R532](../papers/relay-2027-01-01/Draft-R532/README.md) | [Who chooses the question?](../papers/relay-2027-01-01/Where-we-stand-R532.md) | 30 | 30 | [Replay](../papers/relay-2027-01-01/R532-replay.txt) |
| [R533](../papers/relay-2027-01-01/Draft-R533/README.md) | [Can a record make its own test?](../papers/relay-2027-01-01/Where-we-stand-R533.md) | 43 | 43 | [Replay](../papers/relay-2027-01-01/R533-replay.txt) |
| [R534](../papers/relay-2027-01-01/Draft-R534/README.md) | [What does a shared past cost?](../papers/relay-2027-01-01/Where-we-stand-R534.md) | 26 | 26 | [Replay](../papers/relay-2027-01-01/R534-replay.txt) |
| [R535](../papers/relay-2027-01-01/Draft-R535/README.md) | [What must survive the comparison?](../papers/relay-2027-01-01/Where-we-stand-R535.md) | 21 | 21 | [Replay](../papers/relay-2027-01-01/R535-replay.txt) |
| [R536](../papers/relay-2027-01-01/Draft-R536/README.md) | [What can a finite observer establish about time?](../papers/relay-2027-01-01/Where-we-stand-R536.md) | 24 | 24 | [Replay](../papers/relay-2027-01-01/R536-replay.txt) |
| [R537](../papers/relay-2027-01-01/Draft-R537/README.md) | [What can a clock inside the experiment certify?](../papers/relay-2027-01-01/Where-we-stand-R537.md) | 23 | 23 | [Replay](../papers/relay-2027-01-01/R537-replay.txt) |
| [R538](../papers/relay-2027-01-01/Draft-R538/README.md) | [Which parts of the dynamics can a reader discover?](../papers/relay-2027-01-01/Where-we-stand-R538.md) | 13 | 13 | [Replay](../papers/relay-2027-01-01/R538-replay.txt) |
| [R539](../papers/relay-2027-01-01/Draft-R539/README.md) | [What the reader has to carry](../papers/relay-2027-01-01/Where-we-stand-R539.md) | 24 | 24 | [Replay](../papers/relay-2027-01-01/R539-replay.txt) |
| [R540](../papers/relay-2027-01-01/Draft-R540/README.md) | [When does repetition justify confidence?](../papers/relay-2027-01-01/Where-we-stand-R540.md) | 17 | 17 | [Replay](../papers/relay-2027-01-01/R540-replay.txt) |
| [R541](../papers/relay-2027-01-01/Draft-R541/README.md) | [What kind of motion makes a fair comparison possible?](../papers/relay-2027-01-01/Where-we-stand-R541.md) | 22 | 22 | [Replay](../papers/relay-2027-01-01/R541-replay.txt) |
| [R542](../papers/relay-2027-01-01/Draft-R542/README.md) | [Which relationships can an observer keep?](../papers/relay-2027-01-01/Where-we-stand-R542.md) | 25 | 25 | [Replay](../papers/relay-2027-01-01/R542-replay.txt) |
| [R543](../papers/relay-2027-01-01/Draft-R543/README.md) | [From stable information to a common spectrum](../papers/relay-2027-01-01/Where-we-stand-R543.md) | 43 | 43 | [Replay](../papers/relay-2027-01-01/R543-replay.txt) |
| [R544](../papers/relay-2027-01-01/Draft-R544/README.md) | [Can readers discover the parts of a system?](../papers/relay-2027-01-01/Where-we-stand-R544.md) | 26 | 26 | [Replay](../papers/relay-2027-01-01/R544-replay.txt) |
| [R545](../papers/relay-2027-01-01/Draft-R545/README.md) | [What can an observer know about the next trial?](../papers/relay-2027-01-01/Where-we-stand-R545.md) | 22 | 22 | [Replay](../papers/relay-2027-01-01/R545-replay.txt) |
| [R517 supplement](../papers/relay-2027-01-01/Radius.lean) | Radius | — | 4 | [Reports](../papers/relay-2027-01-01/Radius-log.txt) |

## Lean sources

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R501.Contrast](#draft-r501contrast) | What can one detector learn by waiting? | 4 |
| [Draft-R501.Drift](#draft-r501drift) | What can one detector learn by waiting? | 5 |
| [Draft-R501.Observe](#draft-r501observe) | What can one detector learn by waiting? | 6 |
| [Draft-R501.Volume](#draft-r501volume) | What can one detector learn by waiting? | 5 |
| [Draft-R502.Marks](#draft-r502marks) | Can an observer check its own clock? | 5 |
| [Draft-R502.Rings](#draft-r502rings) | Can an observer check its own clock? | 6 |
| [Draft-R503.One](#draft-r503one) | When do local records settle a joint question? | 18 |
| [Draft-R504.Keeper](#draft-r504keeper) | Can an observer make its own reference? | 24 |
| [Draft-R505.Edge](#draft-r505edge) | When does one record determine the motion of two? | 19 |
| [Draft-R506.Record](#draft-r506record) | How much motion can observers recover when every record moves? | 25 |
| [Draft-R507.Word](#draft-r507word) | R507 · How can an observer check its own memory? | 27 |
| [Draft-R509.Inside](#draft-r509inside) | R509 · How can observers check a comparison from within? | 28 |
| [Draft-R510.Inside](#draft-r510inside) | R510 · A reference every record can share | 27 |
| [Draft-R511.Inside](#draft-r511inside) | Can a comparison create a distinction that separate probes miss? | 5 |
| [Draft-R512.Inside](#draft-r512inside) | Can observers check whether their measurements are enough? | 15 |
| [Draft-R513.Inside](#draft-r513inside) | Can many observers share one description? | 6 |
| [Draft-R514.Inside](#draft-r514inside) | Can an observer test the rules that make a shared record possible? | 50 |
| [Draft-R515.Inside](#draft-r515inside) | How much can a finite observer rule out? | 33 |
| [Draft-R516.Inside](#draft-r516inside) | What survives a change of instrument? | 56 |
| [Draft-R517.Arc](#draft-r517arc) | A clock from three preparations | 8 |
| [Draft-R517.Clock](#draft-r517clock) | A clock from three preparations | 6 |
| [Draft-R517.Return](#draft-r517return) | A clock from three preparations | 4 |
| [Draft-R517.Trine](#draft-r517trine) | A clock from three preparations | 15 |
| [Draft-R518.Bridge](#draft-r518bridge) | What a shared reference forces | 3 |
| [Draft-R518.Certificate](#draft-r518certificate) | What a shared reference forces | 7 |
| [Draft-R518.Guard](#draft-r518guard) | What a shared reference forces | 4 |
| [Draft-R518.Memory](#draft-r518memory) | What a shared reference forces | 7 |
| [Draft-R518.Mirror](#draft-r518mirror) | What a shared reference forces | 5 |
| [Draft-R518.Ray](#draft-r518ray) | What a shared reference forces | 2 |
| [Draft-R518.Settings](#draft-r518settings) | What a shared reference forces | 0 |
| [Draft-R519.Cycle](#draft-r519cycle) | Can an observer discover where one system ends? | 12 |
| [Draft-R519.Gap](#draft-r519gap) | Can an observer discover where one system ends? | 10 |
| [Draft-R519.Glue](#draft-r519glue) | Can an observer discover where one system ends? | 8 |
| [Draft-R519.Readings](#draft-r519readings) | Can an observer discover where one system ends? | 7 |
| [Draft-R519.Sharp](#draft-r519sharp) | Can an observer discover where one system ends? | 4 |
| [Draft-R519.Split](#draft-r519split) | Can an observer discover where one system ends? | 10 |
| [Draft-R519.Transport](#draft-r519transport) | Can an observer discover where one system ends? | 9 |
| [Draft-R520.Bounds](#draft-r520bounds) | How many observations belong together? | 7 |
| [Draft-R520.Counts](#draft-r520counts) | How many observations belong together? | 7 |
| [Draft-R520.Degree](#draft-r520degree) | How many observations belong together? | 8 |
| [Draft-R520.Differences](#draft-r520differences) | How many observations belong together? | 11 |
| [Draft-R520.Orientation](#draft-r520orientation) | How many observations belong together? | 6 |
| [Draft-R520.Routes](#draft-r520routes) | How many observations belong together? | 5 |
| [Draft-R521.Brier](#draft-r521brier) | What can two observers establish from separate records? | 9 |
| [Draft-R521.Delay](#draft-r521delay) | What can two observers establish from separate records? | 7 |
| [Draft-R521.Insert](#draft-r521insert) | What can two observers establish from separate records? | 12 |
| [Draft-R521.Shared](#draft-r521shared) | What can two observers establish from separate records? | 6 |
| [Draft-R521.Totals](#draft-r521totals) | What can two observers establish from separate records? | 5 |
| [Draft-R522.Angle](#draft-r522angle) | A finite clock, a continuous set of controls, and a message | 6 |
| [Draft-R522.Blocks](#draft-r522blocks) | A finite clock, a continuous set of controls, and a message | 5 |
| [Draft-R522.Poles](#draft-r522poles) | A finite clock, a continuous set of controls, and a message | 8 |
| [Draft-R522.Reduce](#draft-r522reduce) | A finite clock, a continuous set of controls, and a message | 2 |
| [Draft-R522.Refinement](#draft-r522refinement) | A finite clock, a continuous set of controls, and a message | 4 |
| [Draft-R522.Spacing](#draft-r522spacing) | A finite clock, a continuous set of controls, and a message | 7 |
| [Draft-R522.TraceStep](#draft-r522tracestep) | A finite clock, a continuous set of controls, and a message | 5 |
| [Draft-R523.Clock](#draft-r523clock) | A clock the observer can build | 4 |
| [Draft-R523.Device](#draft-r523device) | A clock the observer can build | 2 |
| [Draft-R523.Digits](#draft-r523digits) | A clock the observer can build | 3 |
| [Draft-R523.Lines](#draft-r523lines) | A clock the observer can build | 3 |
| [Draft-R523.Program](#draft-r523program) | A clock the observer can build | 3 |
| [Draft-R523.Relations](#draft-r523relations) | A clock the observer can build | 5 |
| [Draft-R523.Sparse](#draft-r523sparse) | A clock the observer can build | 6 |
| [Draft-R524.Entropy](#draft-r524entropy) | What two readings can tell us | 3 |
| [Draft-R524.Fibres](#draft-r524fibres) | What two readings can tell us | 2 |
| [Draft-R524.Input](#draft-r524input) | What two readings can tell us | 5 |
| [Draft-R524.Launch](#draft-r524launch) | What two readings can tell us | 4 |
| [Draft-R524.Motion](#draft-r524motion) | What two readings can tell us | 3 |
| [Draft-R524.Pair](#draft-r524pair) | What two readings can tell us | 2 |
| [Draft-R524.Period](#draft-r524period) | What two readings can tell us | 2 |
| [Draft-R524.Record](#draft-r524record) | What two readings can tell us | 3 |
| [Draft-R524.Returns](#draft-r524returns) | What two readings can tell us | 4 |
| [Draft-R524.Score](#draft-r524score) | What two readings can tell us | 4 |
| [Draft-R524.Sectors](#draft-r524sectors) | What two readings can tell us | 3 |
| [Draft-R524.Upper](#draft-r524upper) | What two readings can tell us | 2 |
| [Draft-R524.Window](#draft-r524window) | What two readings can tell us | 5 |
| [Draft-R525.Average](#draft-r525average) | What makes two records the same evidence? | 5 |
| [Draft-R525.Balance](#draft-r525balance) | What makes two records the same evidence? | 5 |
| [Draft-R525.Bell](#draft-r525bell) | What makes two records the same evidence? | 11 |
| [Draft-R525.Chance](#draft-r525chance) | What makes two records the same evidence? | 8 |
| [Draft-R525.Echo](#draft-r525echo) | What makes two records the same evidence? | 5 |
| [Draft-R525.Lab](#draft-r525lab) | What makes two records the same evidence? | 3 |
| [Draft-R525.Live](#draft-r525live) | What makes two records the same evidence? | 5 |
| [Draft-R525.Mark](#draft-r525mark) | What makes two records the same evidence? | 3 |
| [Draft-R525.Mix](#draft-r525mix) | What makes two records the same evidence? | 2 |
| [Draft-R526.Finite](#draft-r526finite) | R526 · What an outside record costs | 5 |
| [Draft-R526.Link](#draft-r526link) | R526 · What an outside record costs | 5 |
| [Draft-R526.Menu](#draft-r526menu) | R526 · What an outside record costs | 6 |
| [Draft-R526.Plane](#draft-r526plane) | R526 · What an outside record costs | 3 |
| [Draft-R526.Support](#draft-r526support) | R526 · What an outside record costs | 4 |
| [Draft-R526.Tag](#draft-r526tag) | R526 · What an outside record costs | 10 |
| [Draft-R527.Both](#draft-r527both) | R527 · When both readers need the past | 7 |
| [Draft-R527.Exchange](#draft-r527exchange) | R527 · When both readers need the past | 4 |
| [Draft-R527.Need](#draft-r527need) | R527 · When both readers need the past | 7 |
| [Draft-R527.Record](#draft-r527record) | R527 · When both readers need the past | 7 |
| [Draft-R527.Slide](#draft-r527slide) | R527 · When both readers need the past | 6 |
| [Draft-R527.Two](#draft-r527two) | R527 · When both readers need the past | 9 |
| [Draft-R528.Archive](#draft-r528archive) | Can two readers be forced to know the same thing? | 6 |
| [Draft-R528.Hidden](#draft-r528hidden) | Can two readers be forced to know the same thing? | 7 |
| [Draft-R528.Read](#draft-r528read) | Can two readers be forced to know the same thing? | 7 |
| [Draft-R528.Triangle](#draft-r528triangle) | Can two readers be forced to know the same thing? | 10 |
| [Draft-R529.Budget](#draft-r529budget) | What does agreement force three observers to carry? | 7 |
| [Draft-R529.Common](#draft-r529common) | What does agreement force three observers to carry? | 4 |
| [Draft-R529.Joint](#draft-r529joint) | What does agreement force three observers to carry? | 6 |
| [Draft-R529.Transfer](#draft-r529transfer) | What does agreement force three observers to carry? | 5 |
| [Draft-R529.Two](#draft-r529two) | What does agreement force three observers to carry? | 8 |
| [Draft-R529.Walsh](#draft-r529walsh) | What does agreement force three observers to carry? | 7 |
| [Draft-R529.Witness](#draft-r529witness) | What does agreement force three observers to carry? | 4 |
| [Draft-R530.Cut](#draft-r530cut) | Can an observer verify more than it remembers? | 6 |
| [Draft-R530.Delay](#draft-r530delay) | Can an observer verify more than it remembers? | 5 |
| [Draft-R530.Noise](#draft-r530noise) | Can an observer verify more than it remembers? | 6 |
| [Draft-R530.Verifier](#draft-r530verifier) | Can an observer verify more than it remembers? | 6 |
| [Draft-R531.Ports](#draft-r531ports) | When do matching answers prove a shared record? | 6 |
| [Draft-R531.Readers](#draft-r531readers) | When do matching answers prove a shared record? | 5 |
| [Draft-R531.Repair](#draft-r531repair) | When do matching answers prove a shared record? | 5 |
| [Draft-R531.Separation](#draft-r531separation) | When do matching answers prove a shared record? | 6 |
| [Draft-R531.Support](#draft-r531support) | When do matching answers prove a shared record? | 7 |
| [Draft-R532.Audit](#draft-r532audit) | Axiom report for the public declarations | 5 |
| [Draft-R532.Four](#draft-r532four) | Who chooses the question? | 7 |
| [Draft-R532.Hidden](#draft-r532hidden) | Who chooses the question? | 6 |
| [Draft-R532.Timing](#draft-r532timing) | Who chooses the question? | 12 |
| [Draft-R533.Memory](#draft-r533memory) | Can a record make its own test? | 5 |
| [Draft-R533.Meter](#draft-r533meter) | Can a record make its own test? | 11 |
| [Draft-R533.Order](#draft-r533order) | Can a record make its own test? | 8 |
| [Draft-R533.Return](#draft-r533return) | Can a record make its own test? | 4 |
| [Draft-R533.Scan](#draft-r533scan) | Can a record make its own test? | 11 |
| [Draft-R533.Seed](#draft-r533seed) | Can a record make its own test? | 4 |
| [Draft-R534.Arms](#draft-r534arms) | What does a shared past cost? | 10 |
| [Draft-R534.Factor](#draft-r534factor) | What does a shared past cost? | 7 |
| [Draft-R534.Reverse](#draft-r534reverse) | What does a shared past cost? | 9 |
| [Draft-R535.Join](#draft-r535join) | R535 · What must survive the comparison? | 9 |
| [Draft-R535.Tag](#draft-r535tag) | R535 · What must survive the comparison? | 7 |
| [Draft-R535.Witness](#draft-r535witness) | R535 · What must survive the comparison? | 5 |
| [Draft-R536.Copies](#draft-r536copies) | What can a finite observer establish about time? | 4 |
| [Draft-R536.Pieces](#draft-r536pieces) | What can a finite observer establish about time? | 6 |
| [Draft-R536.Return](#draft-r536return) | What can a finite observer establish about time? | 9 |
| [Draft-R536.Source](#draft-r536source) | What can a finite observer establish about time? | 5 |
| [Draft-R537.Cap](#draft-r537cap) | What can a clock inside the experiment certify? | 4 |
| [Draft-R537.Clock](#draft-r537clock) | What can a clock inside the experiment certify? | 8 |
| [Draft-R537.Cycle](#draft-r537cycle) | What can a clock inside the experiment certify? | 5 |
| [Draft-R537.Reuse](#draft-r537reuse) | What can a clock inside the experiment certify? | 6 |
| [Draft-R538.Certificate](#draft-r538certificate) | Which parts of the dynamics can a reader discover? | 4 |
| [Draft-R538.Reader](#draft-r538reader) | Which parts of the dynamics can a reader discover? | 5 |
| [Draft-R538.RecoveryCost](#draft-r538recoverycost) | Which parts of the dynamics can a reader discover? | 2 |
| [Draft-R538.Steps](#draft-r538steps) | Which parts of the dynamics can a reader discover? | 2 |
| [Draft-R539.Center](#draft-r539center) | What the reader has to carry | 5 |
| [Draft-R539.Cut](#draft-r539cut) | What the reader has to carry | 6 |
| [Draft-R539.Gap](#draft-r539gap) | What the reader has to carry | 9 |
| [Draft-R539.Sectors](#draft-r539sectors) | What the reader has to carry | 4 |
| [Draft-R540.Threshold](#draft-r540threshold) | When does repetition justify confidence? | 17 |
| [Draft-R541.Selection](#draft-r541selection) | What kind of motion makes a fair comparison possible? | 22 |
| [Draft-R542.Repair](#draft-r542repair) | Which relationships can an observer keep? | 25 |
| [Draft-R543.Archive](#draft-r543archive) | From stable information to a common spectrum | 43 |
| [Draft-R544.Archive](#draft-r544archive) | Can readers discover the parts of a system? | 26 |
| [Draft-R545.Archive](#draft-r545archive) | What can an observer know about the next trial? | 22 |
| [Radius](#radius) | The Bounded Observer · R501–R545 | 4 |

## Draft-R501.Contrast

[Open `papers/relay-2027-01-01/Draft-R501/Contrast.lean`](../papers/relay-2027-01-01/Draft-R501/Contrast.lean) · 32 lines · [Study](../papers/relay-2027-01-01/Draft-R501/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R501/Contrast-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Contrast501.average`](../papers/relay-2027-01-01/Draft-R501/Contrast.lean#L9) | — | — |
| [`Contrast501.rank`](../papers/relay-2027-01-01/Draft-R501/Contrast.lean#L13) | — | — |
| [`Contrast501.distance`](../papers/relay-2027-01-01/Draft-R501/Contrast.lean#L17) | — | — |
| [`Contrast501.reported`](../papers/relay-2027-01-01/Draft-R501/Contrast.lean#L22) | — | — |

## Draft-R501.Drift

[Open `papers/relay-2027-01-01/Draft-R501/Drift.lean`](../papers/relay-2027-01-01/Draft-R501/Drift.lean) · 54 lines · [Study](../papers/relay-2027-01-01/Draft-R501/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R501/Drift-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Drift501.transport`](../papers/relay-2027-01-01/Draft-R501/Drift.lean#L12) | — | — |
| [`Drift501.recurrence`](../papers/relay-2027-01-01/Draft-R501/Drift.lean#L17) | — | — |
| [`Drift501.projection`](../papers/relay-2027-01-01/Draft-R501/Drift.lean#L23) | — | — |
| [`Drift501.noise`](../papers/relay-2027-01-01/Draft-R501/Drift.lean#L31) | — | — |
| [`Drift501.robust`](../papers/relay-2027-01-01/Draft-R501/Drift.lean#L39) | — | — |

## Draft-R501.Observe

[Open `papers/relay-2027-01-01/Draft-R501/Observe.lean`](../papers/relay-2027-01-01/Draft-R501/Observe.lean) · 69 lines · [Study](../papers/relay-2027-01-01/Draft-R501/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R501/Observe-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Observe501.discard`](../papers/relay-2027-01-01/Draft-R501/Observe.lean#L12) | — | — |
| [`Observe501.flip`](../papers/relay-2027-01-01/Draft-R501/Observe.lean#L18) | — | — |
| [`Observe501.obstruction`](../papers/relay-2027-01-01/Draft-R501/Observe.lean#L29) | — | — |
| [`Observe501.residual`](../papers/relay-2027-01-01/Draft-R501/Observe.lean#L38) | — | — |
| [`Observe501.saturation`](../papers/relay-2027-01-01/Draft-R501/Observe.lean#L42) | — | — |
| [`Observe501.antipodal`](../papers/relay-2027-01-01/Draft-R501/Observe.lean#L56) | — | — |

## Draft-R501.Volume

[Open `papers/relay-2027-01-01/Draft-R501/Volume.lean`](../papers/relay-2027-01-01/Draft-R501/Volume.lean) · 79 lines · [Study](../papers/relay-2027-01-01/Draft-R501/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R501/Volume-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Volume501.integerLoss`](../papers/relay-2027-01-01/Draft-R501/Volume.lean#L17) | — | — |
| [`Volume501.equalLoss`](../papers/relay-2027-01-01/Draft-R501/Volume.lean#L37) | — | — |
| [`Volume501.upper`](../papers/relay-2027-01-01/Draft-R501/Volume.lean#L46) | — | — |
| [`Volume501.lower`](../papers/relay-2027-01-01/Draft-R501/Volume.lean#L51) | — | — |
| [`Volume501.rigid`](../papers/relay-2027-01-01/Draft-R501/Volume.lean#L66) | — | — |

## Draft-R502.Marks

[Open `papers/relay-2027-01-01/Draft-R502/Marks.lean`](../papers/relay-2027-01-01/Draft-R502/Marks.lean) · 42 lines · [Study](../papers/relay-2027-01-01/Draft-R502/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R502/Marks-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Marks502.residual`](../papers/relay-2027-01-01/Draft-R502/Marks.lean#L9) | — | — |
| [`Marks502.atomlessScale`](../papers/relay-2027-01-01/Draft-R502/Marks.lean#L13) | — | — |
| [`Marks502.sameScale`](../papers/relay-2027-01-01/Draft-R502/Marks.lean#L21) | — | — |
| [`Marks502.scoreBound`](../papers/relay-2027-01-01/Draft-R502/Marks.lean#L24) | — | — |
| [`Marks502.gap`](../papers/relay-2027-01-01/Draft-R502/Marks.lean#L31) | — | — |

## Draft-R502.Rings

[Open `papers/relay-2027-01-01/Draft-R502/Rings.lean`](../papers/relay-2027-01-01/Draft-R502/Rings.lean) · 57 lines · [Study](../papers/relay-2027-01-01/Draft-R502/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R502/Rings-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Rings502.localIdentity`](../papers/relay-2027-01-01/Draft-R502/Rings.lean#L11) | — | — |
| [`Rings502.measured`](../papers/relay-2027-01-01/Draft-R502/Rings.lean#L17) | — | — |
| [`Rings502.zero`](../papers/relay-2027-01-01/Draft-R502/Rings.lean#L29) | — | — |
| [`Rings502.strict`](../papers/relay-2027-01-01/Draft-R502/Rings.lean#L37) | — | — |
| [`Rings502.fit`](../papers/relay-2027-01-01/Draft-R502/Rings.lean#L41) | — | — |
| [`Rings502.margins`](../papers/relay-2027-01-01/Draft-R502/Rings.lean#L46) | — | — |

## Draft-R503.One

[Open `papers/relay-2027-01-01/Draft-R503/One.lean`](../papers/relay-2027-01-01/Draft-R503/One.lean) · 470 lines · [Study](../papers/relay-2027-01-01/Draft-R503/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R503/One-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`One503.zero`](../papers/relay-2027-01-01/Draft-R503/One.lean#L30) | — | — |
| [`One503.turn`](../papers/relay-2027-01-01/Draft-R503/One.lean#L34) | — | — |
| [`One503.represent`](../papers/relay-2027-01-01/Draft-R503/One.lean#L45) | — | — |
| [`One503.mark`](../papers/relay-2027-01-01/Draft-R503/One.lean#L52) | Whatever in B changes sign under the echo, and is seen from A, leaves a mark inside A. | — |
| [`One503.factor`](../papers/relay-2027-01-01/Draft-R503/One.lean#L76) | — | — |
| [`One503.localUnit`](../papers/relay-2027-01-01/Draft-R503/One.lean#L108) | — | — |
| [`One503.shiftTrace`](../papers/relay-2027-01-01/Draft-R503/One.lean#L141) | — | — |
| [`One503.reweight`](../papers/relay-2027-01-01/Draft-R503/One.lean#L168) | — | — |
| [`One503.agreement`](../papers/relay-2027-01-01/Draft-R503/One.lean#L188) | — | — |
| [`One503.exchange`](../papers/relay-2027-01-01/Draft-R503/One.lean#L226) | — | — |
| [`One503.visibleSeen`](../papers/relay-2027-01-01/Draft-R503/One.lean#L233) | — | — |
| [`One503.whole`](../papers/relay-2027-01-01/Draft-R503/One.lean#L248) | — | — |
| [`One503.oneQuestion`](../papers/relay-2027-01-01/Draft-R503/One.lean#L294) | — | — |
| [`One503.sector`](../papers/relay-2027-01-01/Draft-R503/One.lean#L311) | — | — |
| [`One503.noOpposites`](../papers/relay-2027-01-01/Draft-R503/One.lean#L341) | — | — |
| [`One503.productNonzero`](../papers/relay-2027-01-01/Draft-R503/One.lean#L389) | — | — |
| [`One503.localFixed`](../papers/relay-2027-01-01/Draft-R503/One.lean#L402) | — | — |
| [`One503.oneFilter`](../papers/relay-2027-01-01/Draft-R503/One.lean#L412) | — | — |

## Draft-R504.Keeper

[Open `papers/relay-2027-01-01/Draft-R504/Keeper.lean`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean) · 401 lines · [Study](../papers/relay-2027-01-01/Draft-R504/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R504/Keeper-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Keeper504.square`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L22) | — | — |
| [`Keeper504.calibrate`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L33) | — | — |
| [`Keeper504.together`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L51) | — | — |
| [`Keeper504.deficit`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L59) | — | — |
| [`Keeper504.budget`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L79) | — | — |
| [`Keeper504.protect`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L87) | — | — |
| [`Keeper504.unilateral`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L108) | — | — |
| [`Keeper504.fromReadings`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L124) | — | — |
| [`Keeper504.closedStar`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L145) | — | — |
| [`Keeper504.split`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L151) | — | — |
| [`Keeper504.orientation`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L163) | — | — |
| [`Keeper504.expand`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L169) | — | — |
| [`Keeper504.tomography`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L190) | — | — |
| [`Keeper504.contrast`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L218) | — | — |
| [`Keeper504.energy`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L228) | — | — |
| [`Keeper504.normalizing`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L235) | — | — |
| [`Keeper504.bridge`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L243) | — | — |
| [`Keeper504.commuteEcho`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L277) | — | — |
| [`Keeper504.noNoise`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L283) | — | — |
| [`Keeper504.cost`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L290) | — | — |
| [`Keeper504.slope`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L300) | — | — |
| [`Keeper504.odd`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L309) | — | — |
| [`Keeper504.curvature`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L330) | — | — |
| [`Keeper504.criterion`](../papers/relay-2027-01-01/Draft-R504/Keeper.lean#L351) | — | — |

## Draft-R505.Edge

[Open `papers/relay-2027-01-01/Draft-R505/Edge.lean`](../papers/relay-2027-01-01/Draft-R505/Edge.lean) · 242 lines · [Study](../papers/relay-2027-01-01/Draft-R505/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R505/Edge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Edge505.leading`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L22) | — | — |
| [`Edge505.bound`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L38) | — | — |
| [`Edge505.form`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L57) | — | — |
| [`Edge505.chord`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L68) | — | — |
| [`Edge505.interval`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L88) | — | — |
| [`Edge505.width`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L104) | — | — |
| [`Edge505.outer`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L110) | — | — |
| [`Edge505.tangent`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L116) | — | — |
| [`Edge505.unique`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L120) | — | — |
| [`Edge505.slices`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L134) | — | — |
| [`Edge505.identification`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L156) | — | — |
| [`Edge505.comparison`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L161) | — | — |
| [`Edge505.skew`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L165) | — | — |
| [`Edge505.coefficients`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L170) | — | — |
| [`Edge505.covariance`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L187) | — | — |
| [`Edge505.three`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L201) | — | — |
| [`Edge505.coincident`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L206) | — | — |
| [`Edge505.triangle`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L210) | — | — |
| [`Edge505.isolated`](../papers/relay-2027-01-01/Draft-R505/Edge.lean#L217) | — | — |

## Draft-R506.Record

[Open `papers/relay-2027-01-01/Draft-R506/Record.lean`](../papers/relay-2027-01-01/Draft-R506/Record.lean) · 313 lines · [Study](../papers/relay-2027-01-01/Draft-R506/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R506/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Record506.invariant`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L11) | — | — |
| [`Record506.residual`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L15) | — | — |
| [`Record506.gain`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L19) | — | — |
| [`Record506.corner`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L23) | — | — |
| [`Record506.rare`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L27) | — | — |
| [`Record506.signedError`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L33) | — | — |
| [`Record506.localCost`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L45) | — | — |
| [`Record506.rateWidth`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L49) | — | — |
| [`Record506.checkSharp`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L52) | — | — |
| [`Record506.reconstruction`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L57) | — | — |
| [`Record506.two`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L69) | — | — |
| [`Record506.invisibleTail`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L81) | — | — |
| [`Record506.sameDerivative`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L88) | — | — |
| [`Record506.success`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L106) | — | — |
| [`Record506.improve`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L109) | — | — |
| [`Record506.purification`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L134) | — | — |
| [`Record506.twin`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L152) | — | — |
| [`Record506.limits`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L167) | — | — |
| [`Record506.sector`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L190) | — | — |
| [`Record506.fixedVisible`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L198) | — | — |
| [`Record506.coincide`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L214) | — | — |
| [`Record506.localPair`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L229) | — | — |
| [`Record506.glue`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L235) | — | — |
| [`Record506.path`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L268) | — | — |
| [`Record506.uniqueHistory`](../papers/relay-2027-01-01/Draft-R506/Record.lean#L278) | — | — |

## Draft-R507.Word

[Open `papers/relay-2027-01-01/Draft-R507/Word.lean`](../papers/relay-2027-01-01/Draft-R507/Word.lean) · 297 lines · [Study](../papers/relay-2027-01-01/Draft-R507/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R507/Word-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Word507.faithful`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L21) | — | — |
| [`Word507.reversible`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L28) | — | — |
| [`Word507.sized`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L33) | — | — |
| [`Word507.count`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L37) | — | — |
| [`Word507.identify`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L45) | — | — |
| [`Word507.arrived`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L55) | — | — |
| [`Word507.disjoint`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L58) | — | — |
| [`Word507.phase`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L64) | — | — |
| [`Word507.lawToRecords`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L69) | — | — |
| [`Word507.terminal`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L88) | — | — |
| [`Word507.firstEscape`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L94) | — | — |
| [`Word507.splitSize`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L119) | — | — |
| [`Word507.boundedCrossing`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L128) | — | — |
| [`Word507.signedCycle`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L137) | — | — |
| [`Word507.orientation`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L142) | — | — |
| [`Word507.appending`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L169) | — | — |
| [`Word507.multiplying`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L172) | — | — |
| [`Word507.allWords`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L187) | — | — |
| [`Word507.totals`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L193) | — | — |
| [`Word507.allComparisons`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L201) | — | — |
| [`Word507.lawToMixed`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L204) | — | — |
| [`Word507.fixedParts`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L211) | — | — |
| [`Word507.projectPositive`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L221) | — | — |
| [`Word507.swapWitness`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L234) | — | — |
| [`Word507.missingSign`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L240) | — | — |
| [`Word507.correction`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L244) | — | — |
| [`Word507.occupied`](../papers/relay-2027-01-01/Draft-R507/Word.lean#L251) | — | — |

## Draft-R509.Inside

[Open `papers/relay-2027-01-01/Draft-R509/Inside.lean`](../papers/relay-2027-01-01/Draft-R509/Inside.lean) · 313 lines · [Study](../papers/relay-2027-01-01/Draft-R509/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R509/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside509.pairExtend`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L11) | — | — |
| [`Inside509.readExtend`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L21) | — | — |
| [`Inside509.branchExtend`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L27) | — | — |
| [`Inside509.treeTest`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L60) | — | — |
| [`Inside509.observable`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L73) | — | — |
| [`Inside509.certifyBasis`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L79) | — | — |
| [`Inside509.coneSplit`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L94) | — | — |
| [`Inside509.raySquare`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L104) | — | — |
| [`Inside509.plane`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L119) | — | — |
| [`Inside509.escape`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L125) | — | — |
| [`Inside509.positiveLimit`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L142) | — | — |
| [`Inside509.ratio`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L151) | — | — |
| [`Inside509.sharpen`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L163) | — | — |
| [`Inside509.rayApproach`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L177) | — | — |
| [`Inside509.matrixLaw`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L188) | — | — |
| [`Inside509.recordLaw`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L193) | — | — |
| [`Inside509.transition`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L201) | — | — |
| [`Inside509.twoPlanes`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L220) | — | — |
| [`Inside509.qubitLimit`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L228) | — | — |
| [`Inside509.qubitScale`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L232) | — | — |
| [`Inside509.symmetryPenalty`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L236) | — | — |
| [`Inside509.scoreBound`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L244) | — | — |
| [`Inside509.forkGap`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L252) | — | — |
| [`Inside509.fromSigns`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L257) | — | — |
| [`Inside509.threshold`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L263) | — | — |
| [`Inside509.cubic`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L268) | — | — |
| [`Inside509.feedback`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L273) | — | — |
| [`Inside509.improveNoise`](../papers/relay-2027-01-01/Draft-R509/Inside.lean#L277) | — | — |

## Draft-R510.Inside

[Open `papers/relay-2027-01-01/Draft-R510/Inside.lean`](../papers/relay-2027-01-01/Draft-R510/Inside.lean) · 566 lines · [Study](../papers/relay-2027-01-01/Draft-R510/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R510/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside510.faceUnit`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L12) | On every nonzero product-closed subspace the restricted trace represents a unit. | — |
| [`Inside510.fourthPair`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L71) | — | — |
| [`Inside510.jordanFromFourth`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L95) | — | — |
| [`Inside510.Records.domAdd`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L151) | — | — |
| [`Inside510.Records.domScale`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L158) | — | — |
| [`Inside510.Records.domTrans`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L164) | — | — |
| [`Inside510.Records.ofDom`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L188) | — | — |
| [`Inside510.Records.own`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L192) | — | — |
| [`Inside510.Records.smaller`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L195) | — | — |
| [`Inside510.Records.sqPos`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L200) | — | — |
| [`Inside510.Records.sq`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L210) | — | — |
| [`Inside510.Records.prod`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L226) | — | — |
| [`Inside510.Records.descend`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L235) | — | — |
| [`Inside510.Records.shift`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L264) | — | — |
| [`Inside510.Records.onCone`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L277) | — | — |
| [`Inside510.Records.fourth`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L295) | — | — |
| [`Inside510.Records.jordan`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L311) | — | — |
| [`Inside510.Records.fromIdempotents`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L315) | — | — |
| [`Inside510.Records.peirceCubic`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L335) | Extract the term linear in x from the Jordan identity at p, applied to p. | — |
| [`Inside510.Records.idempotentSquare`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L347) | For an idempotent p the comparison against a square is nonnegative. | — |
| [`Inside510.Records.fullRecord`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L377) | A record with a maximal-dimensional part already dominates every positive record. | — |
| [`Inside510.Records.positiveUnit`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L402) | Minimize the amount of a full record needed to make the unit positive. If a positive amount were necessary, the complementary idempotent would have negative overlap with that record. | — |
| [`Inside510.Records.idemPositive`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L459) | — | — |
| [`Inside510.Records.overlap`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L465) | — | — |
| [`Inside510.Records.neutral`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L471) | — | — |
| [`Inside510.Records.onlyNeutral`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L496) | — | — |
| [`Inside510.squareSelection`](../papers/relay-2027-01-01/Draft-R510/Inside.lean#L511) | The classification list and the two multiplicativity relations are inputs. | — |

## Draft-R511.Inside

[Open `papers/relay-2027-01-01/Draft-R511/Inside.lean`](../papers/relay-2027-01-01/Draft-R511/Inside.lean) · 80 lines · [Study](../papers/relay-2027-01-01/Draft-R511/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R511/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside511.testSpan`](../papers/relay-2027-01-01/Draft-R511/Inside.lean#L11) | — | — |
| [`Inside511.residual`](../papers/relay-2027-01-01/Draft-R511/Inside.lean#L20) | — | — |
| [`Inside511.exactFit`](../papers/relay-2027-01-01/Draft-R511/Inside.lean#L28) | — | — |
| [`Inside511.spanProduct`](../papers/relay-2027-01-01/Draft-R511/Inside.lean#L35) | — | — |
| [`Inside511.fourInputs`](../papers/relay-2027-01-01/Draft-R511/Inside.lean#L57) | — | — |

## Draft-R512.Inside

[Open `papers/relay-2027-01-01/Draft-R512/Inside.lean`](../papers/relay-2027-01-01/Draft-R512/Inside.lean) · 324 lines · [Study](../papers/relay-2027-01-01/Draft-R512/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R512/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside512.unitInFace`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L15) | Every face unit is physically positive in the chosen cone. | — |
| [`Inside512.supportAvailable`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L73) | — | — |
| [`Inside512.squareAvailable`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L82) | — | — |
| [`Inside512.Clock.resolventGap`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L118) | The compressed resolvent separates the missing squared norm from dissipation. | — |
| [`Inside512.Clock.resolventZeroIff`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L134) | A zero gap on the whole tested subspace detects both invariance and losslessness. | — |
| [`Inside512.Bound.earlyProbe`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L184) | For an early probe phase the sine addition formula gives factor one, regardless of the final phase. | — |
| [`Inside512.Bound.uniformBound`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L198) | Uniform stopping times, with phase variables and no division at zero. | — |
| [`Inside512.Bound.uniformRate`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L207) | The normalized estimate for a positive final phase. | — |
| [`Inside512.Bound.survivalRatio`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L215) | Any positive survival lower bound gives a leakage multiplier. | — |
| [`Inside512.Bound.medianBound`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L220) | Survival at least one half gives the median guarantee. | — |
| [`Inside512.Interaction.oneSided`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L231) | A one-sided interaction cannot have a component in the Peirce half-space. | — |
| [`Inside512.Interaction.balanced`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L252) | — | — |
| [`Inside512.Moments.vanishes`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L266) | A zero weighted second moment annihilates every tested direction. | — |
| [`Inside512.Moments.flatTriple`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L277) | — | — |
| [`Inside512.Moments.residual`](../papers/relay-2027-01-01/Draft-R512/Inside.lean#L293) | — | — |

## Draft-R513.Inside

[Open `papers/relay-2027-01-01/Draft-R513/Inside.lean`](../papers/relay-2027-01-01/Draft-R513/Inside.lean) · 109 lines · [Study](../papers/relay-2027-01-01/Draft-R513/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R513/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside513.fourUnitBound`](../papers/relay-2027-01-01/Draft-R513/Inside.lean#L10) | Six pair constraints on four unit directions force a common lower bound. | — |
| [`Inside513.finiteUnitBound`](../papers/relay-2027-01-01/Draft-R513/Inside.lean#L23) | The same obstruction on any finite family of at least two directions. | — |
| [`Inside513.threeSignNonneg`](../papers/relay-2027-01-01/Draft-R513/Inside.lean#L56) | The product deficit is nonnegative. | — |
| [`Inside513.threeSignBound`](../papers/relay-2027-01-01/Draft-R513/Inside.lean#L63) | A negative product requires at least one negative factor. | — |
| [`Inside513.neutralCapacity`](../papers/relay-2027-01-01/Draft-R513/Inside.lean#L72) | A normalized mean of N mutually orthogonal preparations with self-readings bounded by one has squared norm at most 1/N. | — |
| [`Inside513.meetingZero`](../papers/relay-2027-01-01/Draft-R513/Inside.lean#L93) | If each axis mismatch dominates a nonnegative neutral mismatch, zero cost forces exact agreement of all four vectors. | — |

## Draft-R514.Inside

[Open `papers/relay-2027-01-01/Draft-R514/Inside.lean`](../papers/relay-2027-01-01/Draft-R514/Inside.lean) · 984 lines · [Study](../papers/relay-2027-01-01/Draft-R514/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R514/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside514.Candidate.domAdd`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L38) | — | — |
| [`Inside514.Candidate.domScale`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L45) | — | — |
| [`Inside514.Candidate.domTrans`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L51) | — | — |
| [`Inside514.Candidate.ofDom`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L75) | — | — |
| [`Inside514.Candidate.own`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L79) | — | — |
| [`Inside514.Candidate.smaller`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L82) | — | — |
| [`Inside514.Candidate.sqPos`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L87) | — | — |
| [`Inside514.Candidate.sq`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L97) | — | — |
| [`Inside514.Candidate.prod`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L113) | — | — |
| [`Inside514.Candidate.fullRecord`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L125) | — | — |
| [`Inside514.Candidate.nullTangent`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L149) | — | — |
| [`Inside514.Candidate.separate`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L161) | — | — |
| [`Inside514.Candidate.rayBound`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L174) | — | — |
| [`Inside514.Candidate.endpoint`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L195) | — | — |
| [`Inside514.Candidate.positiveUnitForm`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L224) | — | — |
| [`Inside514.Candidate.direction`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L249) | A failing face contains a direction of nonpositive square acting as minus the identity or zero, in suitable units. | — |
| [`Inside514.faithful`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L313) | A record whose face spans the whole space pairs strictly positively with the square of every nonzero direction. | — |
| [`Inside514.Cut.shiftInj`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L343) | A nonnegative scalar shift preserves strict positivity of the tested form. | — |
| [`Inside514.Cut.memberIff`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L364) | Injectivity on Z lifts membership of the product in Y back to the input. The product condition is necessary, as well as sufficient. | — |
| [`Inside514.Cut.mutualCut`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L382) | The other half of mutual preservation supplies the missing product. | — |
| [`Inside514.Cut.shiftCut`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L391) | One shift identity on y suffices in place of mutual preservation. | — |
| [`Inside514.Cut.oneWayCounterexample`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L402) | With only one direction of preservation, even coordinatewise multiplication on two real coordinates and a positive test give a counterexample. | — |
| [`Inside514.Candidate.localStrict`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L463) | Apply the checked R510 result only within a face where the comparison pairing is already positive definite, as supplied by induction. | — |
| [`Inside514.Candidate.forcePositive`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L511) | Positive signed differences and positive self-readings suffice. | — |
| [`Inside514.Candidate.forcedJordan`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L576) | — | — |
| [`Inside514.Device.across`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L613) | — | — |
| [`Inside514.Device.tangent`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L621) | — | — |
| [`Inside514.Device.costFlip`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L631) | — | — |
| [`Inside514.Device.costZero`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L636) | — | — |
| [`Inside514.Device.polarized`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L640) | — | — |
| [`Inside514.Device.testAll`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L649) | — | — |
| [`Inside514.Device.returnTable`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L658) | — | — |
| [`Inside514.Device.visible`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L672) | — | — |
| [`Inside514.Device.average`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L697) | — | — |
| [`Inside514.Device.identical`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L710) | — | — |
| [`Inside514.Device.recordLaw`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L743) | — | — |
| [`Inside514.Blind.adjacent`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L768) | Adjacent displacements retain almost the full squared length in their pairing. | — |
| [`Inside514.Blind.displacement`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L777) | — | — |
| [`Inside514.Blind.orbitBudget`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L787) | Induction restarts at the returned record. The initial squared norm can be kept on the left, even for zero steps. | — |
| [`Inside514.Blind.blindBound`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L803) | Dimension-free bound for every natural orbit length. | — |
| [`Inside514.Blind.blindZero`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L809) | At zero error any nonzero displacement would exhaust the unit budget. | — |
| [`Inside514.Readings.isolate`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L824) | Three midpoint observations with their subtractions invert the six permutations of the trilinear discrepancy. | — |
| [`Inside514.Readings.bound`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L828) | — | — |
| [`Inside514.Readings.repeatBound`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L834) | — | — |
| [`Inside514.Readings.align`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L842) | The two orientations of a three-axis label have squared length b. The overlap of the two specified positive records must be nonnegative. | — |
| [`Inside514.Readings.alignError`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L852) | — | — |
| [`Inside514.Readings.positiveEigenvalue`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L858) | — | — |
| [`Inside514.Frame.subsetZero`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L872) | Fixing all but one summand lets the last index be exchanged. The common vector then vanishes by a single sum of positive size. | — |
| [`Inside514.Frame.disjointRectangles`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L905) | Fix the columns first, then fix a single row. No symmetry of A is needed. | — |
| [`Inside514.Frame.disjointSquares`](../papers/relay-2027-01-01/Draft-R514/Inside.lean#L926) | In particular, two disjoint k-subsets determine every off-diagonal entry. | — |

## Draft-R515.Inside

[Open `papers/relay-2027-01-01/Draft-R515/Inside.lean`](../papers/relay-2027-01-01/Draft-R515/Inside.lean) · 520 lines · [Study](../papers/relay-2027-01-01/Draft-R515/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R515/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside515.Raw.across`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L25) | — | — |
| [`Inside515.Raw.costFlip`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L36) | — | — |
| [`Inside515.Raw.costZero`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L41) | — | — |
| [`Inside515.Raw.polarized`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L45) | — | — |
| [`Inside515.Raw.testAll`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L54) | — | — |
| [`Inside515.Raw.returnTable`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L63) | — | — |
| [`Inside515.Raw.stepHidden`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L87) | — | — |
| [`Inside515.Raw.pathHidden`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L97) | — | — |
| [`Inside515.Raw.sameFutures`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L105) | Seeing one sign against every reachable probe is sufficient at every finite continuation depth. Conversely, the empty path and one plus sign suffice. | — |
| [`Inside515.Raw.splitHidden`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L115) | — | — |
| [`Inside515.Cut.corner`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L137) | A rank cap forces the corner value on the next comb. Only agreement on the preceding rows and columns is needed. | — |
| [`Inside515.Cut.paritySplit`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L166) | The first unmatched moment gives the same parity advantage at each split. | — |
| [`Inside515.Pair.four`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L187) | The four-record identity is equivalent to associativity on observable records. | — |
| [`Inside515.Pair.firstPolar`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L206) | — | — |
| [`Inside515.Pair.secondPolar`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L215) | — | — |
| [`Inside515.Pair.twoSources`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L224) | — | — |
| [`Inside515.Rank.separate`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L246) | Coordinate agreement separates profiles without a positivity hypothesis. | — |
| [`Inside515.Rank.orthogonalZero`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L252) | A profile orthogonal to every listed record is zero. | — |
| [`Inside515.Rank.stableKernel`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L258) | Stability under comparisons with just the listed records already suffices. | — |
| [`Inside515.Rank.invariantKernel`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L264) | — | — |
| [`Inside515.Rank.readoutsSpan`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L271) | The first-sign functionals exhaust the dual even for an infinite list of probes. | — |
| [`Inside515.Rank.pairingBijective`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L288) | Left pairing with a record represents every linear functional uniquely. | — |
| [`Inside515.Rank.weightInSpan`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L299) | Any linear weight, including the distinguished t, lies in the probe span. | — |
| [`Inside515.Rank.recordsSpan`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L305) | The probes themselves span, without assuming symmetry of the pairing. | — |
| [`Inside515.Rank.representsWeight`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L320) | The representative is a signed profile. Physical realizability is a separate claim. | — |
| [`Inside515.Rank.unitOfTriples`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L328) | Invariance on the final probe slot is enough to turn the representative into a unit. | — |
| [`Inside515.Letters.heavy`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L348) | An upper bound for a cross-minus rate when the heavy supports are nested. Here h i is the minus probability for letter i against the second source. | — |
| [`Inside515.Letters.five`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L370) | A concrete five-letter exclusion using both directly observed rates. | — |
| [`Inside515.Unit.spanUnitAssoc`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L396) | Adjoining a unit preserves associativity on triples, even without an assumption that W is closed under multiplication. | — |
| [`Inside515.Unit.cubeDifference`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L413) | In an associative commutative product the difference of idempotents is fixed by cubing. A global unit is unnecessary. | — |
| [`Inside515.Unit.idempotentGap`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L427) | A uniform product bound isolates each idempotent from all others. | — |
| [`Inside515.Unit.productBound`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L454) | Finite dimension makes both the product bound and continuity automatic. | — |
| [`Inside515.Unit.compactIdempotents`](../papers/relay-2027-01-01/Draft-R515/Inside.lean#L461) | In every compact region there are only finitely many idempotents. | — |

## Draft-R516.Inside

[Open `papers/relay-2027-01-01/Draft-R516/Inside.lean`](../papers/relay-2027-01-01/Draft-R516/Inside.lean) · 875 lines · [Study](../papers/relay-2027-01-01/Draft-R516/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R516/Inside-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside516.Fiber.weightedZero`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L10) | Strictly positive weights leave no untested members of the finite family. | — |
| [`Inside516.Fiber.residualZero`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L18) | A zero average squared residual identifies the returned vector in every context. | — |
| [`Inside516.Fiber.scalarZero`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L34) | The scalar version allows a weight test by paired trials in the same context. | — |
| [`Inside516.Fiber.extendProducts`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L41) | The nominal and realized carriers can be different. No surjectivity is needed. | — |
| [`Inside516.Fiber.basisEmbedding`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L55) | Exact product and weight checks on a basis imply an isometric embedding. | — |
| [`Inside516.Fiber.finiteEmbedding`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L82) | The two averaged squared-residual tests give the complete conclusion in each hidden context. There is no inference that every physical vector is reached. | — |
| [`Inside516.Paths.chartEval`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L156) | — | — |
| [`Inside516.Paths.chartRead`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L166) | — | — |
| [`Inside516.Paths.chartScore`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L169) | — | — |
| [`Inside516.Paths.adaptiveRead`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L178) | — | — |
| [`Inside516.Paths.sharedMixture`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L187) | A mixture has the same scores whenever each fixed context agrees. No averaging over independently redrawn contexts at internal nodes is assumed. | — |
| [`Inside516.Paths.transport`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L210) | — | — |
| [`Inside516.Paths.transportRead`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L218) | — | — |
| [`Inside516.Support.split`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L233) | Self-adjoint D gives an algebraic decomposition into its kernel and range. | — |
| [`Inside516.Support.deficit`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L257) | On the span of the face of s=p+q, take D=L\_(p-q), K=L\_((p-q)^2), S=L\_s. Their commutations and the positive action of S yield the support bound. | — |
| [`Inside516.Center.perContext`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L304) | Zero pooled squared length controls every positive-mass component. | — |
| [`Inside516.Center.center`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L318) | Saturation of the averaged center reading forces the support pointwise. | — |
| [`Inside516.Center.sharp`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L339) | A bounded average of one leaves no room for variation. | — |
| [`Inside516.Six.sixOrthogonal`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L379) | Three additional square tests determine all three mixed products. There is no norm, inner product, or associativity hypothesis. | — |
| [`Inside516.Six.spinProduct`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L404) | The transported product is the four-dimensional spin-factor Jordan product. This is a multiplication identity, with no assertion that the map is injective. | — |
| [`Inside516.Six.sixSpin`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L415) | — | — |
| [`Inside516.Six.sixIndependent`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L424) | A nonzero unit forces independent directions. A second, different axis eliminates the scalar term left by multiplying the relation by the first axis. | — |
| [`Inside516.Six.sixInjective`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L448) | — | — |
| [`Inside516.Line.distanceBudget`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L467) | A two-leg error estimate needs only nonnegativity and the triangle inequality. | — |
| [`Inside516.Line.zeroIffFixed`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L482) | Common fixed vectors are exactly the zeros of the summed residual. | — |
| [`Inside516.Line.robustAxis`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L494) | A candidate axis fixed by the ideal maps has measured residual at most the sum of squared error budgets. Neither map family need be linear. | — |
| [`Inside516.Line.perturbedAxis`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L505) | The same measurement bound with an additional axis mismatch per map. | — |
| [`Inside516.Line.normalEnergy`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L523) | — | — |
| [`Inside516.Line.normalKernel`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L529) | — | — |
| [`Inside516.Line.excludeAxis`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L541) | A uniform lower bound above the error budget excludes any ideal family with a common unit fixed vector within those errors. | — |
| [`Inside516.Line.halfTurns`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L569) | — | — |
| [`Inside516.Line.individualAxes`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L575) | — | — |
| [`Inside516.Line.halfTurnEnergy`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L579) | — | — |
| [`Inside516.Line.halfTurnGap`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L585) | — | — |
| [`Inside516.Line.noCommonAxis`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L590) | — | — |
| [`Inside516.Phase.cancelOffset`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L617) | A single channel uses its same affine calibration for both endpoints. | — |
| [`Inside516.Phase.scaleU`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L635) | — | — |
| [`Inside516.Phase.scaleV`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L644) | — | — |
| [`Inside516.Phase.scaleM`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L652) | — | — |
| [`Inside516.Phase.scaleW`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L658) | Only the positive real gain survives the two complex channel phases. | — |
| [`Inside516.Phase.affineW`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L670) | — | — |
| [`Inside516.Phase.affineImaginary`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L676) | — | — |
| [`Inside516.Phase.affineSigns`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L684) | Zero and both strict signs are preserved when neither channel loses its signal. | — |
| [`Inside516.Phase.reverseFirst`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L699) | An orientation reversal is not complex-affine. Reversing just the first channel leaves this ordered statistic unchanged. | — |
| [`Inside516.Phase.reverseSecond`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L710) | Reversing just the second channel conjugates the statistic, reversing its imaginary part. Both orders matter for an orientation test. | — |
| [`Inside516.Accuracy.truncate`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L727) | Scalar spectral truncation on the full unit interval. | — |
| [`Inside516.Accuracy.signedCenter`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L740) | In expectation, a signed center controls both squared distance and missing mass. | — |
| [`Inside516.Accuracy.recover`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L747) | The inverse of the four off-diagonal row sums. | — |
| [`Inside516.Accuracy.recoverBound`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L752) | Errors on the mixed cubic equations control each missing component. | — |
| [`Inside516.Accuracy.pooledShift`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L760) | Scalar sharpness example with the rare device switched on with probability p. | — |
| [`Inside516.Selection.scalar`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L771) | The scalar inequality on an associative coordinate. | — |
| [`Inside516.Selection.associative`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L779) | Any finite positive weighting, with source y normalized. | — |
| [`Inside516.Selection.radius`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L792) | Selection radius necessary when each of the three means is within r. | — |
| [`Inside516.Selection.binary`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L799) | Binary simultaneous assignments, where a,b,c,d denote labels 1,2,4,5. | — |
| [`Inside516.Selection.binaryRadius`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L804) | — | — |
| [`Inside516.Selection.score`](../papers/relay-2027-01-01/Draft-R516/Inside.lean#L812) | The score bound including an allowed shift from one reference distribution. | — |

## Draft-R517.Arc

[Open `papers/relay-2027-01-01/Draft-R517/Arc.lean`](../papers/relay-2027-01-01/Draft-R517/Arc.lean) · 217 lines · [Study](../papers/relay-2027-01-01/Draft-R517/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R517/Arc-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside517.Arc.regroup`](../papers/relay-2027-01-01/Draft-R517/Arc.lean#L12) | Regroup the two contributions of each edge around its interior vertices. Edges have indices 0 through k-1. Interior vertex i+1 has index i in the right sum. | — |
| [`Inside517.Arc.stepWindow`](../papers/relay-2027-01-01/Draft-R517/Arc.lean#L26) | In the strictly shorter-than-a-semicircle case the coefficient is positive. | — |
| [`Inside517.Arc.weightedEdge`](../papers/relay-2027-01-01/Draft-R517/Arc.lean#L45) | The local inequality is just the square of the weighted difference. | — |
| [`Inside517.Arc.weightedPath`](../papers/relay-2027-01-01/Draft-R517/Arc.lean#L57) | Weighted discrete Dirichlet bound for a path with zero endpoints. No ambient norm, strict positivity, or finite dimension is needed. | — |
| [`Inside517.Arc.sinePath`](../papers/relay-2027-01-01/Draft-R517/Arc.lean#L89) | The first sine mode supplies all weights, including both boundary values. | — |
| [`Inside517.Arc.arcGap`](../papers/relay-2027-01-01/Draft-R517/Arc.lean#L113) | The comparison deficit controls the entire squared deviation from an arc. The center condition and norm bound are used only at interior vertices. | — |
| [`Inside517.Arc.arcUnique`](../papers/relay-2027-01-01/Draft-R517/Arc.lean#L159) | No interior point can move if the observed path scores at least as well as the prescribed short arc and the form separates vectors. | — |
| [`Inside517.Arc.deviceArc`](../papers/relay-2027-01-01/Draft-R517/Arc.lean#L189) | R514 specialization with no norm identification required. | — |

## Draft-R517.Clock

[Open `papers/relay-2027-01-01/Draft-R517/Clock.lean`](../papers/relay-2027-01-01/Draft-R517/Clock.lean) · 171 lines · [Study](../papers/relay-2027-01-01/Draft-R517/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R517/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside517.Clock.selfBound`](../papers/relay-2027-01-01/Draft-R517/Clock.lean#L9) | The minus branch bounds the squared reading of each physical state. | — |
| [`Inside517.Clock.endOfRay`](../papers/relay-2027-01-01/Draft-R517/Clock.lean#L18) | The largest allowed point along a ray is forced to the unit shell by closure of the positive branch, provided an initial positive step exists. | — |
| [`Inside517.Clock.trineRay`](../papers/relay-2027-01-01/Draft-R517/Clock.lean#L60) | The algebra on an ordered trine supplies the required physical ray. | — |
| [`Inside517.Clock.trineDiameter`](../papers/relay-2027-01-01/Draft-R517/Clock.lean#L80) | The two ends occur with the same positive coefficient. | — |
| [`Inside517.Clock.forcedCenter`](../papers/relay-2027-01-01/Draft-R517/Clock.lean#L103) | Two physical diameters of the same direction and saturated length cannot have different centers. | — |
| [`Inside517.Clock.clock`](../papers/relay-2027-01-01/Draft-R517/Clock.lean#L119) | Two successive steps on a trine force the third for any positive, weight-preserving linear map. There is no invertibility assumption. | — |

## Draft-R517.Return

[Open `papers/relay-2027-01-01/Draft-R517/Return.lean`](../papers/relay-2027-01-01/Draft-R517/Return.lean) · 140 lines · [Study](../papers/relay-2027-01-01/Draft-R517/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R517/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside517.Return.associativeBound`](../papers/relay-2027-01-01/Draft-R517/Return.lean#L11) | Associativity forbids a negative mean of the two recorded signs' product. | — |
| [`Inside517.Return.cap`](../papers/relay-2027-01-01/Draft-R517/Return.lean#L30) | An idempotent measures at most the full weight of any record. | — |
| [`Inside517.Return.midpoint`](../papers/relay-2027-01-01/Draft-R517/Return.lean#L49) | At half a coarse step, the best possible intermediate record is forced. The error in the two readings bounds its squared distance. | — |
| [`Inside517.Return.cycle`](../papers/relay-2027-01-01/Draft-R517/Return.lean#L108) | One experiment on three iterates of a single positive step. The extremal mean forces a genuine period of three on this record. | — |

## Draft-R517.Trine

[Open `papers/relay-2027-01-01/Draft-R517/Trine.lean`](../papers/relay-2027-01-01/Draft-R517/Trine.lean) · 198 lines · [Study](../papers/relay-2027-01-01/Draft-R517/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R517/Trine-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside517.Trine.swap`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L13) | — | — |
| [`Inside517.Trine.rot`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L17) | — | — |
| [`Inside517.Trine.expand`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L21) | — | — |
| [`Inside517.Trine.budget`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L30) | The exact deficit identity, with only symmetry of the triple form. | — |
| [`Inside517.Trine.signProduct`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L41) | Both first-sign branches contribute to the expectation of the two-sign product. | — |
| [`Inside517.Trine.diagonal`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L48) | — | — |
| [`Inside517.Trine.zeroPair`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L65) | A nonnegative quadratic form annihilates its null directions against all probes. | — |
| [`Inside517.Trine.splitDeficit`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L85) | — | — |
| [`Inside517.Trine.exactRow`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L92) | A vanishing term fixes the source and its two products as full records. | — |
| [`Inside517.Trine.solveRow`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L112) | — | — |
| [`Inside517.Trine.converse`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L130) | — | — |
| [`Inside517.Trine.three`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L139) | Rank-free bound and exact multiplication table under three local quadratic tests. | — |
| [`Inside517.Trine.quadratic`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L157) | — | — |
| [`Inside517.Trine.repeatBound`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L166) | — | — |
| [`Inside517.Trine.singleTrial`](../papers/relay-2027-01-01/Draft-R517/Trine.lean#L175) | Direct consequence of the R514 device hypotheses. | — |

## Draft-R518.Bridge

[Open `papers/relay-2027-01-01/Draft-R518/Bridge.lean`](../papers/relay-2027-01-01/Draft-R518/Bridge.lean) · 54 lines · [Study](../papers/relay-2027-01-01/Draft-R518/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R518/Bridge-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside518.Bridge.mixtures`](../papers/relay-2027-01-01/Draft-R518/Bridge.lean#L11) | — | — |
| [`Inside518.Bridge.recover`](../papers/relay-2027-01-01/Draft-R518/Bridge.lean#L19) | — | — |
| [`Inside518.Bridge.experiment`](../papers/relay-2027-01-01/Draft-R518/Bridge.lean#L30) | Direct sign bound from three product frames, four calibrated linear combinations and a control reading. No given Bell preparation or matrix type. | — |

## Draft-R518.Certificate

[Open `papers/relay-2027-01-01/Draft-R518/Certificate.lean`](../papers/relay-2027-01-01/Draft-R518/Certificate.lean) · 81 lines · [Study](../papers/relay-2027-01-01/Draft-R518/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R518/Certificate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside518.Certificate.noProperPart`](../papers/relay-2027-01-01/Draft-R518/Certificate.lean#L7) | A sub-idempotent cannot use the entire trace budget and be proper. Strict positivity for the difference is supplied by R514. | — |
| [`Inside518.Certificate.traceBudget`](../papers/relay-2027-01-01/Draft-R518/Certificate.lean#L18) | A weight near one leaves little room to rescale the overlap readings. | — |
| [`Inside518.Certificate.strongPair`](../papers/relay-2027-01-01/Draft-R518/Certificate.lean#L23) | — | — |
| [`Inside518.Certificate.weakPair`](../papers/relay-2027-01-01/Draft-R518/Certificate.lean#L34) | — | — |
| [`Inside518.Certificate.rankBound`](../papers/relay-2027-01-01/Draft-R518/Certificate.lean#L43) | Four strong pairs and two weak pairs exclude rank at most three. | — |
| [`Inside518.Certificate.tripleGap`](../papers/relay-2027-01-01/Draft-R518/Certificate.lean#L52) | The scaled triple stays strictly below the product of the strong pairs. | — |
| [`Inside518.Certificate.rotation`](../papers/relay-2027-01-01/Draft-R518/Certificate.lean#L68) | A rotation estimate with a sum-of-squares certificate. | — |

## Draft-R518.Guard

[Open `papers/relay-2027-01-01/Draft-R518/Guard.lean`](../papers/relay-2027-01-01/Draft-R518/Guard.lean) · 102 lines · [Study](../papers/relay-2027-01-01/Draft-R518/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R518/Guard-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside518.Guard.oneSquare`](../papers/relay-2027-01-01/Draft-R518/Guard.lean#L14) | A single tested square suffices for the one-sided Cauchy estimate. | — |
| [`Inside518.Guard.residual`](../papers/relay-2027-01-01/Draft-R518/Guard.lean#L29) | Only the two tested products with the reference need to act as a unit under the readout. No identity on the rest of the space is required. | — |
| [`Inside518.Guard.guard`](../papers/relay-2027-01-01/Draft-R518/Guard.lean#L43) | The three guarded readings. XU, XV and XW denote the tested joint observables. F supplies the protected reference direction. | — |
| [`Inside518.Guard.deviceGuard`](../papers/relay-2027-01-01/Draft-R518/Guard.lean#L72) | In R514, fixing the joint record by multiplication with e suffices. Positivity of all tested squares follows from physicality of that record. | — |

## Draft-R518.Memory

[Open `papers/relay-2027-01-01/Draft-R518/Memory.lean`](../papers/relay-2027-01-01/Draft-R518/Memory.lean) · 145 lines · [Study](../papers/relay-2027-01-01/Draft-R518/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R518/Memory-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside518.Memory.zeroSlope`](../papers/relay-2027-01-01/Draft-R518/Memory.lean#L12) | A nonnegative affine function on the real line has zero slope. | — |
| [`Inside518.Memory.tested`](../papers/relay-2027-01-01/Draft-R518/Memory.lean#L20) | A single test detects no mixed defect against a direction whose square defect vanishes under that test. Only tests on the affine line are used. | — |
| [`Inside518.Memory.intertwine`](../papers/relay-2027-01-01/Draft-R518/Memory.lean#L38) | Separating tests lift the scalar calculation to a product identity, even between different input and output spaces. | — |
| [`Inside518.Memory.protectedReference`](../papers/relay-2027-01-01/Draft-R518/Memory.lean#L51) | Fixing an observable and its square forces commutation with Jordan multiplication by the observable. | — |
| [`Inside518.Memory.twoAxes`](../papers/relay-2027-01-01/Draft-R518/Memory.lean#L76) | Protecting X and Z leaves a separate linear map on the Y coefficient. | — |
| [`Inside518.Memory.twoAxesConverse`](../papers/relay-2027-01-01/Draft-R518/Memory.lean#L114) | Commutation alone puts no equality requirement on g. Other device conditions, such as the square inequality, must be checked separately. | — |
| [`Inside518.Memory.threeAxes`](../papers/relay-2027-01-01/Draft-R518/Memory.lean#L120) | The third protected multiplication identifies the remaining coefficient. | — |

## Draft-R518.Mirror

[Open `papers/relay-2027-01-01/Draft-R518/Mirror.lean`](../papers/relay-2027-01-01/Draft-R518/Mirror.lean) · 75 lines · [Study](../papers/relay-2027-01-01/Draft-R518/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R518/Mirror-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside518.Mirror.pairSum`](../papers/relay-2027-01-01/Draft-R518/Mirror.lean#L7) | — | — |
| [`Inside518.Mirror.frameSum`](../papers/relay-2027-01-01/Draft-R518/Mirror.lean#L13) | Four nonnegative experiments remove all cross terms. | — |
| [`Inside518.Mirror.lower`](../papers/relay-2027-01-01/Draft-R518/Mirror.lean#L26) | Keep three reference axes, flip just the middle system axis. The last frame has the four joint directions. | — |
| [`Inside518.Mirror.device`](../papers/relay-2027-01-01/Draft-R518/Mirror.lean#L50) | R514 nonnegative overlaps suffice for the game. | — |
| [`Inside518.Mirror.plusRate`](../papers/relay-2027-01-01/Draft-R518/Mirror.lean#L60) | — | — |

## Draft-R518.Ray

[Open `papers/relay-2027-01-01/Draft-R518/Ray.lean`](../papers/relay-2027-01-01/Draft-R518/Ray.lean) · 76 lines · [Study](../papers/relay-2027-01-01/Draft-R518/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R518/Ray-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside518.Ray.endpoint`](../papers/relay-2027-01-01/Draft-R518/Ray.lean#L11) | If the base acts as a common scalar below one, any positive step toward the normalized idempotent already forces the endpoint to be physical. The base itself need not be supplied as a physical record. | — |
| [`Inside518.Ray.quarter`](../papers/relay-2027-01-01/Draft-R518/Ray.lean#L67) | The quarter-scale reference and the one-third physical step. | — |

## Draft-R518.Settings

[Open `papers/relay-2027-01-01/Draft-R518/Settings.lean`](../papers/relay-2027-01-01/Draft-R518/Settings.lean) · 40 lines · [Study](../papers/relay-2027-01-01/Draft-R518/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R518/Settings-log.txt)

This source has no named theorem or lemma declarations.

## Draft-R519.Cycle

[Open `papers/relay-2027-01-01/Draft-R519/Cycle.lean`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean) · 110 lines · [Study](../papers/relay-2027-01-01/Draft-R519/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R519/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside519.Cycle.telescope`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L18) | The three conjugates telescope before using the order-three laws. | — |
| [`Inside519.Cycle.cycle`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L23) | — | — |
| [`Inside519.Cycle.conjugateSquare`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L27) | — | — |
| [`Inside519.Cycle.involutions`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L34) | Three involutions with reversed product one necessarily commute in the first two slots, and either product is the third involution. | — |
| [`Inside519.Cycle.translated`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L47) | The two order-three elements and one order-two product force the full commuting relation among the three translated products. | — |
| [`Inside519.Cycle.continuousBound`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L56) | The unconstrained parabola has its maximum at t = 4/7. | — |
| [`Inside519.Cycle.discreteBound`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L60) | — | — |
| [`Inside519.Cycle.triangle`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L64) | — | — |
| [`Inside519.Cycle.dominant`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L71) | The certificate equals the sum of the three squared weights, which is bounded by any common upper bound on the weights. | — |
| [`Inside519.Cycle.readout`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L80) | — | — |
| [`Inside519.Cycle.forceScores`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L87) | — | — |
| [`Inside519.Cycle.pooled`](../papers/relay-2027-01-01/Draft-R519/Cycle.lean#L94) | — | — |

## Draft-R519.Gap

[Open `papers/relay-2027-01-01/Draft-R519/Gap.lean`](../papers/relay-2027-01-01/Draft-R519/Gap.lean) · 212 lines · [Study](../papers/relay-2027-01-01/Draft-R519/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R519/Gap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside519.Gap.homogeneous`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L21) | A uniform residual bound on the unit vectors of a candidate subspace extends homogeneously, including the zero vector. | — |
| [`Inside519.Gap.orthogonalLeak`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L34) | The gap controls the entire orthogonal error, even in an infinite ambient space. Only annihilation on F and the gap on its complement enter. | — |
| [`Inside519.Gap.leakage`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L44) | — | — |
| [`Inside519.Gap.unique`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L55) | At zero residual the kernel and equal finite rank already give uniqueness, even without any quantitative gap. | — |
| [`Inside519.Gap.lift`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L67) | Below unit leakage, the projection from the candidate onto the protected space is injective, hence surjective in equal finite rank. | — |
| [`Inside519.Gap.reverseLeak`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L91) | Equal rank gives the same leakage bound in the opposite direction, with no loss of constant. | — |
| [`Inside519.Gap.dualLeak`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L126) | Passing to orthogonal complements reverses the direction of the bound. This part does not require finite rank. | — |
| [`Inside519.Gap.projectionBound`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L148) | The two complementary error terms are orthogonal. Equal finite rank therefore upgrades directional leakage to the same operator norm bound. | — |
| [`Inside519.Gap.certify`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L175) | The observable residual and the gap certify the entire projection. | — |
| [`Inside519.Gap.twoCandidates`](../papers/relay-2027-01-01/Draft-R519/Gap.lean#L186) | Two competing equal-rank candidates cannot disagree by more than the sum of their certified errors. | — |

## Draft-R519.Glue

[Open `papers/relay-2027-01-01/Draft-R519/Glue.lean`](../papers/relay-2027-01-01/Draft-R519/Glue.lean) · 124 lines · [Study](../papers/relay-2027-01-01/Draft-R519/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R519/Glue-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside519.Glue.unique`](../papers/relay-2027-01-01/Draft-R519/Glue.lean#L21) | A chart map is uniquely determined by the named records. | — |
| [`Inside519.Glue.compose`](../papers/relay-2027-01-01/Draft-R519/Glue.lean#L28) | Direct transport and transport through a third chart agree. | — |
| [`Inside519.Glue.loop`](../papers/relay-2027-01-01/Draft-R519/Glue.lean#L35) | — | — |
| [`Inside519.Glue.extendPairs`](../papers/relay-2027-01-01/Draft-R519/Glue.lean#L42) | Bilinear identities tested on every pair of named inputs extend to all inputs. The output comparison may be scalar or vector valued. | — |
| [`Inside519.Glue.gram`](../papers/relay-2027-01-01/Draft-R519/Glue.lean#L66) | Matching Gram tables imply preservation of the full bilinear pairing. No positivity, symmetry or nondegeneracy is needed for this step. | — |
| [`Inside519.Glue.identify`](../papers/relay-2027-01-01/Draft-R519/Glue.lean#L75) | Only the output pairing needs to distinguish records in its right slot. | — |
| [`Inside519.Glue.intertwine`](../papers/relay-2027-01-01/Draft-R519/Glue.lean#L93) | Matching transition readings force the same chart map to transport the transition itself. | — |
| [`Inside519.Glue.product`](../papers/relay-2027-01-01/Draft-R519/Glue.lean#L107) | Matching triple readings suffice to transport a bilinear product. No algebra identities for the products are assumed. | — |

## Draft-R519.Readings

[Open `papers/relay-2027-01-01/Draft-R519/Readings.lean`](../papers/relay-2027-01-01/Draft-R519/Readings.lean) · 62 lines · [Study](../papers/relay-2027-01-01/Draft-R519/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R519/Readings-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside519.Readings.defect`](../papers/relay-2027-01-01/Draft-R519/Readings.lean#L15) | The computed return defect estimates the commutator norm. The interval restriction comes from the lift trace. | — |
| [`Inside519.Readings.axes`](../papers/relay-2027-01-01/Draft-R519/Readings.lean#L22) | Coordinates are squared lengths along the bisectors and the normal. | — |
| [`Inside519.Readings.support`](../papers/relay-2027-01-01/Draft-R519/Readings.lean#L26) | — | — |
| [`Inside519.Readings.polar`](../papers/relay-2027-01-01/Draft-R519/Readings.lean#L35) | — | — |
| [`Inside519.Readings.branch`](../papers/relay-2027-01-01/Draft-R519/Readings.lean#L39) | The two signs of the trace of the square must be separated. | — |
| [`Inside519.Readings.chord`](../papers/relay-2027-01-01/Draft-R519/Readings.lean#L45) | — | — |
| [`Inside519.Readings.pass`](../papers/relay-2027-01-01/Draft-R519/Readings.lean#L50) | The error interval controls the strict decision, given exact returns. | — |

## Draft-R519.Sharp

[Open `papers/relay-2027-01-01/Draft-R519/Sharp.lean`](../papers/relay-2027-01-01/Draft-R519/Sharp.lean) · 40 lines · [Study](../papers/relay-2027-01-01/Draft-R519/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R519/Sharp-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside519.Sharp.ellipse`](../papers/relay-2027-01-01/Draft-R519/Sharp.lean#L13) | — | — |
| [`Inside519.Sharp.segment`](../papers/relay-2027-01-01/Draft-R519/Sharp.lean#L19) | — | — |
| [`Inside519.Sharp.weight`](../papers/relay-2027-01-01/Draft-R519/Sharp.lean#L23) | — | — |
| [`Inside519.Sharp.attained`](../papers/relay-2027-01-01/Draft-R519/Sharp.lean#L31) | — | — |

## Draft-R519.Split

[Open `papers/relay-2027-01-01/Draft-R519/Split.lean`](../papers/relay-2027-01-01/Draft-R519/Split.lean) · 122 lines · [Study](../papers/relay-2027-01-01/Draft-R519/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R519/Split-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside519.Split.memFixed`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L18) | — | — |
| [`Inside519.Split.fixedPoint`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L21) | — | — |
| [`Inside519.Split.projectValue`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L32) | — | — |
| [`Inside519.Split.plus`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L36) | — | — |
| [`Inside519.Split.minus`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L41) | — | — |
| [`Inside519.Split.coordinates`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L67) | — | — |
| [`Inside519.Split.recover`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L72) | — | — |
| [`Inside519.Split.swap`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L77) | — | — |
| [`Inside519.Split.sign`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L83) | — | — |
| [`Inside519.Split.gate`](../papers/relay-2027-01-01/Draft-R519/Split.lean#L95) | A gate preserving both reference actions acts by the same linear map on the two copies. It need not be invertible. | — |

## Draft-R519.Transport

[Open `papers/relay-2027-01-01/Draft-R519/Transport.lean`](../papers/relay-2027-01-01/Draft-R519/Transport.lean) · 110 lines · [Study](../papers/relay-2027-01-01/Draft-R519/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R519/Transport-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside519.Transport.defect`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L18) | The unit-input test bounds the defect at every scale. | — |
| [`Inside519.Transport.relative`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L31) | A gain bound on the selected input alone suffices for a relative error bound on its transported record. No orthogonality is assumed. | — |
| [`Inside519.Transport.fixed`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L42) | — | — |
| [`Inside519.Transport.image`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L50) | A surjective exact transport takes the whole first range onto the second range. Neither endomorphism needs to be a projection. | — |
| [`Inside519.Transport.chain`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L64) | The defect of a composite is the transported first defect plus the second defect evaluated on the transported input. | — |
| [`Inside519.Transport.compose`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L69) | — | — |
| [`Inside519.Transport.twoSteps`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L75) | Error propagation through a second chart, including its amplification of the first chart's discrepancy. | — |
| [`Inside519.Transport.alignment`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L87) | In four levels the two rank-four projections and the overlap determine the sign mean. The moment contractions are inputs here. | — |
| [`Inside519.Transport.loss`](../papers/relay-2027-01-01/Draft-R519/Transport.lean#L91) | — | — |

## Draft-R520.Bounds

[Open `papers/relay-2027-01-01/Draft-R520/Bounds.lean`](../papers/relay-2027-01-01/Draft-R520/Bounds.lean) · 82 lines · [Study](../papers/relay-2027-01-01/Draft-R520/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R520/Bounds-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside520.Bounds.tangent`](../papers/relay-2027-01-01/Draft-R520/Bounds.lean#L16) | For a positive x, insert log x in the second slot and supply its tangent bound. Only this scalar consequence of the logarithm is used. | — |
| [`Inside520.Bounds.budget`](../papers/relay-2027-01-01/Draft-R520/Bounds.lean#L22) | A nonnegative unused budget bounds the amplitude as well as any smaller quadratic cost. | — |
| [`Inside520.Bounds.budgetFour`](../papers/relay-2027-01-01/Draft-R520/Bounds.lean#L30) | — | — |
| [`Inside520.Bounds.weighted`](../papers/relay-2027-01-01/Draft-R520/Bounds.lean#L36) | Propagate the two individual quadratic budgets through the weighted error estimate. The signs of h, c and q are unnecessary. | — |
| [`Inside520.Bounds.sign`](../papers/relay-2027-01-01/Draft-R520/Bounds.lean#L46) | The squared estimates initially control only the absolute value of a. The triple return rules out its nonpositive branch. | — |
| [`Inside520.Bounds.cubic`](../papers/relay-2027-01-01/Draft-R520/Bounds.lean#L60) | Convert the cubic deficit to a displacement bound. Nonnegative d suffices, and no separate upper bound on the eigenvalue is required. | — |
| [`Inside520.Bounds.negative`](../papers/relay-2027-01-01/Draft-R520/Bounds.lean#L68) | The strict squared comparison and the linear cap determine the sign. | — |

## Draft-R520.Counts

[Open `papers/relay-2027-01-01/Draft-R520/Counts.lean`](../papers/relay-2027-01-01/Draft-R520/Counts.lean) · 108 lines · [Study](../papers/relay-2027-01-01/Draft-R520/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R520/Counts-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside520.Counts.unrestricted`](../papers/relay-2027-01-01/Draft-R520/Counts.lean#L16) | The larger parity can be assigned to either promise, but only the loss parity must also fit the k available affine zeros. | — |
| [`Inside520.Counts.oriented`](../papers/relay-2027-01-01/Draft-R520/Counts.lean#L24) | With the orientation promise the total number of edge factors is n regardless of which parity is assigned to loss. | — |
| [`Inside520.Counts.parity`](../papers/relay-2027-01-01/Draft-R520/Counts.lean#L31) | The two support sizes are the actual counts on the inclusive grid. | — |
| [`Inside520.Counts.support`](../papers/relay-2027-01-01/Draft-R520/Counts.lean#L56) | Exact feasibility for the unrestricted construction, expressed using the actual two supports and the minimum of the five degree bounds. | — |
| [`Inside520.Counts.orientedSupport`](../papers/relay-2027-01-01/Draft-R520/Counts.lean#L65) | — | — |
| [`Inside520.Counts.edgeFactors`](../papers/relay-2027-01-01/Draft-R520/Counts.lean#L76) | Count one factor for each incident edge at a selected grid vertex. Every edge has exactly one selected endpoint under any alternating label. | — |
| [`Inside520.Counts.parityFactors`](../papers/relay-2027-01-01/Draft-R520/Counts.lean#L92) | — | — |

## Draft-R520.Degree

[Open `papers/relay-2027-01-01/Draft-R520/Degree.lean`](../papers/relay-2027-01-01/Draft-R520/Degree.lean) · 97 lines · [Study](../papers/relay-2027-01-01/Draft-R520/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R520/Degree-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside520.Degree.geometric`](../papers/relay-2027-01-01/Draft-R520/Degree.lean#L17) | The sampled m-th power is a geometric sum with ratio z^m. | — |
| [`Inside520.Degree.vanish`](../papers/relay-2027-01-01/Draft-R520/Degree.lean#L25) | A frequency whose ratio is nontrivial vanishes on a full cycle. | — |
| [`Inside520.Degree.agree`](../papers/relay-2027-01-01/Draft-R520/Degree.lean#L31) | — | — |
| [`Inside520.Degree.survive`](../papers/relay-2027-01-01/Draft-R520/Degree.lean#L36) | At frequency n the offset is retained. | — |
| [`Inside520.Degree.distinguish`](../papers/relay-2027-01-01/Draft-R520/Degree.lean#L43) | In arbitrary characteristic the number of samples must remain nonzero in the field for the two unnormalized sums to differ. | — |
| [`Inside520.Degree.polynomial`](../papers/relay-2027-01-01/Draft-R520/Degree.lean#L51) | For a rotation of exact order n, all polynomial readings of degree strictly below n agree across offsets, including the constant term. | — |
| [`Inside520.Degree.firstDifference`](../papers/relay-2027-01-01/Draft-R520/Degree.lean#L66) | The exact change at the first surviving degree comes entirely from the leading coefficient. | — |
| [`Inside520.Degree.threshold`](../papers/relay-2027-01-01/Draft-R520/Degree.lean#L78) | In characteristic zero the first surviving frequency separates the offsets whenever their nth powers differ. | — |

## Draft-R520.Differences

[Open `papers/relay-2027-01-01/Draft-R520/Differences.lean`](../papers/relay-2027-01-01/Draft-R520/Differences.lean) · 137 lines · [Study](../papers/relay-2027-01-01/Draft-R520/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R520/Differences-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside520.Differences.stencil`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L16) | Convert the alternating binomial sum to mathlib's forward difference convention, with an arbitrary starting point. | — |
| [`Inside520.Differences.lower`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L30) | Every ordinary moment strictly below n cancels. | — |
| [`Inside520.Differences.first`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L36) | The first surviving moment is exactly the signed factorial. | — |
| [`Inside520.Differences.polynomial`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L42) | — | — |
| [`Inside520.Differences.leading`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L46) | — | — |
| [`Inside520.Differences.disjoint`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L54) | The signs select disjoint supports and both weights are nonnegative. | — |
| [`Inside520.Differences.mass`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L66) | The common denominator 2^n normalizes both whenever n is positive. | — |
| [`Inside520.Differences.contrast`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L78) | Difference in the two normalized readings for any observable. | — |
| [`Inside520.Differences.matching`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L87) | — | — |
| [`Inside520.Differences.separate`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L93) | — | — |
| [`Inside520.Differences.finiteObserver`](../papers/relay-2027-01-01/Draft-R520/Differences.lean#L104) | One pair of distributions, with the same law for every lower degree reading. The top moment is a direct way to distinguish the distributions. | — |

## Draft-R520.Orientation

[Open `papers/relay-2027-01-01/Draft-R520/Orientation.lean`](../papers/relay-2027-01-01/Draft-R520/Orientation.lean) · 98 lines · [Study](../papers/relay-2027-01-01/Draft-R520/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R520/Orientation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside520.Orientation.approximate`](../papers/relay-2027-01-01/Draft-R520/Orientation.lean#L20) | Three aggregate error budgets suffice. Here s is the sum of the three translated projections. No group structure is needed for the bound. | — |
| [`Inside520.Orientation.sizeOfSum`](../papers/relay-2027-01-01/Draft-R520/Orientation.lean#L33) | Three equal-length translates with pairwise inner products at most half the squared length have a bounded sum. | — |
| [`Inside520.Orientation.orientation`](../papers/relay-2027-01-01/Draft-R520/Orientation.lean#L41) | Exact cyclic readings force at least one third of the squared norm to remain outside the projection. | — |
| [`Inside520.Orientation.cyclic`](../papers/relay-2027-01-01/Draft-R520/Orientation.lean#L54) | For an actual cycle only one pairwise bound must be supplied. | — |
| [`Inside520.Orientation.reversal`](../papers/relay-2027-01-01/Draft-R520/Orientation.lean#L68) | A triple return and a one-step reversal cannot both be accurate on the same nonzero input. | — |
| [`Inside520.Orientation.exactReturn`](../papers/relay-2027-01-01/Draft-R520/Orientation.lean#L85) | — | — |

## Draft-R520.Routes

[Open `papers/relay-2027-01-01/Draft-R520/Routes.lean`](../papers/relay-2027-01-01/Draft-R520/Routes.lean) · 88 lines · [Study](../papers/relay-2027-01-01/Draft-R520/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R520/Routes-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside520.Routes.uncertainty`](../papers/relay-2027-01-01/Draft-R520/Routes.lean#L24) | Two-sided uncertainty in the measured defect. The target error is weighted by the actual output size, even if this particular input shrinks. | — |
| [`Inside520.Routes.exclude`](../papers/relay-2027-01-01/Draft-R520/Routes.lean#L41) | A single discrepancy larger than its error budget excludes exact intertwining at that input. | — |
| [`Inside520.Routes.pointwise`](../papers/relay-2027-01-01/Draft-R520/Routes.lean#L52) | — | — |
| [`Inside520.Routes.transfer`](../papers/relay-2027-01-01/Draft-R520/Routes.lean#L58) | The uniform bound follows by applying the upper gain a second time. | — |
| [`Inside520.Routes.fixed`](../papers/relay-2027-01-01/Draft-R520/Routes.lean#L65) | For a fixed input the error on the target side costs b directly. The lower gain is needed only on this input. | — |

## Draft-R521.Brier

[Open `papers/relay-2027-01-01/Draft-R521/Brier.lean`](../papers/relay-2027-01-01/Draft-R521/Brier.lean) · 154 lines · [Study](../papers/relay-2027-01-01/Draft-R521/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R521/Brier-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside521.Brier.orthogonal`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L18) | Conditional mean residuals are orthogonal to every fixed direction within the conditioning cell. The cell can have zero mass. | — |
| [`Inside521.Brier.conditional`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L29) | Conditional Pythagorean identity for a finite vector-valued observation. | — |
| [`Inside521.Brier.coarsening`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L51) | Grouping fine forecasts by the observer's retained record h. Each coarse forecast p is determined by its weighted cell sums. | — |
| [`Inside521.Brier.oneStep`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L73) | A categorical outcome is encoded by its indicator vector. Only the normalization of the true distribution is used for this identity. | — |
| [`Inside521.Brier.excess`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L86) | One-step excess Brier loss averaged over finite histories. Nonnegative weights need not be normalized for the decomposition to hold. | — |
| [`Inside521.Brier.coordinate`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L103) | A single history and outcome contribute at most the full excess. | — |
| [`Inside521.Brier.close`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L114) | Rare histories have weaker pointwise control than common ones. | — |
| [`Inside521.Brier.zeroIff`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L122) | Equality is required exactly on the histories with positive mass. | — |
| [`Inside521.Brier.equalLoss`](../papers/relay-2027-01-01/Draft-R521/Brier.lean#L138) | — | — |

## Draft-R521.Delay

[Open `papers/relay-2027-01-01/Draft-R521/Delay.lean`](../papers/relay-2027-01-01/Draft-R521/Delay.lean) · 106 lines · [Study](../papers/relay-2027-01-01/Draft-R521/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R521/Delay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside521.Delay.short`](../papers/relay-2027-01-01/Draft-R521/Delay.lean#L33) | — | — |
| [`Inside521.Delay.allMasks`](../papers/relay-2027-01-01/Draft-R521/Delay.lean#L60) | — | — |
| [`Inside521.Delay.cut`](../papers/relay-2027-01-01/Draft-R521/Delay.lean#L64) | — | — |
| [`Inside521.Delay.staticGap`](../papers/relay-2027-01-01/Draft-R521/Delay.lean#L74) | — | — |
| [`Inside521.Delay.endpoints`](../papers/relay-2027-01-01/Draft-R521/Delay.lean#L81) | — | — |
| [`Inside521.Delay.separates`](../papers/relay-2027-01-01/Draft-R521/Delay.lean#L88) | — | — |
| [`Inside521.Delay.qubit`](../papers/relay-2027-01-01/Draft-R521/Delay.lean#L94) | — | — |

## Draft-R521.Insert

[Open `papers/relay-2027-01-01/Draft-R521/Insert.lean`](../papers/relay-2027-01-01/Draft-R521/Insert.lean) · 163 lines · [Study](../papers/relay-2027-01-01/Draft-R521/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R521/Insert-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside521.Insert.append`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L23) | — | — |
| [`Inside521.Insert.monotone`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L35) | — | — |
| [`Inside521.Insert.advance`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L41) | — | — |
| [`Inside521.Insert.stable`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L52) | Once two consecutive spans agree, no later word can leave the span. | — |
| [`Inside521.Insert.plateau`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L66) | Starting from zero there cannot be r+1 strict increases in a space of dimension at most r. The realization need not be minimal. | — |
| [`Inside521.Insert.reachable`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L81) | — | — |
| [`Inside521.Insert.oneSide`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L88) | — | — |
| [`Inside521.Insert.afterFirst`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L99) | The defect immediately after the first retained symbol is a fixed starting vector. Only the remaining prefix needs to vary. | — |
| [`Inside521.Insert.deletion`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L107) | Counting the first retained symbol and the inserted operation gives the total test length bound r+1. | — |
| [`Inside521.Insert.twoSides`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L120) | Apply one-sided testing twice, changing the starting vector for the prefix and the readout for the suffix. Any linear defect is allowed. | — |
| [`Inside521.Insert.allLengths`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L131) | A single insertion indistinguishable from the identity on all prefixes and suffixes of length below r is invisible at all lengths. | — |
| [`Inside521.Insert.unchanged`](../papers/relay-2027-01-01/Draft-R521/Insert.lean#L137) | — | — |

## Draft-R521.Shared

[Open `papers/relay-2027-01-01/Draft-R521/Shared.lean`](../papers/relay-2027-01-01/Draft-R521/Shared.lean) · 93 lines · [Study](../papers/relay-2027-01-01/Draft-R521/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R521/Shared-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside521.Shared.weighted`](../papers/relay-2027-01-01/Draft-R521/Shared.lean#L22) | Lifting each latent coordinate by its square root weight makes the observed second moment an ordinary inner product. Zero weights are allowed. | — |
| [`Inside521.Shared.dimension`](../papers/relay-2027-01-01/Draft-R521/Shared.lean#L38) | — | — |
| [`Inside521.Shared.gramKernel`](../papers/relay-2027-01-01/Draft-R521/Shared.lean#L45) | A Gram operator sends coefficients x to the functional y ↦ ⟪A x, A y⟫. Its kernel is exactly the space of column relations. | — |
| [`Inside521.Shared.columns`](../papers/relay-2027-01-01/Draft-R521/Shared.lean#L58) | The observed entries on a basis determine the entire Gram operator. | — |
| [`Inside521.Shared.gramRank`](../papers/relay-2027-01-01/Draft-R521/Shared.lean#L70) | — | — |
| [`Inside521.Shared.threeRanks`](../papers/relay-2027-01-01/Draft-R521/Shared.lean#L78) | Intersection dimension from the two separate Gram ranks and the joint Gram rank. The joint map concatenates the columns of A and B. | — |

## Draft-R521.Totals

[Open `papers/relay-2027-01-01/Draft-R521/Totals.lean`](../papers/relay-2027-01-01/Draft-R521/Totals.lean) · 138 lines · [Study](../papers/relay-2027-01-01/Draft-R521/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R521/Totals-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside521.Totals.differences`](../papers/relay-2027-01-01/Draft-R521/Totals.lean#L20) | Successive differences in the record count remove the constant one. This identity is independent of the form of the increment. | — |
| [`Inside521.Totals.coefficients`](../papers/relay-2027-01-01/Draft-R521/Totals.lean#L40) | If all powers are shifted by the same exponent, evaluating at all t still determines every coefficient. No division at zero is necessary. | — |
| [`Inside521.Totals.mixed`](../papers/relay-2027-01-01/Draft-R521/Totals.lean#L64) | The shifted binomial expansion separates every mixed moment up to total degree k, even for signed weights. | — |
| [`Inside521.Totals.marginal`](../papers/relay-2027-01-01/Draft-R521/Totals.lean#L88) | Recovery of the requested pure marginal moment at the top degree. | — |
| [`Inside521.Totals.equivalent`](../papers/relay-2027-01-01/Draft-R521/Totals.lean#L95) | The tested histograms and the full triangular array of mixed moments carry exactly the same equality information at a fixed budget. | — |

## Draft-R522.Angle

[Open `papers/relay-2027-01-01/Draft-R522/Angle.lean`](../papers/relay-2027-01-01/Draft-R522/Angle.lean) · 69 lines · [Study](../papers/relay-2027-01-01/Draft-R522/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R522/Angle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside522.Angle.budget`](../papers/relay-2027-01-01/Draft-R522/Angle.lean#L16) | The quadratic and linear contributions together cost at most 16/25 of the available budget. | — |
| [`Inside522.Angle.strict`](../papers/relay-2027-01-01/Draft-R522/Angle.lean#L23) | — | — |
| [`Inside522.Angle.cubic`](../papers/relay-2027-01-01/Draft-R522/Angle.lean#L35) | Exact decomposition of the cubic moment around the observed mean. | — |
| [`Inside522.Angle.upper`](../papers/relay-2027-01-01/Draft-R522/Angle.lean#L43) | — | — |
| [`Inside522.Angle.finiteStrict`](../papers/relay-2027-01-01/Draft-R522/Angle.lean#L52) | — | — |
| [`Inside522.Angle.returnThreshold`](../papers/relay-2027-01-01/Draft-R522/Angle.lean#L59) | — | — |

## Draft-R522.Blocks

[Open `papers/relay-2027-01-01/Draft-R522/Blocks.lean`](../papers/relay-2027-01-01/Draft-R522/Blocks.lean) · 70 lines · [Study](../papers/relay-2027-01-01/Draft-R522/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R522/Blocks-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside522.Blocks.descending`](../papers/relay-2027-01-01/Draft-R522/Blocks.lean#L19) | The images of successive powers form a descending filtration. | — |
| [`Inside522.Blocks.step`](../papers/relay-2027-01-01/Draft-R522/Blocks.lean#L29) | If the current image contains the entire kernel, applying T to that image lowers its dimension by precisely the original nullity. | — |
| [`Inside522.Blocks.filtration`](../papers/relay-2027-01-01/Draft-R522/Blocks.lean#L40) | A terminal kernel inclusion gives the rank at every earlier step, even without assuming nilpotence. | — |
| [`Inside522.Blocks.dimension`](../papers/relay-2027-01-01/Draft-R522/Blocks.lean#L54) | For a nilpotent endomorphism the last image vanishes, so the whole space has dimension n times the kernel dimension. This holds in every characteristic, including characteristic three. | — |
| [`Inside522.Blocks.divides`](../papers/relay-2027-01-01/Draft-R522/Blocks.lean#L60) | — | — |

## Draft-R522.Poles

[Open `papers/relay-2027-01-01/Draft-R522/Poles.lean`](../papers/relay-2027-01-01/Draft-R522/Poles.lean) · 137 lines · [Study](../papers/relay-2027-01-01/Draft-R522/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R522/Poles-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside522.Poles.nonDihedral`](../papers/relay-2027-01-01/Draft-R522/Poles.lean#L24) | In the (2,2,r) case all poles with an order-three rotation in their stabilizer must lie in the last orbit. Eight such poles would need 8r ≤ N. | — |
| [`Inside522.Poles.strict`](../papers/relay-2027-01-01/Draft-R522/Poles.lean#L35) | The reciprocal sum exceeds one. | — |
| [`Inside522.Poles.classify`](../papers/relay-2027-01-01/Draft-R522/Poles.lean#L46) | The three non-dihedral signatures and their group orders, from the pole equation alone after excluding the first two orders both two. | — |
| [`Inside522.Poles.sizeBound`](../papers/relay-2027-01-01/Draft-R522/Poles.lean#L69) | — | — |
| [`Inside522.Poles.oddSquare`](../papers/relay-2027-01-01/Draft-R522/Poles.lean#L78) | The trace of an involution with m negative eigenvalues in dimension seven is 7-2m. Its squared contribution is at least one. | — |
| [`Inside522.Poles.excess`](../papers/relay-2027-01-01/Draft-R522/Poles.lean#L89) | An order-two pole orbit supplies N/2 directed poles. Allowing two poles per involution gives N ≤ 4c, enough even for the largest case. | — |
| [`Inside522.Poles.character`](../papers/relay-2027-01-01/Draft-R522/Poles.lean#L100) | The identity and involutions alone force this lower bound on the sum of squares of a real-valued character. | — |
| [`Inside522.Poles.exclusion`](../papers/relay-2027-01-01/Draft-R522/Poles.lean#L122) | The arithmetic obstruction to the normalized square sum being one. The pole budget and involution trace formula remain explicit inputs. | — |

## Draft-R522.Reduce

[Open `papers/relay-2027-01-01/Draft-R522/Reduce.lean`](../papers/relay-2027-01-01/Draft-R522/Reduce.lean) · 54 lines · [Study](../papers/relay-2027-01-01/Draft-R522/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R522/Reduce-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside522.Reduce.telescope`](../papers/relay-2027-01-01/Draft-R522/Reduce.lean#L18) | Ordered telescoping in a possibly noncommutative ring. Only z and V need commute. No commutation between V, U and B is used. | — |
| [`Inside522.Reduce.reduce`](../papers/relay-2027-01-01/Draft-R522/Reduce.lean#L38) | Cancel before passing to the quotient. After reduction both ends have the same image, but the ordered insertion of B survives. | — |

## Draft-R522.Refinement

[Open `papers/relay-2027-01-01/Draft-R522/Refinement.lean`](../papers/relay-2027-01-01/Draft-R522/Refinement.lean) · 50 lines · [Study](../papers/relay-2027-01-01/Draft-R522/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R522/Refinement-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside522.Refinement.budget`](../papers/relay-2027-01-01/Draft-R522/Refinement.lean#L14) | Main algebraic implication. Apply to matrices in the common integral basis, a scalar z, and the reduction of those matrices on the residue space. | — |
| [`Inside522.Refinement.empty`](../papers/relay-2027-01-01/Draft-R522/Refinement.lean#L27) | The residual sector must vanish below the cost of one full block. | — |
| [`Inside522.Refinement.activePart`](../papers/relay-2027-01-01/Draft-R522/Refinement.lean#L33) | — | — |
| [`Inside522.Refinement.fourLevels`](../papers/relay-2027-01-01/Draft-R522/Refinement.lean#L41) | — | — |

## Draft-R522.Spacing

[Open `papers/relay-2027-01-01/Draft-R522/Spacing.lean`](../papers/relay-2027-01-01/Draft-R522/Spacing.lean) · 117 lines · [Study](../papers/relay-2027-01-01/Draft-R522/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R522/Spacing-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside522.Spacing.collision`](../papers/relay-2027-01-01/Draft-R522/Spacing.lean#L16) | The clipped integer windows have a common output exactly up to the stated distance. The witness is the smaller clipped right endpoint. | — |
| [`Inside522.Spacing.disjoint`](../papers/relay-2027-01-01/Draft-R522/Spacing.lean#L28) | With increasing labels, distinct windows are disjoint precisely when the next label is more than l + 2b above the preceding one. | — |
| [`Inside522.Spacing.ordered`](../papers/relay-2027-01-01/Draft-R522/Spacing.lean#L36) | Each successive label consumes at least e+1 places. | — |
| [`Inside522.Spacing.unordered`](../papers/relay-2027-01-01/Draft-R522/Spacing.lean#L56) | A finite set of labels does not have to be supplied in sorted order. | — |
| [`Inside522.Spacing.grid`](../papers/relay-2027-01-01/Draft-R522/Spacing.lean#L69) | The multiples of e+1 attain the bound, including both boundary cases N = 0 and e = 0. | — |
| [`Inside522.Spacing.feasible`](../papers/relay-2027-01-01/Draft-R522/Spacing.lean#L81) | — | — |
| [`Inside522.Spacing.capacity`](../papers/relay-2027-01-01/Draft-R522/Spacing.lean#L92) | The exact maximum number of labels with mutually disjoint clipped windows. The sequence in the maximizing witness is explicitly ordered. | — |

## Draft-R522.TraceStep

[Open `papers/relay-2027-01-01/Draft-R522/TraceStep.lean`](../papers/relay-2027-01-01/Draft-R522/TraceStep.lean) · 92 lines · [Study](../papers/relay-2027-01-01/Draft-R522/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R522/TraceStep-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside522.TraceStep.geometric_poly`](../papers/relay-2027-01-01/Draft-R522/TraceStep.lean#L15) | Cancel in the polynomial ring before evaluating at a possibly singular operator. | — |
| [`Inside522.TraceStep.geometric`](../papers/relay-2027-01-01/Draft-R522/TraceStep.lean#L27) | Evaluation keeps the geometric identity even on the zero vector space. | — |
| [`Inside522.TraceStep.fixed_preimage`](../papers/relay-2027-01-01/Draft-R522/TraceStep.lean#L33) | The trace equation on a fixed vector gives an explicit preimage. | — |
| [`Inside522.TraceStep.trace_step`](../papers/relay-2027-01-01/Draft-R522/TraceStep.lean#L57) | Characteristic three and cyclic order give nilpotence and the trace equation lifts every fixed vector to the last possible power. | — |
| [`Inside522.TraceStep.ker_eq_range`](../papers/relay-2027-01-01/Draft-R522/TraceStep.lean#L75) | Nilpotence also supplies the reverse inclusion, with no dimension hypothesis. | — |

## Draft-R523.Clock

[Open `papers/relay-2027-01-01/Draft-R523/Clock.lean`](../papers/relay-2027-01-01/Draft-R523/Clock.lean) · 56 lines · [Study](../papers/relay-2027-01-01/Draft-R523/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R523/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside523.Clock.either`](../papers/relay-2027-01-01/Draft-R523/Clock.lean#L11) | A common scalar cannot supply both missing roots. | — |
| [`Inside523.Clock.obstructed`](../papers/relay-2027-01-01/Draft-R523/Clock.lean#L22) | — | — |
| [`Inside523.Clock.charge`](../papers/relay-2027-01-01/Draft-R523/Clock.lean#L29) | — | — |
| [`Inside523.Clock.fourLevels`](../papers/relay-2027-01-01/Draft-R523/Clock.lean#L42) | — | — |

## Draft-R523.Device

[Open `papers/relay-2027-01-01/Draft-R523/Device.lean`](../papers/relay-2027-01-01/Draft-R523/Device.lean) · 45 lines · [Study](../papers/relay-2027-01-01/Draft-R523/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R523/Device-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside523.Device.factor`](../papers/relay-2027-01-01/Draft-R523/Device.lean#L12) | Takes a matrix power identity to polynomial divisibility. | — |
| [`Inside523.Device.budget`](../papers/relay-2027-01-01/Draft-R523/Device.lean#L24) | — | — |

## Draft-R523.Digits

[Open `papers/relay-2027-01-01/Draft-R523/Digits.lean`](../papers/relay-2027-01-01/Draft-R523/Digits.lean) · 55 lines · [Study](../papers/relay-2027-01-01/Draft-R523/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R523/Digits-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside523.Digits.advance`](../papers/relay-2027-01-01/Draft-R523/Digits.lean#L10) | The exact division of the phase difference is the stored residue. The probe gives its least ternary digit. | — |
| [`Inside523.Digits.reachable`](../papers/relay-2027-01-01/Draft-R523/Digits.lean#L17) | — | — |
| [`Inside523.Digits.unique`](../papers/relay-2027-01-01/Draft-R523/Digits.lean#L33) | — | — |

## Draft-R523.Lines

[Open `papers/relay-2027-01-01/Draft-R523/Lines.lean`](../papers/relay-2027-01-01/Draft-R523/Lines.lean) · 54 lines · [Study](../papers/relay-2027-01-01/Draft-R523/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R523/Lines-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside523.Lines.covariance`](../papers/relay-2027-01-01/Draft-R523/Lines.lean#L13) | A fixed effect on a conjugate family of dyads gives conjugate numbers. | — |
| [`Inside523.Lines.fixed`](../papers/relay-2027-01-01/Draft-R523/Lines.lean#L20) | A sum over a full orbit is a fixed matrix entry. | — |
| [`Inside523.Lines.decode`](../papers/relay-2027-01-01/Draft-R523/Lines.lean#L28) | Matrix entry of the change of coordinates from two physical labels to the first physical label and one relative label. | — |

## Draft-R523.Program

[Open `papers/relay-2027-01-01/Draft-R523/Program.lean`](../papers/relay-2027-01-01/Draft-R523/Program.lean) · 49 lines · [Study](../papers/relay-2027-01-01/Draft-R523/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R523/Program-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside523.Program.incompatible`](../papers/relay-2027-01-01/Draft-R523/Program.lean#L13) | Matrix form of the overlap identity for two distinct programmed unitaries. An entry of the cross matrix satisfies c I = d M. | — |
| [`Inside523.Program.dimension`](../papers/relay-2027-01-01/Draft-R523/Program.lean#L29) | — | — |
| [`Inside523.Program.returnGap`](../papers/relay-2027-01-01/Draft-R523/Program.lean#L37) | — | — |

## Draft-R523.Relations

[Open `papers/relay-2027-01-01/Draft-R523/Relations.lean`](../papers/relay-2027-01-01/Draft-R523/Relations.lean) · 71 lines · [Study](../papers/relay-2027-01-01/Draft-R523/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R523/Relations-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside523.Relations.same`](../papers/relay-2027-01-01/Draft-R523/Relations.lean#L11) | — | — |
| [`Inside523.Relations.support`](../papers/relay-2027-01-01/Draft-R523/Relations.lean#L27) | Transport of probabilities preserves their exact support. | — |
| [`Inside523.Relations.coordinates`](../papers/relay-2027-01-01/Draft-R523/Relations.lean#L35) | — | — |
| [`Inside523.Relations.allFacts`](../papers/relay-2027-01-01/Draft-R523/Relations.lean#L46) | — | — |
| [`Inside523.Relations.compatible`](../papers/relay-2027-01-01/Draft-R523/Relations.lean#L62) | — | — |

## Draft-R523.Sparse

[Open `papers/relay-2027-01-01/Draft-R523/Sparse.lean`](../papers/relay-2027-01-01/Draft-R523/Sparse.lean) · 86 lines · [Study](../papers/relay-2027-01-01/Draft-R523/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R523/Sparse-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside523.Sparse.units`](../papers/relay-2027-01-01/Draft-R523/Sparse.lean#L14) | — | — |
| [`Inside523.Sparse.product`](../papers/relay-2027-01-01/Draft-R523/Sparse.lean#L19) | — | — |
| [`Inside523.Sparse.power`](../papers/relay-2027-01-01/Draft-R523/Sparse.lean#L29) | — | — |
| [`Inside523.Sparse.indivisible`](../papers/relay-2027-01-01/Draft-R523/Sparse.lean#L40) | — | — |
| [`Inside523.Sparse.split`](../papers/relay-2027-01-01/Draft-R523/Sparse.lean#L52) | — | — |
| [`Inside523.Sparse.factors`](../papers/relay-2027-01-01/Draft-R523/Sparse.lean#L57) | A missing scalar root forces all divisor exponents to be multiples of 3^t. | — |

## Draft-R524.Entropy

[Open `papers/relay-2027-01-01/Draft-R524/Entropy.lean`](../papers/relay-2027-01-01/Draft-R524/Entropy.lean) · 54 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Entropy-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Entropy.point`](../papers/relay-2027-01-01/Draft-R524/Entropy.lean#L13) | — | — |
| [`Inside524.Entropy.witness`](../papers/relay-2027-01-01/Draft-R524/Entropy.lean#L27) | — | — |
| [`Inside524.Entropy.support`](../papers/relay-2027-01-01/Draft-R524/Entropy.lean#L35) | — | — |

## Draft-R524.Fibres

[Open `papers/relay-2027-01-01/Draft-R524/Fibres.lean`](../papers/relay-2027-01-01/Draft-R524/Fibres.lean) · 34 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Fibres-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Fibres.growth`](../papers/relay-2027-01-01/Draft-R524/Fibres.lean#L10) | — | — |
| [`Inside524.Fibres.capacity`](../papers/relay-2027-01-01/Draft-R524/Fibres.lean#L22) | — | — |

## Draft-R524.Input

[Open `papers/relay-2027-01-01/Draft-R524/Input.lean`](../papers/relay-2027-01-01/Draft-R524/Input.lean) · 59 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Input-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Input.uniform`](../papers/relay-2027-01-01/Draft-R524/Input.lean#L14) | — | — |
| [`Inside524.Input.order`](../papers/relay-2027-01-01/Draft-R524/Input.lean#L24) | — | — |
| [`Inside524.Input.probability`](../papers/relay-2027-01-01/Draft-R524/Input.lean#L32) | — | — |
| [`Inside524.Input.exhausted`](../papers/relay-2027-01-01/Draft-R524/Input.lean#L39) | — | — |
| [`Inside524.Input.reflection`](../papers/relay-2027-01-01/Draft-R524/Input.lean#L49) | — | — |

## Draft-R524.Launch

[Open `papers/relay-2027-01-01/Draft-R524/Launch.lean`](../papers/relay-2027-01-01/Draft-R524/Launch.lean) · 76 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Launch-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Launch.count`](../papers/relay-2027-01-01/Draft-R524/Launch.lean#L10) | — | — |
| [`Inside524.Launch.certain`](../papers/relay-2027-01-01/Draft-R524/Launch.lean#L15) | — | — |
| [`Inside524.Launch.middle`](../papers/relay-2027-01-01/Draft-R524/Launch.lean#L24) | — | — |
| [`Inside524.Launch.top`](../papers/relay-2027-01-01/Draft-R524/Launch.lean#L41) | — | — |

## Draft-R524.Motion

[Open `papers/relay-2027-01-01/Draft-R524/Motion.lean`](../papers/relay-2027-01-01/Draft-R524/Motion.lean) · 53 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Motion-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Motion.previous`](../papers/relay-2027-01-01/Draft-R524/Motion.lean#L11) | — | — |
| [`Inside524.Motion.persistence`](../papers/relay-2027-01-01/Draft-R524/Motion.lean#L22) | The observed three-reading score is an odd-minus-even squared norm. | — |
| [`Inside524.Motion.ordinary`](../papers/relay-2027-01-01/Draft-R524/Motion.lean#L36) | — | — |

## Draft-R524.Pair

[Open `papers/relay-2027-01-01/Draft-R524/Pair.lean`](../papers/relay-2027-01-01/Draft-R524/Pair.lean) · 47 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Pair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Pair.split`](../papers/relay-2027-01-01/Draft-R524/Pair.lean#L11) | — | — |
| [`Inside524.Pair.projection`](../papers/relay-2027-01-01/Draft-R524/Pair.lean#L22) | — | — |

## Draft-R524.Period

[Open `papers/relay-2027-01-01/Draft-R524/Period.lean`](../papers/relay-2027-01-01/Draft-R524/Period.lean) · 52 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Period-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Period.apart`](../papers/relay-2027-01-01/Draft-R524/Period.lean#L12) | — | — |
| [`Inside524.Period.dimension`](../papers/relay-2027-01-01/Draft-R524/Period.lean#L25) | — | — |

## Draft-R524.Record

[Open `papers/relay-2027-01-01/Draft-R524/Record.lean`](../papers/relay-2027-01-01/Draft-R524/Record.lean) · 55 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Record.prefixLoss`](../papers/relay-2027-01-01/Draft-R524/Record.lean#L11) | f and r are the future positive run and preceding negative run. u i counts a shorter positive prefix. z is positive motion a step earlier. | — |
| [`Inside524.Record.scarcity`](../papers/relay-2027-01-01/Draft-R524/Record.lean#L15) | — | — |
| [`Inside524.Record.arrow`](../papers/relay-2027-01-01/Draft-R524/Record.lean#L30) | Finite window to the two finite-risk preparation bounds. | — |

## Draft-R524.Returns

[Open `papers/relay-2027-01-01/Draft-R524/Returns.lean`](../papers/relay-2027-01-01/Draft-R524/Returns.lean) · 76 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Returns-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Returns.extend`](../papers/relay-2027-01-01/Draft-R524/Returns.lean#L18) | — | — |
| [`Inside524.Returns.positive`](../papers/relay-2027-01-01/Draft-R524/Returns.lean#L45) | — | — |
| [`Inside524.Returns.bound`](../papers/relay-2027-01-01/Draft-R524/Returns.lean#L55) | — | — |
| [`Inside524.Returns.fromLaw`](../papers/relay-2027-01-01/Draft-R524/Returns.lean#L66) | — | — |

## Draft-R524.Score

[Open `papers/relay-2027-01-01/Draft-R524/Score.lean`](../papers/relay-2027-01-01/Draft-R524/Score.lean) · 64 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Score-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Score.bit`](../papers/relay-2027-01-01/Draft-R524/Score.lean#L9) | — | — |
| [`Inside524.Score.logScore`](../papers/relay-2027-01-01/Draft-R524/Score.lean#L13) | — | — |
| [`Inside524.Score.mgf`](../papers/relay-2027-01-01/Draft-R524/Score.lean#L20) | — | — |
| [`Inside524.Score.dual`](../papers/relay-2027-01-01/Draft-R524/Score.lean#L30) | — | — |

## Draft-R524.Sectors

[Open `papers/relay-2027-01-01/Draft-R524/Sectors.lean`](../papers/relay-2027-01-01/Draft-R524/Sectors.lean) · 70 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Sectors-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Sectors.incompatible`](../papers/relay-2027-01-01/Draft-R524/Sectors.lean#L12) | — | — |
| [`Inside524.Sectors.separated`](../papers/relay-2027-01-01/Draft-R524/Sectors.lean#L20) | — | — |
| [`Inside524.Sectors.dimension`](../papers/relay-2027-01-01/Draft-R524/Sectors.lean#L43) | — | — |

## Draft-R524.Upper

[Open `papers/relay-2027-01-01/Draft-R524/Upper.lean`](../papers/relay-2027-01-01/Draft-R524/Upper.lean) · 47 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Upper-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Upper.ceiling`](../papers/relay-2027-01-01/Draft-R524/Upper.lean#L9) | — | — |
| [`Inside524.Upper.sixteen`](../papers/relay-2027-01-01/Draft-R524/Upper.lean#L38) | — | — |

## Draft-R524.Window

[Open `papers/relay-2027-01-01/Draft-R524/Window.lean`](../papers/relay-2027-01-01/Draft-R524/Window.lean) · 58 lines · [Study](../papers/relay-2027-01-01/Draft-R524/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R524/Window-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside524.Window.scarcity`](../papers/relay-2027-01-01/Draft-R524/Window.lean#L14) | Every prefix step loses at least the mass of a full turn. The index k corresponds to k+1 observed moves. | — |
| [`Inside524.Window.turn`](../papers/relay-2027-01-01/Draft-R524/Window.lean#L23) | — | — |
| [`Inside524.Window.linear`](../papers/relay-2027-01-01/Draft-R524/Window.lean#L28) | First of the two exposed faces of the optimal moment bound. | — |
| [`Inside524.Window.rare`](../papers/relay-2027-01-01/Draft-R524/Window.lean#L35) | — | — |
| [`Inside524.Window.middle`](../papers/relay-2027-01-01/Draft-R524/Window.lean#L46) | From an upper bound on the moment to the straight part of the information law, by choosing the joining point. | — |

## Draft-R525.Average

[Open `papers/relay-2027-01-01/Draft-R525/Average.lean`](../papers/relay-2027-01-01/Draft-R525/Average.lean) · 73 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Average-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Average.node`](../papers/relay-2027-01-01/Draft-R525/Average.lean#L6) | A midpoint calculation from six normalizations. | — |
| [`Inside525.Average.track`](../papers/relay-2027-01-01/Draft-R525/Average.lean#L14) | — | — |
| [`Inside525.Average.padded`](../papers/relay-2027-01-01/Draft-R525/Average.lean#L26) | — | — |
| [`Inside525.Average.born`](../papers/relay-2027-01-01/Draft-R525/Average.lean#L40) | — | — |
| [`Inside525.Average.condition`](../papers/relay-2027-01-01/Draft-R525/Average.lean#L56) | — | — |

## Draft-R525.Balance

[Open `papers/relay-2027-01-01/Draft-R525/Balance.lean`](../papers/relay-2027-01-01/Draft-R525/Balance.lean) · 63 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Balance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Balance.square`](../papers/relay-2027-01-01/Draft-R525/Balance.lean#L13) | — | — |
| [`Inside525.Balance.clear`](../papers/relay-2027-01-01/Draft-R525/Balance.lean#L17) | — | — |
| [`Inside525.Balance.turn`](../papers/relay-2027-01-01/Draft-R525/Balance.lean#L27) | — | — |
| [`Inside525.Balance.noGain`](../papers/relay-2027-01-01/Draft-R525/Balance.lean#L41) | — | — |
| [`Inside525.Balance.normal`](../papers/relay-2027-01-01/Draft-R525/Balance.lean#L48) | — | — |

## Draft-R525.Bell

[Open `papers/relay-2027-01-01/Draft-R525/Bell.lean`](../papers/relay-2027-01-01/Draft-R525/Bell.lean) · 130 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Bell-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Bell.pivot`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L7) | Probability difference of two branches sharing a complement. | — |
| [`Inside525.Bell.scale`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L12) | — | — |
| [`Inside525.Bell.score`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L28) | — | — |
| [`Inside525.Bell.separated`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L39) | — | — |
| [`Inside525.Bell.classical`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L46) | — | — |
| [`Inside525.Bell.allWeights`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L64) | — | — |
| [`Inside525.Bell.finiteBell`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L70) | — | — |
| [`Inside525.Bell.threeShifts`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L84) | — | — |
| [`Inside525.Bell.twoShifts`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L91) | — | — |
| [`Inside525.Bell.operational`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L97) | — | — |
| [`Inside525.Bell.threshold`](../papers/relay-2027-01-01/Draft-R525/Bell.lean#L112) | — | — |

## Draft-R525.Chance

[Open `papers/relay-2027-01-01/Draft-R525/Chance.lean`](../papers/relay-2027-01-01/Draft-R525/Chance.lean) · 96 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Chance-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Chance.compare`](../papers/relay-2027-01-01/Draft-R525/Chance.lean#L9) | Shared branch names have the same number in every displayed list. | — |
| [`Inside525.Chance.low`](../papers/relay-2027-01-01/Draft-R525/Chance.lean#L18) | — | — |
| [`Inside525.Chance.high`](../papers/relay-2027-01-01/Draft-R525/Chance.lean#L24) | — | — |
| [`Inside525.Chance.iterate`](../papers/relay-2027-01-01/Draft-R525/Chance.lean#L31) | — | — |
| [`Inside525.Chance.finite`](../papers/relay-2027-01-01/Draft-R525/Chance.lean#L47) | — | — |
| [`Inside525.Chance.gate`](../papers/relay-2027-01-01/Draft-R525/Chance.lean#L56) | — | — |
| [`Inside525.Chance.loop`](../papers/relay-2027-01-01/Draft-R525/Chance.lean#L65) | — | — |
| [`Inside525.Chance.finiteBorn`](../papers/relay-2027-01-01/Draft-R525/Chance.lean#L72) | — | — |

## Draft-R525.Echo

[Open `papers/relay-2027-01-01/Draft-R525/Echo.lean`](../papers/relay-2027-01-01/Draft-R525/Echo.lean) · 80 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Echo-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Echo.rotate`](../papers/relay-2027-01-01/Draft-R525/Echo.lean#L13) | — | — |
| [`Inside525.Echo.dominant`](../papers/relay-2027-01-01/Draft-R525/Echo.lean#L20) | — | — |
| [`Inside525.Echo.symmetry`](../papers/relay-2027-01-01/Draft-R525/Echo.lean#L26) | — | — |
| [`Inside525.Echo.residual`](../papers/relay-2027-01-01/Draft-R525/Echo.lean#L41) | — | — |
| [`Inside525.Echo.resolution`](../papers/relay-2027-01-01/Draft-R525/Echo.lean#L59) | — | — |

## Draft-R525.Lab

[Open `papers/relay-2027-01-01/Draft-R525/Lab.lean`](../papers/relay-2027-01-01/Draft-R525/Lab.lean) · 55 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Lab-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Lab.three`](../papers/relay-2027-01-01/Draft-R525/Lab.lean#L16) | — | — |
| [`Inside525.Lab.four`](../papers/relay-2027-01-01/Draft-R525/Lab.lean#L21) | — | — |
| [`Inside525.Lab.experiment`](../papers/relay-2027-01-01/Draft-R525/Lab.lean#L34) | — | — |

## Draft-R525.Live

[Open `papers/relay-2027-01-01/Draft-R525/Live.lean`](../papers/relay-2027-01-01/Draft-R525/Live.lean) · 54 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Live-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Live.tangent`](../papers/relay-2027-01-01/Draft-R525/Live.lean#L7) | — | — |
| [`Inside525.Live.adaptive`](../papers/relay-2027-01-01/Draft-R525/Live.lean#L20) | — | — |
| [`Inside525.Live.prearranged`](../papers/relay-2027-01-01/Draft-R525/Live.lean#L32) | — | — |
| [`Inside525.Live.fixed`](../papers/relay-2027-01-01/Draft-R525/Live.lean#L40) | — | — |
| [`Inside525.Live.twoBits`](../papers/relay-2027-01-01/Draft-R525/Live.lean#L44) | — | — |

## Draft-R525.Mark

[Open `papers/relay-2027-01-01/Draft-R525/Mark.lean`](../papers/relay-2027-01-01/Draft-R525/Mark.lean) · 57 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Mark-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Mark.sides`](../papers/relay-2027-01-01/Draft-R525/Mark.lean#L21) | — | — |
| [`Inside525.Mark.calibrate`](../papers/relay-2027-01-01/Draft-R525/Mark.lean#L33) | — | — |
| [`Inside525.Mark.bound`](../papers/relay-2027-01-01/Draft-R525/Mark.lean#L45) | — | — |

## Draft-R525.Mix

[Open `papers/relay-2027-01-01/Draft-R525/Mix.lean`](../papers/relay-2027-01-01/Draft-R525/Mix.lean) · 47 lines · [Study](../papers/relay-2027-01-01/Draft-R525/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R525/Mix-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside525.Mix.symmetry`](../papers/relay-2027-01-01/Draft-R525/Mix.lean#L11) | — | — |
| [`Inside525.Mix.twirl`](../papers/relay-2027-01-01/Draft-R525/Mix.lean#L24) | — | — |

## Draft-R526.Finite

[Open `papers/relay-2027-01-01/Draft-R526/Finite.lean`](../papers/relay-2027-01-01/Draft-R526/Finite.lean) · 57 lines · [Study](../papers/relay-2027-01-01/Draft-R526/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R526/Finite-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside526.Finite.circle`](../papers/relay-2027-01-01/Draft-R526/Finite.lean#L8) | — | — |
| [`Inside526.Finite.forward`](../papers/relay-2027-01-01/Draft-R526/Finite.lean#L13) | — | — |
| [`Inside526.Finite.conserved`](../papers/relay-2027-01-01/Draft-R526/Finite.lean#L20) | — | — |
| [`Inside526.Finite.diagonal`](../papers/relay-2027-01-01/Draft-R526/Finite.lean#L37) | — | — |
| [`Inside526.Finite.speed`](../papers/relay-2027-01-01/Draft-R526/Finite.lean#L44) | — | — |

## Draft-R526.Link

[Open `papers/relay-2027-01-01/Draft-R526/Link.lean`](../papers/relay-2027-01-01/Draft-R526/Link.lean) · 62 lines · [Study](../papers/relay-2027-01-01/Draft-R526/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R526/Link-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside526.Link.edge`](../papers/relay-2027-01-01/Draft-R526/Link.lean#L8) | — | — |
| [`Inside526.Link.walk`](../papers/relay-2027-01-01/Draft-R526/Link.lean#L25) | — | — |
| [`Inside526.Link.centered`](../papers/relay-2027-01-01/Draft-R526/Link.lean#L36) | — | — |
| [`Inside526.Link.diagnostic`](../papers/relay-2027-01-01/Draft-R526/Link.lean#L45) | — | — |
| [`Inside526.Link.swivel`](../papers/relay-2027-01-01/Draft-R526/Link.lean#L50) | — | — |

## Draft-R526.Menu

[Open `papers/relay-2027-01-01/Draft-R526/Menu.lean`](../papers/relay-2027-01-01/Draft-R526/Menu.lean) · 48 lines · [Study](../papers/relay-2027-01-01/Draft-R526/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R526/Menu-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside526.Menu.ladder`](../papers/relay-2027-01-01/Draft-R526/Menu.lean#L5) | — | — |
| [`Inside526.Menu.cancellation`](../papers/relay-2027-01-01/Draft-R526/Menu.lean#L10) | — | — |
| [`Inside526.Menu.counts`](../papers/relay-2027-01-01/Draft-R526/Menu.lean#L16) | — | — |
| [`Inside526.Menu.baseline`](../papers/relay-2027-01-01/Draft-R526/Menu.lean#L25) | — | — |
| [`Inside526.Menu.error`](../papers/relay-2027-01-01/Draft-R526/Menu.lean#L29) | — | — |
| [`Inside526.Menu.barrier`](../papers/relay-2027-01-01/Draft-R526/Menu.lean#L36) | — | — |

## Draft-R526.Plane

[Open `papers/relay-2027-01-01/Draft-R526/Plane.lean`](../papers/relay-2027-01-01/Draft-R526/Plane.lean) · 57 lines · [Study](../papers/relay-2027-01-01/Draft-R526/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R526/Plane-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside526.Plane.pathForm`](../papers/relay-2027-01-01/Draft-R526/Plane.lean#L8) | — | — |
| [`Inside526.Plane.codim`](../papers/relay-2027-01-01/Draft-R526/Plane.lean#L33) | — | — |
| [`Inside526.Plane.inside`](../papers/relay-2027-01-01/Draft-R526/Plane.lean#L46) | — | — |

## Draft-R526.Support

[Open `papers/relay-2027-01-01/Draft-R526/Support.lean`](../papers/relay-2027-01-01/Draft-R526/Support.lean) · 54 lines · [Study](../papers/relay-2027-01-01/Draft-R526/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R526/Support-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside526.Support.available`](../papers/relay-2027-01-01/Draft-R526/Support.lean#L10) | — | — |
| [`Inside526.Support.preserve`](../papers/relay-2027-01-01/Draft-R526/Support.lean#L16) | — | — |
| [`Inside526.Support.linear`](../papers/relay-2027-01-01/Draft-R526/Support.lean#L38) | — | — |
| [`Inside526.Support.moves`](../papers/relay-2027-01-01/Draft-R526/Support.lean#L44) | — | — |

## Draft-R526.Tag

[Open `papers/relay-2027-01-01/Draft-R526/Tag.lean`](../papers/relay-2027-01-01/Draft-R526/Tag.lean) · 94 lines · [Study](../papers/relay-2027-01-01/Draft-R526/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R526/Tag-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside526.Tag.marginal`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L8) | — | — |
| [`Inside526.Tag.edge`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L17) | — | — |
| [`Inside526.Tag.chain`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L25) | — | — |
| [`Inside526.Tag.floor`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L39) | — | — |
| [`Inside526.Tag.step`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L43) | — | — |
| [`Inside526.Tag.increment`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L50) | — | — |
| [`Inside526.Tag.ends`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L55) | — | — |
| [`Inside526.Tag.excess`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L59) | — | — |
| [`Inside526.Tag.forced`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L65) | — | — |
| [`Inside526.Tag.obstruction`](../papers/relay-2027-01-01/Draft-R526/Tag.lean#L71) | — | — |

## Draft-R527.Both

[Open `papers/relay-2027-01-01/Draft-R527/Both.lean`](../papers/relay-2027-01-01/Draft-R527/Both.lean) · 76 lines · [Study](../papers/relay-2027-01-01/Draft-R527/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R527/Both-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside527.Both.sides`](../papers/relay-2027-01-01/Draft-R527/Both.lean#L7) | — | — |
| [`Inside527.Both.perimeter`](../papers/relay-2027-01-01/Draft-R527/Both.lean#L12) | — | — |
| [`Inside527.Both.factor`](../papers/relay-2027-01-01/Draft-R527/Both.lean#L18) | — | — |
| [`Inside527.Both.optimum`](../papers/relay-2027-01-01/Draft-R527/Both.lean#L23) | — | — |
| [`Inside527.Both.weighted`](../papers/relay-2027-01-01/Draft-R527/Both.lean#L34) | — | — |
| [`Inside527.Both.necessary`](../papers/relay-2027-01-01/Draft-R527/Both.lean#L43) | — | — |
| [`Inside527.Both.sharp`](../papers/relay-2027-01-01/Draft-R527/Both.lean#L62) | — | — |

## Draft-R527.Exchange

[Open `papers/relay-2027-01-01/Draft-R527/Exchange.lean`](../papers/relay-2027-01-01/Draft-R527/Exchange.lean) · 70 lines · [Study](../papers/relay-2027-01-01/Draft-R527/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R527/Exchange-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside527.Exchange.contact`](../papers/relay-2027-01-01/Draft-R527/Exchange.lean#L8) | — | — |
| [`Inside527.Exchange.weighted`](../papers/relay-2027-01-01/Draft-R527/Exchange.lean#L21) | — | — |
| [`Inside527.Exchange.observation`](../papers/relay-2027-01-01/Draft-R527/Exchange.lean#L36) | — | — |
| [`Inside527.Exchange.randomized`](../papers/relay-2027-01-01/Draft-R527/Exchange.lean#L61) | — | — |

## Draft-R527.Need

[Open `papers/relay-2027-01-01/Draft-R527/Need.lean`](../papers/relay-2027-01-01/Draft-R527/Need.lean) · 77 lines · [Study](../papers/relay-2027-01-01/Draft-R527/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R527/Need-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside527.Need.curvatureLo`](../papers/relay-2027-01-01/Draft-R527/Need.lean#L7) | — | — |
| [`Inside527.Need.curvatureHi`](../papers/relay-2027-01-01/Draft-R527/Need.lean#L17) | — | — |
| [`Inside527.Need.root`](../papers/relay-2027-01-01/Draft-R527/Need.lean#L23) | — | — |
| [`Inside527.Need.variance`](../papers/relay-2027-01-01/Draft-R527/Need.lean#L28) | — | — |
| [`Inside527.Need.advantage`](../papers/relay-2027-01-01/Draft-R527/Need.lean#L36) | — | — |
| [`Inside527.Need.branchError`](../papers/relay-2027-01-01/Draft-R527/Need.lean#L45) | — | — |
| [`Inside527.Need.deficit`](../papers/relay-2027-01-01/Draft-R527/Need.lean#L53) | — | — |

## Draft-R527.Record

[Open `papers/relay-2027-01-01/Draft-R527/Record.lean`](../papers/relay-2027-01-01/Draft-R527/Record.lean) · 57 lines · [Study](../papers/relay-2027-01-01/Draft-R527/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R527/Record-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside527.Record.derivatives`](../papers/relay-2027-01-01/Draft-R527/Record.lean#L5) | — | — |
| [`Inside527.Record.slope`](../papers/relay-2027-01-01/Draft-R527/Record.lean#L12) | — | — |
| [`Inside527.Record.parity`](../papers/relay-2027-01-01/Draft-R527/Record.lean#L19) | — | — |
| [`Inside527.Record.segment`](../papers/relay-2027-01-01/Draft-R527/Record.lean#L26) | — | — |
| [`Inside527.Record.mixture`](../papers/relay-2027-01-01/Draft-R527/Record.lean#L32) | — | — |
| [`Inside527.Record.error`](../papers/relay-2027-01-01/Draft-R527/Record.lean#L39) | — | — |
| [`Inside527.Record.outside`](../papers/relay-2027-01-01/Draft-R527/Record.lean#L43) | — | — |

## Draft-R527.Slide

[Open `papers/relay-2027-01-01/Draft-R527/Slide.lean`](../papers/relay-2027-01-01/Draft-R527/Slide.lean) · 58 lines · [Study](../papers/relay-2027-01-01/Draft-R527/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R527/Slide-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside527.Slide.decompose`](../papers/relay-2027-01-01/Draft-R527/Slide.lean#L8) | — | — |
| [`Inside527.Slide.derivative`](../papers/relay-2027-01-01/Draft-R527/Slide.lean#L14) | — | — |
| [`Inside527.Slide.tilt`](../papers/relay-2027-01-01/Draft-R527/Slide.lean#L19) | — | — |
| [`Inside527.Slide.covariance`](../papers/relay-2027-01-01/Draft-R527/Slide.lean#L24) | — | — |
| [`Inside527.Slide.quotient`](../papers/relay-2027-01-01/Draft-R527/Slide.lean#L36) | — | — |
| [`Inside527.Slide.transport`](../papers/relay-2027-01-01/Draft-R527/Slide.lean#L45) | — | — |

## Draft-R527.Two

[Open `papers/relay-2027-01-01/Draft-R527/Two.lean`](../papers/relay-2027-01-01/Draft-R527/Two.lean) · 96 lines · [Study](../papers/relay-2027-01-01/Draft-R527/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R527/Two-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside527.Two.scores`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L10) | — | — |
| [`Inside527.Two.perimeter`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L16) | — | — |
| [`Inside527.Two.rangeW`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L25) | — | — |
| [`Inside527.Two.increase`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L30) | — | — |
| [`Inside527.Two.identity`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L36) | — | — |
| [`Inside527.Two.ratio`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L42) | — | — |
| [`Inside527.Two.identify`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L54) | — | — |
| [`Inside527.Two.shapeRoot`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L73) | — | — |
| [`Inside527.Two.gap`](../papers/relay-2027-01-01/Draft-R527/Two.lean#L80) | — | — |

## Draft-R528.Archive

[Open `papers/relay-2027-01-01/Draft-R528/Archive.lean`](../papers/relay-2027-01-01/Draft-R528/Archive.lean) · 57 lines · [Study](../papers/relay-2027-01-01/Draft-R528/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R528/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside528.Archive.seats`](../papers/relay-2027-01-01/Draft-R528/Archive.lean#L7) | — | — |
| [`Inside528.Archive.split`](../papers/relay-2027-01-01/Draft-R528/Archive.lean#L18) | — | — |
| [`Inside528.Archive.redundancy`](../papers/relay-2027-01-01/Draft-R528/Archive.lean#L24) | — | — |
| [`Inside528.Archive.reference`](../papers/relay-2027-01-01/Draft-R528/Archive.lean#L32) | — | — |
| [`Inside528.Archive.leading`](../papers/relay-2027-01-01/Draft-R528/Archive.lean#L40) | — | — |
| [`Inside528.Archive.ratio`](../papers/relay-2027-01-01/Draft-R528/Archive.lean#L44) | — | — |

## Draft-R528.Hidden

[Open `papers/relay-2027-01-01/Draft-R528/Hidden.lean`](../papers/relay-2027-01-01/Draft-R528/Hidden.lean) · 43 lines · [Study](../papers/relay-2027-01-01/Draft-R528/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R528/Hidden-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside528.Hidden.cost`](../papers/relay-2027-01-01/Draft-R528/Hidden.lean#L5) | — | — |
| [`Inside528.Hidden.mass`](../papers/relay-2027-01-01/Draft-R528/Hidden.lean#L9) | — | — |
| [`Inside528.Hidden.loss`](../papers/relay-2027-01-01/Draft-R528/Hidden.lean#L14) | — | — |
| [`Inside528.Hidden.noSlope`](../papers/relay-2027-01-01/Draft-R528/Hidden.lean#L19) | — | — |
| [`Inside528.Hidden.both`](../papers/relay-2027-01-01/Draft-R528/Hidden.lean#L24) | — | — |
| [`Inside528.Hidden.lowVisibility`](../papers/relay-2027-01-01/Draft-R528/Hidden.lean#L29) | — | — |
| [`Inside528.Hidden.threeSteps`](../papers/relay-2027-01-01/Draft-R528/Hidden.lean#L32) | — | — |

## Draft-R528.Read

[Open `papers/relay-2027-01-01/Draft-R528/Read.lean`](../papers/relay-2027-01-01/Draft-R528/Read.lean) · 82 lines · [Study](../papers/relay-2027-01-01/Draft-R528/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R528/Read-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside528.Read.clip`](../papers/relay-2027-01-01/Draft-R528/Read.lean#L7) | — | — |
| [`Inside528.Read.triangle`](../papers/relay-2027-01-01/Draft-R528/Read.lean#L20) | — | — |
| [`Inside528.Read.trace`](../papers/relay-2027-01-01/Draft-R528/Read.lean#L27) | — | — |
| [`Inside528.Read.decision`](../papers/relay-2027-01-01/Draft-R528/Read.lean#L35) | — | — |
| [`Inside528.Read.combine`](../papers/relay-2027-01-01/Draft-R528/Read.lean#L39) | — | — |
| [`Inside528.Read.certificate`](../papers/relay-2027-01-01/Draft-R528/Read.lean#L63) | — | — |
| [`Inside528.Read.readable`](../papers/relay-2027-01-01/Draft-R528/Read.lean#L70) | — | — |

## Draft-R528.Triangle

[Open `papers/relay-2027-01-01/Draft-R528/Triangle.lean`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean) · 123 lines · [Study](../papers/relay-2027-01-01/Draft-R528/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R528/Triangle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside528.Triangle.square`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L8) | — | — |
| [`Inside528.Triangle.residual`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L15) | — | — |
| [`Inside528.Triangle.other`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L21) | — | — |
| [`Inside528.Triangle.mid`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L30) | — | — |
| [`Inside528.Triangle.cap`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L40) | — | — |
| [`Inside528.Triangle.paired`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L45) | — | — |
| [`Inside528.Triangle.factor`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L54) | — | — |
| [`Inside528.Triangle.optimum`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L59) | — | — |
| [`Inside528.Triangle.blind`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L72) | — | — |
| [`Inside528.Triangle.signal`](../papers/relay-2027-01-01/Draft-R528/Triangle.lean#L102) | — | — |

## Draft-R529.Budget

[Open `papers/relay-2027-01-01/Draft-R529/Budget.lean`](../papers/relay-2027-01-01/Draft-R529/Budget.lean) · 60 lines · [Study](../papers/relay-2027-01-01/Draft-R529/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R529/Budget-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside529.Budget.affine`](../papers/relay-2027-01-01/Draft-R529/Budget.lean#L7) | — | — |
| [`Inside529.Budget.readers`](../papers/relay-2027-01-01/Draft-R529/Budget.lean#L27) | — | — |
| [`Inside529.Budget.conditional`](../papers/relay-2027-01-01/Draft-R529/Budget.lean#L30) | — | — |
| [`Inside529.Budget.twoSteps`](../papers/relay-2027-01-01/Draft-R529/Budget.lean#L35) | — | — |
| [`Inside529.Budget.blind`](../papers/relay-2027-01-01/Draft-R529/Budget.lean#L39) | — | — |
| [`Inside529.Budget.lower`](../papers/relay-2027-01-01/Draft-R529/Budget.lean#L42) | — | — |
| [`Inside529.Budget.trial`](../papers/relay-2027-01-01/Draft-R529/Budget.lean#L47) | — | — |

## Draft-R529.Common

[Open `papers/relay-2027-01-01/Draft-R529/Common.lean`](../papers/relay-2027-01-01/Draft-R529/Common.lean) · 78 lines · [Study](../papers/relay-2027-01-01/Draft-R529/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R529/Common-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside529.Common.thin`](../papers/relay-2027-01-01/Draft-R529/Common.lean#L7) | — | — |
| [`Inside529.Common.overlap`](../papers/relay-2027-01-01/Draft-R529/Common.lean#L19) | — | — |
| [`Inside529.Common.energy`](../papers/relay-2027-01-01/Draft-R529/Common.lean#L28) | — | — |
| [`Inside529.Common.count`](../papers/relay-2027-01-01/Draft-R529/Common.lean#L33) | — | — |

## Draft-R529.Joint

[Open `papers/relay-2027-01-01/Draft-R529/Joint.lean`](../papers/relay-2027-01-01/Draft-R529/Joint.lean) · 60 lines · [Study](../papers/relay-2027-01-01/Draft-R529/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R529/Joint-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside529.Joint.repeatBound`](../papers/relay-2027-01-01/Draft-R529/Joint.lean#L7) | — | — |
| [`Inside529.Joint.origin`](../papers/relay-2027-01-01/Draft-R529/Joint.lean#L10) | — | — |
| [`Inside529.Joint.eigengap`](../papers/relay-2027-01-01/Draft-R529/Joint.lean#L13) | — | — |
| [`Inside529.Joint.traceCost`](../papers/relay-2027-01-01/Draft-R529/Joint.lean#L17) | — | — |
| [`Inside529.Joint.single`](../papers/relay-2027-01-01/Draft-R529/Joint.lean#L30) | — | — |
| [`Inside529.Joint.budget`](../papers/relay-2027-01-01/Draft-R529/Joint.lean#L39) | — | — |

## Draft-R529.Transfer

[Open `papers/relay-2027-01-01/Draft-R529/Transfer.lean`](../papers/relay-2027-01-01/Draft-R529/Transfer.lean) · 65 lines · [Study](../papers/relay-2027-01-01/Draft-R529/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R529/Transfer-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside529.Transfer.survival`](../papers/relay-2027-01-01/Draft-R529/Transfer.lean#L8) | — | — |
| [`Inside529.Transfer.row`](../papers/relay-2027-01-01/Draft-R529/Transfer.lean#L22) | — | — |
| [`Inside529.Transfer.deletion`](../papers/relay-2027-01-01/Draft-R529/Transfer.lean#L29) | — | — |
| [`Inside529.Transfer.telescope`](../papers/relay-2027-01-01/Draft-R529/Transfer.lean#L38) | — | — |
| [`Inside529.Transfer.squaredBias`](../papers/relay-2027-01-01/Draft-R529/Transfer.lean#L51) | — | — |

## Draft-R529.Two

[Open `papers/relay-2027-01-01/Draft-R529/Two.lean`](../papers/relay-2027-01-01/Draft-R529/Two.lean) · 73 lines · [Study](../papers/relay-2027-01-01/Draft-R529/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R529/Two-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside529.Two.triple`](../papers/relay-2027-01-01/Draft-R529/Two.lean#L8) | — | — |
| [`Inside529.Two.variance`](../papers/relay-2027-01-01/Draft-R529/Two.lean#L14) | — | — |
| [`Inside529.Two.rootstep`](../papers/relay-2027-01-01/Draft-R529/Two.lean#L18) | — | — |
| [`Inside529.Two.circle`](../papers/relay-2027-01-01/Draft-R529/Two.lean#L22) | — | — |
| [`Inside529.Two.weighted`](../papers/relay-2027-01-01/Draft-R529/Two.lean#L26) | — | — |
| [`Inside529.Two.aggregate`](../papers/relay-2027-01-01/Draft-R529/Two.lean#L35) | — | — |
| [`Inside529.Two.both`](../papers/relay-2027-01-01/Draft-R529/Two.lean#L48) | — | — |
| [`Inside529.Two.null`](../papers/relay-2027-01-01/Draft-R529/Two.lean#L56) | — | — |

## Draft-R529.Walsh

[Open `papers/relay-2027-01-01/Draft-R529/Walsh.lean`](../papers/relay-2027-01-01/Draft-R529/Walsh.lean) · 105 lines · [Study](../papers/relay-2027-01-01/Draft-R529/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R529/Walsh-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside529.Walsh.swap`](../papers/relay-2027-01-01/Draft-R529/Walsh.lean#L10) | — | — |
| [`Inside529.Walsh.transform`](../papers/relay-2027-01-01/Draft-R529/Walsh.lean#L23) | — | — |
| [`Inside529.Walsh.energy`](../papers/relay-2027-01-01/Draft-R529/Walsh.lean#L34) | — | — |
| [`Inside529.Walsh.product`](../papers/relay-2027-01-01/Draft-R529/Walsh.lean#L44) | — | — |
| [`Inside529.Walsh.convolution`](../papers/relay-2027-01-01/Draft-R529/Walsh.lean#L59) | — | — |
| [`Inside529.Walsh.witness`](../papers/relay-2027-01-01/Draft-R529/Walsh.lean#L78) | — | — |
| [`Inside529.Walsh.floor`](../papers/relay-2027-01-01/Draft-R529/Walsh.lean#L91) | — | — |

## Draft-R529.Witness

[Open `papers/relay-2027-01-01/Draft-R529/Witness.lean`](../papers/relay-2027-01-01/Draft-R529/Witness.lean) · 66 lines · [Study](../papers/relay-2027-01-01/Draft-R529/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R529/Witness-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside529.Witness.pointwise`](../papers/relay-2027-01-01/Draft-R529/Witness.lean#L7) | — | — |
| [`Inside529.Witness.agreement`](../papers/relay-2027-01-01/Draft-R529/Witness.lean#L17) | — | — |
| [`Inside529.Witness.ceiling`](../papers/relay-2027-01-01/Draft-R529/Witness.lean#L30) | — | — |
| [`Inside529.Witness.dimension`](../papers/relay-2027-01-01/Draft-R529/Witness.lean#L34) | — | — |

## Draft-R530.Cut

[Open `papers/relay-2027-01-01/Draft-R530/Cut.lean`](../papers/relay-2027-01-01/Draft-R530/Cut.lean) · 49 lines · [Study](../papers/relay-2027-01-01/Draft-R530/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R530/Cut-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside530.Cut.size`](../papers/relay-2027-01-01/Draft-R530/Cut.lean#L6) | — | — |
| [`Inside530.Cut.total`](../papers/relay-2027-01-01/Draft-R530/Cut.lean#L12) | — | — |
| [`Inside530.Cut.first`](../papers/relay-2027-01-01/Draft-R530/Cut.lean#L20) | — | — |
| [`Inside530.Cut.adaptive`](../papers/relay-2027-01-01/Draft-R530/Cut.lean#L24) | — | — |
| [`Inside530.Cut.lag`](../papers/relay-2027-01-01/Draft-R530/Cut.lean#L30) | — | — |
| [`Inside530.Cut.four`](../papers/relay-2027-01-01/Draft-R530/Cut.lean#L34) | — | — |

## Draft-R530.Delay

[Open `papers/relay-2027-01-01/Draft-R530/Delay.lean`](../papers/relay-2027-01-01/Draft-R530/Delay.lean) · 75 lines · [Study](../papers/relay-2027-01-01/Draft-R530/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R530/Delay-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside530.Delay.pair`](../papers/relay-2027-01-01/Draft-R530/Delay.lean#L7) | — | — |
| [`Inside530.Delay.simultaneous`](../papers/relay-2027-01-01/Draft-R530/Delay.lean#L17) | — | — |
| [`Inside530.Delay.twoLimited`](../papers/relay-2027-01-01/Draft-R530/Delay.lean#L24) | — | — |
| [`Inside530.Delay.bottleneck`](../papers/relay-2027-01-01/Draft-R530/Delay.lean#L29) | — | — |
| [`Inside530.Delay.fourth`](../papers/relay-2027-01-01/Draft-R530/Delay.lean#L34) | — | — |

## Draft-R530.Noise

[Open `papers/relay-2027-01-01/Draft-R530/Noise.lean`](../papers/relay-2027-01-01/Draft-R530/Noise.lean) · 81 lines · [Study](../papers/relay-2027-01-01/Draft-R530/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R530/Noise-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside530.Noise.weighted`](../papers/relay-2027-01-01/Draft-R530/Noise.lean#L7) | — | — |
| [`Inside530.Noise.combined`](../papers/relay-2027-01-01/Draft-R530/Noise.lean#L30) | — | — |
| [`Inside530.Noise.mask`](../papers/relay-2027-01-01/Draft-R530/Noise.lean#L36) | — | — |
| [`Inside530.Noise.exactCount`](../papers/relay-2027-01-01/Draft-R530/Noise.lean#L47) | — | — |
| [`Inside530.Noise.odd`](../papers/relay-2027-01-01/Draft-R530/Noise.lean#L57) | — | — |
| [`Inside530.Noise.sixteen`](../papers/relay-2027-01-01/Draft-R530/Noise.lean#L67) | — | — |

## Draft-R530.Verifier

[Open `papers/relay-2027-01-01/Draft-R530/Verifier.lean`](../papers/relay-2027-01-01/Draft-R530/Verifier.lean) · 64 lines · [Study](../papers/relay-2027-01-01/Draft-R530/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R530/Verifier-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside530.Verifier.atom`](../papers/relay-2027-01-01/Draft-R530/Verifier.lean#L8) | — | — |
| [`Inside530.Verifier.frame`](../papers/relay-2027-01-01/Draft-R530/Verifier.lean#L16) | — | — |
| [`Inside530.Verifier.robust`](../papers/relay-2027-01-01/Draft-R530/Verifier.lean#L25) | — | — |
| [`Inside530.Verifier.classical`](../papers/relay-2027-01-01/Draft-R530/Verifier.lean#L36) | — | — |
| [`Inside530.Verifier.strict`](../papers/relay-2027-01-01/Draft-R530/Verifier.lean#L42) | — | — |
| [`Inside530.Verifier.bits`](../papers/relay-2027-01-01/Draft-R530/Verifier.lean#L49) | — | — |

## Draft-R531.Ports

[Open `papers/relay-2027-01-01/Draft-R531/Ports.lean`](../papers/relay-2027-01-01/Draft-R531/Ports.lean) · 61 lines · [Study](../papers/relay-2027-01-01/Draft-R531/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R531/Ports-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside531.Ports.column`](../papers/relay-2027-01-01/Draft-R531/Ports.lean#L7) | — | — |
| [`Inside531.Ports.tally`](../papers/relay-2027-01-01/Draft-R531/Ports.lean#L13) | — | — |
| [`Inside531.Ports.spectrum`](../papers/relay-2027-01-01/Draft-R531/Ports.lean#L17) | — | — |
| [`Inside531.Ports.bestAnchor`](../papers/relay-2027-01-01/Draft-R531/Ports.lean#L29) | — | — |
| [`Inside531.Ports.total`](../papers/relay-2027-01-01/Draft-R531/Ports.lean#L36) | — | — |
| [`Inside531.Ports.sixteen`](../papers/relay-2027-01-01/Draft-R531/Ports.lean#L46) | — | — |

## Draft-R531.Readers

[Open `papers/relay-2027-01-01/Draft-R531/Readers.lean`](../papers/relay-2027-01-01/Draft-R531/Readers.lean) · 71 lines · [Study](../papers/relay-2027-01-01/Draft-R531/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R531/Readers-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside531.Readers.exchange`](../papers/relay-2027-01-01/Draft-R531/Readers.lean#L7) | — | — |
| [`Inside531.Readers.noTwo`](../papers/relay-2027-01-01/Draft-R531/Readers.lean#L21) | — | — |
| [`Inside531.Readers.signs`](../papers/relay-2027-01-01/Draft-R531/Readers.lean#L27) | — | — |
| [`Inside531.Readers.closeCopies`](../papers/relay-2027-01-01/Draft-R531/Readers.lean#L47) | — | — |
| [`Inside531.Readers.advance`](../papers/relay-2027-01-01/Draft-R531/Readers.lean#L60) | — | — |

## Draft-R531.Repair

[Open `papers/relay-2027-01-01/Draft-R531/Repair.lean`](../papers/relay-2027-01-01/Draft-R531/Repair.lean) · 49 lines · [Study](../papers/relay-2027-01-01/Draft-R531/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R531/Repair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside531.Repair.retaining`](../papers/relay-2027-01-01/Draft-R531/Repair.lean#L9) | — | — |
| [`Inside531.Repair.lift`](../papers/relay-2027-01-01/Draft-R531/Repair.lean#L13) | — | — |
| [`Inside531.Repair.sectionRank`](../papers/relay-2027-01-01/Draft-R531/Repair.lean#L18) | — | — |
| [`Inside531.Repair.triple`](../papers/relay-2027-01-01/Draft-R531/Repair.lean#L26) | — | — |
| [`Inside531.Repair.schedule`](../papers/relay-2027-01-01/Draft-R531/Repair.lean#L36) | — | — |

## Draft-R531.Separation

[Open `papers/relay-2027-01-01/Draft-R531/Separation.lean`](../papers/relay-2027-01-01/Draft-R531/Separation.lean) · 67 lines · [Study](../papers/relay-2027-01-01/Draft-R531/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R531/Separation-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside531.Separation.budget`](../papers/relay-2027-01-01/Draft-R531/Separation.lean#L7) | — | — |
| [`Inside531.Separation.collect`](../papers/relay-2027-01-01/Draft-R531/Separation.lean#L16) | — | — |
| [`Inside531.Separation.recover`](../papers/relay-2027-01-01/Draft-R531/Separation.lean#L24) | — | — |
| [`Inside531.Separation.phaseAverage`](../papers/relay-2027-01-01/Draft-R531/Separation.lean#L34) | — | — |
| [`Inside531.Separation.phaseGap`](../papers/relay-2027-01-01/Draft-R531/Separation.lean#L44) | — | — |
| [`Inside531.Separation.example32`](../papers/relay-2027-01-01/Draft-R531/Separation.lean#L54) | — | — |

## Draft-R531.Support

[Open `papers/relay-2027-01-01/Draft-R531/Support.lean`](../papers/relay-2027-01-01/Draft-R531/Support.lean) · 128 lines · [Study](../papers/relay-2027-01-01/Draft-R531/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R531/Support-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside531.Support.sectionSize`](../papers/relay-2027-01-01/Draft-R531/Support.lean#L11) | — | — |
| [`Inside531.Support.count`](../papers/relay-2027-01-01/Draft-R531/Support.lean#L31) | — | — |
| [`Inside531.Support.allWords`](../papers/relay-2027-01-01/Draft-R531/Support.lean#L64) | — | — |
| [`Inside531.Support.calibrated`](../papers/relay-2027-01-01/Draft-R531/Support.lean#L70) | — | — |
| [`Inside531.Support.rigid`](../papers/relay-2027-01-01/Draft-R531/Support.lean#L91) | — | — |
| [`Inside531.Support.agreement`](../papers/relay-2027-01-01/Draft-R531/Support.lean#L101) | — | — |
| [`Inside531.Support.oneLine`](../papers/relay-2027-01-01/Draft-R531/Support.lean#L117) | — | — |

## Draft-R532.Audit

[Open `papers/relay-2027-01-01/Draft-R532/Audit.lean`](../papers/relay-2027-01-01/Draft-R532/Audit.lean) · 54 lines · [Study](../papers/relay-2027-01-01/Draft-R532/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R532/Audit-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside532.Audit.split`](../papers/relay-2027-01-01/Draft-R532/Audit.lean#L6) | — | — |
| [`Inside532.Audit.single`](../papers/relay-2027-01-01/Draft-R532/Audit.lean#L13) | — | — |
| [`Inside532.Audit.total`](../papers/relay-2027-01-01/Draft-R532/Audit.lean#L24) | — | — |
| [`Inside532.Audit.optimized`](../papers/relay-2027-01-01/Draft-R532/Audit.lean#L34) | — | — |
| [`Inside532.Audit.spectral`](../papers/relay-2027-01-01/Draft-R532/Audit.lean#L44) | — | — |

## Draft-R532.Four

[Open `papers/relay-2027-01-01/Draft-R532/Four.lean`](../papers/relay-2027-01-01/Draft-R532/Four.lean) · 84 lines · [Study](../papers/relay-2027-01-01/Draft-R532/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R532/Four-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside532.Four.envelope`](../papers/relay-2027-01-01/Draft-R532/Four.lean#L6) | — | — |
| [`Inside532.Four.deficit`](../papers/relay-2027-01-01/Draft-R532/Four.lean#L15) | — | — |
| [`Inside532.Four.weightedSquare`](../papers/relay-2027-01-01/Draft-R532/Four.lean#L26) | — | — |
| [`Inside532.Four.bitCost`](../papers/relay-2027-01-01/Draft-R532/Four.lean#L38) | — | — |
| [`Inside532.Four.comparison`](../papers/relay-2027-01-01/Draft-R532/Four.lean#L49) | — | — |
| [`Inside532.Four.whole`](../papers/relay-2027-01-01/Draft-R532/Four.lean#L60) | — | — |
| [`Inside532.Four.fixed64`](../papers/relay-2027-01-01/Draft-R532/Four.lean#L69) | — | — |

## Draft-R532.Hidden

[Open `papers/relay-2027-01-01/Draft-R532/Hidden.lean`](../papers/relay-2027-01-01/Draft-R532/Hidden.lean) · 106 lines · [Study](../papers/relay-2027-01-01/Draft-R532/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R532/Hidden-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside532.Hidden.combine`](../papers/relay-2027-01-01/Draft-R532/Hidden.lean#L5) | — | — |
| [`Inside532.Hidden.split`](../papers/relay-2027-01-01/Draft-R532/Hidden.lean#L13) | — | — |
| [`Inside532.Hidden.pack`](../papers/relay-2027-01-01/Draft-R532/Hidden.lean#L31) | — | — |
| [`Inside532.Hidden.limit`](../papers/relay-2027-01-01/Draft-R532/Hidden.lean#L49) | — | — |
| [`Inside532.Hidden.sixteen`](../papers/relay-2027-01-01/Draft-R532/Hidden.lean#L74) | — | — |
| [`Inside532.Hidden.large`](../papers/relay-2027-01-01/Draft-R532/Hidden.lean#L79) | — | — |

## Draft-R532.Timing

[Open `papers/relay-2027-01-01/Draft-R532/Timing.lean`](../papers/relay-2027-01-01/Draft-R532/Timing.lean) · 78 lines · [Study](../papers/relay-2027-01-01/Draft-R532/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R532/Timing-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside532.Timing.missing`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L5) | — | — |
| [`Inside532.Timing.readers`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L9) | — | — |
| [`Inside532.Timing.verifier`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L15) | — | — |
| [`Inside532.Timing.subcost`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L18) | — | — |
| [`Inside532.Timing.four`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L24) | — | — |
| [`Inside532.Timing.trial`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L30) | — | — |
| [`Inside532.Timing.budget`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L33) | — | — |
| [`Inside532.Timing.small`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L39) | — | — |
| [`Inside532.Timing.mixture`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L44) | — | — |
| [`Inside532.Timing.shadow`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L49) | — | — |
| [`Inside532.Timing.branchCoin`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L58) | — | — |
| [`Inside532.Timing.risk`](../papers/relay-2027-01-01/Draft-R532/Timing.lean#L62) | — | — |

## Draft-R533.Memory

[Open `papers/relay-2027-01-01/Draft-R533/Memory.lean`](../papers/relay-2027-01-01/Draft-R533/Memory.lean) · 92 lines · [Study](../papers/relay-2027-01-01/Draft-R533/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R533/Memory-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside533.Memory.pairCap`](../papers/relay-2027-01-01/Draft-R533/Memory.lean#L21) | — | — |
| [`Inside533.Memory.atom`](../papers/relay-2027-01-01/Draft-R533/Memory.lean#L36) | — | — |
| [`Inside533.Memory.someGood`](../papers/relay-2027-01-01/Draft-R533/Memory.lean#L53) | — | — |
| [`Inside533.Memory.atLeastFour`](../papers/relay-2027-01-01/Draft-R533/Memory.lean#L62) | — | — |
| [`Inside533.Memory.robustness`](../papers/relay-2027-01-01/Draft-R533/Memory.lean#L83) | — | — |

## Draft-R533.Meter

[Open `papers/relay-2027-01-01/Draft-R533/Meter.lean`](../papers/relay-2027-01-01/Draft-R533/Meter.lean) · 77 lines · [Study](../papers/relay-2027-01-01/Draft-R533/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R533/Meter-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside533.Meter.typeBlock`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L7) | — | — |
| [`Inside533.Meter.leftovers`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L13) | — | — |
| [`Inside533.Meter.ranked`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L16) | — | — |
| [`Inside533.Meter.cut`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L22) | — | — |
| [`Inside533.Meter.echo54`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L27) | — | — |
| [`Inside533.Meter.echo38`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L31) | — | — |
| [`Inside533.Meter.charge`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L35) | — | — |
| [`Inside533.Meter.protocol`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L43) | — | — |
| [`Inside533.Meter.serial26`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L47) | — | — |
| [`Inside533.Meter.serial10`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L54) | — | — |
| [`Inside533.Meter.firstbit`](../papers/relay-2027-01-01/Draft-R533/Meter.lean#L61) | — | — |

## Draft-R533.Order

[Open `papers/relay-2027-01-01/Draft-R533/Order.lean`](../papers/relay-2027-01-01/Draft-R533/Order.lean) · 92 lines · [Study](../papers/relay-2027-01-01/Draft-R533/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R533/Order-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside533.Order.chain`](../papers/relay-2027-01-01/Draft-R533/Order.lean#L11) | — | — |
| [`Inside533.Order.times`](../papers/relay-2027-01-01/Draft-R533/Order.lean#L15) | — | — |
| [`Inside533.Order.next`](../papers/relay-2027-01-01/Draft-R533/Order.lean#L22) | — | — |
| [`Inside533.Order.swap`](../papers/relay-2027-01-01/Draft-R533/Order.lean#L32) | — | — |
| [`Inside533.Order.reversed`](../papers/relay-2027-01-01/Draft-R533/Order.lean#L41) | — | — |
| [`Inside533.Order.rearrange`](../papers/relay-2027-01-01/Draft-R533/Order.lean#L49) | — | — |
| [`Inside533.Order.factor`](../papers/relay-2027-01-01/Draft-R533/Order.lean#L64) | — | — |
| [`Inside533.Order.identical`](../papers/relay-2027-01-01/Draft-R533/Order.lean#L75) | — | — |

## Draft-R533.Return

[Open `papers/relay-2027-01-01/Draft-R533/Return.lean`](../papers/relay-2027-01-01/Draft-R533/Return.lean) · 73 lines · [Study](../papers/relay-2027-01-01/Draft-R533/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R533/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside533.Return.calibration`](../papers/relay-2027-01-01/Draft-R533/Return.lean#L21) | — | — |
| [`Inside533.Return.opposed`](../papers/relay-2027-01-01/Draft-R533/Return.lean#L32) | — | — |
| [`Inside533.Return.signs`](../papers/relay-2027-01-01/Draft-R533/Return.lean#L46) | — | — |
| [`Inside533.Return.sameFuture`](../papers/relay-2027-01-01/Draft-R533/Return.lean#L59) | — | — |

## Draft-R533.Scan

[Open `papers/relay-2027-01-01/Draft-R533/Scan.lean`](../papers/relay-2027-01-01/Draft-R533/Scan.lean) · 167 lines · [Study](../papers/relay-2027-01-01/Draft-R533/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R533/Scan-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside533.Scan.both`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L31) | — | — |
| [`Inside533.Scan.blockClosed`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L35) | — | — |
| [`Inside533.Scan.shorter`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L56) | — | — |
| [`Inside533.Scan.pass`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L61) | — | — |
| [`Inside533.Scan.carry`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L68) | — | — |
| [`Inside533.Scan.enough`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L83) | — | — |
| [`Inside533.Scan.fixed`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L99) | — | — |
| [`Inside533.Scan.still`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L111) | — | — |
| [`Inside533.Scan.stable`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L132) | — | — |
| [`Inside533.Scan.runClosed`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L140) | — | — |
| [`Inside533.Scan.dichotomy`](../papers/relay-2027-01-01/Draft-R533/Scan.lean#L146) | — | — |

## Draft-R533.Seed

[Open `papers/relay-2027-01-01/Draft-R533/Seed.lean`](../papers/relay-2027-01-01/Draft-R533/Seed.lean) · 40 lines · [Study](../papers/relay-2027-01-01/Draft-R533/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R533/Seed-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside533.Seed.twoWords`](../papers/relay-2027-01-01/Draft-R533/Seed.lean#L13) | — | — |
| [`Inside533.Seed.charge`](../papers/relay-2027-01-01/Draft-R533/Seed.lean#L20) | — | — |
| [`Inside533.Seed.frontier`](../papers/relay-2027-01-01/Draft-R533/Seed.lean#L29) | — | — |
| [`Inside533.Seed.thinning`](../papers/relay-2027-01-01/Draft-R533/Seed.lean#L32) | — | — |

## Draft-R534.Arms

[Open `papers/relay-2027-01-01/Draft-R534/Arms.lean`](../papers/relay-2027-01-01/Draft-R534/Arms.lean) · 153 lines · [Study](../papers/relay-2027-01-01/Draft-R534/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R534/Arms-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside534.Arms.total`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L23) | — | — |
| [`Inside534.Arms.force`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L31) | — | — |
| [`Inside534.Arms.dispersion`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L54) | — | — |
| [`Inside534.Arms.floorBound`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L63) | — | — |
| [`Inside534.Arms.equalArms`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L69) | — | — |
| [`Inside534.Paths.distinct`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L103) | — | — |
| [`Inside534.Paths.omitPair`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L106) | — | — |
| [`Inside534.Paths.pairing`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L112) | — | — |
| [`Inside534.Paths.measured`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L118) | — | — |
| [`Inside534.Paths.commonFuture`](../papers/relay-2027-01-01/Draft-R534/Arms.lean#L125) | — | — |

## Draft-R534.Factor

[Open `papers/relay-2027-01-01/Draft-R534/Factor.lean`](../papers/relay-2027-01-01/Draft-R534/Factor.lean) · 65 lines · [Study](../papers/relay-2027-01-01/Draft-R534/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R534/Factor-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside534.Factor.sixteen`](../papers/relay-2027-01-01/Draft-R534/Factor.lean#L16) | — | — |
| [`Inside534.Factor.choose`](../papers/relay-2027-01-01/Draft-R534/Factor.lean#L21) | — | — |
| [`Inside534.Factor.step`](../papers/relay-2027-01-01/Draft-R534/Factor.lean#L26) | — | — |
| [`Inside534.Factor.charge`](../papers/relay-2027-01-01/Draft-R534/Factor.lean#L35) | — | — |
| [`Inside534.Factor.recover`](../papers/relay-2027-01-01/Draft-R534/Factor.lean#L38) | — | — |
| [`Inside534.Factor.noise`](../papers/relay-2027-01-01/Draft-R534/Factor.lean#L41) | — | — |
| [`Inside534.Factor.optStep`](../papers/relay-2027-01-01/Draft-R534/Factor.lean#L46) | — | — |

## Draft-R534.Reverse

[Open `papers/relay-2027-01-01/Draft-R534/Reverse.lean`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean) · 107 lines · [Study](../papers/relay-2027-01-01/Draft-R534/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R534/Reverse-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside534.Reverse.quadratic`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L17) | — | — |
| [`Inside534.Reverse.returnBound`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L22) | — | — |
| [`Inside534.Reverse.filterNorm`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L40) | — | — |
| [`Inside534.Reverse.filtered`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L49) | — | — |
| [`Inside534.Reverse.filteredReturn`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L58) | — | — |
| [`Inside534.Reverse.oneBit`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L71) | — | — |
| [`Inside534.Reverse.enhancement`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L82) | — | — |
| [`Inside534.Reverse.compress`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L85) | — | — |
| [`Inside534.Reverse.reciprocal`](../papers/relay-2027-01-01/Draft-R534/Reverse.lean#L92) | — | — |

## Draft-R535.Join

[Open `papers/relay-2027-01-01/Draft-R535/Join.lean`](../papers/relay-2027-01-01/Draft-R535/Join.lean) · 150 lines · [Study](../papers/relay-2027-01-01/Draft-R535/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R535/Join-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside535.Join.root`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L18) | — | — |
| [`Inside535.Join.above`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L22) | — | — |
| [`Inside535.Join.cross`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L26) | — | — |
| [`Inside535.Join.compression`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L44) | — | — |
| [`Inside535.Join.joint`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L52) | — | — |
| [`Inside535.Join.single`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L71) | — | — |
| [`Inside535.Join.separation`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L84) | — | — |
| [`Inside535.Loops.pair`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L100) | — | — |
| [`Inside535.Loops.fromLaw`](../papers/relay-2027-01-01/Draft-R535/Join.lean#L115) | — | — |

## Draft-R535.Tag

[Open `papers/relay-2027-01-01/Draft-R535/Tag.lean`](../papers/relay-2027-01-01/Draft-R535/Tag.lean) · 99 lines · [Study](../papers/relay-2027-01-01/Draft-R535/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R535/Tag-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside535.Tag.sector`](../papers/relay-2027-01-01/Draft-R535/Tag.lean#L17) | — | — |
| [`Inside535.Tag.protectedReturn`](../papers/relay-2027-01-01/Draft-R535/Tag.lean#L27) | — | — |
| [`Inside535.Tag.expand`](../papers/relay-2027-01-01/Draft-R535/Tag.lean#L41) | — | — |
| [`Inside535.Tag.profitable`](../papers/relay-2027-01-01/Draft-R535/Tag.lean#L46) | — | — |
| [`Inside535.Tag.distinctRecords`](../papers/relay-2027-01-01/Draft-R535/Tag.lean#L66) | — | — |
| [`Inside535.Tag.minimum`](../papers/relay-2027-01-01/Draft-R535/Tag.lean#L73) | — | — |
| [`Inside535.Tag.sequenceFloor`](../papers/relay-2027-01-01/Draft-R535/Tag.lean#L84) | — | — |

## Draft-R535.Witness

[Open `papers/relay-2027-01-01/Draft-R535/Witness.lean`](../papers/relay-2027-01-01/Draft-R535/Witness.lean) · 88 lines · [Study](../papers/relay-2027-01-01/Draft-R535/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R535/Witness-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside535.Witness.size`](../papers/relay-2027-01-01/Draft-R535/Witness.lean#L65) | — | — |
| [`Inside535.Witness.balance`](../papers/relay-2027-01-01/Draft-R535/Witness.lean#L67) | — | — |
| [`Inside535.Witness.certificate`](../papers/relay-2027-01-01/Draft-R535/Witness.lean#L71) | — | — |
| [`Inside535.Witness.margin`](../papers/relay-2027-01-01/Draft-R535/Witness.lean#L73) | — | — |
| [`Inside535.Witness.merge`](../papers/relay-2027-01-01/Draft-R535/Witness.lean#L77) | — | — |

## Draft-R536.Copies

[Open `papers/relay-2027-01-01/Draft-R536/Copies.lean`](../papers/relay-2027-01-01/Draft-R536/Copies.lean) · 39 lines · [Study](../papers/relay-2027-01-01/Draft-R536/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R536/Copies-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside536.Copies.pairLoss`](../papers/relay-2027-01-01/Draft-R536/Copies.lean#L8) | — | — |
| [`Inside536.Copies.crossCut`](../papers/relay-2027-01-01/Draft-R536/Copies.lean#L13) | — | — |
| [`Inside536.Copies.rateBound`](../papers/relay-2027-01-01/Draft-R536/Copies.lean#L21) | — | — |
| [`Inside536.Copies.finiteWhole`](../papers/relay-2027-01-01/Draft-R536/Copies.lean#L27) | — | — |

## Draft-R536.Pieces

[Open `papers/relay-2027-01-01/Draft-R536/Pieces.lean`](../papers/relay-2027-01-01/Draft-R536/Pieces.lean) · 91 lines · [Study](../papers/relay-2027-01-01/Draft-R536/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R536/Pieces-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside536.Pieces.defectSum`](../papers/relay-2027-01-01/Draft-R536/Pieces.lean#L14) | — | — |
| [`Inside536.Pieces.noCircle`](../papers/relay-2027-01-01/Draft-R536/Pieces.lean#L25) | — | — |
| [`Inside536.Pieces.advance`](../papers/relay-2027-01-01/Draft-R536/Pieces.lean#L44) | — | — |
| [`Inside536.Pieces.sameStep`](../papers/relay-2027-01-01/Draft-R536/Pieces.lean#L54) | — | — |
| [`Inside536.Pieces.markedStep`](../papers/relay-2027-01-01/Draft-R536/Pieces.lean#L66) | — | — |
| [`Inside536.Pieces.reversalGap`](../papers/relay-2027-01-01/Draft-R536/Pieces.lean#L79) | — | — |

## Draft-R536.Return

[Open `papers/relay-2027-01-01/Draft-R536/Return.lean`](../papers/relay-2027-01-01/Draft-R536/Return.lean) · 122 lines · [Study](../papers/relay-2027-01-01/Draft-R536/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R536/Return-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside536.Orbit.unitStep`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L11) | — | — |
| [`Inside536.Orbit.late`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L16) | — | — |
| [`Inside536.Orbit.selected`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L29) | — | — |
| [`Inside536.Orbit.noRise`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L43) | — | — |
| [`Inside536.Orbit.finiteLaw`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L60) | — | — |
| [`Inside536.Web.everyFinitePart`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L91) | — | — |
| [`Inside536.Web.inverse`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L103) | — | — |
| [`Inside536.Web.growth`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L106) | — | — |
| [`Inside536.Web.strict`](../papers/relay-2027-01-01/Draft-R536/Return.lean#L110) | — | — |

## Draft-R536.Source

[Open `papers/relay-2027-01-01/Draft-R536/Source.lean`](../papers/relay-2027-01-01/Draft-R536/Source.lean) · 34 lines · [Study](../papers/relay-2027-01-01/Draft-R536/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R536/Source-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside536.Source.twoCeiling`](../papers/relay-2027-01-01/Draft-R536/Source.lean#L8) | — | — |
| [`Inside536.Source.threeCeiling`](../papers/relay-2027-01-01/Draft-R536/Source.lean#L12) | — | — |
| [`Inside536.Source.twoAttained`](../papers/relay-2027-01-01/Draft-R536/Source.lean#L16) | — | — |
| [`Inside536.Source.threeAttained`](../papers/relay-2027-01-01/Draft-R536/Source.lean#L20) | — | — |
| [`Inside536.Source.positiveThree`](../papers/relay-2027-01-01/Draft-R536/Source.lean#L24) | — | — |

## Draft-R537.Cap

[Open `papers/relay-2027-01-01/Draft-R537/Cap.lean`](../papers/relay-2027-01-01/Draft-R537/Cap.lean) · 96 lines · [Study](../papers/relay-2027-01-01/Draft-R537/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R537/Cap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside537.Cap.pay`](../papers/relay-2027-01-01/Draft-R537/Cap.lean#L38) | — | — |
| [`Inside537.Cap.sector`](../papers/relay-2027-01-01/Draft-R537/Cap.lean#L45) | — | — |
| [`Inside537.Cap.allSectors`](../papers/relay-2027-01-01/Draft-R537/Cap.lean#L76) | — | — |
| [`Inside537.Cap.margin`](../papers/relay-2027-01-01/Draft-R537/Cap.lean#L87) | — | — |

## Draft-R537.Clock

[Open `papers/relay-2027-01-01/Draft-R537/Clock.lean`](../papers/relay-2027-01-01/Draft-R537/Clock.lean) · 77 lines · [Study](../papers/relay-2027-01-01/Draft-R537/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R537/Clock-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside537.Clock.squares`](../papers/relay-2027-01-01/Draft-R537/Clock.lean#L17) | — | — |
| [`Inside537.Clock.estimate`](../papers/relay-2027-01-01/Draft-R537/Clock.lean#L25) | — | — |
| [`Inside537.Clock.floorBound`](../papers/relay-2027-01-01/Draft-R537/Clock.lean#L31) | — | — |
| [`Inside537.Clock.trine`](../papers/relay-2027-01-01/Draft-R537/Clock.lean#L41) | — | — |
| [`Inside537.Clock.distinctReadings`](../papers/relay-2027-01-01/Draft-R537/Clock.lean#L45) | — | — |
| [`Inside537.Clock.gap`](../papers/relay-2027-01-01/Draft-R537/Clock.lean#L49) | — | — |
| [`Inside537.Clock.boundReturn`](../papers/relay-2027-01-01/Draft-R537/Clock.lean#L56) | — | — |
| [`Inside537.Clock.budget`](../papers/relay-2027-01-01/Draft-R537/Clock.lean#L62) | — | — |

## Draft-R537.Cycle

[Open `papers/relay-2027-01-01/Draft-R537/Cycle.lean`](../papers/relay-2027-01-01/Draft-R537/Cycle.lean) · 75 lines · [Study](../papers/relay-2027-01-01/Draft-R537/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R537/Cycle-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside537.Loop.peak`](../papers/relay-2027-01-01/Draft-R537/Cycle.lean#L28) | — | — |
| [`Inside537.Loop.period`](../papers/relay-2027-01-01/Draft-R537/Cycle.lean#L34) | — | — |
| [`Inside537.Loop.inverseStep`](../papers/relay-2027-01-01/Draft-R537/Cycle.lean#L39) | — | — |
| [`Inside537.Race.ratio`](../papers/relay-2027-01-01/Draft-R537/Cycle.lean#L53) | — | — |
| [`Inside537.Race.staticOrder`](../papers/relay-2027-01-01/Draft-R537/Cycle.lean#L64) | — | — |

## Draft-R537.Reuse

[Open `papers/relay-2027-01-01/Draft-R537/Reuse.lean`](../papers/relay-2027-01-01/Draft-R537/Reuse.lean) · 88 lines · [Study](../papers/relay-2027-01-01/Draft-R537/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R537/Reuse-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside537.Reuse.entry`](../papers/relay-2027-01-01/Draft-R537/Reuse.lean#L23) | — | — |
| [`Inside537.Reuse.amount`](../papers/relay-2027-01-01/Draft-R537/Reuse.lean#L31) | — | — |
| [`Inside537.Reuse.failZero`](../papers/relay-2027-01-01/Draft-R537/Reuse.lean#L37) | — | — |
| [`Inside537.Reuse.same`](../papers/relay-2027-01-01/Draft-R537/Reuse.lean#L44) | — | — |
| [`Inside537.Reuse.neighbour`](../papers/relay-2027-01-01/Draft-R537/Reuse.lean#L56) | — | — |
| [`Inside537.Reuse.passAlong`](../papers/relay-2027-01-01/Draft-R537/Reuse.lean#L70) | — | — |

## Draft-R538.Certificate

[Open `papers/relay-2027-01-01/Draft-R538/Certificate.lean`](../papers/relay-2027-01-01/Draft-R538/Certificate.lean) · 97 lines · [Study](../papers/relay-2027-01-01/Draft-R538/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R538/Certificate-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside538.Certificate.rowBalance`](../papers/relay-2027-01-01/Draft-R538/Certificate.lean#L11) | — | — |
| [`Inside538.Certificate.squareIdentity`](../papers/relay-2027-01-01/Draft-R538/Certificate.lean#L23) | — | — |
| [`Inside538.Certificate.quadraticBound`](../papers/relay-2027-01-01/Draft-R538/Certificate.lean#L51) | — | — |
| [`Inside538.Certificate.minimaxBound`](../papers/relay-2027-01-01/Draft-R538/Certificate.lean#L64) | — | — |

## Draft-R538.Reader

[Open `papers/relay-2027-01-01/Draft-R538/Reader.lean`](../papers/relay-2027-01-01/Draft-R538/Reader.lean) · 74 lines · [Study](../papers/relay-2027-01-01/Draft-R538/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R538/Reader-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside538.Reader.cancelled`](../papers/relay-2027-01-01/Draft-R538/Reader.lean#L14) | — | — |
| [`Inside538.Reader.characterRead`](../papers/relay-2027-01-01/Draft-R538/Reader.lean#L25) | — | — |
| [`Inside538.Reader.twoBlocks`](../papers/relay-2027-01-01/Draft-R538/Reader.lean#L40) | — | — |
| [`Inside538.Reader.strictlyVisible`](../papers/relay-2027-01-01/Draft-R538/Reader.lean#L48) | — | — |
| [`Inside538.Reader.identify`](../papers/relay-2027-01-01/Draft-R538/Reader.lean#L59) | — | — |

## Draft-R538.RecoveryCost

[Open `papers/relay-2027-01-01/Draft-R538/RecoveryCost.lean`](../papers/relay-2027-01-01/Draft-R538/RecoveryCost.lean) · 35 lines · [Study](../papers/relay-2027-01-01/Draft-R538/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R538/RecoveryCost-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside538.RecoveryCost.reliability`](../papers/relay-2027-01-01/Draft-R538/RecoveryCost.lean#L9) | — | — |
| [`Inside538.RecoveryCost.listCost`](../papers/relay-2027-01-01/Draft-R538/RecoveryCost.lean#L21) | — | — |

## Draft-R538.Steps

[Open `papers/relay-2027-01-01/Draft-R538/Steps.lean`](../papers/relay-2027-01-01/Draft-R538/Steps.lean) · 51 lines · [Study](../papers/relay-2027-01-01/Draft-R538/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R538/Steps-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside538.Steps.not420`](../papers/relay-2027-01-01/Draft-R538/Steps.lean#L7) | — | — |
| [`Inside538.Steps.uniqueRatio`](../papers/relay-2027-01-01/Draft-R538/Steps.lean#L28) | — | — |

## Draft-R539.Center

[Open `papers/relay-2027-01-01/Draft-R539/Center.lean`](../papers/relay-2027-01-01/Draft-R539/Center.lean) · 65 lines · [Study](../papers/relay-2027-01-01/Draft-R539/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R539/Center-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside539.Center.head`](../papers/relay-2027-01-01/Draft-R539/Center.lean#L10) | — | — |
| [`Inside539.Center.transfer`](../papers/relay-2027-01-01/Draft-R539/Center.lean#L21) | — | — |
| [`Inside539.Center.recurrence`](../papers/relay-2027-01-01/Draft-R539/Center.lean#L36) | — | — |
| [`Inside539.Center.propagate`](../papers/relay-2027-01-01/Draft-R539/Center.lean#L39) | — | — |
| [`Inside539.Center.allSteps`](../papers/relay-2027-01-01/Draft-R539/Center.lean#L45) | — | — |

## Draft-R539.Cut

[Open `papers/relay-2027-01-01/Draft-R539/Cut.lean`](../papers/relay-2027-01-01/Draft-R539/Cut.lean) · 94 lines · [Study](../papers/relay-2027-01-01/Draft-R539/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R539/Cut-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside539.Cut.dot`](../papers/relay-2027-01-01/Draft-R539/Cut.lean#L16) | — | — |
| [`Inside539.Cut.self`](../papers/relay-2027-01-01/Draft-R539/Cut.lean#L22) | — | — |
| [`Inside539.Cut.signed`](../papers/relay-2027-01-01/Draft-R539/Cut.lean#L28) | — | — |
| [`Inside539.Cut.cancelled`](../papers/relay-2027-01-01/Draft-R539/Cut.lean#L42) | — | — |
| [`Inside539.Cut.largeMinor`](../papers/relay-2027-01-01/Draft-R539/Cut.lean#L48) | — | — |
| [`Inside539.Cut.visibleLimit`](../papers/relay-2027-01-01/Draft-R539/Cut.lean#L73) | — | — |

## Draft-R539.Gap

[Open `papers/relay-2027-01-01/Draft-R539/Gap.lean`](../papers/relay-2027-01-01/Draft-R539/Gap.lean) · 88 lines · [Study](../papers/relay-2027-01-01/Draft-R539/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R539/Gap-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside539.Gap.carry`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L9) | — | — |
| [`Inside539.Gap.cut`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L21) | — | — |
| [`Inside539.Gap.sameExhaust`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L32) | — | — |
| [`Inside539.Gap.crossing`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L36) | — | — |
| [`Inside539.Gap.record`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L40) | — | — |
| [`Inside539.Gap.repeated`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L51) | — | — |
| [`Inside539.Gap.ladder`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L60) | — | — |
| [`Inside539.Gap.split`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L69) | — | — |
| [`Inside539.Gap.orderGap`](../papers/relay-2027-01-01/Draft-R539/Gap.lean#L73) | — | — |

## Draft-R539.Sectors

[Open `papers/relay-2027-01-01/Draft-R539/Sectors.lean`](../papers/relay-2027-01-01/Draft-R539/Sectors.lean) · 37 lines · [Study](../papers/relay-2027-01-01/Draft-R539/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R539/Sectors-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside539.Sectors.envelope`](../papers/relay-2027-01-01/Draft-R539/Sectors.lean#L9) | — | — |
| [`Inside539.Sectors.collision`](../papers/relay-2027-01-01/Draft-R539/Sectors.lean#L18) | — | — |
| [`Inside539.Sectors.count`](../papers/relay-2027-01-01/Draft-R539/Sectors.lean#L23) | — | — |
| [`Inside539.Sectors.robustness`](../papers/relay-2027-01-01/Draft-R539/Sectors.lean#L27) | — | — |

## Draft-R540.Threshold

[Open `papers/relay-2027-01-01/Draft-R540/Threshold.lean`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean) · 140 lines · [Study](../papers/relay-2027-01-01/Draft-R540/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R540/Threshold-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside540.seven_matches`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L37) | — | — |
| [`Inside540.eight_matches`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L40) | — | — |
| [`Inside540.seven_bounds`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L43) | — | — |
| [`Inside540.eight_bounds`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L46) | — | — |
| [`Inside540.seven_sharp`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L49) | — | — |
| [`Inside540.eight_sharp`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L53) | — | — |
| [`Inside540.noisy_rows`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L57) | — | — |
| [`Inside540.noisy_mean`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L60) | — | — |
| [`Inside540.noisy_threshold`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L63) | — | — |
| [`Inside540.ninth_rows`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L71) | — | — |
| [`Inside540.ninth_mean`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L74) | — | — |
| [`Inside540.ninth_threshold`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L77) | — | — |
| [`Inside540.score_bound`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L85) | — | — |
| [`Inside540.tv_bound`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L100) | — | — |
| [`Inside540.averaged_bound`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L110) | — | — |
| [`Inside540.selector_fill`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L114) | — | — |
| [`Inside540.selector_break`](../papers/relay-2027-01-01/Draft-R540/Threshold.lean#L120) | — | — |

## Draft-R541.Selection

[Open `papers/relay-2027-01-01/Draft-R541/Selection.lean`](../papers/relay-2027-01-01/Draft-R541/Selection.lean) · 290 lines · [Study](../papers/relay-2027-01-01/Draft-R541/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R541/Selection-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside541.row_inverse`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L11) | — | — |
| [`Inside541.eight_requires_support`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L33) | — | — |
| [`Inside541.independent_record`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L39) | — | — |
| [`Inside541.collision`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L58) | — | — |
| [`Inside541.same_moment`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L64) | — | — |
| [`Inside541.no_leaf`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L73) | — | — |
| [`Inside541.odd_cycle`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L77) | — | — |
| [`Inside541.phase_pair`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L89) | — | — |
| [`Inside541.phase_lock`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L102) | — | — |
| [`Inside541.return_scalar`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L110) | — | — |
| [`Inside541.stationary_iff`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L121) | — | — |
| [`Inside541.simple_required`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L152) | — | — |
| [`Inside541.stationary_selection`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L168) | — | — |
| [`Inside541.cannot_store`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L192) | — | — |
| [`Inside541.return_variance`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L197) | — | — |
| [`Inside541.register_bypass`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L207) | — | — |
| [`Inside541.offset_invariant`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L216) | — | — |
| [`Inside541.anchor`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L220) | — | — |
| [`Inside541.price_noise`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L226) | — | — |
| [`Inside541.two_prices`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L235) | — | — |
| [`Inside541.triangle_signs`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L257) | — | — |
| [`Inside541.energy_price`](../papers/relay-2027-01-01/Draft-R541/Selection.lean#L262) | — | — |

## Draft-R542.Repair

[Open `papers/relay-2027-01-01/Draft-R542/Repair.lean`](../papers/relay-2027-01-01/Draft-R542/Repair.lean) · 229 lines · [Study](../papers/relay-2027-01-01/Draft-R542/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R542/Repair-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside542.pair_energy`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L21) | — | — |
| [`Inside542.stationary_frequency`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L25) | — | — |
| [`Inside542.hidden_frequency`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L29) | — | — |
| [`Inside542.stationary_offdiag`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L33) | — | — |
| [`Inside542.zero_modes`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L38) | — | — |
| [`Inside542.rigid_orbit`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L42) | — | — |
| [`Inside542.no_partial_overlap`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L48) | — | — |
| [`Inside542.no_pair_orbit`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L52) | — | — |
| [`Inside542.mixed_orbit`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L57) | — | — |
| [`Inside542.coherence_forbidden`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L62) | — | — |
| [`Inside542.sum_is_sufficient`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L67) | — | — |
| [`Inside542.sharp_weight`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L74) | — | — |
| [`Inside542.ground_spare`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L78) | — | — |
| [`Inside542.inaccessible_pair`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L82) | — | — |
| [`Inside542.pair_ceiling`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L85) | — | — |
| [`Inside542.clock_width`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L89) | — | — |
| [`Inside542.retention_deficit`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L94) | — | — |
| [`Inside542.exact_alignment`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L101) | — | — |
| [`Inside542.local_energy_counts`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L107) | — | — |
| [`Inside542.ternary_loss`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L112) | — | — |
| [`Inside542.neighbour_bound`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L116) | — | — |
| [`Inside542.sine_recursion`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L124) | — | — |
| [`Inside542.finite_comparison`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L129) | — | — |
| [`Inside542.fourier_reduction`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L135) | — | — |
| [`Inside542.graph_bound`](../papers/relay-2027-01-01/Draft-R542/Repair.lean#L171) | — | — |

## Draft-R543.Archive

[Open `papers/relay-2027-01-01/Draft-R543/Archive.lean`](../papers/relay-2027-01-01/Draft-R543/Archive.lean) · 350 lines · [Study](../papers/relay-2027-01-01/Draft-R543/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R543/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside543.real_square`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L17) | — | — |
| [`Inside543.hs_rows`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L20) | — | — |
| [`Inside543.chain_telescope`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L25) | — | — |
| [`Inside543.fraction_identity`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L36) | — | — |
| [`Inside543.overlap`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L42) | — | — |
| [`Inside543.archive_bound`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L51) | — | — |
| [`Inside543.exact_record`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L63) | — | — |
| [`Inside543.tree_step`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L71) | — | — |
| [`Inside543.mean_spread`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L77) | — | — |
| [`Inside543.finite_wait`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L86) | — | — |
| [`Inside543.alphabet_budget`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L92) | — | — |
| [`Inside543.saturated_dimension`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L97) | — | — |
| [`Inside543.matched_spectra`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L101) | — | — |
| [`Inside543.three_gaps`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L113) | — | — |
| [`Inside543.clock_ratio`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L117) | — | — |
| [`Inside543.comparison_cost`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L121) | — | — |
| [`Inside543.centered_cost`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L125) | — | — |
| [`Inside543.streaming_price`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L130) | — | — |
| [`Inside543.consume`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L133) | — | — |
| [`Inside543.no_return`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L138) | — | — |
| [`Inside543.conditional_budget`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L143) | — | — |
| [`Inside543.record_from_squares`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L149) | — | — |
| [`Inside543.clock_independent`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L167) | — | — |
| [`Inside543.interval_spread`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L172) | — | — |
| [`Inside543.pinched_record`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L177) | — | — |
| [`Inside543.minimal_cell`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L184) | — | — |
| [`Inside543.observable_cap`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L189) | — | — |
| [`Inside543.eigen_mass`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L202) | — | — |
| [`Inside543.energy_pin`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L213) | — | — |
| [`Inside543.different_slots`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L222) | — | — |
| [`Inside543.directed_pair`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L225) | — | — |
| [`Inside543.translate_diff`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L229) | — | — |
| [`Inside543.cancel_fin`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L232) | — | — |
| [`Inside543.cell_intersection`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L235) | — | — |
| [`Inside543.seven_minimal`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L248) | — | — |
| [`Inside543.crossed_variance`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L256) | — | — |
| [`Inside543.individual_bound`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L268) | — | — |
| [`Inside543.no_hidden_cancellation`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L273) | — | — |
| [`Inside543.swap_pair_weight`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L278) | — | — |
| [`Inside543.swap_growth`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L282) | — | — |
| [`Inside543.swap_floor`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L286) | — | — |
| [`Inside543.swap_mismatch`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L290) | — | — |
| [`Inside543.swap_exclusion`](../papers/relay-2027-01-01/Draft-R543/Archive.lean#L297) | — | — |

## Draft-R544.Archive

[Open `papers/relay-2027-01-01/Draft-R544/Archive.lean`](../papers/relay-2027-01-01/Draft-R544/Archive.lean) · 261 lines · [Study](../papers/relay-2027-01-01/Draft-R544/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R544/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside544.two_lists`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L16) | — | — |
| [`Inside544.controlled_row`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L21) | — | — |
| [`Inside544.averaged_affinity`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L27) | — | — |
| [`Inside544.singular_budget`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L45) | — | — |
| [`Inside544.frame_dimension`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L53) | — | — |
| [`Inside544.six_action_cutoff`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L68) | — | — |
| [`Inside544.tracial_shortfall`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L72) | — | — |
| [`Inside544.word_bessel`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L76) | — | — |
| [`Inside544.word_floor`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L98) | — | — |
| [`Inside544.simultaneous_budget`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L102) | — | — |
| [`Inside544.full_sector`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L106) | — | — |
| [`Inside544.mixed_four`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L114) | — | — |
| [`Inside544.absent_product`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L120) | — | — |
| [`Inside544.common_block`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L127) | — | — |
| [`Inside544.even_odd`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L150) | — | — |
| [`Inside544.parity_pairs`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L154) | — | — |
| [`Inside544.uniform_ceiling`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L158) | — | — |
| [`Inside544.three_path_risk`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L169) | — | — |
| [`Inside544.seven_of_eight`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L171) | — | — |
| [`Inside544.sector_weight`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L176) | — | — |
| [`Inside544.slope_tolerance`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L182) | — | — |
| [`Inside544.leakage`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L190) | — | — |
| [`Inside544.one_wait`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L195) | — | — |
| [`Inside544.no_spectator`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L205) | — | — |
| [`Inside544.joined_bound`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L211) | — | — |
| [`Inside544.exclusion`](../papers/relay-2027-01-01/Draft-R544/Archive.lean#L224) | — | — |

## Draft-R545.Archive

[Open `papers/relay-2027-01-01/Draft-R545/Archive.lean`](../papers/relay-2027-01-01/Draft-R545/Archive.lean) · 226 lines · [Study](../papers/relay-2027-01-01/Draft-R545/README.md) · [Compiler report](../papers/relay-2027-01-01/Draft-R545/Archive-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside545.three_links`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L17) | — | — |
| [`Inside545.shifted_error`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L24) | — | — |
| [`Inside545.path_certificate`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L32) | — | — |
| [`Inside545.quiet_residual`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L43) | — | — |
| [`Inside545.propagate`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L61) | — | — |
| [`Inside545.equal_forever`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L72) | — | — |
| [`Inside545.shift_gram`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L91) | — | — |
| [`Inside545.gram_respects_relations`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L101) | — | — |
| [`Inside545.paired_orbits`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L109) | — | — |
| [`Inside545.same_projection`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L122) | — | — |
| [`Inside545.residue_extreme`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L130) | — | — |
| [`Inside545.two_directions`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L137) | — | — |
| [`Inside545.lag_propagation`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L145) | — | — |
| [`Inside545.mixture_forecast`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L154) | — | — |
| [`Inside545.three_costs`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L163) | — | — |
| [`Inside545.future_by_returns`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L167) | — | — |
| [`Inside545.cubic_monotone`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L176) | — | — |
| [`Inside545.source_balance`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L185) | — | — |
| [`Inside545.first_loss`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L188) | — | — |
| [`Inside545.adjacent_penalty`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L193) | — | — |
| [`Inside545.bit_threshold`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L197) | — | — |
| [`Inside545.residual_bound`](../papers/relay-2027-01-01/Draft-R545/Archive.lean#L200) | — | — |

## Radius

[Open `papers/relay-2027-01-01/Radius.lean`](../papers/relay-2027-01-01/Radius.lean) · 99 lines · [Study](../papers/relay-2027-01-01/README.md) · [Compiler report](../papers/relay-2027-01-01/Radius-log.txt)

| Declaration | Source comment excerpt | Ledger |
| --- | --- | --- |
| [`Inside517.Radius.radialImage`](../papers/relay-2027-01-01/Radius.lean#L11) | Test the affine map on the physical unit direction of each nonzero input, then scale the resulting inequality back to the input's length. | — |
| [`Inside517.Radius.twiceImage`](../papers/relay-2027-01-01/Radius.lean#L26) | The two centered endpoints are almost half-unit inputs. | — |
| [`Inside517.Radius.midRadius`](../papers/relay-2027-01-01/Radius.lean#L41) | A nearly saturated diameter confines the common displacement. The cutoff 1/16 gives 7 + 9h ≤ 121/16 and h ≤ sqrt(h)/4. | — |
| [`Inside517.Radius.affineRadius`](../papers/relay-2027-01-01/Radius.lean#L62) | A radially closed subset of the ball suffices. Convexity and continuity of the affine action are not required for the estimate. | — |
