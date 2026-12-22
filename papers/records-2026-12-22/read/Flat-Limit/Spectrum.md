[All studies](../../ORDER.md) · [Original source](../../collection/Flat-Limit/Spectrum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A distance-only model can fail on both sides of the curvature debate

[Guide](README.md) · [Model and data](Correction.md) · [Independent inertias](../../collection/Flat-Limit/inertia.txt) · [Five-point proof](Five.md)

## A scale-free test

Suppose positive probabilities are decoded by
$$\log P_{ij}=b_j-z_i-\gamma d_{ij},\qquad \gamma>0.$$
Give the decoder arbitrary destination terms and row normalizers. The matrix $J=I-\mathbf1\mathbf1^T/n$ erases both terms. If $d$ is a distance of negative type, then for every zero-sum contrast $c$,
$$c^T(\log P)c=-\gamma c^T d c\ \ge0.$$
The logarithm is entrywise. Ordinary Euclidean distance, squared Euclidean distance, tree path distance and ordinary **real hyperbolic geodesic distance** satisfy this requirement in every dimension. For the last case see [Lyons](https://arxiv.org/abs/1408.2600) and the [Crofton representation](https://arxiv.org/abs/1302.5790). In a cut representation the contribution of one cut to the distance quadratic form is minus twice the squared signed weight on one side. The same proof applies to positive sums of those distances. Squared hyperbolic distances are outside this claim.

The [first calculation](../../collection/Flat-Limit/spectrum.py) diagonalizes the centred normalized log-distance matrix. The [second](../../collection/Flat-Limit/inertia.py) directly evaluates $C=J(\log T)J$ on the entire reconstructed target, then independently checks its negative count by symmetric indefinite factorization in the difference basis $e_i-e_n$. Both use the same reconstructed data. This is numerical corroboration, not an interval proof on the original measurements.

| Table | Positive / zero / negative eigenvalues of C | Most negative | Smallest magnitude excluding centring zero | Minimum relative Frobenius discrepancy to PSD |
|---|---:|---:|---:|---:|
| Olsson | 377 / 1 / **4** | −0.590 | 0.00265 | 0.0849% |
| Moignard2015 | 2,994 / 1 / **939** | −17.155 | 0.0000336 | 0.3919% |
| Paul | 2,530 / 1 / **199** | −1.517 | 0.00117 | 0.0800% |

The counts are for the chosen numerical graphs. Small eigenvalues can change sign under preprocessing changes. A single robust negative direction is enough to disprove an exact fit. For integer contrasts rounded from the most negative direction, re-centred exactly and divided by their absolute sum, we also checked $-c^T(\log T)c>0$. Its size lower-bounds the largest absolute log-entry error because $\sum |c_ic_j|=1$. The respective bounds were 0.00736, 0.02443 and 0.00373. The numbers of negative eigenvalues are appreciable while their relative energy is small. A good approximation can still be scientifically useful.

## Exactly what more a dot-product model needs

Use logits $L_{ij}=b_j+u_i\cdot u_j-v_i\cdot v_j$ followed by row softmax. For a symmetric strictly positive row-stochastic target the **minimum number of subtractive coordinates**, with no restriction on positive coordinates, is precisely the negative count of $C$. The minimum positive count is likewise its positive inertia. Double centring gives
$$C=(JU)(JU)^T-(JV)(JV)^T.$$
On the kernel of $(JV)^T$ the right side is nonnegative. The negative eigenspace thus has dimension at most the column count of $V$. Reverse signs for the other bound. Conversely factor the positive and negative parts of $C$ by spectral decomposition and take $b_j$ equal to the row mean of $`(\log T)_{j\cdot}`$ minus half the grand mean. The remaining discrepancy is a row constant which softmax removes. This attains both counts.

The full signed factorization reproduces each log table within $10^{-8}$. It uses nearly as many directions as cells, so it gives a reference and exact lower bound for this tied-factor family. It is no replacement for a small visualization. An ordinary untied encoder and decoder can absorb the signs in separate weights. This inertia is unrelated to the number of dimensions of physical time.

## Why a random local test missed it

Define the intrinsic distance
$$D_{ij}=-\tfrac12\log\frac{T_{ij}}{\sqrt{T_{ii}T_{jj}}}.$$
It is a [logarithmic forest distance](https://arxiv.org/abs/0810.2717) up to normalization. To verify the triangle inequality, deleting vertex $k$ and inverting the remaining principal block of $I+L$ gives entries $T_{ij}-T_{ik}T_{kj}/T_{kk}\ge0$ by the Schur complement and inverse positivity. Then take logarithms. Strict positive definiteness gives strict separation. The same formula has a return interpretation. In a graph walk stopped at unit rate, $T_{ij}/T_{jj}$ is the chance of reaching $j$ from $i$ before stopping, by conditioning on the first hit. Thus $e^{-4D_{ij}}$ is the product of the two directed chances. A destination weight proportional to $\sqrt{T_{jj}}$ recovers $T$ exactly from logits $-2D_{ij}$.

For each dataset, [10,000 uniformly sampled quadruples](../../collection/Flat-Limit/cell_maps.txt) found no violation above tolerance in the original Euclidean features or in $D$. The saved hyperbolic coordinates gave 2,876, 3,035 and 3,104 nonflat quadruples respectively. The output map has its own geometry. A systematic [search using eigenvectors](../../collection/Flat-Limit/spectrum.txt) then found an Olsson quartet, rows 59, 162, 193 and 248 using zero-based indexing, for which the intrinsic distances require at least **4.127%** error on a flat map. Other witnesses retained five and eight rows. The search is greedy and makes no minimality claim. Passing a sample of local checks is weaker than satisfying the matrix condition on the full set.

The return interpretation also connects this calculation with the earlier [determinant study](../Rescue-Window/Exchange/Return.md). The inverse entries are cofactors divided by a common determinant. Return normalization cancels the common factor and hides the return weights. With symmetry and conserved row sums, balancing recovers those weights from the exact comparisons. A fitted map can still have residual error. No universal geometry of living cells follows.
