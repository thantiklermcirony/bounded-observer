# Reproduce R117–R127

[Reading order](README.md) · [File audit](verify.py) · [Edition manifest](SHA256SUMS.txt) · [Original files](COLLECTION-SHA256.txt) · [Complete ZIP](../Bounded-Observer-R117-R127.zip) · [Checksum](../Bounded-Observer-R117-R127.zip.sha256)

**55 Lean files · 945 saved dependency reports.** Each report concerns one formal statement under its premises. Read the study's checks to see which steps are written arguments or calculations. The replay logs include the results of earlier clean runs. The study sources and original archives match byte for byte.

## Integrity and reproduction

Run the following in the repository root with Python 3.10 or newer.

~~~text
python -B papers/records-2026-12-25/verify.py --portable
~~~

This standard-library check verifies the directory, collection ZIP, individual ZIPs and receipts, local links and saved Lean names and dependencies. It does not rerun the experiments or compile Lean. The collection includes a link back to the preceding study so that R117 retains its original guide. The wrapper adds the reading order, this page, the audit, attributes and the edition manifest.

For a fresh replay, extract the individual study ZIP. From the Inside directory follow its Checks.md, including the documented Python dependencies and Lean environment. Some studies also require a browser for the interactive checks. Keep the folder structure and original data files intact. The all-study ZIP preserves the same layout.

