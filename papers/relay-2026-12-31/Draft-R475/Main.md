# A record that survives the return

**Daniel John Murray · Bounded Observer · R475 · 31 December 2026 · Local research draft**

[Guide](README.md) · [Explore the measurement](Compare.html) · [Finite certificate](Finite.md) · [Two separate readers](Order.md)

## Abstract

In the [R474 walk](../Draft-R474/Main.md) a returning carrier undoes its earlier sign flips. This does not erase a relative phase. We keep every interaction and the three-state alphabet fixed. Two new preparations leave a record on the incident side while the source and the mirror recover their initial basis values. The second stores an answer in the exchange symmetry of two adjacent cells. For either source sign a joint test succeeds with probability above 99.8% in a finite ring. Given equal priors, **any measurement of all stationary cells except the source and either one of the pair succeeds at most 50.000341%**. The same ceiling holds for reading every sign outside the source in its sign basis. The distinction is about access to a relation between two cells. We give a separate bound for placing useful copies in two independent detectors.

## 1. What has changed since the earlier result?

On a ring of $N$ sites there is a moving carrier and a stationary cell at every site, with sign $`s_j\in\{0,1,-1\}`$. A fixed step acts on a twenty-component carrier and the cells. In [the full definition](../Draft-R474/Main.md) take
$$
 W=(I-iR)(I+iS)/2,\qquad T_1=T_2=I,\qquad
 T_3|z,s\rangle=|z+1,F_zs\rangle,\qquad
 T_4|z,s\rangle=e^{i\mu s_z}|z,s\rangle,\quad \cos\mu=2/3,\quad 0<\mu<\pi/2.
$$
Here $F_z$ negates the sign at $z$. The inverse traversal performs that same negation on arrival. The step is the same at every site and on every tick. We change the initial material, incident packet and readout.

Given a basis word, its orbit has a simple description. At lifted position $bN+z$ the sign at $j$ is $`(-1)^{b+[j<z]}s_j`$, with $b=0,1$. The bit $b$ changes on crossing the seam. This gives an invariant double ring for each initial word. Both packet components start on the first sheet in a common blank interval to the left of the device. Returning to this interval on the first sheet restores every basis label. The phase acquired by a component depends on the initial word.

The earlier erasure theorem still applies. If the initial signs are all definite and the same lifted position is reached, there is only one possible final sign configuration. A coherent superposition of **two** initial patterns can return with a measurable change of phase between them. The distinction survives tracing out the carrier only if the two returning waves have enough overlap. The [finite test](Finite.md) includes that overlap.

## 2. Two devices under one rule

All unspecified cells are blank. The source is a basis sign $\sigma=\pm1$. Parentheses with an exponent denote repetitions.

| Design | Initial word from left to right | Initial detector | Readout |
|---|---|---|---|
| Single cell | $q,0,0,\sigma,0,(-,0)^{16}$ | $(\lvert+\rangle+\lvert-\rangle)/\sqrt2$ | Compare to a calibrated phase |
| Adjacent pair | $q,-q,0,\sigma,0,(+)^{32}$ | $(\lvert+-\rangle-\lvert-+\rangle)/\sqrt2$ | Compare exchange symmetry |

In each row $q$ labels the two branches of the stated superposition. The pair is a single logical detector. Let $X$ exchange the two adjacent cells. The two outcomes are the projections $(I-X)/2$ and $(I+X)/2$. Antisymmetric predicts positive and symmetric predicts negative. On the left interval the two possible patterns are $|+-\rangle$ and $|-+\rangle$, so these projections test their difference and sum. At the site between the two detector bonds, exactly one sign has flipped. Both $|++\rangle$ and $|--\rangle$ then give symmetric outcomes. [Direct full-state tests](direct.txt) include this case.

For the single cell we measure in the basis $(|+\rangle\pm b_0|-\rangle)/\sqrt2$ with $b_0=(29468+8085i)/30557$. The [stationary calculation](Root.md) explains the choice. At one frequency an ideal infinite reflector acts as a controlled sign change up to local phases. A finite reflector gives an explicit approximation over a band. The pair uses a different frequency and mirror. Its finite bounds are independent of a stationary approximation.

## 3. What is certified on the ring?

The 2,597-site calculation counts success only on a subspace where the carrier is in the common left interval, the source has its original sign, the mirror has its original signs and the detector gives the intended answer. The probabilities are unconditional. Observing just the detector includes this success event.

| Design | Allowed ticks inclusive | Positive input | Negative input |
|---|---:|---:|---:|
| One cell | 22,912–23,168 | >99.8379% | >99.9800% |
| Exchange of two cells | 16,256–16,512 | >99.8776% | >99.8011% |

