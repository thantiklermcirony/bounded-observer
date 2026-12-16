# What a chart contains decides what it can meet

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet. Units have $\hbar=c=k_B=1$.

**Added 16 December 2026.** Working note. Some premises used here have been replaced since: see section 9 of [`THE_ONE_LAW.md`](THE_ONE_LAW.md). This route runs through a smooth space, an area and a formula for the ball. None of them has to go in first. An inside observer has two rulers in hand, a count of doubt and an echo. Let them agree about the edge of a small ball, let what its clock reads fit one table, and let an empty ball be as unsure as its room allows, at every place and for everyone who moves. Then the same equation follows, told to first order, beside a world at rest, and without $\Lambda$ **[Lean]** (`gravity_from_steps`). Section 9 reaches this premise from three bets, by a way that is partly on paper. That energy and momentum are kept, which is used below, comes out there. So does the number $2\pi$, for a cut and a mirror as in Theorem 16 there, if steps of light turn one way only and lead inward **[Lean]** (`inward_iff_two_pi`).

## 1. Result

1. **Content uses up capacity [P].** This follows from [`THE_LAW.md`](THE_LAW.md) alone. A record already held leaves less room for others.
2. **So what a chart contains limits what it can meet [P].** This was the open problem of [`CAUSAL_ATLAS.md`](CAUSAL_ATLAS.md).
3. **With four added premises, this becomes Einstein's equation [D].** The last steps are Jacobson's. One of his assumptions is here traced back to rule 1 and two of these premises.

> **Gravity is the price of content. What you hold, you pay for at the edge.**

This is a conditional derivation. The added premises are strong, and two of them bring in smooth spacetime.

## 2. Content costs capacity [P]

By rule 3 of the law, every record $P$ has whole-number weight $W(P)$, and a chart with no record has weight $n$.

**Theorem 1.** An observer holding record $P$ can distinguish at most $W(P)$ further alternatives compatible with it. Its remaining capacity is

$$\log W(P)=\log n-I(P),\qquad I(P)=-\log\frac{W(P)}{n}.$$

*Proof.* Further alternatives are orthogonal projections beneath $P$. Each has weight at least 1, and their weights add to at most $W(P)$. $\square$

$I(P)$ is the surprise of $P$ to an observer with no record. So the capacity lost equals the information held, exactly.

**Meeting.** By [`WHY_SPACE.md`](WHY_SPACE.md), an observer clearly hears at most $\log(\text{capacity})/\epsilon$ others per step. Holding $P$ lowers this limit to $(\log n-I(P))/\epsilon$, and the limit on what can be met within any number of relays falls with it. **Content now acts on the shape of the web.**

**A largest content.** No record weighs less than 1, so $I(P)\le\log n$. A chart holding that much has no room left and can meet nothing new.

## 3. From capacity to curvature [D]

### Premises added here

