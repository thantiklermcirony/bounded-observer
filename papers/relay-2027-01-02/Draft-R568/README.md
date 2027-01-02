# What else can the observer access?

**Bounded Observer R568 · Local mathematical addendum · 2 January 2027**  
[Overview](../Where-we-stand-R568.md) · [The argument](Reference.md) · [R567 paper](../Draft-R567/paper/Order.pdf) · [Earlier guide](../Draft-R567/README.md) · [Replay](../R568-replay.txt)

R567 asked whether a single record can accurately carry two fluctuations. R568 holds the original system fixed and changes the observer's access to a second one. All moments on the original system stay the same. The answer can still change.

| Information held by the observer | Result |
| --- | --- |
| System only | The tracial optimum of [R567](../Draft-R567/Records.md) |
| Known matched reference available | Both marginal answers exact on that preparation |
| One of two specifically chosen preparations with no label | Vanishing error once again equivalent to vanishing collision in the stated family |
| Uniformly hidden shift and phase | Exactly the original tracial optimum for worst-case or averaged squared error |
| Mixture with uncorrelated fraction $\lambda$ | Leading optimum multiplied by $\sqrt\lambda$ under the stated growth conditions |

Read [Reference §1](Reference.md) before interpreting joint accuracy as physical commutation. A previous action on the original system can expose the discrepancy. The reference and preparation rules are inputs.

## Replay

Use Python with assertions enabled and NumPy. The last command runs from the matching Mathlib working directory.

~~~text
python -B verify.py --strict
lake env python -B /absolute/path/to/Draft-R568/verify.py --strict --lean
~~~

[Python check](matched.py) · [Output](matched.txt) · [Lean source](Matched.lean) · [Axiom transcript](Matched-log.txt) · [Verifier](verify.py) · [Hashes](SHA256SUMS.txt)

The supplied replay used Python 3.11.9, NumPy 2.3.3, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The nine Lean results are the transpose, commuting-pointer and mismatch identities and scalar inequalities used in the proof. They leave the Hilbert-space estimates and optimization on paper. The archive also contains the preceding R560–R567 review material unchanged.
