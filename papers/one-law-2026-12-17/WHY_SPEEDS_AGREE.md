# Why speeds agree, and what agreement explains

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** This note asks why space is nearly flat, as if space came first. From inside the question is shorter: why do small loops leave little? That is a bet (S2 in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9), and it is still open. That they leave nothing at all is something nobody could ever show, because every check has some width **[P]**. For steps told by one number a machine has checked the like: no finite list of sums, however sharply checked, can show that they simply add **[Lean]** (`flat_is_never_shown`).

## 1. Result

[`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md) explained why turns agree round short loops. [`ECHOES.md`](ECHOES.md) asked the same for speeds and tides, where the argument seemed to fail because speed has no top.

> **Records alone cannot settle speed. Records with a clock can.**

| Claim | Verdict |
| --- | --- |
| The argument for turns carries over unchanged | Fails **[F]** |
| No finite record can rule out extreme speeds | **[P]** |
| One tick of a shared clock removes the problem | **[P]** in a simple clock model |
| Speeds then sharpen as turns do, like $6/M$ | **[D]** |
| **So matching explains why space is nearly flat** | **Fails [F]. It explains why space is *sharp*** |

The last line corrects the earlier note, for turns as well as speeds.

## 2. Agreement, once more [P]

`ECHOES.md` replaced the old ceiling by $`|W(h)|^2\le W(1)W(h^*h)`$. That gives a natural measure of how well a loop returns what left:

```math
F(h)=\frac{|W(h)|^2}{W(1)\,W(h^*h)},\qquad 0\le F\le1 .
```

**Agreement is how close a loop comes to its ceiling.** It is the chance that a record and its twin are found unchanged after one of them has gone round, given that it got through. It equals 1 only when nothing happened. For turns it is the measure used before. For a small turn $\theta$ and boost $\beta$,

$$F\approx1-\tfrac14(\theta^2+\beta^2).$$

Turns and speeds count alike.

## 3. Why records alone fail [P]

Start, as before, with no loop preferred. For turns that is an even spread. For boosts the even spread is infinite, since there are endlessly many speeds.

**Theorem 1.** For a record of any finite capacity $n$, agreement with ever faster boosts does not fall to zero. It levels off, at $1/n$ for a pure boost of a single spin. So after any finite number of matches, almost all the weight still lies on extreme speeds.

*Proof.* A fast boost, scaled to size 1, tends to a fixed map onto one state. That map has nonzero overlap with the identity, for all turns in some open set. The weight of fast boosts grows like $e^{2\eta}$ without end, while the match chance stays above a fixed number. $\square$

For the smallest record the trust after $M$ matches is exact:

| Matches | 0 | 1 | 3 | 10 | 100 | Limit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Turns only, $\frac{2M+1}{2M+4}$ | 0.25 | 0.50 | 0.70 | 0.875 | 0.985 | 1 |
| With boosts, $\frac{M+1}{2M+4}$ | 0.25 | 0.33 | 0.40 | 0.458 | 0.495 | **½** |

**With unlimited speeds, a lifetime of matching gives no better than a coin toss.** A top speed would cure this, but the number of records needed grows with the top: 21 for a top rapidity of 5, and 66 for 20.

## 4. Clocks settle it [P in the model]

A record says *what* arrived. A clock also says *how many* arrived in a given time. That is pace, the size of a record, which `ECHOES.md` already needed.

Let a neighbour's ticks come at random at a steady average rate, evenly over all directions. A boost changes the rate, and in most directions it raises it without limit. The log of the match chance, per tick, is

```math
\eta\coth\eta-\cosh\eta\;\approx\;\begin{cases}-\eta^2/6&\text{small}\\-e^{\eta}/2&\text{large.}\end{cases}
```

For large speeds this falls far faster than the space of speeds grows. **So a single matched tick is enough** to make the spread finite, with no top speed assumed. A bounded clock will do, since it can report "too many".

After that, records do their work. With $M$ matched records and $T$ matched ticks,

$$\langle\theta^2\rangle\to\frac6M,\qquad\langle\beta^2\rangle\to\frac{9}{\tfrac32M+T}.$$

With many records and few ticks, both are $6/M$.

> **Directions can be shared by records alone. Motion can be shared only by those who also keep time.**

Space needs agreement about directions. Spacetime needs clocks as well. That is a difference between space and time from inside, though not yet a direction for time.

## 5. What I had wrong: sharp is not flat [F]

`WHY_LOOPS_AGREE.md` said that frames are found matched when carried round, to about $4\ell_P/L$, and that this is why loops nearly close.

Real gravity contradicts that. Around a loop one metre across at the Earth's surface:

| | Size |
| --- | ---: |
| Spread allowed by counting records | $6\times10^{-35}$ |
| Tide actually present, about $GML^2/c^2r^3$ | $2\times10^{-23}$ |

The tide is larger by a factor of a few hundred billion. A frame with that many records, required to be *found the same*, would have a match chance of about $e^{-10^{23}}$. **Taken literally, premise A1 forbids the Earth's gravity.** I should have checked this when I first wrote it.

What survives is weaker. If a loop has some other value $h_0$, the same records home in on $h_0$, with the same spread. The check confirms it.

> **Counting records explains why curvature has a sharp value. It does not explain why that value is small.**

Near the Earth the two effects are equal for loops of about 0.2 mm. Below that the spread is larger than the tide, and above it the tide is larger. Neither can be measured at that size.

**So why is space nearly flat?** Einstein's equation gives the ordinary answer: curvature is set by contents, and contents are thin. But the programme's argument for that equation, in [`WHY_GRAVITY.md`](WHY_GRAVITY.md), *assumes* a smooth spacetime. The later way, in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, puts no space in first, but it bets that, near enough, every place is almost empty. So the circle is not closed:

> Contents set the curvature, if spacetime is smooth. Spacetime is smooth, if curvature is small.

**The premise, restated. A1′:** frames of every size are shared facts *once the curvature due to contents is allowed for*. This is consistent with the world. It also assumes most of what we hoped to explain.

## 6. What stands

- **The prediction is kept.** It is about spread and not value. Lengths in an interferometer depend on motion as well as direction, so it needed this step. With clocks, a relative speed uncertain by about $\ell_P/L$ over a length $L$ gives $\delta L\sim\ell_P$ at every size. The $\sqrt{\ell_PL}$ kind is still not expected **[H]**.
- **The scrambled web still fails.** A scrambled region has no sharp values at all.
- **The gap is better defined.** It is no longer "why do loops agree?" It is *"why is the typical curvature so far below the Planck scale?"* Physics knows this as the cosmological constant problem, or as the flatness of the vacuum. It is one of the hardest open questions there is, and nothing here solves it. [`WHY_CURVATURE_IS_SMALL.md`](WHY_CURVATURE_IS_SMALL.md) separates it into parts and answers some of them.

**How it loses.** As before: a confirmed fluctuation of the $\sqrt{\ell_PL}$ kind.

## 7. Limits, credit and checks

The clock is a simple model, with ticks that come independently. Theorem 1 does not depend on it. Equal starting weight for all loops is the only choice that favours none, but for boosts it is not a true probability until the first tick is matched. The records on an edge were treated as separate, which affects the factor 6 and not the form.

Comparing distant frames and clocks is an established subject, reviewed by [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030) (checked by abstract). I have not established whether Theorem 1 or the trust formula is new.

[`check_speeds.py`](check_speeds.py) tests the measure of agreement, the trust formula, the blind side of finite records, the effect of a top speed, the clock, the shared law, the size of the Earth's tide and the homing on a nonzero value. Nothing here has had independent review.
