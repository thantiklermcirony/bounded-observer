# A clock and reader that work while an unknown object keeps moving

**Daniel John Murray · Bounded Observer · R390 · 29 December 2026 · Written construction and checks**

[Guide](README.md) · [Lower bound](Price.md) · [Hidden source](Source.md) · [Numerical check](inside.py) · [Log](inside.txt)

Can the three measurements of [R389](../Draft-R389/Four.md) be made by a machine living in the experiment? The operator cannot reach in at chosen times. The clock must keep the appointments, each intervention must depend on what is really there and the result must be readable later. We require the **same reader** to work when the source is replaced without telling the reader which one was installed.

We give a finite construction with one constant total Hamiltonian. Only the bare source term changes on replacement. The accuracy guarantee is uniform over all sources in a stated energy range. It covers arbitrary initial source states, including entanglement with a bystander. The clock may be disturbed by the experiment. It need never be read. A final record can be inspected repeatedly throughout a specified window.

## 1. What can be demanded

Let the source have unknown finite Hamiltonian $H$ of spectral width at most $B$. Tensor it by the identity on fresh memory. Center its spectrum as $`\|H\|\le B/2`$. This only changes a common phase. Give the reader fixed unitary gates $U_1,\ldots,U_m$ and a schedule

```math
0<s_1\le\cdots\le s_m<F<L .
```

The ideal trial evolves under $H$ throughout, applying gate $j$ instantaneously at $s_j$. Calibration of a relative unit for the appointments is an input. They can be dimensionless ratios fixed at manufacture. If the whole generator is rescaled, all physical times rescale inversely.

To measure the sign of a Hermitian involution $A$ take one blank bit and the gate
$$
U=\frac{I+A}{2}\otimes I+\frac{I-A}{2}\otimes X .
$$
Its matrix elements in the recorded bit implement exactly the two sharp projections. Ignoring a sign means retaining its bit unread. Later controlled operations may use earlier bits, provided a history that must stay classical is never coherently erased. The ideal final answer is a fixed projective reading of memory. The source continues to evolve during $[F,L]$, acting trivially on memory.

**Theorem.** With $m,B,s_1,F-s_m,L$ fixed, every accuracy $\epsilon>0$ can be attained by a finite autonomous reader with clock dimension and spectral width both $O(\epsilon^{-1/2})$ as $\epsilon$ tends to zero. The generator is $H+K$ with $K$ independent of the unknown $H$. For any finite list of inspection times in $[F,L]$ the full distribution of answers differs in total variation by at most $\epsilon$ from seeing the ideal final answer at every inspection. The constant is independent of the number and spacing of inspections.

The cost includes a prepared clock packet and memory. The theorem counts a finite-dimensional clock and an energy range. It permits long-range gates in its internal label space. It gives neither permanent storage nor a free preparation or reset. The [matching lower exponent](Price.md) needs a specified calibration test on more than one input and drift.

## 2. A circulating clock

Set $P=4L$, $d=4M$ for a positive integer $M$, $h=P/M$, and $r=\min(s_1,F-s_m)$. Take $h\le r/2$. The grid positions $x_\ell=P\ell/d$ are represented in $[-L,3L)$ modulo $P$. They are labelled internal states. They do not denote places in space. Put
$$
D_M(v)=\frac1M\sum_{k=0}^{M-1}e^{2\pi i k v},
\qquad
c_\ell(t)=Z^{-1/2}D_M((x_\ell-t)/P)^4 .
$$
$Z$ is the squared norm before normalization. The frequencies of the fourth power are $`0,\ldots,4(M-1)<d`$. Discrete Fourier orthogonality makes $Z$ constant, and $Z\ge1$ by the value at position zero at launch. The packet evolves exactly under a generator $C$ with eigenvectors $`d^{-1/2}(e^{2\pi i k\ell/d})_\ell`$ and eigenvalues $2\pi k/P$, $`0\le k<d`$. In particular $`\|C\|<8\pi/h`$.

For any $q\ge h$, let $R_q(t)$ select positions at circular distance at least $q$ from $t$. Then

```math
\|R_q(t)c(t)\|\le (h/q)^{7/2},\qquad
\|R_q(t) C c(t)\|\le (12\pi/h)(h/q)^{7/2}. \tag{1}
```

