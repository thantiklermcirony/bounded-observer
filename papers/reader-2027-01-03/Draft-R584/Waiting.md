# The first failure is an observable

**Daniel John Murray · Bounded Observer R584 · Exact characterization, counterexamples and a proposed test**  
[Lean matrix proof](Waiting.lean) · [Axiom report](Waiting-log.txt) · [Reproduction](waiting.py) · [Results](waiting.txt) · [Earlier reload experiment](../Draft-R583/Repeat.md)

A system can meet the three ideal numerical readings of R583 and still fail a check on how the observations are distributed between them. The check costs no new type of apparatus. Keep the trial that failed and record **when** it failed.

## 1. An exact list of all possible first-failure laws

The contact is a qubit. Let $`0<q<1/2`$, $r=q/(1-q)$. The resting state is $\mathrm{diag}(1-q,q)\otimes\sigma$ with $\sigma>0$ in finite dimension. For this test only the fixed unitary $U$ of one wait has to preserve that state. Write $A=U_{00}$, $B=U_{01}$, $K=U_{11}$ for its hidden blocks with output index first. Load one and wait. Read the port. An empty port is a success. Reload it without disturbing the rest. Terminate at the first occupied result. Write $f_j$ for exactly $j$ successes followed by failure. In particular $f_0$ includes immediate failure.

**The characterization.** A probability list occurs in this model exactly when it has finite support and

$$
 \boxed{r f_{j+1}\le f_j\quad\text{for every }j\ge0.}
$$

This requires no work condition. Necessity uses the empty diagonal of stationarity,

$$
 \sigma=A\sigma A^\dagger+r B\sigma B^\dagger,\qquad
 f_j=\mathrm{tr}(K B^j\sigma(B^\dagger)^jK^\dagger).
$$

Insert the first identity into the second. The remainder after subtracting $r f_{j+1}$ is the trace of a positive matrix. Unitarity makes the probabilities telescope. The relation $\sigma B=rB\sigma$ shifts each hidden eigenvalue $x$ to $rx$ on success. The finite positive spectrum therefore enforces eventual failure. The [Lean proof](Waiting.lean) verifies the matrix inequality in arbitrary finite dimension, the telescope, normalization given nilpotence and the scalar inversion.

For sufficiency put $`A_d=\sum_{i<d}r^{-i}`$. Each ideal ladder of length $d$ in [R583](../Draft-R583/Repeat.md), including a one-level inert case, gives $f_j^{(d)}=r^{-j}/A_d$ for $`0\le j<d`$ and zero otherwise. The first-failure law uniquely determines the **mixture weights** in this family,

```math
 v_d=A_d[r^{d-1}f_{d-1}-r^d f_d],\qquad
 f_j=\sum_{d>j}v_d\, r^{-j}/A_d .
```

The inversion telescopes, the coefficients are nonnegative, and normalization gives $\sum_d v_d=1$. Implement the mixture by a hidden classical label, omitting zero weights. Each ladder has the same resting contact probability. For any prescribed $m\ge2$ use the R583 energy tables in each block. The one-level case can use gap $(m-1)\pi/T$. The same total-count intervals give no work on $m$ copies through the ports, conditional on each label tuple. Hence even adding this work restriction leaves the set of possible lists unchanged.

