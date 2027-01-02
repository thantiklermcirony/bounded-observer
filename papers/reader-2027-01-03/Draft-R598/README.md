# R598 · What the material can learn about its observer

**Bounded Observer · Local mathematical review · 2 January 2027 UTC**

[Plain-language guide](../Where-we-stand-R598.md) · [Interactive tests](../R598-record.html) · [Strict replay](../R598-replay.txt) · [Previous result](../Draft-R597/README.md)

A phase is useful because the observer can compare alternatives. The observer's own motion also responds to those alternatives. In this model, preserving the uniform signal forces part of that distinction to reach the surrounding material. An encoding over many arrangements of the same total can make the loss smaller as the observer grows.

## Results in reading order

| Question | Result | Proof |
|---|---|---|
| Does the five-site protection survive more wavelengths? | Admitting wave numbers 4 through 32 lowers the **ceiling** on mean success to 30.6310% for the five-site register. | [Separated sites](Wide.md) |
| Does the answer rely on the precise Gaussian choice? | On a stated acoustic budget the five-site success ceiling is 55.1237% even for arbitrary acoustic states under independent random placement. A static strain failure has a finite-energy repair. | [Preparation costs](Strain.md) |
| Can a nonlinear optical measurement see what the five signs hide? | Yes. Nine sites are minimal for cancelling both the linear and squared signals in the sign alphabet. A separate two-time optical calculation distinguishes six gas labels. | [Classical and quantum limits](Nine.md) |
| Does the obstruction apply to all quantum encodings? | No. Superposing arrangements of the same total allows one common recovery for all six gas preparations. | [Construction](Many.md) |
| What is the best rate for keeping the quantum record? | With the full uniform packet and projected waves, optimal reference infidelity is of order $1/N$ for encoders preserving the uniform phase action. | [Rate theorem](Rate.md) |
| Can one wave enforce this cost by itself? | Yes for a specified array. A finite calculation with eight bits also checks the decoder against a ceiling. | [Sparse array](Sparse.md) |

The first two rows ask for **classification**. The rate theorem asks for **preservation of coherence with a reference**. The third row contains a **separate classical observation**. These tests give different information to the receiver. None supplies independent physical verification.

## Boundaries of the calculation

Retained inputs include the symmetry-reduced Einstein dynamics, the assumed gas and material, the quantum packet and ordering, canonical coordinates and access to ideal joint operations. The spatial comparison uses constrained first variations and a quadratic quantum channel. It does not control nonlinear interactions between these modes or with the uniform sector. The common alternating patterns can excite frequencies beyond the projection. A static strain cutoff does not give a finite-time nonlinear construction. The experiments with homogeneous optical cores do not fill this gap.

The precise challenge now is whether the information leaking through omitted modes is controlled after the register, its physical preparation and its readout have been included in the same finite evolution. The cancellation of an optical mean cannot itself guarantee quantum protection.

## Reproduce the calculations

Keep Draft-R595, Draft-R596 and Draft-R597 beside this folder. In a matching Mathlib environment use Python 3.11.9 with NumPy 2.3.3, SciPy 1.16.2 and Lean 4.37.0-rc2, with assertions enabled. Allow several minutes for the interval and compiler checks. The broad solver uses at most three parallel worker processes.

    python -B verify.py
    python -B verify.py --strict --lean

The verifier checks the file manifest, pinned inputs and seven calculations. Strict mode requires exact transcript equality, including floating-point diagnostics that can differ on other machines. Lean replay treats warnings as errors and verifies 35 supporting statements. The main analytic theorems remain paper arguments.

| Calculation | Transcript | Scope |
|---|---|---|
| [broad.py](broad.py) | [Intervals](broad.txt) | 96 integrations over continuous subintervals |
| [frame.py](frame.py) | [Bounds](frame.txt) | Spacing, mode aliasing and measurement ceilings |
| [strain.py](strain.py) | [Energy](strain.txt) | Acoustic budget and static support restriction |
| [nine.py](nine.py) | [Optics](nine.txt) | Placement enumeration, two-time inverse and coordinate checks |
| [many.py](many.py) | [Recovery](many.txt) | Bounds for a single decoder across unknown channels |
| [charge.py](charge.py) | [Rate](charge.txt) | Homogeneous lower cost and combined upper bounds |
| [small.py](small.py) | [Direct test](small.txt) | Reduced sector matrices and 54 forward-response comparisons |

Formal components cover [finite inequalities](Limit.lean), [the reference loss sum](Charge.lean), [acoustic and strain identities](ReaderStrain.lean), [optical identities](Nine.lean) and [sector transport](Dicke.lean).
