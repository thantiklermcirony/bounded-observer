# A shared word and a quantum response from three sites

**Daniel John Murray · Bounded Observer R529 · Paper proof for review**  
[Offset measurement](Offset.md) · [Two-reader test](Two.md) · [Earlier seven-site route](Inside.md) · [Examples](three.py)

## One state, two comparisons

Three separated laboratories receive the same unknown joint finite quantum state on each fresh attempt. Include all their controllers and usable prior correlations. Nothing history-dependent arrives after the choice of questions. The question generator is independent of the preparation. Retain all responses. The reference gets only a mask, answers one sign and must use the same measurement on that mask in both comparisons. The two other laboratories may have different local inputs for the different comparisons. They receive no information about the reference answer before commitment.

1. **Count distinct records.** Give the reference $s+t+v$, and the two helpers $s,t$, with $s,t$ independent uniform masks and $v$ a hidden offset. Record the product of their three signs. This gives the response $F(v)$ and $\beta=F(0)$ from [Offset](Offset.md).
2. **Test what the records let the readers do.** Give the reference a mask $u$ and supply both readers with $u$. Then supply independent-of-source edge questions $i,i+h$ modulo three, with $i$ uniform on three indices and $h$ a fair bit. The reference never sees the edge. Let $f=0$ for reference sign plus and $1$ for minus. Count a win if the product of the two reader signs is $(-1)^{fh}$. Score each mask using $\Delta_u=6(1-b_u)+3\sqrt3 b_u-Y_u$, where $b_u=\Pr[f=1|u]$ and $Y_u=12\Pr[\text{win}|u]-6$. A constant reference answer is allowed. Use the measured prior for each mask.

The first check alone has perfect classical realizations. In the second, a negative reference sign demands an optimal chained Bell response for exact saturation. The reference is itself a physical part of the tested system, with no trusted answer key.

## Exact result

Suppose $\beta=1$ and $\Delta_u=0$ for every mask. Then the reference signs are jointly readable on the occupied support. Their common answer table in each sector has the form

```math
a_u=\lambda\,(-1)^{x\cdot u},
\qquad\lambda\in\{+1,-1\},\quad x\in\{0,1\}^n.
```

All three sites can recover the same pair $(\lambda,x)$. While the response $F(v)$ need not reveal the intercept $\lambda$, it gives the complete distribution of the slope word $x$. Let $p_x$ denote that distribution and let $D$ be the number of positive entries. Then

```math
d_{\rm ref}\ge D,\qquad d_{\rm reader}\ge 2D-\mathbf1_{\{p_0>0\}},\qquad
\mathcal C\ge 2H(p)+2(1-p_0)
```

where $\mathcal C$ is the sum of local von Neumann entropies minus the joint entropy in bits. All three lower bounds are attainable together for any specified distribution $p$, allowing the intercept to be chosen freely.

In particular, when $F$ vanishes at every nonzero offset the word is uniform. The individual minimum dimensions are $2^n,2^{n+1}-1,2^{n+1}-1$ and the minimum total correlation is $2n+2(1-2^{-n})$. The alphabet of masks and the finite quantum composition rule are supplied. A uniform history, separate classical memory cells and a shared pair on every trial were not assumed.

## Why each step follows

**A common table.** Condition on the reference question and answer. The two laboratories share a state independent of the edge. By the [two-reader inequalities](Two.md), each site has a local sign projection perfectly predicting that answer. Use constant predictions for a deterministic answer. For a purification $\psi$, the reference contraction $R_u$ obeys

$$
R_u\psi=P_u\psi=Q_u\psi
$$

for reflections on the two different readers. Indeed the correlations are one and the operators have norm at most one. Each operator preserves its local occupied support, since its action on the state can be performed remotely. This follows by taking Schmidt components across that local cut. Also $R_u^2\psi=\psi$. For any two masks,

$$
R_uR_v\psi=Q_vP_u\psi=P_uQ_v\psi=R_vR_u\psi.
$$

