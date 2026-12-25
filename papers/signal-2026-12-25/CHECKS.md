# Reproduce R128–R140

[Reading order](README.md) · [Collection verifier](verify.py) · [All files](SHA256SUMS.txt) · [Research inventory](COLLECTION-SHA256.txt) · [Source note](EDITORIAL.md)

**13 studies · 57 Lean files · 678 saved dependency reports.** Three sources with 23 reports also appear in the IDA lab. [Reach](Inside-R132/Reach/README.md), [Choice](Inside-R134/Choice/README.md) and [Timing](Inside-R136/Timing/README.md) are counted once in the programme index. That leaves 54 further files with 655 reports here. The formal statements cover specified claims under assumptions. Written arguments, model design, numerical convergence and experimental interpretation have separate evidence.

## Check the collection

From the repository root, with Python 3.10 or later and its standard library, run

~~~sh
python -B papers/signal-2026-12-25/verify.py --portable
~~~

The verifier compares the complete directory with the combined ZIP and its receipt, checks both manifests, and opens the 13 original archives without extracting them. It checks the study reports against the Lean names and dependency lists, the original run receipts, local Markdown and HTML targets and the three IDA companion archives. It does not compile Lean, rerun simulations, inspect external websites or establish authorship.

For a downloaded copy, compare the archive's SHA-256 with the [published receipt](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/Bounded-Observer-R128-R140.zip.sha256). Extract to a new directory and run **python -B verify.py --portable** inside **R128-R140**. Without a sibling archive and receipt the standalone check reports the omission and verifies the extracted files. Internal hashes can check consistency only.

## Reproduce one study

Choose a row below and read its study instructions. In that study's **Inside-R** directory, with assertions enabled, use the commands appropriate to your environment.

~~~sh
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The first is a saved-evidence check. The second also runs the study calculations. Some require NumPy and SciPy. The third adds Lean with mathlib available. The fourth adds Python Playwright and a Chromium-family browser. The [R140 environment](Inside-R140/Checks.md) records the exact reference versions. Compare any numerical mismatch with the supplied transcript before drawing a conclusion. The replay logs are records of the original runs, including the original R133 name.

## What differs between copies?

The individual ZIPs and receipts are preserved. For R133 the combined tree uses **Echo.quadraticDifference133** to avoid a name collision with R125. The verifier accepts exactly the two name substitutions in [the Lean file](Inside-R133/Echo/Echo.lean), the corresponding [report](Inside-R133/Echo/Echo-log.txt) and two updated hashes in [the study manifest](Inside-R133/SHA256SUMS.txt). It rejects changes to any other study member.

The first IDA package collects the earlier reminder note and its calculations. The latter two preserve the original archives. Two reading copies point their Lean links into separate downloads. The additional dependency reports in these archives are outside the 678 above.

| IDA companion | Download | Archive receipt |
|---|---|---|
| [Visible reminder loss](IDA-Measurement/README.md) | [Note and calculations](IDA-Measurement.zip) | [SHA-256](IDA-Measurement.zip.sha256) |
| [First card](IDA-Return-Prototype/README.md) | [Prototype](IDA-Return-Prototype.zip) | [SHA-256](IDA-Return-Prototype.zip.sha256) |
| [Delayed reminder](IDA-Next-Step/README.md) | [Next-step study](IDA-Next-Step.zip) | [SHA-256](IDA-Next-Step.zip.sha256) |

## Proof directory

