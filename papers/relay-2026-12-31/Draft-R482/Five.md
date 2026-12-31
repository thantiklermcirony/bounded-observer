# Five numbers for every experiment in this model

**Daniel John Murray · R482 · 31 December 2026 · Classification on paper**

[Main paper](Main.md) · [What the motions mean](Moving.md) · [Reference threshold](Three.md) · [Exact checks](five.py) · [Log](five.txt) · [Reduced table in Lean](Five.lean)

## What does “every” cover?

A reader has maximally mixed carriers, permutations, projective swap parity measurements with Lüders update, one parallel product motion per visit and only classical information between visits. Each visit draws a fresh triple or sextuple from one unknown distribution. Choices within a visit and across visits can depend on all earlier outcomes. Each protocol is finite. The carrier dimension $D\ge2$ is known.

Consider either of two ways of losing absolute frames.

* **Common output drift.** There are three active paths $U_i$ and any fixed number $m\ge3$ of idle carriers. After the active motions a common independently Haar-distributed unitary acts on the three active outputs. Equivalently the trial distribution is invariant under that action.
* **Two moving sets of paths.** The reader has the six slots in [Moving](Moving.md), with $U_i=A_iB_i^\dagger$. Randomize each paired input by an independent common Haar unitary $G_i$, and each group of three outputs by independent common Haar unitaries $L,M$. These are unrecorded changes $A_i\mapsto LA_iG_i$, $B_i\mapsto MB_iG_i$. An invariant distribution suffices. No further reference crosses the stage.

Write
$$
 s_{ij}=\mathbb E|\mathrm{Tr}(U_i^\dagger U_j)|^2,\quad
 k=\mathbb E K,\quad t=\mathbb E T
$$
using [the definitions of the two ordered traces](Moving.md). The expectation is outside the nonlinear quantity in each case.

**Theorem.** Within either model, two ensembles yield the same distribution of transcripts for every admitted experiment if and only if their lists $(s_{12},s_{23},s_{13},k,t)$ agree. In the common drift case with $0\le m\le2$ replace $k,t$ by the single entry $k+t$.

There is an equivalent statement without a probability law on absolute frames. Restrict to protocols whose transcript probabilities, conditional on all past records, are unchanged under every corresponding frame change of the current visit. Averaging over the changes then leaves those probabilities unchanged, so the same classification holds. This qualification includes the stated estimators if only their randomized **binary** outputs are kept. For a bounded signed score $Z$ with $|Z|\le b$, report a coin with conditional probability $(1+Z/b)/2$ and forget the internal records. The resulting conditional probability depends only on the invariant expectation. Retaining the raw internal outcomes can reveal extra information when frames stay fixed.

## The table

