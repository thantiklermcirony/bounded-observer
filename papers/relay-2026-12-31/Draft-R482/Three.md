# Three untouched carriers recover the missing order in every dimension

**Daniel John Murray · Bounded Observer · R482 · 31 December 2026**

[Main paper](Main.md) · [Lean certificate](Wire.lean) [Qubit companion](Fixed.md) · [Exact check](certificate.py) · [Log](certificate.txt) · [Independent finite simulations](response.py) · [Log](response.txt)

## Statement and access

Use the setup from R481. Let $D\ge2$. Each trial starts with $3+m$ independent maximally mixed $D$-level carriers. Three undergo the product $V=A\otimes B\otimes C$ once. The other $m$ go through unchanged. Before and after this stage, allow permutations and ordinary two-outcome projective swap measurements with Lüders update, including any finite sequence with classical adaptation. Only classical records survive between independent trials. No fresh quantum reference, controlled permutation or repeated stage is available. The triple is drawn independently each trial from the same distribution, unknown to the observer. Fixed triples subjected to arbitrary independent common output rotations are included.

**Claim.** Exactly three untouched carriers are required in the worst case to identify the mean reverse return $K$ from exact probabilities. The same answer holds for $T$, the normalized commutator cost $J$, and the specified memory fidelity $F$. This is a bound on the number of carriers in one trial. It does not assert that the estimator is statistically efficient.

Use the R481 definitions $x=A^\dagger B,y=B^\dagger C,z=C^\dagger A$, $`K=\mathrm{Re}\,\mathrm{Tr}(xzy)`$ and $`T=\mathrm{Re}(\mathrm{Tr}\,x\mathrm{Tr}\,y\mathrm{Tr}\,z)`$. Let $R$ cycle the three active slots, $H=(R+R^\dagger)/2$. Two successive adjacent swap signs on either side, multiplied, give the operator $H$. Indeed the parity-weighted Lüders operation for a swap $S$ is $(SM+MS)/2$ on a state or effect $M$. The two ends together have expectation $(K+T)/(2D^3)$ by the cycle identities in R481. Pair signs separately supply all three squared pair traces. The task is to isolate $T-K$.

## An exact protocol for the missing term

Use three additional slots, numbered 4 through 6. In each row execute the left word from left to right before the unknown stage. Execute the **right word from right to left** after it. Each entry is a pair of slots on which to measure parity. Multiply all reported signs, including repetitions.

| Row | Initial word | Final word shown in reverse chronological order |
|---|---|---|
| 1 | 25 36 15 26 14 | 23 13 36 15 |
| 2 | 35 13 16 24 | 35 34 23 15 36 |
| 3 | 12 23 14 25 26 | 16 36 45 24 34 |

Independently on each side choose a uniformly random relabelling of **only slots 1, 2, 3**, used for every pair on that side. Multiply the product of all signs by the signs of both relabellings. Call the mean in row $j$ by $N_j$. Then

$$
  \mathbb E(T-K)=32D^4(N_1-2N_2+4DN_3).
$$

This is linear and requires no consistent spatial direction between trials. The shared sign convention for the slot labels and the assumed Lüders update are genuine resources. The coefficient growth makes the protocol costly.

## Why the finite certificate proves an identity in D

Expand each weighted measurement as insertion of a transposition on either side of the current permutation, postponing the divisor 2. The first operator starts from identity before the preparation factor $D^{-6}$. The final word acts backwards on identity. Label the two resulting permutations $X,Y$. Connect the three untouched outputs of $X$ to the corresponding inputs of $Y$ and vice versa. Each closed line disconnected from all active ends gives a factor $D$. The remaining wiring is a permutation on six ends. Equivalently the tensor on the active triples is $\sum_{i,j} X_{ij}\otimes Y_{ji}$ for blocks indexed by spectator states. Contract a simple tensor $M\otimes N$ by $\mathrm{Tr}(NVMV^\dagger)$ and extend linearly.

Let $Z_j$ denote the resulting formal permutation sum, averaging with sign over both active relabellings but still omitting powers of two and the factor $D^{-6}$. The finite enumeration in [certificate.py](certificate.py) yields
$$
 Z_1-2Z_2+2DZ_3=-8D^2(R-R^\dagger)\otimes(R-R^\dagger).
