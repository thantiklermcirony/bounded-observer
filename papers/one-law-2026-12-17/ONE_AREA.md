# One area

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** The proof below works in a space that is there beforehand. It shows that the two ways of finding an area agree in such a space. From inside no space is at hand. There are two rulers, one that counts doubt and one that listens for echoes. In a whole, where both sides of every cut are equally unsure, they agree exactly if sharing adds and links are of one kind **[Lean]** (`two_rulers_agree_iff`). Most of that follows from the bet that what is empty gives nothing ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9).

## 1. Result

[`ONE_ACCOUNT.md`](ONE_ACCOUNT.md) exposed a hidden premise in the gravity argument: that *area found by adding up steps* and *information held on an edge* are the same thing. This note tests it.

> **In a web that is alike everywhere and in every direction, counting the links an edge cuts measures its area. This holds for every surface, on average.**

| Claim | Verdict |
| --- | --- |
| Any web gives one area | Fails: a regular grid does not **[F]** |
| A web alike in place and direction does, for every surface | **[P]**, on average |
| The same constant holds in curved space | **[P]** for evenly curved space |
| Edge information is proportional to links cut | **[D]**, given local weights |
| Contents do not change how links are spread, measured in steps | **Still assumed [H]** |

## 2. Why a grid fails [F]

In a regular grid, cut a flat surface at different tilts. The links cut per unit of area are 1.00, 1.41 and 1.73. An observer in such a world would find that the room on an edge depends on which way it faces. Area and information would come apart.

## 3. The theorem [P]

**Theorem 1 (Crofton).** Let links be scattered through space so that no place and no direction is preferred, with $\lambda$ links per unit volume and mean length $\bar\ell$. Then the average number that cross a surface of area $A$ is

```math
\tfrac12\,\lambda\,\bar\ell\,A,
```

whatever the surface's shape, tilt or closure.

*Proof.* Divide the surface into small flat pieces. A piece $dA$ with normal $\mathbf n$ is crossed by a link of vector $\mathbf v$ when the link starts in a slab of volume $`|\mathbf v\cdot\mathbf n|\,dA`$. Averaging over directions gives $\langle|\mathbf v\cdot\mathbf n|\rangle=\bar\ell/2$. Averages add over the pieces. $\square$

In a space curved evenly in every direction the same argument holds with the same constant, since such a space also has no preferred place or direction. This is Santaló's form of Crofton's formula.

In the check, discs at three tilts, a sphere and a cube all gave the predicted count to within about 1%. So did spheres in a curved space. The scatter of the count falls like one over the square root of the area, so for a large edge the two areas agree sharply.

**From links to information [D].** With local weights ([`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md)), each part of the edge is linked only to nearby parts, so the information adds up piece by piece. In a web alike in every direction each piece carries the same amount. Then information is proportional to area too.

## 4. What this uses

It needs the web to be alike in every place *and every direction*. [`WHY_ALIKE.md`](WHY_ALIKE.md) gives one law everywhere from rule 1. Rule 1 also says that no private frame is preferred, so the *law* has no favoured direction. The *contents* may have one. So this is a statement about the undisturbed web, on average.

## 5. What remains [H]

Gravity needs the two areas to *change* together when content is added. Theorem 1 gives that if content changes the geometry and leaves the links spread as before, measured in steps: the same number per volume and the same lengths.

> **A′. Contents change how steps add up. They do not change how links are spread among the steps.**

This is weaker than the old premise, and it has a familiar meaning. It says that a small region looks the same inside whatever is nearby, which is **Einstein's equivalence principle**. So the hidden premise of the gravity argument turns out to be the one general relativity began with. That is progress in stating it and not a derivation of it.

**A correction.** Section 6 of `ONE_ACCOUNT.md` supposed that the number of observers on the edge stays fixed when content is added, while each carries less. Under A′ it is the other way round. Each link carries the same, and fewer are cut. Both readings lower the edge's information. The second keeps $G$ the same everywhere.

**Also open.** The theorem is for a surface at one moment. A web that treats all speeds alike cannot have finitely many observers in each region ([`BOOSTS_COME_HOME.md`](BOOSTS_COME_HOME.md)), so the same statement for moving observers is not proved.

**How it loses.** The strength of gravity, or the entropy of a horizon, depending on direction. Neither has been seen.

## 6. Credit and checks

The formula is Crofton's, extended by Santaló, and is quoted from general knowledge. Its use to recover area from links crossing a surface is known in causal set theory and similar work, which I have not surveyed.

[`check_one_area.py`](check_one_area.py) tests the grid, five surfaces in flat space, three in curved space, the scatter and the effect of a favoured direction. Nothing here has had independent review.
