# Why an inside observer's records are quantum

Draft for The Bounded Observer, 15 December 2026. Status: **[D]**. The steps are proved below from named premises and two imported theorems. They await independent review.

**Added 16 December 2026.** The algebras used below are called *Euclidean* in the books. No space is meant. The word says that squares add up to nothing only if each of them is nothing. Theorem 2 of [`THE_ONE_LAW.md`](THE_ONE_LAW.md) asks something like it of one traveller: going out and coming back leaves more than nothing, unless nothing was done. The proof that now carries the programme is in section 2 there, and a machine has checked it **[Lean]** (`one_law_iff_quantum`). It needs neither these algebras nor any of the premises below. But it puts in other things, crowds of every size and mixtures with complex numbers among them. And it lets classical records pass, which the premises below shut out.

## 1. Result

The capstone assumes H1 (homogeneity), H2 (self-duality) and H3 (the reading–generator correspondence). This note replaces them with four principles about observing from inside. From those principles, every record system is the complex quantum one, $`\mathrm{Herm}_n(\mathbb C)`$.

The decisive principle is short: **there is no outside ignorance.** Whatever one observer lacks is held elsewhere in nature. A classical bounded universe violates it, which is why boundedness alone was never enough.

The route is not new in its main parts. Section 6 gives the credit.

This derivation uses I3 in its strong form, which assumes that any two systems can be joined. [`LOCAL_CHARTS.md`](LOCAL_CHARTS.md) gives a second route without that assumption. There H3 is kept as a premise instead of being derived.

## 2. The four principles

A system has a finite-dimensional cone $A_+$ of unnormalized states and the dual cone $`A_+^*`$ of readings, with unit reading $u$. All effects $0\le a\le u$ are allowed. An *interior* state gives every nonzero effect positive probability. A *sharp reading* $`\{x_i\}`$ is a maximal set of perfectly distinguishing alternatives, with $\sum_ix_i=u$.

Three background assumptions are used throughout. The cone $A_+$ is closed, pointed and generating, so $u$ is interior in $`A_+^*`$. All sharp readings of a system have the same number $n$ of alternatives, its *capacity*. A state $\omega$ of a composite gives joint probabilities $\omega(a,b)$ that are linear in each reading and do not signal, so each part has a well-defined local record.

**I1. No outside ignorance.** Every interior state $\alpha$ of $A$ is the local record of a pure state of a whole $A\bar A$, where $\bar A$ is a copy of $A$. Every way of splitting $\alpha$ into alternatives, $\alpha=\sum_i\alpha_i$, is produced by some reading on $\bar A$.

*Meaning:* I am uncertain only because I am a part, and whatever would resolve my uncertainty is recorded elsewhere inside.

**I2. Shared facts.** There is a fixed linear cone isomorphism $`\gamma:A_+^*\to\bar A_+^*`$, written $\bar a=\gamma(a)$, carrying the unit to the unit and sharp readings to sharp readings. It says which reading on the copy corresponds to which reading on the original. Some state $\eta$ of $A\bar A$ makes corresponding sharp readings agree, $\eta(x_i,\bar x_j)=\delta_{ij}/n$, and is symmetric, $\eta(a,\bar b)=\eta(b,\bar a)$ for all $a,b$. Every interior state is a mixture $\sum_it_i\hat x_i$ of the alternatives of some sharp reading, where $`\hat x_i=n\,\eta(\cdot,\bar x_i)`$.

*Meaning:* a fact is something two records can hold alike.

The map $\gamma$ cannot be taken for granted. In complex quantum theory it is the transpose, $\bar x=x^T$, which gives $\eta(a,\bar b)=\mathrm{Tr}(ab)/n$. With the naive copy $x\mapsto x$, the state $|\Phi^+\rangle$ makes two $\sigma_y$ readings always disagree.

**I3. The whole is its overlaps.** A composite is a system of the same kind. Its state is fixed by the joint statistics of readings on its parts, and its capacity is the product of their capacities.

*Meaning:* this is the definition of nature in the previous note. There is nothing in the whole beyond how its records fit together.

**I4. Local actions stay valid.** A valid operation on a part, including reading a label it carries, remains valid when the part belongs to a whole.

A system of capacity 2, a yes-or-no distinction, is also assumed to exist.

## 3. Derivation

