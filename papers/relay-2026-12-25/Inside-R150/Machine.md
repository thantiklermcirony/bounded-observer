# When a later start wins the race

**R150 · Strict order test and reversible example · Conditional derivation and simulation**

[Main study](README.md) · [Simultaneous version](Common.md) · [Lean argument](Common.lean) · [Run the model](machine.py) · [Saved output](machine.txt)

One runner starts later and finishes earlier. You know who spent less time running even if you cannot read a clock. Here that trick is enough to locate a difference between two laboratories using three signal directions.

## The test

Use the same straight trajectories and repeatable routes as in the [main study](README.md). A return including fixed processing acts as $F(t)=At+c$ for the fast route and $G(t)=Bt+e$ for the intermediate route. Each chart has its own numbers. They must agree on the events and their local order. In the target chart $A,B>0$ and $B=1+r_T(A-1)$.

1. In the sender's stationary test compare X, three intermediate far trips and $m$ fast near trips, with Y, three intermediate near and $m$ fast far trips. Require Y to **start later and finish earlier** for $m=4$. Require X to do that for $m=5$. The duration difference X minus Y is $3c_0-mf_0$, where $c_0,f_0$ are the positive increases in trip time from near to far. So $`4/3<r_S=c_0/f_0<5/3`$. No equality of starting times enters the decision.
2. Send fast pulses at $a,b$ and intermediate pulses at $\alpha,\beta$ with $`a<\alpha<\beta<b`$. Recycle returned pulses. Look for the intermediate pair to finish outside both fast pairs.

```math
G^3(\alpha)<F^m(a)<F^m(b)<G^3(\beta),\qquad m=4,5.
```

In the target chart $B^3(\beta-\alpha)>A^m(b-a)$ for both $m$. Since the intermediate launch interval was shorter, $B^3>\max(A^4,A^5)$. But $4/3\le r_T\le 5/3$ would imply $B^3\le\max(A^4,A^5)$ by the [polynomial bound](Common.md). The two stationary ratios therefore differ. Increasing clock relabellings preserve every comparison. Even the sign of motion is unnecessary for this inference. It assumes the existence of affine descriptions with constant processing offsets.

## Is this a lucky choice of speeds?

There is a design for **any strictly receding case** in the straight continuous model, given enough launch freedom, adjustable fixed route delays and time. In the sender chart $`1<A_S<B_S`$ and $B_S>A_S^{r_S}$ by the main paper. Pick integers with

```math
1<m_-/n<r_S<m_+/n<\log(B_S)/\log(A_S).
```

Use density of the rationals and a common denominator. Give each stationary winner a starting handicap smaller than its strict duration advantage. For the moving test choose $a$ and $\alpha>a$. Increase the constant fast processing time so both $F^{m_\pm}(a)$ occur after $G^n(\alpha)$. Choose $b$ sufficiently late and $\beta=b-\varepsilon$ for any fixed positive $\varepsilon$. Since $B_S^n>A_S^{m_\pm}$, both $F^{m_\pm}(b)$ then occur before $G^n(\beta)$. If $r_T$ were in the bracket, convexity of $x^{r_T}$ at 1 gives

$$
B_T^n=(1+r_T(A_T-1))^n\le A_T^{nr_T}\le\max(A_T^{m_-},A_T^{m_+}).
$$

The observed order rules this out. This written existence proof can require long flights and delays or fine resolution. Designing a schedule with known parameters differs from checking a completed record using order alone. There is no uniform cost bound here.

## An internal record

In this example A and B name the two home markers. A tick is a quarter unit of time and a cell is $1/36$ unit of distance. The same rule repeats on a ring of 2097176 cells.

* **Stream.** Outgoing fast and intermediate packets move 12 and 6 cells per tick. Returns move $-12$. A stays put, B moves 4 cells per tick from cell 144. Auxiliary markers move with their home. Only exact meetings at ticks count. The working paths never need a trip around the ring.
* **Record.** Each home marker records a mask of all tagged incoming events at its own cell, by exclusive OR. A nonempty mask advances a circular pointer modulo 32. The stored word has no timestamps. The external audit checks that this finite record never wraps. A tie occupies one slot.
* **Scatter.** Each route has one preloaded packet. Its stage specifies a reflector and an outgoing channel. The reflector swaps that outgoing state with the corresponding returning state. At home a returning state and the next outgoing state are swapped. A final return continues through. The two banks apply in a fixed order even on states where both controls fire. No packet is copied or destroyed. Initial launches are in the prepared state. The route list specifies wiring. There is no conditional test of an expected arrival time.

