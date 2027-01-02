# A permanent count of how long a signal stayed in range

**R595 · Independent coordinate evolution and a reader with no painted stripes**

[Reproduction code](coord.py) · [Output](coord.txt) · [R594 geometry](../Draft-R594/Signal.md)

An absorption line has two edges. Between crossing the first and the second, some of the light can turn into stationary matter. The amount left behind tells us how long the light stayed in the line. In the six helical preparations that duration depends on the sign of the gas traffic. A second reaction channel can even eliminate the need to know the common line strength. Its comparison measures an average of the local volume expansion.

These conclusions use a specified ideal reaction law. The rigorous bounds in sections 2–4 only use the evolution **up to** the opening of the line and energy inequalities afterward. The separate coordinate calculation in section 1 follows the whole interaction and its aftermath numerically.

## 1. Accounting for every outgoing ray

Keep the [R594](../Draft-R594/Signal.md) coframe, light energy $b=45/64$, gravitational coupling $\kappa=1/3$, clock dust of unit initial density and all eight initial massive streams. Write $V=a_1a_2a_3$, $D=1/V$, $B_i=\dot a_i/a_i$, $w=1/a_3$ and $N=b/2$. The line opens when $w=4/5$ and closes when $w=(4/5)e^{-10^{-5}}$. The emitted product is a stationary unit mass. At each conversion the two incident axial quanta have total four-momentum $(2w,0,0,0)$ in the comoving frame. Two opposite daughter rays each take energy $w-1/2>0$, leaving the stationary mass. In particular, no net momentum goes into an unmodeled support.

Let $q$ be the surviving fraction of pairs. The comoving product mass is $M=N(1-q)$. Evolve the daughter radiation coefficient $J$ by
$$
 \dot J=N(-\dot q)(2w-1)/w,\qquad C=bq+J,\qquad
 \dot C=N\dot q/w.
$$
Then
$$
 \frac{d}{dt}(M+Cw)=-B_3 Cw .
$$
The density contribution is $(M+Cw)/V$ and the axial pressure contribution is $Cw/V$. The energy lost to expansion has to be integrated as work. A constant total comoving energy would give the wrong check. In the reference run $\dot q=-10^6 q^2$ inside the line, hence $q=1/(1+10^6(t-t_{\rm open}))$ until closing. Afterward $q$ and $C$ stay fixed. The rate is an effective constitutive choice. Ordinary local two-body density dependence is tested separately below.

