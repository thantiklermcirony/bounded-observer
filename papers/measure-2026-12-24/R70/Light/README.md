# Light can write a bit that the metric cannot see

**R70 · Bounded Observer programme · Daniel John Murray**  
[Earlier retained bit](../../R69/Keep/README.md) · [Source conventions](../../R69/Stress/README.md) · [Cold return threshold](../../R68/Return/README.md) · [Calculation](check.py) · [Transcript](results.txt) · [Lean](Light.lean) · [Compiler](Lean-log.txt)

Put one or two turns of a classical field direction into a short segment of a light beam. The turns reach a receiver at the speed of light. Its local memory reads the parity of the number of turns. The two histories have **exactly the same stress tensor and spacetime at every point**. Even a perfect account of the metric misses the message.

The light itself sources gravity. For the specified launch, adding gravitating dust can bring back a message that would otherwise fall short. Adding still more prevents its arrival again.

| Initial dust / radiation ratio | Entire future travel in periods | Complete passages across the receiver | Late bit with one turn | Late bit with two turns |
|---:|---:|---:|---:|---:|
| 0.001 | 0.988990 | 0 | 0 | 0 |
| 1 | 1.015134 | 1 | 1 | 0 |
| 10 | 0.762956 | 0 | 0 | 0 |

Here 0 is the prepared state. The table uses a calibrated ideal response with bounded gain. A second, smooth response gives error below $4\times10^{-7}$ on either signal in the middle case. A single late read can be taken at any $s\ge24$. These are consequences of explicit model choices. The fields are three independent classical Maxwell sectors, and the receiver is a degenerate two-state system coupled by a chosen local action. This example does not transmit an arbitrary unknown quantum state, derive the coupling from boundedness, or imply that nature supplies these sectors.

## 1. Exact propagation with no metric imprint of the bit

Use dimensionless lengths and times in units of the initial longitudinal circumference. Set $8\pi G=c=1$. Take periodic spatial coordinates of unit period in a homogeneous spatial metric, with $a(0)=b(0)=1$. Let $\eta(s)=\int_0^s a^{-1}ds$ and
$$
 d\ell^2=-ds^2+a^2dx^2+b^2(dy^2+dz^2)
        =a^2(-d\eta^2+dx^2)+b^2(dy^2+dz^2).
$$
The letter $s$ denotes proper time of a comoving receiver. Use the dimensionless densities $M\ge0$ for comoving dust, $R>0$ for total initial radiation and $\Lambda\ge0$ for vacuum energy. With $C=\sqrt{R/2}$, take three source-free two-forms
$$
 F_i=C e_i(\eta-x)(dx-d\eta)\wedge dy\quad(i=1,2),
 \qquad F_3=C(dx+d\eta)\wedge dy,\qquad
 (e_1,e_2)=(\cos\theta,\sin\theta).
$$
The functions of $\eta-x$ have period one. The third field travels in the opposite direction. These are independent classical fields with additive stress tensors. Superposing them in one electromagnetic field would generally introduce cross terms. We allow nonzero conserved flux on the torus and formulate Maxwell theory in terms of closed real two-forms. We do not demand globally exact potentials or impose a quantum flux lattice.

Each $dF_i$ vanishes. In $`\partial_\mu(\sqrt{-g}\,F_i^{\mu y})=0`$ the determinant factor $a^2 b^2$ cancels the inverse metric factors. For the right-moving profiles the equation becomes $(\partial_\eta+\partial_x)e_i=0$. The other components vanish and the left-moving field is constant. Thus this is an exact wave solution. Changing the prepared profile on part of the launch circle changes the signal only on the corresponding moving segment. No interaction at spacelike separation is needed.

In an orthonormal frame the energy densities are $C^2 e_i^2/(a^2b^2)$ and $C^2/(a^2b^2)$. Each null field contributes the same positive longitudinal pressure as its density and zero transverse pressure. The signed momentum densities cancel because $e_1^2+e_2^2=1$. For $V=ab^2$ the total nonvacuum source obeys
$$
 \rho=M/V+R/(aV),\qquad p_x=R/(aV),\qquad p_y=p_z=0.
