# Can one clock serve every carrier?

**The Bounded Observer · R169 · Stationary travel times from local event order**

[Overview](README.md) · [Checks](Checks.md) · [Exact examples](clocks.py) · [Output](clocks.txt)

Two signals each make two trips in precisely one reference period. Every mixed sequence, repeated for long enough, also costs half a period per trip on average. **Yet one signal followed by the other can return a third of a displayed period earlier than the reverse order.** No adjustment of any clock can turn all of these trips into constant delays.

This example motivates three distinct questions.

1. Can a single assignment of times make each kind of journey take a constant duration?
2. Once that is possible, do different carriers take equal times in each direction?
3. Can a finite record settle either question?

The first has a criterion using only forward sequences of returns. The second has a test without distant synchronization. The third depends on what distortion an admissible clock can have. A final example admits a perfect fit on **every finite record**, while no global time assignment works.

R103 derived a triangle test for clock rates. R150 compared ordered arrivals in models with straight trajectories. R168 showed how difficult it can be to turn an arriving signal into a record. Here we assume that events can actually be recorded and ask which numerical time coordinates those events admit. These are conditional statements about a model of timing. A failure of stationarity is quite possible in a changing physical environment.

## 1. What the observers can do

Take a finite strongly connected directed graph of stations, allowing several kinds of link between the same pair. At each station the launch and return events belong to one ordered line, with some continuous strictly increasing display onto the real line. The display can drift arbitrarily. It need never be compared numerically with any other display.

Each directed link $e:u\to v$ has a repeatable increasing homeomorphism $f_e$ from launch marks at $u$ to arrival marks at $v$. In other words, no overtaking, gaps in the available launch times, or missing arrivals occur in the ideal model. A path acts by composition. Relays must be repeatable with the same state at matching interfaces. If the response depends on an incoming mode, label that port separately and include the conversion as an edge. Claiming a common physical clock for several ports requires tying them to the same local event line or calibrating the comparison between them.

Assume each nonempty directed closed path returns strictly later than it left at every launch mark. All maps and tests refer to the same apparatus. Costs of relaying, preparation and reading have to be included or independently accounted for. Real instruments with finite windows and noise do not automatically meet the ideal assumptions.

A **stationary time assignment** consists of increasing homeomorphisms $t_v$ and constants $\ell_e>0$ such that

$$
t_v(f_e(s))=t_u(s)+\ell_e .
\tag{1}
$$

This definition permits a different duration for every direction and carrier. It has no spatial metric or synchronized offsets built in.

### A finite list of probes from one home

Choose a home station $o$, and for each station $v$ a route $P_v$ from home to $v$ and $Q_v$ back. Use empty routes for $v=o$. Write the same letters for the maps they induce, with the rightmost map acting first. The home probes are

$$
C_v=Q_vP_v,\qquad E_e=Q_v f_e P_u.
$$

Include one chosen nonempty reference echo $H$. Suppose we can make each probe and any concatenation of probes. Their number before concatenation is finite.

If (1) holds then every home probe acts by translation in $t_o$. Conversely, suppose $b$ makes these probe maps translations with shifts $\tau$. The clocks $\tilde t_v=b\circ P_v^{-1}$ give the signed edge durations

$$
d_e=\tau(E_e)-\tau(C_v).
\tag{2}
$$

Indeed $P_v^{-1} f_e P_u=C_v^{-1}E_e$. The inverse functions in this proof are mathematical changes of chart. No pulse is sent into the past.

Every directed cycle has strictly positive sum of the $d_e$ by the strict return assumption. Choose $\epsilon>0$ smaller than the minimum mean sum over simple directed cycles. The weights $d_e-\epsilon$ have no negative cycles. Let $a_v$ be shortest path weights from home. They are finite since cycles can be removed. Then $a_v\le a_u+d_e-\epsilon$, and $t_v=\tilde t_v-a_v$ gives (1) with $\ell_e=d_e+a_u-a_v\ge\epsilon$.

## 2. An exact test using only forward echoes

Label one interval from $s_0$ to $H(s_0)$ continuously and increasingly by $[0,1]$. Extend by integer translates on successive reference intervals. The iterates of $H$ tend to both ends of the line since any finite accumulating endpoint would be fixed. In this auxiliary home chart $H(x)=x+1$. This normalization uses event order and choice of an interpolation within one period.

**Theorem.** An assignment (1) exists exactly when both conditions hold.

* Each home probe commutes with $H$. Doing it before or after the reference echo gives the same final event at each start.
* All finite forward sequences of the home probes, including the empty one, are **uniformly equicontinuous**. For every $\epsilon>0$ there exists $\delta>0$ such that any two launches within $\delta$ have returns within $\epsilon$, with the same $\delta$ for every sequence, regardless of length.

