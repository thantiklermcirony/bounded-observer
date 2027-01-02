# Read the streams without marking the light

**R595 · A finite response time and a density trigger**

[Original preparation](../Draft-R594/Signal.md) · [Interval certificate](reach.py) · [Output](reach.txt) · [Evolution primitives](../Draft-R594/helix.py)

Reverse four streams. The energy density and pressure tensor at launch agree exactly. Later, as the gas moves through a twisting pattern of expansion, its pressure along different axes changes at different rates. The two largest pressures together carry enough information to identify all six R594 populations. We can discard the painted light stripes. We can even remove the light and adjust the initial expansion to satisfy the gravitational constraint.

The experiment here gives a **receiver specification**. It proves a signal exists over a finite time window under the stated Einstein evolution. The local sensing and filtering mechanism is an input. Implementing it in matter whose disturbed stress still lies within the error budget is a separate problem.

## 1. Two preparations, twelve possibilities

Use the helical gas of [R594](../Draft-R594/Signal.md), including gravitating unit-density resting material, $\kappa=1/3$, $s=3/4$, $k=2$ and biases

```math
 \beta\in\{-1,-1/2,-1/3,0,1/2,1\}.
```

Test both of the following choices. Here $b$ is the initial total density in counterpropagating axial null streams and $H$ is the initial mean expansion.

| Preparation | $b$ | $H$ |
|---|---:|---:|
| Original energy budget, light unmarked | $45/64$ | $9/8$ |
| No light | $0$ | $\sqrt{19}/4$ |

Both satisfy $3H^2-s^2=\kappa(9+b)$. Merely removing the light with $H$ unchanged would violate the initial constraint. Each choice of $b$ is common to all six biases in its group. No further beam energy values are covered by this test.

Measure the pressureless material's density $D$ in units of its initial value. Let $\rho$ denote the total energy density in its rest frame and $S$ the total spatial pressure matrix in a local orthonormal frame. Define two dimensionless numbers

```math
 W=\frac{\mathrm{tr}\,S}{\rho},\qquad
 J=\frac{\mathrm{tr}\,S-\lambda_{\min}(S)}{\rho}.
```

Thus $J$ adds the two largest principal pressures and divides by energy. No observer needs to choose which way is clockwise, label the axes or transport an orientation from another laboratory. A common gain on pressure and energy cancels. The reference rest frame is physical. With Einstein evolution the ratios also follow from the eigenvalues of the mixed Einstein tensor, with spacelike eigenvalues $-\kappa P_i$ and timelike eigenvalue $\kappa\rho$. Using local momentum flux and energy as the inputs requires no time or space derivatives of the signal. Inferring these quantities from the metric instead requires a curvature measurement.

The signal contains a subtlety. For $t$ near zero the transverse pressure derivatives are $-17H/2\pm(2k\beta-4s)$, directly from the geodesic equations. Sorting them removes the sign of $2k\beta-4s$. With the original light energy, both $\beta=1/2$ and $\beta=1$ therefore begin at $J=301/621$ with slope $-96/529$. The exact series in the script gives
$
 J_{1}(t)-J_{1/2}(t)=\frac{97814}{128547}t^2+O(t^3).
$
The curvature of the response in time matters to this comparison. The detector itself never estimates a derivative.

An observer takes the reading when the estimated density first falls to $0.66$. The detector need not be told the elapsed time at that event. The initial density calibration, the start of the experiment and the orientation of time are supplied.

## 2. The certificate

For $15/128\le t\le20/128$ the following bounds hold at **every** instant. The model is spatially homogeneous in its rotating frame, so the scalars have the same values at every point at that time. Neither the sensor location nor the position of a mark enters.

| Bias | $J$ with original light energy | $J$ without light |
|---:|---:|---:|
| −1 | [0.5187, 0.5246] | [0.4843, 0.4917] |
| −1/2 | [0.4995, 0.5008] | [0.4635, 0.4659] |
| −1/3 | [0.4922, 0.4938] | [0.4566, 0.4576] |
| 0 | [0.4762, 0.4810] | [0.4393, 0.4435] |
| +1/2 | [0.4522, 0.4617] | [0.4133, 0.4226] |
| +1 | [0.4691, 0.4716] | [0.4314, 0.4331] |

Throughout the same window, $W>0.6308$ with the original light energy, while $W<0.6245$ without light. Use $0.62765$ as a threshold. In the selected column, enlarge each $J$ interval by $0.002$ at both ends. Return the unique matching row, and report out of range if none matches. The minimum gaps between unenlarged intervals are $0.0046$ and $0.0059$. This suffices even if each of the two scores incurs a total absolute error up to $0.002$ independently.

