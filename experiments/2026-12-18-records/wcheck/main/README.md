# From the list to the determinant

## What is measured

A position supplies an exact setting label and a count of zeroes out of 10,000 measurements. Call the fraction of ones at that position $y$. The integer label $s=5i+k$ indexes reading $i=0,\ldots,3$ and preparation $k=0,\ldots,4$. A table $T$ puts the mean response for each setting in its cell. Append a row of ones and take the determinant $W(T)$. Equivalently, subtract the last column from each of the first four and take the resulting upper left four-by-four determinant. Replacing $T$ by $1-T$ preserves $W$ because four row signs change. Tables and errors in this release use $10^5 W$ except when explicitly stated.

For March qubit 81 there are 22 stored jobs, each with 200 positions and ten occurrences of each target. The default calculation wraps the last position to the first within each job. An offset of +1 means the preceding listed setting and −1 means the next setting. Cyclic indexing is a hypothesis about adjacency. [Boundary checks](variants.csv) also exclude potentially ambiguous positions. There is no wrap between jobs.

## Reweighting at fixed target

Use the ideal one probability $p_u$ of predecessor label $u$. Let $f_s$ be the fraction of occurrences of target $s$ with $p_u>1/2$. Let $H_s,L_s$ be the two conditional mean responses. The raw and balanced tables differ by an exactly observable term.

$$
T_s=f_s H_s+(1-f_s)L_s,\qquad
B_s=(H_s+L_s)/2,\qquad
T_s-B_s=(f_s-1/2)(H_s-L_s).
$$

For March 81 the high share varies from .423 to .550. The high minus low gap is positive for all 20 settings and averages .02531. Subtracting the common mean gap times each cell's own imbalance already takes the witness from −18.19 to −4.97. The cell-specific calculation gives −5.07. Balancing the next position gives −17.94. [Each cell's contribution](target_breakdown.csv) integrates the gradient from $T$ to $B$ along the straight line between them. The determinant has degree at most four, so the derivative along the line has degree at most three. The two-point Gauss rule integrates it exactly up to floating-point error. Contributions sum to the signed change. They depend on the integration path.

The 20 ideal probabilities take six distinct values. Matching their frequencies gives −4.01. This weights each level by its multiplicity among the 20 labels, rather than assigning equal weight to the six levels. Matching exact labels weights each label by 1/20 and gives −5.31. A missing stratum yields a blank estimate. Only 80,104 of 100,000 bootstrap draws support all 400 ordered label pairs. That interval is conditional on support. The [bin check](../crosscheck/README.md) shows how residual differences inside the high and low groups can affect the signs of the two half-sample estimates.

## A scale-free check from the schedule

Use the ideal probabilities in [common.py](common.py), also recomputed from Bloch rotations in [inspect81.py](../crosscheck/inspect81.py). In reading-by-preparation order, with $q=(2-\sqrt{2})/4$, they form

```math
P=\begin{pmatrix}
1/4 & 1/2 & 1 & 3/4 & q \\
1/2 & 1/4 & 3/4 & 1 & q \\
1 & 3/4 & 1/4 & 1/2 & 1-q \\
3/4 & 1 & 1/2 & 1/4 & 1-q
\end{pmatrix}.
```

Its augmented determinant vanishes. For the unscaled determinant, the cofactors of the first four rows are $C/16$, where $C_{ik}=(-1)^{i+k}$ for $k<4$ and $C_{i4}=0$. The [decimal verifier](../design/verify_design.py) checks all 20 derivatives by determinant expansion. Write $m_{js}$ for the mean predecessor ideal probability at setting $s$ in job $j$. The average ideal probability of a uniformly selected label is .6. Define

$$
S_j=\sum_s C_s(m_{js}-.6).
$$

The centring term cancels because the weights sum to zero. This score needs the labels and ideal circuit geometry only. For a response table $T_{js}=a+b p_s+d(m_{js}-.6)$, subtract the offset using the row of ones. Expanding the determinant in $d$ gives the first-order term $b^3 d S_j/16$ in unscaled units. The approximation is exact when the table of deviations has rank at most one, because every term selecting two or more deviation rows then vanishes. The [proposed schedules](../design/README.md) exploit that property.

The [22 original jobs](geometry_jobs.csv) yield Pearson correlation .9484 with the unadjusted witness, compared with .0352 for the following position. Score and witness have the same sign in 19 jobs. Removing one job leaves correlations from .925 to .959. Scores are rounded to 12 decimals before computing ranks so numerical round-off does not split algebraic ties. In the [full comparison](geometry_scan.csv), 81 is the strongest absolute correlation among the 41 cases. This is a selected retrospective result.

The [permutation checks](score_tests.csv) use absolute centred covariance within the whole series, each half, or each adjacent pair of stored jobs. The first two use 999,999 random permutations and the plus-one convention. The paired check enumerates all 2,048 sign assignments, of which two are as extreme as observed. In each of the 11 adjacent pairs the larger score accompanies the larger witness. Exchangeability within each block is required. These diagnostics do not adjust for model exploration or establish hardware chronology.

## Output guide

| Script | Saved tables | Scope |
|---|---|---|
| [balance.py](balance.py) | [all cases](all_qubits.csv), [cell contributions](target_breakdown.csv), [variants](variants.csv), [offsets](placebos.csv) | Pooled determinants, alternative histories, boundaries and timing controls |
| [geometry.py](geometry.py) | [jobs](geometry_jobs.csv), [cases](geometry_scan.csv), [offsets](geometry_offsets.csv), [fitted scale by split](geometry_split.csv) | Schedule-only scores and separate checks of a three-parameter detector model |
| [statistics81.py](statistics81.py) | [paired resamples](paired_resamples.csv), [permutations](score_tests.csv) | Whole jobs resampled together across methods and reference tests for the fixed score |

The continuous adjustment in [all_qubits.csv](all_qubits.csv) estimates a separate slope for each current setting, leaving the job being adjusted out of the fit. It gives −3.35 for March 81. The [forecast study](../transfer/README.md) uses a different model and scores raw held-out job witnesses. A pooled adjusted determinant, an average of per-job determinants and an out-of-sample forecast error are different quantities. For offline replay use the [parent runner](../README.md).
