# A phase average generated inside the apparatus

**Daniel John Murray · Bounded Observer · R343 · Construction and intervention**

[Guide](README.md) · [Previous test](../Inside-R342/Compare.md) · [Lean](Counter.lean) · [Computation](counter.py) · [Replay](counter.txt)

An experiment asks for the same unknown phase on every tick of a run, with different phases averaged over runs. Who supplies the phases? Here the average is generated coherently in a single apparatus. The construction needs one blank counter, a conditional shift and a fixed clock. Removing one counter position results in a specific interference test.

## 1. Replace the external phase by a reversible count

Take the [clock model](../Inside-R342/Clock.md) $V(z)=A+zB=U(I-Q+zQ)$, $|z|=1$, with input $x$ and $N$ ticks. Write

$$
V(z)^N x=\sum_{j=0}^N z^j v_j .
$$

The $v_j$ include every path with $j$ occurrences of the phase sector. They may interfere. Give a counter a unit initial state $c$ and a unitary advance $S$. Use the fixed operation

$$
L=A\otimes I+B\otimes S=(U\otimes I)((I-Q)\otimes I+Q\otimes S).
$$

The last factor is unitary on the two orthogonal input sectors. Expanding the product gives the exact state $\sum_j v_j\otimes S^j c$ at tick $N$. No part of this operation reads or selects the number $j$. An observer who does not inspect the counter retains the cross terms weighted by its overlaps.

A counter with $N+1$ positions in a cycle and a localized launch has orthogonal states through tick $N$. Reading only the first device gives exactly the uniform phase average of every final effect. Indeed only equal powers survive in either calculation. The same holds for any phase-independent operation on the device and other systems after these ticks.

### When the count is optimal

For the architecture above, require exact removal of every unequal-power cross term through $N$. This is equivalent to

$$
\langle c,S^j c\rangle=0\qquad (1\le j\le N).
$$

Unitarity then makes the first $N+1$ counter states orthogonal, forcing at least $N+1$ dimensions. [Counter343.minimum](Counter.lean) verifies this step. Necessity also follows if a common source must average every interferometer in a class containing two paths that differ by each possible $j$, with both quadratures readable. Run $j$ calls on one arm and bypass them on the other, then recombine with relative phase zero or a quarter turn. Any residual inner product appears in one of the two readings. A single preselected scalar average could cost less. Nothing in this argument gives a lower bound for an arbitrary device that need only supply that number.

The counter is an internal physical record of a path count. Tracing it out is essential. Returning it unchanged in a pure product state while keeping all these path distinctions elsewhere is a new task, with a cost in the other degrees of freedom.

## 2. Take away one position

Give the counter exactly $N$ positions. On the wrap from the last to the first position multiply by a fixed unit complex number $\eta$. There is just one collision among the powers zero through $N$, since $S^N c=\eta c$. With terminal yes effect $E$, denote the ordinary phase probability by $p(z)$, its mean by $p_0$ and its complex coefficient at order $N$ by $c_N=\langle v_0,E v_N\rangle$. The blind-to-counter probability becomes

$$
P_\eta=p_0+2\mathrm{Re}(\eta c_N).
$$

For the four fixed wraps $1,i,-1,-i$ this gives a test independent of the starting phase convention,

$$
\sqrt{(P_1-P_{-1})^2+(P_{-i}-P_i)^2}=4|c_N|.
$$

With $N+1$ positions the same expression is zero. Every wrap phase common to a given power cancels, including if a different convention for the origin is used.

For the sixty-use model fitting the [Bao trace](../Inside-R341/Experiment.md) within three printed bars, [the lower witness](../Inside-R342/margin.txt) gives $|c_{60}|\ge0.06541990$. The four-setting contrast must therefore be at least **0.26167960**, versus zero with 61 positions. At least one opposing pair differs by over 0.185 in probability. This is a requirement of a device realizing the stated coherent substitution. It does not follow from a black box with inaccessible phase sectors.

