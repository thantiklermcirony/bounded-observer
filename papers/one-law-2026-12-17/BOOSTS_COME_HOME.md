# Boosts come home as turns

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed and ruled out.

**Added 16 December 2026.** Flat spacetime appears below as a worked case, because its answers are known. It is not put in first. What it takes for such a space to exist is in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 8.

**Update.** [`ECHOES.md`](ECHOES.md) answers the open question of section 6: turns alone are *not* enough. It also corrects two statements here, marked below.

## 1. Result

[`THE_CLOSED_LAW.md`](THE_CLOSED_LAW.md) found a conflict. Relativity needs boosts, and a boost gives a value above the ceiling set by rule 2. I offered three ways out, the third being that relativity is not exact.

None of the three is needed. The conflict came from my own mistake: I gave a value to an open path.

> **A boost takes you to a different observer. It is not a loop. When you come home, all that is left is a turn, and turns obey the rules.**

| Claim | Verdict |
| --- | --- |
| Bounded records and exact relativity contradict each other | Withdrawn **[F]**, for records in a web without end. A finite whole has no exact relativity inside it: see section 7 |
| Every round trip through moving observers is a pure turn | **[P]** |
| In flat spacetime, the turn equals an area in hyperbolic space | Known, and checked |
| The web's *contents* can also favour no speed | Fails, if each region holds finitely many observers **[P]** |
| Tidal gravity is covered too | Not by turns. By echoes: `ECHOES.md` |

## 2. The mistake

In [`WHY_SPACETIME.md`](WHY_SPACETIME.md) an observer is a unit $u$: the record that counts as "no information". Two observers in relative motion have *different* units.

To say that a boost has value $2\cosh(\eta/2)$, I compared the start of the path with its end as if both observers used the same unit. No inside observer can do that. It is a shared standard of rest, which is an outside view.

## 3. The theorem [P]

Let $u$ and $v$ be observers, with $\det u=\det v=1$. Let $B$ be the boost carrying $u$ to $v$, so $BuB^\dagger=v$. Each observer describes records against its own unit. In those terms the step is

```math
R_{vu}=v^{-1/2}\,B\,u^{1/2}.
```

**Theorem 1.** $R_{vu}$ is unitary with determinant 1. So every round trip has a value between $-2$ and $2$, and rules 1 to 3 hold with $n=2$.

*Proof.* $R_{vu}R_{vu}^\dagger=v^{-1/2}BuB^\dagger v^{-1/2}=v^{-1/2}vv^{-1/2}=1$. A product of such steps is again unitary, and a trace of unitary two-by-two matrices obeys the three rules. $\square$

**Theorem 2.** The loop values are the same for every moving observer.

*Proof.* Apply one change of observer $g$ to everyone. The boost from $gug^\dagger$ to $gvg^\dagger$ is $gBg^{-1}$, so each step changes only by a turn of each observer's private frame. These cancel round a loop. $\square$

So **relativity is exact for the loop values**, and every record stays bounded. The symmetry acts on the whole web and not inside any one record. This does not evade the theorem that boosts have no finite unitary form. It respects it: the web is unbounded, and its records are not.

This is how Wigner described particles in 1939. A particle's spin is a small record. Changing observer moves the particle among its possible motions, and turns the spin.

## 4. What is left when you come home

In flat spacetime, three observers in relative motion form a triangle in hyperbolic space, where distance is rapidity. A record carried round it returns turned by exactly the **area of the triangle** (the Thomas–Wigner rotation). For two small speeds $v,w$ at right angles, the turn is $vw/2$, in units where light has speed 1.

This has been seen. The same turning, called Thomas precession, changes the spin–orbit splitting in atoms by a factor of one half.

**UHL reappears as something loops can measure.** The hyperbolic geometry of observers is not a picture drawn behind the web. It is what round trips through moving observers add up to.

**Speeds from turns.** In a test with four observers, the turns alone fixed all six numbers describing their relative motion, starting from a nearby guess. So speed need not be added to the law, at least in that example and in flat spacetime. I have not proved it in general, or excluded a second distant solution. **Corrected:** this works only if spacetime is already known to be flat. In general the turns say nothing about speeds.

**A correction.** Premise S3 in `WHY_SPACETIME.md` says that short loops nearly close. That holds for observers nearly at rest with one another. For moving ones the loop turns by the hyperbolic area even in empty space, and curvature is what is left after that area is removed.