$$
This permits an arbitrarily shaped **direction** tag at constant total intensity. The receiver uses two local Lorentz scalars, independent of the spacetime coordinate choice,
$$
 J_i=F_i^{\mu\nu}F_{3\mu\nu}
     =\frac{2R}{a^2b^2}e_i,\qquad r_J=\sqrt{J_1^2+J_2^2}.
$$
It needs a physical distinction between the Maxwell species. The third sector supplies a local comparison field. A single null field's contraction with itself would vanish.

## 2. A finite signal and a local pointer

Define $d=0.997$ and $w=0.002$. In each period the tag lies at $\eta-x\in[d-w,d+w]$. At launch the segment is at $x\in[0.001,0.005]$, travelling toward increasing $x$. The designated observer is at $x=0$. There is strictly no tag there before $\eta=d-w$. To realize $n=1$ or $2$ turns, split the segment into $n$ equal parts. On part $j=0,\ldots,n-1$, in its local coordinate $u\in[0,1]$, set
$$
 \theta=2\pi j+2\pi u-\sin(2\pi u).
$$
Elsewhere $(e_1,e_2)=(1,0)$. The first two derivatives match at the ends. The alternative profiles traverse the same field directions with the same total residence in each angular interval, so even their period averages coincide. The local time order differs. The field data are prepared on the initial slice. No dynamical sender or cost of preparing those data is included.

Attach a degenerate pointer to each worldline of the comoving dust, and follow the one at the receiver. In an internal basis $|0\rangle,|1\rangle$ let $X_p$ exchange the states. In addition to the dust rest action use the internal one-form

```math
 i\psi^\dagger d\psi-\tfrac14\langle X_p\rangle_\psi\,\mathcal A,
 \qquad
 \mathcal A=\chi(r_J)\frac{J_1\,dJ_2-J_2\,dJ_1}{r_J^2}.
```

Pull this form back to the receiver's own path. It depends on the fields there and their derivative along the path. Choose a smooth gain $0\le\chi\le1$ vanishing for $r_J\le3\times10^{-9}$ and equal to one for $r_J\ge6\times10^{-9}$. Extend the form as zero near the origin. Its coefficient norm is bounded by $1/(3\times10^{-9})$ in the field-pair plane. These are model units and the sensitivity requirement can be severe. A second choice is $\chi(r)=r^2/(\epsilon^2+r^2)$, $\epsilon=10^{-10}$. Its coefficient norm is at most $1/(2\epsilon)$. Both remove the singularity of an ideal angle sensor at zero intensity.

The pointer starts in $|0\rangle$ and evolves by $\exp[-iX_p\int\mathcal A/4]$. Its $X_p$ expectation is conserved at zero. Therefore the first variation of the coupling with respect to the fields, the metric and the dust trajectory vanishes on this solution. The coefficient and its path derivative are both zero. Variation with respect to the pointer still gives the stated rotation. The internal kinetic one-form is independent of the metric and vanishes on this trajectory. The rest mass of the material receiver is part of $M$. This is an exact solution in an expectation-value coupling with the specified initial pointer state. For other states the field backreaction can differ. No claim of well-posedness or stability for arbitrary perturbed data in the derivative-coupled theory is needed or made here.

The field amplitude drops out of the oriented differential since $`J_1\,dJ_2-J_2\,dJ_1=r_J^2 d\theta`$. Across a complete tag in the full-response range the pointer rotation angle is $\pi n/2$. Consequently the probability of reading 1 is $\sin^2(\pi n/2)$. This is invariant under changes of traversal speed and continuous deformations that keep the path closed, within the full-response range and with the same winding. An overall change of the calibrated factor $1/4$ can change the reading. The large energy in the carrier fields is included in gravity, and there is no energy gap in the pointer. The coupling and reference are additional premises. A quantum field can fluctuate and become entangled with its receiver in ways this classical signal model does not describe.

## 3. Compute whether a signal can arrive

Put $A=\dot a/a$, $B=\dot b/b$ and $\Theta=A+2B$, with dots in $s$. The [homogeneous Einstein equations](../../R69/Stress/README.md) with vacuum energy are
$$
 2AB+B^2=\rho+\Lambda,\quad
 \dot A=-\Theta A+(\rho+p_x)/2+\Lambda,\quad
 \dot B=-\Theta B+(\rho-p_x)/2+\Lambda .
