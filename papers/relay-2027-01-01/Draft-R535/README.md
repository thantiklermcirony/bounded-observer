# R535 · What must survive the comparison?

**Daniel John Murray · Bounded Observer · Local research in progress · 1 January 2027**

A copied question can help a reader give the right answer. If the reader can also erase the evidence before the histories are compared, an apparent return to the initial state can be misleading. This edition asks what an observer can still infer from inside the apparatus.

## Read by question

| Question | Result and scope | Checks |
|---|---|---|
| Can the inference be made before any purported undo? | [Three histories](Three.md) derives a sharp overlap bound from positive histories and additional measured relations. [Comparison design](Rotations.md) turns it into an eight-question operation and an alternative signed contrast. | [Join.lean](Join.lean), [numeric and polynomial checks](rotations.txt) |
| What is the smallest fixed pure record that preserves a strict lead? | [Three quantum levels](Qutrit.md) derives a common-density test for any fixed code and gives the sharp minimum for the eight questions. | [Witness.lean](Witness.lean), [integer checks](qutrit.txt), [numerical LP and rotations](ensembles.txt) |
| Is an entire strategy history needed? | [Protected records](Tags.md) gives a sharp dimension under pure protected recording and exact preservation of specified optimal profiles. It distinguishes a sequence of local commitments from one upfront description of all future responses. | [Tag.lean](Tag.lean), [counts and simulations](tags.txt) |
| Can the observer diagnose the undo in the same trial? | [Coherent diagnostic](Observer.md) gives a tight floor on a normally dark outcome. The final section recovers a lower bound on the later forward score from ideal observations. An extra forward with illicit access can defeat the test. | [Witness and finite decision](observer.txt) |
| When does a bright return imply a genuine adjoint? | [Rank and coverage](Dagger.md) needs a bound on accepted dimension or full coverage of the unwanted directions. One missing mode already breaks the numerical separation. | [Exact checks](dagger.txt), [weighted spectrum](spectral.txt) |

The four approaches have different assumptions. Each addresses the same failure of the R534 return test. Their success probabilities must not be compared as though they were measurements of a single procedure. The input to the ideal calculations is a specified finite model. No laboratory data or empirical novelty is asserted here.

## Formal status

Nine Lean statements in Join include the bound on a real history space, the comparison of constants, and the transfer from the One Law for three journeys obeying the stated loop identities and overlap limit. Seven in Tag include the protected-sector estimate and orthogonality and dimension consequences of the two-mode inequalities. Five more in Witness check the finite matrix counts, sums, minor signs, numerical gap and the penalty for combining ordinary labels. The common-density theorem and its dimension argument are proved on paper. The physical circuit reductions, rotation attack, nondegradation argument, optimal tree counts, general parameter formula, spectrum, experimental design and decision guarantees remain mathematical arguments outside this formalization. The checks use ordinary exact arithmetic where stated, and numerical examples elsewhere.

## Reproduce

From a trusted copy of this directory run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The numerical replay uses Python 3.11 and NumPy 2.3.3 and SciPy 1.16.2. The full command additionally uses a built copy of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, and the con-leche and con-ron executables. The verifier rebuilds the solutions with warnings as errors. It compares the solutions against [the statements](Questions.in) separately through each checker. Only the independent question export fills empty proof positions. A changed conclusion with 280 in place of 281 in Join.separation must be rejected. Two software checks do not constitute independent scientific review.

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt)
