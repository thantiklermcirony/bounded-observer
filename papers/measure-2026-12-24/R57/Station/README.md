# A falling receiver can read the sign

**R57 · A measurement in the charge-balanced one-field solution**  
[Exact solution, section 4](../Load/README.md) · [Move time forward](../Load/index.html) · [Rational bounds](check.py) · [Numbers](results.txt)

Start a freely falling station halfway between the first two pulses. Start its clock at launch. It can read a sign by watching how a small cloud of other falling particles changes shape. The station needs no access to the source, average density, coordinate time after launch or scalar field values. This particular receiver uses a local clock and relative displacement readings.

| Quantity | Plus | Minus |
|---|---:|---:|
| Spacetime Ricci scalar in the read window | below −0.13 | above 0.18 |
| Focusing along the station's worldline | above 0.14 | below 0.007 |
| Estimate from three snapshots including stated errors | above 0.122 | below 0.025 |

The classification threshold for the last row is **0.07**. These dimensionless numbers use the length and time units of the [pulse solution](../Load/README.md). The launch slice has the same metric, expansion tensor, stress and integrated shift charge for both signs. The initial scalar velocity profiles differ outside the station. The construction assumes Einstein dynamics, a specified initial preparation and negligible probe backreaction. It is a test of observability in that world.

## 1. Establish a window in proper time

Use $ds^2=e^{2A}(-dt^2+dx^2)+t(dy^2+dz^2)$, one scalar $w$ and the balanced packets of section 4. Through $1\le t\le1.30$ and $|x-1/4|\le0.005$, the extra compensating packet is outside the backward cones. So we can use the first two pulses alone in all the following wave bounds. Their parity forces $A_x(t,1/4)=0$ throughout this interval. The metric equation integrates on vertical lines, so the same causal restriction applies to $A$.

Write $`\psi=\sqrt t\,w`$, $`P=\sqrt t\,w_t`$, $`G=\sqrt t\,w_x`$. Put $D=0.30$, $M=D/(1-D^2/8)$, $E=DM/4$, $B=E+M/2$. From the integral equation for $\psi$ with duration $D$, at either sign
$$
 \left|P-\tfrac12(H_R+H_L)\right|\le B<0.176,\qquad
 \left|G-\tfrac12(H_R-H_L)\right|\le E<0.023 .
$$
Here $H_R,H_L$ are the launch velocities at the two endpoints of the backward light interval for the uncorrected two pulses. They are bounded by one. The vector of the two half combinations has length at most one. Thus $\sqrt{P^2+G^2}\le1+\sqrt{B^2+E^2}<1.18$. We obtain
$$
 A_x=PG,\quad A_t=(P^2+G^2)/2-1/(4t),\qquad
 |A_x|<0.7,\quad -1/(4t)\le A_t<0.6 .
$$
The initial bump has derivative bounded by 10, by maximizing $40z(1-z^2)^3$ on $[0,1]$. Apply the same wave bounds to the spatial derivative. Then $|P_x|\le10(1+B)$, $|G_x|\le10(1+E)$ and $|A_{xx}|\le20(1+B)(1+E)<25$.

A falling station with zero transverse velocities and longitudinal rapidity $\eta$ obeys
$$
 dx/dt=v=\tanh\eta,\quad d\eta/dt=-A_x-v A_t,\qquad
 d\tau/dt=e^A/\cosh\eta .
$$
These follow from the time and longitudinal geodesic equations and unit timelike normalization. Start at $|x(1)-1/4|\le0.0004$, $|\eta(1)|\le0.0008$, $\tau(1)=0$. As long as the station remains in the tube, the upper right derivative of $5|x-1/4|+|\eta|$ is bounded by 5.6 times itself, using reflection and the bound on $A_{xx}$. Thus through $t=1.30$ it is at most $0.0028 e^{1.68}<0.02$. This prevents a first exit. In particular $|v|<0.02$, $\cosh\eta<1/0.98$.

The bounds $-\ln(t)/4\le A\le0.6(t-1)$ give
$$
 \tau(1.20)\le0.20/(1-0.12)<0.24,\quad
 \tau(1.30)\ge0.30(1-0.075)(0.98)>0.26 .
$$
Every read between proper times **0.24 and 0.26** is therefore inside the coordinate window $1.20\le t\le1.30$. This conversion accounts for the different evolution of the two geometries. Identical coordinate time alone would not do so.