| | Premise | Standing |
| --- | --- | --- |
| **E1** | At large scale the web is a smooth four-dimensional spacetime with light cones | Replaced by three smaller premises in [`WHY_SPACETIME.md`](WHY_SPACETIME.md) |
| **E2** | In a small region, whatever is not content sits at the edge, with fixed capacity $\eta$ per unit area | Derived for relays when all loops close: [`WHY_AREA.md`](WHY_AREA.md). Extended to moving observers and slightly open loops in [`AREA_WITH_ECHOES.md`](AREA_WITH_ECHOES.md), where a fixed $\eta$ is a further assumption. That content and edge share one fixed total is assumed here |
| **E3** | Content near the vacuum looks thermal to a local observer, as in the Unruh effect, with the ball formula below | Known for fields on smooth spacetime. The formula is exact for scale-invariant matter, conjectural otherwise. For some other kinds of content it seems to fail, as [Casini, Galante and Myers](https://arxiv.org/abs/1601.00528) found, and they discuss ways round it |
| **E4** | This holds for every small ball and every state of motion, compared at equal volume | Assumed, as Jacobson does |

Conservation of energy and momentum is also used.

**Update.** [`ONE_ACCOUNT.md`](ONE_ACCOUNT.md) shows that the fixed total in E2 and the thermal form in E3 are one premise: no outside clock keeps a separate account for a region. It also states a premise hidden here, that the area in step 3, found from geometry, is the same as the edge information in step 1.

### Derivation

**Step 1. No record means no preference.** By rule 1, a chart with no record has expectation $W/n$, which is the state of greatest entropy. Split the chart into content of cost $K$ and the rest. The chance of finding content of cost $K$ is then proportional to the room it leaves for the rest. If content looks thermal, with chance proportional to $e^{-K}$ (E3), then

$$\log(\text{room left})=\text{constant}-K .$$

By E2 the room left is the edge, so

```math
\eta\,\delta A=-\,\delta\langle K\rangle. \tag{1}
```

Jacobson's 2015 argument needs entropy to be greatest in the vacuum, and takes that as a hypothesis. **Here it follows from rule 1 together with E2 and E3, and these two are assumed.** [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, makes it part of one bet: nothing, not even room, can be won from what is empty by anyone who moves steadily, however many alike copies they take.

**Step 2. What content costs.** For a small ball of radius $\ell$ with energy density $T_{00}$,

```math
\delta\langle K\rangle=2\pi\!\int\frac{\ell^2-r^2}{2\ell}\,T_{00}\,dV=2\pi\cdot\frac{4\pi\ell^4}{15}\,T_{00}.
```

**Step 3. What missing edge means.** At fixed volume, curvature changes the area of a small ball by

```math
\delta A=-\frac{4\pi\ell^4}{15}\,G_{00}.
```

Here $G_{00}$ is Einstein's curvature. This is geometry alone.

**Step 4.** Put both into (1). The size of the ball cancels, and $`G_{00}=(2\pi/\eta)\,T_{00}`$. This holds for every motion (E4), and conservation fixes the rest up to one constant:

```math
\boxed{\,G_{ab}+\Lambda g_{ab}=8\pi G\,T_{ab},\qquad G=\frac{1}{4\eta}\,}
```

## 4. What this explains

**Why gravity attracts.** Holding a record can never increase capacity, because $W(P)\le n$. So positive cost always shrinks the edge for a given interior, and paths bend together. The sign of gravity comes from boundedness. (Quantum fields allow small negative energies relative to the vacuum. For them the sign holds only in total.)

**Why gravity is weak.** $G=1/4\eta$. It is small because an edge can carry very many records per unit area. The size of $\eta$ is not derived.

**Why it acts on everything.** The cost is of content as such, whatever its kind.

**Why there is a horizon around too much content.** $I(P)\le\log n$ says content has a ceiling. In de Sitter space of radius $\ell$, a mass $M$ shrinks the horizon entropy by $2\pi\ell M$ when $M$ is small, as (1) requires. The check confirms this against the exact solution. Extended to its ceiling, the estimate gives $M\le\ell/2G$. The exact limit is $`\ell/(3\sqrt3\,G)`$, smaller by a factor of 2.6. So the idea gives the right kind of limit and the right order, not the exact number.

**What the cosmological constant is.** $\Lambda$ enters as a constant that the argument cannot fix. If the largest horizon is the observer's whole capacity, then

$$\log n=\frac{3\pi}{G\Lambda}\approx3\times10^{122}.$$

This gives $\Lambda$ a meaning, the inverse size of the largest chart, and does not predict its value. Banks and others proposed this reading long ago. [`WHY_CURVATURE_IS_SMALL.md`](WHY_CURVATURE_IS_SMALL.md) takes this further, and shows that step (1) makes curvature a measure of the share of capacity in use.

## 5. A risky consequence [H]

Suppose boundedness is strict: every observer, however long it waits, has a finite total capacity. With E1 to E4, an expanding universe must then keep a horizon of finite area. In an ever-expanding universe, dark energy may change, but it must not fade to nothing. It has to settle at a positive value.

**How it loses.** Evidence that the expansion continues forever with dark energy fading to zero, so that the horizon grows without limit.

**Where the data stand.** Combinations using the DESI survey prefer changing dark energy at roughly 2 to 4 standard deviations, depending on the data included, and analyses dispute how robust this is ([one analysis](https://arxiv.org/abs/2604.05849), [another](https://arxiv.org/abs/2508.10514)). Change alone does not contradict the consequence above. Its eventual fate would. No present data decide that, and the claim is not unique to this programme.

**A tension to settle.** `WHY_QUANTUM.md` assumes there is always a larger composite. A strict largest horizon denies that for any single observer. The two fit only if larger composites exist for the atlas but not within any one chart. The finite derivation of quantum theory would then need the route in section 5 of `CAUSAL_ATLAS.md`.

## 6. What is not derived

- **Smooth spacetime, light cones and four dimensions** (E1), here. `WHY_SPACETIME.md` derives them in part.
- **The area rule** (E2) in full. `WHY_AREA.md` derives it for exactly closed loops. The fixed total shared by content and edge is not derived.
- **The value of $G$ or $\Lambda$**, or the kinds of matter.
- **Strong gravity beyond small balls**, except as the resulting equation describes it.
- **A prediction only this framework makes.**

The derivation is also not circular in one important respect, but it is close: E1 and E3 bring in much of relativity. What is derived is the *link* between matter and curvature, not spacetime itself.

**A premise made visible later.** "Every small ball" assumes that the web is alike everywhere. [`WHY_ALIKE.md`](WHY_ALIKE.md) traces this to rule 1 of the law, for the law itself though not for every detail.

## 7. Credit and checks

Jacobson derived Einstein's equation from heat and horizon area in [1995](https://arxiv.org/abs/gr-qc/9504004), and from greatest vacuum entanglement in [2015](https://arxiv.org/abs/1505.04753). Section 3 follows the second. [Verlinde](https://arxiv.org/abs/1001.0785) argued that gravity comes from information. [Casini](https://arxiv.org/abs/0804.2182) gave the precise form of the limit on content. The greatest-entropy state for de Sitter space and its observer is due to [Chandrasekaran, Longo, Penington and Witten](https://arxiv.org/abs/2206.10780), among others. The programme's capstone already notes Jacobson's route and lists the area law as a premise. References were checked by abstract.

[`check_gravity.py`](check_gravity.py) tests Theorem 1, the thermal split, both ball formulas, the de Sitter comparison and limit, and the capacity figure. Nothing here has had independent review.
