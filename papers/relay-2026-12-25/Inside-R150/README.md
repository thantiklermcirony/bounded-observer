# Can two moving laboratories share a third signal speed?

**Daniel John Murray · Bounded Observer R150 · 25 December 2026 · Research draft**

[Try the pulse sequence](index.html) · [Strongest test](Machine.md) · [Two common launches](Common.md) · [Four-cell comparison](Grid.md) · [Finite errors and events](Event.md) · [Lean](Coincidence.lean) · [Scope and reproduction](Checks.md)

A laboratory sends a pair of fast pulses and a pair of slower ones to a receding target. Each reply returns on the same left-going channel. Can the order in which they arrive reveal a preferred state of motion? In the model below, yes. The key is to send some replies back out again.

**Conditional finding [D].** Three identified straight signal families, two going one way and one going the other, give a dimensionless comparison that distinguishes moving laboratories. If the laboratories have distinct velocities, they cannot give the same value to that comparison under the shared event and timing assumptions below. The strongest finite version only compares which event happens first. A packet that starts later and finishes earlier took less time, however the local clock is numbered. This gives a way to challenge the universality of an extra signal family without measuring momentum or deciding how much recoil went into the supports.

This statement concerns straight families common to the two descriptions. Many waves in matter have a preferred medium. Different speeds of such waves present no paradox. The question is what could qualify as a universal standard.

**Start here.** The [strict order test and reversible example](Machine.md) require no matched launch intervals, simultaneous pulses or prior sign of relative motion. The [nine Lean statements](Common.lean) include the contradiction for the four and five versus three test. Sections 3 and 4 below retain an earlier test to show why matching the launch delays mattered there and how it can fail.

## 1. One clock reads two stretches

In one affine chart let the sender be at $x=ut$ and the target at $x=D+vt$. Use signed velocities

```math
L<u<v<C<R.
```

Both outward speeds $C,R$ can catch the target. The return speed is $L$. Require the target ahead, every reception after the corresponding launch, and constant velocities throughout the comparison. A relay can wait a fixed time depending on the route. The neighbourhood of each launch and return must be small enough to resolve the times and identify the routes. No spatial norm or distant synchronization is needed for reading the local clock. The physical model still assumes collinear motion, time order and repeatable propagation.

An outward signal of speed $j$ sent at $t$ reaches the target at $t_1=(D+(j-u)t)/(j-v)$. If the target waits $\tau_j$ while moving and then replies, the return time is

$$
t_2=\frac{D+(v-L)(t_1+\tau_j)}{u-L}.
$$

Thus the fast and intermediate routes act as affine maps $F(t)=At+b$ and $G(t)=Bt+d$ with

$$
A=\frac{(v-L)(R-u)}{(u-L)(R-v)},\qquad
B=\frac{(v-L)(C-u)}{(u-L)(C-v)} .
$$

A fixed turnaround at the sender also changes only the intercept. In a receding configuration $`1<A<B`$. Launch two pulses on each route. Divide each return spacing by its own launch spacing using the same local clock with constant positive rate on that window. Offset, common rate, starting distance and constant waits drop out.

For a body at velocity $w$ define

$$
\kappa(w)=\frac{(R-w)(C-L)}{(R-C)(w-L)},\qquad
r(w)=\frac{\kappa(w)}{\kappa(w)-1}.
$$

For $`L<w<C`$ both are above one. The first decreases strictly with $w$ and the second increases. Direct substitution gives

$$
A\kappa(v)=\kappa(u),\qquad B(\kappa(v)-1)=\kappa(u)-1.
$$

Hence

$$
\kappa(v)=\frac{B-1}{B-A},\qquad
\kappa(u)=A\frac{B-1}{B-A}.
$$

These are two distinct numbers recovered by one laboratory. At mutual rest $A=B=1$ and this experiment cannot infer either index separately. Errors are amplified when $B-A$ is small. If the two equations have absolute residuals at most $x,y$, the error in $(B-A)\kappa(v)=B-1$ is at most $x+y$. Allow uncertainty in the stretches as well. [Lean identities](Coincidence.lean)

**Connection to previous geometry.** Under the endpoint assumptions of [R103](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/observation-2026-12-24/Inside-R103/Cone/README.md) the distance of the two velocities in the Hilbert metric on $(L,R)$ is $\tfrac12\log A$ for this order. Thus the endpoint echoes alone compare relative motion. An extra stable direction would give two individual indices. Their ratio is the exponential of twice that distance. A moving mirror's two Doppler factors are familiar in [reflection calculations](https://arxiv.org/abs/physics/0508134). No priority claim is made.

