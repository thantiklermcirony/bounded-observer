# Borrow the orientation and keep the answer

**R359 · One supply, sequential readings and exact recovery**

[The sign square](../Inside-R358/Square.md) · [The route record](Record.md) · [One-call supply](Supply.md) · [Reversible circuits](reuse.py) · [Checks](reuse.txt)

The orientation of a reader can tell it which route the signal took. Must the apparatus spend that orientation on every reading? **For the perfect square the same supply can be borrowed and restored exactly, with every answer retained.** For imperfect tables, simply returning the same state on average can leave correlations between answers. Whether recovery can use the recorded answer changes the price.

## 1. What is being counted

Each trial brings a fresh signal qubit and independent uniformly mixed work registers. The only ordered resource allowed into the link is the same $d$-dimensional supply $\tau$ each time. Signal, supply and work registers undergo a unitary $U_e$ for route $e$, before the question is known. No loss is allowed. One register at the output contains the reader's copies with the fixed sharp anticommuting questions of [Supply](Supply.md). Environments can be retained until recovery.

The chosen question has projectors $P_0,P_1$ including identity on spectators. A separate, paid, initially blank answer bit is written by the unitary

$$
W=P_0\otimes I+P_1\otimes X.
$$

The blank can enter only through this operation. A unitary $V$ then recovers the supply. It may depend on the route and the question. Until section 5 it has no access to the recorded bit. It may use the postmeasurement signal itself. Spent registers are put aside and never coupled to later trials. Retain the answer in its fixed reading basis. For each input and question, require that the supply conditional on either answer of positive probability be exactly $\tau$. This is a constraint on the output of the device. It does not require an external purification to be returned.

Controls selecting the interactions, new signals, measurement devices, the blank bits and isolation of spent registers are explicit resources. All bare energies are degenerate. The model counts neither construction nor resetting as free physical processes. The question here concerns sequential access to one apparatus.

## 2. Perfect orientation can be borrowed coherently

Consider first three ordinary links and one with the first sign reversed. Let the reader use copies bearing $(X,Y,Z)$ and others bearing $(-X,Y,Z)$. Use identical tetrahedral inputs. On a chosen route put every occupied supply label into the sector having the required sign. The slot permutation in [Supply](Supply.md) does this whenever the occupied fraction $r/d$ is at most the desired sector fraction $g_e$, with $`r=\mathrm{rank}\,\tau`$. Append a uniform register if necessary to match dimensions.

Write the answer, then apply the inverse permutation to the labels alone. Throughout the occupied sector the question is the same qubit observable on every copy. Therefore the joint operation on the supported input space is identity on the label and its spectator, tensored with the desired qubit-to-answer operation. This remains true on superpositions inside that space, including entanglement with a purifier. The supply returns exactly even if we keep the signal and answer coherently. Repeating the circuit on different signals preserves this identity by composition. Proper rotations needed for more general links can be applied to the signal separately.

For a concrete eight-label example, let the first two copies use the reversal. Support $\tau$ on the first two labels with weights $0.7,0.3$. Leave them there for the reversed link and exchange them with labels three and four for an ordinary link. Undo the exchange after the sharp read. The [calculation](reuse.py) checks all 48 cells and all 216 three-step choices of sign and axis, using entangled signals and a purification of the label. The perfect sector can contain multiple labels with unequal probabilities.

The route record of [Record](Record.md) exists **at the receiver before recovery**. Using the inverse route coupling removes that particular mark while preserving the answer. If the apparatus must remember which route was used, that distinction must also be retained somewhere. Independent trials of the square allow every answer string. Retaining all $m$ answers perfectly therefore takes at least $2^m$ distinguishable record states, achieved by $m$ blank bits. This is a capacity statement, without a claim about heat per trial.

## 3. Exact reuse without access to the answer

Take the scaled orthogonal tables and definitions in [Supply](Supply.md). For a visibility $q_e$, put $w_e=\max(0,(3q_e-1)/2)$. The favourable sector fraction $g_e$ is $1-\delta_j$ for compatible endpoint signs and $\delta_j$ for a mismatched link.

**Criterion.** Under section 1, exact reuse is possible if and only if one choice of endpoint signs gives

