[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Thermal.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What must be spent to use the same reader again?

[Alternating measurements](../Inside-Matter/Renewal.md) · [Earlier reset calculation](../Internal-Paths/Ledger.md) · [Calculation](../../collection/Inside-Cycles/thermal.py) · [Numerical results](../../collection/Inside-Cycles/thermal.txt)

In the three-colour example the reader can restore its singlet and keep the exact count. How much else must it clear? If the only outside record is the count, the answer can be **zero**. If someone outside can reconstruct individual agreement bits with 1% mean error, at least **181.96 bits** of entropy remain to be removed from the tape. The count statistics are identical in the two cases.

The [earlier calculation](../Internal-Paths/Ledger.md) priced a dephased comparison using the spectrum left inside the reader. Here we ask a different question. Can we bound that spectrum's entropy by what a second observer can recover, even if the outside records are correlated? The [optical return pulse](../Finite-Memory/Cycle.md) concerns restoration of a field observable and supplies no thermal reset in this argument.

## 1. A bound from what the outside can read

Let $X$ be the string of $N$ agreement bits and $K$ their sum. The previous answer starts at yes, so the raw answer tape and $X$ determine each other. Work first at fixed $n$. The [stream theorem](../../collection/Inside-Matter/Stream.lean) gives independent agreements with probability $p=1/n^2$. Thus

$$
P_k=\binom Nk p^k(1-p)^{N-k},\qquad
H(X\mid K)=\sum_kP_k\log_2\binom Nk=Nh_2(p)-H(K).
$$

Use bits throughout. $H$ denotes Shannon entropy, $S$ von Neumann entropy and $h_2$ binary entropy. The source after an even prefix depends only on the last answer, fixed by the parity of $K$. It need not retain any information about order within the count. Assume any other accessible record of that order is included in the tape $W$ to be reset.

**Observation model.** The count is already classical and will be retained. At each $k$ let the tape and the inaccessible exterior $E$ have conditional pure state

```math
|\Psi_k\rangle=\sum_{x:\,K(x)=k}\sqrt{P(x\mid k)}\,
e^{i\phi_x}|x\rangle_W |e_x\rangle_E.
```

The vectors $|e_x\rangle$ are normalized and otherwise arbitrary. A purification of any initially mixed exterior can be included there. No independent scattering, orthogonal traces or assumptions on the phases are needed. $W$ may include other internal registers in orthogonal branch vectors. This model requires that the alternatives remain distinguishable on the inside before compression. It excludes a machine that has already disposed of its tape for free.

Imagine reading the tape in its string basis. In that ensemble the exterior is in a pure state for each string. Therefore

$$
\boxed{S(W\mid K)=S(E\mid K)=I(X:E\mid K).}
$$

The first equality holds separately in each pure bipartite state. The second uses $S(E\mid X,K)=0$. Here $X$ in the mutual information is a *classical* string label. The entropy on the left is evaluated before making an extra copy.

Suppose for each $i$ there exists an outside measurement, with the count supplied, that guesses $X_i$ with error $e_i$. Different guesses may use incompatible measurements. Write $\bar e=N^{-1}\sum_i e_i$. Then

```math
\boxed{S(W\mid K)\ \ge\
\max\{0,H(X\mid K)-N h_2(\bar e)\}.}
```

Indeed $H(X\mid E,K)\le\sum_i H(X_i\mid E,K)$ by [strong subadditivity](https://www.numdam.org/article/RCP25_1973__19__A5_0.pdf). Measuring can only lose information. Given a guessed bit, its binary error flag determines the true bit. Hence each conditional entropy is at most $h_2(e_i)$. Concavity completes the proof. This is the entropy argument behind [quantum random access bounds](https://arxiv.org/abs/quant-ph/9904093), applied to the part left after retaining the count. The argument also works with correlated strings if one uses their actual $H(X\mid K)$.

**Two endpoints.** If the exterior holds perfect copies of all answers, different strings have orthogonal exterior states and equality holds at $H(X\mid K)$. If it learns only $K$, all $|e_x\rangle$ in each sector can be identical. Then $W$ is pure given $K$. With known branch phases in the ideal stream, a count-controlled rotation clears it. No entropy needs to leave during that rotation. Likewise, if every bit repeats a single random bit, the count determines the entire tape. Those marginal probabilities can look right while independence and the promised decision accuracy fail.

### Rare but complete outside records

There is a second regime where bitwise guesses can be poor. Suppose the exterior can recover the *whole* string without error or declare an erasure, succeeding with probability at least $t$ **at every count**. On failure the residual uncertainty at count $k$ cannot exceed $\log_2 D_k$ for $D_k=\binom Nk$. On success it vanishes. Since the strings within each count are uniform,

$$
S(W\mid K)\ \ge\ t H(X\mid K)\ \ge\ t[Nh_2(p)-\log_2(N+1)].
$$

A fixed positive probability of a readable history forces a cost growing linearly in the number of questions at fixed $`0<p<1`$. This conclusion needs neither a fresh exterior for each question nor a large success probability. An overall success rate concentrated on rare, easily guessed counts would require the more general bound $\sum_k P_k t_k\log_2 D_k$ with the actual conditional rates $t_k$.

The leading coefficient is sharp. Take $|e_x\rangle=\sqrt{1-t}|\emptyset\rangle+\sqrt{t}|x\rangle$ with mutually orthogonal labels and a distinct empty label. Reading these labels succeeds with probability $t$. Each conditional tape is the mixture of a pure state and $I/D_k$ with weights $1-t,t$. The eigenvalues are $1-t+t/D_k$ once and $t/D_k$ another $D_k-1$ times. The entropy lies between $t H(X\mid K)$ and $t H(X\mid K)+h_2(t)$ after averaging, by concavity and the entropy bound for a binary mixture.

For three colours and $`t=1\%`$, the guaranteed cost is 2.1767 bits and this model gives 2.2575 bits. Here 1% is the chance of retrieving the entire order. The 181.96-bit figure above uses 1% **error per bit**, a much stronger outside record.

## 2. When does the entropy require a physical payment?

Start the reset with an independent thermal bath $B$ at $T>0$, initial state $\gamma_B$, and an independent reserve $R$ of low-entropy memory. Include all other working registers in the accounting. Take the reset to be a unitary on $A=KWR$ and $B$, with no access to $E$. Return the count unchanged. Let $Q$ be heat **into** the bath and $\Delta S_R$ the reserve's final entropy minus its initial entropy. Entropies and relative entropies below use base two.

The [Reeb–Wolf equality, theorem 3](https://arxiv.org/pdf/1306.4352#page=9) gives

$$
\frac{Q}{k_BT\ln2}
=S(A)-S(A')+I(A':B')+D(\rho_{B'}\Vert\gamma_B).
$$

It follows by conservation of joint entropy and the Gibbs formula for $\log\gamma_B$. The bath must initially be independent of the accessible system. The correlations with the unavailable exterior are allowed because the reset acts on the reduced state. Subadditivity at the end gives

$$
\boxed{\frac{Q}{k_BT\ln2}+\Delta S_R
\ \ge\ S(W\mid K)-S(W'\mid K').}
$$

An exact blank has zero final entropy. If a blank test fails with probability at most $\epsilon\le1/2$ in a $d$-dimensional workspace, the residual term is at most $h_2(\epsilon)+\epsilon\log_2(d-1)$ by dephasing into the blank and its complement and maximizing entropy there. This penalty matters for a large tape. The inequalities give necessities. They do not guarantee exact purification by a finite, full-rank bath, which can be impossible by rank conservation.

This locates the required supply of order. An isolated, reversible reader with no heat sink and a fixed reserve of $b$ initially pure bits can absorb at most $b$ bits of entropy. For $J$ independent batches at fixed $n$, with independent exterior records across batches, the conditional entropies add, even allowing one joint reset with all counts available. Exact clearing therefore needs $b\ge J S(W\mid K)$ under those assumptions. If a readable exterior or another copy is returned to the apparatus, one can clear a duplicate reversibly. A cost assigned to every copy would double count the same record. See [erasure with side information](https://arxiv.org/abs/1009.1630).

## 3. A finite memory budget

For an entirely dephased prefix, retain $K$ and allow a unitary within each count sector and a pure $b$-bit reserve that can be spent. No bath or further side information is used. Conditional on $k$, $D_k=\binom Nk$ equal eigenvalues occupy the input support. The output subspace with a blank tape has $2^b$ slots. Filling the slots proves the sharp success probability

$$
P_{\rm blank}(b)=\sum_k P_k\min(1,2^b/D_k).
$$

A permutation attaining it is independent of $n$. Exact success requires **438 pure bits** for $N=442$, even though many of the corresponding strings are rare. If partial coherence survives, sum the largest $2^b$ conditional eigenvalues instead. The upper bound follows by writing the blank projection in the input eigenbasis. Its diagonal lies in $[0,1]$ and sums to its rank. A rotation of the highest-weight eigenvectors attains the bound when the conditional states are known.

| $n$ | Full dephased prefix | Readable count | Clear prefix keeping count | Lower bound at 1% outside error | Pure bits for 99% blank success with full dephasing |
|---|---:|---:|---:|---:|---:|
| 2 | 358.585 | 5.233 | 353.352 | 317.641 | 383 |
| 3 | 222.440 | 4.769 | 217.671 | 181.960 | 262 |
| 4 | 149.082 | 4.391 | 144.691 | 108.981 | 189 |

The first four numerical columns are entropies in bits or bounds on them. The last is an integer capacity checked against 99% by exact arithmetic. The same 383-bit policy covers all three alternatives at that threshold. Reset error is a separate risk from inference error.

### Including the restoration deadline

The [516-question plan](../Inside-Matter/Renewal.md) appends at most $m=37$ recovery rounds if $K$ is odd. Put $u=[1-(1-2p)^N]/2$, $r=2p(1-p)$ and $f=(1-r)^m$. Conditional on an odd count the mean number of extra questions is $2(1-f)/r$. Every question reached contributes $h_2(p)$ bits conditional on the past. Stop decisions are determined by the answers. For a fully recorded, dephased run, retaining $K$ and a timeout flag $F$ even on failure gives

$$
H(\text{transcript})=\big[N+2u(1-f)/r\big]h_2(p),\qquad
H(K,F)=H(K)+u h_2(f).
$$

| $n$ | Mean questions | Full transcript bits | Retained bits | Bits to clear |
|---|---:|---:|---:|---:|
| 2 | 444.667 | 360.748 | 5.233 | 355.515 |
| 3 | 447.061 | 224.987 | 4.771 | 220.216 |
| 4 | 450.449 | 151.932 | 4.431 | 147.501 |

These figures include timeout branches and do not assign a restored source to them. The last column assumes no other available copy of the order or elapsed time. It omits any separate cost of repairing a timed-out source.

## 4. How much did the observer learn?

Choose the unknown $\Theta=n$ uniformly from $`\{2,3,4\}`$ once per batch for this illustration. For the classical prefix, $X$ given $K$ is uniform on its sector for every $n$. Therefore $I(\Theta:X)=I(\Theta:K)$. All of the ordering entropy can be removed without losing classical evidence about the colour size.

The count's marginal entropy is **6.29914 bits**, of which **4.79782** remain uncertain given $n$. It therefore contains **1.50132 bits** about $n$. Keeping only the three-way threshold decision on the prefix retains **1.38633 bits**. If a single $n$ persists across many batches, total information about it never exceeds $\log_2 3$ bits. Independent measurement noise can keep accumulating. Erasing the last readable count locally without side information invokes the same heat bound with its full marginal entropy. With $n$ available as a classical control, use the conditional entropy.

For comparison suppose the apparatus hands out a pure count register with known common phases removed,

```math
|\psi_n\rangle=\sum_k \sqrt{P_k(n)}\,|k\rangle .
```

This assumes no remaining entanglement with a parity flag or source. A readable classical count requires resolving these alternatives. The coherent register has entropy zero at fixed $n$. For the uniform prior the mixture's nonzero spectrum equals that of the three-by-three Gram matrix

$$
G_{ij}=\frac13\left(\sqrt{p_i p_j}+\sqrt{(1-p_i)(1-p_j)}\right)^N.
$$

Its entropy **1.56819 bits** is a [Holevo upper bound](https://www.mathnet.ru/eng/ppi/v9/i3/p3) on information accessible by measurement. The three vectors span exactly three dimensions. Restrict to $k=0,1,2$ and divide rows and columns by their nonzero factors to obtain a Vandermonde matrix in $\sqrt{p_i/(1-p_i)}$. So a fixed isometry can preserve this promised family in **two qubits**, with an inverse for later use. This requires knowledge of the candidate set and the coherent phases. A dephased count has 443 occupied levels. The two descriptions give identical count probabilities and very different reset problems.

Run **python -B thermal.py** with NumPy. The [output](../../collection/Inside-Cycles/thermal.txt) checks the sector sums, the exact integer thresholds, an independent recursion for the recovery entropy and the coherent spectrum. These are model calculations. No heat or exterior readability was measured.
