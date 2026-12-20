# Sharp stability on twelve input tables

Run [stability.py](stability.py) with [the certificates](stability.json) beside it. Verification uses
only standard Python and integer arithmetic. The script checks both designs.

The inputs are zero, the ten symmetric coordinate matrices (both mirrored
entries equal one for an off-diagonal pair), and the identity. Write
$Y(X)=G(X)-G(0)$ in the transformed coordinates. Assume exact symmetry.
For each eligible pair $A,B$ and row selection $J$, each component of
$`\sum_{i\in J}(Y(A)-Y(B))_{i,*}`$ must have magnitude at most
$\varepsilon$. Eligibility means the corresponding input row sums agree.
The eight selections are the four singletons and the four edges of the
cycle 0–1–2–3–0. For the smaller design, group eligible interfaces by state
pair and spatial part of the summed physical normal (rows of `N` in the
script). Discard both speeds when the group admits two. This removes 16
interfaces.

| Interfaces | Scalar tests | Leakage | Unit-entry diameter | Pinned error | Best scalar error |
|---|---|---|---|---|---|
| 124 | 496 | 4 | 16 | 10 | 8 |
| 108 | 432 | 5 | 18 | 10 | 9 |

All constants multiply $\varepsilon$ and are sharp for these inequalities.
The error is the largest absolute entry of $Y(X)-\kappa X$ over all
inputs. At zero input entries the output contributes leakage independently
of $\kappa$. At unit entries choose the midpoint of the largest and
smallest output values. This gives half their diameter, the least possible
maximum error there. The pinned version instead sets $`\kappa=Y(E_{02})_{02}`$,
where $E_{02}$ denotes the symmetric pair. Neither bound converts raw
physical measurement error into transformed residuals or controls untested
states.

## Certificate

SciPy 1.17.0 `linprog` with HiGHS located candidate witnesses by maximizing
each leakage or pairwise difference under the tests at unit tolerance, with
the reference entry fixed to zero. The verifier checks the identities
without fixing the reference. For each of 96 zero entries and 91 pairs of
unit entries, the data give alternating scalar test indices and signed
integer weights. Their sum of weighted tests must equal twice the target
functional exactly. The sum of absolute weights proves the bound by the
triangle inequality. Seven additional combinations tighten the larger
design. Finally the verifier checks three integer output tables per design
against every allowed test. These attain the stated leakage, pinned error
and diameter separately. No solver result is trusted for verification.
