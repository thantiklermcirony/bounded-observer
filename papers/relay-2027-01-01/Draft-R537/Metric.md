# When the longer route wins

**Bounded Observer R537 · Conditional result for internal timing**  
[Exact checks and reversible model](metric.py) · [Transcript](metric.txt)

At one station launch two distinguishable packets together. Let $A$ and $B$ be repeatable journeys back to that station. Read words in travel order. One packet takes $AAB$, the other $BAAA$. **Suppose $BAAA$ arrives first.** The receiver need only remember which packet won.

If the two journeys have fixed positive durations in *any* common time, the second packet takes exactly one extra $A$. No increasing relabelling of the receiver's clock can reverse the order. Even $AB$ and $BA$ arriving apart would be enough. The extra journey gives a quantitative test.

The R536 echo construction left a common change of signal and clock scales unresolved. Here the second process can be another route in the same world. We can detect **relative** change without trusting either rate. Identifying which process changed requires additional physics.

## 1. What the winning margin means

Assume two families of return paths. On each, the rate of progress depends on the current epoch and the family, with immediate reflection and relaunch. A route of size $s$ in family $A$ launched at $t$ ends at $T$ satisfying

$$
\int_t^T\frac{du}{a(u)}=s.
$$

Use $b$ for $B$. The functions are continuous and positive and the passages considered must finish. Size is an additive route parameter. No spatial metric or synchronization between stations is needed. Repeating a journey adds its size. Under any common smooth clock change $y=f(t)$ with $f'>0$, both $a$ and $b$ acquire the same factor $f'$. Thus $b/a$ at an event survives this change.

Use the $A$ route itself to define $x=\int^t du/a(u)$. An $A$ traversal adds $\alpha>0$. Write $r(x)=b(t)/a(t)$. A $B$ traversal of size $\beta$ ends at $G(x)$ where

$$
\int_x^{G(x)}\frac{dz}{r(z)}=\beta,
\qquad
G'(x)=\frac{r(G(x))}{r(x)}.
$$

The derivative follows by differentiating the integral with fixed right side. No derivative of the receiver's displayed time enters the test.

**Race bound.** If $BA^n$ beats $A^mB$ from the same start, for positive integers $m,n$, some $B$ launch between $x$ and $x+m\alpha$ satisfies

$$
\frac{r(G(\xi))}{r(\xi)}
=\frac{G(x+m\alpha)-G(x)}{m\alpha}
>\frac{n}{m}.
$$

The arrival order gives the inequality and the mean value theorem gives $\xi$. If $BA^{n+1}$ loses to $A^mB$, the same ratio is below $(n+1)/m$. The launch at $\xi$ need not have occurred. The result constrains the propagation law between the two tested launches. In particular the opening race forces a gain of more than $`50\%`$ in $b/a$ across some $B$ passage. A rise in $b$, a fall in $a$, or changes in both could produce it. There is no conclusion about a common scale.

**What can escape?** Every common factor $a_i(t)=c_i h(t)$ on an arbitrary network disappears on using $x=\int^t du/h(u)$. Every path then has fixed additive duration. This includes a homogeneous growing interval between successive transfers as in R536. Adding more clocks that track that same factor cannot resolve it.

There is a converse in the two-family model on a connected time interval. If at every start all sufficiently small $AB$ and $BA$ races tie, then $G_\beta(x+\alpha)=G_\beta(x)+\alpha$. Differentiate in $\beta$ at zero. The flow equation gives $r(x+\alpha)=r(x)$ for every sufficiently small positive $\alpha$. This forces constant $r$. Otherwise the interval of constancy from some start would have a right endpoint in the interior, where continuity and the same identity would extend it. Conversely constant $r$ makes every race tie. Fixed test sizes can miss variation even at every epoch. For $1/r(x)=1+\tfrac12\cos(2\pi x)$, a unit $B$ trip always adds exactly one.

**A geometric interpretation with extra assumptions.** Consider comoving mirrors and light in a spacetime with

$$
ds^2=-dt^2+a(t)^2 h_A+b(t)^2 h_B,
$$

where $h_A,h_B$ are fixed metrics on separate spatial factors. They can be curved. Take light speed one and use rays along a geodesic of just one factor, reflected back without delay. The other factor stays fixed and the null condition gives the assumed integral with size twice the fixed one-way path length in that factor. Here $t$ is proper time of the comoving observers. With differentiable scale factors, the race implies that somewhere there is a $B$ flight from $t_1$ to $t_2$ with

