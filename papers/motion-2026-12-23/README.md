# Can two local clocks share one law?

**Daniel John Murray · The Bounded Observer · R37–R40 · 23 December 2026 · Ongoing research**

[Previous studies](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/renewal-2026-12-23) · [Proof index](https://github.com/thantiklermcirony/bounded-observer/blob/main/proofs/motion.md) · [Four demonstrations](https://thantiklermcirony.github.io/bounded-observer/records.html#motion)

**Start with R40.** Three qubits form two overlapping clocks. A referee secretly chooses one to check. Every candidate has to finish perfectly. With the specified three-to-one preparations, the best fixed generator can score 25/32 at halfway. With only one- and two-site terms it can score at most 21/32. Both limits are attainable. This depends on which information and controls the apparatus has. R40 page 6 shows how fast pairwise motion defeats a naive laboratory inference.

| Order | What changes | Read and check |
|---|---|---|
| R37 · [Can the reader run itself and return?](Inside-Exchange/README.md) | A reader can reset after a chosen operation. Its return alone leaves the choice open. | [PDF](Inside-Exchange/Inside-exchange.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Exchange/index.html) · [Audit](Inside-Exchange/Checks.md) |
| R38 · [When can a clock keep a secret?](Inside-ReturnBand/README.md) | Checking readiness can reveal the number of records in use. Hiding the workload has a cost. | [PDF](Inside-ReturnBand/Inside-return-band.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Inside-ReturnBand/index.html) · [Audit](Inside-ReturnBand/Checks.md) |
| R39 · [Can a record determine motion?](Inside-Ports/README.md) | Three exact stops constrain motion under a support condition. Overlapping pairs expose a limit to extending the clock law. | [PDF](Inside-Ports/Inside-ports.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Ports/index.html) · [Audit](Inside-Ports/Checks.md) |
| R40 · [Can two local clocks share one law?](Inside-SharedMotion/README.md) | Two motions can finish identically yet differ by one pass in eight at halfway. Fast pairwise motion exposes the need for calibration. | [PDF](Inside-SharedMotion/Shared-motion.pdf) · [Interactive](https://thantiklermcirony.github.io/bounded-observer/records/Inside-SharedMotion/index.html) · [Audit](Inside-SharedMotion/Checks.md) |

## What has been checked

Four papers, 72 pages, 24 numerical transcripts and 109 named Lean statements across the study folders. R39 includes 20 prerequisites from R33, leaving 89 new statements. The formal index counts exact repeats once. These are preserved research copies. Their original local-edition wording records their preparation history.

- R39 pages 2–7 require R33's all-copy comparison, a faithful reference, a fixed finite generator and preservation of the helper support. The full operational classification remains under review. R39 pages 21–24 and R40 do not use that classification.
- R40 pages 3–5 distinguish a one-stop channel from one fixed closed evolution. The discrete optimization is machine checked. The quantum reduction is a written derivation. No result here selects the physical interactions of our universe.
- R40 pages 6–8 preserve the failure of inference from a slightly imperfect endpoint alone. The proposed repair uses a measured full endpoint overlap and an independently justified spectral half-width. No physical trials have been run.

Run `python -B verify.py --portable` for the package inventory and saved reports. Use `python -B verify.py` for a numerical replay with Python 3.12 and NumPy. Use `python -B verify.py --lean` to also recompile the proofs with the toolchain and Mathlib paths described in each audit. The verifier copies each study to a temporary directory. Original files remain unchanged.