Equality on the purification implies equality on the local support. Repeat at each reader using the other two representatives. Joint sign tables therefore exist on all three local supports, and agree with probability one because each bit does. This needs two disjoint remote systems. A single partner can predict either of two incompatible measurements on an entangled pair.

**The affine form.** Project onto a positive-weight reference table $a$, and write $\phi$ for the resulting normalized vector. Projection on the reference commutes with both helpers' parity questions. Since the additive test is perfect and every mask pair has positive probability, its conditional signs satisfy $B_s\phi=a_{s+t} C_t\phi$ for every $s,t$ (use local reflection dilations). Taking $s=0$ or $t=0$ yields $a_{s+t}=a_0 a_s a_t$. Thus $a_0 a_s$ is a character. Its values on the $n$ unit masks give exactly $x$. At offset $v$ the conditional product is $a_{s+t+v}a_{s+t}=\chi_x(v)$. Averaging over sectors gives $F(v)=\sum_x p_x\chi_x(v)$ and the inversion in [Offset](Offset.md).

**Why the word costs additional space.** Orthogonal table sectors are locally distinguishable. Every nonzero $x$ has some negative sign, regardless of intercept. Conditioning further on the full reference table leaves the reader pair at the Bell maximum on every negative mask, since a positive mixture attains a ceiling only if every contributing term does. Here the refinement is legitimate because the reference signs commute on their support. Each reader therefore needs local rank at least two in this sector. A pure local marginal would be product with the rest. The [chained self-testing theorem](https://arxiv.org/pdf/1511.09220#page=9) gives a local extraction of a Bell pair and hence at least two bits of conditional mutual information on the reader pair. The all-zero slope may require just one dimension. If its intercept is negative it costs more.

Dephase the reference table locally, which cannot increase total correlation. Since the label is now orthogonally readable at all three sites, the unconditional total correlation is at least twice its entropy plus the mean conditional mutual information between the two readers. The entropy of the full table is at least $H(p)$. This proves the claimed bounds even in the presence of coherence between the initial labels.

**A matching realization.** Give all three sites the orthogonal word label with law $p$. Always use positive intercept. Give the two readers one Bell pair inside every nonzero word block. A single product line suffices at the zero word. The parity questions use the signs of the word on each mask. For a positive reference answer output fixed plus signs. For a negative one use the ideal Bell strategy. The readers learn which case from their own word and the supplied mask. They need only one pair per active word, since each copy is queried once. This construction saturates all the minima.

## What survives imperfect scores

The offset bound $\beta^4/Q$ holds at any score with $Q>0$. For the two-reader part the [joint error inequality](Two.md) bounds the sum of individual optimal errors for predicting the reference at mask $u$ by $2\Delta_u/3$. Hence the probability of any disagreement on that single question is at most that value. By the [reserved-site argument](Transfer.md), there are ordered projection readouts on the three sites for which

$$
\Pr[\text{any full tables differ}]\le\min(1,4\sum_u\Delta_u).
$$

This bound can be applied to a subset of masks with a sum over just those masks. The measurement is an alternative readout on fresh copies. The two noisy bounds concern potentially different decoders. The [joint noisy proof](Joint.md) separately bounds the storage needed when both comparisons are imperfect. It uses a sequential measurement to account for disturbance. The [exact menu theorem](Menu.md) needs only a suitable set of $n+1$ active masks at perfection.

## What can be distinguished experimentally?

A finite experiment can exclude a specified low dimension, blindness of a reader or a classical local explanation with a specified confidence rule. Exact saturation and exact uniformity are population statements. Use the [offset design](Trial.md) for a dimension test, [known fair comparison](Two.md) for an external fair label or [unknown prior](Unknown.md) for a genuinely internal reference. Multiple tests require a precommitted decision rule.

This construction requires isolation, a common preparation across contexts and the quantum measurement rules. It does not imply that a shared record was made by irreversible dynamics. The same input state could be prepared many ways.
