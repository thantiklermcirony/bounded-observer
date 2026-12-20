# A closed light path measures an average of curvature

[Guide](What-the-Pulses-Measure.pdf) · [Spherical test](CrossRead.md) · [Reciprocal source](Reciprocal.md) · [Collision](Collision.md) · [Proofs](Diamond.lean) · [Checks](Diamond.py) · [Settings](Diamond.txt)

What can an observer measure if every transfer of energy and momentum has to be accounted for? Start with three types of link. Nothing yet says how long they are.

**[P] On the grid below, every finite signed change of history conserving two local counts is a unique sum of translates of one three-step pattern.** The comparison uses positive resources and can end in a single local read. With straight physical links and universal stress coupling its first-order phase measures an average of linearized curvature. Twenty calibrated settings recover a constant algebraic curvature tensor. This imposes no field equation.

[Puetzfeld, Obukhov and Lämmerzahl](https://arxiv.org/abs/1805.10673) work out a gravitational clock compass. [Swan and Hogan](https://arxiv.org/abs/2508.21331) relate a phase shear in atom interferometry to a surface integral of curvature. Here we compute the relative phase of two histories with four explicit storage intervals. We make no priority claim.

## 1. Before assigning lengths

From site $(n,j)$ in an ordered grid, a flight advances a layer and changes column by plus or minus one. A wait advances a layer in the same column. Give the two flights and the wait the respective counts $(1,1),(1,-1),(2,0)$. Each vertex preserves both counts. Compare histories with equal external inputs and outputs. Subtract them and extend the difference by zero.

Encode signed flight and wait numbers by finite Laurent polynomials $p,m,v$ in shifts $T,X$ of layer and column. Index each edge by its origin. Adding and subtracting the two conservation equations gives

$$
 (1-TX)p=(1-T/X)m=-(1-T)v .
$$

Shift the start to layer zero. Work over the integral domain of Laurent polynomials in $X$ with integer or real coefficients. Evaluating at $T=1/X$ and $T=X$ shows $v$ vanishes at both roots. After dividing out one monic factor the other root persists because the difference of the roots is nonzero. Cancelling gives a unique finite $W$,

$$
 p=(1-T)(1-T/X)W,\quad m=(1-T)(1-TX)W,\quad
 v=-(1-TX)(1-T/X)W . \tag{1}
$$

Conversely this triple conserves both counts. In [Diamond.generate](Diamond.lean) take the indeterminate to be time, $a=X^{-1}, b=X,c=1$ and the three inputs to be $-Xp,-m/X,v$. The witness is $-W$. The shift structure and the exchange rule are premises. No spatial angle, continuum or cost of a flight entered.

In a rectangle of $w$ columns and $h$ layers of **edge origins**, the first and last powers of $T$ in $v$ are those of $W$ and those of $W$ plus two respectively. Its spatial extremes extend one column farther each way. The leading coefficients cannot cancel. Hence a nonzero pattern needs three columns and three layers. For both sizes at least three, exactly $(w-2)(h-2)$ translates fit, each giving an independent difference. [Exact ranks](Diamond.txt) check four rectangles. Periodic boundaries can add possibilities.

For additive edge readings, equality on every translated elementary comparison is equivalent to equality on every finite conserved difference. This also holds modulo $2\pi$ for integer counts. The invisible real readings on a finite rectangle lie in the row space of the two incidence balances. They are differences of two vertex potentials contracted with the counts. A decomposition of signed changes can require resources beyond a particular laboratory's budget.

## 2. Build the generator

Set $W=1$. Call column zero the centre and the sites at $\pm1$ the flanks. Place a full store at the centre and send a flight from each of $\pm2$ toward it. A local two-channel operation mixes a full store and a pair of opposite flights. The first operation makes a coherent superposition of releasing the store or waiting. At the next two steps a swap at each of the three sites interchanges the pair and the store while acting as identity on the vacuum and lone flights.

| Layer | Early history A | Late history B |
|---|---|---|
| 0 | Release the central pair | Wait at the centre |
| 1 | At each flank the two meeting flights become one store | The incoming flights pass through. Release the central pair |
| 2 | Both flanks release their pairs | The incoming pair loads the centre. Each flight from the centre passes through its flank |
| 3 | The two returning flights meet at the centre | The centre is full |

Each flank releases exactly the same outward flight in either history at layer 2. The centre alone distinguishes a pair from a full store at layer 3. There a second mixing operation can read either quadrature into populations of equal total counts. For a given output the subsequent carriers are identical. The pulse that passed through a vertex is assumed to be indistinguishable from the replacement. The whole active input has four units of the first count, with no omitted mirror kick. The two common incoming and two common outgoing flights cancel. Counting remaining edges gives (1).

This is an ideal circuit of local, reversible vertices with a programmed order. A separate marker passing through a vertex unchanged can select a gate in such a circuit. Any phase due only to the marker cancels if its full history is identical in the two branches. A material interaction that implements this rule without leaking the chosen history is an additional assumption. [Collision](Collision.md) studies the cost of one related switch, with a different carrier space. It does not supply every vertex of this network.

## 3. Put a physical metric on the links

Choose a timelike unit vector and an orthogonal spacelike unit vector in a flat background, signature $(-+++)$. Coordinates on their plane are $t,x$. Let $e_0=(1,0)$ and $e_\pm=(1,\pm1)$. A leg follows the corresponding vector for coordinate duration $d>0$. A stored excitation has energy $D$ and the two lights each have energy $D/2$. The counts are now energy and momentum in units of $D/2$. Each leg of tangent $e_i$ and energy $E$ carries point stress $E e_i^\mu e_i^\nu$ integrated in coordinate time. At each endpoint its divergence gives the corresponding momentum with the endpoint sign. The signed difference is distributionally conserved.

For a metric change $h$ take the action change $\frac12\int T^{\mu\nu}h_{\mu\nu}$, in units $\hbar=1$. We compute the linear coupling of the conserved histories. This is also the on-shell first variation for stationary propagation with momentum-conserving movable vertices, fixed common exterior data and no separate vertex action change. The endpoint variations cancel by momentum balance. Actual routing under a perturbation needs separate analysis. Neither an unknown phase wrap nor a disappearing overlap is resolved by this formula.

Use shifts $S_i$ that evaluate at the next event along $e_i$. Write $`I_i h(y)=\int_0^d h(y+s e_i)\,ds`$ and $D_i=e_i\cdot\partial$. Then $1-S_i=-I_iD_i$. With $a=h_{00}, b=h_{01}, c=h_{11}$ the early-minus-late phase is

```math
 \begin{aligned}
 \Phi/D={}&-\tfrac12(1-S_+)(1-S_-)I_0 a\\
 &+\tfrac14(1-S_0)(1-S_-)I_+(a+2b+c)\\
 &+\tfrac14(1-S_0)(1-S_+)I_-(a-2b+c)\\
 ={}&I_0 I_+ I_-\left[(\partial_x^2a+\partial_t^2c)/2-\partial_t\partial_x b\right]\\
 ={}&-I_0 I_+ I_- R_{0101}^{(1)} .
 \end{aligned} \tag{2}
```

The operators commute on the unperturbed sheet. The sign convention is fixed by the penultimate line. This holds at first order for any twice continuously differentiable perturbation. The average uses three uniform integration variables on $[0,d]$, with total weight $d^3$. Its centre is at time $3d/2$ and position zero relative to the first event. The error in using the average as the central value is bounded by the maximum change of the component on the sampled region. A coordinate change $h_{\mu\nu}=2\partial_{(\mu}\xi_{\nu)}$ vanishes from (2). Conservation proves this directly.

A conformal perturbation $h=2F\eta$ gives $I_0 I_+ I_- (F_{tt}-F_{xx})$. Two opposite plane profiles $F=f(t-x)+g(t+x)$ are invisible in this longitudinal experiment. Even without differentiability, (1) makes the four waits cancel. A spherical signal changes amplitude as it spreads. Its effect in [the spherical calculation](CrossRead.md) survives.

## 4. A finite consistency test for the geometry

Use calibrated rest coordinates in four dimensions. Represent a curvature tensor at one event by a symmetric matrix $H$ on the ordered bivectors $(01,02,03,23,31,12)$, with indices starting at zero. The algebraic Bianchi identity is $H_{03}+H_{14}+H_{25}=0$.

Take a plane spanned by $(1,v)$ and $(0,w)$ with $|v|<1$ and $w\ne0$. Use the orthonormal pair obtained by first normalizing the timelike vector and then its projected spacelike companion. The corresponding entry measured by $-\Phi/(Dd^3)$ for constant curvature is

$$
 k(v,w)=\frac{B^t H B}{|w|^2-|v\times w|^2},\qquad B=(w,v\times w).
$$

This follows by taking the wedge of the two spanning vectors and dividing by the square root of the absolute Gram determinant. A totally antisymmetric four-form would be invisible since $w\cdot(v\times w)=0$. Bianchi excludes it. The frame, light speed, energy normalization and ability to realize these planes are explicit inputs.

The [list of settings and weights](Diamond.txt) gives twenty independent rows. The first six are at rest. The remaining velocities have one or two components of magnitude $1/2$. The [calculation](Diamond.py) eliminates $H_{25}$, uses exact rational elimination, multiplies back to identity and includes the recovered $H_{25}$ in the error estimate. Fewer than twenty scalar linear readings cannot determine a general algebraic tensor of dimension twenty. This count says nothing about the trials needed to infer one phase.

**[H] A common tensor predicts the extra setting.** Fix the listed weights $a_i$ before looking at that measurement. Include finite-size variation, control, phase calibration, statistics and any linearization error in a simultaneous absolute tolerance $\epsilon$ per reading. The reconstruction error is at most $17\epsilon$ in each rest-frame component. In the extra plane $v=(0,0,1/2), w=(1,1,0)$ reject the common description at the stated precision if

$$
 \left|k_{\rm extra}-\sum_{i=1}^{20}a_i k_i\right|>\frac{13}{3}\epsilon .
$$

The absolute weights sum to $10/3$. The extra row is distinct from every fitted row. For unequal tolerances use $\epsilon_{\rm extra}+\sum |a_i|\epsilon_i$. The tolerances must be justified separately. Holding the phase error fixed while shrinking $d$ increases the inferred curvature error as $d^{-3}$. If curvature varies arbitrarily inside each finite window this test no longer follows. A pass leaves all field equations sharing these readings in play. No measured phases enter.

The polynomial generation theorem, derivative algebra and selected inequalities are [checked in Lean](Diamond.lean). The continuum coupling and interpretation are written arguments. The rank and inverse bounds are exact computations. Whether bounded-record premises force this exchange rule or the metric coupling remains open.

## 5. A counterexample that fails the extra setting

Conservation alone leaves even the following alternative. On the same grid specify a preferred laboratory frame and add to the wait phase the local rate $\zeta D v_z^4 t_{\rm lab}^2/2$ per unit proper time. Leave all flight phases unchanged. This is an assignment of additive phases on unperturbed paths, with a real parameter $\zeta$. All occupational balances and the circuit unitaries still work. There is no claim of a closed theory for the device imposing the phase.

Let the normalized timelike and spacelike tangents be $u,e$. The four waits give a second difference of this quadratic function, exactly, at every size and origin. Thus the apparent curvature change is

$$
 k_{\rm add}=\zeta v_z^4\big[(u^0)^2-(e^0)^2\big]
 =\zeta v_z^4\frac{|w|^2}{|w|^2-|v\times w|^2}.
$$

Indeed $u^0=\gamma$ and $e^0=\gamma v\cdot w/\sqrt{|w|^2-|v\times w|^2}$. The twenty settings fit a tensor exactly. The predicted extra change is $\zeta/15$ while the actual change is $\zeta/12$. The discrepancy $\zeta/60$ is independent of any common constant curvature already present. With bounded errors the sufficient condition for guaranteed rejection by the rule above is $|\zeta|>520\epsilon$, allowing the error to move against the discrepancy. The calculation shows what the extra reading buys. First principles would still have to select which phase law occurs.