There is an important failure of continuous inversion. At any fixed time in the window, $`J(+1/2)<J(+1)<J(0)`$ in either column. The solutions depend continuously on the bias over this interval of initial populations. In particular, the expanding model with nonnegative energy satisfies the constraint bound $\sum_i B_i^2\le\theta^2$ and the Raychaudhuri equation gives $\dot\theta\le0$. Positive dust keeps $\theta>0$ on finite regular intervals. The bounded expansions keep the scale factors away from zero on finite intervals, and the particle energies grow at most exponentially there. Thus the ODE continues through the times in question. By continuity at least one bias strictly between zero and $1/2$ shares the $J$ value of $+1$. The same alias exists for any common fixed positive averaging kernel supported in the window. This lookup depends on its finite menu.

## 3. Why the receiver can be slow

A nonnegative normalized time average of either score within the window stays in the same interval. A causal filter generally remembers the time before the window too. The following three independent channels work with that memory included. For $f$ equal to $D$, $W$ or $J$ use
$$
 \dot y_f=512(f-y_f)
$$
in material proper time. This is a first-order low-pass receiver with finite half-power frequency $512/(2\pi)$ cycles per model time. It has an exponential tail. It does not impose a hard frequency cutoff. Set $y_D(0)=1$, with the two initial score states anywhere in $[0,1]$.

**Trigger.** The step enclosures verify $\dot D=-\theta D<0$ and $|\dot D|<4$ until $20/128$. Hence $|y_D-D|\le4/512$ by the integrating factor formula. An additional density-channel error at most $0.002$ keeps total error below $0.01$. The exact enclosures give $D(17/128)>0.67$ and $D(20/128)<0.65$ in all twelve cases. Thus a continuous threshold crossing occurs after $17/128$ and before $20/128$. A first observed threshold violation within this interval also works if any sampling delay has been budgeted. The latest certified time $5/32$ is 37.5% earlier than R594's reading at $1/4$.

**Score channels.** Positive streams on or within the light cone obey $0\le J\le W\le1$. At the trigger the weight on the state preceding $15/128$ is at most $\exp(-512\cdot2/128)=\exp(-8)<0.0004$. The remaining response is a positive normalized average times its weight. An additional absolute error of $0.0016$ at each filtered output therefore fits the $0.002$ allowance. The same budget covers a uniformly bounded scalar input error of $0.0016$ if there is no additional output error. For simultaneous perturbations of the normalized pressure matrix by operator norm $\delta$, every ordered eigenvalue moves by at most $\delta$ by the variational principle. Thus $3\delta$ on $W$ and $2\delta$ on $J$ suffice. Taking $\delta=0.0005$ fits both input allowances.

The finite window spans $5/128$ in proper time, whereas the six-stripe construction used a combined displacement budget of $10^{-6}$ in spatial coordinates. These are different observables with different errors. The new condition removes the original position registration requirement. It replaces it with precision requirements on local stresses and density.

## 4. Verification and limitations

The [script](reach.py) pins the R594 equations by digest. It bounds all twelve trajectories with steps $1/128$ and fixed-point outward rounding. Each step encloses the solution by strict first-exit containment. It then computes five Taylor orders at the initial box and bounds the sixth-order remainder over the entire larger box. The pressure ratios are checked by polynomial inequalities using the positive energy denominator. The common volume factor cancels. With inverse squared scale factors $L_i$, reciprocal energies $u_\sigma$, gas weights $w_\sigma=2(1+\sigma\beta)$ and axial energy ratio $w$,
$$
 \rho/D=1+bw+\sum_\sigma w_\sigma u_\sigma(1+\sum_i L_i p_{\sigma i}^2),\qquad
 S_{ii}/D=\delta_{i3}bw+L_i\sum_\sigma w_\sigma u_\sigma p_{\sigma i}^2 .
$$
The checks prove which component is least throughout each of the five full time steps. They need no assumption about how the two larger components are ordered. For each sign comparison the script evaluates a Taylor enclosure of the scalar difference over the whole step, including interior extrema. The same bound on each score for arbitrary positive averages applies when each scalar is formed locally before filtering. Averaging differently oriented pressure matrices first need not preserve the signal.

Using two principal pressures is a design choice found on this model. The interval inequalities verify it on the specified alternatives. The relative twist of the prepared gas and expansion still supplies a physical reference. Reversing the gas with no twist or with equal initial transverse expansion returns the R594 sign ambiguity for these spectral readings. A pure density trigger by itself carries no such classification guarantee. There is no general claim about uncalibrated preparation errors, small particle samples, sensor heating or recoil. The filter and readout have no extra stress in these equations. Any receiver which changes that stress must be checked against the bounds anew.
