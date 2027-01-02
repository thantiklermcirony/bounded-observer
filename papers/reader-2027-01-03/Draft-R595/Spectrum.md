# The least spectral range for six gravitational records

**R595 · A lower certificate for every spectrum in a specified family, and two finite designs**

[Material dynamics](Material.md) · [Bounds](spectrum.txt) · [Distinguishable blank](blank.txt) · [Readout](readout.txt) · [Local quantum simulation](receiver.txt)

The gas supplies six different density histories. How large an internal energy range is required to distinguish them with certainty? We can bound both sides of the answer without presupposing a number of levels. The result is specific to the histories and shared commuting coupling in [Material](Material.md).

## 1. A problem in ordinary frequencies

Write $S_j$ for the six final integrals of $`(D-c)_+^2`$ and $\Omega=M/\hbar=320\times10^6$. Remove the common phase and write $\omega_l=\Omega(\alpha_l-1/16)$, where $\alpha_l$ is an eigenvalue of $A$. Let $p_l$ be the initial probability of spectral level $l$. The final amplitudes are proportional to
$$
 \sqrt{p_l}\exp(-i\omega_l S_j).
$$
Initial phases can be absorbed in the level basis. Orthogonal outputs are necessary and sufficient for deterministic identification with a single measurement. Therefore
$$
 \sum_l p_l e^{i\omega_l(S_i-S_j)}=0 \quad (i\ne j).
$$
Purifying a mixed preparation with an inert reference gives the same necessary condition. The construction uses a pure preparation. A constant frequency shift has no effect on these zeros. We minimize half the total occupied frequency span. This is the range of the *coefficient* multiplying $f(D)$ in the generator. The initial physical energy span is $\hbar f(1)$ times the full frequency span. The final levels are degenerate.

Translate a candidate band to its centre and reflect the distribution with equal weight. This preserves the zeros and reduces the problem to cosines on an interval $[0,R]$ of absolute offsets in **millions**. The converse uses symmetric signs, so the original mean coupling is preserved. The minimum in this relaxed frequency problem is physically feasible for the chosen $M/\hbar$, since $1/16\pm R/320$ lies inside $(0,1/8)$ at the exhibited upper bound. The mean coupling, background solution, and common power law $f(D)$ are fixed here.

**Certified result.** If $`R_*`$ is the least half range for six perfectly distinguishable final states,

```math
 \boxed{17.56404<R_*\le17.56406 .}
```

The bracket has relative width below $1.14$ parts per million. The same bracket holds if the initial state must also be orthogonal to all six answers. The first construction uses 31 levels for the six outcomes. The second uses 44 for the seven states including blank. Neither number is claimed minimal.

## 2. Why no smaller band can work

Sort the 15 positive differences $d_i=10^6|S_j-S_k|$. A symmetric probability over offsets $x\in[0,R]$ must integrate every $\cos(d_i x)$ to zero. If a linear combination of those cosines is strictly positive throughout the proposed interval, this is impossible. This also holds for continuous distributions. The [Lean separation argument](Spectral.lean) handles finite spectra once positivity is supplied.

The integer coefficients in [spectrum.py](spectrum.py), divided by $10^{12}$, define such a combination $F$. We used linear optimization on finite grids to locate candidate coefficients and nodes. The final verification needs neither an optimizer nor a grid assumption.

* Enclose every difference using the [actual intervals](fluid.txt). Apply cosine and sine with arguments divided by 128, so their absolute value is below $1/2$. Use Taylor polynomials through degrees 26 and 27, include the remainder, then double seven times. Use the Lipschitz constant one for uncertain arguments about their midpoints. All arithmetic rounds outward.
* On a box with centre $x$ and half-width $h$ bound $F$ below by its enclosed central value minus absolute first, second and third Taylor terms and $h^4\sum |c_i|d_i^4/24$, taking the upper endpoints for $d_i$. Odd derivative signs are immaterial inside absolute values. Bisect until strictly positive.
* The 367 closed boxes cover $[0,17.56404]$. The smallest verified margin exceeds $2.77\times10^{-8}$. The existence of a positive margin on this compact interval, or compactness of probability measures on the feasible larger interval, rules out equality at the lower endpoint.

