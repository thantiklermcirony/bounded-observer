# R391 · When can measurements identify the parts of a world?

**Daniel John Murray · Bounded Observer · 29 December 2026 · Local research draft**

The previous [six-site experiment](../Draft-R390/Six.md) reconstructed an interaction network from its ends. It took for granted that the ends, the copies and the instruments could be distinguished. Here we ask which of those distinctions can be earned from sign records. No experimental results or independent peer review are claimed.

## Read in this order

1. [Operational parts](Parts.md) starts with binary Lüders probes on one unknown finite system. Their records can expose groups, identify the supports of a Hamiltonian, test whether hidden degrees of freedom can be omitted and align the choice of complex conjugation along actual interactions.
2. [A bounded time window](Window.md) replaces derivatives with two averages and an independent score. A whole family of integer-time observations can miss a motion that always flips the answer at half a tick.
3. [When motion certifies the algebra](Rigidity.md) removes the ideal update assumption under a different calibration condition. A finite rank test suffices. A written induction covers generic independent fields and bonds on any connected graph. Section 7 gives a three-setting decision rule and section 8 a quantitative bound. The same paper constructs a device that defeats the inference without the calibration requirement.
4. [Three energy levels](Sectors.md) asks what the motion misses. Complete passivity of the whole source allows thermal populations to reveal hidden choices of orientation and their minimum multiplicity. A [weaker local passivity test](Heat.md) instead uses two copies and the end of a particular kind of network.
5. [How many copies?](Exchange.md) and [where did the signal travel?](Bypass.md) examine the alternative exchange experiments. They separate size from identity of parts, and a specimen interaction from an apparatus interaction. A common controller across copies is an explicit failure mode.

The assumptions vary between papers. A trusted passive source, a calibrated wait, an exchange of independent copies and a particular probe update are distinct physical resources. The generic rank proof does not cover every symmetric Hamiltonian. None of these reconstructions selects the actual interactions of our universe.

## What runs

| Check | Output |
|---|---|
| [Scrambled labels, orientation, hidden drift, filters](calibrate.py) | [Results](calibrate.txt) |
| [Finite window inversion and a grid failure](window.py) | [Results](window.txt) |
| [Ranks, extension step and symmetric exception](rigidity.py) | [Results](rigidity.txt) |
| [1,200-trial decision bounds](trial.py) | [Results](trial.txt) |
| [Hidden sectors of a total Gibbs state](sectors.py) | [Results](sectors.txt) |
| [One-leaf and spectral calculations](heat.py) | [Results](heat.txt) |
| [Exchange models and memory bounds](exchange.py) | [Results](exchange.txt) |
| [Specimen and apparatus routing](bypass.py) | [Results](bypass.txt) |

[Orientation.lean](Orientation.lean) checks six real inner product and propagation results. [Window.lean](Window.lean) checks the nonzero imaginary multiplier, left inverse step and continuous unit-trajectory agreement from a zero integrated deficit. [Orientation report](Orientation-log.txt) · [Window report](Window-log.txt). The operator-algebra arguments, rank induction, experimental interpretation and thermodynamics are written mathematics. No end-to-end Lean proof is claimed.

## Reproduce

Keep this folder next to Draft-R373, Draft-R376, Draft-R377, Draft-R378, Draft-R383, Draft-R388, Draft-R389 and Draft-R390 from the same archive. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2, assertions enabled. Use the [pinned Lean environment](../Draft-R383/README.md) for the final command. From Draft-R391 run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
~~~

The [verifier](verify.py) checks the [file manifest](SHA256SUMS.txt), local links and saved dependency reports. The second command reruns the eight calculations. The third additionally recompiles both Lean modules in a clean temporary directory with warnings as errors. The pinned kernel digest checks the environment. Both new modules import only Mathlib.
