# One curve, four ways to supply a phase

**Daniel John Murray · Bounded Observer · R343 · 28 December 2026 · Ongoing research**

[Interactive comparison](index.html) · [Programme overview](Overview.md) · [Check the results](Checks.md) · [Sources and licenses](../Inside-R341/Sources.md)

Imagine receiving a box with a dial, a tray of needles pointing in the dial's direction, or two trays that tell you only the angle between them. The dial can turn a system repeatedly. The needles already point somewhere. Without an outside compass, the second tray has to provide the direction for comparison. **How much physical input does it take to reproduce the same readings?**

| What the observer receives | Exact minimum for the specified task | Evidence |
|---|---:|---|
| Repeated access to an unknown phase operation | 60 uses | [R341](../Inside-R341/Experiment.md) |
| Independent equatorial qubits carrying the angle, with an axis supplied | 1,035 copies | [Proof and certificates](Copies.md) |
| Two independent product banks carrying only a relative angle | 4,138 total, achieved with 2,069 per bank | [Proof and certificates](Relative.md) |
| Two banks with a fixed, possibly correlated preparation, rotated in one pass | 120 total, 60 per bank | [Size, depth and two designs](Depth.md) |

The target is all 122 processed means from [Bao et al.](https://doi.org/10.1038/s41467-024-53140-5), each within three printed uncertainty bars. The numbers count different resources for one binary result under the specified restrictions. They do not estimate how many spins were in the laboratory. A change in preparation can change the answer even with the same symmetry. At the smallest size for the fourth model the minimum input entanglement depth is 60. The distinction only becomes visible when the physical source is specified.

## What a perfect scan would still miss

In the 120-spin model either the input state or the yes measurement must be entangled across the division between the banks. [Two explicit devices](Depth.md) give exactly the same response at **every angle**, while differing on which carries that entanglement. On a separate launch check whether both banks are empty before reading the answer. One predicts a probability above 47.96%, the other zero. Measuring more angles cannot do what this different observation does. This is a model prediction awaiting a test.

A [four-launch test](Locate.md) goes further. It can identify at least one side that must be entangled for any compatible 120-spin device. That requires trusted count tests and substitution of known inputs. The paper gives a prospective error budget.

## How to challenge the result

* [Try just three settings](Three.md). A peak score must exceed 0.2405 to fit these data within tolerance. At most 600 independent copies with an axis or 2,400 total in the two-bank model give less than 0.173. A proposed test would need new trials and independent control of the inputs.
* [Remove one counter position](Counter.md). A 61-position reversible counter can replace the phase average in a 60-use comparison. With 60 positions two histories meet. Four alternative wrap phases must yield a combined contrast of at least 0.26167960 in the stated model. Losing coherence could hide it.
* [Ask for the clock back](Reset.md). The fastest exact coherent return takes 120 ticks and requires 240 independent dimensions for the sixty-call schedule. This return leaves no surviving answer. Preserving earlier answers is a [different requirement](../Inside-R342/Archive.md).
* [Test a geometric inference](Curvature.md). An exact small-sphere calculation reverses a sign seen on larger simulated webs. A constraint on every ring alone cannot justify a universal sign for this curvature statistic.

## What is solid and what remains open

The [independent numerical implementation](Audit.md) uses the same supplied witnesses. The [replay](Checks.md) separates 38 Lean theorems, arithmetic certificates, paper arguments, numerical constructions and display tests. The [earlier study](../Inside-R341/README.md) also includes seven diamond traces. The product-copy calculation agrees with the phase-use minima on all seven. The contrast with the larger scan is a finding about these targets.

The work makes an observer's reference, timing and memory explicit in a finite quantum model. It leaves the source, couplings and available preparations to be explained. The new tests have not been run in a laboratory. The programme still seeks a common account of the physical laws and of the people who can discover them.
