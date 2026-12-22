[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Forecast/Forecast.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From a desired forecast to a physical decision

[Guide](README.md) · [Four-channel field](Carrier.md) · [Numbers](../../collection/Inside-Forecast/certificate.txt) · [Decisions](../../collection/Inside-Forecast/action.txt) · [Reproduce](Checks.md)

The target is the proper time until the scale factor doubles. We first find the force an internal system would need, then check its response under the full homogeneous evolution. The sensor sees the expansion only through cosmological damping. A separate comparison asks what happens if the motion that represents the forecast has to carry the field over an energy barrier.

## 1. What must the system be able to do?

An instantaneous external model of a physical process can be arbitrarily elaborate. Our requirement is stricter in one respect. There must be an internal state, a physical update rule and a physical consequence of the forecast. The state must respond differently to different relevant conditions. Changing the state independently must be capable of changing what happens. These are tests of a function. Their satisfaction does not identify a conscious observer.

The [two-channel obstruction and four-channel construction](Carrier.md) specify the new hypothesis. The two central phase coordinates are the source $\alpha$ and register $q=\beta Q$, with $\beta=10^{-6}$. The calibrated reading is $p=\dot Q$. Both have a kinetic term with the previous normalized trace coefficient. Dots denote proper-time derivatives. The spatial marker identifies the comoving direction, so the rate can be specified without external coordinates. The register coordinate is available from a relative block phase. The potential in the register sector, divided by $\kappa$, is $\beta^2 W(Q)$.

Use the [previous expansion parameters](../Whole/Argument.md) and numerical units throughout. In particular the ruler length divided by light speed is one time unit. Set $y=a_{\rm ref}/a$, $Y=y(0)$ and $D(y)=\sqrt{A+C y^3+R y^4}$. Let $B$ denote the baryon contribution to $C$, $M=C-B$ and $m=10^{11}$. With $H>0$ the equations are

$$
 \dot y=-Hy,\qquad
 \ddot\alpha+3H\dot\alpha+m^2\sin\alpha\cos\alpha=0,\qquad
 \dot Q=p,\qquad \dot p=-W'(Q)-3Hp ,
$$
$$
 e=\tfrac12(\dot\alpha^2+m^2\sin^2\alpha),\qquad
 E=p^2/2+W(Q),\qquad
 H^2=A+\tfrac23(e+\beta^2 E)+B y^3+R y^4.
$$

Take $\alpha=Q=p=0$ and $\dot\alpha=\sqrt{3M Y^3}$. The meter has a blank reading but positive initial potential energy. The full-register potential and the initial expansion rate are counted. We compare separate initial data at a reversal event by changing $p$ to $-p$ and continuing the same equations. This preserves the constraint, $H$ and $\dot H$. A mechanism that executes the imposed reversal is outside the calculation.

## 2. Designing the drive backwards

For the reference history, write $x=\log(a/a_i)$ and $T(y)=\int_0^{\log 2}du/D(ye^{-u})$. On this trajectory $\dot T=D(y)/D(y/2)-1$. Therefore perfect tracking $p=T$ would require the drive

```math
 f_*(y)=D(y)/D(y/2)-1+3D(y)T(y).
```

This expression is used to design the device. Giving it $y$ during operation would assume a part of the answer. Instead, its own coordinate moves as the integral of its reading. On the ideal orbit $`Q_*(y)=\int_y^\infty T(s)\,ds/(sD(s))`$ is strictly monotone. It can label a fixed force curve. A physical run begins at $Q=0$ at a finite $Y$, so even a perfect interpolation of this curve would need a convergence check.

For $D\propto y^b$ the required drive is constant, $(2^b-1)(1+3/b)$. Thus the radiation and matter values are $s_r=7.5$ and $s_m=3(2^{3/2}-1)$. For a mixture, we used a smooth crossover depending on the radiation-to-matter scale and a correction depending on $A$. We inspected the ideal curve and tried fits, including a six-parameter numerical fit. For the following proof use the rounded simple choice

$$
 z=\left[(Q+10^{-24})C^4/R^3\right]^{1/4},\qquad
 f(Q)=s_m+\frac{s_r-s_m}{1+2z(1+z)^{1/3}}-\frac{37 A Q}{1+9.5 A Q}.
$$

The positive offset smooths the fourth root at the start. The coefficients are designed calibration parameters. They are not deduced constants. For $Q\ge0$, $`0<s_m-74/19<f(Q)<7.5`$ and $f$ decreases. Set

```math
 W(Q)=10^5-\int_0^Q f(s)\,ds+\eta\,h\,B_*(Q),\qquad
 h=0.28^2/2=0.0392 .
```

The continuous meter has $\eta=0$. The decision meter has $\eta=1$. In every run the choice is fixed. The smooth step $`B_*`$ increases from zero to one over $[d,d+w]$ with $d=0.02$ and $w=10^{-6}$. For example with $r=(Q-d)/w$ and $b(r)=\exp(-1/r)$ for $r>0$, zero otherwise, use $b(r)/(b(r)+b(1-r))$. All choices satisfying the stated step bounds give the decisions below. $W$ extends smoothly to a small neighborhood of the operating interval as required in [Carrier](Carrier.md). The asymmetric drive supplies an orientation. Inversion symmetry of all rest energies has been relaxed.

Until the first arrival at $d$ the two meters are identical. There is no external schedule. In particular a term proportional to an externally supplied list of forecast values never appears in the equation of motion.

## 3. Keeping the reader in the expansion equation

On $0\le Q\le10000$, $W>0$. Since $\dot E=-3Hp^2$, $E\le10^5$ even across the specified reversals. A negative $Q$ adjacent to zero would require more energy than this, so the left endpoint cannot be crossed. While moving to the right $p$ is at most $7.5/(3\sqrt A)<89$ by the force bound. A reversal before the step sends positive $p$ to negative $p$. Since $`H\ge\sqrt B\,y^{3/2}`$, the elapsed time to $y=1$ is below $2/(3\sqrt B)<91$. This keeps $Q<8100$ by continuation, including the decision runs. Thus $|q|<0.01$ and the chosen block chart suffices.

The apparatus adds at most $P_0=2\beta^2 10^5/3$ to $H^2$. Differentiating gives $-\dot H=\dot\alpha^2+\beta^2p^2+3B y^3/2+2R y^4\le3H^2$. The [previous energy argument, §3](../Whole/Argument.md) now applies with the following replacements, for each specified $Y\le10^6$,

$$
 h_i=\sqrt{D(Y)^2+P_0}/m,\quad d_i=(1-3h_i^2)^{-1/2},\quad s_i=3h_i d_i/2,
$$
$$
 I_i=\big[(A+P_0+M Y^3)\log Y +B Y^3/3+R Y^4/4\big]/m^2,\qquad
 L_i=\frac{3(h_i d_i+2I_i d_i^3)}{2(1-s_i)} .
$$

Indeed $J=e+3H\alpha\dot\alpha/2$ has the same derivative identity as before, $J(Y)=e_i$ with $e_i=3M Y^3/2$, and $\int |\dot H|dt\le m h_i$. Its relative correction at any later $y$ is bounded by $s(y)=3H(y)d_i/(2m)$. The integrated bound gives

$$
 \frac{\exp(-L_i)}{1+s(y)}
 \le\frac{e(y)}{3M y^3/2}\le
 \frac{\exp(L_i)}{1-s(y)} .
$$

Using $s(y)\le s_i<0.0048$ and including $P_0$ proves $`0.995<H/D<1.005`$. Within any later interval starting at $y_j$ we may now use $`s(y)\le\min(0.0048,1.005\,D(y_j)3d_i/(2m))`$. The enclosure also covers evolution after the barrier. This is essential because we check the forecast against a future that includes its own physical consequence.

## 4. Bounding all read times

The numerical assertions in [certificate.py](../../collection/Inside-Forecast/certificate.py) use real balls, with lower and upper endpoints rounded outwards. Here is the derivation of the inequalities they check.

Use $x=\log(Y/y)$ and a mesh of spacing $\Delta=\log(2)/2048$. Write $y_j=Y e^{-j\Delta}$. On a cell the two bounds of §3 on $e/(3M y^3/2)$ are $c_-,c_+$ with the same local upper bound on $s$ throughout. Enclose $1/H$ between $a$ and $b$ by using $y_j,c_+,P_0$ for the fastest expansion and $y_{j+1},c_-,0$ for the slowest. For a forecast anywhere on this cell and throughout its next doubling the ratio $H/D$ lies in $[l,u]$, where

```math
 v=\min\{1,M/(C+R y_{j+1}/2)\},\quad
 l^2=1-(1-c_-)v,\quad u^2=1+(c_+-1)v+P_0/A .
```

This uses the maximum possible cold share over the entire future interval. The reference $1/D$ increases with $x$. Left rectangle sums starting at node $j$ and right rectangle sums starting at node $j+1$, each over 2,048 panels, bound $T$ everywhere on the cell by $T_-,T_+$. So the **actual** remaining proper time lies in $[T_-/u,T_+/l]$. The last cell is clipped to $y\ge2$. Extra reference nodes used to bound that partial cell only evaluate the analytic reference function.

Before the step, $p'=f(Q)/H-3p$ and $Q'=p/H$, where a prime means differentiation in $x$. From initial bounds $p_-,p_+,Q_-,Q_+$ use the crude whole-cell bounds
$$
 Q_m=\max(0,Q_-+b\Delta\min(p_-,0)),\quad
 Q_p=Q_++b\Delta\big[\max(p_+,0)+7.5b\Delta\big].
$$
Positive forcing makes a negative speed increase, and a positive speed increases at most at rate $7.5b$. The zero cutoff uses the physical energy bound, including for a reversed reading.

Put $w_0=e^{-3\Delta}$ and $k=(1-w_0)/3$. The integrating factor gives endpoint lower and upper speeds
$$
 n_-=w_0p_-+ka f(Q_p),\qquad n_+=w_0p_++kb f(Q_m).
$$
Both exponential comparison curves are monotone, even when a speed changes sign. Thus $p$ throughout the cell lies in $[L,U]=[\min(p_-,n_-),\max(p_+,n_+)]$. Advance the $Q$ bounds by $\Delta\min(La,Lb)$ and $\Delta\max(Ua,Ub)$, retaining the zero cutoff. Divide the whole-cell speed interval by the positive time interval above, using the appropriate endpoint for either sign. This covers all intervening times. The code uses the full-cell extrema for the last partial cell. It never needs its extrapolated endpoint to start another physical cell.

### Blank start, reversal and control

* From $Y=10^6$, after two doublings the [continuous meter](../../collection/Inside-Forecast/certificate.txt) has forecast ratio between 0.99388 and 1.00579. This holds for every later reading with $y\ge2$.
* A reversal at an arbitrary earlier instant can be covered without discretizing the instant. Put $`b_*=d\log D/d\log y>1.1`$ on $y\ge2$, $z_1=Dp$, $z_2=D^2Q$. Then $`z_1'=-(3+b_*)z_1+(D/H)f`$, $`z_2'=-2b_*z_2+(D/H)z_1`$. The vector field points inward at $z_1=\pm2$ and at $z_2=1$, and energy rules out $Q<0$. Reversing preserves these bounds. At the first whole doubling after the reversal enclose every reachable state by $|p|\le2/D$, $0\le Q\le1/D^2$. The restart rectangle is an outer bound on the energy-limited states. Arbitrary points in the rectangle need not be allowed.
* The checker propagates those bounds from **every** whole doubling and takes extrema over the remaining time. From two additional doublings after the restart the ratio is in $(0.983,1.017)$. From three additional doublings it is in $(0.992,1.008)$. Including the possible delay to restart, error is below 1.7% after three doublings from a single reversal and below 0.8% after four. These are sufficient delays, subject to the available time. With a step installed the same bounds apply only up to the first encounter.
* With a constant drive instead, $p$ is that constant times the response to a unit drive evaluated on the same geometry. For any such geometry in the same envelope the unit response divided by actual time remaining is below 0.13404 at the second doubling and above 0.23948 in the final cell. Thus a single positive gain cannot attain worst relative error below $`(0.23948-0.13404)/(0.23948+0.13404)>28\%`$. Any nonpositive gain also fails. This covers the constant-force control within the specified energy and rate bounds. It does not rule out other nonlinear readers.

Sign recovery has a particularly simple cause. Before the step, $d(a^3p)/dt=a^3 f(Q)>0$. Recovery from a negative speed requires the accumulated weighted drive to exceed the initial momentum deficit. With pure dilution the negative sign lasts forever. There is no separate computation of an error signal or detection of damage in this design.

## 5. A physical test of the forecast

Use $\eta=1$ with the same potential from the start. The event is the first arrival at $Q=d$ from below. The question is whether the next doubling takes **more than 0.28**. At positive speed, the kinetic energy per scaled unit is $p^2/2$. We set the step height to $0.28^2/2$. Crossing the whole step is the yes outcome. Continuous dissipation makes a margin necessary.

[The event checker](../../collection/Inside-Forecast/action.py) uses the smooth pre-step continuation of the motion to enclose the time and state of the first hit. It takes the hull of every cell that can contain the hit and verifies that the path must get there. An earlier sign flip is applied on the indicated scale slice with positive incoming speed, before any possible hit. At a fixed elapsed time it encloses all candidate cells using sums of $a\Delta$ and $b\Delta$ for proper time. All quoted doubling intervals use the bound of §3 valid after the action, irrespective of which side is reached.

**Crossing.** The [arrival data](../../collection/Inside-Forecast/action.txt) give $H<5$ for all cases. The total work of the smooth drive across the step is at most $7.5\cdot10^{-6}$. If $p\le0.274$ at positive entry there is insufficient energy to reach the far edge, even without losses. The energy cannot subsequently increase. For entry $0.286\le p\le0.288$, during forward motion the speed remains below 0.3 by the same work bound. Loss is $`\int 3Hp\,dQ\le4.5\cdot10^{-6}`$. Kinetic energy remains above $0.058^2/2$, so no turn is possible, and the far edge is reached in less than 0.000018. The delayed case with $p>0.281$ also crosses since $0.281^2/2$ exceeds the height plus the loss budget. Beyond the step, positive forcing prevents a return. All successful arrivals have ample time to cross before doubling, since their remaining time exceeds 0.28. This establishes a physical distinction between two regions of the register.

**Disturb the record at the decision.** For $Y=100$ at the edge we have $`4<H<5`$ and $`0.286<p<0.288`$. Reverse only $p$. For the first 0.006 time units, $H\ge4/(1+12\cdot0.006)>3.5$ from $-\dot H\le3H^2$. The motion is back on the low side. While negative, its speed in magnitude only decreases and $\dot p\le7.5+15\cdot0.288$. It therefore stays below $-0.21$ over that interval. It loses at least $3(3.5)(0.21)^2(0.006)=0.0027783$ in energy. Even the maximum initial energy plus the entire work budget now falls short of the step by over 0.00049. It cannot cross. Both futures still require over 0.290 time units to double. The physical decision changes while the correct answer stays fixed.

**Time alone as a rival.** For the undamaged $Y=1000$ and $Y=100$ starts, at elapsed proper time 0.11 both registers are still below the step. The true delays are respectively at most 0.205615 and at least 0.267687. A single answer $r$ at that elapsed time has worst relative error at least the difference divided by the sum, above 13%. This follows by intersecting the two possible relative-error intervals. The moving record has error below 1.5% on both. This excludes a replay based only on elapsed time and the same initial meter state. An additional starting-density label would change the comparison.

## 6. Which claim survives?

A specific action can depend on a physical forecast, and too little recovery time can make it fail. One perturbation also changes the time of arrival enough to change the correct decision. This is why the question in the experiment is tied to an event in the field, and why the interventions at a shared event are especially informative.

The construction assumes a calibrated prior, uniform initial fields, an additional block degree of freedom and a specially chosen potential. It neither derives those inputs from the [comparison law](../Return-Field/Composition.md) nor establishes a learning mechanism. The register has no independently demonstrated finite precision, localization, quantum stability or robustness to arbitrary changes in the external history. In particular, its small contribution to $H^2$ does not prove that it can operate at finite quantum cost. The classification is an engineered consequence of its motion, with no evidence for consciousness.

There is established work on [cosmological tracking solutions](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.59.123504) and on [thermodynamics of prediction](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.109.120604). The present question concerns an explicit future interval, a common gravitating equation and an intervention on the sign of the physical record. No priority or experimental discovery is claimed.