**Step 1. I1 gives homogeneity (H1).** For interior $\alpha$, let $\omega_\alpha$ be its whole and define $\hat\omega_\alpha(b)=\omega_\alpha(\cdot,b)$, a positive linear map from $`\bar A_+^*`$ to $A_+$. Since $\alpha$ is interior, for every $x\in A_+$ there is $\epsilon>0$ with $\epsilon x\le\alpha$. Split $\alpha=\epsilon x+(\alpha-\epsilon x)$. I1 gives an effect $b$ with $\hat\omega_\alpha(b)=\epsilon x$, so $\hat\omega_\alpha(b/\epsilon)=x$. The map therefore carries $`\bar A_+^*`$ onto $A_+$. The dimensions are equal because $\bar A$ is a copy, so it is one-to-one, and its inverse is positive. Thus $\hat\omega_\alpha$ is a cone isomorphism with $\hat\omega_\alpha(\bar u)=\alpha$. For any two interior states, $\hat\omega_\alpha\hat\omega_\beta^{-1}$ is a cone automorphism taking $\beta$ to $\alpha$. $\square$

This step uses only the second half of I1, that every splitting can be produced from elsewhere. The purity of the whole does its work in Step 3.

**Step 2. I2 gives self-duality (H2).** Define $`\hat\eta:A^*\to A`$ by $\hat\eta(a)=\eta(\cdot,\bar a)$. It is linear because $\gamma$ is, and it maps $`A_+^*`$ into $A_+$.

*It is a cone isomorphism.* Every interior state is $\sum_it_i\hat x_i=\hat\eta(n\sum_it_ix_i)$ with $t_i\ge0$. Interior states span $A$, and $`\dim A^*=\dim A`$, so $\hat\eta$ is invertible. Its inverse maps interior states into $`A_+^*`$ and, because $`A_+^*`$ is closed, maps all of $A_+$ into it.

*$`\hat\eta(u)`$ is interior.* Suppose a nonzero $`y\in A_+^*`$ had $y(\hat\eta(u))=0$. Every $`b\in A_+^*`$ satisfies $b\le\lambda u$ for some $\lambda>0$, so $0\le y(\hat\eta(b))\le\lambda y(\hat\eta(u))=0$. Then $y$ vanishes on $`\hat\eta(A_+^*)=A_+`$, forcing $y=0$.

*Every reading is a combination of one sharp reading.* Take any $`a\in A^*`$. For large $c$, $\hat\eta(a+cu)$ is interior, so by I2 it equals $\sum_is_i\hat x_i=\hat\eta(n\sum_is_ix_i)$ for some sharp reading. Since $\hat\eta$ is one-to-one, $a+cu=n\sum_is_ix_i$. With $\sum_ix_i=u$ and $r_i=ns_i-c$, this gives $a=\sum_ir_ix_i$.

*Inner product.* Put $\langle a,b\rangle=\eta(a,\bar b)$, which is symmetric by I2. Then

```math
\langle a,a\rangle=\sum_{i,j}r_ir_j\,\eta(x_i,\bar x_j)=\frac1n\sum_ir_i^2.
```

If this is zero, every $r_i=0$ and so $a=0$. The form is positive definite.

*Self-duality.* We have $\langle a,b\rangle=a(\hat\eta(b))$. This is nonnegative for every $`a\in A_+^*`$ exactly when $\hat\eta(b)\in A_+$, because $A_+$ is closed, and that holds exactly when $`b\in A_+^*`$. So the cone of readings equals its own dual. $\square$

**Step 3. I1, I3 and I4 exclude classical labels.** Homogeneous self-dual cones are the positive cones of Euclidean Jordan algebras (Koecher–Vinberg). Suppose $A$ splits as $A_1\oplus A_2$, both nonzero. Its label reading acts by projections with $P_1+P_2=\mathrm{id}$ and $P_2P_1=0$. Let $\alpha$ be interior, so $P_1\alpha$ and $P_2\alpha$ are nonzero, and let $\omega$ be its pure whole from I1. By I4, $\omega_k=(P_k\otimes\mathrm{id})\omega$ are valid unnormalized states of the whole. On every product reading,

```math
(\omega_1+\omega_2)(a,b)=\omega\big((P_1^*+P_2^*)a,b\big)=\omega(a,b),
```

so $\omega=\omega_1+\omega_2$ by I3. Neither part is zero, since $\omega_k(\cdot,\bar u)=P_k\alpha$. Purity then gives $\omega_1=\lambda\omega$ with $\lambda>0$. Reading $\bar u$ gives $P_1\alpha=\lambda\alpha$, and applying $P_2$ gives $P_2\alpha=0$, a contradiction. $\square$

