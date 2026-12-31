# R469 · Can unseen arrivals change the answer?

**Daniel John Murray · The Bounded Observer · 31 December 2026 · Local research draft**

[Plain language](../Where-we-stand-R469.md) · [Main theorem](Main.md) · [125-label test](Device.md) · [Background](Context.md)

![The proposed 125-label test](Arrivals.svg)

## Read in three passes

1. **What does an observer need?** Start with [the proposed decision rule](Device.md). Then compare [what each apparatus returns](Interface.md) with [R468's interactive model](../Draft-R468/Records.html). The finite test assumes a trusted cap and a common coherent reference.
2. **Why is there a threshold?** Read [the statement](Main.md), [the kernel calculation](Averages.md), [the constructive search](Readout.md), [the constant endpoint](Endpoint.md) and [the changing background](Bubble.md).
3. **Where does a simple extrapolation fail?** [Two changes](Two.md) can cost less than twice as much as one. The exact minimum is open.

## Reproduce

Keep study directories together. Use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and the prepared Lean project in [R452](../Draft-R452/README.md). The verifier uses one thread for numerical libraries and compares saved transcripts. The 128-cube example uses signed 64-bit arrays and needs several hundred MB of free memory.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Lean](Landing.lean) · [Axiom reports](Landing-log.txt)

| Check | Script | Results |
|---|---|---|
| Independent heat splits and harmonic eigenvalues | [green.py](green.py) | [log](green.txt) |
| Endpoint margins and finite tail | [margin.py](margin.py) | [log](margin.txt) |
| Single change, first variation and stereographic moments | [bubble.py](bubble.py) | [log](bubble.txt) |
| Paired changes, exact rational bounds and quadrature | [cluster.py](cluster.py) | [log](cluster.txt) |
| Matching prescribed jets while tuning cubic cost | [word.py](word.py) | [log](word.txt) |
| Decision table, uniform errors and infinite tail | [template.py](template.py) | [log](template.txt) |
| Fixed-point Fourier validation of the example | [example.py](example.py) | [log](example.txt) |

The 26 Lean statements check algebra used for the price, local correction, spectral gap, projection and moment estimates, endpoint contradiction, signs, averaging margins, separation, the two-scale integral after clearing denominators, and five bounds in the decision rule. In the polynomial check, the vectors encode the coefficients after multiplication by the common denominator. The integrated expression clears the fourth power of the summed rate and uses three times the angular inner product. The file does not formalize analytic convergence, degree theory, harmonic decomposition, the full detector or the correctness of Python. The scripts include exact integer and rational inequalities alongside floating-point illustrations. The calculations are model tests.
