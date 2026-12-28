# When two spins suffice, and when every pair misses it

**Daniel John Murray · Bounded Observer · R344 · Constructive examples**

[Guide](README.md) · [Wiring and coefficients](Rewire.md) · [Code](small.py) · [Results](small.txt) · [Formal scalar identities](Marginal.lean) · [An alternative with binary strings](Strings.md)

Consider two accounts of the same measurement curve. In I the input is separable between the banks and the reader has a nonseparable yes effect. In II the input is entangled between the banks and both reader effects are separable. Can we tell the accounts apart using just two spins at a time?

**Sometimes.** In the first examples a simple count works. We then give two more machines for which *every* two-spin input measurement agrees, together with a three-spin measurement that distinguishes them. In both cases the whole original curve and all the specified rewiring tests agree. The examples use the same four harmonics of a [previously fitted polynomial](../Inside-R343/Depth.md). There are no new observations.

## 1. A test with 140 fresh inputs

On each launch pick one position uniformly in each bank, independently of one another and the input. Read both occupations on **the same preparation** before the ordinary reader. Score one for disagreement and zero otherwise. Keep every trial. This requires trusted access to both banks. Destructive measurements suffice.

| Candidate pair | I | II |
|---|---:|---:|
| [Original construction](Rewire.md) | 0.36941215 | 0.67549267 |
| [Modified lower blocks in the demonstration](Ticks.md) | 0.36990026 | 0.66678850 |

Conditional on counts $a,b$ the chance of disagreement is $(a+b)/60-2ab/60^2$. The averaged measurement is diagonal. On a block with counts $l,l+j$, the independent low or high choices in $S_0$ give $2p(1-p)$ with $p=(2l+j)/120$. The opposed choices in $B_0$ increase this by $j^2/(2\cdot60^2)$. Add the two constant markers and weight the blocks as in the linked constructions. [Rational square-root bounds](small.py) put I below 0.370 and II above 0.666 for both pairs.

**Prespecified decision.** If at least 73 of 140 independent fresh launches give a disagreement, choose II. Otherwise choose I. Assume one of the four specified machines and an absolute systematic error of at most 0.010 in each complete trial's disagreement probability, including sampling and readout. Under I the error is bounded by the upper binomial tail from 73 at 0.380. Under II use the lower tail through 72 at 0.656. Coupling the outcomes to independent uniform draws proves these bounds even if individual probabilities differ within the bounds. The exact sums are below 0.000465 and 0.000380 respectively. The guarantees exclude unmodelled machines, drift outside the bounds and the cost of establishing the assumptions.

## 2. A pair that defeats all two-spin input tests

Keep the [original four block weights and effects](Rewire.md) on their encoded subspaces. Change the low and high basis vectors and the marker mixture. The following properties hold together.

1. The same 122-row fit and the same opposed assignments I and II hold.
2. Every definite wiring test with whole-bank count rotations has the same probabilities in I and II. The extension allowing arbitrary operations on one side and only these rotations and definite wiring on the other also holds.
3. The reduced input density operators agree on **every named pair of spins**. This includes pairs within one bank. The agreement survives arbitrary whole-bank phase angles.
4. A particular three-spin input observable distinguishes I and II. It conserves the count in each bank.

The last two claims concern measurements on the indicated input subsystem alone, with no later use of the remaining spins or ordinary outcome. The two kinds of experiment in claims 2 and 3 may be chosen on separate launches. We make no assertion about their coherent combination, conditioning the original readout on an intervention, or collecting successive pairs from a single preparation.

### Encoding

Label positions modulo 60. Let $C(A)$ be the normalized, equal, positive superposition of the **distinct** cyclic translates of the occupied set $A$. Write $W_+$ for a uniform one-excitation superposition and $W_-$ for the same with alternating signs $(-1)^i$ at position $i$. A bar complements every occupation in every string without changing its amplitude. Use the same basis in both banks.

| Block | Low | High |
|---|---|---|
| 1 | $`C(\{0,1,2\})`$ | $`C(\{0,15,30,45\})`$ |
| 2 | $`C(\{0,\ldots,5\})`$ | $`C(\{0,\ldots,7\})`$ |
| 58 | $W_+$ | $\overline{W_-}$ |
| 60 | vacuum | full |
| Marker | $W_-$ | $\overline{W_+}$ |

