# What does the observer have to build?

**Daniel John Murray · The Bounded Observer · R420 · 30 December 2026 · Research for review**

[Programme overview](../Where-we-stand-R420.md) · [Previous study](../Draft-R419/README.md) · [Replay](../R420-replay.txt)

Imagine several copies of a clock inside a sealed box. You have no diagram of its internal state. Can a detector built in advance learn the energies visible to that clock? Can it learn how often the experiment is interrupted without timing any individual run?

## Three ways to build the comparison

| Construction | What is recovered | What it costs |
|---|---|---|
| [Two copies with exchange](Exchange.md) | Two strengths recover the visible distribution up to translation for distinct absolute rates. At zero second drift, a single strength can work across a coherent preparation family. | A fixed interaction between copies during the wait and a matched joint return test. Identical or opposite rates can fail completely. |
| [Three freely evolving copies](Triangle.md) | One fixed binary comparison suffices with exact return probabilities at variable times. Three copies are minimal for this class of basis-independent final comparisons. Relative spacings can also be recovered with a suitable preparation family. | Labelled order, repeatable differential evolution and a cyclic measurement. A finite exact stopping rule with hidden exponential waits uses all three outcomes. |
| [An internal two-level pointer](Pointer.md) | The statistics of the pointer give both an oriented spectral comparison and the rate of an independent exponential stop. | Three systems with pointer-controlled evolution, a known pointer drive, calibrated readout axes, repeatable trials and the stop model. |

**The common idea.** A comparison between two freely evolved rays sees the magnitude of their overlap. Three around a loop can also carry an orientation. The signed differences in that loop have a distribution whose higher moments determine the original visible energies. A common evolution cancels. No assumption about spatial distances enters. Finite complex quantum mechanics, the ability to prepare copies and a physical source of differential evolution are still supplied.

**What if the stopping time is biased?** [The dependent-stop test](Dependent.md) constructs a misleadingly stable rate and then recovers the whole joint distribution of signed energy differences and hidden stop rates with at most three detunings. It uses many drive strengths and exact averages under a fixed finite mixture of conditional exponential laws. A shorter test checks for one common rate.

## Two ways to challenge the calculation

* [A timed binary detector](Trial.md) distinguishes four specified candidate clocks with 2,902 fresh triples and a calculated error below 0.70% under the stated tolerances. The detector uses no prepared-state projector.
* [A randomly interrupted pointer](Pointer.md) addresses the same candidates with 7,000 triples, two fixed detunings and only a flip counter. The calculated error is below 0.374% given the stated uniform waiting law and calibration conditions. This population experiment is distinct from the unknown exponential rate reconstruction.

The protocols assume the true candidate is on the list. In both designs ordinary single-system return curves coincide across the four ideal candidates. These designs compare predictions **within** quantum mechanics. There are no new laboratory data.

## Reproduce

| Check | Source | Results |
|---|---|---|
| Exchange, failed rates and sharp order | [exchange.py](exchange.py) | [Transcript](exchange.txt) |
| Three-copy moment inversion and relative rate recovery | [triangle.py](triangle.py) | [Transcript](triangle.txt) |
| Exact finite stopping from complex expectations | [cauchy.py](cauchy.py) | [Transcript](cauchy.txt) |
| Cyclic comparison, probability bands and error tails | [trial.py](trial.py) | [Transcript](trial.txt) |
| Pointer reduction, rate estimates and detunings | [pointer.py](pointer.py) | [Transcript](pointer.txt) |
| Stops that depend on the hidden sector | [dependent.py](dependent.py) | [Transcript](dependent.txt) |

[Rates.lean](Rates.lean) checks seven algebraic statements about spacings, powers and scalar inversion. [Report](Rates-log.txt). [Pointer.lean](Pointer.lean) checks seven scalar identities and inequalities for calibration, the kernel, recurrence and risk bound. [Report](Pointer-log.txt). [Hidden.lean](Hidden.lean) checks five steps behind the choice of detunings and collision test. [Report](Hidden-log.txt). The full reconstruction and measurement proofs remain written mathematics.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` for the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Preserve the adjacent R417 to R419 study folders, overview and receipt. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