I3 is essential here. Without it, a labelled system can have a pure whole: the pure state and its label-split mixture agree on every product reading and differ only in what those readings miss. Ordinary fermions are a physical case. A single site is an occupied-or-empty label, yet its uncertainty can come from a pure two-site whole.

Every system is therefore simple. In particular, a classical system of capacity above 1 is impossible: its definite wholes have only definite parts, so its uncertainty must come from outside.

**Step 4. I3 selects the complex numbers.** A simple system of capacity 2 is a ball in $d\ge2$ directions, of dimension $d+1$. Two of them form a simple system (Step 3) of capacity 4 and dimension $(d+1)^2$ (I3). The classification allows only

| Capacity 4 | Dimension | Equal to $(d+1)^2$? |
| --- | ---: | --- |
| Real | 10 | No |
| **Complex** | **16** | **Yes, $d=3$** |
| Quaternionic | 28 | No |

So a yes-or-no record has exactly three independent directions and is a qubit.

Join any system of capacity $n\ge3$ and dimension $D$ to a qubit. The whole has capacity $2n$ and dimension $4D$, which must equal $n(2n+1)$, $4n^2$ or $2n(4n-1)$. Compare each case with those three values in order:

- Real, $4D=2n^2+2n$: equality needs $n=0$, $`n\in\{0,1\}`$ or $`n\in\{0,\tfrac23\}`$.
- Quaternionic, $4D=8n^2-4n$: equality needs $`n\in\{0,\tfrac56\}`$, $`n\in\{0,1\}`$ or $n=0$.
- Exceptional, $n=3$, $4D=108$: the allowed values are $21$, $36$ and $66$.
- Complex, $4D=4n^2$: equality with the complex value holds for every $n$.

So for all $n\ge3$ only $D=n^2$ works. Every system is $`\mathrm{Herm}_n(\mathbb C)`$. $\square$

**H3 is now a consequence.** For $`\mathrm{Herm}_n(\mathbb C)`$, $\phi(x)=i[x,\cdot]$ supplies the correspondence.

## 4. What each kind of universe breaks

| Universe | Breaks |
| --- | --- |
| Classical | I1: its ignorance must come from outside |
| Square-shaped "super-quantum" systems | I1: the state space is not homogeneous |
| Real quantum | I3: 10 dimensions, where overlaps supply 9 |
| Quaternionic quantum | I3: 28 dimensions, where overlaps supply 36 |
| Complex quantum | None |

Complex quantum theory does satisfy all four: purification gives I1, and the maximally entangled state with its conjugate partner gives I2.

This also explains the previous note's table of $2$, $2\sqrt2$ and $4$. The classical and square-shaped universes are excluded. The limit $2\sqrt2$ then needs one more result: no-signalling correlations between *two* locally quantum systems are quantum ([Barnum and others, 2010](https://arxiv.org/abs/0910.3952)). That covers this table, which has two parties. It fails for three or more: [Acín and others, 2010](https://arxiv.org/abs/0911.3606) prove a gap there. Quantum correlations among many observers need the full tensor-product rule, which [`COMPOSITES.md`](COMPOSITES.md) derives wherever a joint chart exists.

## 5. What has and has not been explained

**Gained.** Four technical or unexplained features now have an inside reading. Homogeneity says ignorance can always be resolved from within. Self-duality says facts can be shared. The complex numbers are what make the whole equal to its overlaps. The three directions of a yes-or-no record come from $16=4^2$. These are directions of a qubit, not yet directions of space.

**The leap that remains.** Boundedness does not imply I1–I4. I1 is strictly stronger than "there is no outside observer". A classical universe can contain only bounded inside observers and still have pure chance or unrecorded facts. The claim is:

> **[H] Inside completeness.** Nature contains no ignorance that some other part of nature could not resolve.

It is a claim about the world, not a truth of logic. I2 also carries real weight: its demand that every state be a mixture of mutually exclusive alternatives is an assumption. In I3, the capacity clause cannot simply be dropped, because the dimension count then also admits a real composite of capacity 8 with $d=5$.

