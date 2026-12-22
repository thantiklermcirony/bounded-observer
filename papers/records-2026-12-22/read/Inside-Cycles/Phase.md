[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Phase.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Count the colours and return the reference

[Earlier measurement protocol](../Inside-Matter/Renewal.md) · [Singlet algebra](../../collection/Inside-Matter/Reuse.lean) · [Exact certificate and simulation](../../collection/Inside-Cycles/phase.py) · [Results](../../collection/Inside-Cycles/phase.txt)

A reader that can keep rival histories coherent can ask a different question of the same three modes. It lets the two singlet reflections rotate the state, then compares a superposition of rotation counts. **Under the promise of two, three or four colours, 32 controlled singlet reflections suffice to identify the count exactly and give back the original state, including its outside correlations.** Four clock qubits suffice for the comparison and output label in the query model.

There is also a test of the promise. With one extra reflection per run and three matching results required, every other positive integer has less than a 4% chance of being reported as one of the three. This version costs at most 99 controlled reflections. An inconclusive run may require separate restoration.

The [earlier 516-question guarantee](../Inside-Matter/Renewal.md) uses projective measurements and a deadline. Coherent controlled reflections are a stronger resource. Counting queries does not establish a speedup in laboratory time. The construction uses the rotation underlying [amplitude estimation](https://arxiv.org/abs/quant-ph/0005055) and the idea of [perfect finite discrimination of unitaries](https://arxiv.org/abs/quant-ph/0601150). The weights, abbreviated reversal, bounds and failure test below concern this specific singlet problem.

## 1. The plane shared by every input

At one site place carrier 1, conjugate 2 and carrier 3 in distinguishable modes. Let $A$ project pair 23 onto its singlet and $B$ do the same for 12. The three-mode state $U$ starts with 23 in their singlet and an arbitrary incoming state $X$ on 1, possibly entangled with external systems. Write $V$ for the alternative placement with 12 in their singlet and $X$ on 3. The [two contractions](../../collection/Inside-Matter/Stream.lean) give $AU=U$, $AV=aU$, $BU=aV$, $BV=V$ with $a=1/n$. For $n>1$ put $D=(aU-V)/\sqrt{1-a^2}$, choosing a convenient sign. $U,D$ are orthogonal copies of the input with the same Gram matrix as $X$. The matrices below act on the copy index alone.

With $R_A=2A-I$, $R_B=2B-I$, define $R=-R_B R_A$. In the ordered basis $U,D$,

```math
R_A=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
R=\begin{pmatrix}\cos\theta_n&-\sin\theta_n\\
\sin\theta_n&\cos\theta_n\end{pmatrix},\qquad
\theta_n=2\arcsin(1/n).
```

Indeed $B$ projects along $(a,-\sqrt{1-a^2})$. A controlled minus sign in $R$ matters and is a known clock phase. At $n=1$ use $R=-I$ on the input, equivalent to $\theta_1=\pi$ with zero sine.

**Access assumed.** Each reflection can be applied coherently conditional on a specified subset of clock states, without leaking which pair or which outcome to the environment. The projectors commute with the common local gauge action. One may obtain a reflection from a reversible singlet flag flip by using its negative flip eigenstate and a known sign. An irreversible yes/no detector alone does not give that access. The input device supplies the physical singlet and its tests. No gate takes the unknown value of $n$ as a parameter. The clock is designed for the three stated alternatives.

## 2. The clock compares seven lengths

Use the absolute lengths and probabilities below, splitting each positive length equally between its two signs. This gives thirteen occupied clock states. The displayed probabilities are rounded. The linear system below specifies them exactly.

| $k$ | 0 | 5 | 6 | 8 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $w_k$ | .109016605 | .252707276 | .061092693 | .112376616 | .085528162 | .084002110 | .295276538 |

Prepare clock amplitudes $\sqrt{p_t}$ where $p_0=w_0$ and $p_{\pm k}=w_k/2$. Apply $R^t$ to the input on clock branch $t$. The resulting state is

```math
C_n\otimes U + S_n\otimes D,\qquad
(C_n)_t=\sqrt{p_t}\cos(t\theta_n),\quad
(S_n)_t=\sqrt{p_t}\sin(t\theta_n).
```

All cosine vectors are orthogonal to all sine vectors by parity. Choose the weights so that **the three cosine vectors are mutually orthogonal and the three sine vectors are mutually orthogonal**. These conditions separate both possible eigenphase signs. Put

$$
x_i=1-2/i^2,\quad c_i(k)=\cos(k\theta_i),\quad
s_i(k)=\sin(k\theta_i)/\sin\theta_i .
$$

Generate $c_i,s_i$ from $(1,x_i)$ and $(0,1)$ respectively using $f(k+2)=2x_i f(k+1)-f(k)$. Define $v(k)$ by concatenating the two entries $c_i(k)c_j(k),s_i(k)s_j(k)$ for each pair $(2,3),(2,4),(3,4)$ in that order. Solve

$$
\sum_k w_k=1,\qquad \sum_k w_k v(k)=0 .
$$

This is a seven by seven **rational** system. The [certificate](../../collection/Inside-Cycles/phase.py) solves it by elimination and checks strict positivity, unit sum and all six orthogonality equations exactly.

## 3. Undo two rotations instead of fourteen

The clock can separate the labels at this point. Measuring the label alone can leave the input entangled with the clock. To recover it cheaply, replace each clock pattern by a shorter one **of the same two squared norms**.

For each candidate $i$, put $`a_i=\|C_i\|^2`$, $`b_i=\|S_i\|^2`$ and $q_i=b_i/\sin^2(2\theta_i)$. All three $q_i$ lie strictly between zero and one. Their values in order are approximately 0.74436, 0.23557 and 0.43772. In a separate three-slot block for each candidate, use short signed times $0,+2,-2$ with probabilities $1-q_i,q_i/2,q_i/2$. Denote the corresponding cosine and sine vectors by $`C'_i,S'_i`$. Their squared norms are $a_i,b_i$ by construction.

One fixed clock unitary maps the six long vectors to these six short vectors. Its action on their span is explicitly

```math
\sum_{i=2}^4 \left(
\frac{|C'_i\rangle\langle C_i|}{a_i}+
\frac{|S'_i\rangle\langle S_i|}{b_i}\right).
```

Equal Gram matrices make this an isometry. Map the seven orthogonal remaining directions of the occupied input clock to seven reject slots, then complete to a unitary on sixteen levels. The unused three input levels go to the remaining three output directions. No incoming-state information enters this map.

On a promised input $i$ the clock now occupies block $i$ exactly, in the state produced by starting with the short clock and rotating the source conditionally by its signed times. Apply the inverse of that short circuit simultaneously in the three blocks. Rotate the short initial clock vector of each block to its designated output slot. The output is **the label $i$ tensored with $U$**, so the reference and every external correlation have been restored. A purification gives the same conclusion for mixed incoming states.

### Query accounting

For maximum absolute length $K$, apply $-R_B$ on nonzero branches, then $R_A,-R_B$ for each subsequent active step up to $K$. This omits a first $R_A$ acting trivially on $U$. Finish with $R_A$ on negative branches because $R_A R R_A=R^{-1}$. The cost is $K$ calls to each reflection, with a prescribed clock predicate at each call. Run the adjoint of this sequence on the short blocks. Thus $28+4=32$ calls suffice under the promise. The clock preparation, clock-only unitaries, coherent predicates and final readout also have physical costs. Four qubits count the clock space, excluding a controller, any decomposition ancillas and the carriers.

### A lower bound for this design

Consider the class that prepares a superposition of signed integer times of radius $K$, maps the clock alone to disjoint candidate blocks with shorter time patterns of radius $J$, then reverses those patterns. Necessarily the six cross-candidate cosine and sine inner products vanish as above, even for asymmetric sign weights. The squared norms of the sine vectors must be reproducible with the short patterns. **The minimum $K+J$ in this class is 16.**

* For $0\le k\le13$, the dot product of $v(k)$ with $(-46,-10,32,4,30,11)$ exceeds 8. No convex combination can vanish. Hence $K\ge14$.
* For $0\le k\le14$, the dot product with $(-292,-93,169,181,249,113)$ minus $492(c_4(k)^2-c_4(1)^2)$ exceeds 9. Averaging forces $`a_4<c_4(1)^2`$, impossible at return radius $J\le1$.
* Radius $J=0$ would require $b_3=0$. For every positive $k$, $c_3(k)$ has reduced denominator $9^k$. Indeed $9^kc_3(k)$ starts at $1,7$ and its recurrence is $u_{k+2}=14u_{k+1}-81u_k$, never zero modulo 3. Thus no such time has zero sine for three colours. Time zero alone cannot discriminate.

The first two inequalities are checked by the same rational recurrence. This proves optimality of the radius sum, leaving open the query cost of unrestricted adaptive circuits.

## 4. What if the answer lies outside the list?

For the **guarded** version, add one controlled $R_A$ at the end of the short inverse on the positive-time slots. This restores the omitted initial reflection there. On negative-time slots the final sign flip in the forward circuit already converts $R^k R_A$ to $R^{-k}$ on the full plane. Thus the guarded inverse acts by true inverse rotations even off the promised states. This extra call matters. Without it the heralded reference restoration below can fail outside the list.

Accept a label only on its designated final slot. Treat every other clock output as unresolved. Define

$$
L_i(n)=\sum_k w_k\cos(k\theta_i)\cos(k\theta_n),\quad
H_i(n)=\sum_k w_k\sin(k\theta_i)\sin(k\theta_n).
$$

The accepted amplitude on slot $i$ is $F_i(n)U$, where

$$
F_i(n)=
\frac{L_i(n)}{a_i}[1-q_i+q_i\cos(2\theta_i)\cos(2\theta_n)]
+\frac{H_i(n)}{b_i}q_i\sin(2\theta_i)\sin(2\theta_n).
$$

To verify, project the long vectors through the displayed clock isometry. The two short vectors acquire multipliers $L_i(n)/a_i$ and $H_i(n)/b_i$. Inverting the actual rotations and taking the overlap with the initial short clock gives the formula. The coefficient of $D$ cancels between opposite times. Thus **even a mistaken accepted label restores the source**. Rejected inputs carry no such guarantee. If needed the original pair can be tested and recovered by the [alternating recovery procedure](../Inside-Matter/Renewal.md) with no uniform deadline over unbounded $n$.

Require three identical accepted labels on consecutive runs, stopping at the first failure or disagreement. Retain the previous result separately and reinitialize the clock. Never restart a failed sequence and silently discard the failure. The probability of a false declaration for an outsider is $\sum_i F_i(n)^6$ since every accepted run restores its input.

| Actual $n$ | One-run probability of reporting 4 | Three identical accepted labels, any of 2, 3, 4 |
|---:|---:|---:|
| 1 | 0.20992 | 0.00926 |
| 2 | 0 | 1 |
| 3 | 0 | 1 |
| 4 | 1 | 1 |
| 5 | 0.32475 | 0.03638 |
| 6 | 0.00427 | 0.00223 |
| 10 | 0.11839 | 0.00222 |
| Limit as $n$ grows | 0.02770 | 0.01782 |

**Uniform certificate.** The sine products in $F_i$ occur in pairs for each angle. Substituting $1-x_i^2$ for each squared sine makes the probabilities rational. For $n=1$ and $5\le n<1600$, [exact enumeration](../../collection/Inside-Cycles/phase.txt) gives a maximum below 0.037 at 5. At the formal limit $\theta=0$ the three-match probability is below $0.134^2$. For $n\ge1600$, $\theta_n\le 2/\sqrt{n^2-1}\le 1/750$. A controlled rotation stage of radius $K$ changes in operator norm from its zero-angle version by at most $K\theta_n$, including the shortened forward circuit whose extra reflections are angle-independent. The product of three runs therefore changes by at most $48\theta_n$ by telescoping. Equivalently, use three independent copies to evaluate the same product of probabilities. Projecting onto the matching output subspace cannot increase vector norm. The probability is at most $(0.134+48/750)^2<0.04$. The promise test applies to ideal singlet dimensions. An arbitrary device reproducing the same two-projector plane also reproduces the readings.

## 5. Error budget and verification

If each controlled reflection differs from its ideal action by at most $\epsilon$ in operator norm, the 32-query output vector shifts by at most $32\epsilon+\delta$, where $\delta$ includes the joint preparation and clock-gate errors added in norm. This holds with passive spectators. Under the promise the probability of leaving the ideal joint output ray is at most $(32\epsilon+\delta)^2$. For example $\epsilon=0.005$, $\delta=0.04$ give at most 4%. For general noise use half diamond distances instead. Their sum bounds the change in any event probability, so a total strictly below 0.01 across all three guarded runs preserves an overall outsider error below 5%. This includes clock resets, readout and any stored record. It assumes the stated channel error bounds hold even with relevant correlations. Neither estimate establishes achievable hardware precision.

Run **python -B phase.py** with NumPy. The rational certificates and the separate floating-point circuit check use the same design. The latter composes both controlled-reflection sequences and checks the output against the exact expressions, including off-list inputs. The exact arithmetic certifies the mathematical design. A finite gate set may only approximate the specified clock rotations. The existing Lean singlet identities supply the input algebra. This clock construction has not been formalized in Lean.
