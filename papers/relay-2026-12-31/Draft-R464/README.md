# One cone, two short-wave tests

**The Bounded Observer · R464 · Daniel John Murray · Local review draft, 30 December 2026**

In a specified wave network, six comparisons after erasing a position label are equivalent to a single long-wave geometry for all the included components. They leave one possible matrix of short-wave differences. Its values at two phase settings must be in the signed ratio $-4$ if nonzero. More strongly, one set of component axes must separate every wavelength. Adding one more displacement can preserve the entire long-wave equation while breaking that last prediction.

![Six comparisons and the matrix they cannot see](Waves.svg)

## Read in this order

1. [The overview](../Where-we-stand-R464.md) gives the physical question and the two tests.
2. [The wave family](Finite.md) states what is assumed and proves the correspondence with the earlier continuum sign rule. Follow the distinction between a finite room, a specified continuation and the continuum limit.
3. [The six local comparisons](Erasure.md) find the missing matrix and a sharp error allowance. [Paired work readings](Paired.md) handle an unknown inertia and internal labels without a preassigned ruler.
4. [A binary detector](Return.md) uses the [finite controller](../Draft-R463/README.md) to compare a line with a point. It dispenses with the phase reference used in the separate momentum test. Neither protocol requires recording the elapsed count.
5. [A stronger consequence](Mixing.md) proves separation into independent channels, tests it with two responses and breaks it by changing exactly one assumption about range.
6. [What Lean covers and what is already known](Formal.md) identifies the 20 formal results. The full analytical arguments are for review.

## Reproduce

| Program | Output | Check |
|---|---|---|
| [finite.py](finite.py) | [finite.txt](finite.txt) | Six directions, one control, exchange implementation and scaling of a mode |
| [erasure.py](erasure.py) | [erasure.txt](erasure.txt) | Exact ranks, all 84 six-edge selections, signed response and longer-range failure |
| [paired.py](paired.py) | [paired.txt](paired.txt) | Unknown inertia, anisotropic sources, incomplete inputs and a false positive from histograms |
| [return_test.py](return_test.py) | [return_test.txt](return_test.txt) | Full spatial launches, probability estimates and a missed split at count two |
| [mixing.py](mixing.py) | [mixing.txt](mixing.txt) | Eighth displacement, unchanged acoustic law, incompatible axes and error allowances |

Keep the other studies and adjacent guides together. From this directory use Python 3.11.9, NumPy 2.3.3 and the formal environment in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean](Erasure.lean) · [Reports](Erasure-log.txt)

All numerical examples are synthetic. No hardware data or external review are claimed. Three independent labels, the allowed steps, common wave dynamics, readout access and a continuation to larger systems are inputs. The result concerns a particular mathematical model of waves. A physical origin for the common cone of all matter remains open.