The bounds apply to any single chosen tick in the window after free evolution. There is also a **sequence** result. For ideal projective readings of the same observable, the probability that every scheduled reading is right, even at all 257 ticks, has the same lower bound. The [proof](Finite.md) protects a common part of the state throughout the interval. It requires the correct-outcome operation to act as identity on that part. A destructive measurement, individual sign reads, detector noise or an arbitrary instrument with the same outcome probabilities need not satisfy this. Repeated answers carry the same bit.

A return here refers to location and restoration at readout. It assigns no unique trajectory to the wave, makes no assertion that every amplitude crossed the source and does not condition on a past crossing.

## 4. Where is the answer?

For the pair, fix a source value and an observation time during free evolution. Omit the carrier. At a common physical position, histories on opposite sheets differ at the source. Tracing out the source therefore removes all interference between sheets. On the same sheet the two initial words differ at **both** detector cells, whatever the current position. Tracing out either one removes the remaining inter-word cross terms. Within a fixed word, sheet and position the stationary configuration is a single basis vector.

Consequently the state on all remaining stationary cells is diagonal. Its probabilities can be obtained by first sampling $q$ uniformly, then sampling the lifted position from that branch and writing the corresponding signs. This is also the distribution of a full sign-basis read outside the source if both cells are kept. The two branch norms stay equal because their invariant orbits are orthogonal. This argument applies to measurements on one free snapshot. It does not grant a reader access to successive interacting probes or the carrier.

Couple this classical distribution to a reference experiment using the same $q$ and simply returning the initial signs outside the source. The reference distribution is common to both inputs. On the restored interval the displays agree exactly. For each sign, the [separate bound on failure to return](Finite.md) gives a tighter allowance for disagreement than counting every detector error. It gives
$$
 \epsilon_+=35715/10^{10},\qquad \epsilon_-=32343/10^{10} .
$$
Any decision on a diagonal state has acceptance probabilities in $[0,1]$ on its basis strings. Its mean differs from the reference by at most the corresponding disagreement probability. Thus the best possible equal-prior guess with the stated restricted access satisfies
$$
 P_{\rm restricted}\le\frac{1+\epsilon_++\epsilon_-}{2}=0.5000034029.
$$
The equal-prior exchange test exceeds $0.998394245$. At the centre tick a [floating-point cross-check](access.txt) gives $0.500000006$ for reading every sign outside the source. The bound above covers the whole window. The two conclusions concern the same preparation, time and dynamics. [Selected counting and decision steps](Relation.lean) are formalized.

## 5. What reference does a reader need?

For every common change of basis $U$ on the two signs, the swap commutes with $U\otimes U$. The incident antisymmetric state changes by the scalar $\det U$. The input preparation as a ray and the final test are independent of a common choice of sign basis. This holds at the endpoints. The dynamics still distinguish the signs, the quiet state and the direction of motion. Different uncontrolled rotations of the two detector cells can remove the contrast.

**The readers may compare ordinary local results.** With a shared sign basis, let each reader measure in the two directions $(|+\rangle\pm|-\rangle)/\sqrt2$. Opposite outcomes identify the singlet and equal outcomes identify its symmetric partner on the restored interval. Thus comparing their results also attains the guarded single-read guarantee. Each individual result remains nearly useless. This alternative needs aligned measurements and communication. An exchange projection itself is invariant under a common rotation. Reading the two signs separately in their original basis discards the phase.

To quantify the resource, replace the initial singlet by a mixture with weight $v$ on that state and $1-v$ on the equally weighted incoherent alternatives $|+-\rangle,|-+\rangle$. The arriving probability $R_s$ on the restored region is unchanged since the two sign strings there are orthogonal. The incoherent component gives either parity with probability one half there. If $J_s$ is the coherent joint success on that region, the new joint success is exactly
$$
 v J_s+(1-v)R_s/2.
$$
With $B_s$ the certified lower bound for that source, the probability of a correct parity read anywhere is at least $(1+v)B_s/2$ and at most $1-(1-v)B_s/2$. These bounds describe preparation dephasing. No environmental noise during the walk is included.

## 6. Scope

The apparatus uses an ordered ring, prescribed quantum dynamics, a prepared pulse, a chosen source, a mirror, coherence and an external final comparison. It establishes neither irreversible storage nor a mechanism that prepares this state by itself. In particular, the two cells giving a joint answer do not make two independently informed observers. [The separate-reader bound](Order.md) and [its single-site consequence](Local.md) quantify a different problem.

Reflection phases have been used to implement controlled gates, for example by [Duan and Kimble](https://arxiv.org/abs/quant-ph/0309187). Communication with two spins without a shared Cartesian frame appears in [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0302111). The present question concerns a fixed moving and writing rule, the finite probabilities after return and the comparison between allowed readings. The antecedents do not establish those numerical results. This study makes no priority claim for exchange measurements, scattering gates or relational encodings.
