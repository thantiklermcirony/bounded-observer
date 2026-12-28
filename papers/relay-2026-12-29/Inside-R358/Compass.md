# How observers agree on a direction

**Daniel John Murray · Bounded Observer · R358 · 29 December 2026 · Research draft**

[Illustrated paper](Compass.pdf) · [Study guide](README.md) · [Interactive network](index.html) · [Reproduction](Checks.md)

## 1. What the last comparison changes

Two senders can each reach two readers. Each pair compares notes. All four pairs find a perfectly good explanation of their measurements using a single two-state quantum signal. Can those explanations describe one world in which the laboratories keep using the same instruments?

**Any three of the pairs can be consistent together, while all four are impossible together.** The last comparison closes a loop. In the example below, every common model in the stated class must miss at least one probability by 19.245 percentage points. We construct a model that attains the boundary.

A second question follows. If the reader has more room inside than we thought, how far from uniform must its internal state be to accommodate the discrepancy? For one enlarged model that price can be calculated from the same comparisons.

## 2. A measurement before a map

Give each sender four buttons. Give each reader three binary questions. The sender prepares a qubit. A link can transform the signal and sometimes lose it. The reader asks one question only after successful arrival. The instruments may be unknown. A button must keep its meaning across destinations, and a question across sources. No extra label can reach the reader.

Record the twelve mean signs of the answers on each link in a matrix $E$. Label the four buttons by the columns of $S$ and form three contrasts. Their signed volume is $v$.

```math
S=\begin{pmatrix}1&1&-1&-1\\1&-1&1&-1\\1&-1&-1&1\end{pmatrix},\qquad M=\frac{\sqrt3}{4}ES^T,\qquad v=\det M .
```

The labelling is bookkeeping. It assumes no angles between the preparations. The three coordinates used in the proof come from the state space of a qubit. They say nothing about the number of spatial dimensions or the relative locations of the laboratories.

**The apparatus matters.** An unrecorded timing signal, a common hidden control or a decision to discard events after learning the question can change what the table means.

## 3. When the sign must travel

In the qubit representation, $M=BTA$. The reader supplies the three rows of $B$. The four states, after any successful filter, supply the contrasts in $A$. The trace-preserving part of the link supplies its linear action $T$. Constant offsets cancel. Both endpoint determinants have magnitude at most one. At maximum volume the filtered states form a regular tetrahedron.

An invertible filter preserves the orientation of the four states. In coordinates augmented by their traces, its determinant is positive. Conditioning divides by four positive success probabilities. A singular filter collapses the contrast.

If the channel reverses orientation, rotations put $T$ in negative diagonal form. Positivity on half a Bell state bounds the sum of the three singular values by one. Their product is at most $1/27$.

**Every volume above this magnitude in absolute value must take its sign from its two endpoints.** Multiply along a loop. Every endpoint sign occurs twice. The product is positive. Conversely, when all these loop tests pass, explicit mixtures of four Pauli operations reproduce every requested volume. This converse concerns the volumes. It extends to complete tables in the scaled orthogonal family.

## 4. The size of the disagreement

For three links take $E=S/\sqrt3$. On the fourth, reverse the first row. In every cell the target probability of a specified answer is about 0.788675. Each reader's actual question is held fixed. The specified answer depends on the link and the button.

A determinant alone loses information. The full error proof uses the singular values of the contrast matrix. Put $Q(M)=\sum_i\sqrt{s_i(M)}$. The endpoint bounds imply $Q(M)^2\le3\sum_i s_i(T)$. If each probability differs from its target by less than $1/(3\sqrt3)$, each contrast has the intended sign and $Q(M)>\sqrt3$. A reversing channel cannot do that.

The finite part of the argument checks all 4,096 corners of a twelve-entry box. Concavity extends the bound to its interior. At the boundary reducing all contrasts to one third works, including on the reversed link.

**This is a test of a shared description.** Giving the receiver a larger message containing the route and button can realize all four targets. The mathematics predicts a limit for the specified interface. It does not predict that nature will violate it.

## 5. A hidden way to reverse an answer

