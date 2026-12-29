# When does one input certify a reference for every input?

**R364 · Written bounds with examples of both limiting rates**

[Reference problem in R363](../Sampling-R363/Reference.md) · [One recording](Protocol.md) · [Numerical audit](reference364.py) · [Results](reference364.txt)

Consider either eight-symbol word with the same repeated unitary and sharp readings. Suppose the probability of $K\ge2$ exact laps **conditional on the specified training record** is at least $\alpha>0$. The initial state can be unknown. We compare two future uses of the same device.

1. Read eight times consecutively, starting with a reading. For **every** input, the chance that the result is not a rotation of the trained word is at most
$$
B_{\rm read}=\min(1,8(1-\alpha^{7/(8K-13)})).
$$
The frequency vector within a correct rotation is exactly the desired $n/8$.
2. Suppose also that the joint ranks are the proposed $n$. Wait for a uniformly chosen number of ticks from zero through seven **without** intermediate readings, then read once. For **every** input the total variation distance from $n/8$ is at most
$$
B_{\rm wait}=\min\left(1,\frac{23}{8}\sqrt{\frac{4\log(1/\alpha)}{8K-13}}\right).
$$
This second use assumes the tick is available without the reader, and the wait choice is independent. The theorem does not produce an external random seed.

The size bound is eight throughout. At confidence threshold $\alpha=0.01$, the conservative guarantees are as follows.

| Exact confirmation laps | Monitored error bound | Unmonitored TV bound |
|---:|---:|---:|
| 12 | 1 | 1 |
| 650 | 0.04957 | 0.17134 |
| 7,700 | 0.00419 | 0.04973 |

**Statistical use.** Choose $K$ and $\alpha$ in advance. A model violating a guaranteed conclusion has probability below $\alpha$ of producing the exact confirmation, subject to the prerequisites. For the second test a wrong table already has probability at most $(8/27)^K$ of confirming by the [capacity argument](Protocol.md). For an unknown table use the larger of that number and $\alpha$ as the combined false report bound. The table shows why a twelve-lap success, though informative about the interaction, is insufficient for a useful calibration guarantee by these bounds. The longer experiments require longer tapes or other readers. They are distinct from the 105-cell experiment.

## 1. The perfect limit fixes the motion

If one prescribed lap has probability one, each occupied support after a reading maps wholly into the next sector under $U$. Distinct labels have orthogonal supports. Two equal labels at different positions have different successors, so their supports must also be orthogonal by unitarity. The eight pre-transition supports exhaust the budget. All are lines. The last image is perpendicular to the other seven images, so the cycle closes on its first line. Rephase the eight basis vectors to leave just one common phase per tick.

Thus, up to that phase and changes of basis inside the label sectors, the tick is the cyclic shift on eight addresses. In particular $\sum_{k=0}^7 U^{-k}P_a U^k=n_a I$. This is a reference for the labels on every input, with no assumption that the original input was uniform. It leaves many other observables and the logarithm of the tick undetermined.

## 2. The monitored bound

Write $N=8K$, $J=N-13$, $L=-\log\alpha$. By linearity a pure component of the state at the cut succeeds with probability at least $\alpha$. Let $v_i$ be the normalized conditional vector at time $i$ on that path, $p_i$ the next required probability for $`0\le i<N`$, and $\ell_i=-\log p_i$. Their losses sum to at most $L$.

For each of the eight distinct rotations let $E$ be its positive measurement effect for an eight-read trial. The effects sum to at most identity. At each possible starting index $i$ from 0 through $N-7$, the corresponding effect has trace at least its expectation on $v_i$, namely $\exp(-\sum_{j=i}^{i+6}\ell_j)$. Group eight consecutive starts. Each group uses each effect once. There are $J$ sliding groups, and each loss occurs at most 56 times across the groups. Some group has total loss at most $56L/J$. By AM–GM the eight traces together are at least $8\exp(-7L/J)$. The positive effect for failure has operator norm at most its trace, which is at most $8-8\exp(-7L/J)$. This proves the first claim, even with dimension below eight.

## 3. Unmonitored waits

Use ordinary Frobenius norm here. Form the eight columns $V_t=[v_t,\ldots,v_{t+7}]$ and set $r_t=\sum_{i=t}^{t+7}\ell_i$. Choose phases by positive projection on the path. Then

```math
\|UV_t-V_{t+1}\|_F^2=\sum_{i=t}^{t+7}2(1-\sqrt{p_i})\le r_t.
```