**What it does not give.** It does not give the actual dynamics, the constants, gravity, or a different statistic for any quantum experiment. [`PREDICTION.md`](PREDICTION.md) finds a difference in which particles can exist, but only if I3 holds between disconnected regions. This note covers finite-dimensional systems. Step 4 fixes the composite's type. [`COMPOSITES.md`](COMPOSITES.md) derives the tensor-product rule for its parts, with two added premises, and shows where one shared convention for $i$ can fail.

**How it could be wrong.** I1 fails if some process loses information irretrievably, beyond any environment that could hold it. Fundamental collapse and true information loss in black holes would both do this. I3 fails if a whole carries a property invisible to all joint readings of its parts. Tests of real against complex quantum theory probe I3. A photonic experiment reported excluding the real version. Hoffreumon and Woods dispute this: if sources are required only to *show* no correlation, rather than to be product states in the mathematics, they prove that real quantum theory matches every such result. If they are right, choosing complex over real numbers is a choice about how wholes are composed, and no experiment of this kind can check it. That would weaken I3 as a testable claim.

## 5a. The frontier: where both notes stop

**I1 has no largest system [P].** A system of capacity $n\ge2$ needs a copy beside it, and by I3 the pair has capacity $n^2>n$. So no finite system can be the whole of nature with I1 holding for every system. If the whole had finite capacity $N$, I1 could hold only for parts with $n\le\sqrt N$: those no larger than half the universe, counted in bits. Nature must then be an unbounded web of bounded records, or I1 holds only for small enough parts.

**One trace of the outside remains.** I3 assumes that any two systems can be joined. The closure theorem in [`NATURE_FROM_INSIDE.md`](NATURE_FROM_INSIDE.md) assumes that any two charts fit in a larger one. The two are not identical, but they share one idea: that a joint view is always possible.

> **Main open problem.** What replaces I3 when charts are local and causal, so that some pairs of records can never share a larger chart, and which records overlap is itself part of the dynamics?

[`LOCAL_CHARTS.md`](LOCAL_CHARTS.md) answers the first half. I3 is replaced by relays through overlapping charts, and the complex numbers then come from H3 inside each chart instead of from Step 4. Ordinary fermions satisfy that version, so the prediction in `PREDICTION.md` no longer follows. The second half, where overlap is dynamical, remains open. Gravity belongs there, since its causal structure decides which records can meet.

## 6. Credit

This is a reconstruction of quantum theory, a field with substantial prior work:

- **Step 1** follows the idea of Barnum, Gaebler and Wilce, who showed that self-steering state spaces are homogeneous and weakly self-dual ([arXiv:0912.5532](https://arxiv.org/abs/0912.5532)).
- **Step 2** follows Wilce's use of conjugate systems, in a paper that also ties perfectly matched pairs to records that can be read later ([arXiv:1606.09306](https://arxiv.org/abs/1606.09306)).
- **Step 4** is close to Barnum and Wilce, who obtain complex quantum theory from Jordan systems, local tomography and a qubit ([arXiv:1202.4513](https://arxiv.org/abs/1202.4513)). Here the qubit is derived from a yes-or-no system by the capacity count.
- **I1** is close to the purification principle of Chiribella, D'Ariano and Perinotti ([arXiv:1011.6451](https://arxiv.org/abs/1011.6451)).
- **The real-versus-complex tests** were proposed by Renou and others ([arXiv:2101.10873](https://arxiv.org/abs/2101.10873)), run in [arXiv:2111.15128](https://arxiv.org/abs/2111.15128), and disputed in [arXiv:2603.19208](https://arxiv.org/abs/2603.19208).

These were checked through search summaries, not full readings. What the programme can claim for now is the interpretation, that the quantum premises are conditions of having no outside, and the replacement of its own H1–H3. Whether this exact combination is new has not been established.

## 7. Checks

[`check_why_quantum.py`](check_why_quantum.py) checks the Step 1 map for dimensions 2 to 4, the non-homogeneity of the square system, the need for the conjugate map in I2, the capacity-4 count, the exact roots for all larger $n$, and the need for the capacity premise. It also checks the Step 2 inner product and an example showing why Step 3 needs I3. All eight pass. The general arguments of Steps 2 and 3 are proofs on paper only.

**Revision, 15 December 2026.** After a detailed review, this version defines the map $\gamma$ in I2, fills three gaps in Step 2, states the background assumptions, shortens Step 3, proves Step 4 for all $n$, and adds the limit on three or more parties. A second revision the same day rewrote Steps 1 to 3 in fuller form. The status stays **[D]** until an independent expert has checked it.
