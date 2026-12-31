# What if neither path stays still?

**Daniel John Murray · Bounded Observer · R482 · 31 December 2026 · Written derivation with selected Lean proofs**

[Main paper](Main.md) · [What can be known](Five.md) · [Cost](MovingCost.md) · [Matrix test](moving.py) · [Output](moving.txt) · [Coefficient proof](Moving.lean) · [Original law](Bridge.lean)

## 1. Six moving arms

There are three starts and two destinations. From start $i$ one carrier goes to the first destination under $A_i$ and another to the second under $B_i$. All six motions are unknown $D$ by $D$ unitary matrices, $D\ge2$. They may vary jointly across trials. For estimating averages assume fresh independent draws from the same distribution in every setting. Within each trial the combined action is a tensor product. Each carrier is used exactly once.

Use the three relative motions
$$
        U_i=A_i B_i^\dagger .
$$
Each goes formally back down the second arm and forward along the first. No device is run backwards. Write $x=U_1^\dagger U_2,\ y=U_2^\dagger U_3,\ z=U_3^\dagger U_1$. Use the [R481 quantities](../Draft-R481/Six.md)

```math
 K=\mathrm{Re}\,\mathrm{Tr}(xzy),\quad
 T=\mathrm{Re}(\mathrm{Tr}\,x\mathrm{Tr}\,y\mathrm{Tr}\,z),\quad
 S=\sum_{g=x,y,z}|\mathrm{Tr}\,g|^2.
```

We recover all three summands of $S$ separately, along with $K$ and $T$. This determines $J=1-K/D$ and the score of the specified memory under the three **relative** motions,
$$
       6(D^3-D)F=D^3-5D+DS+2T-K.
$$
If the comparison paths differ, this need not be the performance of a memory travelling only on the $A$ paths. If the $B$ paths share any single motion each trial, it is that performance. This includes an arbitrarily moving common reference.

Number carriers $1,2,3$ on the first side and $4,5,6$ on the second side, so the pairs share starts across the two groups. Pair preparations occur at the three starts. The final measurement must jointly address **all six** carriers. If the destinations are separated, the protocol requires quantum access for that comparison. The symbols for starts and ends specify maps and do not imply free spatial transfers.

## 2. Two words for changing the order

Start from six independent maximally mixed carriers. Measure swap parities with the Lüders update, using the two orthogonal projections with no extra disturbance. On pairs 14, 25 and 36 measure signs $s_i=\pm1$. Keep their product **after subtracting the mixed-state mean from each sign**,
$$
       b=\prod_{i=1}^3(s_i-1/D).
$$
Let the six paths act. Choose one row. Use independent uniform permutations of the first and last three labels to rename the slots in that row. Multiply $b$ by the two permutation signs and the six measured swap signs. The expectation is $m_j$. Below the swaps are in actual chronological order.

| Row | Measurements after the paths |
|---|---|
| 1 | 36, 56, 45, 35, 26, 14 |
| 2 | 24, 26, 14, 34, 56, 12 |

Then
$$
      \boxed{\mathbb E(T-K)=-4D^6(m_1+2m_2).}
$$

For another setting keep the **uncentred** initial product $s_1s_2s_3$. After the paths measure successive adjacent swaps 12 and 23 on the first triple, and 45 and 56 on the second. Multiply all seven signs. Call the expectation $h$. Then
$$
 \mathbb E K=D^6[h+2(m_1+2m_2)],\qquad
 \mathbb E T=D^6[h-2(m_1+2m_2)].
$$

For each pair $i,j$ use just the two corresponding initial pair signs without centering, then swaps $ij$ and $(i+3)(j+3)$ at the end. The mean product times $D^4$ is $\mathbb E|\mathrm{Tr}(U_i^\dagger U_j)|^2$. Ignored slots can be omitted. Thus six settings, with classical randomization inside two of them, give all five numbers.

## 3. Derivation

Write $V=\bigotimes_i A_i$, $W=\bigotimes_i B_i$, $U=VW^\dagger$ and let $P$ exchange the two triples. For observables $Y,Z$ the uncentred input product inserts $P$ in place of the unnormalized identity, and
$$
 \mathrm{Tr}[(Y\otimes Z)(V\otimes W)P(V^\dagger\otimes W^\dagger)]
       =\mathrm{Tr}(YUZU^\dagger).
$$
[Bridge.lean](Bridge.lean) proves this identity and the tensor product reduction. Taking the same two-slot swap at both ends of a two-path comparison gives the pair formula by contracting that swap. For the adjacent measurements the weighted update is $M\mapsto (SM+MS)/2$ for swap $S$, so each side contributes $H=(R+R^\dagger)/2$ where $R$ is a three-cycle. With $Q=R-R^\dagger$ the cycle contractions give
$$
 \mathrm{Tr}(HUHU^\dagger)=(T+K)/2,\qquad
 \mathrm{Tr}(QUQU^\dagger)=2(K-T).
$$
This follows by expanding into the four terms as in [the R481 trial](../Draft-R481/Trial.md). In particular the first trace divided by $D^6$ is $h$ for a fixed draw.

The problem is that the second observable on each group is antisymmetric. To measure the product using only real projections, let $E_1,E_2$ be the two backward effects in the table, averaged over both permutations with sign. Each includes six factors of one half. Expanding gives
$$
 E_1+2E_2=\tfrac18 Q\otimes Q+Z,
$$
where every permutation in $Z$ leaves at least one slot fixed. The [integer expansion](moving.py) checks the two words by tracing all left and right choices and both six-element permutation groups. After clearing $36\cdot 64$ the four full terms have coefficients $\pm288$, and 144 remaining terms have a fixed slot. [Moving.lean](Moving.lean) checks the cancellation on full terms for alternating evaluations.

Centering inserts $X=\prod_i(S_{i,i+3}-I/D)$ at the input. Each factor has zero partial trace over either member, so tracing out any one slot of the evolved $X$ gives zero. This uses the product dynamics. Consequently all of $Z$ drops out. Conversely, the partial trace of $Q$ over any one slot is zero, since both cycle directions reduce to the same swap. Every term of $X-P$ carries an identity on at least one slot. The $Q\otimes Q$ contraction therefore sees exactly $P$. Combining these facts gives $D^6(m_1+2m_2)=2\mathbb E(K-T)/8$, as required.

## 4. What is independent of the frame?

Choose arbitrary unitaries $G_i$ at the starts and $L,M$ at the two ends. Under
$$
 A_i\mapsto L A_i G_i,\qquad B_i\mapsto M B_i G_i
$$
we have $U_i\mapsto L U_i M^\dagger$. All three relative words $x,y,z$ are conjugated by the same $M$. All five comparisons survive even if these changes differ in each trial. [Bridge.lean](Bridge.lean) proves the cancellations for reversible histories and connects the resulting trace to the starting law. The change of variables also has a converse. If $`U'_i=L U_i M^\dagger`$, take $`G_i=B_i^\dagger M^\dagger B'_i`$. This gives exactly the two transformed arms. Five averaged observations need not identify this whole equivalence class.

When $A_i=B_i$ for all $i$, all five comparisons are those of stationary paths, even if the six motions are individually large. An observer wishing to distinguish those common motions must keep a further reference. The next [classification](Five.md) shows exactly when those comparisons exhaust the data.
