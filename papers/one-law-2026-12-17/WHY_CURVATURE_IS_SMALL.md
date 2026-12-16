# Why curvature is small

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** This note asks why curvature is small, as if a space were there to be curved. From inside the question is shorter: why do small loops leave little? That is a bet (S2 in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9), and it is still open. That they leave nothing at all is something nobody could ever show, because every check has some width **[P]**. For steps told by one number a machine has checked the like: no finite list of sums, however sharply checked, can show that they simply add **[Lean]** (`flat_is_never_shown`).

## 1. Result

[`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md) showed why curvature has a sharp value and not why the value is small. That is really several questions. They have different answers.

| Question | Answer | Standing |
| --- | --- | --- |
| What does the size of curvature measure? | The fraction of capacity in use | **[D]**, under E1 to E4 |
| Why does the huge energy of empty space not curl everything up? | A constant energy is not a fact for any inside observer. What it weighs, nobody can tell from $\Lambda$ | **[P]** for chances, **[D]** for gravity |
| Why is the cosmological constant below the Planck scale? | A large chart cannot exist otherwise | **[D]**, a bound only |
| What sets its exact value? | | **Open.** It is one number that says which world |
| Why are contents so thin? | | **Open** |
| Has the circle been closed? | | **No** |

> **Curvature is small where little is held compared with what could be.**

## 2. Curvature is capacity in use [D]

Step (1) of [`WHY_GRAVITY.md`](WHY_GRAVITY.md) says that content takes its cost out of the edge. For a small ball of radius $r$, let $f$ be the fraction of the edge's capacity that the content uses. With the two ball formulas given there,

```math
\boxed{\;G_{00}\,r^2=15\,f\;}
```

So the curvature of a region, measured against its own size, is fifteen times the share of its room in use. The number 15 belongs to small round balls. The check confirms it against exact geometry.

| Ball of matter | Share of room in use |
| --- | ---: |
| An atomic nucleus | $7\times10^{-39}$ |
| One metre of rock, as dense as the Earth is on average | $7\times10^{-24}$ |
| The Earth | $3\times10^{-10}$ |
| The Sun | $8\times10^{-7}$ |
| A neutron star | $9\times10^{-2}$ |

These use round figures for density. The last is beyond the small-ball formula, and shows only the order.

**What this gains.** "Why is space nearly flat?" becomes "why are things so empty?" The share cannot exceed 1 at all, so curvature can never much exceed $1/r^2$ for a region of size $r$. That is a ceiling from boundedness.

**What it does not gain.** Nothing here says why a nucleus uses $10^{-38}$ of its room and not a tenth. That depends on the masses of particles, which the law does not fix. Physics calls this the hierarchy problem.

## 3. The energy of empty space is not a fact

Standard estimates give empty space an enormous energy. Ordinary gravity should respond to all of it, and the result misses observation by up to some 120 powers of ten.

**Theorem 1 [P].** Add one constant to every energy. Then no chance between records changes, and no echo changes, as long as the trips compared last equally long.

*Proof.* The constant multiplies every trip of given length by the same phase. Chances and echoes contain each trip together with its reverse, so the phase cancels. $\square$

A quantity that changes no record is not a fact. In this framework gravity responds to content, $I(P)$, which counts only records held beyond the state with no record. **So nobody inside can tell the absolute energy of empty space from the constant $\Lambda$ [D].** Jacobson's derivation has the same feature. It is also the idea behind *unimodular gravity*, which is old.

**Two limits on this.**

- **Trips of different extent.** If one comparison joins trips that sweep different amounts of spacetime, the phases differ and the constant shows. So the constant has not vanished. It survives as the partner of spacetime volume, as one undetermined number $\Lambda$.
- **Changes still count.** If empty space itself changed, as it is believed to have done in the early universe, the difference in energy is a real content. The constant would have to be such that what is left *now* is tiny. The puzzle is then reduced to one number and not removed.

## 4. A large chart needs a small $\Lambda$ [D]

If the largest horizon is the observer's whole capacity, $\log n=3\pi/(G\Lambda)$. No chart can hold more than its capacity, so a chart holding $I$ must satisfy

$$G\Lambda\le\frac{3\pi}{I}.$$

[Egan and Lineweaver](https://arxiv.org/abs/0909.3983) estimate the entropy now inside our horizon at about $1.2\times10^{103}$. Taking this as a measure of content gives $G\Lambda\lesssim8\times10^{-103}$. The observed value, about $3\times10^{-122}$, obeys this with a factor of $3\times10^{19}$ to spare.

> **Anyone who finds a great deal in their world will find its empty space nearly flat.**

Be careful what this is. It is a consistency condition. It explains why we could not see a Planck-sized $\Lambda$, and not what made it small. It gives 102 of the 122 powers of ten as a limit, from one observed number. Weinberg's older argument, from the need for galaxies to form, gives a much tighter limit.

**It is one-sided [P].** A *negative* $\Lambda$ leaves room without limit, so this argument says nothing against a large negative one. Something else must exclude it. The premise of a largest horizon would do so, but that is an assumption.

## 5. What the value might be

Nothing in the rules selects it. $\log n$ is a whole-number fact about the largest chart, of the same kind as *which web is ours*. It has to be found by looking. I do not think this is a failure of effort. [`THE_LAW.md`](THE_LAW.md) already shows that the rules leave values free.

**A choice of sides [H].** There is a rival idea with a number in it. Sorkin and others count the points of spacetime one by one, and [predict](https://arxiv.org/abs/astro-ph/0209274) that $\Lambda$ wanders by about $1/\sqrt{V}$, always comparable with the density of matter. Here frames of every size are checked, so wandering at the size of the horizon is smaller by a factor of about $10^{61}$.

> **Expectation: the cosmological constant itself does not wander. If dark energy changes, a content is changing, and it must do so smoothly.**

**Where the data stand.** [DESI's 2025 results](https://arxiv.org/abs/2503.14738), taken together with the microwave sky and with supernovae, prefer changing dark energy over a constant at 2.8 to 4.2 standard deviations, depending on the supernova data used. This is unsettled. A smooth change could be a content and would not refute the programme. An erratic one, comparable with the matter density throughout cosmic history, would count against A1′. Most standard models share this expectation, so it is not distinctive.

## 6. What is still open

- **The circle.** Section 2 uses Einstein's equation, which [`WHY_GRAVITY.md`](WHY_GRAVITY.md) derived by assuming smooth spacetime. The later way, in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, puts no space in first. But it bets that, near enough, every place is almost empty. So a smooth, thinly filled world is *consistent with itself*. It has not been shown to be the only possibility, or the likely one.
- **Tides in empty space.** Gravitational waves are curvature with no contents. They use no room at the order of section 2, so nothing here limits them **[P]**. Why the universe is not full of strong ones is a question about its beginning.
- **Thin contents.** Particle masses, as above.
- **Content and entropy.** Section 4 treats astronomers' entropy as if it were content held in a chart. The two are related, not identical.

**How far from closed?** The chain now reads: *a knowable world has the form set by the four rules; it looks like curved spacetime if the bets hold; its curvature is the share of room in use; and one number, the capacity of the largest chart, fixes how flat empty space is.* The size of that number, the contents and the beginning are facts about our world. I do not see how any of them could follow from the rules alone.

## 7. Credit and checks

Section 3 restates unimodular gravity from inside. The reading of $\Lambda$ as a count of states was proposed by Banks, in work including [this paper](https://arxiv.org/abs/hep-th/0007146), and others. Section 2 follows directly from [Jacobson's 2015 argument](https://arxiv.org/abs/1505.04753). Weinberg's bound and the size of the vacuum-energy mismatch are quoted from general knowledge. References were checked by abstract. I have not established whether the reading in section 2 is new.

[`check_small.py`](check_small.py) tests the constant energy, the factor 15 against exact geometry, the table, the bound, its one-sidedness, tides in empty space and the size of wandering. Nothing here has had independent review.
