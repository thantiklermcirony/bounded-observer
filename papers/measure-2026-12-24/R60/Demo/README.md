# Two arrivals · offline exhibit

[Open the exhibit](index.html) · [Energy proof](../Work.md) · [Wave and receiver proof](../Collect/README.md) · [Node checks](test.js) · [Transcript](results.txt)

Open `index.html` locally in a browser. The page runs from one file, without a server, downloads or external code. Playback starts only on request. The time slider and four jump buttons also work without animation.

1. Visit the two arrivals. The near wave contributes $+1/2$ and the far wave contributes $-1/2$ for positive unit input. The calibrated receiver subtracts their samples. Reverse the input to reverse both signs.
2. Double the gain. The loop switch energy limit quadruples and the bound on added decision variance falls by a factor of four. At zero gain the probe has no message. Dividing its output by the gain would then be undefined.
3. Vary the delay. The winding graph shows the large-delay energy formula on a logarithmic vertical scale. The best decision in a fixed proper box still tends to chance in that background. The time slider $s$ follows the local propagation. The delay $H=\log(\tau/T)$ locates the pulse in the expanding background.

## Quantities displayed

**Numerical wave.** The upper trace is the signed transverse center slice of the flat retarded response for the [wider collector switch](../Collect/README.md). Choose the two lateral cutoffs equal to one through $|X_1|,|X_3|\le4.5$ and zero beyond five, so their edges cannot influence this slice for $0\le s\le4$. The positive transverse plateau ranges from 1.3 to 2.7 with smooth logistic transitions in $(1.2,1.3)$ and $(2.7,2.8)$ and an odd reflected negative plateau. The pulse is proportional to $\exp(-1/(1-u^2))$ on $|u|<1$, zero elsewhere, with $u=(v+1/16)/0.055$. The script normalizes 48 midpoint weights and evaluates

```math
 W(s,x)=\tfrac12\int p(v)\,[h_2(x+s-v)+h_2(x-s+v)]\,dv .
```

The graph uses 645 points. The readout at $x=1$ shows the instantaneous coefficient $gW$ with selected sign. This is a response calculation. It omits fluctuations and the array's own retarded field. The two whole temporal windows lie on constant plateaus, so the corresponding normalized averages equal the displayed half-signals. The full model subtracts the calibrated array response before making a decision.

**Loop limits.** The switch energy is displayed in units $C_P E_h$ with the actual second moments and unit shape energy left symbolic. The calibrated added variance is below $1.91\eta/g^2$, rounded upward in units of $\eta$. For positive gain the decision error bound uses
$$
 z=\frac{8.54}{\sqrt{2.88+1.91/g^2}},
 \qquad \Pr(\text{error})\le\frac{\exp(-z^2/2)}{z\sqrt{2\pi}}.
$$
The displayed bound uses three significant digits rounded upward. The inputs are the collector's proved inequalities for the fixed $\eta=10^{-8}$ example. The switch energy omits the separately bounded collector contribution.

**Winding limit.** The plotted quantity is $g^2 T e^H/(4\pi H^2)$ with $T=1.16$. For fixed $g>0$ the ratio of the exact switch energy in units $\eta E_h$ to this expression tends to one as $H$ tends to infinity. The plot supplies no finite-time error guarantee. The two energy displays use different normalizations. None of the numbers are observations.

## Verification

Run `node test.js` with Node and no packages. The test executes the embedded script against a small DOM stand-in. It checks shape symmetry, both plateaus across the aperture, a 48 versus 480 node comparison, all 1,377 gain-delay combinations, playback and controls. The sampled quadrature difference is a convergence check. The script does not verify browser layout or formalize the wave proof.
