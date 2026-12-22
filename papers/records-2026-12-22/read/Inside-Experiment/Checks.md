[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Experiment/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 17

[Guide](README.md) · [Verifier](../../collection/Inside-Experiment/verify.py) · [Manifest](../../collection/Inside-Experiment/SHA256SUMS.txt) · [Prior checks](../Chronological/Checks.md)

Extract all seventeen folders together and work in Inside-Experiment. Use Python 3.12 with assertions enabled. The test environment used 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For a fresh compilation put Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

For the earlier replays as well, allow several gigabytes and use

    python -B verify.py --lean --previous

The packaging check compares every entry of the preceding edition against the archive with SHA-256 6bb1f8e384d405c2c23b08e4022e0e88cba7366b88da48cca76787b3c54a953d. The verifier checks all listed hashes, local link targets in this chapter, the axiom report and four new calculations against the logs. Last digits of floating-point outputs may vary across platforms. This edition adds 29 selected Lean statements and four calculation replays to the previous counts of 411 and 122. These counts describe coverage. This chapter's replay does not recompile earlier chapters by default.

## Scope of the proof

[Meeting.lean](../../collection/Inside-Experiment/Meeting.lean) · [Axiom report](../../collection/Inside-Experiment/Meeting-log.txt)

* stressBalance through spatial check the algebra of the current, potential, mass derivative and both constraint derivatives. dyad checks a polynomial implication once identities on an interval have been extended as polynomial identities.
* twoBeams, selection, direction, fixedResponse, beamPrice and einsteinTide check the mixed response, directional coefficient and calibration.
* recordThreshold, replyThreshold and delayControl take the enclosures as inputs. The separate fixed-point integer calculation produces those enclosures.
* transverse, boostedRead, inversePair and overlap check the transverse identities. localSlope, openWindow, windowPoint, windowReads and sideways prove the open overlap and local constancy result from the stated scalar readout equations. limitedRead and finiteFloor check the absolute error implication.

The file does not formalize spacetime geometry, the physical hypotheses, differentiability of a solution, the numerical evolution, the entire quantum argument or a theory of everything. Compilation treats warnings as errors.

## Calculations

| Source and output | Test |
|---|---|
| [law.py](../../collection/Inside-Experiment/law.py) · [log](../../collection/Inside-Experiment/law.txt) | 300 rational tests of the chain rule, current, mass and tide, with a missing-term control. Matched boosted data, including the mixed-component reconstruction, at 101 settings in each of two laws. |
| [meeting.py](../../collection/Inside-Experiment/meeting.py) · [log](../../collection/Inside-Experiment/meeting.txt) | Two laws at three grids, reversed sign, early and partial answers, missing pressure and mixed terms, clock changes and direct gravity checks. |
| [shell.py](../../collection/Inside-Experiment/shell.py) · [log](../../collection/Inside-Experiment/shell.txt) | Spherical crossing, recoil, integer interval enclosures, finite-width flashes and the separate crossing of narrow plane pulses. |
| [internal.py](../../collection/Inside-Experiment/internal.py) · [log](../../collection/Inside-Experiment/internal.txt) | Quantum path clock, deadline, phase reversal, detuning, spectral histories and recurrence. |

The [offline graph](../../collection/Inside-Experiment/index.html) contains its own formulas. Its controls were tested in a simulated document at all 101 settings against the closed expressions for the densities and against positivity of the recovered sources and subluminal motion. Reset was also checked. Browser rendering was not visually inspected. The examples are mathematical model outputs. No laboratory or astronomical data were used.
