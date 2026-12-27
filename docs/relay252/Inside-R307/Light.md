[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/Light.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# More of the correlation, less of a Bell pair

Daniel John Murray · Bounded Observer · R307 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R307/light.py) · [Results](../../../papers/relay-2026-12-28/Inside-R307/light.txt) · [Beat](../../../papers/relay-2026-12-28/Inside-R307/ring.py) · [Integer products](../../../papers/relay-2026-12-28/Inside-R307/effect.py)

Give a reader **all** the old light from the eight-site model. A new piece comes out. How well can the reader supply its partner?

After 12 or 16 old packets, **no input state and no deterministic decoder can reach 90% Bell fidelity**. The new piece is too rarely occupied. Even giving the reader everything except the new piece would leave this obstruction in place.

For four specified starts, a different target passes 90% in every case. Ask the reader to recover the purification of the new piece with its actual occupation probabilities. A coherent reader can do it. A reader with only classical notes and no retained entanglement cannot.

| Old packets | Mean occupation of next packet | Normalized mutual information | Best Bell probability | Best own-purification probability |
|---:|---:|---:|---:|---:|
| 12 | 0.09746 | 0.77251–0.77252 | 0.71138–0.71141 | 0.92927–0.92930 |
| 16 | 0.05820 | 0.80861–0.80862 | 0.68103–0.68106 | 0.95757–0.95760 |

These are means of four separately evaluated known starts, with occupation rounded. The three changes of direction hold for **each** start. The share of correlation grows, the best Bell probability falls and recovery of the actual purification improves. The [individual intervals](../../../papers/relay-2026-12-28/Inside-R307/light.txt) include the numerical margins derived below.

## 1 · Same dynamics, three questions

Four occupied sites among eight give 70 input states in the occupation basis. In each weight sector one beat applies

$$
U=(e^{-iH}e^{-iK})^8.
$$

Hops in $H$ to empty sites at ring distances one and two have amplitudes 1 and $3/5$, without exchange signs. Its diagonal sums $4/5$ times the fractional parts of the square roots of the first eight primes at occupied positions. The diagonal $K$ charges $13/10$ per occupied nearest-neighbor bond. After each beat the port swaps its occupation with a fresh empty packet. Ports run from zero to seven and repeat. No packet returns.

The parallel reader study specifies starts 0, 17, 33 and 52 in zero-based lexicographic order of the increasing four-site lists. We use its full-old-light comparison. After $n$ old packets $A$, the new piece $B$ is **packet $n+1$**. Let $C$ be the seven remaining sites with the newly emptied port omitted. For each known pure start, $ABC$ is pure. We reduce the state to $BC$ without enumerating or measuring prior histories.

Fixed total occupation makes $\rho_B=\mathrm{diag}(1-p,p)$. With entropies in bits the normalized share in the reader study is

$$
J=\frac{I(A:B)}{2S(B)}
=\frac12+\frac{S(BC)-S(C)}{2h_2(p)} .
$$

It compares the mutual information with what all of $AC$ has about $B$. This ratio requires $`0<p<1`$. It does not itself specify a measurement or a success probability.

For the other two questions, the reader applies any trace-preserving channel $A\to D$ producing one qubit. The test is projection of $BD$ onto

$$
|\phi_\tau\rangle=\sqrt{1-\tau}|00\rangle+\sqrt{\tau}|11\rangle .
$$

Use $\tau=1/2$ for Bell and $\tau=p$ for the piece's own purification. All trials count. We allow different decoders for the two tests and for each known start. No limit on their complexity is imposed. The decoder has no access to $B$ or $C$.

## 2 · A limit no larger reader can lift

For any output on $BD$, the populations of $00$ and $11$ are at most $1-p$ and $p$. Positivity bounds their coherence by the geometric mean. The pass probability therefore satisfies

$$
F_\tau\le\left(\sqrt{(1-\tau)(1-p)}+\sqrt{\tau p}\right)^2.
$$

This is tight given only the marginal, by the pure state $\phi_p$. Thus $J=1$ is compatible with Bell probability arbitrarily close to $1/2$ as $p$ tends to zero. A raw Bell probability of at least 0.9 requires $0.2\le p\le0.8$.

The occupation effect $E$ on the original weight-four input gives $p=\mathrm{Tr}(E\rho)$. The integer calculation bounds its largest eigenvalue by exhibiting a positive factor for a scalar multiple of identity minus $E$.

| Packet | Occupation strictly below | Bell probability strictly below |
|---:|---:|---:|
| 13 | 0.193090001 | 0.894724 |
| 17 | 0.118000001 | 0.822609 |

These upper bounds include arbitrary initial superpositions, mixtures and inputs entangled with a reference. They apply to any local processing of the old light that leaves the marginal of $B$ unchanged. Selecting only successful runs would change the question. For example, if a flagged branch gives an exact Bell pair with probability $s$ of that flag, its contribution to the total occupation is $s/2$, so $s\le2p$.