$$
\int_{t_1}^{t_2}\left(\frac{\dot b}{b}-\frac{\dot a}{a}\right)dt
>\log(n/m).
$$

This bounds a difference of directional expansion rates integrated over a flight. The common expansion cancels. It cannot establish overall growth, the spacetime model, or its field equations. Changing refractive properties, moving mirrors or relay waits can also change the race. Even a static graph with varying transport can do so.

## 2. What a partly trusted reference buys

Replace the $A$ family by triggered operations, each taking between $\tau$ and $D\tau$ in a specified physical time $t$. The scale $\tau>0$ is unknown, $D\ge1$ is supplied. No independence of their errors is required. Keep the integral model for $B$ in this time and write its arrival function as $F$. If the first $m$ operations finish at $t'$ and $BA^n$ wins, then

$$
t'-t\le mD\tau,\qquad F(t')-F(t)>n\tau.
$$

Consequently some intervening launch $u$ satisfies

$$
\frac{b(F(u))}{b(u)}>\frac{n}{mD}.
$$

This conclusion is about $B$ alone. For the opening race a bound $D\le 3/2$ forces an increase. If the reference can vary by more, a constant $B$ suffices for that order.

**Sharpness.** Let the early $A$ operations each take $D\tau$ and the late ones $\tau$. Put $t=0$, choose $S>mD\tau$ and make $b=1$ up to $mD\tau$, $b=q>0$ from $S$ on, with a continuous positive interpolation. Choose the fixed $B$ size $\int_0^S du/b(u)$. Then $F(v)=S+qv$ on the whole early launch interval. The observed win occurs exactly for $q>n/(mD)$. The factor can approach the bound arbitrarily closely. Setting $D=1$ with constant $a$ also proves sharpness of the relative bound in Section 1.

The reference must start on demand or have its edge phases accounted for. For a free-running clock with the same bounds on successive tick gaps, count $m$ ticks in $(t,t']$ and $n\ge1$ in $(F(t),F(t')]$. The first interval lasts less than $(m+1)D\tau$ and the second more than $(n-1)\tau$. The guaranteed lower bound becomes $(n-1)/((m+1)D)$. The stability bound is an input. Comparing two devices subject to an unknown common drift cannot certify it.

## 3. Exactly which finite archives exclude static delays?

Discard the two-family flow assumptions. Keep labelled events, local orders and the recorded passages between events. Identify actual coincidences, including the shared start of a race. A repeated directed link label means the same operation under the hypothesis being tested. Opposite directions may have different labels. A passage may specify an entire route with immediate handoffs, or be split at observed intermediate events. Repeated waits of fixed duration can have their own labels. A free wait only imposes order. Shared clocks, link reciprocity, a simultaneous distant slice and a space dimension are unnecessary.

The static hypothesis allows one arbitrary strictly increasing clock function per station and a fixed positive cost $c_\ell$ per label. Write $T_i$ for unknown event times. Assemble rows acting on $z=(T,c)$.

| Record or assumption | Required row |
|---|---|
| Passage $i\to j$ with label counts $k_\ell$ | $T_j-T_i-\sum_\ell k_\ell c_\ell=0$ |
| Event $i$ strictly precedes $j$ at one station | $T_j-T_i>0$ |
| A used label $\ell$ | $c_\ell>0$ |

Call the equality rows $E$ and the positive rows $P$. **Exactly one of the following exists.**

1. An integer assignment $Ez=0,\ Pz>0$ realizing the archive up to the allowed clock changes.
2. Integer weights $u,v$ with $v\ge0,\ v\ne0$ and $u^TE+v^TP=0$.

Any static explanation supplies real times and costs. Conversely, after fitting them, interpolate each station's ordered readings by a strictly increasing piecewise linear clock. For exact readings use all their local orders, merging equal readings of an ideal clock. For order-only data unrecorded comparisons may be completed according to the fitted times. Positive costs allow all unobserved intermediate passage times to be inserted. This assumes packets do not obstruct one another. No unrecorded capacity limit or shortest-path condition is being tested.

