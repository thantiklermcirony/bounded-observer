# What a finite quantum source must supply through one contact

**Daniel John Murray · Bounded Observer R454 · 30 December 2026 · Local draft for review**

[Plain-language summary](../Where-we-stand-R454.md) · [Theorem and assumptions](Main.md) · [R453](../Draft-R453/README.md) · [Verification](../R454-replay.txt)

| Question | Written argument | Calculation | Transcript |
|---|---|---|---|
| What part of a laboratory's speed matters? | [The contact and the reference](Speed.md) | [Port matrices](port.py) | [Output](port.txt) |
| Can signals all travel down one line? | [Returns and collisions](Line.md) | [Spin trajectories](line.py) | [Output](line.txt) |
| What is accessible from the final records? | [Memory and reporting costs](Read.md) | [Age windows](read.py) | [Output](read.txt) |
| How much motion is needed at the source itself? | [Local binary test](Contact.md) | [Offset scan](contact.py) | [Output](contact.txt) |
| Can the source use only its neighbours? | [A construction and a limitation](SiteSource.md) | [Restricted and full spaces](source.py) | [Output](source.txt) |
| Is that limitation universal? | [Equal and unequal digits](Digits.md) | [Integer counts and matrix checks](digits.py) | [Output](digits.txt) |
| What was known? | [Primary references and scope](Context.md) | [R453 context](../Draft-R453/Context.md) | [R452 context](../Draft-R452/Context.md) |

[Local.lean](Local.lean) and its [twelve reports](Local-log.txt) check the shift of the cost set, scan inequalities, midpoint interpolation, a commutator implication, a bond estimate, two averaging steps and digit identities. The operator analysis, asymptotic theorem, record measurements and spin implementations are written arguments. The scripts use synthetic finite models. They do not establish the general theorem by enumeration or test a physical reservoir.

## Replay

Keep all three study directories with the sibling summaries and receipts. In this directory use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, and optionally a prepared Lean and Mathlib environment specified by [R452](../Draft-R452/README.md).

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

The [verifier](verify.py) checks local links, the [file manifest](SHA256SUMS.txt), selected declaration reports and the requested replays. It compares printed precision, which may differ across numerical libraries. Run the other two verifiers in their own directories to check the earlier studies. The public release through R451 remains the starting point for this set of drafts.
