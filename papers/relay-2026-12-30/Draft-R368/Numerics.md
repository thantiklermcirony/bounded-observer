# Reconstructing a physical model from a single axis

**R368 · Numerical derivation** · [Source](axis.py) · [Reference output](axis.txt) · [Theorem](Detector.pdf)

The test uses two quantum bits, one of which can be operated on. It gives the inference function only a way to request an array of signed probability averages at specified words. It uses no parameter fitting to the true Hamiltonian. We check every returned answer against the simulator only at the end.

### 1. What enters the inversion

The simulator uses the tracial initial state. At each end of a word select the plus outcome, and insert a Pauli immediately after the first and before the last event. Form all sixteen *joint* probabilities. Weight with the two Pauli signs for Z and average. An optional intermediate reading can specify either branch, with no conditioning of the denominator. The two simple instruments have a response on Z alone, with outcome-dependent damping and phase rotation. The two general instruments come from random isometries.

For prefix V and suffix W the signed endpoint average divided by the empty-word result is the inner product of Z with WVZ. With a selected middle outcome M it is the inner product of Z with WMVZ. Here W and V denote superoperators. M need not leave the traceless space invariant. At the endpoint the trace coordinate drops out.

### 2. From an array of real numbers to four rotations

Use 41 prefixes and 41 suffixes, including the empty word. The matrix H of endpoint averages after normalization has numerical rank 15. This code is specifically for that rank. It stops otherwise. Factor H as AB with the nonzero singular values shared equally between the two factors. With an extra letter g the new array is A g B, so left and right inverses recover a matrix for g in those coordinates.

The unknown basis need not be orthogonal. Solve for a positive invariant metric G with $g^T G g=G$ for all four letters. The example tests one-dimensionality of this nullspace and normalizes the Z vector to length one. In coordinates changed by a Cholesky factor, each letter must be orthogonal.

A rank test alone can miss a larger rival. In a separate check, select 15 independent word vectors by pivoted QR. For each selected word compute the Toeplitz residual using forward autocorrelations. Look for an inverse polynomial of length 18, 40, 90 or 160 with absolute residual below $2\cdot10^{-12}$ and coefficient 1-norm below 12. Reconstruct the 15 by 75 array of inner products with the parents and every one-letter extension. Compare with the orthogonal realization. The maximum discrepancy must be below $2\cdot10^{-6}$. This is a numerical diagnostic. The zero residual used in [the Lean statement](Reciprocal.md) is exact.

### 3. Recover times and the generator

Obtain the matched phase pairs by joint complex Schur reduction. The simulation uses the interval routine of [R367](../Draft-R367/timing.py) with phase uncertainty $10^{-8}$ turns, first-wait angular band 40 and ratio range $[0.5,3]$. Require one connected ratio interval and exactly one compatible integer lift pair for each mode across that interval. Least squares on the resulting lifts supplies the ratio. The generator is checked by exponentiating at **both** waits.

An initial test reused R367's numerical requirement that the ratio interval be narrower than $2\cdot10^{-7}$. The fourth example gave a single interval about $2.1142\cdot10^{-7}$ wide. That cutoff was specific to earlier examples. The final code tests uniqueness of each lift throughout the allowed interval and the reproduced waits. The prior band and ratio limits are retained. A least-squares point inside a nonzero interval is an estimate.

### 4. Use the Pauli sectors

Write the real half-generator as $A=[H,\cdot]/(2i)$. The two Pauli switch actions split the traceless space into joint sign spaces of sizes $3,4,4,4$. In natural Pauli coordinates the first represents the three hidden axes. Sector j represents the root axis j by itself together with its three products with the hidden axes. For a vector v write $`[v]_\times u=v\times u`$.

* The diagonal block on the first space is $`F=[f_{\rm hidden}]_\times`$.
* If $J_j$ is a bond row, the block C from the first space to sector j is $`T[J_j]_\times`$ for some isometric inclusion T. The kernel and singular values give the bond row up to sign.
* With D the diagonal block on sector j, solve $`T[J_j]_\times=C`$ and $DT=TF$. The first equation fixes T on the plane perpendicular to the row. The second fixes the missing direction when the hidden field is not parallel to that row. This extra numerical convenience is checked on the examples. The unused line in sector j is the root-only axis.
* Search the signs of the three root lines and the three bond rows. Read the three local field components from the couplings between root lines. For cyclic indices i,j,k the block from sector j to k has diagonal $f_i I_4$ and off-diagonal first row and column given by $J_i$. Reassemble the entire 15 by 15 generator and discard choices that fail.

Only the pair data enter those steps. To calibrate each detector branch, use the same prefix and suffix inverses on its triple data. In each accepted Pauli frame, the entries with any one fixed nonidentity hidden Pauli on both legs reproduce the full local transfer matrix. Average the three copies, and compare the predicted whole traceless block with the data.

### 5. Score after reconstruction

For each of eight signed root frames S put $e=\det S$. Check for an orthogonal hidden frame T of the same parity, with row-vector convention on the hidden index. The reconstructed bond must be $eSJT$ and both fields must transform with factor e. The detector maps transform by conjugation with $\mathrm{diag}(1,S)$. Given an invertible simulated bond, solve for T and test all these equations together. The total discrepancy includes orthogonality, determinant, both fields and the two complete detector matrices. Every returned solution must match within $3\cdot10^{-5}$.

Evaluation counts include repeated requests. Simulated probabilities at floating precision do not give a finite-shot guarantee. A separate [single-stream test](Run.md) targets one correlation with an explicit two-model error budget.
