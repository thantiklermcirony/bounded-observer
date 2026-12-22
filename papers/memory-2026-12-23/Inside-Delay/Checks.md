# How to check the results

[Overview](README.md) · [Finite population](Room.md) · [Two systems](Source.md) · [Finding a law](Law.md) · [Trial plan](Trial.md) · [Verifier](verify.py) · [File digests](SHA256SUMS.txt)

From this folder, use Python with assertions enabled.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

The first checks the manifest, Markdown references, theorem names and printed dependency reports. The second also replays the three calculations. The last compiles all ten Lean files in order into an empty temporary directory, treating warnings as errors and comparing all dependency reports. The formal files require only Mathlib and its dependencies. Set LEAN_PATH to the compiled library directories and make the chosen Lean executable available. For example, with the same pinned Mathlib project already built, run the verifier by absolute path under that project's lake env.

Tested with leanprover/lean4:v4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, Python 3.12.14, NumPy 2.3.5 and SymPy 1.14.0. A different numerical library may change the last printed digits. The verifier compares complete transcripts.

## Formal coverage

| Module and report | Scope | Theorems |
|---|---|---|
| [Sector](Sector.lean) · [report](Sector-log.txt) | Invariant part of the observable space | [subset](Sector.lean#L28) · [closed](Sector.lean#L32) · [extend](Sector.lean#L39) · [invariant](Sector.lean#L55) · [fills](Sector.lean#L71) · [inside](Sector.lean#L80) |
| [WaitMap](WaitMap.lean) · [report](WaitMap-log.txt) | Restriction and inversion of the waiting map | [stays](WaitMap.lean#L26) · [identity](WaitMap.lean#L31) · [reflects](WaitMap.lean#L41) · [reads](WaitMap.lean#L54) |
| [RandomDelay](RandomDelay.lean) · [report](RandomDelay-log.txt) | Measured quadratic form, support and zero condition | [square](RandomDelay.lean#L16) · [nonneg](RandomDelay.lean#L25) · [zero](RandomDelay.lean#L29) · [one](RandomDelay.lean#L54) |
| [ClockLaw](ClockLaw.lean) · [report](ClockLaw-log.txt) | Complex integral and spectral cancellation | [cancel](ClockLaw.lean#L9) · [inverse](ClockLaw.lean#L33) · [one](ClockLaw.lean#L47) |
| [FieldLaw](FieldLaw.lean) · [report](FieldLaw-log.txt) | All controlled moments and one reachable sector | [step](FieldLaw.lean#L19) · [allPowers](FieldLaw.lean#L25) · [subtract](FieldLaw.lean#L42) · [differences](FieldLaw.lean#L49) · [one](FieldLaw.lean#L62) |
| [Agreement](Agreement.lean) · [report](Agreement-log.txt) | Equivalence under both sets of assumptions | [one](Agreement.lean#L13) |
| [ThreeBits](ThreeBits.lean) · [report](ThreeBits-log.txt) | Finite Pauli counts and bound on the reduced form | [floor](ThreeBits.lean#L21) · [attained](ThreeBits.lean#L23) · [transverse](ThreeBits.lean#L25) · [separation](ThreeBits.lean#L32) · [reverse](ThreeBits.lean#L44) · [rare](ThreeBits.lean#L47) |
| [PairSource](PairSource.lean) · [report](PairSource-log.txt) | Two exact matrix commutators | [clearOf](PairSource.lean#L24) · [inside](PairSource.lean#L31) · [balance](PairSource.lean#L39) · [additive](PairSource.lean#L44) · [product](PairSource.lean#L54) · [diagonal](PairSource.lean#L67) · [canAdd](PairSource.lean#L77) · [canMultiply](PairSource.lean#L85) |
| [Prepare](Prepare.lean) · [report](Prepare-log.txt) | Reference, contraction and joint logarithmic law | [root](Prepare.lean#L11) · [factor](Prepare.lean#L20) · [contract](Prepare.lean#L26) · [repeated](Prepare.lean#L35) · [prior](Prepare.lean#L46) · [numerical](Prepare.lean#L52) · [loglaw](Prepare.lean#L54) · [together](Prepare.lean#L65) |
| [Room](Room.lean) · [report](Room-log.txt) | Weak stationarity, group bounds and pooling | [gap](Room.lean#L16) · [finite](Room.lean#L24) · [lipschitz](Room.lean#L37) · [tangent](Room.lean#L51) · [pooled](Room.lean#L75) · [stationarity](Room.lean#L126) |

The 51 reports list only standard Lean dependencies. Two finite computations use propext alone. The others use propext, Classical.choice and Quot.sound. Local compilation with Mathlib checks mathematical implications. These declarations have separate hypotheses. They do not constitute one formal derivation of the physical assumptions.

The passage from physical transitions to weak stationarity, the convergence of the count chain, entropy and compactness for coherent inputs, preparation of independent copies, analytic continuation, trace and measurement identities, Pauli matrix reduction and concentration bounds are written arguments. The finite-group theorem uses stationarity. The code makes no assertion about how long a physical device needs to mix.

## Calculations

* [room.py](room.py) uses integer word counts and rational arithmetic. [room.txt](room.txt) compares the fixed, independent and shared groups. The interactive uses integer word counts with rounded ratios for display.
* [source.py](source.py) fits a two-site generator from three synthetic response matrices, extracts its conserved direction and checks three-level collisions, entropy and failures. [source.txt](source.txt) reports 90 coherent input trials and a slow near-endpoint control.
* [delay.py](delay.py) computes the field and timer scores, tests hidden sectors and nonstationary measurements, and gives exact rational pivots for the R15 writer. [delay.txt](delay.txt) includes two shot plans. The simulations use deterministic seeds.