```math
\frac rd\,w_e\le g_e\qquad\text{for every link}.
```

For a perfect link this is just the one-call condition. For general visibilities the nonzero eigenvalues no longer help separately. Their number matters.

**Necessity.** Fix the link and question. Feed the maximally mixed qubit and collect the whole system except the answer bit. In the input tensor layout its initial state is $\sigma=\tau\otimes I_N/N$ where $N$ includes signal and work registers. The recovered system has the same layout. Tracing out the answer gives Kraus operators $K_b=V P_b U_e$. Their channel is trace preserving and unital. In particular the Hilbert–Schmidt norm cannot increase, since the intervening projective dephasing is an orthogonal projection in that norm.

The final marginal on the supply is $\tau$. Every state with that marginal is $\sigma+Z$ with $`\mathrm{Tr}_{N}Z=0`$ and hence $\mathrm{Tr}(\sigma Z)=0$. The squared norm is $`\|\sigma\|_2^2+\|Z\|_2^2`$. The norm bound forces $Z=0$. This argument includes all work registers, even those that will be set aside.

Every $K_b$ therefore commutes with $\sigma$. One direct proof is

```math
\sum_b \|K_b\sigma-\sigma K_b\|_2^2
=2\mathrm{Tr}(\sigma^2)-2\mathrm{Tr}\!\left(\sigma\sum_b K_b\sigma K_b^\dagger\right)=0 .
```

Here both normalization identities for the Kraus operators are used. Thus every eigenspace of the original supply is preserved, for any input. For a nonzero eigenvalue of multiplicity $m$, project the final supply onto that eigenspace. Its initial weight is the eigenvalue times $m$. Exact conditional recovery forces the joint probability of this projection and answer $b$ to be that weight times the overall answer probability. Conservation of the eigenspace means the input normalized on that block alone gives exactly that same answer probability.

Replacing $\tau$ by the uniform state on its support thus preserves every table entry, using the same link before question choice. For this replacement $L(g)=\min(1,dg/r)$. The one-call necessity proof in Supply gives the criterion. The mixed probe is legitimate because recovery was required on every input. For known tetrahedral preparations, linearity also gives the mixed probe from their equal mixture.

**Sufficiency.** Diagonalize the supply. Append a uniform label register of size $L$ large enough to make $dL$ compatible with the copy count and to make $pL$ integral, where $p=\min(1,dg_e/r)$. Both requirements are finite since $g_e$ is rational. For each occupied eigenlabel assign precisely $pL$ of its $L$ slots to the good sector and the rest to the other sector. When $p<1$ this uses exactly all good slots. When $p=1$ all occupied slots fit. Complete the assignment arbitrarily to a permutation.

Use the same conditional qubit rotations and uniform Pauli control on every copy of each type, with the final scale chosen as in Supply. Each occupied eigenlabel now has the same visibility $q_e\le(1+2p)/3$ after averaging its uniform controls. Write the answer and undo the slot permutation. The label is diagonal and unchanged, and the visible question has the same distribution for every active eigenlabel. This restores $\tau$ independently of the recorded answer. The construction works on arbitrary signal inputs, since each label implements the same effective response map. Fresh work registers are needed on the next call. In general the spent controls can still be correlated with the supply.

For one common minority fraction $\delta$, let $M=\max_e w_e$ and let $R$ be the largest minimum $w_e$ along a negative cycle, zero if none. The signed graph argument in Supply now gives the largest permitted support fraction

```math
\alpha=\min\{1,(1-\delta)/M,\delta/R\}
```

with terms having zero denominators omitted. In fixed dimension $d$, use rank at most $\lfloor d\alpha\rfloor$. Rank zero means no such device. Since entropy on rank $r$ is at most $\log_2 r$, the infimum of the entropy deficit over finite supplies is $-\log_2\alpha$. Uniform occupied slots attain it when $\alpha$ is rational. Otherwise approach it with rational fractions from below.

In the half-bit example of Supply, $\delta=1/4$, $M=1$, $R=1/2$. The spectrum $(1/2,1/4,1/4,0)$ works once but its occupied fraction $3/4$ exceeds $1/2$. **The least exactly reusable deficit is one bit.** The uniform rank-two spectrum in dimension four and a uniform two-slot register suffice. On the reversed edge put one slot from each occupied label into the minority sector.