## 2. How a body measures its own index

Put two targets at different separations, both moving with the body at $w$. Each has the same fixed processing delay for a given route. Take differences between far and near durations on each route. In the common chart the difference for speed $j$ is proportional to

$$
\frac{1}{j-w}+\frac{1}{w-L}.
$$

The common multiplier is the separation difference times the local clock rate. Dividing the intermediate result by the fast result gives $r(w)$. This connects the earlier two recovered values to **separate local tests**. If the only premise is separate straight charts, agreement on which events the pulses connect is indispensable. The next argument works within each chart and compares an order observable across charts.

A clock without an agreed numerical scale can still decide whether $r(w)$ is greater or less than $m/n$. Race two sequences started together, using positive integer counts.

| First sequence | Second sequence |
|---|---|
| $n$ intermediate far trips, then $m$ fast near trips | $n$ intermediate near trips, then $m$ fast far trips |

The difference of completion times is $n$ times the intermediate duration difference minus $m$ times the fast duration difference. Both sequences use identical counts of each type. Matched, distance-independent waits cancel. The first finishes earlier precisely when $`r(w)<m/n`$. This needs stable stationary routes and noninterfering launches. Coincident completions require a resolution bound.

## 3. An order comparison that survives clock relabelling

In the sender chart put $r_S=r(u)$. In the target chart put $r_T=r(v)$ using that chart's own three signal speeds and its target at rest. In each chart use its own values of $A,B$. We do **not** assume these numbers agree across charts. Algebra in the two charts separately gives

$$
B_S=\frac{A_S}{1-(r_S-1)(A_S-1)},\qquad
B_T=1+r_T(A_T-1).
$$

Here the first formula follows by eliminating the target index when the sender index is fixed. The second follows by eliminating the sender index when the target index is fixed. At positive recession the first denominator is positive. For $A_S,A_T>1$,

```math
B_S>A_S^{r_S},\qquad B_T<A_T^{r_T}.
```

Indeed $A_S^{1-r_S}$ lies strictly above its tangent at one, and so does $A_T^{r_T}$. The two descriptions can agree on the ordering of many events while these slopes are numerically different.

**The finite witness.** Use a single delay operation $H$ on the sender, which produces a constant positive increment along that worldline in each chart. The increment need not be the same number in the two charts. A candidate is an echo from a small comoving reflector, with a reproducible offset, provided the apparatus follows parallel worldlines in both descriptions. Simply waiting for the same number on an arbitrarily drifting display does not establish this premise.

1. Launch the intermediate pair at $q_0$ and $q_1=H(q_0)$. Send a fast pair at the same two events for a check. Launch a second fast pair at $p_0$ and $p_1=H(p_0)$. Require the following **strict local order**.

```math
F(q_0)<p_0<p_1<F(q_1).
```

This establishes $A>1$ in each chart. For this formula use a common fast route including its fixed turnaround convention.

2. Let the intermediate pair complete $n$ trips each, and the second fast pair $m$ trips each, feeding a return into the next outgoing signal on its route. Look for

```math
G^n(q_0)<F^m(p_0)<F^m(p_1)<G^n(q_1).
```

The returned fast interval lies strictly inside the other. The original two spacings are equal within each chart by the delay premise. So $B^n>A^m$ in **each** description. In the target chart this forces $r_T>m/n$. If the sender's stationary race has already established $r_S\le m/n$, equality of the rest indices fails. Increasing changes of the timestamps preserve all the strict comparisons. A common additive calibration of the two laboratories' clocks was never needed.

**Availability matters.** The inequality of stretches permits strict nesting if the input pairs can be translated to align the centres of the returned intervals. Choosing a rational strictly between $r_S$ and $\log B_S/\log A_S$ allows the final intervals to nest in the sender chart with that coverage when the recession check uses its own pair. To reuse a pair both constraints must hold at once. The recession check can use an independent launch pair and a fresh application of the same delay at another time. Both nestings must actually be observed or guaranteed. A finite horizon, a missing relay, or a delay that depends on pulse history can prevent the test. There is no uniform upper bound here on the required numbers of trips for arbitrarily small drift.

## 4. A schedule and a failed control

