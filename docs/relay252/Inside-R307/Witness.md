[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/Witness.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# Seven of eleven, whichever seven

Daniel John Murray · R307 · 27 December 2026 UTC

[Guide](README.md) · [Integer checks](../../../papers/relay-2026-12-28/Inside-R307/witness.py) · [Results](../../../papers/relay-2026-12-28/Inside-R307/witness.txt)

For each of eight specified 12-qubit states, designate one qubit as the new piece. The reader gets a fixed subset of the other eleven and may apply **any trace-preserving quantum channel** to that subset to produce one qubit. Success is the probability that the output and the new piece pass the Bell projection onto $(|00\rangle+|11\rangle)/\sqrt2$. The decoder can be designed knowing both the state and the subset. Every trial counts.

The exhaustive integer checks give the following bounds across the eight states.

| Subset given to the reader | State and subset pairs | Optimal Bell probability |
|---|---:|---:|
| Any six | 3,696 | At most 0.826190 |
| Any seven | 2,640 | At least 0.926964 |

**Exactly seven held qubits are needed for 90%** in this access model, even if the reader can choose the best subset after studying the state. Any smaller subset is contained in a six, and any larger one contains a seven. A reader can always discard a qubit. The same crossing holds if each full state changes by at most 0.026 in trace distance, since a fixed test probability changes by at most that distance. This includes the successful seven-qubit decoders without retuning.

These are finite-state results. They do not estimate how often exceptions occur under Haar sampling. There is no assistance, earlier compression, measurement transcript from the missing qubits or conditioning on success. The count describes accessible input wires. It places no bound on auxiliary workspace, implementation time, mass or the size of a partner delivered by an outside laboratory.

## 1 · Which states were tested

The local study *The reader falls in* used four complex Gaussian draws for each cut size. We select all eight draws at the two neighboring sizes in its 12-qubit table. Keys 6050 through 6053 originally used six held qubits and keys 7040 through 7043 used seven. These are **different states**. We test both cuts of each same state before also checking every placement.

For original size $h$ the generator is NumPy PCG64 seeded by $1000h+10(11-h)+s$, $0\le s<4$. Draw 4,096 real standard normals and then as many imaginary ones. Normalize the complex vector and designate axis $h$ in zero-based tensor order as the new qubit. We treat the recorded binary coordinates as exact dyadics followed by exact normalization. The replay prints the SHA-256 digest of the eight floating arrays in key order with the new axis last, C order, little-endian complex binary64 pairs. A different numerical environment may generate different coordinates. The checks apply to the streams they actually test.

The original mean Bell scores of 0.799 and 0.952 agree with these independent optima.

| Original held size | Certified interval for the four-state mean |
|---|---:|
| Six | 0.799332 to 0.799334 |
| Seven | 0.952332 to 0.952333 |

The original default cuts keep the first eligible wires in order. The short replay checks sixteen optima, two per state. The exhaustive option `python witness.py --all` also checks all 6,336 placements at the boundary. The calculation uses neither the original alternating decoder search nor a semidefinite programming library.

## 2 · Matching a decoder to an upper bound

Write the amplitude array as $P=[P_0\ P_1]$ with rows on the held space of dimension $m$, columns in each block on the inaccessible rest of dimension $e$, and block index on the new qubit. Let $`r=\|P\|_F`$ before exact normalization. For a matrix $L$ with $e$ rows write $K(L)=[P_0 L\ P_1 L]$. The exact optimum is

```math
 F_*=\max_{\|L\|_F=1}\frac{\|K(L)\|_1^2}{2r^2},
```

where the subscript one denotes the sum of singular values. To see this, represent a channel by an isometry $U$ from the held space to a qubit and a discarded register of size $j$. The Bell projection leaves amplitudes proportional to $`\sum_{x,i} U_{xk,i}(P_x)_{ia}`$ on discarded index $k$ and rest index $a$. Taking the norm is equivalent to contracting against an arbitrary unit vector with coefficients $L_{ak}$. Maximizing the resulting $|\mathrm{Tr}(U K(L))|$ gives the trace norm by the singular value decomposition. One may enlarge $j$ to complete any unused directions of the isometry. The singular values depend only on $LL^\dagger$, so a square $L$ with zero padding if needed suffices.

Every $L$ and every contraction $W$ give the lower bound

```math
 F_*\ \ge\
 \frac{|\mathrm{Re}\,\mathrm{Tr}(W^\dagger K(L))|^2}
 {2r^2\|L\|_F^2}.
```

For an upper bound choose a factorization $P=C[D_0\ D_1]+\Delta$ and put $H=D_0^\dagger D_0+D_1^\dagger D_1$. Then

```math
 \sqrt{F_*}\ \le\
 \frac{\|C\|_F\sqrt{\lambda_{\max}(H)}}{\sqrt2\,r}
 +\frac{\|\Delta\|_F}{r}.
```

Indeed the nuclear norm of a product is at most the product of Frobenius norms. Apply this first to $C[D_0 L\ D_1 L]$ and then to $\Delta(I_2\otimes L)$. This upper bound covers all channels. For zero residual it is also the positive dual witness $Y=\lambda_{\max}(H)CC^\dagger/(2r^2)$. Stacking the two $D_x$ vertically gives squared operator norm $\lambda_{\max}(H)$, so $I_2\otimes Y$ dominates half the normalized new-and-held density in new-first order.

**Search and checks.** Start with $Z=I_e/e$, let $L=\sqrt Z$, and write $K(L)=U\Sigma V^\dagger$ in thin form. Propose $W=UV^\dagger$, $C=U\sqrt\Sigma$ and $D=\Sigma^{-1/2}U^\dagger P$. Update $Z$ to $`LHL^\dagger/\mathrm{Tr}\,\Sigma`$. Stop near scalar $H$ or at 240 steps. No convergence or rank assumption enters the certificates.

The short check uses arbitrary-precision integers on grid $2^{-90}$ for the input coordinates, verifying exact representation and $|r^2-1|<10^{-13}$. Round the witnesses to grid $10^{-14}$. Check $`\|W^\dagger W-I\|_F<10^{-11}`$ and divide the squared lower estimate by $1+10^{-11}$. Check $`\|\Delta\|_F<10^{-11}`$ and $`\|H-I\mathrm{Tr}(H)/e\|_F<10^{-8}`$. Use the scalar mean plus $10^{-8}$ as an eigenvalue upper bound. The squared main term in the upper estimate is below one, so adding $10^{-10}$ covers the residual after squaring. Each resulting interval has width below $10^{-7}$ before outward printing.

## 3 · Screening every placement

A cheaper upper test suffices for six. Write $\rho$ for the reduced state on held and new. If $\Gamma$ transposes only the new qubit, then

```math
 F_* \le \tfrac12\|\rho^\Gamma\|_1 .
```

Indeed the Bell projector becomes half a swap under that transpose. The decoder commutes with the transpose on the untouched qubit. A trace-preserving positive map contracts the trace norm on Hermitian inputs by splitting into positive and negative parts. The same bound applies to unnormalized inputs with the score scaled by their squared norm.

Round the normalized floating coordinates to grid $2^{-20}$. Their vector distance from the exactly normalized input is below $4.4\cdot10^{-5}$ by the 8,192 real coordinates and the norm check. Any success effect has norm at most one, so allow $10^{-4}$ in probability for this rounding in either direction.

* For each six, use the eigensystem only to propose a signed factorization $\rho^\Gamma\approx C J C^\dagger$ with diagonal signs of magnitude at most one. Verify the Frobenius residual is at most $10^{-5}$. The trace norm is at most $`\|C\|_F^2+\sqrt{128}\,10^{-5}`$.
* For each seven, take the uniform trial $L=I_{16}/4$ in section 2. Propose the thin polar frame $W$ of the rounded $P$. Check its column Gram error is at most $10^{-4}$ in Frobenius norm. The lower score before input rounding allowance is $`(\mathrm{Re}\,\mathrm{Tr}\, W^\dagger P)^2/[32(1+10^{-4})]`$.

Both checks use signed 64-bit integer products. With $S=2^{20}$ the entries entering a complex Gram product have parts bounded by $S$. Each real accumulation is at most $256S^2$. The checked residual parts are bounded by $8S$ before squaring. Even $2\cdot128^2(8S)^2=2^{61}$ fits. The remaining squared scalar and rational comparisons use unbounded integers. This separates the numerical search for witnesses from the arithmetic that verifies the crossing.