## 4. Restoring the marginal can leave a memory

Take equal sector dimensions and a label with probabilities $3/4,1/4$. Route the heavier label to the proper sector for the link. There the visibility is one. Use the improper approximation at visibility $1/3$ on the other label. The mean visibility is $5/6$. Simply undoing the permutation after the read restores the unconditional label probabilities.

Repeat the same cell on fresh signals, keeping that label and using independent uniform Pauli controls. Given the original label, the match probability is $(1+1/\sqrt3)/2$ or $(1+1/(3\sqrt3))/2$. The covariance of two match indicators is the variance of these two probabilities,

$$
\tfrac34\tfrac14\left(\frac{1}{3\sqrt3}\right)^2=\frac1{144}.
$$

The first record has changed the posterior distribution of the label. A register with the same marginal need not be ready for an independent repetition.

## 5. If the answer can control recovery

**Sometimes feedback restores the one-call performance.** In the preceding example use the answer and the current copy to rotate the sharp postmeasurement qubit to $|0\rangle$. Conditional on those controls the starting eigenvector is known, so an ordinary unitary suffices. Swap that clean qubit with the label and flip the new label on one of four equally populated control values. The returned label is exactly $(3/4,1/4)$ independent of the answer. The old label remains in the spent signal. The answer is unchanged. This whole operation is reversible before setting the spent systems aside. The [matrix test](reuse.py) checks both signs, all preparations and all questions. Here the operators $V_b P_b U_e$ need not give a unital channel after the answer is traced out. This is why the rank theorem specifies the recovery interface.

**Feedback does not always suffice.** Fix known tetrahedral preparations and fixed axes. Take $N$ copy labels with just one having the desired reversed convention. Let the supply have spectrum

$$
\left(\pi,\frac{1-\pi}{N-1},\ldots,\frac{1-\pi}{N-1}\right),
\qquad 1/N<\pi<1 .
$$

Request the reversed response at $q=(1+2\pi)/3$. This saturates the one-call bound. Allow an arbitrary answer-controlled recovery unitary, with the bit retained, all uniform work registers included and no additional blank. Exact conditional recovery requires

$$
\pi\le\frac6{N-1}.
$$

To see this, let $R_0$ count uniform ancillary states. The forced good mass on a mixed input is at least $(3q-1)/2=\pi$. The good-sector projector has rank $2R_0$, the same as the input block of the largest eigenvalue. Because the spectral gap is strict, attaining this mass forces the pre-read unitary to take that entire block onto the good sector. In particular the sector weights are constant for all signal inputs.

In coordinates corrected for the requested reversal, the effective linear part is $qI_3$. Its trace $3q$ is bounded by $3\pi+(1-\pi)$. Indeed the normalized channel on the good sector contributes at most three, and the bad sector followed by reflection contributes at most one by the signed Bell bound in [Sector](../Inside-R358/Sector.md). Equality makes the good contribution three. Every diagonal entry is then one, since each is a half-difference of two binary expectations. In particular an input with deterministic ideal negative answer has zero positive probability on that sector.

The four fixed tetrahedral preparations span the Hermitian qubit operators, so the specified response and the unnormalized conditional recovery identity extend to that eigenstate by linearity. For this probe the positive probability is $(1-q)/2=(1-\pi)/3$. Its entire weight comes from the flat bad block. Before normalization the selected state has largest eigenvalue at most $(1-\pi)/((N-1)R_0)$ by compression with the sharp projector. Thus even after a unitary chosen by this answer the normalized largest eigenvalue is at most $3/((N-1)R_0)$. Recovering the heavy label requires mass $\pi$ in a projector of rank $2R_0$. This proves the bound, including unused uniform ancillas. At $N=16,\pi=3/4$ the upper bound is $2/5$, so the supply cannot be restored this way. The argument gives a necessary obstruction, not a complete criterion with feedback.

The written results concern exact sequential use with specified interfaces. They leave open the cost of producing fresh signals, routing the controls, isolating earlier records and preparing the blanks under a common physical dynamics. All [numerical checks](reuse.txt) are synthetic.
