# When does a record force a clock inside the machine?

**Daniel John Murray · The Bounded Observer · R417 · 30 December 2026 · Mathematical draft for review**

[Study guide](README.md) · [A qubit that imitates the curve](Schedule.md) · [Finite accuracy](Precision.md) · [Construction](controller.py) · [Output](controller.txt)

Two instruments pass the same clock test. One picks a time and reports what happened by then. The other follows a program that gives the same final probabilities. In the [three-tick example](Schedule.md) changing the last pulse alone separates their predictions by 75 percentage points.

We can go further. Under a specified reversible tick, how much state space must the instrument have if it gets **every sequence of pulses** right and also tells us when it is finished? Can the uniform state of an entire finite world do this unassisted?

## 1. The comparison being requested

Let $p$ be a delay law on $0,\ldots,d$ with $d\ge1$. Each pulse supplies a unit complex phase $z_i$. Write $Z_0=1$ and $Z_j=\prod_{i=1}^j z_i$. A clock that accumulates the phase up to $J\sim p$ gives a mean return
$$
 A(z)=\sum_{j=0}^d p_j Z_j .
$$
A balanced interference comparison with an unpulsed arm gives a disagreement probability $`(1-\mathrm{Re}\, A)/2`$. We test this **interference protocol**, with its comparison arm available. For equal phases it gives the [R416](../Draft-R416/Clock.md) single-frequency curve. General binary devices need not have these amplitudes. The [programmed competitor](Schedule.md) illustrates that distinction.

Assume a finite signal device of complex dimension $N$, orthogonal projection $Q$ and fixed unitary $U$. The tick is
$$
 V(z)=U(I-Q+zQ),\qquad Y_t(z)=V(z_t)\cdots V(z_1).
$$
The launch is supported on a specified nonzero projection $E$ of rank $m$. For **every** unit vector $x$ there require
$$
 \langle U^d x,Y_d(z)x\rangle=A(z). \tag{1}
$$
The inner product is linear on the right. The measured real part everywhere suffices for this identity under the tick model. In the polynomial on the left all powers are nonnegative. Fourier coefficients of the real part fix every nonconstant coefficient of that analytic polynomial. The value at all phases one fixes the remaining constant. With complex returns it suffices to check (1) at all sign patterns by multilinearity. A single mixed launch tested only on average is weaker than the stated all-vector requirement.

An exact finish flag is a fixed projection vanishing on all earlier outputs, including launch, and acting as identity on every terminal output. We count the device, including the finish subspace. The phase signals, creation of the launch, interference readout, and supply of a repeated tick are explicit resources outside this count. No Euclidean spatial coordinates, smooth background or continuum time are needed.

## 2. The exact answer

Let $`S=\{j:p_j>0\}`$. At time $t$ there are

```math
 r_t=|\{\min(j,t):j\in S\}|
```

different possible prefix lengths. The minimum dimension under (1) and exact finish is

```math
 \boxed{N_{\min}=m D(p),\qquad D(p)=\sum_{t=0}^d r_t
       =d+1+\sum_{j\in S\setminus\{\max S\}}(d-j).} \tag{2}
```

This holds even if the controller is allowed any internal quantum program of the specified tick form. There is also a construction attaining the bound with the correct overlap between **any two** pulse trains. If every lag is present the cost per launch direction is $(d+1)(d+2)/2$. If a single lag is certain, $d+1$ directions are enough. The horizon is always the promised finish tick $d$.

**At a single time.** Set $Q_i=U^{-(i-1)}QU^{i-1}$ for $1\le i\le d$, $Q_0=I$ and $T_i=\Pr(J\ge i)$. Removing the unpulsed motion from (1) leaves the ordered product of $I+(z_i-1)Q_i$. Compare linear and quadratic coefficients in the independent variables $z_i-1$. Polarization on the launch space gives

```math
 E Q_i E=T_iE,\qquad E Q_b Q_a E=T_bE\quad(1\le a<b\le d).
```

