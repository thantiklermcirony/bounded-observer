# From ordinary guesses to recovery of every superposition

Daniel John Murray · Bounded Observer programme · R91 · Research manuscript

[Overview](../README.md) · [Four delays](../Delays/README.md) · [Calibration](../Calibration/README.md) · [Inside the apparatus](../Inside/README.md) · [Lean](Certificate.lean) · [Tests](check.py) · [Output](results.txt)

## 1 · Precisely what is tested

Let $N$ be one fixed quantum channel from a known $d$-dimensional input to any finite output. Draw basis $b$ with probability $w_b$, then a uniform label $i$ in that basis. Send its pure state through $N$. After irreversible handoff, a receiver told $b$ uses any measurement on the output to guess $i$. Let $e_b$ be its error rate, $\delta=\sum_b w_b e_b$. Any failure counts as wrong. The decoder gets the basis. The encoder does not. Exclude communication and extra shared resources outside this specification. Arbitrary quantum noise, leakage and loss of energy labels within $N$ are allowed.

Let $\Pi_b$ be Hilbert–Schmidt projection onto traceless diagonal operators in basis $b$ and $`g=1-\|\sum_b w_b\Pi_b\|_{\rm op}`$. Assume $g>0$.

**Recovery theorem.** A single trace-preserving quantum decoder $R$ independent of $b$, $i$ and the guessing measurements satisfies

```math
\boxed{
\Delta=\tfrac12\|RN-\mathrm{id}\|_\diamond
\le \min\left(1,\frac{d}{2g}\sum_b w_b (2 e_b-e_b^2)\right)
\le \min\left(1,\frac{d(2\delta-\delta^2)}{2g}\right).
}
```

This is worst-case error, including inputs entangled with another system. The existence bound uses $N$ to define a decoder. The guesses alone do not provide its circuit. A fixed unitary scramble can be completely reversible even when its raw output is unusable without correction.

Two equally likely bases with overlap matrix $B_{ij}=|\langle u_i,v_j\rangle|^2$ have $2g=1-\sigma$, where $\sigma$ is the largest singular value of $B$ on the zero-sum subspace. Indeed the isometries sending zero-sum vectors to diagonal operators give a block Gram matrix with identity blocks and cross block $B$ on this subspace. Its top eigenvalue is $1+\sigma$ before dividing by two. Thus energy and Fourier bases have $g=1/2$. So do the [four delayed position bases](../Delays/README.md).

A zero gap means a nonscalar Hermitian matrix is diagonal in every positive-weight basis. Dephase between two groups of its eigenspaces. All labels survive and opposite phases across groups become indistinguishable. Conversely such a diagonal matrix exists for two bases exactly when their bipartite graph of nonzero overlaps is disconnected, since its eigenvalue must agree along every edge. Thus the gap condition has an exact failure mechanism.

## 2 · The common decoder

Write $S=N(I)$ and take inverse powers on the support. Use the transpose channel

$$
R(Y)=N^\dagger(S^{-1/2}YS^{-1/2})
$$

on that support and prepare any fixed state for the complementary trace. The range of $N$ lies on the support. The formula preserves trace there, as seen by pairing with the identity.

Fix a basis with projectors $P_i$. Write $\rho_i=N(P_i)/d$ and $\rho=S/d$. Measuring the original basis after $R$ is equivalent to the pretty-good measurement with effects $\rho^{-1/2}\rho_i\rho^{-1/2}$. For arbitrary supplied guessing effects $M_i$, apply Cauchy–Schwarz to the lists

$$
X_i=\rho^{-1/4}\rho_i\rho^{-1/4},\qquad Y_i=\rho^{1/4}M_i\rho^{1/4}.
$$