| Study checks | Lean source | Dependency log | Saved run |
|---|---|---|---|
| [R117](Inside-R117/Checks.md) | [Bridge.lean](Inside-R117/Bridge.lean) | [28 saved statements](Inside-R117/Bridge-log.txt) | [Replay](R117-checks.txt) |
| [R117](Inside-R117/Checks.md) | [Repair/Repair.lean](Inside-R117/Repair/Repair.lean) | [2 saved statements](Inside-R117/Repair/Repair-log.txt) | [Replay](R117-checks.txt) |
| [R118](Inside-R118/Checks.md) | [Access/Access.lean](Inside-R118/Access/Access.lean) | [4 saved statements](Inside-R118/Access/Access-log.txt) | [Replay](R118-checks.txt) |
| [R118](Inside-R118/Checks.md) | [Bridge.lean](Inside-R118/Bridge.lean) | [12 saved statements](Inside-R118/Bridge-log.txt) | [Replay](R118-checks.txt) |
| [R118](Inside-R118/Checks.md) | [Rates/Decision.lean](Inside-R118/Rates/Decision.lean) | [3 saved statements](Inside-R118/Rates/Decision-log.txt) | [Replay](R118-checks.txt) |
| [R118](Inside-R118/Checks.md) | [Rates/Retention.lean](Inside-R118/Rates/Retention.lean) | [5 saved statements](Inside-R118/Rates/Retention-log.txt) | [Replay](R118-checks.txt) |
| [R119](Inside-R119/Checks.md) | [Action/Shear.lean](Inside-R119/Action/Shear.lean) | [6 saved statements](Inside-R119/Action/Shear-log.txt) | [Replay](R119-checks.txt) |
| [R119](Inside-R119/Checks.md) | [Field/Entropy.lean](Inside-R119/Field/Entropy.lean) | [3 saved statements](Inside-R119/Field/Entropy-log.txt) | [Replay](R119-checks.txt) |
| [R119](Inside-R119/Checks.md) | [Offset/Displaced.lean](Inside-R119/Offset/Displaced.lean) | [9 saved statements](Inside-R119/Offset/Displaced-log.txt) | [Replay](R119-checks.txt) |
| [R119](Inside-R119/Checks.md) | [Scale/Scale.lean](Inside-R119/Scale/Scale.lean) | [9 saved statements](Inside-R119/Scale/Scale-log.txt) | [Replay](R119-checks.txt) |
| [R120](Inside-R120/Checks.md) | [Bridge/Link.lean](Inside-R120/Bridge/Link.lean) | [8 saved statements](Inside-R120/Bridge/Link-log.txt) | [Replay](R120-checks.txt) |
| [R120](Inside-R120/Checks.md) | [Finite/Finite.lean](Inside-R120/Finite/Finite.lean) | [7 saved statements](Inside-R120/Finite/Finite-log.txt) | [Replay](R120-checks.txt) |
| [R120](Inside-R120/Checks.md) | [Inverse/Load.lean](Inside-R120/Inverse/Load.lean) | [5 saved statements](Inside-R120/Inverse/Load-log.txt) | [Replay](R120-checks.txt) |
| [R120](Inside-R120/Checks.md) | [Meter/Harmonic.lean](Inside-R120/Meter/Harmonic.lean) | [7 saved statements](Inside-R120/Meter/Harmonic-log.txt) | [Replay](R120-checks.txt) |
| [R120](Inside-R120/Checks.md) | [Meter/Meter.lean](Inside-R120/Meter/Meter.lean) | [9 saved statements](Inside-R120/Meter/Meter-log.txt) | [Replay](R120-checks.txt) |
| [R120](Inside-R120/Checks.md) | [Record/Clock.lean](Inside-R120/Record/Clock.lean) | [10 saved statements](Inside-R120/Record/Clock-log.txt) | [Replay](R120-checks.txt) |
| [R121](Inside-R121/Checks.md) | [Copies/Copies.lean](Inside-R121/Copies/Copies.lean) | [9 saved statements](Inside-R121/Copies/Copies-log.txt) | [Replay](R121-checks.txt) |
| [R121](Inside-R121/Checks.md) | [Freeze/Winding.lean](Inside-R121/Freeze/Winding.lean) | [9 saved statements](Inside-R121/Freeze/Winding-log.txt) | [Replay](R121-checks.txt) |
| [R121](Inside-R121/Checks.md) | [Horizon/Curvature.lean](Inside-R121/Horizon/Curvature.lean) | [7 saved statements](Inside-R121/Horizon/Curvature-log.txt) | [Replay](R121-checks.txt) |
| [R121](Inside-R121/Checks.md) | [Latch/Lasting.lean](Inside-R121/Latch/Lasting.lean) | [10 saved statements](Inside-R121/Latch/Lasting-log.txt) | [Replay](R121-checks.txt) |
| [R121](Inside-R121/Checks.md) | [Stability/Cone.lean](Inside-R121/Stability/Cone.lean) | [9 saved statements](Inside-R121/Stability/Cone-log.txt) | [Replay](R121-checks.txt) |
| [R122](Inside-R122/Checks.md) | [Background/Background.lean](Inside-R122/Background/Background.lean) | [19 saved statements](Inside-R122/Background/Background-log.txt) | [Replay](R122-checks.txt) |
| [R122](Inside-R122/Checks.md) | [Quantum/Quantum.lean](Inside-R122/Quantum/Quantum.lean) | [11 saved statements](Inside-R122/Quantum/Quantum-log.txt) | [Replay](R122-checks.txt) |
| [R122](Inside-R122/Checks.md) | [Relay/Relay.lean](Inside-R122/Relay/Relay.lean) | [16 saved statements](Inside-R122/Relay/Relay-log.txt) | [Replay](R122-checks.txt) |
| [R122](Inside-R122/Checks.md) | [Shell/Shell.lean](Inside-R122/Shell/Shell.lean) | [16 saved statements](Inside-R122/Shell/Shell-log.txt) | [Replay](R122-checks.txt) |
| [R123](Inside-R123/Checks.md) | [Control/Control.lean](Inside-R123/Control/Control.lean) | [13 saved statements](Inside-R123/Control/Control-log.txt) | [Replay](R123-checks.txt) |
| [R123](Inside-R123/Checks.md) | [Crossing/Memory.lean](Inside-R123/Crossing/Memory.lean) | [17 saved statements](Inside-R123/Crossing/Memory-log.txt) | [Replay](R123-checks.txt) |
| [R123](Inside-R123/Checks.md) | [Crossing/Storage.lean](Inside-R123/Crossing/Storage.lean) | [21 saved statements](Inside-R123/Crossing/Storage-log.txt) | [Replay](R123-checks.txt) |
| [R123](Inside-R123/Checks.md) | [Crossing/Transit.lean](Inside-R123/Crossing/Transit.lean) | [29 saved statements](Inside-R123/Crossing/Transit-log.txt) | [Replay](R123-checks.txt) |
| [R123](Inside-R123/Checks.md) | [Deposit/Deposit.lean](Inside-R123/Deposit/Deposit.lean) | [12 saved statements](Inside-R123/Deposit/Deposit-log.txt) | [Replay](R123-checks.txt) |
| [R123](Inside-R123/Checks.md) | [Recoil/Recoil.lean](Inside-R123/Recoil/Recoil.lean) | [13 saved statements](Inside-R123/Recoil/Recoil-log.txt) | [Replay](R123-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Axis/Axis.lean](Inside-R124/Axis/Axis.lean) | [20 saved statements](Inside-R124/Axis/Axis-log.txt) | [Replay](R124-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Cycle/Cycle.lean](Inside-R124/Cycle/Cycle.lean) | [16 saved statements](Inside-R124/Cycle/Cycle-log.txt) | [Replay](R124-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Move/Move.lean](Inside-R124/Move/Move.lean) | [28 saved statements](Inside-R124/Move/Move-log.txt) | [Replay](R124-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Reference/Reference.lean](Inside-R124/Reference/Reference.lean) | [17 saved statements](Inside-R124/Reference/Reference-log.txt) | [Replay](R124-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Shape/Cap.lean](Inside-R124/Shape/Cap.lean) | [20 saved statements](Inside-R124/Shape/Cap-log.txt) | [Replay](R124-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Shape/Chords.lean](Inside-R124/Shape/Chords.lean) | [10 saved statements](Inside-R124/Shape/Chords-log.txt) | [Replay](R124-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Shape/Merge.lean](Inside-R124/Shape/Merge.lean) | [31 saved statements](Inside-R124/Shape/Merge-log.txt) | [Replay](R124-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Shape/Shape.lean](Inside-R124/Shape/Shape.lean) | [42 saved statements](Inside-R124/Shape/Shape-log.txt) | [Replay](R124-checks.txt) |
| [R124](Inside-R124/Checks.md) | [Shape/Split.lean](Inside-R124/Shape/Split.lean) | [31 saved statements](Inside-R124/Shape/Split-log.txt) | [Replay](R124-checks.txt) |
| [R125](Inside-R125/Checks.md) | [Copies/Disk.lean](Inside-R125/Copies/Disk.lean) | [33 saved statements](Inside-R125/Copies/Disk-log.txt) | [Replay](R125-checks.txt) |
| [R125](Inside-R125/Checks.md) | [Copies/Joint.lean](Inside-R125/Copies/Joint.lean) | [21 saved statements](Inside-R125/Copies/Joint-log.txt) | [Replay](R125-checks.txt) |
| [R125](Inside-R125/Checks.md) | [Copies/Vote.lean](Inside-R125/Copies/Vote.lean) | [10 saved statements](Inside-R125/Copies/Vote-log.txt) | [Replay](R125-checks.txt) |
| [R125](Inside-R125/Checks.md) | [Root/Echo.lean](Inside-R125/Root/Echo.lean) | [28 saved statements](Inside-R125/Root/Echo-log.txt) | [Replay](R125-checks.txt) |
| [R125](Inside-R125/Checks.md) | [Root/Root.lean](Inside-R125/Root/Root.lean) | [21 saved statements](Inside-R125/Root/Root-log.txt) | [Replay](R125-checks.txt) |
| [R125](Inside-R125/Checks.md) | [Selection/Selection.lean](Inside-R125/Selection/Selection.lean) | [19 saved statements](Inside-R125/Selection/Selection-log.txt) | [Replay](R125-checks.txt) |
| [R125](Inside-R125/Checks.md) | [Transit/Transit.lean](Inside-R125/Transit/Transit.lean) | [32 saved statements](Inside-R125/Transit/Transit-log.txt) | [Replay](R125-checks.txt) |
| [R126](Inside-R126/Checks.md) | [Device/Rank.lean](Inside-R126/Device/Rank.lean) | [31 saved statements](Inside-R126/Device/Rank-log.txt) | [Replay](R126-checks.txt) |
| [R126](Inside-R126/Checks.md) | [Finite/Window.lean](Inside-R126/Finite/Window.lean) | [43 saved statements](Inside-R126/Finite/Window-log.txt) | [Replay](R126-checks.txt) |
| [R126](Inside-R126/Checks.md) | [Packet/Travel.lean](Inside-R126/Packet/Travel.lean) | [34 saved statements](Inside-R126/Packet/Travel-log.txt) | [Replay](R126-checks.txt) |
| [R126](Inside-R126/Checks.md) | [Scattering/Scatter.lean](Inside-R126/Scattering/Scatter.lean) | [32 saved statements](Inside-R126/Scattering/Scatter-log.txt) | [Replay](R126-checks.txt) |
| [R127](Inside-R127/Checks.md) | [Mirror/Mirror.lean](Inside-R127/Mirror/Mirror.lean) | [13 saved statements](Inside-R127/Mirror/Mirror-log.txt) | [Replay](R127-checks.txt) |
| [R127](Inside-R127/Checks.md) | [Plateau/Tag.lean](Inside-R127/Plateau/Tag.lean) | [16 saved statements](Inside-R127/Plateau/Tag-log.txt) | [Replay](R127-checks.txt) |
| [R127](Inside-R127/Checks.md) | [Return/Return.lean](Inside-R127/Return/Return.lean) | [26 saved statements](Inside-R127/Return/Return-log.txt) | [Replay](R127-checks.txt) |
| [R127](Inside-R127/Checks.md) | [Visits/Visits.lean](Inside-R127/Visits/Visits.lean) | [33 saved statements](Inside-R127/Visits/Visits-log.txt) | [Replay](R127-checks.txt) |
