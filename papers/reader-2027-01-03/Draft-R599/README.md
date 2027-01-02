# R599 · Which wavelengths can the observer afford?

**Local research draft · 2 January 2027 UTC · Conditional mathematical results**

[Overview](../Where-we-stand-R599.md) · [Interactive illustration](../R599-room.html) · [Previous result](../Draft-R598/Rate.md) · [Replay](../R599-replay.txt)

## The result to try to break

A calibrated phase record can be spread across many arrangements. Include every spatial mode with wave number from 2 to 500 and the optimal reference loss still falls inversely with the number of slices. Include every nonzero mode down to the fundamental of an expanding one-dimensional room and the formal limit changes to **95.1411887% loss** for the nominal register. Both claims refer to the same independent isotropic quadratic channel with different sets of modes. The infrared limit also drives the observer's initial expansion fluctuations out of the small-perturbation regime. That failure is part of the result.

1. [Infrared](Infrared.md) gives both limits, the integer prefix argument for arbitrary exact encoders and the launch fluctuation bound.
2. [Transfer](Transfer.md) derives the coefficients from the R597 equations with explicit numerical allowances.
3. [Carrier](Carrier.md) constructs a common correction despite the unknown gas label. Transfer supplies the caps of section 7 for the band from 2 to 500.
4. [Mix](Mix.md) obtains a nonlinear optical signal and solves a separate two-pointer optimization. Its noise assumption is additional.
5. [Control](Control.md) derives the cost of gathering a distributed record on six background spacetimes. The conditional relay uses active controls and ideal storage. Its numerical target of $5500000/N$ is inherited from the narrower R598 band.

## Reproduce the checks

Keep the sibling drafts R595 through R598 in place. Use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and Lean 4.37.0-rc2 in the matching Mathlib environment. Allow several minutes and up to three parallel processes per transfer calculation. Leave assertions enabled.

    python -B verify.py
    python -B verify.py --strict --lean

The verifier checks the manifest and six files from earlier calculations. Strict mode requires exact transcript matches, including floating diagnostics that can vary on other machines. The bounds in Transfer assume conventional binary64 dot products.

| Script | Result | Checks |
|---|---|---|
| [transfer.py](transfer.py) | [Lines](transfer.txt) | Pole, carrier and alias coefficients |
| [cover.py](cover.py) | [Intervals](cover.txt) | Continuous frequency range across all six histories |
| [front.py](front.py) | [Cross-check](front.txt) | Complex forward integration |
| [infrared.py](infrared.py) | [Arithmetic](infrared.txt) | Limiting score, size estimates, prefix test |
| [carrier.py](carrier.py) | [Decoder](carrier.txt) | Bounds, finite polar corrections and parity |
| [mix.py](mix.py) | [Optics](mix.txt) | Nonlinear coefficients and pointer examples |
| [control.py](control.py) | [Transport](control.txt) | Charge, partial access and elapsed time |

The 39 supporting Lean statements cover [prefix identities](Prefix.lean), [decoder inequalities](Carrier.lean), [optical algebra](Mix.lean) and [control bounds](Control.lean). The main channel theorems and physical arguments are analytical. The inputs include a spacetime, matter action, choice of canonical variables, packet state and a prescribed observer coupling. No derivation of those inputs from boundedness alone or experimental confirmation is claimed.
