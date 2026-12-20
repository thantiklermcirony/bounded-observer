# Which records can an observer use?

**Bounded Observer · 20 December 2026 · 18 working papers · 161 pages**

[Research map](RESEARCH.md) · [Correction to the area argument](CORRECTION.md) · [Lean statements](PROOFS.md) · [Reproduction](CHECKS.md) · [Editions and credits](NOTICE.md)

A signal reaches a boundary. How much of its history can an observer on that boundary actually use? The answer changes when we specify the available operations and the time they take.

Start with [The Cost of a Boundary](18-boundary/The-Cost-of-a-Boundary.pdf). At 15 ticks in the square model, assigning entire sites to either side costs **60 bits** at best. A sufficiently long quantum circuit can reduce that to **57 bits**. Short circuits cannot save even one bit. A different three-site example shows why a smoothly evolving state can have a minimum with no unique rate of change. This matters for any claim that the minimum supplies a physical clock.

## Find a paper

### Clock studies accompanying paper 18

* [The independent calculation](clocks/Strip.md) reproduces two different clock comparisons on 320 sites. [The wall limit](clocks/Limit.md) and [a prediction at new distances](clocks/Distance.md) separate the wall and lattice corrections for the sharp cut.
* [The circuit model](clocks/Gates.md) asks what operations a device would need for the fitted division. [The twelve-mode test](clocks/Table.md) rules out eight or fewer layers on a specified grid. [The construction](clocks/Build.md) gives an upper bound and shows the cost of requiring a fast device. All six notes are supplements to the numbered papers.

| Topic | Studies |
| --- | --- |
| What can be inferred from observations? | 01 [The sky in 28 bits](01-sky/README.md) · 02 [The future we imagined](02-emotion/README.md) · 03 [When the tide turns](03-tide/README.md) |
| When does the past become necessary? | 04 [When matter must remember](04-matter/README.md) · 05 [The first reader](05-reader/README.md) · 06 [When motion first matters](06-motion/README.md) · 07 [When three can remember](07-three/README.md) · 08 [What a planet can force](08-planet/README.md) |
| Can a record define a clock or a ruler? | 09 [The measure from inside](09-measure/README.md) · 10 [Where the record goes](10-record/README.md) · 11 [The ninth tick](11-ninth/README.md) |
| How does the measuring device respond? | 12 [When matter answers](12-answer/README.md) · 13 [A ruler from recoil](13-recoil/README.md) · 14 [The second target](14-target/README.md) |
| Which laws agree with a collision? | 15 [What a collision reveals](15-collision/README.md) · 16 [Energy in motion](16-energy/README.md) · 17 [Signals at the Edge](17-signals/README.md) |
| What can the boundary do in the available time? | 18 [The Cost of a Boundary](18-boundary/README.md) · [PDF](18-boundary/The-Cost-of-a-Boundary.pdf) · [ZIP](downloads/Bounded-Observer-The-Cost-of-a-Boundary.zip) |

See [papers 01–17 with direct downloads](PACKAGES.md) and their [catalogue](catalog.json). Paper 18 includes its full source in this directory. Each paper starts from stated assumptions. The collection includes measured associations, failed forecasts, conditional mathematics and proposed tests. It does not establish a complete physical theory.

## Verify the supplement

Run `python -B check_release.py` here with standard Python 3.12 and assertions enabled. The [checker](check_release.py) checks the [complete inventory](MANIFEST.sha256), archive contents, statement references and the [phase counterexample](correction.py). Then use `python -B check_release.py --full` with the packages in the [replay instructions](CHECKS.md) and [paper 18](18-boundary/README.md) to run the offline numerical checks in temporary copies. Only execute code you trust. The optional runs do not fetch outside data or recompile the Lean libraries.

The first three downloads are reduced public editions. The [changes](NOTICE.md) identify the withheld inputs and what can be reproduced without them. The [951 statement entries](statements.csv) refer to saved compiler reports in 15 packages. The main repository search also includes the 31 statements from paper 18. Count these once. A theorem about a model does not establish its physical premises.