| Study checks | Lean source | Dependency report | Original run |
|---|---|---|---|
| [R128](Inside-R128/Checks.md) | [Cell/Stationary.lean](Inside-R128/Cell/Stationary.lean) | [12 saved statements](Inside-R128/Cell/Stationary-log.txt) | [Replay](R128-checks.txt) |
| [R128](Inside-R128/Checks.md) | [Ladder/Ladder.lean](Inside-R128/Ladder/Ladder.lean) | [17 saved statements](Inside-R128/Ladder/Ladder-log.txt) | [Replay](R128-checks.txt) |
| [R128](Inside-R128/Checks.md) | [Offer/Choice.lean](Inside-R128/Offer/Choice.lean) | [9 saved statements](Inside-R128/Offer/Choice-log.txt) | [Replay](R128-checks.txt) |
| [R128](Inside-R128/Checks.md) | [Recall/Recall.lean](Inside-R128/Recall/Recall.lean) | [9 saved statements](Inside-R128/Recall/Recall-log.txt) | [Replay](R128-checks.txt) |
| [R128](Inside-R128/Checks.md) | [Scale/Scale.lean](Inside-R128/Scale/Scale.lean) | [14 saved statements](Inside-R128/Scale/Scale-log.txt) | [Replay](R128-checks.txt) |
| [R128](Inside-R128/Checks.md) | [Test/Triangle.lean](Inside-R128/Test/Triangle.lean) | [5 saved statements](Inside-R128/Test/Triangle-log.txt) | [Replay](R128-checks.txt) |
| [R129](Inside-R129/Checks.md) | [Clock/Clock.lean](Inside-R129/Clock/Clock.lean) | [6 saved statements](Inside-R129/Clock/Clock-log.txt) | [Replay](R129-checks.txt) |
| [R129](Inside-R129/Checks.md) | [Cube/Cube.lean](Inside-R129/Cube/Cube.lean) | [18 saved statements](Inside-R129/Cube/Cube-log.txt) | [Replay](R129-checks.txt) |
| [R129](Inside-R129/Checks.md) | [Edge/Edge.lean](Inside-R129/Edge/Edge.lean) | [21 saved statements](Inside-R129/Edge/Edge-log.txt) | [Replay](R129-checks.txt) |
| [R129](Inside-R129/Checks.md) | [Intent/Intent.lean](Inside-R129/Intent/Intent.lean) | [9 saved statements](Inside-R129/Intent/Intent-log.txt) | [Replay](R129-checks.txt) |
| [R129](Inside-R129/Checks.md) | [Meter/Meter.lean](Inside-R129/Meter/Meter.lean) | [10 saved statements](Inside-R129/Meter/Meter-log.txt) | [Replay](R129-checks.txt) |
| [R129](Inside-R129/Checks.md) | [Readout/Readout.lean](Inside-R129/Readout/Readout.lean) | [11 saved statements](Inside-R129/Readout/Readout-log.txt) | [Replay](R129-checks.txt) |
| [R129](Inside-R129/Checks.md) | [Rival/Rival.lean](Inside-R129/Rival/Rival.lean) | [21 saved statements](Inside-R129/Rival/Rival-log.txt) | [Replay](R129-checks.txt) |
| [R130](Inside-R130/Checks.md) | [Interior/Interior.lean](Inside-R130/Interior/Interior.lean) | [24 saved statements](Inside-R130/Interior/Interior-log.txt) | [Replay](R130-checks.txt) |
| [R130](Inside-R130/Checks.md) | [Point/Point.lean](Inside-R130/Point/Point.lean) | [12 saved statements](Inside-R130/Point/Point-log.txt) | [Replay](R130-checks.txt) |
| [R130](Inside-R130/Checks.md) | [Ports/Ports.lean](Inside-R130/Ports/Ports.lean) | [10 saved statements](Inside-R130/Ports/Ports-log.txt) | [Replay](R130-checks.txt) |
| [R130](Inside-R130/Checks.md) | [Probe/Count.lean](Inside-R130/Probe/Count.lean) | [7 saved statements](Inside-R130/Probe/Count-log.txt) | [Replay](R130-checks.txt) |
| [R130](Inside-R130/Checks.md) | [Probe/Turn.lean](Inside-R130/Probe/Turn.lean) | [9 saved statements](Inside-R130/Probe/Turn-log.txt) | [Replay](R130-checks.txt) |
| [R130](Inside-R130/Checks.md) | [Receipt/Receipt.lean](Inside-R130/Receipt/Receipt.lean) | [7 saved statements](Inside-R130/Receipt/Receipt-log.txt) | [Replay](R130-checks.txt) |
| [R131](Inside-R131/Checks.md) | [Blind/Blind.lean](Inside-R131/Blind/Blind.lean) | [15 saved statements](Inside-R131/Blind/Blind-log.txt) | [Replay](R131-checks.txt) |
| [R131](Inside-R131/Checks.md) | [Echo/Echo.lean](Inside-R131/Echo/Echo.lean) | [9 saved statements](Inside-R131/Echo/Echo-log.txt) | [Replay](R131-checks.txt) |
| [R131](Inside-R131/Checks.md) | [Flow/Flow.lean](Inside-R131/Flow/Flow.lean) | [11 saved statements](Inside-R131/Flow/Flow-log.txt) | [Replay](R131-checks.txt) |
| [R131](Inside-R131/Checks.md) | [Gate/Gate.lean](Inside-R131/Gate/Gate.lean) | [10 saved statements](Inside-R131/Gate/Gate-log.txt) | [Replay](R131-checks.txt) |
| [R131](Inside-R131/Checks.md) | [Law/Power.lean](Inside-R131/Law/Power.lean) | [8 saved statements](Inside-R131/Law/Power-log.txt) | [Replay](R131-checks.txt) |
| [R131](Inside-R131/Checks.md) | [Law/Sign.lean](Inside-R131/Law/Sign.lean) | [7 saved statements](Inside-R131/Law/Sign-log.txt) | [Replay](R131-checks.txt) |
| [R132](Inside-R132/Checks.md) | [Dispersion/Dispersion.lean](Inside-R132/Dispersion/Dispersion.lean) | [17 saved statements](Inside-R132/Dispersion/Dispersion-log.txt) | [Replay](R132-checks.txt) |
| [R132](Inside-R132/Checks.md) | [Mixture/Mixture.lean](Inside-R132/Mixture/Mixture.lean) | [18 saved statements](Inside-R132/Mixture/Mixture-log.txt) | [Replay](R132-checks.txt) |
| [R132](Inside-R132/Checks.md) | [Radiation/Radiation.lean](Inside-R132/Radiation/Radiation.lean) | [12 saved statements](Inside-R132/Radiation/Radiation-log.txt) | [Replay](R132-checks.txt) |
| [R132](Inside-R132/Checks.md) | [Reach/Reach.lean](Inside-R132/Reach/Reach.lean) | [9 saved statements](Inside-R132/Reach/Reach-log.txt) | [Replay](R132-checks.txt) |
| [R132](Inside-R132/Checks.md) | [Record/Record.lean](Inside-R132/Record/Record.lean) | [14 saved statements](Inside-R132/Record/Record-log.txt) | [Replay](R132-checks.txt) |
| [R133](Inside-R133/Checks.md) | [Blind/Blind.lean](Inside-R133/Blind/Blind.lean) | [24 saved statements](Inside-R133/Blind/Blind-log.txt) | [Replay](R133-checks.txt) |
| [R133](Inside-R133/Checks.md) | [Bridge/Bridge.lean](Inside-R133/Bridge/Bridge.lean) | [11 saved statements](Inside-R133/Bridge/Bridge-log.txt) | [Replay](R133-checks.txt) |
| [R133](Inside-R133/Checks.md) | [Clock/Clock.lean](Inside-R133/Clock/Clock.lean) | [20 saved statements](Inside-R133/Clock/Clock-log.txt) | [Replay](R133-checks.txt) |
| [R133](Inside-R133/Checks.md) | [Composition/Composition.lean](Inside-R133/Composition/Composition.lean) | [15 saved statements](Inside-R133/Composition/Composition-log.txt) | [Replay](R133-checks.txt) |
| [R133](Inside-R133/Checks.md) | [Echo/Echo.lean](Inside-R133/Echo/Echo.lean) | [7 saved statements](Inside-R133/Echo/Echo-log.txt) | [Replay](R133-checks.txt) |
| [R133](Inside-R133/Checks.md) | [Floor/Floor.lean](Inside-R133/Floor/Floor.lean) | [11 saved statements](Inside-R133/Floor/Floor-log.txt) | [Replay](R133-checks.txt) |
| [R133](Inside-R133/Checks.md) | [Swap/Swap.lean](Inside-R133/Swap/Swap.lean) | [17 saved statements](Inside-R133/Swap/Swap-log.txt) | [Replay](R133-checks.txt) |
| [R133](Inside-R133/Checks.md) | [Writer/Writer.lean](Inside-R133/Writer/Writer.lean) | [13 saved statements](Inside-R133/Writer/Writer-log.txt) | [Replay](R133-checks.txt) |
| [R134](Inside-R134/Checks.md) | [Choice/Choice.lean](Inside-R134/Choice/Choice.lean) | [7 saved statements](Inside-R134/Choice/Choice-log.txt) | [Replay](R134-checks.txt) |
| [R134](Inside-R134/Checks.md) | [Mirror/Mirror.lean](Inside-R134/Mirror/Mirror.lean) | [19 saved statements](Inside-R134/Mirror/Mirror-log.txt) | [Replay](R134-checks.txt) |
| [R134](Inside-R134/Checks.md) | [Recoil/Recoil.lean](Inside-R134/Recoil/Recoil.lean) | [7 saved statements](Inside-R134/Recoil/Recoil-log.txt) | [Replay](R134-checks.txt) |
| [R135](Inside-R135/Checks.md) | [Beams/Beams.lean](Inside-R135/Beams/Beams.lean) | [16 saved statements](Inside-R135/Beams/Beams-log.txt) | [Replay](R135-checks.txt) |
| [R135](Inside-R135/Checks.md) | [Frame/Frame.lean](Inside-R135/Frame/Frame.lean) | [21 saved statements](Inside-R135/Frame/Frame-log.txt) | [Replay](R135-checks.txt) |
| [R135](Inside-R135/Checks.md) | [Ledger/Ledger.lean](Inside-R135/Ledger/Ledger.lean) | [6 saved statements](Inside-R135/Ledger/Ledger-log.txt) | [Replay](R135-checks.txt) |
| [R136](Inside-R136/Checks.md) | [Packets/Packets.lean](Inside-R136/Packets/Packets.lean) | [6 saved statements](Inside-R136/Packets/Packets-log.txt) | [Replay](R136-checks.txt) |
| [R136](Inside-R136/Checks.md) | [Rest/Rest.lean](Inside-R136/Rest/Rest.lean) | [15 saved statements](Inside-R136/Rest/Rest-log.txt) | [Replay](R136-checks.txt) |
| [R136](Inside-R136/Checks.md) | [Shared/Shared.lean](Inside-R136/Shared/Shared.lean) | [9 saved statements](Inside-R136/Shared/Shared-log.txt) | [Replay](R136-checks.txt) |
| [R136](Inside-R136/Checks.md) | [Timing/Timing.lean](Inside-R136/Timing/Timing.lean) | [7 saved statements](Inside-R136/Timing/Timing-log.txt) | [Replay](R136-checks.txt) |
| [R137](Inside-R137/Checks.md) | [Extension/Grid.lean](Inside-R137/Extension/Grid.lean) | [7 saved statements](Inside-R137/Extension/Grid-log.txt) | [Replay](R137-checks.txt) |
| [R137](Inside-R137/Checks.md) | [Flight/Flight.lean](Inside-R137/Flight/Flight.lean) | [4 saved statements](Inside-R137/Flight/Flight-log.txt) | [Replay](R137-checks.txt) |
| [R137](Inside-R137/Checks.md) | [Law/Law.lean](Inside-R137/Law/Law.lean) | [18 saved statements](Inside-R137/Law/Law-log.txt) | [Replay](R137-checks.txt) |
| [R138](Inside-R138/Checks.md) | [Motion/Motion.lean](Inside-R138/Motion/Motion.lean) | [13 saved statements](Inside-R138/Motion/Motion-log.txt) | [Replay](R138-checks.txt) |
| [R138](Inside-R138/Checks.md) | [Resonance/Resonance.lean](Inside-R138/Resonance/Resonance.lean) | [8 saved statements](Inside-R138/Resonance/Resonance-log.txt) | [Replay](R138-checks.txt) |
| [R139](Inside-R139/Checks.md) | [Gain/Gain.lean](Inside-R139/Gain/Gain.lean) | [11 saved statements](Inside-R139/Gain/Gain-log.txt) | [Replay](R139-checks.txt) |
| [R139](Inside-R139/Checks.md) | [Readout/Cost.lean](Inside-R139/Readout/Cost.lean) | [9 saved statements](Inside-R139/Readout/Cost-log.txt) | [Replay](R139-checks.txt) |
| [R139](Inside-R139/Checks.md) | [Rule/Rule.lean](Inside-R139/Rule/Rule.lean) | [6 saved statements](Inside-R139/Rule/Rule-log.txt) | [Replay](R139-checks.txt) |
| [R140](Inside-R140/Checks.md) | [Cost/PairCost.lean](Inside-R140/Cost/PairCost.lean) | [10 saved statements](Inside-R140/Cost/PairCost-log.txt) | [Replay](R140-checks.txt) |
