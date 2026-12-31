# What two observers have to exchange

[Two clocks](Clocks.md) · [A pair of explanations](Rivals.md) · [Formal comparison theorem](Glue.lean)

Two observers can share a prediction without agreeing on a coordinate system. They have to agree on how a label will be used. This is an assumption that can fail physically.

## A finite translation rule

Give the observers a common list of labels. Each lab has a real vector space of records with a bilinear comparison, a bilinear reuse product and linear steps. Within each lab the named records form a basis. Assume the comparison separates all outputs, so an output is determined by comparing with every basis record. Write the first lab's list as $b_i$ and its pairing as $G$. Have both labs assemble the same three kinds of tables.

| Reading | What it tests |
|---|---|
| $H_{ij}=G(b_i,b_j)$ | Pair comparison |
| $F^M_{ij}=G(b_i,M b_j)$ for each named step $M$ | Action on an input |
| $T_{ijk}=G(b_i,b_j\circ b_k)$ | Reuse of a signed comparison |

Under R514 the signed return need never be prepared as a separate physical state. Compare the two records, keep the output and compare with the third. Average the product of both signs on every branch. Independent preparation and stable bilinear action make the resulting expectation the entry of $T$. Signed combinations are formed after observing the data.

**Translation theorem.** If the tables agree, the unique linear identification taking named records to their counterparts preserves comparison, multiplication and every named step. Hence every finite expression built with these operations has the same reading in both labs. Direct translation equals translation via a third lab using the same list. Every loop of these translations is identity.

**Proof.** The linear map is determined by the two bases. Expand a pairing by bilinearity. The first table makes the identification an isometry for the pairing. Comparing the transported output of a step on a basis input with each target basis element gives the target readings by the second table. Separation forces equality of the outputs. Extend linearly. Repeat with the third table and extend in two arguments. Composition and the loop assertion follow from agreement on a basis. The [Lean proof](Glue.lean) allows arbitrary basis index types and needs separation only on the receiving side. The statement about all expressions follows by structural induction. A normalized basis also transports the weight since it equals one on each basis element. For the R518 full cone, the Jordan product transports the squares and hence the positive cone.

There are at most $16^2$ entries per pair or transition table and $16^3$ per triple table for R518 before symmetry reductions. These are expectation values, each generally requiring repeated trials. The return laws can be checked algebraically on the recovered maps. Comparing some long sequences directly is a control on the assumption that one action is repeated. The theorem does not apply to partial overlaps of labs, undisclosed context changes or an extra unmeasured memory. Consistent labels around a loop are an input. A nontrivial relabeling on return signals a failed premise.

## An observer can find the list

Start with the four named R518 inputs. Close their real span under products by repeatedly adjoining products of current generators until the dimension stops increasing. In the exact case the resulting algebra has dimension 16. Each signed product is a linear combination of physical return branches, so one can instead adjoin independent physical branch outputs. These stay in the four-level sector since their sum and difference do. Positive weight branches may require conditioning. Linear independence is exactly nonsingularity of the pair table on the proposed list. At each strict enlargement the rank increases by at least one. This argument gives finite labels under access to all relevant branches, without a uniform lower bound on their probabilities. It does not require preparing arbitrary pure states.

For any such basis, $L=H^{-1} F^M$ is the coordinate matrix of $M$. Thus $`r(M)=\mathrm{tr}\,L/d^2`$ requires no choice of axes. If estimated tables have operator norm errors $e_H,e_F$ and $\sigma_{\min}(\widehat H)>e_H$, then

```math
\|L-\widehat L\|\le
\frac{e_F+e_H\|\widehat L\|}{\sigma_{\min}(\widehat H)-e_H}.
```

Indeed multiply the difference on the left by $H$ and use $ \widehat H\widehat L=\widehat F^M$. The same bound applies to the normalized trace error by the dimension bound on trace. Poor conditioning can make a formally complete comparison useless.

## A shorter score when pure preparations are available

For a chosen preparation $P$ compare one independent copy with the output of $M$ on a second. In R518 normalization the mean sign is $\mathrm{Tr}(P M(P))$. Average over the following weighted list.

* With probability $1/(d+1)$, choose a uniformly random basis ray in the complex representation.
* Otherwise use a vector with entries of magnitude $1/\sqrt d$. The first phase is one and every other phase independently and uniformly ranges over the fourth roots of unity.

The ensemble has second moment $(I+\mathrm{Swap})/[d(d+1)]$. In a flat vector term the phase average vanishes unless the two unbarred indices and two barred indices match as multisets. Independent randomization of the first phase could be added without changing the ray. Each surviving term contributes $1/[d(d+1)]$ after weighting. The basis term contributes this much again exactly when all indices coincide. In dimension four this requires four basis labels of weight $1/20$ and 64 flat labels of weight $1/80$.

Contracting with the map gives $`s(M)=[\mathrm{Tr}(M(I))+\mathrm{Tr}_{\rm super} M]/[d(d+1)]`$. This is the average gate fidelity identity in the trace-preserving case. The moment argument works here before complete positivity has been established. See [Nielsen](https://arxiv.org/abs/quant-ph/0205035) and [Scott](https://arxiv.org/abs/quant-ph/0604049) for related results.

For positive trace-preserving maps every term is at most one. Equality of the mean to one forces $M(P)=P$ on the whole list by positivity. The second moment gives $`\mathbb E(\mathrm{Tr}\, HP)^2=[(\mathrm{Tr}\,H)^2+\mathrm{Tr}(H^2)]/[d(d+1)]`$ for Hermitian $H$, proving spanning. Thus an exact maximum is equivalent to a full return. Finite samples cannot establish exactness.

## Stable versus shared errors

If every setting samples the same mixture of contexts and each context has the full calibrated model for that trial, pooled exact maxima force exact returns almost surely. In four levels the fraction of contexts failing the ideal clock conclusion is then at most $(1/4-\bar D)16/3$ by the score gap. Even zero failing fraction allows the division to rotate between contexts. For example conjugate the entire device by a swap on alternate days. Without a retained common reference the same scores can assign the active part to opposite partners. Average word scores cannot prove that one object persisted.