$$
It checks equality coefficient by coefficient as a formal polynomial in $D$ for all permutations, with integers only. It makes no assumption of independence in small dimensions. The contraction of the right tensor without its scalar is $2(K-T)$. Restoring the three factors $2^{-9},2^{-9},2^{-10}$ and $D^{-6}$ proves the result. The [Lean calculation](Wire.lean) groups terms by relabelling and certifies the cancellation using the Lean kernel. [Fast.lean](Fast.lean) supplies the normalization and a second certificate for the more efficient [four-row protocol](Cost.md). The physical mapping to swap measurements is given on paper.

## Why two untouched carriers cannot suffice

Draw a common Haar unitary independently on each trial and multiply $A,B,C$ by it on the left, leaving the spectator paths alone. The relative motions and all targets are unchanged in every draw. This is an allowed unknown ensemble.

For any branch of an adaptive experiment the unnormalized input to the stage and the backward effect are real symmetric elements in the span of permutations. Average the latter over this common output rotation. It becomes invariant under arbitrary common active rotations and, separately, arbitrary common spectator rotations, since it was already invariant under simultaneous rotations of all slots. It remains real by conjugation invariance of Haar measure. By the unitary tensor power commutant theorem ([Collins and Śniady, Theorem 2.1 and Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073#page=4)), on at most two spectator factors every invariant operator is in the span of the identity and the swap. Both are real symmetric. Taking a real independent basis on spectators therefore leaves only real symmetric permutation combinations on the active side. These are spanned by
$$
                 I,\ S_{12},\ S_{23},\ S_{13},\ H.
$$
Contracting any such spectator factor against the initial operator likewise gives a real symmetric active invariant. Thus every branch probability follows from the five by five bilinear table $\mathrm{Tr}(YVXV^\dagger)$ on this list, even if measurements are chosen adaptively. Averaging over independent trials cannot expose anything else.

The table depends only on $D$, the three squared pair traces and $K+T$. Identity entries are fixed by traces. For swaps the diagonal is $D$ times the corresponding squared pair trace, and each off-diagonal is $D$. The mixed $H$ and swap entry is the corresponding squared pair trace in either order, by contracting a transposition with a three-cycle. The last entry is $(K+T)/2$.

Here is an explicit indistinguishable pair for **every** $D$. Use $A=I_D$ and let the leading two by two blocks of $B,C$ be those of the original pair in [Fixed.md](Fixed.md), with normalized traces of the three relative blocks $1/2,\pm1/2,1/2$. Complete the remaining $r=D-2$ dimensions by scalar blocks $e^{i\pi/4}I_r$ on $B$ and $e^{3i\pi/4}I_r$ on $C$ in both alternatives. The three complex relative traces in order are
$$
  1+r e^{i\pi/4},\quad \pm 1+ir,\quad 1+r e^{-3i\pi/4}.
$$
Their squared moduli are sign independent. The product of the first and third has real part 1. Thus $T_+-T_-=2$. At the same time $K_+=r$ and $K_-=r+2$, so $K+T$ agrees exactly. The memory scores differ by $1/(D^3-D)$ and the costs $J$ differ by $2/D$. This proves necessity, including for the smaller class of arbitrary common output drift of a fixed triple. In the fixed-frame qubit problem two suffice and one fails, as shown separately. The [fixed-frame obstruction](Static.md) also proves that three are necessary for every $D\ge26$. The exact unrestricted fixed-frame count between 3 and 25 remains open in this draft.

## What the reference supplies

The word “untouched” can be weakened here. Write the trial action as three active motions and the same arbitrary rotation on each of the other carriers. Left multiplication of all outputs by its inverse cancels out of every permutation effect. The other carriers now have identity motion and each active motion is changed on the left by a common unitary. Each target is unchanged. The rotation can even depend on the trial. Thus a group of paths that move together can serve as the reference. If the paths move separately, [compare the two moving sets](Moving.md).

[Fixed qubits and stability](Fixed.md) · [Phase control](Phase.md) · [Complete data under frame averaging](Five.md)