Indeed, at distance $zh$ with $z\ge1$, the geometric sum formula and $|\sin(\pi v)|\ge2|v|$ for $|v|\le1/2$ give $|D_M|\le1/(2z)$. Differentiating its quotient gives $|\partial_tD_M|\le(3\pi/h)/(2z)$. Each shell of width $h$ has at most ten grid points on its two sides. For $a=q/h\ge1$, the sum of squared amplitude bounds is at most $10\cdot2^{-8}(a^{-8}+a^{-7}/7)\le a^{-7}$. Differentiate the fourth power for the other estimate.

## 3. Put the instructions on the clock

Round each $s_j$ to one of the adjacent midpoints between grid sites, with probabilities making the mean exactly $s_j$. Call the result $\sigma_j$. A common uniform random variable for monotone rounding keeps the order even when two appointments coincide. It has at most $m+1$ distinct programs since each threshold switches at most once. Implement these weights by a **pure superposition of orthogonal program labels**. No label is read or mixed by the generator. Its effect on recorded probabilities is therefore just the specified average. The separation $|\sigma_j-s_j|\le h/4$ will be used below.

Write $W_0=I$, $W_j=U_j\cdots U_1$. In program $p$ and position $x$, let $j(p,x)$ be the number of rounded appointments already passed in the interval $[-L,3L)$. Form the unitary $D$ that applies $W_{j(p,x)}$ in that sector. Use
$$
K=D(C\otimes I)D^\dagger,\qquad G_H=I\otimes H+K . \tag{2}
$$
Identities on idle registers are implicit. The initial state is the product of the prepared clock including program, and the actual data. The half-width of $K$ is $\pi(d-1)/P$. The mechanism can have matrix elements joining remote clock labels. The source and prepared clock are independent at launch.

In the frame transformed by $D^\dagger$, the clock part is free and the data generator at position $x$ is $V_{j(p,x)}$, where

```math
V_j=W_j^\dagger H W_j,\qquad
D_j=V_j-V_{j-1},\qquad
\Gamma=\sum_j\|D_j\|=\sum_j\|[H,U_j]\|\le mB .
```

The ideal transformed motion instead has the same free clock and the data generator $V(t)=H+\sum_j\mathbf 1_{t\ge s_j}D_j$. Undoing this last representation change with $W_m$ gives the ideal output after all appointments. There is no need to switch off the source while the clock moves.

## 4. Why the probability error is quadratic

Let $J_j$ project onto the clock and program labels that have passed $\sigma_j$. Write $q_j(t)$ for its probability in the **free** packet including program, and $q_{j,p}(t)$ in one program. At distance $|t-\sigma_j|$ on $[0,L]$ the probability of being on the wrong side of the rounded switch is bounded by
$$
w(t-\sigma_j),\qquad w(z)=\min(1,(h/|z|)^7),\quad w(0)=1 .
$$
The other cut of the grid is at distance at least $L$ and $|t-\sigma_j|\le L$. Three useful bounds, with integrals from $0$ to $F$, are

```math
\begin{aligned}
\int\sqrt{|q_j(t)-\mathbf1_{t\ge s_j}|}\,dt &\le 3h,\\
\int |t-s_j|\,|q_j(t)-\mathbf1_{t\ge s_j}|\,dt &\le 3h^2,\\
\left|\int(q_j(t)-\mathbf1_{t\ge s_j})\,dt\right| &\le 2h^2/r . \tag{3}
\end{aligned}
```

For the first estimate, the two extreme possible boundaries differ by at most $h/4$. Between them use 1, outside use the nearer boundary. The integral of $\sqrt w$ over the whole line is $2.8h$. To keep the stated constant of $3h$, use the sharper shell bound from (1), namely $\sqrt{10(1+1/7)/256}<1/4$ multiplying $(h/|z|)^{7/2}$ at $|z|\ge h$. The total is at most $h/4+2h+2h/(4\cdot 2.5)<3h$.

For the second, use each rounded switch separately. The line integrals of $w$ and $|z|w$ are $7h/3$ and $7h^2/5$. Include the possible displacement $h/4$ and the integral over the interval between the two steps. The bound is $(7/5+7/12+1/32)h^2$.