## 3. Why the upper band works

Choose 16 nonnegative offsets (including zero) in [spectrum.py](spectrum.py). Form a matrix with a row of ones for normalization and 15 rows of cosines. With a distinguishable blank, [blank.py](blank.py) instead uses 22 strictly positive offsets and adds six rows for the differences from $S=0$. These large arguments use 14 further angle halvings. All frequency nodes are specified by integers.

Enclose the true matrix $B$, let $C$ be the entrywise rational midpoint, $P=C^{-1}$ its rational inverse, $u=P(1,0,\ldots,0)^T$ and $E$ the matrix of absolute radii. Take absolute values entrywise and let

```math
 r=\|\,|P|E\,\|_\infty,\qquad b=\|\,|P|E u\,\|_\infty .
```

The first is the maximum row sum, the second a vector maximum. The nominal weights $u$ are positive and sum to one. When $r<1$, the inverse series for $I+P(B-C)$ gives unique exact weights $w$ with $`\|w-u\|_\infty\le b/(1-r)`$. This preserves positivity in both cases.

| Design | Bound on $r$ | Smallest weight after correction, lower bound | Number of signed levels |
|---|---:|---:|---:|
| Six outputs | 0.0400 | 0.00799 | 31 |
| Blank and six outputs | 0.0118 | 0.01012 | 44 |

Split each positive node's weight equally between the two signs. Keep the zero weight unsplit if present. Crucially the mean remains exactly $1/16$ **for every correction**, so the correction does not change the metric or $S_j$. This closes the calibration equation for this model. The proof establishes existence of a single set of exact weights for the six true actions. The displayed decimal probabilities are rounded. The code uses rational nominal weights for the numerical simulations.

A decoder can be fixed once. In the exact seven-state design, conjugate the operator and all states by one unitary mapping the seven orthogonal vectors to the first seven coordinate vectors. In that basis the initial state is a designated blank and the dynamics takes it to the designated records. There is no input-specific final rotation. The encoded state persists under subsequent ideal evolution. The decoder is a specified measurement basis, without a microscopic account of how another device reads it.

## 4. The nominal apparatus and its tolerances

With nominal weights, the maximum pairwise overlap is below $4\times10^{-13}$ by interval arithmetic, including the blank if used. This upper bound also covers the six or seven midpoint vectors using the same weights. For a matrix $V$ of $m$ nominal columns, let $Q$ be its orthonormal polar factor. If every overlap is at most $\epsilon$ then $`\|V^\dagger V-I\|\le(m-1)\epsilon`$. The singular values show $`\|V-Q\|\le(m-1)\epsilon`$ for the small errors here. Use the columns of $Q$ as a common measurement basis and complete it orthogonally.

A change in action of magnitude $d$ changes the vector by norm at most $17.56406\times10^6 d$ after dropping common phase. With $d\le10^{-9}$ relative to the calibrated midpoints, the success probability is at least
$$
 1-\big(6\cdot4\times10^{-13}+17.56406\times10^6 d\big)^2>0.99969 .
$$
This presumes the correct spectral distribution, coupling, preparation and measurement. A fabrication tolerance or a systematic error in the laws would require an additional budget. An error in the nominal blank vector can independently change the state.

The [second coordinate solver](readout.py) achieved all six correct scores to the printed precision. Replacing the material stress by dust while keeping the fixed clock calibration lowered the numerical correct scores to **17.26–17.55%**. This is an inconsistent-source diagnostic, not another solution of the postulated action. Decoders can be recalibrated for a different physical apparatus.

The [local Aer check](receiver.py) uses 8 or 9 qubits without environment tags and 13 or 15 with them. It holds the code index in a three-qubit register, applies the six integrated phases or the additional blank, and uses a fixed polar decoder. With a common $10^{-9}$ action offset, all tested correct probabilities were about 0.999938276. Copying the spectral index to a separate register destroys the accessible relative phases. The best decision among six equiprobable cases then scores $1/6$. The simulation takes the classical actions as inputs and tests the unitary readout, including coherent controlling labels. It does not propagate quantum geometries. See [Leak](Leak.md) for a less idealized environment.