The other order follows by taking adjoints. Use the isometric inclusion $L:\mathbb C^m\to E\mathbb C^N$. With $F_i=Q_iL$,
$$
 F_i^\dagger F_j=T_{\max(i,j)} I_m .
$$
At slice $t$, the ranges of $F_i$ for $i\le t$ lie in the pulled-back span of reachable states. In fact a single minus pulse gives $(I-2Q_i)L$ and the unpulsed train gives $L$. Take the differences $F_i-F_{i+1}$ for $`0\le i<t`$ and retain $F_t$. These maps have mutually orthogonal ranges. Their squared Gram matrices are respectively $p_i I_m$ and $T_t I_m$. Exactly $r_t$ survive, each of rank $m$. This also works when a prefix has no remaining tail.

**Between times.** For $`s<t`$, append $d-t$ identical unpulsed ticks to outputs at $s$ and $t$. One must now be unfinished, the other finished. A common unitary preserves inner products, so their original spans were orthogonal. Summing the ranks proves (2). The count identity follows because each supported $j$ below the maximum adds a direction from time $j+1$ onwards. [Slot.lean](Slot.lean) checks the difference identity and the dimension inequality from a family of linear maps with left inverses that separate the slots. [Compiler](Slot-log.txt). The pulse and finish deductions are written arguments.

## 3. An attaining machine with one repeated instruction

It suffices to build a one-dimensional launch and tensor by $I_m$. Use mutually orthogonal time slices $S_t$ with orthonormal basis labelled by the supported $\min(J,t)$. Let $w_{t,j}$ be their probability masses. The target vector on a slice has coordinates $\sqrt{w_{t,j}}Z_j$. At $t=0$ this is a single blank. At $d$ distinct lags occupy distinct directions. This records the coherent alternatives. It does not assume an actual classical time was selected in advance.

From time $t$ to $t+1$ each group has one child except possibly the unresolved group, which may split into two. Where there is a split, borrow one new orthogonal direction from $S_d$. Each borrowed direction is used once in specifying the gate. There are $r_d-1$ such splits, leaving one unused terminal basis direction. The inputs on slice $t$ have no amplitude in any borrowed direction. The enlarged source slice now has dimension $r_{t+1}$.

Choose an orthogonal map $U_t$ from that enlarged slice onto $S_{t+1}$. Each old basis vector goes to the sum of its child vectors with coefficients $\sqrt{w_{t+1,k}/w_{t,j}}$. At a split send the extra direction to the perpendicular unit vector in the same two-dimensional child plane. Set $Q$ on the enlarged source to the pullback by $U_t$ of the projection on child $t+1$ if present, or zero otherwise. Then $V(z)$ multiplies just the advancing child by $z$. All enlarged sources are orthogonal. Combine their maps into $U$ and send the remaining unused terminal input back to the blank with $Q=0$ there. This defines one fixed $U,Q$ on the entire space.

Induction gives the target states. The entire terminal slice signals completion. Two trains $z,w$ give terminal overlap
$$
 \sum_j p_j\overline{Z_j}W_j,\qquad W_j=\prod_{i=1}^j w_i .
$$
Here the lowercase $w_i$ denote phases in the second train. The terminal register can be transferred into fresh storage by an isometry taking each terminal direction to the launch tensor the corresponding archive label. This preserves all overlaps and needs $r_d$ archive directions for this construction. A reversible extension exists by completing orthonormal bases. It requires a fresh receiver and a transfer interaction. The fixed tick alone is not proved to return itself while keeping the answer. See [reset](Reset.md) and the [earlier minimum-clock obstruction](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/relay-2026-12-29/Inside-R342/Return.md).

## 4. Where the observer enters the founding law

Use the [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) on a nonzero return table $W$. It supplies a finite matrix representation with $W(1)=N$ and ordinary unnormalized trace. Require that the specified pulse projections and tick are available as represented paths or matrices. The law gives no automatic access to those operations. The normalized whole-table state is $I/N$. Conditioning it on a launch event $e$ of rank $m$ would select that event with probability $m/N$.

