# Why a region's records sit on its edge

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** This note measures an edge by its area, as if a space were there already. From inside it is the other way round. Take a whole made of finitely many places, in which every part is as unsure as the rest. Where what parts share adds up, how unsure a part is can be counted on its edge, link by link **[Lean]** (`sharing_adds_iff_edge`; [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 8). We read that count as the area. Some premises used here have been replaced since: see section 9 of `THE_ONE_LAW.md`.

**Update.** [`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md) extends Theorem 1 to observers in relative motion and to slightly open loops. It needs one further premise: that each loop is weighed only by its own value.

## 1. Result

The gravity and smoothness arguments both used the area rule: what is not content sits on a region's edge, with a fixed capacity per unit area. This note asks where that comes from.

> **Where every loop closes, the inside has nothing of its own to say. All that is left is how its edge fits the rest.**

| Claim | Verdict |
| --- | --- |
| Boundedness and locality alone give an area rule | Fails **[F]** |
| Closed loops and private frames give it for relays | Holds exactly **[P]**, for relays with finitely many values |
| The same for real, slightly open loops | Expected, not proved **[H]** |
| The *total* a region can ever hold follows area | Not derived here |

So the area rule used for the gravity argument is now mostly derived from smoothness. But smoothness was itself explained using the area rule. Section 5 deals with that circle.

## 2. What fails [F]

Records can be passed into a region one by one through a small door. Each step is limited by the door, but the total is not. With time, the region can fill up with as many records as it has observers. So a limit on flow across the edge, as in [`WHY_SPACE.md`](WHY_SPACE.md), never becomes a limit on what is inside. The library's Paper 7 makes the same point: bounded local cells can have volume-law states.

Something must make the interior *empty of choices*, not just slow to fill.

## 3. The edge theorem [P]

### Premises

- Observers are joined by links. Each link carries a relay, an element of a finite group $G$.
- **All small loops close, and all large loops are filled by small ones.** This is the smooth case of [`WHY_SPACETIME.md`](WHY_SPACETIME.md).
- **Private frames.** Relabelling any observer's private frame changes nothing, because only loops have values ([`THE_LAW.md`](THE_LAW.md)). An earlier draft called this "no permanent labels". That name belongs to a different bet in `LOCAL_CHARTS.md`, about classical facts and not frames.
- **The whole is pure** (I1).

Take a region $R$: a connected set of links whose other links $C$ are also connected. The *edge* is the set of $b$ observers with links on both sides.

**Theorem 1.** The information shared between $R$ and the rest has entropy

$$S(R)=(b-1)\log|G|.$$

Observers strictly inside contribute nothing.

*Proof.* If all loops close, every relay has the form $g_{ij}=h_ih_j^{-1}$, where $h_i$ is observer $i$'s frame. A relabelling by $k_i$ changes $h_i$ to $k_ih_i$, so relabellings connect all closed-loop arrangements. The only pure state unchanged by every relabelling is the equal superposition of them all.

Group the arrangements by the relative frames of the $b$ edge observers. There are $|G|^{b-1}$ such groups, since one overall frame has no meaning. Given the edge frames, the interior frames of $R$ and those of $C$ vary independently. So

$$|\Psi\rangle=\frac1{\sqrt{|G|^{b-1}}}\sum_{e}|R_e\rangle|C_e\rangle .$$

Both sides are connected, so the relative edge frames can be read from either side by following a path. Different $e$ therefore give orthogonal states on both sides. This is a Schmidt decomposition with $|G|^{b-1}$ equal terms. $\square$

### In numbers

Blocks of observers in a three-dimensional grid, with two-valued relays:

| Width | Observers | On the edge | Shared bits |
| ---: | ---: | ---: | ---: |
| 2 | 8 | 8 | 7 |
| 3 | 27 | 26 | 25 |
| 4 | 64 | 56 | 55 |
| 5 | 125 | 98 | 97 |

The same holds for noncommuting relays. With relays that permute three things, adding an interior observer changed nothing.

**The missing one.** The count is $b-1$ and not $b$. One overall frame is always missing, because nothing outside the whole could supply it. That is "no outside labels", visible as a number.

### From count to area

If the web looks alike everywhere at large scale, the number of edge observers is proportional to the edge's area. Each carries a fixed amount because relays are bounded. So $S=\eta A$, and premise E2 of [`WHY_GRAVITY.md`](WHY_GRAVITY.md) follows for relays in the smooth case **[D]**.

**Content now has a clear meaning.** It is whatever breaks the premises: loops that do not close, and records of matter. If loops inside are free to stay open, each independent loop can hold a record. Their number grows like the volume, tending to two per observer in this grid. So "edge" and "content" are a real division: *closed* loops put records on the edge, and *open* ones put them inside.

## 4. The size of a cell [H]

If every link were a smallest record that its two ends share to the full, no clock would run ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9). So take $\log2$ only as a unit to count in, and suppose that each cell of the edge brings that much doubt. Then $\eta=\log2/A_{\rm cell}$, and $G=1/4\eta$ gives

```math
A_{\rm cell}=4\log2\ \ell_P^2\approx2.8\,\ell_P^2.
```

The library's Paper 8 has the same figure from one entangled pair per cell. It is a translation between $G$ and cell size and not a prediction, since nothing else here fixes either one.

## 5. The circle

Two results now lean on each other.

1. Smooth loops put records on the edge (this note).
2. Many records on the edge make loops smooth ([`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md)).

