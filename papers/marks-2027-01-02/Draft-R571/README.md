# R571 · The missing record

**2 January 2027 · Conditional finite results and a separate asymptotic clock estimate · Draft for independent review**

[Read the five-page paper](paper/The-Missing-Record.pdf) · [Prior question](../../relay-2027-01-02/Draft-R570/Clock.md) · [Original transfer](../../relay-2027-01-02/Draft-R566/Fock.md) · [Proof scope](Mark.lean) · [Run the checks](verify.py)

Imagine two measurements with averages of exactly zero. If you keep track of which two readings were made under the same conditions, their products can reveal an angle. Scramble the pairing and that information can disappear. This study finds that dependence in two distinct questions about the same finite model. The first asks how to identify a spin convention relative to a count. The second asks how to tell which interaction acts after a pulse.

## What to read

| Question | Result | Boundary |
| --- | --- | --- |
| Can the free stack determine its orientation? | [Local](Local.md) proves that reflected spin tables preserve every ordinary ring and open return. A signed site count separates them for explicit examples at every rank ≥ 2 and every positive b. | Particle-hole exchange maps one description to the other. The reader must keep a fixed definition of occupancy. |
| How much record must be kept? | [Handed](Handed.md) gives an unused-label obstruction, two exact examples with opposite short-test signs and a finite matched-return test with strict sign under full support. | It needs the same tuple, a route oracle and a calibrated site count. The two-layer signal can become extremely small. |
| Would the full spectrum settle the dynamics? | [Dressing](Dressing.md) gives a bounded phase interaction preserving every sector spectrum and one-particle evolution. Launches on two sites recover the phase even under unknown delays when the matched moment is nonzero. | Physical operations must have a common calibration. Simultaneous transformation of dynamics and instruments leaves the alternatives equivalent. |
| Can collective operations detect an interaction? | [Probe](Probe.md) gives an independent eight-setting cancellation for every common free evolution and error estimates for a specified alternative. | The alternative couples a single trigger to many targets. The advantage can disappear with bounded total trigger strength. |
| Can the free midpoint keep time? | [Time](Time.md) gives a boundary count at scale 1/q, loss of that resolution at the midpoint and a recurrence of the entire unmodified wedge under earlier comparison assumptions. One launched spin oscillates exactly. | Counting completed cycles needs a record. The physical identification of layer time remains open. |

## Two different cancellations

The relabelling experiment in Handed keeps only a signed site count unless additional route data are provided. Its four-step failure is exact for a constructed exchangeable distribution. The two-spin experiment in Dressing keeps a common fluctuation across two launches. For a phase of a quarter turn and random common sign, each single mean vanishes. The exact matched product is $i/8$. Independent random signs give zero. [A seeded simulation](samples.txt) draws **1,048,576 pairs per condition** from finite model probabilities. It demonstrates sampling noise and the cost of the comparison. It is synthetic.

**What this changes for the wider programme.** The model has enough structure to ask a precise selection question even with a fixed spectrum. Calibration, retention and the ability to act on a common sample enter the observable predictions. The derivation still begins with a finite transfer and a choice of allowed operations. No universal dynamics, physical correspondence, particle content or conscious experience follows from these calculations. An internal account of how the observer keeps the matching relation through its own interactions remains open.

## Reproduce

| Check | Source | Output |
| --- | --- | --- |
| Orientation, ordered histories and integer sign certificate | [local.py](local.py) | [log](local.txt) |
| Opposite sign, graph and trace-root calculation | [handed.py](handed.py) | [log](handed.txt) |
| Pair phase and unknown propagation | [dress.py](dress.py) | [log](dress.txt) |
| Single-trial score distributions and samples | [samples.py](samples.py) | [log](samples.txt) |
| Collective interaction | [probe.py](probe.py) | [log](probe.txt) |
| Boundary and midpoint times | [timecheck.py](timecheck.py) | [log](timecheck.txt) |
| Fifteen supporting identities | [Mark.lean](Mark.lean) | [compiler output](Mark-log.txt) |

With Python assertions enabled, use the full repository checkout or extract the review archive. Keep [R570 hand.py](../../relay-2027-01-02/Draft-R570/hand.py) in the corresponding R570 folder. Python tests require NumPy and SciPy. To include Lean, run from the matching Mathlib project and pass the verifier's absolute path.

~~~text
python -B verify.py
lake env python -B /path/to/Draft-R571/verify.py --strict --lean
~~~

[Manifest](SHA256SUMS.txt). Strict mode compares floating output too. The checked setup uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The [PDF source](paper/paper.py) uses ReportLab 4.4.9, Cambria and Calibri. Run in a separate empty directory to regenerate the paper. The PDF is hashed, and rendering is separate from scientific verification.

**Proof boundary.** Lean checks the adjugate and graph trace steps, a complementary count identity, finite weighted sums and cancellation, a bounded-score inequality, conjugacy of a product, scalar echo and quadrature identities, launch ratio and matched products. The exterior and Pfaffian constructions, finite arithmetic certificates, sample-cost estimates, hypotheses of the earlier papers and asymptotic analysis are outside that formalization. Independent physical data and external review are absent.
