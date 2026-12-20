# What the Echo Can Prove

T01 · 2026-12-19 · Probability and network inversion

[Read the paper](source/paper.pdf) · [Download the original kit](Bounded-Observer-Bridge-Proofs.zip) · [Reproduction guide](source/README.md)

**When does a record fix the odds, and what can the echoes from a network reveal about its shape?**

Under the paper’s probability rules, the odds are unique exactly when every allowed operation acts as a scalar after projection back onto the recorded subspace. Short-time losses from two sites separately and together recover the squared strength of their link.

**Limits.** One listening point can miss extra branches forever. The network construction starts with a spatial metric. Connecting its area change to a change in matter still requires an independently calibrated energy response across observers.

**Where to check.** Sections 1–2 give the probability test, 4–7 reconstruct links and geometry, and 9–10 state the energy test and conditional linear response.

## Follow the evidence

Separate the [probability argument](source/Quantum.lean) from the [cut calculation](source/Cut.lean). The rank of the recorded subspace and the available operations matter.

[Paper source](source/paper.tex) · [Original file hashes](source/SHA256SUMS.txt) · [All indexed proof statements](../PROOFS.md)

### Selected statements in Lean

These files check parts of the mathematics. The full arguments and physical assumptions require separate review.

- [Cut](source/Cut.lean) · [audit of 5](source/Cut-audit.txt)
- [Echo](source/Echo.lean) · [audit of 6](source/Echo-audit.txt)
- [Latch](source/Latch.lean) · [audit of 3](source/Latch-audit.txt)
- [Optics](source/Optics.lean) · [audit of 8](source/Optics-audit.txt)
- [Quantum](source/Quantum.lean) · [audit of 4](source/Quantum-audit.txt)
- [Shell](source/Shell.lean) · [audit of 7](source/Shell-audit.txt)
- [Thermometer](source/Thermometer.lean) · [audit of 4](source/Thermometer-audit.txt)

Related reading · [Counting a Hidden Boundary from One Station](../../../experiments/2026-12-19-measurements/local-echo/README.md) · [From a Switch to a Star](../02-star/README.md)

[All 21 papers](../README.md) · [Results and corrections](../FINDINGS.md) · [Verification](../CHECKS.md)
