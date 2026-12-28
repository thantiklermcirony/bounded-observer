# Can two published numbers come from the same records?

**R326 · Daniel John Murray · Derivation and exploratory audit**

[Summary](README.md) · [Calculation](audit.py) · [All residuals](audit.txt) · [Credits and analysis order](Sources.md)

## A prediction that can fail even if the physics is perfect

A single qubit can be measured by four tetrahedral effects $P_i/2$. The projectors have overlaps $(1+2\delta_{ij})/3$. Under the usual ideal linear inversion a record carries the matrix $A_i=3P_i-I$. Its trace is one. Its overlap with another such matrix is $6\delta_{ij}-1$. On a subsystem of $k$ qubits, tensor these matrices. Tracing out other qubits simply drops their factors. Every record has squared Hilbert–Schmidt norm $D=5^k$.

Let $L$ be purity computed by squaring the average of $n$ such records and taking the trace. Let $U$ average the overlaps of all ordered pairs of distinct shots. For any list, regardless of its source, splitting off the diagonal gives

$$
n^2 L = n D + n(n-1)U.
$$

The sampling distribution matters for unbiasedness. The displayed equality uses no independence. If equal blocks of $b$ shots are used and only pairs from different blocks enter $U_b$, then the exact replacement is

$$
nL-(n-b)U_b=b W,
$$

where $W$ averages the within-block plug-in purities. Now the right hand side can depend on ordering. With records 0,0,1,1 and blocks of two, the values of $L,U,U_b$ are 2,1,−1. Reorder them as 0,1,0,1 and they become 2,1,2. This simple distinction motivates checking the sampling assumptions before giving any physical interpretation. The [experiment paper](https://doi.org/10.1103/PRXQuantum.3.040310) already discusses batching.

## Arithmetic of a shared sample

Let $M$ count equally weighted ordered pairs closed under exchange, and $W_A=M z_A$ be the total overlap on sites $A$ for reported purity $z_A$. For a plug-in use $M=n^2$. For cross-block pairs use $M=n(n-b)$. Replacing any factor 5 by −1 changes a product by a multiple of six. Reversed unequal shot pairs contribute twice. Equal shots have overlap $D$. Consequently

$$
(W_A-M5^{|A|})/12\in\mathbb Z.
$$

There is more information when sites are combined. Let $C_A$ count pairs that match at all sites of $A$. Expanding the product of one plus each local overlap gives

$$
6^{|A|}C_A=\sum_{B\subseteq A}W_B,\qquad W_\emptyset=M.
$$

Every $C_A$ is even if diagonal pairs are absent or present in even number. For our schedules this is automatic. Thus $W_{ij}+W_i+W_j+M$ is divisible by 72. For five sites the three-, four- and five-site match terms in the reverse expansion are each divisible by 432. We obtain a test using only the small subsystems and the whole.

```math
W_{01234}\equiv -M+\sum_i(W_i+M)-\sum_{i<j}(W_{ij}+W_i+W_j+M)\pmod{432}.
```

Relabelling all sites together cannot change this test. A pass is necessary and can happen by coincidence. These are **nested** arithmetic constraints. Treating all cells as independent trials would be invalid.

## Comparison with the published tables

Use the [Figure 4 data](https://zenodo.org/records/7054827). In Fig4ab take only the two individual SIC-shadow purity columns, quadratic and linear inversion. In Fig4c take the first two groups of 15 subsystem values in header order, applying $2^{-S}$ to the reported entropies. Ignore means, deviations, projected estimates and all other columns. Treat the 25 shot labels $s$ as candidate sample sizes. Assume rounding to nine decimal places with trailing zeros suppressed. That convention and the correspondence between tables are hypotheses.

[A reproducible script](audit.py) encloses each reported value with half a unit in its ninth decimal place. Entropy endpoints are inverted with 64 significant digits and widened by $10^{-45}$. A grid hit requires the interval for the previous quotient to contain an integer. The script checks uniqueness for every candidate tested. Thus the recovered numerator is exact **conditional on that candidate and reporting convention**.

| Test | Compatible | What was tested |
|---|---:|---|
| Initial shared-shot identity | 0 / 400 | $n=s$ and all distinct individual pairs |
| Quadratic grid with $n=s,b=1$ | 2 / 400 | Single entries only |
| Quadratic grid with $n=s,b=100$ | 400 / 400 | Single entries only |
| Linear grid with $n=s$ | 60 / 400 | Single entries only |
| Linear grid with $n=s+100$ | 343 / 400 | Includes all 25 whole-system entries |
| Local pair congruences | 500 / 500 | Ten pairs per row for both estimators, with selected schedules |
| Whole versus parts | 1 / 46 | 1 of 25 quadratic rows, 0 of 21 eligible linear rows |

The search used offsets −200 through 300 in steps of 100, and block sizes 1, 2, 4, 5, 10, 20, 25, 50, 100, skipping candidates with no cross-block pairs. We used the two linear offsets 0 and 100 for local comparisons. All 15 marginals fit together at zero offset for labels 300, 1100, 1500 and 5500, and at 100 for the remaining 21 rows. The four zero-offset rows have incompatible whole entries at that offset so are excluded from the 46. Only the quadratic row labelled 8700 passes the final test.

The second and third tests were exploratory. The authors need not have used the same pairs to prepare different panels. Separate runs, windows, weights, transforms or reporting precision could change the outcome. We cannot infer unique batch sizes, actual sample counts or a mistake in the paper. The experiment does not test a new fundamental law here.

## What would settle it

On a fresh run, preserve shot identifiers, subsystem mapping, block assignments, weights and unrounded sums. Commit to the same subset for both readouts before computing either. Publish the diagonal contribution and within-block sums. Then both identities and every congruence must hold exactly under the stated estimator. Failure would isolate an inconsistency in those assumptions or the implementation.

[records.py](records.py) accumulates a histogram and applies $6I-J$ on each axis, where $J$ is all ones. Taking its dot product with the original histogram gives the exact ordered sum. With integer arithmetic this takes $O(nk+k4^k)$ elementary operations and $O(4^k)$ auxiliary entries for one total. The script verifies 180 synthetic cases by direct enumeration. Exponential dependence on subsystem size remains. The [Lean file](Reference.lean) checks seven algebraic steps. The analysis of the tables runs in Python.
