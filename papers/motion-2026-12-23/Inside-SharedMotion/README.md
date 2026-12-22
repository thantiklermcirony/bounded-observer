# Can two local clocks share one law?

**R40 · Daniel John Murray · 23 December 2026 · Ongoing research**

[Eight-page paper](Shared-motion.pdf) · [Interactive model](index.html) · [Formal calculation](Shared.lean) · [Reproduce](Checks.md)

A secret referee chooses one of two overlapping pairs. A single fixed three-qubit Hamiltonian has to produce the right operation at the finish. With specified three-to-one preparations, the largest achievable worst-time score is **25/32**. Limiting the generator to one- and two-site terms lowers it to **21/32**. Both are exact halfway limits, a difference of one pass in eight. Uniform average limits are **57/64** and **53/64**.

- **[P]** For the stated discrete optimization, the two conflicting row pairs give sharp inequalities for arbitrary integer lifts and every equally spaced grid. The [14 formal statements](Shared-log.txt) include equality constructions.
- **[D]** The written proof connects the three-qubit experiment to this discrete problem by spectral decomposition and convexity. It assumes a closed three-qubit process with a time-independent generator, no hint about the setting, and an exact endpoint. R39 allows a new channel at each stop.
- **[F]** An arbitrarily accurate final gate without a width bound does not preserve this strict halfway separation. Page 6 constructs an explicit fast pairwise family. The high-score inference from a positive endpoint tolerance alone fails.
- **[D]** Pages 7–8 give a sufficient error bound if the spectral half-width and the full endpoint overlap are independently known.
- **[H]** A calibrated trial could distinguish these control classes. A score incompatible with the bound calls for a check of the model, leakage, preparation, reference, timing and measurement. No experiment has been run.

The derivation uses ordinary quantum mechanics as input. It neither selects the actual Hamiltonian of the universe nor proves that an observer creates physical law.
