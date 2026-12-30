# Who pays for the last comparison?

**Daniel John Murray · Bounded Observer R443 · Written proof for review**

[Guide](README.md) · [Rate theorem](Main.md) · [Return algebra](../Draft-R439/Room.md) · [Simulation](inside.py) · [Output](inside.txt)

## 1 · The entire experiment as one reversible evolution

Let $W(1)=K$ be the idle return of a finite room under the full programme law. The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L254-L263) identifies ordinary matrix traces. With the additional [five control tests](../Draft-R439/Room.md) for a calibrated visible algebra of size $v$, its multiplicity is $m=K/v$. This arithmetic gives the physical interpretation of the dimension bound **if** the visible operations, independence at launch and interactions in [Main](Main.md) are certified. The [finite-error analysis](../Draft-R440/Record.md) explains which extra word returns are needed.

Conversely any constructed device combined with a fixed laboratory design gives a room of dimension $vm$. Apply the fixed laboratory gate controlled on quiet, followed by the device gate. Their product is one repeated unitary $U$. Evaluate all gate words by ordinary trace to realize the programme's law. In log dimension per visit, a laboratory of rate $b$ leaves at most $w-b$ for the device when the whole room has rate $w$. For the demanding laboratory of [Code](Code.md), the pure launch model requires
$$
 w\ \ge\ b+\min(b,R_\epsilon).
$$
In the storage-limited region $`b<R_\epsilon`$, at least as much log dimension must remain hidden as the laboratory itself uses. The bare return law cannot determine the ratio.

## 2 · Move the choice of time and a single answer into the room

For a specified terminal effect $0\preceq E\preceq I$ on the visible algebra and a chosen visit $j$, supply an internal schedule register with $N+2$ positions and an answer bit initially zero. At the first $j$ positions apply $U$ each time. At the next apply the block matrix

```math
 B_E=\begin{pmatrix}\sqrt{I-E}&-\sqrt E\\ \sqrt E&\sqrt{I-E}\end{pmatrix}
```

on the visible system and answer bit, leaving the private system alone. This is unitary by commuting functional calculus. At the other positions apply identity. Always advance the schedule cyclically. The sum of the forward matrix units of the schedule tensored with the listed gates is one fixed unitary. The probability of answer one from visit $j+1$ through the hold interval is exactly the original event probability. Extra dimension is $2(N+2)$ and the extra initial condition is a specified clean register. The schedule does not run indefinitely without wraparound.

For a family of effects indexed by a program, an orthogonal selector costs its number of programs in dimension. The bound in [Main](Main.md) treats different terminal readings as alternative experiments. It does not provide a single finite program for all measurements, a method for learning an unknown simulator's support or a source of clean starts. The ticks count applications of the whole unitary. A physical time parameter and a local generator have not been derived.

## 3 · One explicit comparison

Use two visits and qubit phase noise with quiet probability $p$ at each visit. Compare independent fair signs with one fair sign reused twice. Both models have the same warning probabilities. A plus state on the port, identity laboratory control, and a test for quiet and port minus after two visits give probabilities $p^2/2$ and zero. One fixed effect works against this named alternative, with no access to its private register. The same result follows from the internal answer bit above.

[The check](inside.py) combines the private device clock and the terminal schedule into one four-position clock. Both circuits have a two-state port, three visible flag states, five private record states and a two-state pointer. Four scripts for independent signs give dimension 960. Two scripts for repeated signs give dimension 480. These are construction costs, with no claim of minimality. At $p=1/\sqrt2$ the absolute gap is $1/4$. The program also checks a nonprojective effect and the hold after readout.

## 4 · What could refute this model in a laboratory?

At fixed survival $p$, an experiment with independently calibrated sign pulses could implement the above two interventions. Include warning trials in the denominator. Compare the **unconditional** quiet-and-minus rates. For a general distribution of classical signs $s_i=\pm1$ independent of the warnings, that rate is
$$
 \Pr(\text{quiet and minus})=\frac{p^2}{2}\big(1-\mathbb E[s_1s_2]\big).
$$
This follows by multiplying the two phases. A biased initial state, additional rotations, pulse errors or a state-dependent warning require a new calculation. Even under ideal conditions the test identifies a correlation, not its unique physical source. A result inconsistent with the calibrated prediction could reject that device model. It would not by itself disprove the return representation.

There is also a strict limit on what an observer could demand from one run. If each trial uses the same unknown script law and every named deterministic script is an allowed alternative, the fresh law is their convex mixture. No one fixed signed event gap can separate it in the same direction from every member of that mixture. The tests in [Code](Code.md) exploit the ability to pose a question about a specified replacement.