These ten orthonormal vectors are count eigenvectors. Equal weights per position make the single-site occupation of a vector of count $k$ equal to $k/60$. Every low to high cross term vanishes on reduction to any single position. For gaps of at least two, no two supporting strings can coincide off one position. For gap one, no contiguous triple is contained in an equally spaced quadruple.

### How much freedom the markers give

Use the amplitudes $r_j$, their sum $R$ and the constant $d$ from [Rewire](Rewire.md). Put

$$
w=1-4R,\quad h=58/60,\quad M=\sum_j r_j(j/60)^2,\qquad
\lambda=\frac{2M}{wh^2}.
$$

The [bounds](small.txt) give $w\simeq0.335779$, $`0<d-R<w`$ and $\lambda\simeq0.975504$, strictly between zero and one. With probability $w$ draw the marker labels. In I choose matched labels with probability $(1-\lambda)/2$ and opposed labels otherwise. In II use $(1+\lambda)/2$ for matches. Each orientation within a choice is equiprobable. Each local marker marginal is uniform. On the product of marker subspaces the yes effect is $(d-R)/w$ times identity. Reject all mismatched blocks and all unused directions.

The marker is separable in both designs and contributes exactly $d-R$ to the curve. The four active blocks still contribute the old constant and oscillating terms. Local projections recover the same entangled blocks across the bank division as before. In the open-index calculation of [Rewire](Rewire.md), a marker reader now traces out the restricted marker wire with a constant weight, so only the common one-bank marginal survives. Whole-bank rotations act diagonally in this count basis. The old contraction therefore still applies. An arbitrary unitary diagonal in the *physical string basis* need not preserve these new vectors. That stronger extension of the original example is excluded here.

### Agreement on all pairs

The entire marginal of either bank agrees in the two designs. Across banks, every one-site reduction of a fixed count vector is diagonal. The low to high cross terms just shown to vanish remove all remaining off-diagonal terms for a pair of positions. It remains to compare the probability of two ones, because the separate probabilities of a one already agree.

For any two quantities taking values $x_L,x_H$ and $y_L,y_H$ on the two labels, the independent mixture minus the opposed mixture at weight $4r$ contributes $r(x_H-x_L)(y_H-y_L)$. The two marker mixtures give $-w\lambda(x_H-x_L)(y_H-y_L)/2$. For two occupations the active sum is $M$ and the marker contribution is $-w\lambda h^2/2$. They cancel exactly. Hence even complete tomography of every pair on fresh inputs cannot decide between these two stories.

### A third site changes the answer

On adjacent signal positions use the exchange observable

$$
X=|01\rangle\langle10|+|10\rangle\langle01|.
$$

Multiply its outcome by the occupation of any one reference position. The possible products are $-1,0,1$. An exchange measurement can resolve the symmetric and antisymmetric single-excitation states, assigning zero to the other sectors. This is extra access to the signal.

On $W_\pm$ and their complements the expectations of $X$ are $\pm 2/60$. On the other listed vectors they vanish because swapping adjacent unequal bits never gives another string in the same support. The high minus low differences are $-4/60$ on block 58 and $+4/60$ on the marker. Reading the reference occupation removes all low to high cross terms. Thus the difference of the product means, I minus II, is

$$
-\frac4{60}\left(r_{58}h+\frac{M}{h}\right)
\simeq -0.0108708726.
$$

It is strictly negative. Three is therefore the minimum number of input spins a measurement must jointly use **for this pair**. No uniform three-spin recipe for all fits follows. A measurement on one bank alone still fails even with all 60 spins. What matters is which relationships the observer can record.

[Marginal.lean](Marginal.lean) proves the scalar identities, feasible mixing, cancellation and strict separation given the contrasts. [The exact calculation](small.py) checks the orthogonality, supports, all sites, adjacent exchanges and rational bounds. The Hilbert-space reduction and wiring argument above are paper proofs.

## Relation to earlier work

[Walck and Lyons](https://arxiv.org/abs/0808.0859) characterize pure qubit states that are undetermined by the full family of reductions dropping one qubit. [Würflinger and colleagues](https://arxiv.org/abs/1203.4968) show how even separable marginals can force entanglement of compatible global states. Our question concerns two **mixed** inputs, their different readers, a specified response curve, a restricted class of interventions and a chosen bank division. We claim the displayed construction and its scope, without claiming priority for the general observation that local evidence can miss global information.
