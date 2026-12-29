# The record after the source is gone

**Daniel John Murray · Bounded Observer R395 · Local follow-up · 29 December 2026**

[Research note](Memory.md) · [Programme overview](../Where-we-stand-R395.md) · [Previous result](../Draft-R394/Pairs.md) · [Previous studies](../Draft-R394/README.md)

Can one read the **memory alone** and still certify the same price as when a measurement touches both the system and its recorder? The written argument gives an affirmative answer with one extra permission. An idle reader can share one source site with its regular partner. The monitor does not need to be strongly coupled. The proof uses different launches, times, measurement axes and contact strengths. The stricter version in which that extra connection is forbidden remains undecided.

[The simulation](memory.py) checks the response estimate for 360 means and the current integral in 60 examples. [The log](memory.txt) also covers derivative weights for seven odd polynomial degrees. Three source qubits and two reader qubits are simulated. The third reader remains an uncoupled spectator, so it is traced out. These are synthetic checks.

[Memory.lean](Memory.lean) and [its reports](Memory-log.txt) check the conversion of two response estimates to a primitive bound, the sum-of-weights inequality for interpolation, its error propagation and an integrated current estimate. The full quantum argument, choice of interpolation nodes, integration by parts and asymptotic theorem remain on paper.

Extract the full archive and run `python -B verify.py --numeric` in this folder. For a fresh Lean build add `--lean PATH_TO_FORMAL` with the prepared pinned tree described in [the R394 guide](../Draft-R394/README.md). The [verifier](verify.py) checks [hashes](SHA256SUMS.txt), links and printed logs. The replay report in the parent folder records the environment. An independent demonstration of the experiment has yet to be carried out.