$$
Start with $A=B=\sqrt{(M+R+\Lambda)/3}$. Conservation gives $\dot\rho=-\Theta\rho-Ap_x$. The constraint is preserved. The integrating factor $V$ keeps both rates positive for every finite time. Since the rates have bounded positive source on bounded initial data and $a,b$ never decrease, expansion continues globally.

**The geometry records the reach even while hiding the bit.** Subtract the rate equations and integrate. With $Z=\log(a/b)$ this gives
$$
 V(A-B)=R\eta,\qquad
 \dot Z=R\eta/V,\qquad
 \dot V^2=3\Lambda V^2+3(M+R/a)V+R^2\eta^2 .
$$
The same integral controls both the gravitational shear and the advance of the message. $Z\ge0$ means $a\ge V^{1/3}$.

For positive $\Lambda$ define $u=V^{-1/3}$, $q=1-u$, $`b_*=e^{-2Z/3}`$ and

```math
 W^2=3(\Lambda+Mu^3+Ru^4 b_*)+R^2\eta^2u^6.
```

Then $`1/a=u b_*`$, $\dot q=uW/3$ and

```math
 \frac{d Z}{dq}=\frac{3R\eta u^2}{W},\qquad
 \frac{d\eta}{dq}=\frac{3b_*}{W}.
```

Both right sides are regular through $q=1$ because $W\ge\sqrt{3\Lambda}$. Their upper bounds are $3R/\Lambda$ and $\sqrt{3/\Lambda}$ respectively. Infinite future time maps exactly to $q=1$. Write $H=\eta(1)$ in this coordinate. A target distance $`d_*>0`$ is reached in finite proper time **if and only if** $`d_*<H`$. Equality is approached only at infinite time. A complete tag requires its trailing edge to pass. Also

```math
 H-\eta(s)\le\sqrt{3/\Lambda}\,u(s)
 \le\sqrt{3/\Lambda}\exp(-s\sqrt{\Lambda/3}).
```

Scaling $(M,R,\Lambda)$ together by $c^2$ multiplies all rates by $c$ at corresponding stages and divides $H$ by $c$. Thus a common rescaling has a simple cutoff while a change in the dust fraction can behave very differently.

## 4. Why adding dust can restore a lost message

Take $c=91/20$, $R=c^2$, $\Lambda=R/100$ and vary only $M$. [The calculation](check.py) encloses the endpoint on the entire compact interval. It first solves for $R=1$ and $\Lambda=0.01$ at the specified dust ratios and then scales the reach. [The transcript](results.txt) gives the unrounded bounds.