Their summed pairing is $1-e_b$. The first summed squared norm is the pretty-good success. The second is at most $\sum_i\mathrm{Tr}(\rho M_i^2)\le1$, by the arithmetic-geometric mean inequality in the eigenbasis of $\rho$. Hence the error $`e'_b`$ after $RN$ obeys $`e'_b\le2e_b-e_b^2`$. This argument follows the approach of [Barnum and Knill](https://arxiv.org/abs/quant-ph/0004088).

For Kraus operators $V_j$ of $N$, those of $D=RN$ are $V_j^\dagger S^{-1/2}V_k$. They occur in adjoint pairs. Replace each off-diagonal pair by its sum and its difference times $i$, each divided by $\sqrt2$. The resulting Hermitian Kraus operators $H_t$ satisfy $\sum_t H_t^2=I$. Put $A_t=H_t-\mathrm{Tr}(H_t)I/d$. Summing the off-diagonal transition probabilities yields

```math
d e'_b=\sum_t(\|A_t\|_2^2-\|\Pi_b A_t\|_2^2),\qquad
g\sum_t\|A_t\|_2^2\le d\sum_b w_b e'_b .
```

Here $`\|\cdot\|_2`$ is Hilbert–Schmidt norm. This step sees imaginary as well as real operators even when all prepared rays can be written in a common real basis.

## 3 · Why the bound is linear even for entangled inputs

For Hermitian Kraus operators there is an exact expression

```math
\Delta=\max_\rho\sum_t\mathrm{Var}_\rho H_t
=\min_{c_t\in\mathbb R}\left\|\sum_t(H_t-c_t I)^2\right\|_\infty .
```

The first inequality follows by inputting a purification of $\rho$ and testing whether the output still equals that pure state. The loss of overlap is precisely the variance sum. For the upper bound, $D-\mathrm{id}$ acts by $-\tfrac12\sum_t[H_t,[H_t,\cdot]]$. Shifting by scalars changes nothing. With $K_t=H_t-c_tI$ and $Q=\sum_t K_t^2$, this becomes $`\sum_t K_t X K_t-\{Q,X\}/2`$. On a joint input state the positive first term has trace at most $`\|Q\|_\infty`$ and the trace norm of the second is bounded by the same number. The diamond distance between channels is attained on a joint input state. Equivalently, the first map has completely bounded trace norm $`\|Q\|_\infty`$ by stacking the $K_t$ into one column and tracing out its index.

To see equality take a maximizing $`\rho_*`$ of the variance sum and $`c_t=\mathrm{Tr}(\rho_*H_t)`$. Its directional derivative towards any other state is $`\mathrm{Tr}[(\rho-\rho_*)Q]\le0`$. Thus $`\rho_*`$ attains the top expectation of $Q$, which equals the variance sum there.

For the certificate choose $c_t$ at each spectral midpoint. The squared half-range of $H_t$ is bounded by $`\|A_t\|_2^2/2`$ because $(a-b)^2\le2(a^2+b^2)$ for the centered extreme eigenvalues. Combining with Section 2 proves the first bound. Concavity proves the second.

**A check on the coefficient.** On a qubit damp one $Y$ eigenstate to the other with probability $p$. Use the ordinary $X$ and $Z$ projective readouts. Both have error $\delta=(1-\sqrt{1-p})/2$. For any decoder let $q$ denote its chance of getting the stable state wrong in the $Y$ basis. Its worst error is at least $\max(q,p(1-q))\ge p/(1+p)$. The certificate $2(2\delta-\delta^2)$ tends to $p$ to first order. Hence no uniformly smaller constant factor works for this entire family of theorems. This does not assert tightness at $d=17$.

## 4 · Finite data and a lower bound for any tester

Fix a design before testing. On independent identical uses with a fixed decoder for each basis, fresh random labels and settings, and no omissions, the number of errors in $n$ trials is binomial. For target $\tau$, set $`\delta_*=1-\sqrt{1-2g\tau/d}`$. If no decoder can achieve $\tau$, the chance of zero errors is at most $(1-2g\tau/d)^{n/2}$. For a nonzero count $k$ use the lower binomial tail $`\Pr_{\delta_*}(K\le k)`$ at the fixed sample size. These are false-acceptance guarantees under the null, with no prior probability assigned to the memory. A posterior probability or a guarantee against future drift would need more input.

Can a coherent observer do dramatically better? Suppose an $n$-use test accepts the identity with probability at least $1-\alpha$ and accepts **each** channel whose best recovery error exceeds $\tau$ with probability at most $\beta$, where $\sqrt{1-\alpha}>\sqrt\beta$. Adaptive quantum operations and arbitrary reference systems between uses are allowed. Each use is an ordinary forward use of the same independent channel, with no environment access. Take $0<\tau<1/2$.

For each label $j$ choose a different destination $f(j)\ne j$ and damp only $j$ to $f(j)$ at rate $p>\tau/(1-\tau)$ with $p<1$. The two Kraus operators are $I-aP_j$ and $`\sqrt p\,|f(j)\rangle\langle j|`$, where $a=1-\sqrt{1-p}$ and $P_j=|j\rangle\langle j|$. The same stable/damped pair argument puts each channel beyond threshold.

Purify the tester. Compare the ideal state $\phi$ with the unnormalized branch $\psi_j$ in which no jump has yet happened. Let $`H_j=\|\phi-\psi_j\|^2`$. Intervening tester isometries preserve this distance. A use increases it by

```math
2a\mathrm{Re}\,\langle P_j\phi,P_j\psi_j\rangle-p\|P_j\psi_j\|^2
\le (a^2/p)\|P_j\phi\|^2 .
```

This is completion of a square. Summing over $j$ costs at most $a^2/p$ per use. At the end, applying the square root of the acceptance effect makes the ideal vector have norm at least $\sqrt{1-\alpha}$, and the no-jump vector at most $\sqrt\beta$ since all other branches contribute nonnegative probabilities. Summation and the limit $p\downarrow\tau/(1-\tau)$ give

```math
\boxed{ n\ge d\frac{(1+\sqrt{1-p_*})^2}{p_*}
 (\sqrt{1-\alpha}-\sqrt\beta)^2,\qquad p_*=\tau/(1-\tau).}
```

This progress argument adapts the technique of [Regev and Schiff](https://arxiv.org/abs/1202.1027) to damping and the best possible recovery. For fixed confidence and small $\tau$, both bounds scale as $d/\tau$ at gap $1/2$. This leaves an unresolved constant factor and a possible confidence dependence.

| Dimension | Necessary uses, any such tester | Sufficient with zero errors |
|---|---:|---:|
| 2 | 475 | 1,196 |
| 4 | 950 | 2,394 |
| **17** | **4,038** | **10,183** |
| 64 | 15,200 | 38,343 |

Here $\tau=0.01,\alpha=0,\beta=0.05$. The upper design uses a matched readout that passes a perfect identity with certainty. It need not accept every perfectly reversible encoding. The rows count **uses**, independent of the number of settings. In the 17-position case the check is $(1699/1700)^{10183}\le1/400<(1699/1700)^{10182}$. All numbers describe a proposed experiment.

## 5 · Relationship to prior results and verification

The complementarity principle is established. Relevant work includes [Hofmann on complementary fidelities](https://arxiv.org/abs/quant-ph/0409083), [Renes on approximate error correction](https://arxiv.org/abs/1605.01420), [Barizien and colleagues on memory fidelity](https://arxiv.org/abs/2610.08445) and [Picozzi on recovery error](https://arxiv.org/abs/2611.07344). This manuscript gives a self-contained route for an arbitrary family of basis guesses, specializes it to free motion on a clock and bounds the experimental cost from both sides. Priority remains unassessed.

The [Lean file](Certificate.lean) verifies the projection inequality, the weighted recovery bound given its operator estimates, the two-state damping lower bound, the one-use square and finite adaptive telescoping. It does not formalize general quantum channels, the diamond norm or the physical apparatus. The [replay](results.txt) checks matrix identities and integer thresholds. The two most demanding assumptions in the repeated test are an honest known input space and genuinely repeated uses. See [dimension and calibration](../Calibration/README.md) and [the retained-pair alternative](../Inside/README.md).