There is a unitary matrix $W_t$ of columns in the same label sectors as $V_t$ within Frobenius distance $\sqrt{r_t}$. Indeed for each fixed label the corresponding columns of $V_{t+1}$ are orthonormal because their labels are distinct. Pulling them back by $U^\dagger$ gives an orthonormal comparison for that group. The closest orthonormal columns to the group of $V_t$ can be taken in its own sector. A singular value decomposition gives squared minimum $\sum_j(1-\sigma_j)^2$ by maximizing the real trace overlap, with missing directions completed in the sector since its rank equals the group size. Add these distances over sectors.

Use offsets $k=-3,\ldots,4$ and starts $t=3,\ldots,N-11$, again $J$ choices. Telescoping forwards or backwards bounds $`\|U^k W_t-V_{t+k}\|_F`$ by $\sqrt{r_t}$ plus one $\sqrt{r_{t+j}}$ for each step, with $j=0,\ldots,k-1$ going forward or $j=k,\ldots,-1$ going back.

Take any subset of the four labels and its projection $P$. In the $W_t$ basis compare the projection $W_t^\dagger U^{-k} P U^k W_t$ to the diagonal indicator $D_k$ of membership in the corresponding columns of $V_{t+k}$. The squared Frobenius distance is the sum over columns of squared leakage into the wrong side, bounded by $`\|U^k W_t-V_{t+k}\|_F^2`$. These projections have equal rank. Their operator distance is at most their Frobenius distance divided by $\sqrt2$. Indeed in a basis adapted to one projection, the square of the difference has two diagonal blocks measuring loss from each side. Their traces are equal and each bounds its block norm.

For $k=0$ the comparison is exact. Averaging $D_k$ over offsets gives the target subset weight times identity. The norm error of the physical average is independent of the chosen basis. Average its upper bound over all starts. The mean of each $\sqrt{r_{t+j}}$ is at most $\sqrt{8L/J}$ by Cauchy–Schwarz, since each loss enters at most eight windows for a fixed $j$. There are seven nonzero offsets and 16 steps in total. This gives the factor $(7+16)/(8\sqrt2)$ multiplying $\sqrt{8L/J}$. Translating the offset window to 0 through 7 conjugates by a unitary. Maximizing over subsets proves the TV claim.

## 4. Neither rate can generally be improved in order

Write the address $i=j+4b$, with $j$ modulo four and $b$ a bit. Before the usual shift $S$, rotate the bit by $\gamma\in[0,\pi/2)$ only at $j=0$. The shift flips the bit on wrapping from 3 to 0. The two addresses within each residue have distinct labels for both words. On a matching path the two special departures per lap each cost $\cos^2\gamma$, giving $\alpha=\cos^{4K}\gamma$.

For a fresh eight-read trial, any correct rotation must have kept the prescribed branch at every special departure. At least one unmodified edge fixes the residue by uniqueness of directed pairs. Then the labels fix every branch. Different starting residues finish orthogonally and the first read resolves the bit within each residue. Seven steps encounter the special departure at most twice, with equality for some starts. Thus the worst failure probability is exactly $1-\cos^4\gamma=1-\alpha^{1/K}$.

For unmonitored waits, $U^4$ on each residue is the reflection $XR_\gamma$ at residue zero and $R_\gamma X$ elsewhere, where $X$ swaps the two bits. Its diagonal on the full address basis is $\sin\gamma$ times the signs $(+,-,-,-,-,+,+,+)$. Pairing offsets $k,k+4$ removes coherence between the two reflection eigenvalues. Within each eigenspace the tick permutes the four residue lines up to phases, so averaging over four offsets gives uniform residue weights. In residue $j$ the bit weights within a reflection eigenline are the diagonal entries of $(I\pm U^4)/2$ restricted to that residue. Consequently

$$
p_a=\frac{n_a}{8}+\frac{\sin\gamma}{8}\mathrm{Tr}(\rho U^4)
\sum_{i:w_i=a}\eta_i ,
$$

where $\eta_i$ are the signs above. Their sums are $(0,-2,0,2)$ for A and $(1,-1,1,-1)$ for B. The worst TV is $\sin\gamma/4=\sqrt{1-\alpha^{1/(2K)}}/4$, achieved by an eigenvector. Thus at fixed $\alpha$ strictly between zero and one, the worst errors really can decay as slowly as $K^{-1}$ and $K^{-1/2}$ respectively. The numerical constants in the upper bounds remain improvable.

The [audit](reference364.txt) includes these examples and dense complex deformations. It maximizes over fresh inputs by eigenvalues and over all 16 subsets. These calculations test the proofs on synthetic models. No physical data were used.