Let $R$ cycle the three positions. Put $H=(R+R^\dagger)/2$ and $L_0=(R-R^\dagger)/(2i)$. The group average over a common unitary projects onto the permutation span by [Schur–Weyl duality and the Haar projection, Collins and Śniady, Theorem 2.1 and Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073#page=4). Conjugating a common unitary entrywise preserves its distribution. This average therefore preserves real matrices. It also preserves adjoints.

On three slots the real symmetric generators are $I$, the three swaps $S_i$ indexed by pairs and $H$. The real antisymmetric part is spanned by $Q=2iL_0$. The lists can be dependent in small dimensions. For $U=\bigotimes_i U_i$, the real symmetric table of $\mathbb E\mathrm{Tr}(YUXU^\dagger)$ is

| $Y$ and $X$ | $I$ | $S_j$ | $H$ |
|---|---:|---:|---:|
| $I$ | $D^3$ | $D^2$ | $D$ |
| $S_i$ | $D^2$ | $Ds_i$ for $i=j$, otherwise $D$ | $s_i$ |
| $H$ | $D$ | $s_j$ | $(t+k)/2$ |

The one extra entry is $\mathbb E\mathrm{Tr}(L_0UL_0U^\dagger)=(t-k)/2$. This table lists exactly the entries used below. There is no assertion that arbitrary cross terms with $L_0$ vanish before the real measurement restriction. Swaps follow by closing the two matching lines or one three-cycle. A swap against either three-cycle leaves the two relative traces as a conjugate pair. The last two entries follow by expanding the cycles. [Five.lean](Five.lean) proves equality of the reduced tables exactly when the corresponding coordinates agree.

## Proof for one drifting output

Fix a transcript. Its unnormalized input $X$ immediately before the unknown stage and its backward effect $Y$ immediately after are real symmetric elements of the permutation algebra, because each Kraus operation is real and commutes with a simultaneous basis change. This remains true with adaptation since the choices along a fixed transcript are fixed.

Average $Y$ on the active outputs. The result is invariant separately on active and idle slots. It is invariant on the former by construction and under simultaneous changes by invariance of Haar measure. Expand in products of real symmetric active and idle permutation combinations, and products of real antisymmetric combinations. Mixed parities cancel under joint transpose. For a term $P\otimes B$, contracting $X$ against the idle factor $B$ leaves a real active operator with the same transpose sign as $P$. It commutes with all simultaneous rotations on the active slots by invariance of $X$ and $B$. Thus only the displayed table and possibly the extra entry occur. With at most two idle slots every real invariant idle matrix is symmetric, so only the table occurs. This proves sufficiency for transcript probabilities.

For necessity, pair signs give the three $s_i$ and adjacent signs give $k+t$. The [three-reference identity](Three.md) gives $t-k$ with three or more idle carriers.

## Proof with both sets moving

Average the input on the three pairs separately. The two-slot commutant is spanned by identity and swap. The averaged input is a linear combination of eight products $P_J$ swapping just the pairs in $`J\subseteq\{1,2,3\}`$. Average the final effect on the two groups separately. Its terms again pair symmetric factors with symmetric and antisymmetric with antisymmetric. Since the input factors outside $J$ are identities, the product motion on those slots cancels. Trace out the corresponding outputs of both factors. Each partial trace commutes with common rotations on the remaining slots and keeps its transpose sign.

For three pairs the full exchange identity from [Bridge.lean](Bridge.lean) reduces the result to the table and its extra entry. For two pairs each reduced factor is a combination of identity and swap, so only the matching squared pair trace and constants remain. One or zero pairs give only constants. This covers all eight input products. Conversely the [six settings](Moving.md) recover the list. For either model the one-visit statements give the full adaptive statement by the chain rule for probabilities. One can equally work with unnormalized transcript weights to avoid conditioning on zero-probability events.

## How many independent numbers?

For qubits there is a linear dependence $k+t=-2+s_{12}+s_{23}+s_{13}$ by [the quaternion formula](Fixed.md). The three squared pair traces and $k$ are affinely independent. Taking three identical paths and then changing one of the three to a traceless Pauli matrix in turn produces four affinely independent pair lists. The two triples in [Fixed, section 3](Fixed.md) agree in the pair list and differ in $k$.

For $D\ge3$ there are five independent affine coordinates. To see this, set $U_1=I$ and take $U_2,U_3$ diagonal with entries $e^{ia_j},e^{ib_j}$. Then $K=D$. The pair functions have distinct nonconstant Fourier modes with exponents $a_i-a_j$, $b_i-b_j$ and $b_i-a_i-b_j+a_j$. The product defining $T$ has a mode with exponent $a_i-a_j+b_j-b_l$ for distinct $i,j,l$. Its coefficient is positive and no pair has this mode. Thus a constant linear combination forces the coefficient of $T$ to vanish, then each pair coefficient to vanish. A noncommuting pair of matrices moves $K$ off $D$. This rules out the last nontrivial affine relation.

This counts affine coordinates for mixtures. With fewer than three bypasses the independent counts drop to four for $D\ge3$ or three for qubits.

## What remains invisible?

The list classifies experiments in the stated class. It cannot in general identify the devices even modulo frame changes. Independent scalar phases leave the experiments unchanged. Even after removing phases and basis choices, a triple with nonreal $`\mathrm{Tr}\,x\mathrm{Tr}\,y\mathrm{Tr}\,z`$ and its entrywise conjugate give the same list and different complex triple products. Take $U_1=I_3$, $U_2=\mathrm{diag}(1,1,i)$ and $U_3=\mathrm{diag}(1,-1,i)$ to get $(2+i)(1)(-i)=1-2i$. Conjugation reverses the sign of the imaginary part. Such asymmetry requires more than the real comparisons specified here.

The ensemble statements are about expected single-visit observations. Changes correlated across visits, coherent access to the hidden transformation or a quantum reference carried between trials change the set of experiments.
