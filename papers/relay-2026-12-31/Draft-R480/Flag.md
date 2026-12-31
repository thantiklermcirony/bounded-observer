# A flag for damage to the source

**R480 · [Guide](README.md) · [Lean proof](Flag.lean) · [Audit](Flag-log.txt) · [R479 clock model](../Draft-R479/Main.md)**

For a blind array, the visible record has exactly the same state for every incoming source qubit. Nevertheless a two-outcome measurement on that record tells the reader which operation the source underwent. One outcome preserves the input, including entanglement with an outside reference. The other removes the off-diagonal source entries in the control basis. This is a statement about the averaged joint state. It does not assert that each individual hidden time chooses between two such operations.

## The experiment

Use the stationary source control of [R477](../Draft-R477/Main.md). The source can begin in a superposition, or share any state $\rho_{SQ}$ with a reference $Q$. Independently prepare the array in any joint state $w$ of the displays, launch spins and a passive register. Allow entanglement across all parts of that launch. Keep the source, both displays per device and the passive register. Trace out the moving carriers. Call the displays and passive register together $E$.

Use one rate row $r_j$ per **physical replica**. Average over the independent hidden integer windows of [R478](../Draft-R478/Clock.md), with zero delays. An array is blind here if

```math
 \sum_j d_j r_j=0,\quad d_j\in\{-1,0,1\}\quad\Longrightarrow\quad d=0 .
```

Identical rows on two distinct replicas violate this condition.

In the simultaneous display-flip basis, call opposite flip labels *left* and equal flip labels *right*. Let $P$ project onto indices left at every replica, acting trivially on the passive register. Let $D$ be the averaged state of $E$ for any one fixed source basis input. Then $PD=DP$ and the averaged joint output is

```math
 \rho_{SQ}\otimes PDP+
 (\Delta_S\otimes\mathrm{id}_Q)(\rho_{SQ})\otimes(I-P)D(I-P).
```

Here $\Delta_S$ keeps exactly the entries with identical source indices. In particular the probability of the intact branch is
$$
 p=\mathrm{tr}(P D)=\sum_{x\text{ all left}}\sum_u w(x,x;u,u),
$$
where $u$ is the complete launch spin index. Ignoring $E$ multiplies source coherences by $p$ and preserves the diagonal blocks. Ignoring $S,Q$ leaves $D$ for every normalized input. With an independent half-left choice per replica $p=2^{-n}$ for $n$ replicas. A launch entirely on the right gives complete dephasing even though the visible record is independent of the input.

## What Lean checks

The proof uses finite sums of complex entries. It starts with spectral coefficients, before contracting the launch or choosing a final read. It allows an arbitrary finite source alphabet when the same separation assumptions hold.

* **Which phase pairs survive.** Write $p_j,q_j$ for the signed angle labels on either side of one density matrix term. Survival requires zero total frequency in every angle coordinate for every hidden count. For a test vector $x$ assigning $\pm1$ to each angle, half the difference of the two signed evaluations at each site is an integer in $`\{-1,0,1\}`$. Blindness forces each difference to vanish. The test vectors separate signed labels, so $p_j=q_j$ at every site, even for different source indices. The theorems `survival_iff` and `factor` turn the global surviving sum into a product of local equal-phase sums.
* **Which entries remain.** A retained local term needs matching angle families. For distinct source indices only the common left family can match. On left branches the entire amplitude agrees for both sources. For equal source indices the local right sums also agree across basis inputs by normalization and the reversed-branch condition below. Summing over the launch proves `common_basis`, `cross_zero` and `cross_kept`. Equality on the all-left block holds even without blindness.
* **The full joint state.** The theorem `flag_decomposition` proves the displayed identity entry by entry, including arbitrary reference indices. `record_only`, `keep_trace` and `source_only` prove the two partial traces and the intact probability. No product assumption within the array is used.

## A constraint even when relations exist

For a cross entry with different source indices $s,t$, let $R_x$ and $R_y$ be the sites on the right in its row and column respectively. The theorem `necessary_partitions` proves that a nonzero cross entry requires **both** sets separately to admit signs satisfying

```math
 \sum_{j\in R_x}\epsilon_j r_j=0,\qquad
 \sum_{j\in R_y}\eta_j r_j=0,\qquad \epsilon_j,\eta_j\in\{-1,1\}.
```

An empty set qualifies. Project onto the angle family private to $s$. Only the right sites of the row contribute, each with a unit sign. Projection onto the family private to $t$ gives the column condition. Passing the test permits cancellation of frequencies. Actual coefficients may still vanish.

If there is no nonzero ternary relation supported on a proper subset, `uniform_cross` shows that each side of a nonzero cross entry is either entirely left or entirely right. This covers the three rows $T,U,T+U$. It restricts the possible locations of recovered coherence even though that array is outside the blind case.

## Inputs to the formal proof

The analytic passage from hidden times to surviving integer frequencies uses [R477 angle independence](../Draft-R477/Angles.md) and the [R478 averaging argument](../Draft-R478/Clock.md). The Lean definition of the retained sum starts after that passage. Its signed projection adapts [R479](../Draft-R479/Cost.lean).

The five hypotheses of `LocalLaw` concern single-device amplitudes. In the R477 application the first flip and the left or right designation specify both flips.

1. **Support.** Each angle belongs to the common left list or to exactly one source's private right list. The [R477 spectrum](../Draft-R477/Main.md) supplies these disjoint lists.
2. **Common left.** Left amplitudes agree across sources. The compressed generator has no hop there. Applying the remaining transport to a vector launched at vertex zero tests only its local phase, even if the resulting carrier reaches vertex one.
3. **Fixed controls.** The local amplitude depends on the two local flip labels. Other display labels and passive indices leave it unchanged.
4. **Normalization.** On a fixed branch, summing the equal-phase carrier overlaps gives the identity in the launch spin indices. This follows from unitary evolution and averaging.
5. **Reversed right branches.** At each common signed phase the two reversed right branches have zero carrier overlap. Reversing both flips conjugates the motion by the vertex sign. The symmetry used in [R477](../Draft-R477/Time.md) anticommutes with that sign, and each right phase belongs to a single symmetry sector.

These local hypotheses and the averaging rule are the boundary of this Lean proof. The calculation does not formalize the underlying walk from scratch, convergence rates, recovery optimizers or experimental realization. The algebraic identities also apply to arbitrary complex launch matrices. Their probability interpretation requires physical density matrices.
