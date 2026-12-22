# Can a record determine motion?

**Daniel John Murray · Bounded Observer R39 · 23 December 2026 · Ongoing theoretical research**

[Try the experiments](index.html) · [Read the 24-page paper](Inside-ports.pdf) · [Review the formal scope](Checks.md) · [Combined Lean statement](Lines.lean)

A person watching the same device at the start and finish can miss what happened in between. Which extra observations would tell them how it moved?

## The mathematical result

[R33](https://github.com/thantiklermcirony/bounded-observer/tree/1d8c50785176a4b3a3d75434dd8b4afb7709fca8/papers/renewal-2026-12-23/Inside-TimeLaw) identifies a curve of possible shared records through an ideal test involving arbitrarily many copies. **If the same fixed finite quantum apparatus satisfies that condition at three rationally independent times, and the helper remains within its starting support at those times, the motion on the occupied space is fixed up to a rate and separate helper motion.** The data generator is proportional to the logarithm of the reduced state, plus a constant.

This uses a pure record of full Schmidt rank, an untouched reference side and a fixed Hamiltonian acting on the other side and a private helper. At each stop the output on the two sides must be correlated and pass R33’s full comparison, with the helper initially independent. Each stop may correspond to a different point on the curve. Three ordinary lab readings cannot verify the unlimited-copy premise.

- Pages 2–4 and [Lines.select](Lines.lean) explain why the exact test locks every supported transition to one rate.
- Pages 5–6 construct a two-stop false positive and a static timer that fakes all three stops when the helper may change its support.
- Page 7 relates the permitted interactions to maximum entropy at fixed local data. Any nonscalar law can be encoded in a suitable state. Selecting the real state and rate remains a physical question.
- Pages 8–9 revisit R38. Reusable devices can treat interchangeable records differently even at identical return probabilities and first two moments. A separate bound using only the supports of the terms gives a sharp additive cost for short steps with a gap above it.
- Pages 10–15 give a finite test, the error bounds, a simulation with a hidden bit and an explicit preparation. Page 16 gives the evidence map and prior work.

## A separate finite question

Can a time-independent generator whose terms each touch at most two of three data qubits produce a particular motion? Prepare three matched pairs, act on one half of each, allow a private helper, and check one outcome on the six qubits. Set the stop to 26.772047% of the run.

| Model | Occupied width | Probability of the specified outcome |
|---|---:|---:|
| Proposed parity motion | 1/2 | 0 |
| Any calibrated pair model | At most 1 | At least 1/18 |
| Single-site rotation attaining that minimum | 1 | 1/18 |
| Pair control matching the exact final gate | 1 | 5/48 |
| Pair control with a strongly coupled hidden bit | 513 | About 0.000000717 |

Width is the occupied energy range times the full duration divided by Planck’s constant. The last row explains why an independent check of the energy range matters. Nothing here is a hardware observation. The experiment can challenge a calibrated class. Passing it cannot establish the entire framework.

## A second calibration

Pages 17–20 remove the hard cutoff. Instead, independently bound the frequency variance on the uniform mixture of the eight input strings with one common helper preparation. Under the target variance budget of 1/16, at half a run the minimum for the pair class is **14.786255%**. Zero at this time requires at least three times that variance within the pair class. The optimum for every time and variance is attained by an explicit construction. Terms in this broader pair class can involve a helper in addition to two data sites.

These are different resource assumptions. The second protocol permits tiny weights far from the centre while constraining the whole distribution's second moment. A small empirical sample variance alone cannot certify the required bound.

## Where the law cannot be applied universally

Pages 21–24 ask whether two overlapping pairs can each follow their own logarithmic clock. With the specified compatible probability tables, a single process can pass both tests perfectly at the end. At halfway, the sharp mean ceiling is **80.15347%**, even for an arbitrary noisy channel. This bound requires no energy calibration. The device receives three input qubits and no separate information about which of two tests the observer chose. Passing it that information removes the ceiling. [Proof checks](overlap.txt)

This is a constraint on imposing the isolated-clock law across overlapping regions. Distinct preparations are used. No simultaneous purification of a shared site is assumed.

## Replay

Extract the whole folder. Run `python -B verify.py --portable` for integrity, links and saved reports, `python -B verify.py` to rerun seven calculations with NumPy, or `python -B verify.py --lean` for a fresh build with the [specified libraries](Checks.md). There are 31 additional Lean statements and 20 included from R33. The complete quantum argument is a written proof.