At $M/R=0.001$ the tag cannot arrive. At $M/R=1$ it arrives once and at $M/R=10$ it cannot arrive. The reason is visible in the two factors of the path integrand. More matter increases the volume expansion rate at a fixed stage. It can also suppress the cumulative relative stretching of the direction in which the light travels. The certified final $Z$ falls from about 1.594 to 0.742 to 0.146. The two effects have opposite impacts on the travel distance. The [asymptotic argument below](#6-why-the-reversal-is-not-an-isolated-numerical-effect) shows the relative gain can be arbitrarily large.

In the middle case $`1.015<H<1.02`$ and $Z_\infty<0.75$. At $s=24$ the travel still available is below 0.007. Hence the trailing edge at 0.999 has passed and the next leading edge at 1.995 never arrives. Throughout the entire tag passage $H-\eta\ge0.016$, so

```math
 u\ge0.016\sqrt{\Lambda/3},\qquad
 r_J=2R u^4 b_*>7.8\times10^{-9}.
```

Here we used $a^2b^2=V a$. In this range the plateau response is exactly one. For the rational response $r_J>75\epsilon$ implies $1-\chi\le1/5626$. The turns are monotone and the possible angular deficit in the pointer is at most $n\pi/(2\cdot5626)$. The wrong probability is bounded by its square. The no-tag comparison gives zero rotation at any strength. The table concerns a selected stationary receiver. Other dust observers at different positions can see different parts of the signal.

The certified enclosures use 196-bit Arb arithmetic. On a step of width $h$, bound the intermediate states by the entry boxes plus $[0,3Rh/\Lambda]$ and $[0,h\sqrt{3/\Lambda}]$. For the analytic ODE $y'=F(q,y)$ the coefficient of degree $k$ is the coefficient of degree $k-1$ in $F$ divided by $k$. Use the entry enclosure through degree 13 and bound the normalized 14th derivative by the same recursion on the full intermediate box. Horner evaluation including that remainder encloses the exit state. The 512-step enclosure overlaps a 384-step degree-12 enclosure. A separate floating calculation evolves both expansion rates in proper time and integrates the pointer through the two profiles. Neither the floating check nor the interval computation constitutes a measurement of nature.

## 5. Without accelerated expansion, turn count and memory can part ways

Take $\Lambda=0$. Null travel is unbounded for every $M\ge0$ in this family, unlike the massive paths in [Keep](../../R69/Keep/README.md).

* **Positive dust.** Since $\dot V\ge\sqrt{3MV}$, $V\ge(1+\sqrt{3M}s/2)^2$. The inequality $a\ge V^{1/3}$ first gives $\eta=O(s^{1/3})$. Then $\dot Z=R\eta/V$ is integrable at late times and $Z$ has a finite limit. The volume equation gives $V\sim3Ms^2/4$, hence $a\sim C s^{2/3}$ with $C=(3M/4)^{1/3}\exp(2Z_\infty/3)$. Thus $\eta\sim 3s^{1/3}/C$ and the time of the $`k`$th lap grows as $(Ck/3)^3$.
* **Pure beams.** Treat the encounter as a test in the resulting spacetime because there is no dust receiver in its source. Put $h=\sqrt{R/3}$. Then $VB=h$, $d(b^2)/d\eta=2h$, and $d\log a/d\eta=(h+R\eta)/(1+2h\eta)$. This yields $b^2=1+2h\eta$ and $a=e^{3h\eta/2}(1+2h\eta)^{-1/4}$. Any finite $\eta$ corresponds to finite $`s=\int_0^\eta a(r)\,dr`$, even though the wait grows exponentially in the lap count.

An unattenuated $\pi/2$ rotation at every arrival of a one-turn tag would toggle the bit forever. That rule would require the angular response to remain perfect at arbitrarily low signal strength. The bounded plateau detector eventually ceases to respond because $r_J\to0$. With positive dust $r_J\sim\text{constant}\cdot\eta^{-8}$. The rational detector's late per-lap angles are $O(k^{-16})$, so the pointer has a limit even though the same light tag keeps returning. Convergence alone does not guarantee a correct record. The limiting rotation can include many full and partial writes.

There is also a sharp family of *postulated* per-lap responses. The locally measured carrier frequency of a fixed comoving Fourier mode scales as $1/a$. With positive dust, a kick proportional to frequency to the power $\sigma>0$ has a finite total angle precisely for $\sigma>1/2$, by the $k^{-2\sigma}$ series. At and below that threshold, monotonically accumulating kicks with vanishing individual size cross arbitrarily close to every multiple of $\pi/2$ and do not give a stable parity reading. This is a comparison of response laws, independent of the particular scalar-pair detector above.

## 6. Why the reversal is not an isolated numerical effect

Keep $R>0$ fixed and let positive $\Lambda$ decrease to zero. Write $H(M,R,\Lambda)$ for the total null reach. The effect of nonzero dust changes the leading dependence on $\Lambda$.

**Positive $M$.** Reparametrize by $V$. For all nonnegative $\Lambda$ we have $\eta(V)\le(6/\sqrt{3M})(V^{1/6}-1)$ and $dZ/dV\le C_1 V^{-4/3}$, with $C_1$ independent of $\Lambda$. This gives an integrable uniform tail. On any bounded $V$ interval the smooth ODE depends continuously on $\Lambda$, so $Z_\Lambda(V)$ approaches the zero-vacuum endpoint $Z_{0,\infty}$ whenever $\Lambda\to0$ and $V\to\infty$. In the integral $H=\int_1^\infty V^{-1/3}e^{-2Z/3}dV/\dot V$, substitute $V=Mt/\Lambda$. Both extra nonnegative terms $3RV/a$ and $R^2\eta^2$ in $\dot V^2$ are lower order than $3MV$ there for every fixed $t>0$. Dropping those terms and using $Z\ge0$ gives an integrable dominator after scaling. It follows that

```math
 \lim_{\Lambda\downarrow0}\Lambda^{1/6}H(M,R,\Lambda)=
 \frac{e^{-2Z_{0,\infty}/3}}{\sqrt3\,M^{1/3}}
 \int_0^\infty\frac{t^{-5/6}}{\sqrt{1+t}}\,dt .
```

The same upper bound without the exponential shows $H\to0$ as $M\to\infty$ for fixed positive $\Lambda$. Dust cannot always extend the reach.

**Zero $M$.** Let $h_\Lambda=\sqrt{(R+\Lambda)/3}$, $Y=VB$ and $C=b^2$. Then in conformal distance
$$
 C'=2Y,\qquad Y'=\Lambda a^2 C,\qquad
 (\log a)'=(Y+R\eta)/C,\qquad Y(0)=h_\Lambda .
$$
Write $T=\log(1/\Lambda)$ in these dimensionless units. Fix any $`1/2<p<1`$ and stop at $`a_*=\Lambda^{-1/2}T^{-p}`$. Until this point or the first doubling of $Y$, we have $C\le1+4h_\Lambda\eta$. This implies $(\log a)'\ge\min(h_\Lambda,R/(4h_\Lambda))$, which is bounded away from zero for small $\Lambda$. Hence $\eta=O(T)$, $`\int a^2d\eta=O(a_*^2)`$ and $Y-h_\Lambda=O(T^{1-2p})=o(1)$. Doubling cannot occur before $`a_*`$. At the stop, $`\eta_*\to\infty`$ since the logarithmic derivative remains bounded above. On this growing interval $C=1+2h_\Lambda\eta+o(1)\eta$, so the mean logarithmic derivative tends to $R/(2\sqrt{R/3})$. Since $`\log a_*=T/2-p\log T`$, we have $`\eta_*/T\to1/\sqrt{3R}`$.

Finally, $Z$ is nondecreasing and $\dot V\ge\sqrt{3\Lambda}V$. The remaining path at the stop is at most $`\sqrt{3/\Lambda}/a_*=O(T^p)=o(T)`$. Therefore
$$
 \lim_{\Lambda\downarrow0}\frac{H(0,R,\Lambda)}{\log(1/\Lambda)}
       =\frac1{\sqrt{3R}} .
$$
For any fixed positive dust coefficient, its travel advantage relative to the pure-beam history diverges as $\Lambda$ decreases. At each fixed positive $\Lambda$ the compact equations are regular and depend continuously on $M$, so one may replace the zero-dust comparison by a sufficiently small positive dust density to keep receivers in both histories.

## 7. Interpretation and limits

The observable in this example is the winding of a pair of field contractions along one worldline. It is invisible to the stress tensor because the latter sums squared amplitudes. The metric can decide whether this winding is accessible while being identical for the two different messages. That is an explicit ambiguity in reconstructing matter from gravity alone.

The result is an existence proof within a chosen Einstein–Maxwell–dust model with a classical field and an internal quantum pointer. It assumes a compact spatial direction, initial conditions on an entire slice, independent species, a local derivative coupling, a pointer treated at the level of a normalized internal state on each material worldline, degenerate internal states and ideal isolation. It gives a covariant readout of a pre-existing classical signal. The signal does not disappear on being read and is not an arbitrary quantum relay reset to a blank state. Access to the whole field preparation or to the other clocks changes the task. The apparatus has not been physically built.

[Lean](Light.lean) checks 18 statements including component identities, energy conservation, shear, compactification, the strictly finite arrival criterion, the response bound and the ideal rotation values. [The code](check.py) encloses the numerical thresholds and tests the time trajectories independently. The Maxwell solution, variational argument, asymptotics and the interpretation of those bounds are written mathematics.