If **all vectors** in that event support the experiment, (2) forces
$$
 \frac{W(e)}{W(1)}\le\frac1{D(p)} . \tag{3}
$$
This is sharp for the full matrix realization above with an exact finish. It is a statement about a declared reference ensemble. It is not the probability that a naturally occurring observer exists. A prepared launch, a low-entropy initial state and a slice selected by an internal reading are separate physical proposals.

A stronger obstruction holds **even without asking for a finish** if the comparison in (1) is only the normalized trace on the whole device. Allow initially arbitrary pulse projections $Q_i$ in the frame where the unpulsed motion is removed. The single-pulse and adjacent two-pulse coefficients require

```math
 \mathrm{Tr}\, Q_i=NT_i,\qquad
 \mathrm{Tr}(Q_{i+1}Q_i)=\mathrm{Tr}\, Q_{i+1}.
```

These traces can be obtained even with just real returns from single minus pulses and adjacent pairs since the trace of a product of two projections is real. The squared Hilbert–Schmidt norm of $(I-Q_i)Q_{i+1}$ is exactly the difference of the two traces on the right and left of the second equation. Thus $Q_{i+1}$ is a subprojection of $Q_i$. The family commutes. The differences, including the endpoints $Q_0=I,Q_{d+1}=0$, form an orthogonal partition, of ranks $Np_j$. Conversely every such partition implements all the desired returns. In this ensemble **the two-pulse tests force a classical distribution of stopping subspaces**, even though no commutation was postulated.

In a single repeated tick all $Q_i$ for $1\le i\le d$ are conjugates, hence have equal ranks. Nested projections of equal rank coincide. The only possible launch-averaged timing law is supported on $0,d$, with integer ranks for both. An intermediate stop needs a nonuniform launch, another clock, a different control law or weaker measurement requirements. [Nest.lean](Nest.lean) derives the trace test, integer weight and equal-rank collapse directly using the One Law representation. [Compiler](Nest-log.txt). The interpretation uses the stated pulse comparisons.

If an external controller can choose different $Q_i$, the smallest tracial dimension is the least common denominator of all $p_j$ when these are rational, and there is no finite exact model for irrational masses. For the [parity test](../Draft-R416/Jitter.md) the even schedule has minimum $2^{d-1}$ from its mass at zero. The odd schedule has minimum $2^{d-1-v_2(d)}$ where $v_2(d)$ is the exponent of two dividing $d$. For odd $j$, $j\binom dj=d\binom{d-1}{j-1}$ gives the required divisibility, and $j=1$ attains it.

| 32-tick schedule | Prepared pure launch, one repeated tick with finish | Whole trace, individually programmed projections, no finish | Whole trace, one repeated tick |
|---|---:|---:|---|
| Even | 305 | 2,147,483,648 | Impossible |
| Odd | 288 | 67,108,864 | Impossible |

These columns change the preparation and allowed control. They are not a speedup comparison. Neither the pure state nor the external controller is free. [Finite accuracy](Precision.md) gives much smaller numbers for some relaxed requirements.

## 5. A distinction one arm cannot settle

The single-reference return (1) does not generally determine the overlap of two pulsed arms on a prepared launch. In dimension three let $x=(1,1,1)/\sqrt3$, $Q_1=\mathrm{diag}(0,1,1)$, $Q_2=\mathrm{diag}(0,0,1)$. A second program replaces $Q_2$ by $Q_2+vv^\dagger$, $v=(1,-1,0)/\sqrt2$. Both give $(1+z_1+z_1z_2)/3$ for every pair since $v$ is orthogonal to $x$. Comparing the trains $(-1,1)$ and $(-1,-1)$ against each other gives $1/3$ in the first and $-1$ in the second. These are programmed projections. They can be embedded in separate time slices using a shift and an added clock. [Calculation](controller.txt).

The stronger two-train kernel fixes the entire family of reachable terminal vectors up to an isometry by equality of Gram matrices. It still does not identify a unique microscopic implementation. R416 constrains the spectrum of a *specified* physical sampling process. This study asks which additional comparisons can distinguish that process from a numerical imitation.
