# A finite reader that approaches the allowed table

**R491 · [Main theorem](Main.md) · [Examples](Records.md) · [Calibration checks](budget.py) · [Transcript](budget.txt)**

Here is the constructive half. The requested measurement is any fixed finite family of effects summing to the identity and acting separately within the energy cells from [Main](Main.md). We allow a finite but unbounded amount of fresh stationary memory and initially an independent reference in the stationary state described below. No claim is made about thermodynamic efficiency.

## 1. Translate energy differences into a finite register

Choose finitely many positive gaps $g_j$ with nonzero mean coherence that generate $\Gamma$ over the integers. Redundant generators are fine. In each cell take an occupied energy $e_C$ as origin. For each energy $E$ there choose integer coordinates $v_E$ such that
$$
 E=e_C+g\cdot v_E .
$$
If $\Gamma$ is trivial the desired measurement already commutes with energy. Otherwise one token consists of a register for each $g_j$ with basis labeled by integers $k_j$ and energies $g_j k_j$. Shift the energy origin if necessary. Each register initially occupies $0,\ldots,L-1$ with padding on both sides for all the shifts $v_E$. Keep distinct coordinate labels even for equal energies.

For a signal basis $|E,a\rangle$, with $a$ accounting for degeneracy, use the isometry
$$
 |E,a\rangle |k\rangle\ \longmapsto\
 |C,E,a\rangle_{\rm rest}|k+v_E\rangle .
$$
The first output has energy $e_C$, independent of $E,a$ within the cell. Distinct input basis vectors stay orthogonal and the total energy is preserved. It suffices to define the rule on the occupied initial range. An additional flagged sector carrying unchanged inputs implements the complement. The target effects on the residual labels now commute with energy.

For a token which is the product of uniform ladders with phases $z_j$ of modulus one, the amplitudes are proportional to $\prod_j z_j^{k_j}$. After discarding the translated register, an entry between signal energies $E,F$ in a cell is multiplied by

```math
 \prod_j(1-|d_j|/L)_+ z_j^{-d_j},\qquad d=v_E-v_F .
```

This follows by counting the overlapping translates and taking the inner product. For random phases take its expectation. If $L$ is large and all phases concentrate near 1, every relevant multiplier approaches 1. In fixed dimension this implies uniform convergence of all requested probabilities. For example if each entry changes by at most $\eta$ in dimension $D$, the trace norm of the change is at most $D^{3/2}\eta$ by the Frobenius bound. Cross-cell entries can be ignored.

## 2. Obtain the token without a phase standard

Use $N_j$ independent training signals with density $\tau$ for each generator. This is their average state under the prior. If training is to work separately for each label, first apply the common preprocessing in [Main](Main.md). Choose a low and high energy unit vector at gap $g_j$ for which the mean matrix element $\alpha_j=\langle h|\tau|\ell\rangle$ is nonzero. Adjust the convention for $h$ so $\alpha_j>0$.

First describe an auxiliary channel before averaging over rotations. On each selected pair take the three effects
$$
 (|\ell\rangle+w^k|h\rangle)(\langle\ell|+\overline{w}^k\langle h|)/3,\qquad
 w=e^{2\pi i/3},\quad k=0,1,2,
$$
and the complementary projection on the unused subspace. Assign values $w^k$ or zero respectively. The expectation is $\langle h|\tau|\ell\rangle$. On a time-rotated mean it is $\alpha_j u_j$ with $u_j$ the corresponding gap phase.

Normalize the sample mean to a unit phase $\hat u_j$, choosing any phase at zero. The mean square error of the unnormalized estimate is at most $1/N_j$. The distance of the normalized estimate to $u_j$ is at most twice the original error divided by $\alpha_j$, by the triangle inequality. Consequently
$$
 \mathbb E|\hat u_j/u_j-1|^2\le4/(N_j\alpha_j^2).
$$
The auxiliary channel prepares $M$ product tokens using the estimated phases, all from the same estimates. It prepares states described by classical estimates, without copying any unknown input vector.

