# One loop or two?

Draft for The Bounded Observer, 15 December 2026. Marks: **[P]** proved under stated premises, **[D]** derived and awaiting review, **[S]** seen in simulation, **[H]** open bet.

**Read with care.** Here "grows", "heals" and "cannot last" describe webs *given* that checks come out matched. They do not describe a process in time. [`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md) proves that checking alone never improves agreement on average.

## 1. The question and the answer

[`IS_SPACE_STABLE.md`](IS_SPACE_STABLE.md) had said that smooth space forms by itself if one agreeing record is enough to check a loop, and might need a push if two are required. No such process has been found since: see [`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md), section 2. It left the choice open.

> **A check uses two records but only one loop. The two are twins, and twins close a single loop between them.**

So the first case holds, given I1. The number of records was the wrong thing to count.

## 2. Twins close one loop [P]

By I1, *no outside ignorance*, every record has a twin with which it is perfectly matched. To check a loop, send one twin along path $A$ and the other along path $B$, then compare them where they meet.

**Theorem 1.** The chance of finding the twins matched is

$$p=\tfrac14\big(1+\chi(B^{-1}A)\big),\qquad \chi(U)=|W(U)|^2-1=1+2\cos\theta .$$

It depends only on the single closed loop: out by $A$, back by $B$.

*Proof.* For the matched state $|T\rangle$, a turn $B$ of the second twin equals the turn $B^{-1}$ of the first. So $\langle T|A\otimes\bar B|T\rangle=\tfrac12\mathrm{Tr}(B^{-1}A)$, and $p$ is its squared size. $\square$

Staying at home counts as a path too, the one through time. Neither path means anything alone, since an open path has no value under the law. Only the loop does.

**Average quality.** Let $a=\langle\chi\rangle/3$ be a loop's agreement: 0 for scrambled, 1 for perfect. Twins that close one loop have quality $c=a$. Two records that are *not* twins, each tied to the frame through its own separate loop, have quality $c=a_1a_2$ when the loops are independent and unbiased **[P]**.

| How the two records are tied | Quality |
| --- | --- |
| Twins, by I1 | $a$ |
| Strangers, through two loops | $a^2$ |

**This gives I1 a new role.** It was introduced to derive quantum theory. Here it decides whether space can begin.

## 3. The corrected threshold [D]

The earlier note guessed that a share of records was usable. The twins allow a direct calculation. Suppose a loop is checked by $N$ twin pairs that have each already been through the surrounding web, so each has quality $c$. The weight of a loop $U$ is then

```math
\big(1+c\,\chi(U)\big)^N .
```

Starting from all turns equally likely, the resulting agreement is

```math
A_N(c)=\frac{\langle\chi\,(1+c\chi)^N\rangle}{3\,\langle(1+c\chi)^N\rangle}=\frac{N}{3}\,c+\dots
```

Setting $c=a$ closes the circle.

| Pairs $N$ | Agreement reached from a trace |
| ---: | ---: |
| 1 or 2 | 0 |
| **3** | $\sqrt2-1\approx0.414$ |
| 4 | 0.599 |
| 10 | 0.824 |

> **Three is enough. With fewer, agreement dies. With three or more, it grows from nothing.**

The three comes from the turns themselves. The gain per round is $N/3$, and 3 is the number of independent directions a two-level record can point in. So it is the same 3 as the dimension of space in [`WHY_SPACETIME.md`](WHY_SPACETIME.md). At $N=3$ exactly the gain is 1, and the next term in the series tips the balance towards agreement.

**The earlier figure of two records is replaced by three.** With one record per cell of about $`2.8\,\ell_P^2`$, agreement needs only a few cells.

If two loops were needed ($c=a^2$), the scrambled state would hold. With $N=10$ the web settles at 0 or 0.81, depending on how it began.

## 4. Simulation with local feedback [S]

The earlier simulation let the whole web share one average. Here each place feels only the agreement in its own neighbourhood, on a four-dimensional grid of $4^4$ observers.

| Test | Agreement |
| --- | ---: |
| One loop, $N=1.5$, started smooth | melts to 0.01 |
| One loop, $N=8$, started scrambled | grows from 0.00 to **0.76** |
| The same web, 40% of links scrambled | falls to 0.09, then heals to **0.79** |
| Two loops, $N=8$, started scrambled | stays at 0.00 |
| Two loops, $N=8$, started smooth | stays at 0.88 |

The difference between one loop and two is the difference between a space that makes itself and one that must be given.

## 5. What this settles, and what it does not

**Settled, given I1:** a check depends on one loop. The scrambled state is unstable once three or more twin pairs check each loop.

**Still assumed:**

- **The checks come out matched.** The weight in section 3 counts webs in which the twins *are* found matched. This is premise A1 of [`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md): that a frame is a shared fact. Checking alone would only reveal what a loop does, not improve it. **This is now the one premise carrying the weight.** [`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md) finds that it is part of the definition of nature and not a separate law.
- **One surrounding loop.** Twins are taken to pass through one typical loop before the check. Longer histories would lower their quality.
- **Independence.** Neighbouring checks are treated as independent in section 3, though not in section 4.
- **Turns only, on a supplied four-dimensional grid.** Nothing here covers boosts, matter or a web that chooses its own neighbours.
- **Small grid.** Larger loops were not studied here. The earlier note shows that they need their own checks.

**No new prediction.** If space did form this way, the moment lies beyond any experiment I know of.

## 6. The chain now

> Records are bounded, so they cannot be perfectly scrambled. Records have twins, so one loop is enough to compare them. Shared facts are found matched, so any trace of agreement grows. What grows is space.

The first two sentences are proved from the programme's premises. The third rests on A1. The fourth rests on the bet that one universal record carries direction.

## 7. Credit and checks

Theorem 1 is a standard property of maximally entangled pairs. The self-consistent balance is ordinary mean-field reasoning. I did not search for earlier uses of either in this setting.

[`check_twins.py`](check_twins.py) tests the theorem, both averages, the gain, the exact values for three and four pairs, the two-loop case and both local simulations. Nothing here has had independent review.
