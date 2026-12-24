[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R102/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Can a clock tell the time after it has forgotten its state?

**R102 · Daniel John Murray · The Bounded Observer · 24 December 2026 · Local research draft**

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R102/index.html) · [Measurement plan](Test.md) · [Moving clock](Motion.md) · [Lean](../../../papers/observation-2026-12-24/Inside-R102/Clock.lean) · [Report](../../../papers/observation-2026-12-24/Inside-R102/Clock-log.txt) · [Calculations](../../../papers/observation-2026-12-24/Inside-R102/check.py) · [Results](../../../papers/observation-2026-12-24/Inside-R102/results.txt) · [R101](https://github.com/thantiklermcirony/bounded-observer/tree/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101)

A reader writes the best possible estimate of the time on paper and destroys the clock. A second reader stores the clock itself. Judged only by timekeeping, the two can tie. How little extra must we ask before a tie means that the entire quantum state survived?

**One yes or no question suffices in the model below.** Ask whether the input occupied the lowest clock level. Choose which question to ask the reader after storage. If the best time score is unchanged and the level test is perfect, there exists a decoder for every state of the clock, including entanglement with a separate system. The reader never needs to demonstrate the ability to name all the higher levels.

For the eight-level R101 clock the undamaged score is 0.915646. With a maximum error of 1% on each level of the binary check, unlimited classical notes reach at most **0.834793**. We give a strategy reaching that ceiling. These are expected cosines of angle errors, on a scale from −1 to 1. They are not percentages of successful trials.

There are three distinct conclusions. Beating the classical ceiling excludes a purely classical intermediate record under the protocol. Near-perfect scores give quantitative entanglement recovery. Exactly ideal scores imply perfect recovery. No new experiment was performed.

## 1. Describe the two tests

Use a trusted $d$-level input, $d\ge 2$, and one fixed trace-preserving quantum channel to the accessible output. Include all retained classical records as orthogonal output flags. No auxiliary communication about the preparation is available. In separate trials choose between these tests.

- A uniformly distributed angle $\phi$ is encoded in $`|\psi_\phi\rangle=\sum_{j=0}^{d-1}\sqrt{w_j}\,e^{-ij\phi}|j\rangle`$. All $w_j>0$ and their sum is one. Ask for an angle $\hat\phi$ and score $\cos(\hat\phi-\phi)$.
- Prepare a basis state. Ask whether it is level zero. Check the probability of the wrong answer $e_j$ separately on every level. Reveal the type of question after the channel has acted. Keep the specific label or angle hidden.

Both tests may use different output measurements. The channel gets neither the test label nor any side record beyond the input state. This requires control over preparation and isolation of the storage interval. The two input ensembles can even have the same average density matrix by drawing basis states with probabilities $w_j$. Per-level checks remain necessary. A discrete uniform grid of $d+1$ phases also works. The largest nonzero frequency in the scored average has magnitude $d$, so the grid and the integral coincide. A grid of only $d$ phases can alias the two ends of the ladder.

## 2. The exact score after any channel

Let $K_a$ be Kraus operators, with the index $a$ inaccessible. Write $x_{ja}=K_a|j\rangle$, $c_j=\sqrt{w_jw_{j+1}}$ and $s=\sum_{j=0}^{d-2} c_j$. Define

$$
M=\sum_{j=0}^{d-2}\sum_a c_j |x_{j+1,a}\rangle\langle x_{ja}|.
$$

**Claim.** The best mean cosine after the channel is $`S=\|M\|_1`$. The following is an exact loss identity,

```math
2(s-S)=\min_{U\ \mathrm{unitary}}\sum_{j,a} c_j\|Ux_{ja}-x_{j+1,a}\|^2 .
```

**Proof.** The first moment $B$ of an angle measurement is the integral of $e^{i\hat\phi}$ against its positive operator measure. It is a contraction. For unit vectors, apply Cauchy–Schwarz to the matrix elements of each positive effect and then to the sum. Averaging over the input phase retains only adjacent indices, giving $`\mathrm{Re}\,\mathrm{tr}(B^\dagger M)`$. A singular value decomposition bounds this by the trace norm. A polar unitary $U$ attaining the bound exists by extending on the kernel. Its spectral projections labelled by the eigenvalue phases implement the measurement. A flagged channel gives a block diagonal $M$ and permits a separate polar unitary in each flag. Expand the squared differences using $`\sum_a\|x_{ja}\|^2=1`$ to obtain the identity. For the identity channel $S=s$.

**Consequence.** The optimal score survives precisely when every matrix $K_a^\dagger K_b$ is Toeplitz, meaning constant along each diagonal. Indeed, at equality the same $U$ moves all columns one step. Inner products are invariant under simultaneous translation. Conversely if these inner products are invariant, the two finite lists of columns indexed by $(j,a)$ and $(j+1,a)$ have the same Gram matrix. Mapping the first list to the second defines an isometry of their spans, which extends to a unitary. This includes cross terms with different hidden indices. Checking the diagonal probabilities alone can miss dephasing.

A quantitative form takes $X_r$ with columns $`\sqrt{c_j/s}\,x_{j+r,a}`$ for $r=0,1$. The two Gram matrices $G_r=X_r^\dagger X_r$ have unit trace. Polar decomposition gives $`S/s=\|X_1 X_0^\dagger\|_1=\|\sqrt{G_1}\sqrt{G_0}\|_1`$. The score measures exactly how well the two translated lists agree in this root fidelity.

## 3. Why a single endpoint suffices

Suppose the binary effect $P$ recognizing level zero is perfect. Positivity of $P$ and $I-P$ implies $P x_{0a}=x_{0a}$ and $P x_{jb}=0$ for every $j>0$. Thus the first row of each cross matrix has zeros away from its first entry. The same holds for its first column. At the optimal time score every diagonal is constant. It follows that

$$
\langle x_{ia},x_{jb}\rangle=\delta_{ij}\langle x_{0a},x_{0b}\rangle.
$$

These are the [Knill–Laflamme conditions](https://arxiv.org/abs/quant-ph/9604034) on the whole input. To see the decoder directly, send $x_{ja}$ to $|j\rangle\otimes x_{0a}$. The Gram identity makes this an isometry on the occupied span. Extend to a channel and discard the second factor. This restores every input including correlations with a reference. Conversely a recovery channel allows either test on the recovered input. This proves equivalence.

**Counterexamples show what the premises buy.**

- Measure in a discrete Fourier basis and keep only the result. It achieves $s$ by the phase readout, while all energy levels give the same uniform record. Dephasing in the energy basis has the opposite behaviour. No test of timing alone or of the level alone forces recovery.
- Recognizing a single interior level can fail. For $d\ge3$ take $C=|0\rangle\langle d-1|+|d-1\rangle\langle0|$ and effects $(I\pm C)/2$. Apply their positive square roots and keep the branch flag. The effects are Toeplitz. An interior level can still be recognized perfectly. The endpoint superpositions give deterministic opposite flags, so the missing cross coherence prevents recovery. Dropping the flag changes the channel and can spoil even the timing equality.
- If a clock weight vanishes, the timing test can disconnect the ladder. For example, dephasing an unoccupied level leaves the timing ensemble and all basis labels untouched.

**Two timing settings also work for $d\ge5$.** If no energy readout is available, allow the second test to apply the trusted control $W|j\rangle=e^{i\pi j^2/d}|(j+1)\bmod d\rangle$ after encoding and before storage. The same channel must attain $s$ on both tests. Every cross matrix $A$ and $W^\dagger A W$ must then be Toeplitz. Write $A_{jk}=a_{k-j}$. For $1\le l\le d-3$, compare entries $(0,l)$ and $(1,1+l)$ of the transformed matrix. Neither wraps and their phase factors differ by $e^{2\pi i l/d}$. Hence $a_l=0$, and the adjoint argument covers the negatives. The first two upper diagonals of the transformed matrix are therefore zero. Their wrapped entries force $a_{-(d-1)}=a_{-(d-2)}=0$. Taking adjoints finishes the proof. A trusted control is an additional resource.

## 4. An explicit approximate decoder

Let the observed mean cosine be at least $s-\Delta$ and use the true error probabilities $e_j$ or valid upper bounds. The optimal score is at least the observed one. For the optimizing shift $U$ define $v_j=\sum_a x_{ja}\otimes|a\rangle$, with the second factor inaccessible, and $`t_j=\|(U\otimes I)v_j-v_{j+1}\|`$. Thus $\sum c_j t_j^2\le2\Delta$.

At step $k$ apply the binary measurement coherently to the continuing output. The accepting branch uses $\sqrt P$, writes label $k$ and stops. The other branch uses $\sqrt{I-P}$, applies $U^\dagger$ and proceeds to step $k+1$. Give any remaining failure its own orthogonal label after $d$ steps. Only the output is touched. Coherence of the possible stopping labels is essential. Measuring and discarding the stopping time would remove the very phases we want.

On the ideal state $v_i$ a coherent binary step differs from routing unchanged into the right branch by norm at most $\sqrt{2e_i}$. This follows by expanding the squared distance and using $\sqrt A\ge A$ for a positive contraction. A backwards step on $v_i$ costs at most $t_{i-1}$. Compare with the ideal trajectory from $v_j$ down to $v_0$. The triangle inequality, preservation of errors by later isometries and weighted Cauchy–Schwarz give the following bound on the distance from $|j\rangle\otimes v_0$,

$$
B_j=\sqrt{2(j+1)\sum_{i=0}^j e_i}
 +\sqrt{2\Delta\sum_{i=0}^{j-1}1/c_i}.
$$

The operator norm error on the whole code is at most $\sqrt{\sum_j B_j^2}$ by Cauchy–Schwarz. The same holds with an arbitrary reference. Map the residual failure label to any fixed output after the comparison. For a maximally entangled input the orthogonal reference labels give squared distance at most $\sum_j B_j^2/d$. Taking the real part of the purification overlap gives a recovered entanglement fidelity of at least

$$
F_{\rm e}\ \ge\ \left[\max\left(0,1-\frac{\sum_j B_j^2}{2d}\right)\right]^2.
$$

If the intermediate memory has quantum dimension at most $r$ per classical branch and no entangled side resource, every branch has Schmidt number at most $r$ across reference and output. Local decoding preserves that upper bound. A normalized vector of Schmidt rank at most $r$ has squared overlap at most $r/d$ with a maximally entangled state by Cauchy–Schwarz on its singular values. Mixtures obey the same bound. Therefore $r\ge\lceil d F_{\rm e}\rceil$ using any certified lower bound on fidelity.

For the R101 clock, $\Delta\le10^{-4}$ and all $e_j\le10^{-4}$ give $F_{\rm e}\ge0.96481$ and require at least eight quantum dimensions. This statement concerns population scores, far more stringent than the [classical exclusion test](Test.md). The bound is conservative and can be vacuous at weaker precision. It asserts the existence of a decoder. Scores alone need not reveal how to implement it.

## 5. Proof boundary and prior work

[Lean](../../../papers/observation-2026-12-24/Inside-R102/Clock.lean) verifies the squared-error identity, the zero-error shift, diagonal propagation, the endpoint implication to the Gram condition and two inequalities used in the classical bound. The measurement optimization, approximate decoder, dimension consequence, second setting, attainable strategy and moving-clock formulas are written arguments. [Replays](../../../papers/observation-2026-12-24/Inside-R102/results.txt) check 108 random channels, counterexamples, physical models and the numerical thresholds. No formal theorem certifies a physical apparatus.

The phase score follows the finite-clock tradition of [Bužek, Derka and Massar](https://arxiv.org/abs/quant-ph/9808042) and the neighbouring-sector analysis of [D’Ariano, Macchiavello and Perinotti](https://arxiv.org/abs/quant-ph/0411133). Recovery from complementary information is established territory. See [Renes on approximate correction](https://arxiv.org/abs/1003.1150) and [verification of quantum memories](https://arxiv.org/abs/1710.04710). The question examined here uses one continuous first-harmonic score and a binary endpoint test. The protocols, assumptions and constants matter. No claim of priority is made.

The result links the R100 question of what memory is needed after a delayed choice to the R101 question of which mark has to survive motion. It supplies a condition for a physical clock to function as a quantum memory. It does not require nature to build such clocks or select a unique dynamics.

## Reproduce this draft

Unzip and open Inside-R102. Use Python 3.12 with assertions enabled. The portable check uses the standard library. The default check replays the numerical work with NumPy (reference 2.3.5). The Lean option also needs Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. The optional interactive check uses Playwright with a local Chromium-family browser.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

The [verifier](../../../papers/observation-2026-12-24/Inside-R102/verify.py) checks [file hashes](../../../papers/observation-2026-12-24/Inside-R102/SHA256SUMS.txt). The R101 dependencies are specified numerically in the checker and linked at the pinned release. This small, standalone package has no dependency on a private directory or on the internet.
