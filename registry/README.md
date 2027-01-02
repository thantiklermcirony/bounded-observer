# The atlas

[Study index R554–R570](studies-R554-R570.json) · [Reading guide](../papers/relay-2027-01-02/R554-R570.md) · [Formal coverage](../proofs/relay554.md) · [Checks](../papers/relay-2027-01-02/CHECKS.md)

[Study index R546–R553](studies-R546-R553.json) · [Reading guide](../papers/relay-2027-01-01b/R546-R553.md) · [Formal directory](../proofs/relay546.md) · [Checks](../papers/relay-2027-01-01b/CHECKS.md)

[Study index R501–R545](studies-R501-R545.json) · [R545 guides](../papers/relay-2027-01-01/README.md) · [Formal directory](../proofs/relay501.md) · [Replay instructions](../papers/relay-2027-01-01/CHECKS.md)

[Study index R412–R500](studies-R412-R500.json) · [Generator](build_research_index.py) · [Earlier guides](../papers/relay-2026-12-31/README.md) · [Formal directory](../proofs/relay452.md)

This index records file-level evidence. The selected claims register below assigns scientific status separately.

The current project uses [branches.json](branches.json) for operational relationships, [publications.json](publications.json) for dated publication status, and [repositories.json](repositories.json) for component roles. These are distinct from the earlier composition claim catalogue below.

The historical atlas copy before the 13 October corrections is retained under [history/](history/). Current rows carry the verified hormesis and kinematics correction pointers. Original sources remain unchanged.


`atlas.csv` places every work in the programme as a chart of the law.

| Column | What it holds |
|---|---|
| `work` | Internal identifier |
| `short_title` | The work |
| `ssrn` | SSRN record, or `pending` |
| `layer` | Core, Foundations, Observer and state, Physics / Life / Mind chart, or **Outside UHL** |
| `uhl_section` | Where the capstone treats it |
| `bounded_quantity` | What is bounded, and by what |
| `chart` | Which rapidity chart applies |
| `verdict_status` | Status tag and what it rests on |
| `next_test` | **What would move it** |
| `last_result` | What happened when a test ran |

Two rules give the file its meaning.

**Every row has a next test.** A row with no next test is a row that cannot be wrong, and it
does not belong in a register.

**The `Outside UHL` layer is real.** Three works sit there: their conditions are not met, and
the law says nothing about them. Keeping them listed is what stops "universal" from meaning
"unfalsifiable". The law is universal over its four conditions C1–C4 and over nothing else.

Adding a row: see `../CONTRIBUTING.md`. You will be asked for the bounded quantity, its
ceiling, the neutral state, the composition operation, the chart, and one prediction with a
loss condition.
