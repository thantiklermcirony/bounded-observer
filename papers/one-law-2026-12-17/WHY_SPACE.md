# Why there is near and far

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed here and ruled out.

**Added 16 December 2026.** Near and far can now be said with no space put in first. In a whole made of finitely many places, where every part is as unsure as the rest, how unsure a part is sits on its edge exactly if what parts share adds up **[Lean]** (`sharing_adds_iff_edge`). And where this note says that measured space is nearly flat, no list of checks can ever show that it is exactly flat, because every check has some width **[P]**. For steps told by one number a machine has checked the like: no finite list of sums, however sharply checked, can show that they simply add, and one sum can refute it **[Lean]** (`flat_is_never_shown`). [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 8, has both.

## 1. Result

[`GEOMETRY_FROM_INSIDE.md`](GEOMETRY_FROM_INSIDE.md) guessed that observers can exist only under a local law.

- **As worded, that is false [F].** A law linking everything to everything can still keep perfect records.
- **A better version is true [P].** A bounded record can hear only a few others clearly. In an unbounded web, some records must therefore be many relays away, under *any* law.

> **Near and far exist because observers are bounded and the web is not.**

This uses boundedness itself, not the quantum principles. It gives distance as a count of relays, with a natural leaning toward hyperbolic growth. It does not give smooth space, three dimensions or gravity.

## 2. How the first guess fails [F]

Let every qubit be coupled to every other by $`H=\sum_{i<j}Z_iZ_j`$. Nothing is near or far, yet each $Z_i$ record never changes. Records can last without locality.

But these records are deaf. Each $Z_i$ is fixed forever, so it never learns anything about the others. Something that never registers anything is a record but hardly an observer. The question should be about **hearing**, not lasting.

## 3. Bounded hearing [P]

Let a record $R$ have capacity $n$. Let $S_1,\dots,S_N$ be independent classical facts about other records, and let $I(R{:}S_j)$ be the information $R$ holds about fact $j$.

**Theorem 1.** $\displaystyle\sum_jI(R{:}S_j)\le\log n.$

*Proof.* By the chain rule, $`I(R{:}S_1\cdots S_N)=\sum_jI(R{:}S_j\,|\,S_1\cdots S_{j-1})`$. Independence makes each term at least $I(R{:}S_j)$. By Holevo's bound, a system of capacity $n$ holds at most $\log n$ about classical facts. $\square$

Say that $R$ *hears* $j$ in one step if it gains at least $\epsilon$ about a fresh fact at $j$. Then **$R$ hears at most $k=\log n/\epsilon$ others per step**, whatever the law.

**Theorem 2.** In an unbounded web whose records have capacity at most $n$, for every $r$ there are records that cannot reach a given observer within $r$ relays of hearing.

*Proof.* After $r$ steps, the records that could have reached the observer, allowing records to be kept between steps, number at most $(k+1)^r$. This is finite and the web is not. $\square$

Reshuffling the neighbours at every step changes nothing. In a test with 5,000 records each hearing 3 others, the numbers reached after successive relays were 4, 16, 63, 247 and 906.

Two features deserve notice.

- **Hearing is limited, speaking is not.** (For any one observer. [`WHY_ALIKE.md`](WHY_ALIKE.md) shows that on average the two are equal.) One record may be heard by any number of others. That is how a fact can be widely shared.
- **An unbounded web was already required by the older premises.** I1 and I3 in [`WHY_QUANTUM.md`](WHY_QUANTUM.md) rule out a largest system. With bounded records, far-away records then follow. ([`THE_ONE_LAW.md`](THE_ONE_LAW.md) allows an unbounded web and does not ask for one.)

**Limit of the argument.** It concerns hearing above a threshold $\epsilon$. Countless faint influences are allowed, provided they total no more than $\log n$. In such a universe everyone affects everyone slightly, and no one hears anyone in particular.

## 4. What remains of the first guess

**Lasting records [P].** For a qubit record $R$ with $R^2=1$, let $C(t)$ be its correlation with its own past in the fully mixed state, and let $\Gamma^2$ be the normalized square size of $[H,R]$. Then

$$C(t)\ge1-\tfrac12\Gamma^2t^2.$$

*Proof.* $C(t)$ is an average of $\cos(\omega t)$ over a probability distribution whose mean square is $\Gamma^2$, and $\cos x\ge1-x^2/2$. $\square$

So a record lasts if the total action upon it stays small. Under a local law, that total does not grow with the universe.

**Typical nonlocal laws are hostile [numerical].** Compare laws with the same total strength per site:

| Sites | Half-life, local chain | Half-life, random law |
| ---: | ---: | ---: |
| 4 | 0.82 | 0.41 |
| 6 | 0.84 | 0.34 |
| 8 | 0.84 | 0.29 |

Under the random law, the half-life falls as one over the square root of the size. Extrapolated to a large universe, no record would last. So a law drawn at random does destroy observers, but special nonlocal laws do not. Locality is the typical way to protect records, not the only one.

## 5. What this does not explain

**What shape the distances have.** *Corrected, 15 December 2026. The first draft dismissed branching trees because "our space is like the grid". That was a Euclidean error. The grid is a picture of places at one instant, laid out as if seen from outside. No inside observer has that view.*

From inside, what matters is how the number of reachable records grows with the number of relays. If bounded hearing is used to the full, it grows by a fixed factor $k$ per relay. That is how a tree grows, and it is the signature of **hyperbolic** space. Flat space grows only as a power. So the geometry that bounded hearing most naturally fills is the one the Universal Hyperbolic Law already assigns to bounded records.

If the web is also uniform and three-dimensional, matching the growth rates fixes its radius of curvature in relays [D]:

$$\ell=\frac{2}{\ln k},\qquad k=\frac{\log n}{\epsilon}.$$

The more a record can hear, the more strongly curved the web of relays. This assumes hearing is saturated. Below saturation the web can be flatter, so it is a limiting case and not a forced result.

**How this fits a space that looks flat.** Measured space is very nearly flat, so the hyperbolic space here cannot simply be the space of places. Relativity shows how both can hold. In flat spacetime, all events one tick of proper time from a given event form an infinite hyperbolic space, labelled by rapidity. Counted by relays, flat spacetime is already hyperbolic.

This gives a new constraint. Infinitely many records lie one tick away, but a bounded observer can hear only $k$ of them. If they are spread evenly with density $\rho$, hearing must fade beyond a rapidity $\eta_{\max}$ with

```math
\pi\rho\,(\sinh2\eta_{\max}-2\eta_{\max})=k,\qquad \eta_{\max}\approx\tfrac12\ln\frac{2k}{\pi\rho}\ \text{ for large }k.
```

**A bounded observer has a horizon in rapidity**, set by its capacity [D]. This is the UHL picture met from the other side. Whether such a limit is visible in nature is open.

**Three dimensions.** The programme has one relevant result. Paper 3 shows that, for the flat massless scalar wave equation, only three dimensions give a response that is both sharp and positive. Read from inside, a signal arrives once and leaves no lingering echo. A possible principle is:

> **[H] Clean relays.** A message passed between records arrives once, without an echo.

Combined with flat space and that wave equation, it would select three dimensions. Both are still assumed, so this is a lead and not a derivation. [`WHY_SPACETIME.md`](WHY_SPACETIME.md) reaches three by a separate route.

## 6. A lead toward gravity [P for the bound, H for its use]

Take a region of charts. In one step, only charts at its edge hear the outside. The argument of Theorem 1, applied to the edge as a whole, gives

$$\text{information gained about outside facts per step}\ \le\ \sum_{\text{edge charts}}\log n.$$

What can enter is limited by the **edge**, not the interior. This assumes that interior charts hear nothing from outside directly.

The capstone's route to Einstein's equations needs horizon entropy proportional to area, which it takes as a premise. The bound above has the same shape, but it is not the same statement. It limits a flow rather than fixing an entropy, it is an upper limit rather than an equality, and it sets no size for a chart. [`WHY_GRAVITY.md`](WHY_GRAVITY.md) takes this up.

## 7. Where the programme now stands

| Question | Answer |
| --- | --- |
| Why quantum? | I1, I2 and H3 in each chart [D]. Now also from the one law ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 2) [Lean] |
| What is distance? | Here, the number of relays between records [D]. In [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, a length is half the time that an echo takes |
| Why is anything far away? | Observers are bounded and the web is not [P] |
| Why is the law local? | Typical nonlocal laws destroy records; not a necessity [numerical] |
| What shape does it lean toward? | Hyperbolic, when hearing is used to the full [D] |
| Why three dimensions? | Here only a lead: clean relays [H]. Now a bet: one light for all, so that four numbers tell a step ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9) |
| Why gravity? | Here only a lead: hearing is limited by a region's edge [H]. Since then derived from three bets, to first order and partly on paper ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9) |
| A prediction only this framework makes? | **None yet** |

The shortest statement of the whole was then [`THE_LAW.md`](THE_LAW.md), and is now [`THE_ONE_LAW.md`](THE_ONE_LAW.md).

## 8. Credit and checks

The ingredients are standard: Holevo's bound, the chain rule and the counting of light cones. The idea that spacetime is a locally finite network of systems exchanging finite information has been proposed before ([arXiv:1706.06882](https://arxiv.org/abs/1706.06882)), and a web search found other essays in the same direction. I read only search summaries of these, so no claim of novelty is made.

[`check_hearing.py`](check_hearing.py) checks bounded hearing on random and best-case records, the relay counts, the lifetimes and their scaling, the deaf-record counterexample, and the tree and grid counts. The lifetime results cover only 4 to 8 sites. Nothing here has had independent review.
