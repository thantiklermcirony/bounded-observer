# Spacetime from the smallest record

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet.

**Added 16 December 2026.** Premise S2 below, *steps add*, puts flat space in first. Less is needed: small loops leave little. [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, says it that way. Theorem 1 below is then the special case in which loops leave nothing. Nobody can ever confirm that they live in it, because every check has some width **[P]**. For steps told by one number a machine has checked the like: no finite list of sums, however sharply checked, can show that they simply add **[Lean]** (`flat_is_never_shown`).

## 1. Result

[`WHY_GRAVITY.md`](WHY_GRAVITY.md) assumed a smooth four-dimensional spacetime with light cones. This note replaces that one large assumption by smaller ones.

| Part of the assumption | Now |
| --- | --- |
| Light cones, and the interval | The state cone of the smallest record **[P]**, if that record carries direction **[H]** |
| Three space dimensions and one of time | The smallest record is complex **[P]**, same bet **[H]** |
| Why observers in relative motion agree | Change of observer keeps the interval **[P]** |
| Places and distances | Rebuilt from steps and small loops **[P]**, if steps add **[H]** |
| Smoothness | What agreement round small loops looks like **[D]** |
| Why small loops nearly close in our universe | Open. Why their values are *sharp*: [`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md) **[D]** |

> **Space has three directions because the smallest thing that can be known has two answers. It looks smooth where short round trips agree.**

## 2. The smallest record is a light cone [P]

The smallest quantum record has capacity $n=2$: one yes/no question, with complex numbers. Write any element as

```math
X=\begin{pmatrix}t+z&x-iy\\x+iy&t-z\end{pmatrix},\qquad \det X=t^2-x^2-y^2-z^2.
```

Its positive cone, the programme's starting object, is exactly the future light cone of $3+1$ spacetime.

- **Light rays** are the pure records, where $\det X=0$.
- **Space directions** are the sphere of pure records.
- **An observer** is a choice of unit $u$ inside the cone, with $\det u=1$. It says which record counts as "no information".
- **A change of observer** is $X\mapsto gXg^\dagger$ with $\det g=1$. These maps are what H1 supplies, and they are the Lorentz transformations. Turns are the unitary ones. Boosts are the filtering ones that H3 links to readings.

**Boosts and the loop law.** A boost leads to a different observer, so it is an open path and not a loop. [`BOOSTS_COME_HOME.md`](BOOSTS_COME_HOME.md) shows that round trips through moving observers come home as pure turns, which obey the law. [`ECHOES.md`](ECHOES.md) shows that speeds and tides are carried by out-and-back trips.

**The hyperbolic law returns.** The set of observers, $`\{u>0,\det u=1\}`$, is three-dimensional hyperbolic space. Distance in it is relative speed, measured as rapidity. So the geometry that UHL assigns to bounded records is, for the smallest record, the geometry of observers in relative motion.

**Why only the smallest [P].** Under the reversible filters of a record of capacity $n$, the natural invariant is $\det X$, of degree $n$. An *interval*, a squared distance, has degree 2. The check finds one invariant quadratic form for $n=2$ and none for $n=3$ or $4$. Larger records have cones, but not light cones.

## 3. Why three dimensions

Directions need no coordinates. For pure records $P$ and $Q$, the angle between them is fixed by a loop:

$$\cos\theta_{PQ}=2W(PQ)-1.$$

For any number of complex two-level records, the table of these cosines has rank at most 3, and three well-chosen records reach it **[P]**. So the directions fit in three dimensions and no fewer. The other number systems give other answers.

| Smallest record | Space directions |
| --- | ---: |
| Real | 2 |
| **Complex** | **3** |
| Quaternionic | 5 |

Complex numbers were derived in [`WHY_QUANTUM.md`](WHY_QUANTUM.md). Given them, three is forced.

**The bet [H]. S1: one universal kind of smallest record carries direction between all observers.** Not every two-level system does this. Many have nothing to do with space. The bet is that the relays joining observers share one such record.

**A cross-check from the programme's own papers.** Paper 3 of the library shows that, for the flat massless scalar wave equation, only three dimensions give signals that are both sharp and positive. That argument uses waves and no two-level record. This one uses the record and no waves. Both say three.

## 4. From directions to places [P under S2]

Directions at each observer do not yet make a space. Let each link $i\to j$ carry two things: a relay $g_{ij}$ that translates $j$'s frame into $i$'s, and a step $X_{ij}$, an element of the smallest record's space, saying how far and which way.

**S2 [H]: steps add.** Going $i\to j\to k$ gives $X_{ij}+g_{ij}X_{jk}g_{ij}^\dagger$.

**Theorem 1.** If every loop returns with no turn and no net step, then every observer has a place in flat $3+1$ spacetime, unique up to a shift and a change of observer.

*Proof.* Fix a base observer and add steps along any path, translating each one back. Because loops close, the result does not depend on the path. Changing the base applies one shift and one $g$. $\square$

In the test, 25 observers with unrelated private frames and 154 links recovered all 300 intervals between them.

**Theorem 2.** For turns, if each of $N$ small loops filling a patch differs from no change by at most $\kappa$, then transport round its edge differs by at most $N\kappa$.

*Proof.* The edge transport is a product of the small ones, each carried back to the base by a unitary. Unitaries do not change size, and the errors of a product of unitaries add at most. $\square$

So a patch is nearly flat when its area times its loop error is small. Curvature is the leftover. Boosts obey a similar bound, with growth factors when relative speeds are large.

## 5. What smoothness is, from inside [D]

A bounded observer can never confirm a continuum. It has finite capacity and finite precision. From inside, "smooth" can only mean this:

> **At every scale I can test, nearby records fit a flat patch to within my precision.**

That is a statement about agreement. If neighbours send a smallest record round a short loop, its average agreement with itself is

$$F=1-\tfrac23\sin^2(\theta/2),$$

where $\theta$ is the turn it suffered **[P]**. So $F$ near 1 forces $\theta$ near 0. **Neighbours who share direction reliably by every short path already live in a nearly flat patch.** In a scrambled web, $F$ averages $\tfrac12$, the value of a coin toss. No direction can be shared there, so there is no space to speak of.

Smoothness is therefore not a background that makes agreement possible. It is what reliable agreement looks like.

**From patches to a whole.** Cheeger and Colding proved, for ordinary distances, that a space which looks nearly flat in every small ball at every scale is a manifold, in the sense of continuous coordinates. This is the local-to-whole step that the atlas needs. Their theorem covers space and not spacetime, and real webs stop at some smallest scale. So it is a guide here and not a proof.

**The limit of this argument.** It shows that where short loops agree there is smooth geometry. It does not show that short loops *must* agree. The law allows scrambled webs. One may say that observers can compare notes only where they do agree. That explains why *we* find space, and not why there is any.

## 6. The Möbius loop is a mirror

Exchanging $i$ and $-i$ sends $y$ to $-y$ and keeps $t$, $x$, $z$. It keeps every interval and reverses handedness **[P]**. So with S1, a Möbius loop gives a plain picture: **go round once and you come back as your mirror image.**

Nature's weak force tells left from right, so a pure mirror loop is not available. The exchange would have to be combined with others into an exact symmetry. The known candidate is CRT: exchange of matter with antimatter, one reflection and time reversal together. It is also the symmetry that [Harlow and Numasawa](https://arxiv.org/abs/2311.09978) argue must be built into quantum gravity. Whether this programme's twist is that one is open **[H]**.

## 7. What the gravity argument now rests on

| Premise | Content |
| --- | --- |
| **S1** | One universal smallest record carries direction |
| **S2** | Steps add |
| **S3** | Short loops among observers nearly at rest with one another nearly close, at all scales well above the smallest, and there are enough records to fill a patch |
| **E2 to E4** | As in `WHY_GRAVITY.md` |

This replaces "spacetime is smooth, four-dimensional and has light cones". Since then the argument has been rebuilt on three bets, by a way that is partly on paper: [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9.

**How it loses.** A universal messenger between observers whose signals do not follow a light cone. Or reliable evidence that directions at one place need more than three dimensions at scales where S1 applies. Standard physics would lose too, so neither is a distinctive test.

**Still open:** why there are shared frames at all, what S2 comes from, the size of the smallest step and why our arrow of time points as it does.

## 8. Credit and checks

The match between two-level records and $3+1$ spacetime is old. Weyl and Penrose used it, and von Weizsäcker built a programme on it. Closest to this note are [Müller and Masanes](https://arxiv.org/abs/1206.0630), who derive three dimensions from minimal carriers of direction, [Höhn and Müller](https://arxiv.org/abs/1412.8462), who derive Lorentz transformations from observers matching their descriptions, and [Dakić and Brukner](https://arxiv.org/abs/1307.3984). Building spacetime from discrete records and order is the aim of [causal set theory](https://arxiv.org/abs/gr-qc/0309009). The Cheeger–Colding theorem is explained in [notes by Gigli and Violo](https://arxiv.org/abs/2406.13771). These were checked by abstract or search summary. Sections 2 and 3 are not new. I have not established whether the reading in section 5 has been stated before.

[`check_spacetime.py`](check_spacetime.py) tests the interval, the count of invariants, the three ranks, hyperbolic observers, the rebuilt patch, the loop bound, the agreement formula and the mirror. Nothing here has had independent review.
