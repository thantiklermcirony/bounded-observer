# What the reader can actually distinguish

## Replace the short score with a direct measurement

The original rule accepts when the mean six-step agreement is above .9, mean squared trace for a single return below .2 and mean squared trace for a doubled return below .25. A separate column mixes four distinct door labels. Those tests omit returns with a repeated label and say little about long walks.

For instance set $U_i=Z^{a_i}$, where $Z$ is diagonal with every $`q`$th root once and $a=(0,1,2,4,7)$. At 11 records all those short scores are ideal. But $U_1U_0^\dagger=U_2U_1^\dagger$. The number of distinct words visible at radius $R$ is $\min(q,14R+1)$ for this family. The full four-coordinate count grows as $R^4$ before wrapping. The [written stability analysis](geometry/Witness.md) also finds a strict local minimum modulo the continuous symmetries of the old action at 11 records, with [interval checks](geometry/witness.txt). The construction is a counterexample to the sufficiency of the score. It makes no statement about how often simulations visit it.

Use the following sequence on a trajectory.

1. Fix a starting state, a coherent reference and an error tolerance. Specify whether the reader can access complex amplitudes or just density matrices.
2. Compare paths leading to the same tally, including phase relative to the same reference. A sign may carry order without increasing rank. The [memory argument](tally/README.md) gives a different conclusion when a genuinely independent vector is carried and different tallies occupy a direct sum.
3. Measure the full Gram matrix using one representative per distinct tally and check sensitivity to representative choice. For unitary words $W_a$, the normalized overlap is $\mathrm{tr}(W_a^\dagger W_b)/q$. It tests a reader with coherent operator access, for instance on a maximally entangled input with an untouched reference. Conjugation on matrices instead gives the squared modulus. The two readers differ physically.
4. Report smallest eigenvalues, rank above the declared noise floor, and participation $`(\mathrm{tr}\,G)^2/\mathrm{tr}(G^2)`$. A participation value is a continuous measure of redundancy. It does not count spatial dimensions. Record the smallest singular values of the dynamics independently.
5. Increase both radius and record count. Use the [paired finite test](Finite.md) before interpreting any fitted dimension. Five doors already supply a four-coordinate tally space.

## Replay of the older eight-record model

[resample.py](resample.py) uses the original update equations, seeds 714 and 715, two starts, $q=8$, $\beta=24$ and $\mu=.05$. It stops at 65 proposals and records 23 through 65. The [old reference](reference/far_spin.txt) used wall time. These are separate runs. The [full transcript](resample.txt) also gives the means after adaptation, proposals 40 through 65. The rows are correlated samples.

At one return, the idle and 20 directed returns give a 21 by 21 Gram matrix. The defect is the largest operator norm of $U_iU_j^\dagger U_k-U_kU_j^\dagger U_i$ over the ten ordered triples $`i<j<k`$.

| Start | Accepted | Mean participation | Conjugation participation | Mean defect | Smallest sampled absolute eigenvalue of $Q$ |
|---|---:|---:|---:|---:|---:|
| Spread | 57/65 | 6.269 | 13.862 | 0.588 | 0.581 |
| Together | 51/65 | 6.067 | 13.154 | 0.578 | 0.487 |

The measured matrices were nonsingular at these samples. The [ten-record singular example](Spectrum.md) is an adversarial construction, separate from these runs. The newer whole-stack model uses a different cost.

## Provenance and checks

The earlier local frozen list contained 14 files. All 14 matched the supplied SHA-256 list, including the version-two manuscript with digest 7abdbd1f9c1067cb30037853f8b8d306125195d09cc1ee18bc11957d40cd1047. The separate corrections file had eight entries. The eighth retracts the requirement of long elementary steps for the small examples. The [claims review](audit-claims/README.md) records remaining assumptions and an independent test of the continuum coefficient. The private manuscript, withheld experiments and correspondence are excluded.

The reference directory contains the relevant source scripts and three original transcripts. The [timed stack report](reference/stack_holds_it.txt) is preserved for comparison. Its rounded means do not resolve the predicted Gamma law or the ratio of deficits. The new checks reran the original deterministic stack script. No timed free-link run is treated as an exact replay. The source model, new proofs, numerical evidence and conjectured link to spacetime have different evidentiary status.

## Replay locally

Use Python 3.11. The exact checks use the standard library. Numerical checks here used NumPy 2.3.3 and SciPy 1.16.2 with single-threaded BLAS. From the extracted review directory run

~~~text
python -B verify.py --exact
python -B verify.py
~~~

The default includes the stack reference checks and the two fixed-budget chains. Use --strict to require every floating transcript to match exactly. Minor differences across math libraries or platforms are possible. Do not use optimized Python since the checks use assertions.

For Lean use the project environment with Lean 4.37.0-rc2 and Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. From that Lake directory, give the absolute path to the review script.

~~~text
lake env python -B /path/to/Draft-R560/verify.py --exact --lean
~~~

The three sources expose 20 checked declarations in their axiom logs. [Five](Five-log.txt) covers seven scalar lemmas, [ReturnGrid](ReturnGrid-log.txt) covers four integer statements, and [TallyCost](tally/TallyCost-log.txt) covers nine memory and phase statements. The equilibrium limit, decoder theorem, Fourier analysis, cost inequalities for finite sets, matrix reductions and Hessian estimates remain written arguments or computer-assisted arithmetic. There is no full formal proof of this paper or of the programme.