For the third, a step at $\sigma_j$ in place of $s_j$ contributes $s_j-\sigma_j$, averaging to zero. Temporarily end the on-arc at $\sigma_j+P/2$ instead of $3L$. Reflection about the midpoint $\sigma_j$ permutes the grid and interchanges the two halves. Thus the new probability minus the rounded step is odd about $\sigma_j$ except at a point. Its integral over a symmetric interval vanishes. The remaining one-sided tail starts at distance at least $r/2$ and is bounded by $h^7/(6(r/2)^6)$. Changing back the far cut costs at most $L(h/L)^7$ since the changed sites stay at least $L$ from $[0,F]$. Their sum is within the last bound in (3).

Take the interaction picture of the transformed dynamics relative to the ideal transformed motion. Its generator difference is
$$
A(t)=\sum_j (J_j(t)-\mathbf1_{t\ge s_j} I)\otimes D_j(t),
$$
where $J_j(t)$ evolves under the free clock and $D_j(t)$ under ideal data evolution. Let $E$ project onto the initial free clock vector including program, tensored with the whole data space. The step difference squared has expectation $|q_j(t)-\mathbf1_{t\ge s_j}|$. Also $D_j(t)$ is Lipschitz with constant at most $`B\|D_j\|`$ by the commutator with $V(t)$. Subtracting its value at $s_j$ inside the projected integral and using (3) gives

```math
\int\|A(t)E\|\,dt\le \alpha=3h\Gamma,\qquad
\left\|\int E A(t)E\,dt\right\|\le \beta=h^2\Gamma(2/r+3B).
```

Write $R(t)$ for the actual interaction-picture propagator. Duhamel's formula with the true evolution on the left bounds $`\|(R(t)-I)E\|`$ by $`\int_0^t\|A(s)E\|ds`$. Now integrate $R'=-iAR$ and split $R=I+(R-I)$ on the right. Self-adjointness gives at $F$

```math
\|E(R-I)E\|\le\beta+\alpha^2/2 .
```

The second term comes from integrating over a time triangle. This is the important cancellation. The entire vector can move by first order, but its error in the ideal clock direction is second order.

At launch $D$ differs from identity only on a free packet tail of norm at most $p=(2h/r)^{7/2}$. At $F$ the same is true of its difference from $W_m$. Let $X$ be the true isometry taking an arbitrary input to time $F$ with the prepared clock. Let $Y$ give the corresponding free packet and the ideal data after the gates. Each endpoint replacement costs at most $2p$ in norm. The two estimates become

```math
\|X-Y\|\le \alpha+4p,\qquad
\|Y^\dagger X-I\|\le\beta+\alpha^2/2+4p . \tag{4}
```

This uses the whole data register, including the blank memory before initialization is imposed. Adjoints in the second bound therefore test all data directions at the ideal clock vector.

## 5. Reading the answer repeatedly

Each inspection coherently copies the fixed final memory label to a fresh outside register. Reading these registers yields the ordinary projective histories. They are tests of the finished device. They do not operate its appointments. There is no need for the device to contain infinitely many blank registers.

Let $Q$ project onto positions beyond the last rounded gate in their program. The ideal motion after $F$ is the free packet and ordinary source evolution with the memory fixed. Truncate this ideal vector to $Q$ **only for the proof**. The discarded norm is at most $p$ throughout $[F,L]$. The truncated ideal motion obeys the true equation up to residual norm

```math
\|(I-Q)C c(t)\|+\|C\|\|(I-Q)c(t)\|\ \le\ 20\pi p/h .
```

Indeed $D$ agrees with the last product on $Q$, so the clock discrepancy is the commutator of $C$ and $Q$ acting on the free packet, up to the dressing unitary. This estimate is unchanged on arbitrary data states. Each inspection acts identically on the truncated reference and the actual system and commutes with $Q$. By integrating the residual over the disjoint free intervals and paying for truncation only at the ends, the entire actual post-inspection isometry $S$ started on $Y$ and the ideal final isometry $Y'$ obey

```math
\|S Y-Y'\|\le \zeta=(2+20\pi L/h)p .
```

There is no factor counting inspections.

For $X'=SX$, (4) yields

```math
a=\alpha+4p+\zeta\ \ge\ \|X'-Y'\|,\qquad
b=\beta+\alpha^2/2+4p+\zeta\ \ge\ \|Y'^\dagger X'-I\| .
```