## 2. Curvature and focusing are distinct readings

The backward endpoints now lie within $0.055$ of their respective peaks. Each launch magnitude is at least $p=(1-25(0.055)^2)^4>0.72$. Take $L=(1-2(0.6)D)/(1+D)$, so $1\ge e^{-2A}/t\ge L$. Since $R=e^{-2A}(G^2-P^2)/t$, the negative of the plus curvature is bounded below by $L[(p-B)^2-((1-p)/2+E)^2]>0.13$. The minus curvature is bounded below by $L[(p-E)^2-((1-p)/2+B)^2]>0.18$. An ideal scalar curvature read at $\tau=0.25$ allows timing error $0.01$ and curvature error $0.1$ simultaneously.

There is a simpler local measurement. If $u$ is the station four-velocity, the focusing term is

```math
 T=R_{\mu\nu}u^\mu u^\nu=(uw)^2
 =\frac{e^{-2A}}t\cosh^2\eta\,(P+vG)^2 .
```

For plus, $P\ge p-B$ so $T\ge L[p-B-0.02(1+E)]^2>0.14$. In the minus branch $P$ vanishes by odd reflection at the center. Thus $|P|\le10(1+B)(0.005)<0.059$ in the tube and $T\le[(0.059+0.02(1+E))/0.98]^2<0.007$. Both branches have $0\le T<1.5$. No negative local energy is being measured. A difference in the sign of the spacetime scalar curvature and a difference in the focusing of falling observers are two consequences of the same preparation.

## 3. Replace a curvature reading with positions at three times

Use a parallel orthonormal rest frame along the station, with two axes in the symmetry plane. The unit vectors $t^{-1/2}\partial_y,t^{-1/2}\partial_z$ are parallel along this worldline. The single longitudinal unit vector in the base orthogonal to $u$ is parallel as well. Reflection and transverse symmetry make the tidal matrix diagonal with eigenvalues $E_1,E_2,E_3$ and trace $T$. The sign convention for geodesic deviation is $\ddot j_i=-E_i j_i$ with dots denoting station proper time.

Transverse translations give exact Jacobi fields of length $\sqrt t$. Thus
$$
 E_2=E_3=\frac{\dot t^2}{4t^2}-\frac{\ddot t}{2t},\qquad
 E_1=T-2 E_2 .
$$
From $\dot t=e^{-A}\cosh\eta$ we get $\ddot t=-\dot t^2[(1+v^2)A_t+2v A_x]$. Therefore $\dot t^2<1.2$, $|\ddot t|<0.76$, $|E_2|<0.7$, $|E_i|<3$ for all three axes.

At proper time 0.24 initialize **new** independent separation vectors with $j_i(0)=1$ in units of their own initial lengths and $\dot j_i(0)=0$. Let $s$ be elapsed proper time since release and $d=0.01$. At $s=0,d,2d$ measure the three projected separation ratios. Form
$$
 \widehat T=-\sum_{i=1}^3\frac{j_i(2d)-2j_i(d)+j_i(0)}{d^2}.
$$
Each negative second difference is the average of $E_i j_i$ with a triangular nonnegative weight of integral one, by integration twice. No estimate of a third time derivative is needed. The integral equation for $j_i$ gives
$$
 \sup|j_i-1|\le \frac{3(2d)^2}{2-3(2d)^2}.
$$
Thus the error of the sum relative to a weighted average of $T$ is below $0.006$. Separate errors up to $10^{-7}$ in each normalized separation reading contribute at most $12(10^{-7})/d^2=0.012$. This proves the table. The three-snapshot result assumes the given equally spaced times. The timing allowance on the individual Ricci reading is a different test.

**Physical price.** This calculation uses ideal geodesic deviation and a precisely initialized cloud. For smooth data and a smooth frame, normalized displacements of sufficiently close test worldlines converge to these Jacobi readings over a compact time interval by differentiability of the geodesic flow. One may split the $10^{-7}$ allowance between that approximation and measurement error. We have no certified finite baseline, mass budget, readout latency, clock jitter budget for the second differences or autonomous quantum detector. A recorded experimental signal would require these.

## 4. Local meaning of the later comparison

