# Replaying R154

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Pair-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Pair.lean](Pair.lean) contains 26 statements. The largest single scalar result, **Pair.twoBodies**, proves three squared laws for every nonnegative argument. Its hypotheses give the threshold rays, a supporting slope from the exchange, a lower envelope, uniqueness of the split at zero, and crossed comparisons with a fixed share. **Pair.cone** derives the parallelogram identity on an arbitrary real module from the norm properties and an algebraic inequality on rescaled thresholds. **Pair.polarAdd** proves additivity of the polar form. Two finite inequalities address energy error and momentum splitting. The final four statements verify the transverse Gram determinant, the missing entry formula assuming a plane representation and the corresponding numerical implication.

Read the hypotheses before using those implications. The route from physical redistribution to support, continuation, the derivation of the norm properties, equivalence of the unscaled and scaled tests on the nondegenerate configurations, handling flat faces, continuity for real linearity, vector reduction for the two bodies, positive branches, the converse and clock interpretation are written mathematics. No numerical program or Lean statement validates the physical selection rules.

* [Main script](check.py) and [output](check.txt) test an angular failure, a tilted cone, finite sensitivity and the hidden particle model. The arithmetic includes floating point approximations.
* [Contact script](contact.py) and [output](contact.txt) check a different branch, a positive one-step budget, closed cycles and model-specific transition probabilities.
* [Evidence calculation](evidence.py) and [output](evidence.txt) use published apparatus scales in a hypothetical response model. These are no observations of a threshold shift.
* [Six beams](Six.md) uses [fourteen inputs](fourteen.csv). The [calculator](six.py) tests 720 permutations, interval bounds and potentially incompatible readings. [Results](six.txt)
* The [interactive page](index.html) uses two head-on inputs (1,0) and (−2,0) or the angled pair (1,1) and (−2,0), rescaled to threshold at rest mass one. The second panel uses total rest mass two and velocities as in [the split example](Split.md). The replay checks all four modes over 41 settings and two pair models over 61 settings plus 21 withheld comparisons at each width.
