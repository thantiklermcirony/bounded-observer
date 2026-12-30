# Can the motion tell us which switches count as elementary?

**Daniel John Murray · Bounded Observer R427 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Recognizing a control span](Normalizer.md) · [Checking the drift](Drift.md) · [Exact calculation](choice.py) · [Output](choice.txt)

Suppose two observers know the same equations of motion and can predict the result of every sequence of their tested switches. One draws a line of four sites. The other draws a central site with three neighbours. Could both diagrams use the fewest possible links?

**Yes, even with two known Hamiltonians that have only scalar matrices in their common commutant.** The example below keeps the measured matrices fixed. Its two proposals differ over which operations the apparatus can perform in one elementary slot. A specified additional test separates them.

## 1. A symmetry obstruction for one clock

First remove all distinguished switch labels. Give the observer the full matrix algebra $M_D$, its ordinary trace and the evolution $\alpha_t(A)=e^{itH}Ae^{-itH}$, with all corresponding trace correlations. By a covariant choice of a control space we mean a rule with

$$
V(UHU^\dagger)=U V(H) U^\dagger
$$

for every unitary change of basis $U$. This is a requirement on a rule intended to select **one actual matrix subspace** from the stated data. Selecting an equivalence class or supplying extra reference operations poses a different question.

**Claim.** Such a rule cannot select a complete span of the kind in [Normalizer](Normalizer.md) with two or more nontrivial factors after merging, counting a nontrivial spectator as a factor.

Every unitary commuting with $H$ must preserve the selected span. In an energy basis these include all diagonal phase rotations, even in the presence of degeneracies. Differentiation therefore puts all $D$ independent real diagonal directions in the Hermitian part of

```math
\mathcal N_{\rm full}(V)=\{X\in M_D:[X,V]\subseteq V\}.
```

For a complete span this full normalizer is the sum of the individual merged matrix algebras and the spectator algebra. To see the extra step beyond the [restricted normalizer](Normalizer.md), decompose $X=X_V+X_\perp$ orthogonally in the trace inner product. For a matrix $a$ on one merged site, commutation with $a$ preserves $V$ and $V^\perp$, since the adjoint operation is commutation with $a^\dagger$. Hence $[X,a]\in V$ implies $[X_\perp,a]=0$. Doing this for all sites leaves $X_\perp$ acting only on the spectator. This part commutes with all of $V$, so $X_V$ belongs to the restricted normalizer. The reverse inclusion follows immediately.

Let the nontrivial factor sizes including any spectator be $d_i$. In this sum, a commuting real space of Hermitian matrices has dimension at most $1+\sum_i(d_i-1)$. Indeed, write each member as a scalar plus traceless one-factor parts. Their pairwise commutators vanish separately on each factor by orthogonality, so each family of parts can be simultaneously diagonalized. With at least two factors,

$$
1+\sum_i(d_i-1)<\prod_i d_i=D.
$$

This contradicts the diagonal directions. A single merged factor, for example the whole matrix algebra, avoids the contradiction. The argument alone leaves open whether the **shape** of a smallest graph might still be fixed.

## 2. The same motion fits a path and a star

Use four qubits and Pauli notation. For example $Z_1Z_2$ acts by $Z$ at sites 1 and 2 and by identity elsewhere. In one coordinate system take

```math
\begin{aligned}
H={}&Z_1+2Z_1Z_2+3Z_2Z_3+4Z_3Z_4+5Z_2\\
   &+6X_1+7X_2+8X_4+9X_2X_3+10X_3X_4,\\
K={}&Z_1+2Z_1Z_2+4Z_2Z_3+8Z_3Z_4.
\end{aligned}
```

Both have pair supports on the path $12,23,34$. Now let $U$ swap sites 1 and 2, then apply controlled flips from 1 to 4 and from 3 to 4. Its action on computational bits in site order is

$$
(b_1,b_2,b_3,b_4)\longmapsto
(b_2,b_1,b_3,b_4\oplus b_2\oplus b_3).
$$

The ten labelled directions in $H$, in order, acquire the following expressions.

| Shared label | In path coordinates | In star coordinates |
|---|---|---|
| 1 | $Z_1$ | $Z_2$ |
| 2 | $Z_1 Z_2$ | $Z_1 Z_2$ |
| 3 | $Z_2 Z_3$ | $Z_1 Z_3$ |
| 4 | $Z_3 Z_4$ | $Z_1 Z_4$ |
| 5 | $Z_2$ | $Z_1$ |
| 6 | $X_1$ | $X_2$ |
| 7 | $X_2$ | $X_1 X_4$ |
| 8 | $X_4$ | $X_4$ |
| 9 | $X_2 X_3$ | $X_1 X_3$ |
| 10 | $X_3 X_4$ | $X_3$ |

The bit permutation gives the $Z$ images by evaluating the original sign on the inverse image of a bit string. It gives the $X$ images by mapping each flipped bit pattern forward. Consequently

```math
\begin{aligned}
UHU^\dagger={}&Z_2+2Z_1Z_2+3Z_1Z_3+4Z_1Z_4+5Z_1\\
   &+6X_2+7X_1X_4+8X_4+9X_1X_3+10X_3,\\
UKU^\dagger={}&Z_2+2Z_1Z_2+4Z_1Z_3+8Z_1Z_4.
\end{aligned}
```

