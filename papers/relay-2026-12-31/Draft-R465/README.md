# How far can a small room see?

**The Bounded Observer · R465 · Daniel John Murray · 30 December 2026 · Local research draft**

A very weak link that circles the room can change the inferred speed of a wave while barely changing any finite experiment. Under a quantitative bound on the influence of distant links and coherent access to actual boundary crossings, we derive the optimal power of the required number of wave steps. The proof permits many possible link types and internal components.

![A five-site test and a separate targeted wave experiment](Winding.svg)

## Three ways into the result

1. **The full cost theorem.** Read the [overview](../Where-we-stand-R465.md), [main theorem](Main.md) and [pair of hard examples](Limit.md). Then follow [one winding counter](Register.md), [interference of integer steps](Readout.md) and the [programmable phase extension](Digits.md). These establish rates for calls to a mathematical device. Control cost, total storage and wall time remain separate.
2. **An experiment to try to break.** Start with the [echo](Echo.md). It has a binary outcome and requires a specified candidate link. Contrast this with the [eight-site calculation](First.md), its [optimal five-site version](Small.md) and two readouts, [with](Return.md) and [without](Sector.md) a stationary phase reference. These have different access assumptions.
3. **What to trust.** [Formal scope](Formal.md) separates 20 Lean declarations from written arguments. [Earlier work](Context.md) locates the physical problem and the imported quantum estimation result. The [preceding study](../Draft-R464/README.md) explains the common wave cone and its continuation problem.

## Reproduce

| Program | Transcript | What is checked |
|---|---|---|
| [patch.py](patch.py) | [patch.txt](patch.txt) | Energy contrast, folded links and arbitrarily small signals |
| [small.py](small.py) | [small.txt](small.txt) | Exhaustive small supports, translated patches and a wrong phase convention |
| [energy.py](energy.py) | [energy.txt](energy.txt) | Truncation error from integer amplitudes |
| [sector.py](sector.py) | [sector.txt](sector.txt) | Sector probabilities, aliased frequencies, sampling and finite records |
| [grid.py](grid.py) | [grid.txt](grid.txt) | Projected counter, wave moments, interference, Fourier reconstruction at population means |
| [digits.py](digits.py) | [digits.txt](digits.txt) | Phase addresses, higher order extrapolation and propagator differences |
| [echo.py](echo.py) | [echo.txt](echo.txt) | One-bit decision, exact wave blocks, waiting-only ceiling and null controls |

Keep all studies and the adjacent guides together. From this directory use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and the prepared Lean project described in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean source](Propagation.lean) · [Reports](Propagation-log.txt)

The seven scripts use synthetic systems. They do not run the complete quantum mean estimator, supply a hardware experiment or replace independent review. The incidence dynamics, dimension, band, boundary controls and the moment promise in the reconstruction result remain assumptions.
