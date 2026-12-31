# A clock the observer can build

**Daniel John Murray · Bounded Observer R523 · Local research edition · 31 December 2026**

What can an observer establish about the motion of a clock if their preparations, controls, memory and comparisons all belong to the same finite model?

## Main result

Suppose one coarse quantum tick has two equally large sectors separated by one third of a turn. Divide it into $n$ identical steps, where $n$ is a power of three. The shortest forward step uses a phase of order $3n$. Let $b$ be the largest power of three up to $3n$ whose primitive phase is present in the observer's coefficient field, and set $q=3n/b$. For missing phases, $q>1$.

**The same integer $q$ appears in three different questions.**

| Question | Sharp answer in the stated model |
|---|---|
| Can a clock built over that field reproduce the coarse action exactly? | Each coarse block must have dimension divisible by $q$. One block contains a cycle of $q$ orthogonal states. |
| Can an external state instead supply the shortest step? | Its least dimension is $q$. Even a programme consumed after one exact use has this cost. |
| If these phase settings have no individually certain names, what can observers agree on? | Two supplied reference registers yield $q$ perfectly distinguishable relationships. With $k$ registers there are $q^{k-1}$ joint labels. |

These are separate experiments. The upper bounds require the controls given in each construction. The integer counts a missing phase degree, not a new physical constant. The comparison is exact. With nonzero error a fixed finite gate set can approximate the clock arbitrarily well by spending more operations.

## Read in order

1. [Clock.md](Clock.md) proves the spectral obstruction and its observable cost. It preserves the failed determinant shortcut.
2. [Seed.md](Seed.md) accounts for imported reference states and gives the exact trade between ordinary memory and a programme.
3. [Shared.md](Shared.md) gives an experiment in which reliable comparisons precede reliable individual names. The ternary implementation reads, writes and composes relationships.
4. [Transfer.md](Transfer.md) tests whether a relationship survives a lost ordering or an unknown change of basis. A relative phase can recover a lost message.
5. [Optimal.md](Optimal.md) constructs a fixed four-level library. It reaches exponentially fine accuracy in a number of elementary operations proportional to the depth of subdivision, with a matching lower order for algebraic libraries.
6. [Word.md](Word.md) solves a more restricted model with commuting controls. A Fibonacci formula gives the shortest word. Learning the pulse and replaying the trajectory can cost order $n^2$ calls.
7. [Readout.md](Readout.md) turns the four-level idea into a finite test using a coarse standard, storage and a collective measurement. It handles unknown rotations that need not commute with the coarse standard.
8. [Kernels.md](Kernels.md) states which parts are checked by Lean and how to reproduce the calculations.

## One compatible apparatus

The exact and approximate statements have a common example. Take $K=\mathbb Q(i,\sqrt2,\sqrt3)$ and $m=2$. It contains the coarse tick and every elementary operation of [Optimal.md](Optimal.md). It also contains the coefficients of the four-slot alternating projector in [Readout.md](Readout.md), of a uniform ternary probe and its Fourier readout, and of the wrapped ternary shifts. The signed normalized alternating vector uses $1/\sqrt{24}$. Discrete fair choices and basis logic can be implemented over the same field. This consistency of coefficients does not supply storage or compel a physical device to realize the operations.

In this library $b=3$, so the exact clock on the four data levels is impossible as soon as $n=3$. Yet an external three-level eigenstate drives that first exact root, and a pair of such reference registers supports three exact relationships. A relational state can be prepared internally without supplying either named eigenstate.

For a finite approximation on the four data levels use $N=n$ and the tolerance $\delta$ of the readout paper. Choose the integer count of denominator halvings $k\ge 10j+4$ large enough that

$$
2^k > 15(800N/\delta)^2,\qquad N=3^j.
$$

Then the compiled ideal word of length $L\le12k+4$ has error below $\delta/(800N)$. A uniform unitary implementation error at most $\delta/(800NL)$ per primitive suffices by telescoping to put the actual fixed word inside the close promise. Additional trial errors must still obey the readout budget. For fixed $\delta$, a literal coarse replay costs order $N\log N$ elementary gates. The verification procedure also uses at most order $N\log N$ such gates at fixed confidence and tolerance. Its lower bound is in black-box calls. The replay lower bound counts the primitive calls in a repeated word. Classical compilation time, storage, source preparation and isolation are separate costs.

Reducing $\delta$ indefinitely, keeping a whole trial stable, and obtaining a faster physical tick in seconds are different demands. The theorem selects no time scale. A long sequence that simulates a short movement may take longer in laboratory time than the original operation.

## Programme status

The upstream question was whether a continuous evolution can be inferred from a nested clock. This note shows how that inference depends on who constructs the clock and which physical resources are available. A fixed closed catalogue does not give arbitrary exact depth. A finite observation with tolerance can admit good imitations. A shared record can be more accessible than an individual calibration.

The framework still assumes complex quantum mechanics, repeatability and a physically available coarse comparison. The next physical test is to charge the stability of the stored carriers and the apparatus generating the operations in the same evolving model. Nothing here proves a unique universal law or reports laboratory data.