These supports form the star $12,13,14$. Here $U$ describes coordinates. The experiment never has to implement $U$ as a free gate.

**No unused common symmetry.** The four signs of $Z_1,Z_1Z_2,Z_2Z_3,Z_3Z_4$ determine the entire bit string. Their signed weights $1,2,4,8$ give 16 distinct energies of $K$, the odd integers from $-15$ to $15$. A matrix commuting with $K$ is diagonal. Commuting also with $H$ forces equal entries across every nonzero hop. Its flips reach all bit patterns since they include $X_1,X_2,X_4$ and $X_2X_3$, and the latter combined with $X_2$ flips bit 3 alone. Thus only scalars commute with both. This rules out attributing the example to a residual choice of eigenbasis for the two supplied drifts.

## 3. Both graphs minimize the number of active links

Fix the comparison class to four qubits and Hamiltonians with terms on at most two sites. The graph counts pairs with a nonzero exact two-site component, combining all terms first. The displayed $H$ has three such pairs in each presentation.

If there were fewer than three pairs, the graph would be disconnected. Across a nonempty split of its components the generator would have the form $A\otimes I+I\otimes B$ with both factor dimensions at least two. With simple spectrum this gives four distinct levels from a rectangle of two choices in each factor. Opposite corners have equal sums.

Here even that spectral coincidence is excluded. The [integer check](choice.py) uses these lower endpoints in thousandths.

~~~text
-41617 -29693 -15589 -10610 -7868 -4790 -3212 -1983
  1411   2948   4747   7832 11187 15921 29489 41819
~~~

For every listed integer $k$ it verifies opposite signs for $\det(kI-1000H)$ and $\det((k+1)I-1000H)$ by integer elimination with checked exact divisions. The disjoint intervals each contain a level. They account for all 16 levels, proving simplicity. The 120 sums of two different lower endpoints are separated by at least seven integer units, while each corresponding pair-sum interval has width two. The proposed rectangle is impossible in **any** tensor presentation. This verifies minimality for $H$ alone and consequently also for the common graph of $H,K$. Changing the number or dimensions of the factors, allowing larger interaction sets or charging another resource changes the optimization.

## 4. What was actually measured?

Return now to **one fixed matrix frame**, the path coordinates. Keep every tested label in the middle column of the table unchanged in this frame. Let $V_P$ and $V_S$ denote the complete spans for the path and star respectively in their own coordinates. The two proposed spans in the common frame are

$$
V_P\quad\text{and}\quad U^\dagger V_S U.
$$

Each contains the ten common directions and both Hamiltonians. Each has dimension $1+4\cdot3+3\cdot9=40$. They cannot be carried into one another even by an arbitrary unitary conjugation of the spans. The [recovered incidence structures](Normalizer.md) would then be isomorphic, whereas the path has maximum degree two and the star has maximum degree three. A common conjugation of **every** matrix and its chosen span would simply describe the same experiment in another basis.

Suppose the available record includes every finite word in the ten shared switches, adjoints and arbitrary waits generated by $H$ or $K$. In the common frame the words agree as matrices, so their ordinary traces, all time correlations and passive trajectories from a common state agree exactly. A particular program using $n$ of the ten switches costs $n$ switch uses in either proposal. These ten switches already generate all four-qubit Pauli strings up to phase by products, hence span all 256 matrix directions **after** forming words. Even complete knowledge of their operator action leaves the two possible larger menus.

The experimental assumption here is that the ten switches have been individually tested and priced. Whether they exhaust the direct operations is unknown. The two proposals extend this shared inventory differently. Both would pass the [drift inclusion test](Drift.md) for their own complete spans. If the actual elementary menu were supplied in full, the [recognition theorem](Normalizer.md) would apply to that menu.

## 5. A one-slot experiment can separate the proposals

For this distinction specify the resource precisely. In each proposed full menu one elementary slot applies any one nonidentity Pauli string supported in a single allowed edge, including a single site, in that proposal's coordinates. Count only such slots, with no intervening free waits, simultaneous gates, extra basis changes or ancillas. The two-slot script **10 followed by 8** implements the target $T=X_3$ in the common frame under both proposals.

Can the same target be achieved in a single slot? In the path menu it can. In the star coordinates $UTU^\dagger=X_3X_4$, whose support $34$ is missing. It is orthogonal to the entire star span. Thus the minimum slot counts are one and two, respectively.

One can use the shared script as a reference. For a claimed direct operation $B$, measure the stipulated normalized return $\tau(T^\dagger B)$ or its absolute value if a global phase is irrelevant. An exact direct copy gives magnitude one. Every single star slot gives zero. One verified high-overlap slot would contradict the ideal star contract. Failing to find one in an incomplete search cannot exclude the path. A converse test requires independent coverage of the offered slots and a calibration of the costs and readout errors.

The [replay](choice.txt) checks the matrices, common commutant, spans, direct overlaps and spectral certificate exactly using Python integers. It contains no apparatus data. The conclusion concerns what information about an intervention is missing from a return law. It leaves open which interventions nature actually supplies or what physical geometry explains their cost.
