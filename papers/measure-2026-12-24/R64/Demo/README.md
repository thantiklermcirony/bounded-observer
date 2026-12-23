# Equal loads, different records

**R64 · [Open the offline exhibit](index.html)**  
[Overview](../README.md) · [Return theorem](../Return.md) · [Node checks](test.js) · [Transcript](results.txt)

Open the HTML file in a browser. It contains the drawings and calculations. No server, network or external library is required. Use the keyboard to tab between controls, then use arrow keys on sliders. The volume animation starts only when requested. The jump buttons let you inspect the same events without animation.

## Three things to try

1. **A crossing and a return are different.** Visit the first peak, the crossing and the second peak. The three boxes exchange axis roles. At the crossing, their proportions coincide while they are still moving. At return both the relative displacements and velocities vanish.
2. **A perfectly legible record can be wrong.** Choose calibrated hyperbolic, then press *Try false UHL*. A flat model with a phase offset of $-120^\circ$ has exactly the same three limiting phases as the calibrated hyperbolic model. No measurement of this final limiting memory alone separates the two. UHL denotes the Universal Hyperbolic Law specialization.
3. **Weakening the launch costs volume.** Move the lower slider one step to halve $\epsilon$. The required ratio of initial coordinate volume to action unit increases sixteenfold. This slider changes the resource calculation only.

## What the drawings represent

The left panel shows engineered **flat, unbiased reference** paths. The right panel separately predicts the limiting label at doubled volume, regardless of where the left-hand replay is paused. No interim probabilities or finite-strength success rates are inferred.

Write $s=V-1$, where $V$ is the volume relative to the initial value. The rounded path constants are

```math
 z=s^4(1-s)^4(s-c),\quad c=0.46179257768758751,\qquad
 (\ell_{-1},\ell_0,\ell_1)=(a+t,-t,-a),\quad a=1/32,\quad t=3.2397412\,10^{-7}.
```

Rotate this triple cyclically so the first coefficient is $\ell_j$ on level $j$. Multiplying by $z$ gives the three trace-free log stretches $x_i$ of that level. The first-axis graph shows the actual log stretches in millionths. The boxes instead use side lengths $\exp(18000 x_i)$, with the common cosmological expansion factored out. Thus their product is one even under magnification. The dashed outline marks equal side lengths. The two interior turning points solve $9s^2-(5+8c)s+4c=0$. At $s=c$ the derivative of $z$ is strictly positive.

The reference paths are permutations of one another. Their reference actions agree, and the material's second derivatives are chosen to make the limiting quantum widths match as well. The small curvature response then leaves a relative phase when divided by the decreasing action scale. The exact calibration uses the moment conditions in [Return §§3–6](../Return.md). The rounded shape drawing alone does not prove interference or accuracy.

## Read and cost conventions

The three candidate internal Gaussian curvatures are $K=-1,0,+1$. An error $\delta$ in radians per level produces the limiting phase $j(2\pi K/3+\delta)$, measured relative to $j=0$. The dials display angles in degrees modulo a full turn. The probability of reading label $k$ in the stated Fourier basis is
$$
 \left|\frac13\sum_{j=-1}^1 e^{ij(2\pi(K-k)/3+\delta)}\right|^2
 =\left[\frac{1+2\cos(2\pi(K-k)/3+\delta)}3\right]^2 .
$$
The phase setting represents a differential generator error of order $h$. For example $-hj\delta\rho(V)$ with integral of $\rho$ equal to one contributes exactly this offset. This is a distinct error from the specific smooth material bias canceled to leading order by the design.

Here $h=\hbar_{\rm eff}/\mathcal V$, where $\mathcal V$ is the initial coordinate volume. It differs from the relative volume $V$ used for playback. The design scale is

```math
 \mathcal V/\hbar_{\rm eff}\simeq15\,955\,893.48345/\epsilon^4 .
```

The scale slider illustrates this formula, including values of $\epsilon$ where the weak-limit approximation need not be accurate. Admissible winding counts and the physical action scale constrain realization on a torus. The calculation does not describe a single finite laboratory or an observed probability.

The illustrated quartic path fails the local [sound test](../Sound/README.md). The second cost uses the repaired sixth-order path with common stiffness $1/256$ and recalibrated coefficient $`13\,310\,441\,242.1`$. The cubes always illustrate the original path.

## Replay

Run `node test.js` in this folder. The script tests every volume slider position and every combination of curvature label and integer phase offset. It independently sums the complex amplitudes and integrates the calibration moments by fourth-order Runge–Kutta with the rounded path. It also exercises playback, the crossing and return controls, the deliberate misreading and the cost slider in a simulated document. These floating-point checks do not replace the paper's interval enclosures or validate browser layout.
