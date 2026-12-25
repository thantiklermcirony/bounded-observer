# A test with one clock in each laboratory

[Main study](README.md) · [Scope](Checks.md)

**R150 · Operational conditions and finite errors · Written derivation [D]**

There is a weaker condition than numerical agreement on all one-way speeds. Two laboratories that share three distinct straight signal directions can compare a dimensionless ratio of round trips. **Agreement on this ratio forces mutual rest** under the event-identification and coverage conditions below. Distinct motion therefore tests the agreement premise. The argument cannot establish that premise from a reliable message alone.

## What can be measured without synchronizing distant clocks?

In one laboratory write $`c_L<0<c<c_R`$ for a left-going reference, a right-going interior signal and a faster right-going reference. Require constant speeds on this window. At a stationary target a signal can trigger a return along $c_L$. Round-trip durations for the two outward signals scale as $T_j=D(1/c_j-1/c_L)$ for $j=c,R$, up to calibrated delays. Here $D$ is the coordinate separation. If each route has an unknown distance-independent delay, use the difference of its durations at two stationary targets, with $D$ now the difference of separations. Use the same two targets for both routes. A single local clock of constant rate gives

$$
\kappa=\frac{T_c}{T_c-T_R}
=\frac{c_R(c-c_L)}{(-c_L)(c_R-c)}.
$$

Distance, clock zero and common clock rate cancel. No remote clock reading is required. A common uncorrected delay in the original durations biases the numerator even if it cancels in the denominator. With measured durations $\widehat T_j$ each within $e$ of the desired value, $\widehat T_R>e$ and $d=\widehat T_c-\widehat T_R>2e$, the ratio lies in

$$
\left[\frac{\widehat T_c+e}{d+2e},\ \frac{\widehat T_c-e}{d-2e}\right].
$$

These extrema follow by varying the two durations in opposite directions. When using differences, include the errors of both observations. For an interior signal travelling to the other side, reverse the axis, perform the positive-direction test and take the reciprocal to express the result in the original orientation. A reversal of the direction of that signal between the laboratories is itself a change of the signed catalogue and must be recorded.

## Three families of events

In each laboratory separately normalize the three directions by

$$
s=\frac{c_R-c}{c-c_L},\qquad U=x-c_L t,\qquad V=(c_R t-x)/s.
$$

The second laboratory uses its own primed numbers, which need not equal the first. A left ray holds $U$ constant, a right reference holds $V$ constant, and the interior signal has $\Delta U=\Delta V>0$. The laboratory's rest line has slope $\Delta V/\Delta U=\kappa$. These coordinates presuppose a time and longitudinal position chart in which the paths are straight. They do not require a prior quadratic spacetime metric.

Shared events mean that both readers can identify the same emission, reception or relay, with one entry per event in each chart regardless of the signal used to mark it. Require enough translated trials to compare lines through different starting points. Keep the two reference directions identified, including orientation. Either identify the interior mode independently, or use the following order argument. From one launch compare the different rays at a common positive increment of $U$. If $U'=f(U), V'=g(V)$ with both functions strictly increasing, the common increment of $U'$ is positive and the increments of $V'$ retain strict order. An increasing bijection between two finite ordered lists pairs equal ranks. This requires complete coverage and distinct, resolved directions. With uncertainty, verify the ordering of the possible slope intervals or treat the correspondence as unknown. Sending just one chosen ray does not supply the order argument.

For exact comparisons on a square, constancy along the two reference directions gives the separated functions. The interior direction imposes

$$
f(a+h)-f(a)=g(b+h)-g(b)
$$

for all admissible translated segments. Thus equal-length increments agree on both axes. Boundedness on the square suffices for the two functions to be affine with the same coefficient, as follows also from the finite bound below. Nondegenerate increasing readings give a positive coefficient. A laboratory resting in the primed chart therefore has slope $\kappa'$ in the first normalized chart as well. Its velocity $w$ in the original chart satisfies

$$
\kappa'=\frac{c_R-w}{s(w-c_L)},\qquad
w=\frac{c_R+s c_L\kappa'}{1+s\kappa'}.
$$

This is a comparison of two physical rest lines. If $\kappa'=\kappa$, then $w=0$. Different moving laboratories can consistently share the same three families of physical events by **disagreeing** on the echo ratio. Imposing agreement for every rest line is a substantive physical assumption.

## A finite certificate on one observed displacement

Work inside a square $[0,L]^2$ in the first normalized coordinates. Choose any two observed events in it as the ends of the displacement. They need not lie on a regular grid. All tests below are on sampled records. Use a common set of units in the primed normalized chart, with the following measured worst errors.

