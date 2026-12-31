# The energy behind a directional noise law

**Daniel John Murray · Bounded Observer R455 · 30 December 2026 · Local research for review**

[Start here](../Where-we-stand-R455.md) · [Prior comparison](../Draft-R454/Main.md) · [Verification receipt](../R455-replay.txt)

| Question | Argument | Test | Saved output |
|---|---|---|---|
| Can a passive device sustain the same bias when the energy ordering changes? | [One-setting certificate and control limit](Main.md) | [Passive and inverted sources](passive.py) | [Results](passive.txt) |
| What fails when the stored energy runs out? | [A quantum bank](Bank.md) | [Dense evolution](bank.py) | [Results](bank.txt) |
| Can one device match the asymptotic memory, energy and range bounds? | [Joint stream proof](Stream.md) | [Permutations and grouped counts](blocks.py) | [Results](blocks.txt) |
| Can the source run without external switching? | [One clock and early reads](Clock.md) | [Clock paths](clock.py) | [Results](clock.txt) |
| Which ideas have precedents? | [Primary literature](Context.md) | [R454 context](../Draft-R454/Context.md) | [R453 context](../Draft-R453/Context.md) |

[Fuel.lean](Fuel.lean) and its [fourteen reports](Fuel-log.txt) check selected algebraic implications. They include the binary witness and conservation inequality, level ordering, a finite sum bound, the clipped counter, a variance step, a typical-set mass inequality, uniform repetition and the buffer estimate. The spectral, asymptotic, permutation and operator proofs remain written mathematics. No full formalization or observations of a physical system are claimed.

Keep the four study folders, summaries and receipts together. In this directory use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and optionally the prepared Lean and Mathlib environment specified in [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), local links and declaration reports. The two extra options run the numerical calculations and recompile Lean respectively. The transcripts are checked to printed precision. Numerical libraries can differ in the last digits. Use the earlier verifiers in their own directories.