For any longitudinal timelike path, the ratio $J$ of infinitesimal transverse Killing separations to their launch separation is $\sqrt t$. It is an initially calibrated, comoving ruler. The transverse sectional curvature is
$$
 K_{yz}=R_{\hat y\hat z\hat y\hat z}=\frac{e^{-2A}}{4t^2}.
$$
This follows from zero intrinsic curvature of the slice and equal transverse expansion rates, or directly from the metric. Thus $t=J^2$, $r=2\sqrt{K_{yz}}=e^{-A}/t$ and $A=-\ln(rt)$. This supplies a local interpretation of the variables in the [delayed test](../Late/README.md) with the aid of an initial length record and identification of the symmetry directions. It does not turn an arbitrary moving observer into a fixed-coordinate station. The temporal average there needs the prescribed path. The all-position bound does not. The slope of $A$ with respect to orbit area is a logarithmic metric growth rate. It is distinct from the local expansion per unit proper time.

## 5. A persistent reading without measuring an exponentially slow rate

At late times consider a longitudinal geodesic launched with $|\eta(1)|<0.02$. For the charge-balanced data with the specified polynomial bumps, it obeys
$$
 \boxed{\displaystyle\lim_{\tau\to\infty}\frac{\ln\tau}{J^2}=S_\sigma}.
$$
Here $\tau$ is proper time in launch units and $S_\sigma$ is the slope in the [late-time proof](../Late/README.md). The signal survives in a comparison of two readings made along that observer's path. This is useful because the absolute rate of transverse expansion goes to zero for both signs.

**Velocity bound.** In the notation of that proof, $u=\sqrt t(w-\mu\ln t)$ has $|u|\le\sqrt{e/12}<0.25$ and $\mu<0.163$. At launch $|u_t\pm u_x|\le4+\mu$. The transport equation with forcing $-u/(4t^2)$ bounds both combinations by $4+\mu+0.25/4$ for all time. Therefore $|\sqrt t(w_t\pm w_x)|<4.6$, including the mean and derivative of the rescaling. It follows that
$$
 0\le B_0=\frac t2(w_t^2+w_x^2)<12,\qquad
 |A_x|\le B_0,\qquad A_t=B_0-\frac1{4t}.
$$
The geodesic equation from section 1 gives $d|\eta|/dt\le B_0(1-|\tanh\eta|)+1/(4t)$ in upper derivatives. With $Z=e^{2|\eta|}$, this implies $Z'\le48+Z/(2t)$. Integrate after division by $\sqrt t$ to obtain $Z\le\sqrt t[Z(1)+96(\sqrt t-1)]\le100 t$. Thus $1\le\cosh\eta\le10\sqrt t$. The bound also prevents a finite-$`t`$ loss of this geodesic.

**Comparison with a carried clock.** The late-time bounds give $|A(t,x)-S_\sigma t+e/2-\beta\ln t|<0.2$ uniformly for $t\ge1$, with $e/2<0.347$, $-1/4<\beta<0$ and $`0.34<S_\sigma<0.347`$. Integrate $d\tau/dt=e^A/\cosh\eta$. For the lower bound use only the last unit interval and for the upper bound integrate the exponential. At $t\ge2$,
$$
 \frac{\exp(S_\sigma t-0.347-0.347-0.2)}{10t^{3/4}}
 \le \tau(t)\le\frac{\exp(S_\sigma t+0.2)}{0.34}.
$$
Thus $\tau$ diverges and $|\ln\tau-S_\sigma t|\le3.2+0.75\ln t$. Since $J^2=t$, the limit follows. This proof uses no fixed-$`x`$ time average.

**A finite precision guarantee.** Suppose at a reading $\widehat\tau/\tau$ is between $1/2$ and $2$, and $\widehat{J^2}$ has relative error at most $0.00005$. When $\widehat{J^2}\ge200010$, actual $t\ge200000$. Then
$$
 \left|\frac{\ln\widehat\tau}{\widehat{J^2}}-S_\sigma\right|
 \le\frac{(4+0.75\ln t)/t+0.347(0.00005)}{1-0.00005}<0.000084 .
$$
The right side decreases thereafter. The threshold $0.34592$ separates the cases, since both true margins exceed $0.000092$. This estimate uses fixed relative precision. It requires immense duration, a reliable initial scale record and enough dynamic range to represent the growing readings. Neither finite observer survival for arbitrarily long times nor the feasibility of this measurement has been proved.
