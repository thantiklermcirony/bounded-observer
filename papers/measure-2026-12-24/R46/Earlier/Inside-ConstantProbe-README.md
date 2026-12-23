Earlier programme note · Inside-ConstantProbe/README.md · Links to omitted assets shown as archive paths.

# When two bits remember the hidden order

**R43 · Daniel John Murray · 23 December 2026 · Working research**

Read the paper (archive file `Constant-probe.pdf`) · Try the calculation (archive file `index.html`) · Paper source (archive file `Paper.tex`) · Verification (archive file `verify.py`)

Two fixed devices in R42 have the same energy levels and give exactly the same statistics for any uninterrupted wait after a fresh preparation. The R42 observer had to interrupt a run. Here the observer can instead add the **same constant visible field** to each device and wait. No pulse or decision is required during that wait.

## Reading without a timestamp

Supplement on unknown timing (archive file `Timing.md`) · Calculations (archive file `timing.txt`). When the waiting time is uniformly unknown over one cycle, the best single-use success is 21/32. This agrees with the earlier three-to-one clock score. The supplement derives the dependence on shared spectral weights and the point where the equality with the optimal clock ends. It also separates the effects of a common phase and independently randomized phases across many devices.

## Where to look

| Time in units of the first perfect reading | Chance of two reversals, separate sites | Chance of two reversals, shared site | Best identification, equal prior odds |
|---|---:|---:|---:|
| Start | 0% | 0% | 50% |
| Halfway | 0% | 12.5% | 56.25% |
| First perfect reading | 0% | 100% | 100% |
| Twice that time, no earlier reading | 0% | 0% | 50% |

This is an exact model calculation with a specific added Hamiltonian. The modified devices also have the same full spectrum. Every result in the table is for a new run. The field must act throughout. The earlier one-wait equivalence held without this setting.

- **Pages 2–4.** Reduce a pair of arbitrary hidden Hermitian involutions to two-dimensional invariant planes. At resonance their symmetrized and antisymmetrized products appear in the two visible output amplitudes. Both visible sites carry the answer to the binary question at the same time.
- **Pages 5–6.** Compare the entire channels and optimize over inputs, reference systems and final measurements. Among the specified opposite constant fields the unique shortest perfect readout has field strength 1/(2√3), time √3/2 and spectral width times duration 3/2. After removal of the known data term, with no extra common hidden motion, the system returns at twice that time up to an overall sign.
- **Pages 7–9.** Repeating the experiment with new visible pairs on the same hidden memory gives a mixture of independent coin tosses with one fixed hidden bias. For hidden dimension d, exact probabilities through length d−1 fix every longer probability in this model. For fully mixed hidden memory the sharp length is floor(d/2). Distinct models can agree through every shorter length. The upper and lower arguments concern exact probabilities, which can require many trials.
- **Pages 10–12.** Controls and limits. The result relies on prepared signs, calibrated field strengths, qubit factors and a selected readout time. The repeated protocol also requires a fresh pair and external readout at each step. There is no claim that time, geometry, irreversible storage, life or a physical observer have been derived. No hardware experiment has been performed.

## Reproduction

| File | What it covers |
|---|---|
| Probe.lean (archive file `Probe.lean`) · Audit (archive file `Probe-log.txt`) | Thirteen algebraic, time, saturation and finite moment statements. The invariant-plane proof, channel comparison, optimal decision, physical dimension count and repeated measurement argument remain written proofs. |
| probe.py (archive file `probe.py`) · Output (archive file `probe.txt`) | Full five-qubit evolution from the two R42 generators. Two spectra, return, the channel identity, arbitrary involutions and resonance times. |
| history.py (archive file `history.py`) · Output (archive file `history.txt`) | Exact rational lower examples, direct conditional state updates for 2,244 ordered histories and numerical examples at fully mixed initial states. |

## A benchmark for quantum simulation

Split one perfect readout into equal pieces. Propagating the entire system gives the same perfect prediction at any resolution. Giving an observer only the exact short channel with fresh hidden memory on each use changes the problem. For eight equal steps the best possible decision rate falls to **50.02205%**, even allowing extra reference systems and adaptive processing. Page 11 proves the exact optimum and its fifth-power loss of distinguishability as the number of steps grows.

Independent implementation (archive file `simulator.py`) · QuTiP and CVXPY output (archive file `simulator.txt`) · Optional dependencies (archive file `requirements.txt`). This is a test of a modelling decision. Both libraries returned results consistent with their assigned models. It does not identify a software defect. To replay this optional comparison, install the pinned dependencies in a separate Python environment and run `python -B simulator.py`. It checks eight step counts and five single-step channel optimizations. It is separate from the default verifier.

In a clean extraction, run the following checks with Python 3.12. The first requires only the standard library. The second adds NumPy. The third adds Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. Keep assertions enabled.

```
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
```

The manifest (archive file `SHA256SUMS.txt`) covers all companion files. The verifier checks files, links, theorem names and axiom reports, reruns the calculations and optionally recompiles the Lean file. Rebuild the PDF outside this folder with `python -B build.py`. The typesetter (archive file `build.py`) uses pdfLaTeX with Latin Modern, ReportLab and pypdf. Metadata can change on rebuilding. The demonstration is self-contained and works offline.