**Average this entire channel** over the compact closure of time rotations, rotating the inputs and undoing the rotation on all the prepared outputs. The averaged channel is covariant by translation invariance of the averaging measure. The estimates above hold uniformly over rotations. After undoing, the token phases are precisely $\hat u_j/u_j$. The error bound applies to each marginal for every $M$. The tokens generally share errors and correlations. For each fixed integer vector $d$, the expected deviation of its phase product from 1 is at most $\sum_j 2|d_j|/(\alpha_j\sqrt{N_j})$ by telescoping. Together with the finite overlap bound in step 1 this gives convergence. No continuous variable need be kept. The averaged operation is a single channel between finite spaces.

For physical implementation, the Choi matrix of a covariant channel commutes with the output generator minus the transposed input generator on the two factors. Diagonalize it in charge blocks. Each corresponding Kraus matrix has one output-minus-input energy difference. Appending an orthogonal environment label with the opposite energy shift gives an energy-preserving isometry by trace preservation. A constant offset on that environment and its initial eigenstate makes energies nonnegative if needed. This argument applies to the averaged channel. The separate auxiliary measurement in an external phase convention is never required as a physical step. For related reference preparation by twirling see [Lai and Zhang, supplementary material](https://arxiv.org/pdf/2612.29838#page=12).

## 3. Make the reference marginal exactly stationary

Let $N=\sum_j N_j$. Store the first $N$ signals in training slots, producing a fixed fallback answer on those turns. At the last training step prepare the $M$ tokens as above. Use one token per reading, throwing away its translated register. The reduced state of the remaining tokens after ignoring the answer is **exactly** their previous marginal by trace preservation of an operation on the used token and fresh signal. This remains true with correlated tokens. After the last reading reset to the empty stage. All memory can be accommodated in orthogonal stage subspaces of one finite reference with a fixed block diagonal generator. Each step is a covariant map on its own stage. Reading the stage and applying these maps defines one fixed channel.

Let $\mu_j$ be the actual register density just before stage $j$ in the cycle started empty with independent prior-averaged training inputs. Include the stage flag in $\mu_j$. Use as the initial reference the state
$$
 \sigma=\frac{1}{N+M}\sum_{j=0}^{N+M-1}\mu_j .
$$
It is independent of the next input. The prior-average channel takes each term to its cyclic successor, and so returns $\sigma$ exactly. Under the common preprocessing condition every label does so separately. A uniform initial stage can also be obtained by choosing a classical stage and preparing that stage by a finite preliminary run with the requisite training data. These are additional resources.

For a given tolerance choose $L$ and the $N_j$ to make the read probabilities sufficiently accurate. Choose $M$ last to make $N/(N+M)$ as small as required. Training contributes at most that fraction of error in each conditional probability. This proves density of the achievable tables. Exact stationarity and arbitrary decision accuracy are distinct statements.

## 4. A numerical budget for two signs

For $(|0\rangle\pm|1\rangle)/\sqrt2$ with known positive-label prior $p>1/2$, use $\alpha=p-1/2$. Since $`\mathrm{Re}\,z=1-|z-1|^2/2`$ on the unit circle, the mean accuracy on a read turn is at least
$$
 \tfrac12\left[1+(1-1/L)\max(0,1-2/(N\alpha^2))\right]
$$
where we can choose a random answer when the lower estimate is negative. During training guess the majority. For $p=0.75$, $N=6400$, $L=200$, $M=633600$, the overall guarantee is **99.2562375%**. This is a large-resource existence bound. It does not describe a simulated 640,000-step apparatus. [Small Choi matrices](budget.txt) check the covariant preparation for one through four training inputs. For these identical energy probabilities one can also reuse a single translated token with larger padding. [One-token checks](cycle.py) verify the finite shift and the difference between the two return promises for a simpler training rule.

The result is singular at exactly equal prior probabilities. At any fixed finite budget this guarantee loses force continuously as the bias goes to zero. A real deployment would also need a bound on prior drift and preparation error.