**This is not a proof of either from nothing.** Used as a proof it would be circular. What it shows is that the two *support* each other. Smooth space is consistent with itself: if loops close, the edge is well supplied with records, and where the edge is well supplied, loops close. That is no process in time, and none that makes loops close has been found ([`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md), section 2). Scrambled space is also consistent, with open loops, records everywhere and no shared frames. So the web has at least two self-consistent conditions, and the rules allow both.

**Update, 15 December 2026.** [`IS_SPACE_STABLE.md`](IS_SPACE_STABLE.md) tests this. A first draft compared the two to ice and water. Simulation shows that sharp melting for two-valued relays but not for real turns. If checks come out matched and usable records grow with agreement, the scrambled condition is unstable. [`ONE_LOOP_OR_TWO.md`](ONE_LOOP_OR_TWO.md) gives the reason they do.

So one premise is needed and not two. Take either "short loops close" or "records sit on the edge", and the other follows, within the limits listed here. **This note removes one assumption from the chain.**

## 6. What is still missing

- **Slightly open loops.** The theorem needs loops that close exactly. `WHY_LOOPS_AGREE.md` says loops near the Planck length do not. If their disturbances are linked only to nearby ones, an area rule should survive, since only links across the edge count. Known theorems support this in related cases: [Wolf and others](https://arxiv.org/abs/0704.3906) prove one for systems in thermal equilibrium. It is not proved here. [`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md) proves a bound when weights are local.
- **Links that cannot be undone.** Observers in relative motion are joined by links whose return does not undo them ([`ECHOES.md`](ECHOES.md)). The theorem here does not cover them. [`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md) does.
- **Continuous relays.** Turns and boosts take infinitely many values. Boundedness should cut the count to a finite one, but the cut-off version is argued only in outline, in [`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md).
- **Total capacity.** The gravity argument also treats content and edge as sharing one fixed total. That does not come from Theorem 1, where content could be added with the edge unchanged. It remains a premise of this note, now visible as a separate one. [`ONE_ACCOUNT.md`](ONE_ACCOUNT.md) confirms that this web has no gravity by itself, and traces the fixed total to there being no outside clock.
- **The premise that replaces it.** Why the web is in its smooth condition at all. `IS_SPACE_STABLE.md` offers a conditional answer.

## 7. The chain after this step

| Step | Rests on |
| --- | --- |
| Quantum records | Rule 2, complex weights |
| Far and near | An unbounded web |
| Light cones, three dimensions | S1: one universal record carries direction. The old S2: steps add. Now S2 says instead that near enough, every place is almost empty |
| Smooth space **and** the area rule | One of the two, then the other follows approximately |
| Gravity | Here: content and edge share a fixed total. E3: content looks thermal. E4: every small ball. Three other sentences now stand in their place ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9) |

## 8. Credit and checks

Theorem 1 is known physics in new clothes. [Hamma, Ionicioiu and Zanardi](https://arxiv.org/abs/quant-ph/0406202) proved the boundary rule for Kitaev's model, which is the two-valued case in two dimensions. [Donnelly](https://arxiv.org/abs/1109.0036) found, in several examples on a lattice, that the entropy of gauge fields comes mainly from edge states. [Donnelly and Freidel](https://arxiv.org/abs/1601.04744) suggest that black-hole entropy may count the ways of gluing two regions at their edge, which is close to the reading here. These were checked by abstract.

[`check_area.py`](check_area.py) computes the shared information by linear algebra for grids in two and three dimensions and by brute force for noncommuting relays. It also counts open loops. Nothing here has had independent review.