The representation is unique as a mixture of these lists. It does **not** identify the literal contents of the box. A list alone is always reproducible by a classical countdown with a random initial value. For context compare [Grünbaum and collaborators on quantum recurrence](https://arxiv.org/abs/1202.3903), which studies a different repeated measurement.

## 2. The discrepancy has physical units of distinguishability

Allow a correlated resting state $\rho$ with the same port marginal and actual hidden marginal $\sigma$. The first reset fully replaces the port and keeps $\sigma$. Let $\rho_0$ be the product of the marginals. Write $\mathcal D$ for half trace norm distance. For any set $J$ of nonnegative integers,

```math
 \sum_{j\in J}\{q f_{j+1}-(1-q) f_j\}
 \le\mathcal D(\rho,\rho_0)+\mathcal D(U\rho U^\dagger,\rho).
```

To prove this, the effect $E=\sum_{j\in J}(B^\dagger)^jK^\dagger K B^j$ lies between zero and identity by telescoping. Test the empty port together with $E$ on $U\rho_0 U^\dagger-\rho$. This gives the sum on the left plus the nonnegative term $(1-q)\mathrm{tr}(E A\sigma A^\dagger)$. The trace distance and triangle inequalities finish the proof. One may take all positive terms for the true law. With sample data fix $J$ in advance or account for selecting it.

Under independently justified stationarity, a violation lower-bounds the initial correlation distance. Without that evidence, drift can also pay for it. Reset errors and changes in the wait or readout are additional possible explanations in a real apparatus. The witness works even for entirely classical correlations. Compare earlier [trace-distance witnesses](https://arxiv.org/abs/1004.2184) and [local tests for nonclassical correlations](https://arxiv.org/abs/1108.2699).

## 3. Same device, same one-wait response, different history

Take the balanced $D=5,m=2$ table of R583 at $r=1/2$. At total count $i=0,\ldots,5$ put weight $h_i$ on **each** basis state there. The interior counts occur twice. Consider

| Preparation | $93(h_0,h_1,h_2,h_3,h_4,h_5)$ | $93(f_0,f_1,f_2,f_3,f_4)$ |
|---|---|---|
| Independent | 32, 16, 8, 4, 2, 1 | 3, 6, 12, 24, 48 |
| Correlated | 32, 16, 1, 11, 2, 1 | 3, 13, 12, 17, 48 |

Both states have full support, are stationary, and have port occupation $1/3$. The Hamiltonian is identical. Because success advances one level, $f_j=h_{4-j}+h_{5-j}$. Both give $p=30/31$, $s_5=0$ and the same optimal loading increment in the original comparison. The cost depends only on the two endpoint hidden weights and the total interior weight.

Even allowing a local instrument **before** the wait, both give the same full output of every one-wait port and laboratory experiment, for every delay. Conditional on the initial port bit, the difference is a shift between neighboring hidden sites that are strictly interior. On all such sites one free interval gives the same port channel. Translating the site by one changes all contributing energies by the same constant $m\pi/T$, hence only a common phase. The initial labels are classical, and one may sum the two contributions separately for each initial bit. The script checks a full basis of inserted linear maps on those diagonal input blocks for 65 delays. The correlated preparation violates the independent premise. We make no claim that it meets the work restriction.

The set $`J=\{0,3\}`$ gives a positive discrepancy of $7/93$ for the correlated law. Thus no stationary independent apparatus of **any** finite size at this bias reproduces the list. The two stopping laws themselves have total variation $7/93$.

### A fixed decision for independent repetitions

Use up to 900 independent fresh specimens with calibrated $q=1/3$, retaining the interior through the successive loads **within** each trial. Failure indices 0, 1, 3 and 4 are informative. End a trial after the fifth success if no failure has occurred. Among the first 610 informative results, reject the independent stationary model if at least 434 have indices 1 or 4. Do not reject if fewer than 610 informative trials arrive.

Under the model the conditional probability of 1 or 4 is at most $2/3$ by adding the two inequalities. Under the correlated example the informative probability is $81/93$ and the conditional probability is $61/81$. For a fixed law the informative marks are independent of the accept-or-skip sequence. Exact binomial sums therefore bound false rejection by 0.009972 and give power above 0.99168 for this alternative. This is a proposed test under ideal operations. A positive result rejects a conjunction. A quiet result cannot prove general independence. [Robust](Robust.md) gives the exact error radius for this example and a prespecified rule for trials with bounded conditional drift.

## 4. Hiding the discrepancy for any finite number of waits

For each $k\ge1$ take $D=6k+1$, $r=(D-1)/D$ and the same kind of balanced table. Write $h_j=r^j/c$ for the independent weights, where $c=1+r^D+2\sum_{j=1}^{D-1}r^j$. On the $4k$ counts starting at $k+1$, add the repeating pattern $+b,+b,-b,-b$ with $b=r^D/(2c)$. All weights stay positive. The changes cancel separately in both port marginals. The changes leave the true stationary state constant within each count.

For each initial bit, all altered hidden sites are at least $k$ steps from each boundary. During each wait a branch can change hidden index by at most one, however long the wait is. Before every one of its first $k$ waits the branch is interior. For any fixed history of instrument outcomes, translating the initial hidden site translates all contributing paths, with the same scalar phase per interval. Relative phases, conditional statistics and the final accessible density are unchanged. Local controls and a coherent laboratory memory do not change the hidden index. This argument covers ordinary adaptive laboratory choices of waiting times, not coherent control of the duration of the unknown unitary. Summing over the altered weights shows **exact agreement for every such experiment of at most $k$ waits**.

The stopping laws have total variation $(2k+1)b>1/48$. The adjacent sums of the signed pattern give $k$ entries of each of $+2b,-2b$, two outside entries of magnitude $b$ and zeros elsewhere. At each $+2b$ the immediately preceding failure index has zero perturbation. Therefore the sum of positive witness terms is at least $2qkb>1/125$. Here $r^D>1/4$, $c<2D$ and $q\ge6/13$. The construction varies the bias with $k$. It gives a uniform finite-depth obstruction over this class. It does not prove a similar fixed positive separation for every fixed bias bounded away from $1/2$.