The second condition forbids a shrinking launch interval from growing into a fixed fraction of a reference period. It is qualitative. Changing the interpolation amounts to an increasing homeomorphism commuting with the unit shift. Such a map and its inverse are uniformly continuous by periodicity of their displacement. Hence the criterion survives arbitrary monotone relabellings of the original displays.

This is a network application of classical circle dynamics. For background see [Ghys on groups acting on the circle](https://perso.ens-lyon.fr/ghys/articles/groupsacting.pdf), especially the discussions of compact actions and rotation numbers. The proof below gives the forward-sequence criterion explicitly.

### Proof

If a stationary chart exists, normalize the reference duration to one. Its home chart $b$ then satisfies $b(x+1)=b(x)+1$. All sequences have the form $b^{-1}(b(x)+c)$, proving both conditions.

Conversely write $\mathcal P$ for forward sequences and $\Gamma$ for the group allowing formal inverses. All maps commute with $H$. We first show that every member of $\Gamma$ is a uniform limit of members of $\mathcal P$ up to integer shifts.

Fix a forward map $g$. The positive powers $g^n$, after subtracting the integer part of $g^n(0)$, are equicontinuous and bounded on $[0,1]$. For arbitrarily small $\eta>0$ there are $p>q$ with

$$
\sup_x|g^p(x)-g^q(x)-k|<\eta
$$

for some integer $k$. For example take close members of a uniformly convergent subsequence on the unit interval and use periodicity. Surjectivity of $g^q$ gives the same estimate for $g^{p-q}(x)-x-k$. Substitution of $g^{-1}(x)$ now approximates $g^{-1}$ by $g^{p-q-1}-k$. Integer shifts commute with all maps. Finite compositions preserve the approximations because every fixed map involved is uniformly continuous. Thus $\Gamma$ has the same uniform control of small intervals, including for inverse maps.

A nonidentity member of $\Gamma$ cannot fix a point. If it did, fixed points would repeat every unit, and any component of moved points would have finite fixed endpoints. Iterating a point in that component takes it arbitrarily close to an endpoint. Inverse iterates then separate arbitrarily close points by a fixed amount, contradicting the uniform control. Thus any two distinct members are strictly ordered everywhere by comparing their quotient to the identity. This order is preserved by composition on either side.

For any such increasing lift $g$, define its translation number by

$$
\tau(g)=\lim_{n\to\infty}\frac{g^n(x)-x}{n}.
$$

The displacement of $g^n$ has oscillation at most one, by monotonicity over a unit interval. Its supremum is subadditive in $n$, its infimum superadditive. Dividing by $n$ yields the same limit, independent of $x$. The infimum and supremum also bracket $n\tau(g)$, so

$$
|g^n(x)-x-n\tau(g)|\le1 .
\tag{3}
$$

Compare $fg$ with $gf$. The same order holds at every point and is preserved inside any word. Swapping adjacent letters therefore brackets $(fg)^n$ between $f^n g^n$ and $g^n f^n$, in one order or the other. By (3) the last two displacements differ from $n(\tau(f)+\tau(g))$ by at most two. Divide by $n$ and pass to the limit to obtain additivity.

Now take

$$
b(x)=\sup_{g\in\Gamma}\big(g(x)-\tau(g)\big).
$$

This is finite by (3), continuous by uniform equicontinuity, and strictly increasing. Indeed a fixed gap $y-x>0$ has a positive lower bound on $g(y)-g(x)$ uniform in $g$, by equicontinuity of the inverses. Also $b(x+1)=b(x)+1$, giving surjectivity. Additivity and reindexing the supremum give $b(f(x))=b(x)+\tau(f)$. Equation (2) completes the construction.

**Scope.** The infinitely many sequences in the condition matter. A shortcut if extra estimates are available is to check that the generators commute pairwise and that the powers of each are equicontinuous separately. Sort any word into one power per generator. A fixed finite number of equicontinuous families composed in a fixed order remains equicontinuous. The next example shows the trap in checking powers separately without testing their interaction.

## 3. How distorted must the new clock be?

Keep the chosen interpolation fixed for this section. Write

```math
L=\sup_{\substack{g\in\mathcal P\\x<y}}\frac{g(y)-g(x)}{y-x}.
```

Assuming commutation with $H$, the least possible product $\mathrm{Lip}(b)\mathrm{Lip}(b^{-1})$ of a bi-Lipschitz home calibration is **exactly $L$**. If $L$ is infinite no such bounded-distortion chart exists, though a continuous one may. The constant refers to the normalized home display. It is not invariant under arbitrary replacement of that display.

Every calibration bounds the stretch of each conjugated translation by this product. Conversely if $L$ is finite, the approximation in Section 2 extends the same bound to all of $\Gamma$. For $`x<y`$ define

```math
D(x,y)=\sup_{x=z_0<\cdots<z_m=y}
\sum_{i=1}^m\sup_{g\in\Gamma}\big(g(z_i)-g(z_{i-1})\big).
```

Then $y-x\le D(x,y)\le L(y-x)$. Refining a partition never lowers its sum, so splitting at any intermediate point proves additivity of $D$ along the line. Every $g$ preserves $D$ because it carries partitions bijectively onto partitions and permutes $\Gamma$ by composition. Signed $D$-length from zero defines a calibration in which all maps act by translation. Its slopes between any pair of points lie between 1 and $L$. Normalizing its reference period preserves the distortion product, proving sharpness.

**Finite refutation with a budget.** Suppose the allowed product is at most $K$, where $K\ge1$. A failure of commutation at one launch or a single forward sequence stretching an interval by more than $K$ rejects the proposal. If there is no such chart, at least one of those finite witnesses exists. A stretch test needs calibrated intervals in the chosen normalized display. With certified error bars use a lower bound on the final gap and an upper bound on the initial one. Existence of a witness is not a bound on search time or experimental resolution.

## 4. Two apparently perfect clocks that fail together

Take $H(x)=x+1$, $F(x)=x+1/2$ and $G=b^{-1}Fb$, where on the reference interval

```math
b(x)=
\begin{cases}
x/2 & 0\le x\le1/2,\\
3x/2-1/2 & 1/2\le x\le1,
\end{cases}
\qquad b(x+1)=b(x)+1.
```

Both $F$ and $G$ are strictly forward. Both square to $H$. Each is separately stationary with a bounded calibration. For $G$ alone the optimum distortion is 3, witnessed by its stretch on $[2/3,5/6]$ and attained by $b$.

At phases $1/4$ and $3/4$ both maps advance by $1/2$. Every mixed word of length $n$ therefore has translation number $n/2$ by (3) or directly by iterating from that orbit. Even an exhaustive table of **long-run mean durations** agrees with two identical constant half-period trips. But

$$
F(G(0))=7/6,\qquad G(F(0))=5/6 .
$$

Composition of constant shifts must commute. The disagreement in final event alone refutes the shared chart. With two independent trials a later start and earlier finish of one sequence also gives a strict order witness without coincident launches. Here any sufficiently small positive handicap on the faster ordering works by continuity.

More quantitatively, on $[1/4,1/3]$ the map $G F$ equals $1+1/4+3(x-1/4)$. Start at $1/4$ and $1/4+1/(4\cdot3^n)$. After $n$ pairs their gap is $1/4$, a stretch of $3^n$. The [replay](clocks.txt) checks up to 12 pairs. This failure can be represented as phase-dependent relay delay at one station. It requires no claim about propagation in vacuum.

## 5. Comparing directions without synchronizing the ends

Suppose now that (1) holds, and use one reference trip as time unit. Its scale is a choice. The edge delays are fixed by the records up to station offsets. Indeed for any two stationary calibrations the home charts, normalized against $H$, differ by a relabelling with bounded periodic displacement. Iteration leaves every translation number unchanged. Equation (2) then gives the same signed representative in both cases. More explicitly $d_e$ is $\ell_e$ plus the delay of $P_u$ minus the delay of $P_v$. Offsets cancel on cycles and in differences between parallel edges with the same endpoints.

For one return $W$, let $m$ be the last reference count with

```math
H^m(x)\le W^n(x)<H^{m+1}(x).
```

Applying the stationary chart gives the interval $m/n\le\tau(W)<(m+1)/n$. Events can be compared by their order at home even if the display drifts. This needs independent repeatable transmissions with known starts. An unresolved tie or missed record widens the interval. The proof of this half-open bracket uses stationarity.

### Pure returns can miss a directional disagreement

Suppose outbound and inbound slownesses per unit of a repeatable path are respectively $(4,8)$ for carrier R and $(6,6)$ for B. Pure round trips on either carrier take 12 per path unit. A synchronization change can reassign outward and inward delays for both together. It cannot erase their outward difference of two.

Use two path settings $d=1,2$. Assume propagation times scale with this setting and the total relay delay for a chosen pair of carriers is independent of the setting. Denote the return time by $T_{ij}(d)$ for outbound $i$, inbound $j$. We can isolate the outbound difference with

$$
T_{BB}(2)-T_{BB}(1)-T_{RB}(2)+T_{RB}(1).
$$

The common inbound contribution and the two unknown processing delays cancel. Without the scaling assumption this still compares the changes in outbound times, provided the inbound routes and relay delays meet the same matching conditions.

The [exact test](clocks.py) gives RR and BB delays of 3, RB delay 5 and BR delay 1 in the example's original units. The independent reference period is 12. A clock displays $t^3+2t+7$. Over 25 repetitions each, the last reference counts in the order of the displayed difference are 56, 31, 52, 31. The directional difference in reference periods lies strictly between $2/25$ and $6/25$, excluding zero and enclosing the true value $1/6$. An additional systematic timing uncertainty of at most $\xi$ in each of the four durations would enlarge each side by $4\xi$. This is an exact synthetic example, with no calibration assumed for actual apparatus.

These are travel times of specified preparations and routes. An observer allowed to change carriers en route may find the same fastest journey from either input port. Such an optimized time does not measure the individual propagation rates. If switching is hidden, costs change with setting, or relays retain route history, a discrepancy cannot be attributed uniquely to the moving carrier.

## 6. Why every finite record can fit a wrong global hypothesis

Here the observer retains the order of exact events, the identity of each operation and the fact that matching endpoints are the same event. No upper bound on the allowed distortion of the clock is supplied. The construction uses the interval insertion behind classical examples in circle dynamics. We spell it out to fix what a finite observer can infer.

Let $\alpha=\sqrt2-1$. In a copy of the real line replace each point $p=m+n\alpha$, $m,n\in\mathbb Z$, by a closed interval of width $2^{-|n|}/6$. Use the natural order of the base points and the fractional position $r\in[0,1]$ inside each interval. Every other point is a singleton. The indices $m,n$ are unique. To see concretely that the new line has ordinary real coordinates, give the base half the usual length and add these interval widths as atoms. The coordinate of a point in an interval is the cumulative length up to its left endpoint plus $r$ times its width. Use signed cumulative length from zero with the atom at zero starting at coordinate zero. Each half-open base period of length one contains one atom for each $n$, with total width $1/2$. Thus the filled line has period length one, has no gaps, and extends to both infinities.

Use two increasing bijections, hence homeomorphisms of the new line.

* $H$ adds one to the base point, preserving $r$ when present.
* $F$ adds $\alpha$ to the base point, also preserving $r$.

Both are strictly forward, and they commute. In the length coordinate $H(x)=x+1$. Under $F^k$ the interval over $-k\alpha$ becomes the interval over zero. Their widths are $2^{-k}/6$ and $1/6$. Thus equicontinuity fails. By Section 2 there is no home clock making both durations constant.

**Every finite record nevertheless fits.** Map an observed point over $p$ to $p+\epsilon r$, using $r=0$ on singletons. Choose $\epsilon>0$ smaller than every positive separation between distinct observed base points, possible for any finite record. This strictly preserves all event orders and all operation increments are exactly 1 and $\alpha$. The finite correspondence extends to a strictly increasing home clock by linear interpolation and increasing tails. That clock can depend on the record. The [finite check](clocks.txt) uses exact arithmetic in the displayed quadratic field for 324 events and 576 recorded links. The infinite conclusion follows from the argument above.

Even a strictly increasing global assignment without continuity would fail here. Normalize $H$ to have shift one. Its chart then differs from the length coordinate by a bounded amount, so the shift for $F$ must be $\alpha$ by iteration. Any two ordered points over zero would have a positive assigned separation. All translates of the earlier one by $m+n\alpha>0$ must come after the later point. These shifts can be arbitrarily small by the pigeonhole principle applied to fractional parts of $n\alpha$, a contradiction.

The example uses an ideal infinite hierarchy of resolvable intervals. It establishes an identifiability limit for this class of models. It does not assert that a material device can create the hierarchy. Once a distortion budget is specified, Section 3 explains precisely how such a failure can become a finite test.

## 7. Consequences for a common geometry

The order test can detect an obstruction to one stationary time before assigning spatial lengths or Euclidean angles. Even if a shared clock exists, mixed echoes can expose different transit times hidden by pure round trips. An explanation of universal propagation would have to account for both the stability of physical timing operations and the disappearance of carrier-dependent differences under controlled changes of route and preparation.

A moving or evolving world may require time-dependent delays. Failure of a stationary chart alone does not exclude a common evolving spacetime. This analysis supplies neither the equations for such an evolution nor a physical reason for imposing a bound on clock distortion. The proofs here are written mathematics with exact finite examples, outside the Lean coverage.