## 5. The price: contents cannot favour no speed

The *values* are the same for all speeds. Can the *arrangement* of observers also favour none?

**Theorem 3 [P].** No random web in flat spacetime can treat all places and speeds alike and also have a finite, nonzero average number of observers in each region.

*Proof.* Count observers by place and speed. If nothing is favoured, the average count is spread evenly over spacetime and over the space of speeds. That second space is hyperbolic space, whose volume is infinite. So every region holds infinitely many observers or none. $\square$

[Bombelli, Henson and Sorkin](https://arxiv.org/abs/gr-qc/0605006) prove a close relative: points scattered evenly in spacetime cannot be joined into a web with finitely many links each without favouring a frame. Giving each observer its own motion avoids that theorem, as the check shows for 40 observers. It then runs into Theorem 3.

An infinite number in each region would break the area rule. So for bounded contents:

> **The law favours no speed. The web's contents must.**

This agrees with [`WHY_ALIKE.md`](WHY_ALIKE.md), which found one law and not one landscape. It also agrees with what is seen: the oldest light picks out one state of motion, although no law does. It is not a distinctive prediction, since ordinary matter would do the same.

**Why this matters for tests.** If the smallest links themselves form a favoured frame, that frame could leak into the laws, as a speed of light depending on energy. Experiments limit this tightly. Nothing here shows that the leak is zero. It is now a question about contents, and the programme must answer it.

## 6. Where it still does not close: tides

There are two ways to go round, and I had not separated them.

- **Carry** a record, handing it at each step to the next observer, at rest with them. This always comes home as a turn.
- **Translate** a description, keeping the thing described the same. In flat spacetime this comes home unchanged. In curved spacetime it can come home *boosted*. That is tidal gravity, the part that pulls falling objects apart.

Only the first gives loop values that obey rule 2. In the check, a translation trip gave 2.01, above the ceiling.

Does the carried record feel the tide? If it passes only between observers at rest, **not at all**. (**Corrected:** in the example the last pair were in relative motion. A tide means that not all pairs can be at rest.) For moving ones, yes: the turn changed by 0.04. That fits experience, since tides are noticed only as changes in relative motion.

So the loop law can hold tidal gravity only through webs of moving observers. Whether their turns *always* recover it in full is open.

> **Question.** Do the turns of all carried loops fix both the speeds and the curvature, with nothing left over? **No:** see `ECHOES.md`.

If not, speeds must be added to the law as facts of their own. Premise S2 in `WHY_SPACETIME.md`, *steps add*, uses translation and so waits on this too.

## 7. What changes

- The conflict in `THE_CLOSED_LAW.md` is resolved for flat spacetime. The light cones and the loop law now fit together there.
- The possible prediction that relativity fails is **withdrawn**. The reason given for it was a mistake. There is another reason now ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9): in a finite whole exact relativity would leave the steps of light with nothing to do **[Lean]** (`no_boost_in_a_whole`). But nobody alone will ever see the misfit. The programme again has no prediction of its own.
- The open part is smaller and sharper: tides, and the frame of the contents.

**How it loses.** A two-level record carried round moving observers that returns with lost purity beyond known causes, or turned by something other than the hyperbolic area plus curvature. Either would also break standard physics.

## 8. Limits, credit and checks

Each observer here has a definite motion. A record whose motion is itself uncertain needs more than two levels, and its spin alone then looks different to different observers. [Gingrich and Adami](https://arxiv.org/abs/quant-ph/0205179) show that entanglement can move between spin and motion in this way. A record of *exact* motion would need unlimited capacity, so bounded observers know motion only roughly. That has not been built in.

The mathematics is known: Wigner's classification of particles, and the rotation as an area, reviewed by [Rhodes and Semon](https://arxiv.org/abs/gr-qc/0501070). Wigner's work and the atomic factor of one half are quoted from general knowledge. The others were checked by abstract or search summary. I have not established whether Theorem 3 has been stated in this form.

[`check_boosts.py`](check_boosts.py) tests Theorems 1 and 2, the area, speeds from turns, a web without a favoured frame, and tides. Theorem 3 is an argument on paper; the check shows only how fast the space of speeds grows. Nothing here has had independent review.