**A second limit concerns classical notes.** If the final state of $BD$ is separable, then $\rho_{BD}\le\rho_B\otimes I_D$ by applying $\rho_D^{(k)}\le I_D$ to each product term. Consequently

$$
F_{1/2}\le 1/2,\qquad F_p\le(1-p)^2+p^2 .
$$

The eight named cases have $`0.054<p<0.101`$, so the second bound is below 0.898. This includes measuring all old light and preparing $D$ solely from the classical answer. As $p$ becomes very small even a fixed empty output can pass the own-purification test with probability $(1-p)^2$. That is why its classical benchmark matters.

## 3 · Recover the optimum from the smaller side

Let $M=\rho_{BC}$, $\Gamma=\mathrm{diag}(\sqrt{1-\tau},\sqrt\tau)\otimes I_C$ and factor

$$
T^\dagger T=\Gamma M\Gamma,\qquad T=[T_0\ T_1].
$$

If the pure state amplitudes are $\psi_{abc}$, use $`T_b[a,c]=\sqrt{\Pr_{\phi_\tau}(b)}\,\overline{\psi_{abc}}`$. Any factor works because factors with equal column Grams are related by a row isometry after zero padding. Extra zero rows can be ignored or the decoder can be extended on them using extra workspace.

Write a decoding isometry as $|a\rangle\mapsto\sum_{b,j}D_b[a,j]|b,j\rangle$, discarding $j$ after decoding. Its row condition is $\sum_b D_bD_b^\dagger=I$. Every channel is covered by including the Kraus index in $j$. Projecting onto $\phi_\tau$ gives the objective

```math
F(T,D)=\left\|T_0^\dagger D_0+T_1^\dagger D_1\right\|_F^2.
```

Any row contraction also gives a lower bound since new columns can complete it to an isometry and only add squared amplitudes. Stack the blocks vertically as $\mathcal T$ and $\mathcal D$. A Hermitian matrix $Y$ satisfying

$$
I_2\otimes Y\ \ge\ \mathcal T\mathcal T^\dagger
$$

gives the upper bound $`\mathrm{Tr}\,Y`$. Multiply the inequality on both sides by the decoder and its adjoint and take the trace. This covers arbitrary workspace. The proof needs no assumption about convergence of a numerical optimization.

**Finding the witnesses.** For a trial density $S$ on $C$ put $Z=\sum_b T_b S T_b^\dagger$ and $G=\sum_b T_b^\dagger Z^{-1/2}T_b$. When $Z$ is invertible, $Y=\lambda_{\max}(G)\sqrt Z$ satisfies the upper test by factoring out the square root of the proposed upper matrix. For a lower proposal use the row polar factor of $[T_0\sqrt S\ T_1\sqrt S]$. The search starts at normalized identity and iterates $S\mapsto GSG/\mathrm{Tr}(GSG)$ with a small identity admixture. The final matrix checks stand independently of the route to those proposals.

**Blocks.** A row of $T$ has total remaining weight $w$ on $BC$. Its columns with $b=0,1$ have body weights $w,w-1$. The lower proposal uses the same pattern for its discarded columns. The dual uses weight-diagonal $Y$. In the vertical stack the rows sharing body weight $g$ come from $b=0,w=g$ and $b=1,w=g+1$. The matrix checks therefore split into small blocks. The isolated $b=1,w=0$ row of the stack is zero and its scalar upper bound is checked separately. No symmetry restriction on a competing decoder enters the upper proof.

**A conserving implementation.** The lower bounds also work if the laboratory must conserve total occupation, given one extra occupied site, ample empty sites and arbitrary neutral workspace. Use the opposite encoding for the output qubit. Logical $b$ on $D$ has physical occupation $1-b$, so both target terms have total occupation one on $BD$. A row from weight $w$ corresponds to $4-w$ old particles. Give a discarded column of index weight $g=w-b$ physical occupation $4-g$. Then

$$
(4-w)+1=(1-b)+(4-g).
$$

The row-coordinate changes in the proof and in the error estimate can be taken separately at each $w$ since both column Grams split by this weight. Zero rows can be supplied using neutral labels. Complete a contraction in sector $w$ on fresh columns with $b=0$ and $g=w$. The resulting isometry extends to a unitary by completing orthonormal bases in each fixed total sector. No superposition of auxiliary charges is needed. Requiring the same physical occupation convention on both qubits while keeping the displayed logical target would instead put its two terms in distinct charge sectors.

## 4 · Error accounting for the replay

The numerical searches propose data. All decisive residuals use integers. The following margins refer to the supplied model and the specified tests.

### Propagating the states and effects

All dynamical entries are integer pairs divided by $Q=10^{30}$. A rounded matrix product of dimension at most 70 costs at most $r_0=140/Q$ in operator norm by Frobenius norm. The six base-$`10^6`$ limbs in [effect.py](../../../papers/relay-2026-12-28/Inside-R307/effect.py) implement the same flooring, including signed entries. Each digit convolution has absolute bound $2\cdot6\cdot70\cdot10^{12}$ before carries. The carry remains below $10^9$. The leading digit magnitudes are checked. Products of proposals on the $10^{-15}$ grid are exact on this scale.