Every event projector on the inspection labels preserves the ideal range, because the ideal history just repeats one projective answer. Explicitly, for any event $M$ there is an input projection $R_M$ with $MY'=Y'R_M$, obtained by pulling the accepted label subspace back through the ideal data unitary. Writing $X'=Y'+(X'-Y')$ in the event probability bounds the cross terms by $2b$ and the squared error by $a^2$. Thus
$$
\boxed{\displaystyle d_{\rm TV}\le \min(1,2b+a^2).} \tag{5}
$$
The same argument with an untouched reference system covers entanglement, and convexity covers mixed states. At fixed parameters (5) is $O(h^2)$. Both $d=4P/h$ and the reader half-width are $O(1/h)$. This proves the theorem.

## 6. Put both R389 candidates in the same reader

One candidate has fixed generators on two four-level carriers and a spare four-level register. In the other candidate a hidden four-state source advances one step at each $\pi/2$. [Source](Source.md) gives its time-independent Hamiltonian. At the grid times its visible exchange readings reproduce the varying path. Both sources have width three on dimension 64, start with a tracial pair and a pure auxiliary, and expose the same ordinary swap on the visible pair. Only the drift term in (2) changes. Neither the schedule nor the coupling to the swap depends on which source was installed.

Take three exchange readings with gaps $\pi,\pi$, starting at $2\pi$ or $5\pi/2$. The full extra turn leaves the ideal grid trial unchanged and separates the first appointment from launch. Let $F=5\pi$ and $L=6\pi$. The common margin $r=\pi/2$ works for both settings. The two schedules can occupy two initial program labels of one apparatus. Use the same clock with $d=262144$, at most four rounding programs per schedule and three memory bits. The total dimension per schedule is at most $64\cdot 4d\cdot 8$. This is a sufficient construction, far from a minimal laboratory proposal.

With $B=3$ and $\Gamma\le9$, [the calculation](inside.txt) gives $2b+a^2<0.00244$ by (5). At the second start this implies

| Source | Ideal outer mismatch | Autonomous recorded mismatch |
|---|---:|---:|
| Steady pair | 0.25 | between 0.24756 and 0.25244 |
| Hidden four-state motion | 0 | at most 0.00244 |

The gap is at least 0.24512. At the first start both are within 0.00244 of one quarter. For the two specified alternatives, at the second start alone, classify as steady if at least one mismatch occurs in eleven independent freshly prepared trials. The error is at most $0.75244^{11}<0.044$ for the steady source and $11(0.00244)<0.027$ for the other. Eleven preparations and reading resources are additional physical inputs. This is a prospective design calculation. A failed experimental comparison would require checking preparation, couplings, timing and noise as well as the source hypothesis.

The [code](inside.py) verifies the 64-dimensional free-source calculation directly. It evaluates the large-device bound analytically. It does **not** diagonalize that large joint Hamiltonian. As an independent small simulation, it evolves (2) in the two-state exchange sector with three records and two different bare splittings. Working in the memory $X$ basis separates eight exact blocks. Each computed label distribution uses all eight histories. At $d=320$ the largest absolute total variation from the ideal over nine sampled inspection times is below $0.000008$ for both examples. These single-inspection simulations illustrate accuracy. The repeated-inspection guarantee comes from the argument above.

## 7. What the construction costs conceptually

A changing visible law can be the record of a fixed larger machine. The extra state and energy range needed to hide that machine are calculable in the source example. The cost of asking the question with an autonomous reader is a different quantity. Neither is zero. An observer capable of replay on a limited family of tests could miss both.

The finite packet uses a chosen phase profile, a supplied initial program, memory and exchanges, and a global calibration of the free reader relative to the candidate sources. There is no derivation here of spatial locality, a preferred spectrum, why matter supports these operations, or how the clock is restored. For a network with separated sites the long-range entries in (2) could themselves connect those sites. The reader therefore cannot by itself certify the absence of other routes. See [the distance experiment](Range.md) for its different locality assumptions.

The construction uses ideas related to [Woods, Silva and Oppenheim on finite quantum clocks](https://arxiv.org/abs/1607.04591), the [R362 history clock](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Draft-R362/Clock.md), the [R365 autonomous switch](../Draft-R365/Switch.md) and the [R383 repeated reading requirement](../Draft-R383/Cost.md). Here a drift that the reader cannot choose runs throughout. The estimate concerns the resulting distribution of recorded answers. No priority claim is made.