Use units with $L=-4/3,C=2/3,R=4/3,u=0,v=4/9,D=4$, and immediate replies. This is a ray example inspired by the slopes in [R147](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R147/README.md). It adds a reverse fast reference and ideal relays. It does not assert that the R147 Hamiltonian supplies them.

Then $F(t)=2t+9$ and $G(t)=4t+27$. The inferred indices are 3 and $3/2$. The stationary duration ratios are $3/2$ and 3, respectively. A delay of one unit gives the following schedule.

| Local marks | First | Second |
|---|---:|---:|
| First launch pair | 0 | 1 |
| First fast returns | 9 | 11 |
| Second launch pair | 9.5 | 10.5 |
| Three fast trips from the second pair | 139 | 147 |
| Two intermediate trips from the first pair | 135 | 151 |
| Five fast trips from the second pair | 583 | 615 |
| Three intermediate trips from the first pair | 567 | 631 |

For three against two, equality at $3/2$ is excluded by the [polynomial calculation](Coincidence.lean). For five against three, the sender's stationary race is strictly below $5/3$ and the target index in duration units must be strictly above $5/3$. No ties need to be resolved. In the latter comparison the two final nesting margins are each 16 time units. The earlier check of recession has only half a unit of margin on each side. A bound below a quarter unit on **each** of its timestamps suffices to preserve those two order comparisons in these coordinates. Under clock distortion one needs a bound on ordering in the actual display. Such bounds do not certify that the delay physics was stable.

**Unequal launch gaps can fake the result.** Suppose the fast and intermediate stretches are 2 and $5/2$ with a target duration ratio of $3/2$. Making the second launch gap a quarter of the first allows both nestings at three against two with appropriate fixed offsets. A separate [control](check.py) reproduces all four single-trip timestamps of the moving example with a stationary target that varies its waits. A filter that discarded a pulse overtaken before its reply could also bias the test. The code keeps an invalid-order example. [Order replay](order.py)

If the two launch intervals have ratio $\theta$ (fast over intermediate) then the second nesting implies $B_T^n>\theta A_T^m$. For $\theta\ge1$ the original inference still holds. For $\theta<1$ and a verified lower bound $A_T\ge A_0>1$ one only gets

$$
r_T>\frac mn+\frac{\log\theta}{n\log A_0}.
$$

For a lower bound on $\theta$ below one, substitute that lower bound. Treat recession as a separate check if equal delay is uncertain.

## 5. Where this joins the larger programme

**Alternative when repeated returns are unavailable.** The [event calculation](Event.md) uses two charts and identifies the same emissions and receptions by local coincidences. On a sufficiently covered region the two endpoint directions force separate increasing scale changes. A common intermediate family forces those two scales to be affine with the same coefficient in normalized coordinates. The appendix bounds the error with finitely many samples. The [grid proof](Grid.md) gives a sharp design with $n+m-\gcd(n,m)$ interior comparisons for a specified rectangle. On a two-by-three layout four comparisons force at least one slope ratio to be off by 100% in the example. This is an error in a ratio of coordinate increments. Endpoint comparisons are additional.

**Conditional conclusion.** If moving laboratories must agree on the local dimensionless duration ratios for all such available signal families, the assumptions exclude a third distinct shared straight direction wherever these tests can be performed. Two extremal directions can remain. For a finite complete list, an order-preserving correspondence fixes the rank of each direction. Use that argument only when the endpoint and interior families are all operationally identified. Neither proof requires a decay prohibition or a limit on the momentum the apparatus can hide. Both require repeatable motion, shared events and genuine comparison signals. Agreement on a common list is a physical hypothesis, not a theorem about finite memory.

In the separate [first-order matrix model of R146](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R146/README.md), the remaining step would be to identify **every relevant characteristic ray** with one of these usable families. With the stated completeness, balanced sign and spectral conditions on the required lines, two slopes give a common quadratic square by that argument. A group velocity projected onto an axis need not come from a collinear ray. A finite list in a laboratory need not exhaust a field's spectrum. A massive dispersive pulse need not follow a straight family in other laboratories. No observation here establishes those premises for the universe.

The [reversible lattice example](Machine.md) implements delays and return triggers by local propagation. For the specified integer starting positions, eight subdivisions suffice for exact point contact. The [resolution test](Machine.md) also separates contact from a useful order. The remaining task is to obtain reliable relays and material supports from the same interacting dynamics as the signals, including the effect of a finite detection region. A reading made at a time programmed from the speed under test cannot independently certify that speed. No laboratory result is claimed here.