Each step permutes a finite state space. To invert, undo the swaps in reverse order, reconstruct the incoming mask, undo the pointer and XOR, then stream backwards. All controls are local and maximum displacement is 12. Labels can be separate tracks.

### A worked record

The bare moving echoes are $2t+9$ and $4t+27$. After **each** fast return, including the last, the packet first travels to a reflector 768 cells from A and back. Its completion therefore includes 128 ticks of constant processing. A's other small loops have reflectors at 12, 612 and 624 cells. They start the first intermediate, second intermediate and second fast journeys. Thus $F(t)=2t+41$ and $G(t)=4t+27$.

| Comparison | Earlier train | Later train |
|---|---:|---:|
| Fast launches | 0 | 26 |
| Intermediate launches | 0.5 | 25.5 |
| Third intermediate completion | 599 | 2199 |
| Fourth fast completion | 615 | 1031 |
| Fifth fast completion | 1271 | 2103 |

The smallest final margin is 16, but at launch it is only 0.5. Errors below 0.25 per mark suffice to preserve the required order here. This does not certify constant route physics.

A's stationary reflectors are 24 and 72 cells away. B's are 16 and 32 cells away. The local races use the raw routes, since any extra distance-independent processing with the same counts cancels. The simultaneous version would have no handicaps. Here the following tick pairs are (start, finish).

| Home | X4 | Y4 | X5 | Y5 |
|---|---|---|---|---|
| A | (0,70) | (2,68) | (2,76) | (0,78) |
| B | (0,66) | (3,54) | (0,69) | (3,60) |

A sees Y win under handicap, then X. B sees Y win both under handicap. This independent local check places B above $5/3$. A's remote test alone already excluded B from the bracket.

### What breaks

Removing the fast delay loses the nesting. Tying the two late launches loses the strict launch test, although a weak inequality would still suffice. Moving B by one cell from 144 to 145 loses the distant comparisons while both local races survive. At the first fast encounter, exact contact requires the initial separation to be divisible by the relative step 8 before wrap. Among cells 137 to 144 only 144 gives a complete record in the tested window. Keep the missing records. Their absence cannot certify agreement.

The replay reverses all 13 runs and another 44 configurations with dirty memory and overlapping markers. This is a constructive example in a preferred lattice. Bodies move on prescribed tracks with no backreaction. The design assumes independent channels, ideal relays, prepared initial states and constant propagation. It gives no proof of material stability, continuum covariance, conserved mechanical momentum, or a route from a wave Hamiltonian to this apparatus. The next question is how much order survives finite packet width, imprecise registration and mobile supports.

## How fine do the ticks have to be?

A finer register fixes **some** missing observations. Keep the geometry and route list fixed in original units. For an initial integer separation $D$ in original cells, subdivide each original cell and tick into $s$ equal parts each. Keep the velocities in cells per tick unchanged. The first fast ray meets B at $D/8$ original ticks, so $sD$ must be divisible by eight for exact point contact before wrap.

This is sufficient for the entire experiment. In original ticks, for launch $t$ and outward speed $j$, the meeting is at $(D+jt)/(j-4)$ and the return is at $(D+16t_{\rm meet})/12$. Thus the completion maps are

$$
F(t)=2t+D/4+128,\qquad G(t)=4t+3D/4 .
$$

In subdivided ticks, all four initial launch times are even. If $sD$ is a multiple of eight, both maps in subdivided units preserve even times with the delay scaled by $s$. The meeting times are integers as well. The stationary loops already use whole ticks. So the smallest possible factor is the denominator of $D/8$ in lowest terms. A fixed factor of eight covers **every original integer phase** without knowing the separation first. A new shift of one *fine* cell can break the test again. This is a result about a specified set of starting positions and point contacts.

The two tight margins in original ticks are

$$
F^4(0)-G^3(2)=64-12(D-144),\qquad
G^3(102)-F^5(104)=384+8(D-144).
$$

Both are positive exactly for integer $97\le D\le149$. The other comparisons follow by increasing completion times. Thus at 145, increasing resolution restores the record and its strict inference. At 150 it restores contact but the first margin is negative. At 96 there is a tie. A detector can work perfectly while the schedule is uninformative. These statements assume enough time and room before wrapping. The [phase replay](phase.py) checks 4096 exact schedules and reverses another 13 complete lattice runs including both boundaries. [Output](phase.txt)
