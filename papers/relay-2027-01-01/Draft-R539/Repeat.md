# How much of the experiment must actually be renewed?

**Daniel John Murray · Bounded Observer R539 · Paper theorem**  
[Single pass](Stream.md) · [Replays](repeat.py) · [Numbers](repeat.txt)

A single reader can pool evidence from fresh tapes while keeping only a small verdict register. A cycle that brings everything back to its initial state does not supply the same evidence. Here is an exact separation for the binary experiment.

## 1. Allow a sparse memory spectrum

Keep the one-pass, fixed-order assumptions of [Stream](Stream.md), with gaps $c_i$ in the arrivals. The coherent memory may use a finite set of charges $\Gamma$. Allow arbitrary finite degeneracy, neutral bookkeeping, and fresh uncorrelated work stores prepared in energy eigenstates. Write $\mathcal D=\Gamma-\Gamma$. A walk survives when $d_n=0$ and every prefix difference $d_j$ lies in $\mathcal D$.

The best probability of a correct sign remains $1/2+A/(2N)$, with $A$ the number of surviving walks and $N=2^n$. Necessity is the same covariance argument, now excluding missing differences even inside the diameter. The result depends on the fact that the input coherences are **disjoint complementary pairs**. See [Order](Order.md) for what changes with overlapping pairs.

**Construction.** For each available positive difference $d$ choose a realizing pair of levels. Name them $r(d),r(-d)$ with $r(d)-r(-d)=d$. Use any single charge for $r(0)$. Retain the current signed difference and first bit in basis labels of charge $r(d)$. As before, on input $x$ update $d'=d+c(2x-1)$. If it survives, the outgoing energy change is

$$
 g=r(d)+cx-r(d').
$$

Both complementary computations have the same $g$ by subtraction. Supply a fresh incoming auxiliary with energy $L$ at least the diameter and leave it with energy $L+g$, between zero and $2L+c$. At later steps release the label $x$ XOR first bit. At launch both paths release the same neutral label. Charge and neutral labels coincide on complementary histories. The surviving basis map is injective, as in the single-pass proof. On failure use orthogonal spent labels preserving the input information and retaining no useful phase. These partial isometries extend inside total-energy sectors. The budget here concerns coherent charge levels between arrivals. The source of the blank records and work stores must still be counted.

For equal unit gaps a missing positive difference stops every walk that would cross it. Thus the relevant width is the largest $W$ with all integers $1,\ldots,W$ present in $\mathcal D$. For example $`\{0,1,3\}`$ reaches exactly the same single-pass score as $`\{0,1,2,3\}`$ with enough neutral degeneracy. The spectrum $`\{0,1,4\}`$ has greater span yet behaves like a width-one ladder.

## 2. Many fresh arrivals

Give the reader $r$ full tapes in order, independently prepared **conditional on one common unknown sign**, so the state is $\rho_s^{\otimes r}$. Use fixed order inside each tape. No interleaving, revisits, prior correlation with the reader or shared external phase is allowed. Persistent coherent information can remain across tape boundaries within the same memory constraint.

Let $p=A/N$. The exact optimal probability of being right is

$$
 \boxed{P_r=1-\tfrac12(1-p)^r.}
$$

**Proof.** Replace each tape state by the state obtained by erasing the off-diagonal terms on every nonsurviving pair. This is positive since the pairs are disjoint. In the product expansion each earlier completed tape has net difference zero, whether its factor is diagonal or a surviving coherence. Any term with a forbidden prefix is therefore killed at that prefix even if there is a memory left from earlier tapes. The original and modified product give the same readout statistics to every allowed sequential reader.

On one modified tape the surviving part has total weight $p$. The two signs occupy orthogonal plus and minus directions in this part. The remaining probability $1-p$ has exactly the same state for both signs, supported on the remaining words. In the product, either every tape lies in the common subspace, or the two signs are perfectly distinguished by the first surviving signal. This bounds even an unrestricted measurement of the modified states.

The reader attains the bound with a three-way test at the end of each tape. If the path has returned within the allowed differences, read its relative sign. Otherwise report no result. Keep the first decisive result and consume the rest without changing it. A transition overwriting a temporary flag must retain the old history in spent outputs for a reversible implementation. A conclusive result has no error under these ideal preparations.

## 3. What if only the individual tapes have been checked?

Keep the same one-tape marginals and permit arbitrary correlations between tapes conditional on the sign. The **worst guaranteed** optimum stays at $1/2+p/2$ for every $r\ge1$. The reader can always use the first tape alone.

To see sharpness, let $\Pi$ project onto the surviving words. Each one-tape input is a direct sum of its normalized restrictions to $\Pi$ and $I-\Pi$, with weights $p,1-p$. Draw one common flag with those probabilities and prepare all tapes independently from the corresponding restricted state. Ignore zero-weight cases. Conditional on the surviving flag, perfect success is possible. Conditional on the other flag, every sign-dependent product term has a forbidden prefix and the reader learns nothing. Each whole one-tape state is correct. Testing only single-tape states cannot justify the gain from repetition.

A contrasting example shows how **correlation can make an otherwise blind reader perfect**. Use two unit-gap carriers per tape and a width-zero reader. Each sign state is a half-weight mixture of the entangled one-excitation sign vector and the equal diagonal mixture on $00,11$. Let a fair flag indicate whether the tape has one excitation. With positive sign give the two tapes the same flag. With negative sign give opposite flags. Prepare the corresponding restricted states. Every one-tape marginal remains correct. A reader simply compares the two excitation counts modulo two. It identifies the sign with certainty even though it had success $1/2$ on independent tapes. This extra information was written by the preparer into the relation between tapes. It is outside the independent-source theorem.

## 4. The ledger

With $H$ balanced words in a tape, the full state has rank $N-H/2$ and entropy $n-H/N$ bits. Its eigenvalues are $2/N$ on $H/2$ directions and $1/N$ on $N-H$ directions. Supplying the independent product at once from a pure source needs at least $(N-H/2)^r$ inaccessible dimensions when all tapes are simultaneously present, by Schmidt rank. This counts physical systems traced out, not a thermodynamic heat bill. A sequential generator can use earlier spent degrees of freedom, which must then be included in the history. Neither a fresh supply of work nor a fresh source is obtained by merely copying the verdict.

For example, eight carriers at effective width two give $p=54/256$. The reader needs thirteen independent tapes to exceed 97.5% success. In the common-flag model every additional tape leaves the optimum at $155/256$. This example uses a three-state running verdict, a fresh memory initialization for each attempt and a store for the discarded histories. It never assumes that the same physical mark can be read again as a new independent observation.

The [replay](repeat.py) checks the sparse charge construction, the distinguishability of the restricted product states and the explicit correlated examples. The [formal file](Gap.lean) checks the mode shift, the disappearance at a missing difference, equality of spent charges and the bound $1-(1-p)^r\le rp$. The full repeated experiment and the two countermodels are paper arguments.