* At fixed nominal $U$, the range of observed $U'$ is at most $e_U$. At fixed nominal $V$, the range of $V'$ is at most $e_V$.
* On each tested nominal diagonal, $|\Delta V'-\Delta U'|\le e_D$.

Take $f(U)$ and $g(V)$ to be the midranges on the sampled columns and rows. These functions are only defined where sampled. Set $\delta=e_D+e_U+e_V$. Every tested diagonal gives

$$
|f(a+h)-f(a)-g(b+h)+g(b)|\le\delta .
$$

Test the full diagonal from $(0,0)$ to $(L,L)$. The two endpoint secant slopes $A,B$ of $f,g$ differ by at most $\delta/L$. Write $\alpha=(A+B)/2$ and require $\alpha>0$. To control the secant error at a sampled first coordinate $x$ strictly inside the interval, take $h=\min(x,L-x)$ and test two diagonals

$$
(x-h,0)\longrightarrow(x,h),\qquad
(x,0)\longrightarrow(x+h,h).
$$

The two $f$ increments differ by at most $2\delta$, since they compare with the same $g$ increment. Thus $f(x)$ differs from the average of its two neighbours by at most $\delta$. One neighbour is 0 or $L$. Subtracting the endpoint secant line, the absolute residual at $x$ is bounded by $\delta$ plus half the residual at the other neighbour. Repeat at that neighbour up to $m$ times. Stop at an endpoint. Use the transposed construction for $g$.

For the four coordinates of the two events this needs at most $8m+1$ diagonal segments, plus the endpoint comparisons used to certify row and column ranges. Let $R$ be the larger of the two sampled ranges of $f$ and $g$. The secant errors at the four coordinates are at most $2\delta+2^{-m}R$ by geometric summation. Replacing the two slopes by $\alpha$ while retaining the secant values at the centre costs at most $\delta/4$ per coordinate. With

$$
\rho_i=e_i/2+9\delta/4+2^{-m}R,\qquad i=U,V ,
$$

the chosen displacement obeys

$$
|\Delta U'-\alpha\Delta U|\le2\rho_U,\qquad
|\Delta V'-\alpha\Delta V|\le2\rho_V .
$$

This finite proof uses no continuity between readings. For a primed rest chord with $|\Delta V'-\kappa'\Delta U'|\le e_0$ and $\Delta U>0$,

$$
\left|\frac{\Delta V}{\Delta U}-\kappa'\right|
\le\frac{2\rho_V+2\kappa'\rho_U+e_0}{\alpha\Delta U}.
$$

Let $w$ be the chord's average velocity in the first chart, strictly between the reference velocities. If the two echo experiments establish $|\kappa'-\kappa|\le\chi$, then

$$
|w|\le s|c_L|\left(\chi+
\frac{2\rho_V+2\kappa'\rho_U+e_0}{\alpha\Delta U}\right).
$$

Indeed the exact difference of the first-frame slopes for motion and rest is $|w|(c_R-c_L)/(s|c_L|(w-c_L))$. For intervals of possible inputs use bounds valid over the entire intervals, including a positive lower bound on $\alpha\Delta U$. An unresolved short diagonal limits the available recursion depth. It cannot simply be counted as tested.

## What R147 does and does not supply

The R147 calculation prices packet preparation and a spatial read at a programmed time. A high click probability at that time gives no clock-independent first arrival, indication of an earlier click, or guaranteed return trigger. Required additional evidence includes local launch and reception tags, timing uncertainty and route delays small compared with the journey, reproducible relays at stationary targets, and a common registration of the same events across both laboratories. A time gate programmed from the speed being tested cannot supply an independent measurement of that speed. Only one fast direction is present in the example. The slower reverse direction could serve as a reference if the relay were implemented.

Sublinear spatial widths can fit within a macroscopic event comparison if the error in **time** is also sublinear and chart registration does not magnify the errors without bound. Establish the range and diagonal bounds on the actual records, including finite launch regions, clock drift, recoil, uncertainty in the nominal coordinates and motion of the target. For a fixed recursion depth and fixed normalized layout, nonzero segments scale with the journey. One can take that large-distance limit before increasing the depth. A vanishing failure rate per packet suffices for a fixed number of required records by the union bound. Growing the number requires control of their summed risks or a joint guarantee.

Translated coverage is essential. For example $U'=U+a\sin(2\pi U/H)$ and $V'=V$ with $`0<2\pi|a|<H`$ preserve the reference families and every diagonal increment of length $H$ while distorting shorter ones. Even exact success at one separation leaves the missing comparisons open.