**Independent method.** The floating-point solver uses proper time and two frequency events. It propagates $h_i=a_i^2$, $K_i=\dot h_i/2$ and the canonical $(z,p_z)$ for all eight representatives starting at $z=0$. The conserved transverse coordinate momenta rotate into the local frame at their actual positions. For the spatial transverse metric $G(z)$ the spatial Ricci blocks are $(-G''+G'G^{-1}G')/(2h_3)$ and $-\mathrm{tr}[(G^{-1}G')^2]/4$ because the transverse determinant is independent of $z$. The solver directly adds the stationary matter and all radiation to the stress. It also propagates the alternative formula for $C$, the gas work and the radiation work. The run checks the Hamiltonian constraint, zero net momentum, off-diagonal stress, both comoving work identities and the independent radiation coefficient at accepted integration nodes. Maximum absolute residuals stayed below $10^{-11}$ there. Three runs were repeated with RK45 to check the DOP853 results.

| Gas bias | Entry phase $\chi$ | Exit phase $\chi$ | Written mass $M$ | Axial pressure at $1/2$ | Without reaction |
|---:|---:|---:|---:|---:|---:|
| $-1$ | 0.216528683 | 0.216539055 | 0.326387223 | 0.342377 | 0.428729 |
| $-1/2$ | 0.216382631 | 0.216392977 | 0.326328805 | 0.387540 | 0.473764 |
| $-1/3$ | 0.216334001 | 0.216344338 | 0.326309317 | 0.402804 | 0.488985 |
| $0$ | 0.216236822 | 0.216247142 | 0.326270316 | 0.433643 | 0.519738 |
| $1/2$ | 0.216091257 | 0.216101551 | 0.326211758 | 0.480680 | 0.566646 |
| $1$ | 0.215945937 | 0.215956206 | 0.326153132 | 0.528643 | 0.614479 |

Here $`\chi=\int w\,dt`$. The reaction lasts about $12.84$ to $12.96$ millionths of model time. By time $1/2$ the **total** axial pressure is 13.97% to 20.14% lower than in the otherwise identical collisionless controls, and the normalized parent frequency is higher by about $0.0004184$ to $0.0004185$. Changing the stress while recording a bit can have a large later effect even when the reading window is very short. Removing either the twist or the initial transverse expansion difference erases the contrast between opposite pure inputs. These late-time numbers are numerical cross-checks.

## 2. A bound valid even while the gas and detector react

Use $y=\log((4/5)/w)$ in the line, so $\dot y=B_3$. All rates below are nonnegative and bounded, piecewise smooth in the line, and zero outside it. We allow arbitrary common profiles. The product and daughter populations must gravitate as above, and there is no negative pressure. The bounds are uniform over the allowed conversion strengths, including zero.

The opening time is bracketed in [coord.py](coord.py) by preselected rational endpoints $2\times10^{-7}$ apart. This separate check reuses the exact hash-pinned [R594 interval solver](../Draft-R594/helix.py) for the unreacted evolution only. For every case the parent frequency passes strictly from above to below $4/5$ in the unreacted bracket with strictly positive axial expansion throughout. The start of the reaction is therefore in that same bracket. The validated first-exit box in the final step encloses $B_3,V$ at entry. Monotonicity and $w\le1$ enclose $\chi$. No step of that unreacted solution **after** entry is used for the interacting evolution.

Write $[a,b_0]$ for the opening box for $B_3$ and $[u,v]$ for the volume box. Put $\theta=\sum B_i$, $\Theta=27/8$ (initial expansion), and $S=(n_1-n_2)^2/2\ge0$ in the notation of R594. The constraint, Raychaudhuri equation and axial evolution give
$$
 \theta^2-\sum_i B_i^2=S+2\kappa\rho,\qquad
 \dot\theta=-\sum_i B_i^2-\tfrac\kappa2(\rho+\textstyle\sum_i P_i),\qquad
 \dot B_3+\theta B_3=S+\kappa(P_3+(\rho-\textstyle\sum_i P_i)/2)=F .
$$
Since each stream gives $0\le\sum_i P_i\le\rho$, one has
$$
 0<\theta\le\Theta,\qquad
 0\le F\le S+\kappa\rho\le\tfrac23\Theta^2 .
$$
The first inequality uses the positive-density constraint and positive initial expansion. The final bound uses $\sum B_i^2\ge\theta^2/3$. In particular $VB_3$ is nondecreasing since its derivative is $VF$. Set $T=1/75000$ and $A_0=\Theta^2 T$. For the first $T$ of proper time after entry,
$$
 u\le V\le v/(1-\Theta T)<2,\quad
 a(1-\Theta T)\le B_3\le b_0+2A_0/3,\quad
 au\le V B_3\le b_0v+4A_0/3 .
$$
Indeed $V$ grows at most exponentially at rate $\Theta$, and $B_3$ falls no faster than an exponential decay at the same rate. The lower bound on $B_3$ exceeds $3/4$ in every opening box. Thus $y$ crosses $10^{-5}$ before $T$ and all bounds apply throughout the line. No expansion reversal can occur inside. The remaining displacement after entry during the reaction is at most $(4/5)T$. The six complete phase windows have a **minimum separation above $0.000037763$** for all allowed rates. This permits a spatially marked beam, but it is unnecessary for the next two tests.

## 3. One product, known rate scale

Take

```math
 \dot q=-\lambda(y)D^r q^2,\qquad
 Z=q_{\rm exit}^{-1}-1=\int_0^{10^{-5}}\frac{\lambda(y)}{V^r B_3}\,dy .
```

The run in section 1 has $r=0$ and line area $`A=\int\lambda\,dy=10`$. A two-stream local rate proportional to both physical number densities gives $r=1$ after dividing out the expansion and the initial number normalization. For either law the new stationary density divided by the original dust density is $N(1-q_{\rm exit})$, conserved after closing. All positions can use the same readout without striped labels or synchronizing to proper time.

With $[l_j,h_j]$ the bounds above on $V^rB_3$ for the $`j`$th bias, the written fraction $1-q_{\rm exit}$ lies in $[A/(A+h_j),A/(A+l_j)]$. The intervals for $V^rB_3$ are strictly ordered across the six cases. Consequently any common known finite positive area separates all six fractions, **even when the line shapes differ**. This statement concerns exact fractions. Near zero or saturation the separation can become arbitrarily small. For neighboring boxes the guaranteed gap $A(l_{j+1}-h_j)/[(A+h_j)(A+l_{j+1})]$ is largest at $A=\sqrt{h_j l_{j+1}}$.

| Density power $r$ | Line area | Guaranteed written fraction gap | Gap allowing independent area errors of ±0.01% |
|---:|---:|---:|---:|
| 0 | 10 | $>0.000043353$ | $>0.000030023$ |
| 0 | 0.775 | $>0.000162615$ | $>0.000112615$ |
| 1 | 10 | $>0.000061635$ | $>0.000039027$ |
| 1 | 1.5 | $>0.000136313$ | $>0.000086313$ |

The rate at which the detector captures the most particles need not be the one that best separates the answers. The last column uses the reduced area on the higher-yield side and the increased area on its neighbor. It includes the response of geometry through the uniform bounds, with all other initial data as specified.

## 4. A pair that cancels the unknown line profile

**A separate experiment.** Divide each beam equally into two distinguishable species. Only matched opposite beams react. Split the product into two equal-mass species as well. In channel 1 let the rate density be proportional to the two parent densities. In channel 2 include one more factor proportional to the local density $D$ of the conserved old dust. This models an ideal catalyst returned unchanged. The two channels share the same frequency dependence after normalizing the inputs. We are prescribing these reaction orders and the relative calibration, without deriving a particle interaction that realizes them.

For $i=1,2$ take $\dot q_i=-\lambda(y)D^i q_i^2$. Use the arithmetic mean of $q_1,q_2$ and of their losses in the equations of section 1. This is the total surviving fraction and loss because each channel starts with $N/2$ pairs. Both channels source the **same** evolving spacetime. In particular there is no comparison to a second unreacted universe.

Let $n_i^{\rm new}$ and $n^{\rm old}$ be the proper number densities of product $i$ and the old dust. Each stored fraction $f_i=2n_i^{\rm new}/(N n^{\rm old})=1-q_i$ is locally conserved after exit because both currents follow the same normal flow. Read the odds $Z_i=f_i/(1-f_i)$. For arbitrary common positive finite line area,

```math
 \boxed{\displaystyle
 \frac{Z_1}{Z_2}=\frac{\int V\,dW}{\int dW},\qquad
 dW=\frac{\lambda(y)}{V^2 B_3}\,dy .}
```

The output is an average of the local volume relative to its initial value. Its exact value still depends on the profile and the induced gravitational response. Its **classification** does not, since every possible average must lie in the corresponding volume box. The detector can classify the result without measuring the common rate, using an external clock or reading a painted stripe.

The table rounds the boxes **outward**. The final column is the independent proper-time calculation using deliberately different rate scales across the six cases.

| Bias | Lower volume | Upper volume | Constant $\lambda$ within line | Measured odds ratio in simulation |
|---|---:|---:|---:|---:|
| $-1$ | 1.9309858 | 1.9310879 | 200000 | 1.931021626 |
| $-1/2$ | 1.9301879 | 1.9302899 | 2000000 | 1.930223644 |
| $-1/3$ | 1.9299222 | 1.9300242 | 100000 | 1.929957892 |
| $0$ | 1.9293911 | 1.9294931 | 300000 | 1.929426754 |
| $1/2$ | 1.9285954 | 1.9286973 | 400000 | 1.928630967 |
| $1$ | 1.9278008 | 1.9279027 | 1000000 | 1.927836294 |

**Mismatch and readout.** Suppose the rate function in channel 2 acquires a pointwise factor between $1-e$ and $1+e$. The ratio then lies between $u/(1+e)$ and $v/[(1-\Theta T)(1-e)]$ using the unrounded boxes. The exact lower gaps exceed $0.000163835$ for perfect matching, $0.000086631$ at 20 parts per million mismatch and $0.000009426$ at 40 parts per million. At 20 parts per million, if both survival fractions lie in $[0.06,0.75]$, absolute errors at most $5\times10^{-7}$ in each fraction still allow unique classification. Indeed each odds changes relatively by at most $\epsilon=\max_q\delta/[(q-\delta)(1-q)]$ for $\delta=5\times10^{-7}$. The maximum is attained at an endpoint. A ratio changes relatively by at most $2\epsilon/(1-\epsilon)$, corresponding to an absolute shift below $0.000035$. The finite-error claim excludes near-zero or saturated signals. Exact common-profile cancellation cannot cure limited resolution there.

## 5. Limits and reproduction

The frozen product count here is a continuum record. Counting individual particles to the stated precision, spatial averaging in a finite detector, fluctuations of the calibration, finite linewidth tails, catalysis, preparation of the helical gas, generation of exact oppositely directed daughters and suppression of reverse reactions are unresolved physical assumptions. Only the stated frequency interval and rate errors are covered. The result identifies a way to store a difference using an explicitly gravitating reaction. It gives no microscopic realization or empirical certification.

Run **python -B coord.py** using the edition's Python, NumPy and SciPy. Keep the adjacent Draft-R594 folder. The script checks the SHA-256 of its interval dependency before evaluating it. Rounded floating outputs can depend on library versions. The opening boxes and all strict lower gap tests use integer interval or rational arithmetic. The later coordinate comparisons and sample twin ratios are floating-point results.

