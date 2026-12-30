# What could an observer do to tell two worlds apart?

**Daniel John Murray · The Bounded Observer · R417 · 30 December 2026 · Ongoing research**

[Programme overview](../Where-we-stand-R417.md) · [R416](../Draft-R416/README.md) · [Verification receipt](../R417-replay.txt)

Two sets of six numbers give exactly the same list of distances. In a log file they defeat a summary that remembers every gap. In a quantum clock they defeat every ordinary return measurement, even at infinite precision. In each case **one new operation** reveals a difference.

Start with [the two lists](History.md), then [the midpoint experiment](Echo.md). One predicted return rate is **3.23%**, the other **56.83%**. Both come from ordinary finite quantum mechanics. The test distinguishes two candidate spectra. It does not distinguish the larger programme from quantum mechanics.

## How the results fit

| Question | Result and assumptions | Reproduce |
|---|---|---|
| [What must software remember?](History.md) | One append makes all earlier timestamps recoverable. A 12-bit example becomes a 13-bit example. | [Code](history.py) · [Output](history.txt) |
| [Can one physical intervention reveal the missing structure?](Echo.md) | Ordinary and midpoint return curves fix the finite visible energy distribution up to shift and reversal. Exact finite settings and a two-candidate trial design are given separately. | [Code](echo.py) · [Output](echo.txt) |
| [Can two readings force an entire curve?](Shell.md) | With a specified hidden wait, saturation fixes all times and forces a battery with every needed energy difference. [Precedents](Context.md). | [Code](shell.py) · [Output](shell.txt) |
| [Could a program imitate random timing?](Schedule.md) | A programmed qubit can match the common-phase test. A changed third pulse gives 25% versus 100%. | [Code](schedule.py) · [Output](schedule.txt) |
| [What does a repeated controller cost?](Controller.md) | Exact overlap and finish force a sharp dimension. Uniform launch on the whole device forbids intermediate stops under one repeated tick. | [Code](controller.py) · [Output](controller.txt) |
| [What survives finite accuracy?](Precision.md) | With perfect finish and complex overlap error 0.0001 the signal dimensions at 32 ticks are exactly 203 and 220. | [Code](budget.py) · [Output](budget.txt) |
| [Can the machine actually operate?](Machine.md) | One fixed instruction takes unknown qubit pulses and restores the battery. A second construction attains the exact memory price of a sharp record. | [Gates](machine.py) · [Output](machine.txt) · [Minimum](tight.py) · [Output](tight.txt) |
| [Can it reset without knowing what happened?](Reset.md) | A scalar path test detects when one coherent reset works for all hidden alternatives. A finite word cutoff applies under fixed branch dynamics. | [Code](reset.py) · [Output](reset.txt) |
| [What if another laboratory takes the qubit?](Bare.md) | Retaining exact conditional outputs changes the battery requirement. Sharing a reference can mislead collective tests. | [Code](bare.py) · [Output](bare.txt) |
| [Where does the unknown phase enter?](Rate.md) | An unknown internal rate with fixed coupling and restricted readout obeys a sharp short-time bound. | [Code](rate.py) · [Output](rate.txt) |
| [Who can see that the clock has finished?](Invariant.md) | For the R415 apparatus a fully time-averaged readiness effect is a fair coin. Record agreement is a different test. | [Code](invariant.py) · [Output](invariant.txt) |

## What was checked formally

| Source and compiler output | Scope |
|---|---|
| [History](History.lean) · [3](History-log.txt) | Invert the added gaps and establish injectivity for the stated update. |
| [Echo](Echo.lean) · [3](Echo-log.txt) | Midpoint projection identity, real bispectrum formula and pointwise conjugation choice. |
| [Shell](Shell.lean) · [3](Shell-log.txt) | Squared norm bound, variance identity and saturation. |
| [Slot](Slot.lean) · [2](Slot-log.txt) | Orthogonality algebra and the dimension bound from separated slots. |
| [Nest](Nest.lean) · [5](Nest-log.txt) | Trace defect, inclusion and collapse, integer projection size and the One Law test. |
| [Reset](Reset.lean) · [4](Reset-log.txt) | Scalar reset test in the One Law representation. |

The 20 named Lean statements cover specific steps. The analytic uniqueness proof, experimental conditions, full machine constructions and optimality arguments are written mathematics. Numerical results concern synthetic systems. No laboratory measurements or outside referee report are included.

## Reproduce

Keep the study beside R415, R416, its overview and its receipt. Use Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. From this folder run `python -B verify.py --numeric`. For the formal replay add `--lean PATH_TO_PREPARED_FORMAL` targeting the built [One Law tree](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