Suppose each reader has several copies of a qubit. In a minority of them one question has the opposite convention. This structure arises when three sharp binary observables square to identity and anticommute in pairs. Their ordered product, divided by $i$, distinguishes the two conventions.

Let $\alpha$ be the weight of the minority in the output for a maximally mixed qubit after any filter. In the effective two-state account, the minority acts through a transpose. A partially transposed Bell projector has least eigenvalue $-1/2$. The limit on a mismatched link becomes

```math
3(1-2\sqrt3\,\eta)\le\sum_i s_i(T)\le 1+2\alpha ,
```

where $\eta$ is the largest probability error on the square. At least one link must therefore have $`\alpha\ge1-3\sqrt3\,\eta`$ up to the threshold in section 4.

**Perfect readings force one link entirely into the minority sector.** Making that sector rare in an inventory of available states does not prevent a signal from arriving there. The number of directions and the states actually visited are different physical questions.

## 6. A quantitative meaning for negentropy

For a reader of dimension $D$, use the entropy deficit of the specified output state relative to the uniform state. Entropy is measured in bits. If the minority occupies fraction $\delta$ of the directions, the smallest deficit at fixed weight $\alpha$ is

$$
d(\alpha\Vert\delta)=\alpha\log_2\frac{\alpha}{\delta}+(1-\alpha)\log_2\frac{1-\alpha}{1-\delta}.
$$

Uniform mixing within each sector attains this minimum. For identical minority fractions in the readers and an allowed error $\eta$, the least possible largest deficit on the incompatible square is $`d(\max(\delta,1-3\sqrt3\,\eta)\Vert\delta)`$. The construction sends a controlled fraction into each sector and uses appropriate rotations and uniform noise.

For unequal links there is also an exact network rule. Each link has a price for agreement and one for reversal. Cover every agreement price. On every negative circuit, cover at least its cheapest reversal. These conditions suffice even when circuits overlap.

This is a state cost under explicit assumptions. Inferring heat, energy expenditure or a universal driving law requires further physics.

## 7. Can the laboratory live inside the model?

A separate calculation tests an imperfect quarter turn with two movements of a signal. A fixed Hamiltonian can execute all seven instructions including calibration, using a moving clock excitation, a prepared program, reusable work registers and fresh record slots. The design conserves total excitation number. At the end of each instruction the working registers return to their starting states.

A surprising failure survives this accounting. Two independently oriented references and a particular entangled pair give exactly the same entire state of the finished records. In the second case neither reference has a local orientation. An observer restricted to those records can identify a relation without identifying its physical source.

**The clock eventually rewinds.** The design provides a finite interval in which the readings are available. It does not supply an inexhaustible reserve of fresh memory. The chosen couplings, registration of a result and initial supply of ordered states remain physical inputs.

This is one reason to include the laboratory itself when asking how much of the world an inhabitant could reconstruct.

## 8. What would change the conclusion?

A predeclared design uses 300 trials in each of 48 cells. Require 208 through 264 matches in every cell to reject the shared qubit model. With conditional probability drift at most 0.005 from one fixed table, the false exclusion bound is below 0.059 percent. For the incompatible target the miss bound is below 0.641 percent with complete sampling. These are prospective calculations. No physical trials are reported.

The research package includes the channel and entropy derivations, numerical counterexamples, exact probability checks and Lean proofs of supporting results. The paper does not derive a universal physical law, the qubit premise or the origin of the observer. The question now is when a common dynamics can produce and renew the resources used to learn it.

[1] J. Batle and A. Bednorz, [Dimension witnesses](https://doi.org/10.1103/PhysRevA.105.042433). A. Veitia and S. J. van Enk, [Context independence](https://arxiv.org/abs/1810.05945).

[2] M. Wolf and J. Cirac, [Dividing quantum channels](https://doi.org/10.1007/s00220-008-0411-y). M. B. Ruskai, [Qubit channels](https://arxiv.org/abs/quant-ph/0302032).

[3] G. Gour and colleagues, [Informational nonequilibrium](https://arxiv.org/abs/1309.6586). Full proofs and additional sources accompany this paper in the study guide.