The alternative is [Gordan's theorem](https://zenodo.org/records/1771928) applied to $P$ restricted to the null space of $E$. To see it directly, choose rational coordinates on this space. If zero lies outside the convex hull of the restricted rows, its nearest hull point has strictly positive dot product with every row. A nearby rational vector still works. Otherwise choose a smallest convex combination giving zero. Its rows are affinely independent, so its weights are rational by linear elimination. Their combination of the original rows belongs to the row space of $E$, with rational coefficients. Clear denominators in either case. The certificate would make a strictly positive sum vanish, so the two outcomes exclude one another. At most $1+\dim\ker E$ positive rows are needed in such a certificate. If there are no positive rows the zero assignment suffices.

For the opening race, subtract the $AAB$ equation from the $BAAA$ equation. Add the observed positive gap $T_{AAB}-T_{BAAA}$ and positive cost $c_A$. Everything cancels. In a larger example three launches at different epochs with arrival orders $`X<Y`$, $`Y<Z`$, $`Z<X`$ also exclude fixed delays. Each launch on its own admits them. The [script](metric.py) checks all 64 possible outcomes of six pairwise races on four routes. Exactly the 24 total rankings pass. It checks either the solution or the cancelling weights against the original rows.

**Finite resolution.** Suppose local readings are only known to belong to nonempty open intervals $(L_i,U_i)$ and unresolved events may coincide. Include the strict order $`i<j`$ whenever $U_i\le L_j$ at the same station. This is exact for these intervals. Given fitted times, group a station's events by equal time in increasing order. Assign each group the largest lower endpoint seen through that group plus its positive group number times $\epsilon$. Every such lower endpoint lies strictly below every upper endpoint in the current group by the imposed orders. Finitely many gaps permit one sufficiently small $\epsilon>0$. This constructs strictly increasing readings inside all intervals. True shared events must first have their intervals intersected. Empty intersections already reject the record. Unresolved arrival bins cannot by themselves certify a tie.

**Many reference checks.** An exact triggered tick is just another repeated label. To allow the drift in Section 2, replace each such tick equation by $\tau\le T_j-T_i\le D\tau$ with one shared unknown $\tau>0$. Leave the other rows unchanged. This is again exact, since any fitted tick durations obey the stated bound and no further tick law is assumed. Scale all variables together so every strict row, including $\tau$, is at least one. The weak inequalities survive scaling. Ordinary linear feasibility now tests any proposed $D$, and acceptance persists at larger $D$. For just the opening race with fixed $B$ the accepted range is open at $3/2$. The infimum alone need not be an admissible drift.

## 4. A finite reader that keeps the winner

The [simulation](metric.py) is a permutation. It gives a specific physical alternative to static delays without requiring any spatial embedding. Two noninteracting lanes use the same transport rules. One marker travels round each lane, initially at the first cell.

| Lane | Cells in cyclic order |
|---|---|
| $p$ for $AAB$ | Four $A$ cells, twelve $B$ cells, detector |
| $q$ for $BAAA$ | Twelve $B$ cells, six $A$ cells, detector |

An $A$ journey uses two cells. An internal phase cycles through $0,\ldots,15$. At phases zero through five rotate the twelve $B$ positions within each lane one extra place before the ordinary rotation of the whole lane by one. Advance the phase once per ordinary rotation. On the prepared flight the fast $B$ moves start at even offsets and the extra rotation never skips the exit. This is a finite realization of the indicated flights. The auxiliary rotations on other configurations specify a reversible extension.

After each ordinary rotation the two detector occupancies specify no arrival, $p$, $q$ or both. In a four-state memory, transpose blank with the indicated result, doing nothing on no arrival. Start blank. At step 12 lane $q$ arrives and marks the memory. At step 14 lane $p$ arrives and its transposition leaves the earlier $q$ intact. Neither the phase nor numerical arrival times are read by the comparator.

The complete state count is $`16\cdot17\cdot19\cdot4=20\,672`$. Undo the memory action using current occupancies, recover the preceding phase, and reverse the rotations. Both inverse identities were checked on every state. The prepared state first returns at step 3,264. The first winner need not survive later passages. This construction pays for the controller, the two marker positions and a prepared memory. It supplies the routing, the initial coincidence and the coupling to the detectors. It gives no independent assurance against a corrupted comparator or a hidden change in route identity.

## Scope and antecedents

The static test concerns additive transport with arbitrary monotone station clocks. Rejection says that these assumptions together fail. The flow model adds a quantitative inference about two processes. The geometric interpretation adds a further set of assumptions. None follows from finite reversibility alone.

Local event order is central in [Lamport's work on distributed clocks](https://lamport.azurewebsites.net/pubs/time-clocks.pdf). Noncommuting variable delays are established tools in [Tinto, Estabrook and Armstrong's time-delay interferometry](https://arxiv.org/abs/gr-qc/0310017). For the cosmological background compare [Fleury, Pitrou and Uzan on anisotropic light propagation](https://arxiv.org/abs/1410.8473). The arguments above apply these ideas to a finite reader with a specified reference. No priority or observational claim is intended.
