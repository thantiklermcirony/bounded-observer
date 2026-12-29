# A change here, a reading far away

**Daniel John Murray · Bounded Observer · R381 · local research supplement · 29 December 2026**

The question for a theory of everything is how the same physics can make a source, transmit its influence and furnish an observer with a clock able to tell what happened. A finite web can have an obvious change near the source while a long-wave reading fades to zero. This supplement explains that failure in a defined class and supplies a competing mechanism with a different outcome.

## The argument in four steps

| Read | What it establishes in the stated model | Calculation |
|---|---|---|
| [1. What survives a local change](Patch.md) | A stable finite modification of a three-period network cannot by itself generate the proposed distant mass signal. The remaining directional response measures a change in stiffness, with a specific ambiguity when volume is unknown. | [Source](cell.py) · [Results](cell.txt) |
| [2. Where the balance goes](Field.md) | In a scalar model, the signal depends on where the source is balanced, how strongly the field is screened and how volume and propagation respond. The estimate includes nonlinear changes of the measurement. | [Source](field.py) · [Results](field.txt) |
| [3. Same equilibrium, different clocks](Delay.md) | Exchanges between neighbours can spread compensation over the whole system. A single slow mode with the specified response needs at least order wavelength to the fourth power to settle. A second mechanism storing current gives the identical final reading with a square-law time. | [Source](delay.py) · [Results](delay.txt) |
| [4. What a reversible reader can retain](Return.md) | A slow exponential return through N ticks requires N+1 dimensions as an exact unitary amplitude. Finite precision weakens that inference. The competing step response cannot be that same kind of amplitude even at two ticks. | [Source](returns.py) · [Results](returns.txt) |

The mass reading is a particular weighted long-wave measurement. The models assume a periodic background with three independent translations. The new result locates why the measurement can fail and why dynamics matter even when static evidence agrees. A scalar exchange model alone does not derive gravity. Neither the microscopic exchange law, the assumed coupling to light and matter, nor the role of a physical clock follows from the programme's founding rule here.

**Best next test.** Hold the final response fixed. Change the wavelength and record both parts of the approach to that response on the same clock. Derive which currents the microscopic system can retain. This tests more than comparing final states.

## What is formal and what is written

- [Signal.lean](Signal.lean) and [its ten dependency reports](Signal-log.txt) cover the energy identity, neutrality, conditional scalar limits, cancellation and flow bounds and the compensating multiplier.
- [Delay.lean](Delay.lean) and [its five dependency reports](Delay-log.txt) cover the single-mode rate bound, its finite-time consequence and both recurrences.
- The harmonic graph estimates, nonlinear remainder control, analytic proof for a general simple slow mode, interpretation and finite-return argument are paper proofs for independent review. The numerical checks are synthetic. No physical trials or claim of priority are reported. AI assisted the research and writing.

## Reproduce the checks

Use a trusted extracted copy with Python assertions enabled. [The verifier](verify.py) checks the [manifest](SHA256SUMS.txt), links and dependency reports. The numerical option replays all four programs and compares the recorded standard output. The final option also recompiles both Lean files, using the pinned toolchain and Mathlib in the programme's [formal workspace](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal). These files import Mathlib only. The extra workspace digest check is for reproducibility. The recorded environment used Python 3.11.9 and NumPy 2.3.3.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_WORKSPACE
```