For the beat in [ring.py](../../../papers/relay-2026-12-28/Inside-R307/ring.py), the field rounding costs at most $8/Q$. The checked row sums put the generators divided by 32 within norm $1/2$. Through degree 24 the exponential tail is below $e^{1/2}2^{-25}/25!<1/Q$. The term recurrence propagates rounding error by at most half the preceding error plus $r_0$. Summing gives error below $7000/Q$ before five squarings. With the product of the two exponentials and three further squarings, using $e'\le3e+r_0$ for squaring approximate contractions, the beat error is below $\delta=2\cdot10^{-21}$.

Backward propagation starts with the occupied-port projection. At each earlier port take a direct sum of the empty and occupied compressions, using the sector of weight one less after an emission, and conjugate by the beat. This propagates errors in operator norm. For forward propagation start from the named projector, conjugate by the beat and trace out the old port. This trace and relabeling contract trace norm, also for non-Hermitian errors by duality with the operator norm. Keep the last port to form $M$. No earlier branch is selected.

In both directions a conservative recurrence is

$$
e'\le(1+\delta)^2 e+(2+\delta)(\delta+163r_0).
$$

Here 163 is the sum of the five weight-sector dimensions and converts product errors to trace norm in the forward calculation. At most 17 beats and the final Hermitian rounding of the effect give errors below $10^{-19}$. For the scalar bounds $u=0.19309,0.118$ the proposed factor $L$ satisfies $`\|uI-\widehat E-LL^\dagger\|_F<10^{-10}`$. Adding $10^{-9}$ to $u$ suffices. Squared rational comparisons check both Bell bounds.

### Information intervals

For each block of $M$ and of $`C=\mathrm{Tr}_B M`$ the proposed eigenbasis $V$ and diagonal $\Delta$ in $[0,1]$ pass Gram and eigen-equation Frobenius residuals below $10^{-12}$, with at most $r_0$ extra for product flooring. Moving $V$ to its polar unitary costs at most $10^{-12}$ in operator norm. Replacing the state by its true value then gives spectral error below $10^{-11}$ by the variational principle. The binary spectrum uses the effect diagonal.

For $f(x)=-x\log_2 x$ and $|x-y|\le10^{-11}$ in the unit interval, concavity bounds the change by $f(10^{-11})<3.7\cdot10^{-10}$ using the two end intervals. The replay normalizes each nonzero proposed eigenvalue by powers of two into $[1,2)$, then extracts 42 log digits by squaring and dividing by two whenever the square reaches two. Flooring in units $1/Q$ changes each normalized log by at most $2/Q$, with errors weighted by $2^{-j}$ when reconstructing the original log. The remaining log is below one before its $2^{-42}$ scaling. This gives term evaluation error below $2^{-41}$. Even counting 256 entries, $10^{-7}$ bits covers each entropy. Interval division gives the displayed shares.

### Decoding intervals

The calculation checks the following statements on the rounded witnesses.

1. The proposed diagonal amplitudes $\widehat\Gamma$ are positive and their squares agree with the target probabilities to $10^{-13}$ against the computed occupation or exact fair target. Both probabilities exceed 0.039. The true amplitude error is below $5.2\cdot10^{-13}$.
2. The rounded factor $\widehat T$ passes $`\|\widehat T^\dagger\widehat T-\widehat\Gamma\widehat M\widehat\Gamma\|_F^2<10^{-25}`$. Converting by $\sqrt{256}=16$, including the state and target errors, puts the Gram discrepancy from $\Gamma M\Gamma$ below $7\cdot10^{-12}$ in trace norm.
3. The row Gram of the proposed decoder differs from identity by less than $10^{-11}$ in operator norm by the separate block checks. Divide the proposed squared score by $1+10^{-11}$ for a contraction lower bound. For each dual block the slack differs from a positive Gram by less than $10^{-9}$ in Frobenius norm. Add $10^{-9}I$ to $Y$, paying at most $163\cdot10^{-9}$ on its trace.

To transfer the factor test, choose positive square roots of both column Grams after changing row coordinates. For positive $P,Q'$ one has $`\|\sqrt P-\sqrt{Q'}\|_F^2\le\|P-Q'\|_1`$. Indeed in an eigenbasis of the root difference, the diagonal of $P-Q'$ is the eigenvalue times the corresponding diagonal of the root sum. The latter dominates the absolute eigenvalue. Sum absolute diagonal entries. Thus the two factors can be aligned within $\sqrt{7\cdot10^{-12}}$ in Frobenius norm. The square root of the optimum changes by at most $\sqrt2$ times this since the stacked decoder has operator norm at most $\sqrt2$. The true pass probability is at most one, so $10^{-5}$ covers the change of **squared** score in both directions. The final endpoints round outward.

These are finite-model bounds on what a reader can extract. They supply no spacetime dynamics, energy budget or independent observation of a physical horizon.