| Counter length | Wrap 1 | Wrap $i$ | Wrap $-1$ | Wrap $-i$ |
|---|---:|---:|---:|---:|
| 61 | 0.18809322 | 0.18809322 | 0.18809322 | 0.18809322 |
| 60 | 0.33388320 | 0.21635330 | 0.04230323 | 0.15983313 |

These are [simulations of the archived schedule](counter.txt). The four wraps are alternative device settings. The source phase is no longer a free per-tick instruction. Implementing the intervention still requires a way to choose or construct the different counters while preserving the two branches and their coherence. Treating a recorded classical count as a coherent shift would invalidate the prediction.

If all four probability errors including implementation uncertainty are bounded by $\delta$, the change of this contrast is at most $`2\sqrt2\,\delta`$ by the triangle inequality. With $\delta=0.02$ per probability, the ideal classes remain disjoint. A 0.02 allowance is an example, not a measured error budget. Decoherence of the wrapping paths is a physical failure mode.

## 3. Make the comparison run by itself

The [R342 protocol](../Inside-R342/Compare.md) compares the first device after $N$ phase ticks and one ordinary advance with a matched device after one reversed-sign tick. Here are the stages of a single unitary machine.

* Both devices are present at launch in $x$. The counter starts localized. A two-state pointer starts blank.
* On the first $N$ transitions apply $L$ to the first device and the counter. The second device waits without evolving in this model.
* On the next transition apply $V(1)$ on the first and $V(-1)$ on the second. These are two fixed matrices.
* On the next transition apply $\Pi_+\otimes I+\Pi_-\otimes X$ to the two devices and pointer. Here $\Pi_\pm=(I\pm\mathrm{Swap})/2$ and $X$ flips the pointer. The exchange covers the entire two devices. It excludes the source counter and the larger controller. Copying just their yes lights would be a different test.

Let the listed transitions be $W_j$. On an additional register of $N+3$ stages install

$$
T=\sum_{j=0}^{N+2}|j+1\bmod (N+3)\rangle\langle j|\otimes W_j ,
$$

where the last transition is identity on the payload. This is a unitary because different inputs have orthogonal stage destinations and each transition is unitary. Every tick applies $T$. The pointer can be read at stage $N+2$. Extra identity stages can hold that answer for a finite interval. One copy of this construction has dimension $2(N+3)(N+1)D^2$ for two $D$-dimensional devices. This is an upper bound. We have assumed a stage register, available interactions, matched launches and a blank pointer. The clock is cyclic. This construction promises one comparison from the stated initial condition and no automatic supply of fresh blanks.

With the optimal counter, ignoring the counter and inspecting the pointer gives the same probability as the R342 discrete average. For the archived sixty-use pair the two simulated values remain **48.4441% and 50%**. No counter basis has to be measured. The [script](counter.py) explicitly propagates the payload at each visited stage, projects both exchange arms and reverses the comparison coherently. It checks the identities for all eight schedules. The block matrix $T$ itself need not be allocated in memory.

## 4. What is fixed and what is still chosen

Any such finite $T$ has a time-independent Hermitian logarithm by diagonalization. For a tick duration $\tau$ and phases chosen in $(-\pi,\pi]$, choose energies $-\hbar\theta/\tau$ for eigenvalues $e^{i\theta}$. This embeds the discrete law in a continuous one with the same stroboscopic readings. The logarithm need not be local and its branches are not unique. Neither spatial dynamics nor the length of a tick has been selected.

The [founding theorem](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) permits the full finite matrix algebra with trace as return weight. For the rank-one preparation $X_0$ and pointer projection $P$, the observed probability is $W(X_0 (T^j)^\dagger P T^j X_0)$. Thus one repeated operation suffices for this comparison. The theorem still allows other choices of that operation. Establishing that nature selects particular interactions and makes the preparation available remains the larger question.
