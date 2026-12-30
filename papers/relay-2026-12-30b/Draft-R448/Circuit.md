# One event on a moving clock

**Daniel John Murray · Bounded Observer R448 · Synthetic calculation**

[Main result](Main.md) · [Clock proof](Clock.md) · [Translation estimate](Translation.md) · [Python](wave.py) · [Transcript](wave.txt)

These tests condition on exactly one event. The event's tick is uniform among $1,\ldots,N$. The comparison device starts with one finite private clock and repeats one unitary. A single event makes it possible to test the direction of the clock and the order of the controls directly.

## What is computed

Use the odd grid $x_l=-2+4l/M$ on a circle of length four. Prepare the normalized pure superposition of grid points in $[0,1)$. The launch has sharp edges. The proof's auxiliary [cutoff](Mask.md) is never applied by the simulator.

Let $R_w(x)$ be a smooth increasing step, zero below $-w$ and one above $w$. Inside, with $v=(x+w)/(2w)$, take
$$
R_w(x)=\frac{e^{-1/v}}{e^{-1/v}+e^{-1/(1-v)}} .
$$
Use $s(x)=1-R_w(x)$ on $[-1,1]$ and $R_w(x+2)$ or $R_w(x-2)$ on the left or right exterior interval. This makes a periodic return near the seam. Define
$$
D(x)=\mathrm{diag}(1,e^{\mathrm i\pi s(x)}),\qquad
W=D T^M_{1/N}D^\dagger .
$$
The Fourier multiplier at integer frequency $r$ is $e^{\mathrm i\pi r/(2N)}$. The positive sign translates a function to $F(x+1/N)$, so a packet initially at $x$ travels **left**, toward zero. Across the transition a trajectory acquires the difference of the two phase angles. The code checks signed Fourier modes, including both grid frequency endpoints, after dressing by $D$.

At each visit the control $V_j$ acts first. Apply $W$ to the port and clock, leaving the workspace untouched. Trace out the clock for a diagnostic at each prefix. The next step retains the full joint vector. The clock has dimension $M$ even when $N>M$.

For the reference, let $Q_0$ be the initial laboratory density matrix and $P_0=0$. With $Z$ acting on the port, update
$$
Q_j=V_jQ_{j-1}V_j^\dagger,\qquad
P_j=V_jP_{j-1}V_j^\dagger+ZQ_jZ/N .
$$
The visible reference state is $P_j+(1-j/N)Q_j$. The first term sums the cases where the event has occurred. The second gives its remaining probability. The code also enumerates all possible event locations independently on the small examples.

## Finite comparisons

Begin the port and workspace in $\Phi^+=(|00\rangle+|11\rangle)/\sqrt2$. Divide the run into four successive parts and apply $V_j=\exp(-\mathrm i\theta P)$, using $P=X\otimes I,Y\otimes Z,X\otimes X,Z\otimes X$ in turn. Choose $\theta=2\arcsin(0.8/(2N))$. Then $`\sum_j\|V_j-I\|=0.8`$. The table gives the maximum trace distance over all prefixes and the distance after the last tick.

| Visits $N$ | Clock size $M$ | Width $w$ | Maximum | Final |
|---:|---:|---:|---:|---:|
| 288 | 225 | $1/8$ | 0.077710 | 0.061615 |
| 288 | 525 | $1/16$ | 0.038454 | 0.030637 |
| 288 | 1,125 | $1/32$ | 0.019106 | 0.015240 |
| 288 | 2,475 | $1/64$ | 0.009637 | 0.008029 |
| 288 | 5,625 | $1/128$ | 0.004757 | 0.003811 |
| 1,024 | 525 | $1/16$ | 0.038474 | 0.030662 |

The first five cases narrow the phase transition while increasing the number of samples across it. The last case reuses the second grid with more visits than grid points. These are individual trajectories. The uniform error argument and the treatment of other event counts belong to the [main proof](Main.md).

## Controls that expose mistakes

* **Order.** Start in $|0\rangle$ and apply a single Hadamard before tick $t$. An event at or after $t$ gives $|-\rangle$. Earlier events leave the input unchanged. Thus the exact final minus probability is $(N-t+1)/N$. At $t=6,N=19$ the reference gives $14/19$ and the device gives $0.736138$. The script checks the first tick, last tick and $N=1$ as well.
* **Direction.** With no controls and initial $|+\rangle$, the reference is $I/2$ halfway through 32 visits. At $M=1125,w=1/32$ the distance to this state is $0.016913$. Reversing the translation gives $0.497081$. Idle computational basis states remain unchanged on the visible port at every tested prefix.
* **Rapid control.** At $N=1024,M=525,w=1/16$, apply $X$ on the port before every visit. The unadjusted control sum is 2048. Even allowing workspace-only factors, flipping a fixed port basis vector to an orthogonal one costs at least $\sqrt2$ each time. The reference ends in $\Phi^-=(|00\rangle-|11\rangle)/\sqrt2$ since $X$ and $Z$ anticommute and there is exactly one event. The finite device gives the $\Phi^-$ outcome with probability **0.000020**. Its final trace distance is **0.999980**. This test uses the same grid as the final row above. The grid that worked for slow changes fails for this rapid sequence.

## Two events and a direct sum

[Two-clock script](two.py) · [Results](two.txt)

For an independent check of coincident flips, the second script averages the exact target over two labelled events with independent uniform ticks. Both events landing in one tick cancel. If $B_j(t)$ sums laboratory states for assignments of $j$ events to the first $t$ ticks, let $a,b,c$ be the previous sums for zero, one and two events after applying the current control. The new sums are
$$
 a,\qquad b+ZaZ,\qquad c+2ZbZ+a .
$$
In the third expression the last term comes from both events at the current tick. For the prefix state, add the terms for events still in the future with multiplicities $2(N-t)$ and $(N-t)^2$ on the one- and zero-event sums, then divide by $N^2$.

The comparison gate uses two independent coordinates with the product phase. A further test uses the zero-, one- and two-event sectors with Poisson weights at $\lambda=0.4$, placing all higher counts in sector zero. The observed states add after the sector label is traced. This is equivalent to starting the direct sum in a pure superposition with squared amplitudes equal to the sector weights. The control is the same rotation about $(X+Z)/\sqrt 2$ on each visit, with total operator-norm budget at most 0.9.

At 32 visits the largest trace distance across prefixes of the direct sum from the full independent process fell from 0.0246138 at $M=65$ to 0.0083965 at $M=257$. The latter device has $1+M+M^2=66307$ private dimensions. The parameters and the particular control matter. This example gives no guarantee at that finite dimension for other tests.
