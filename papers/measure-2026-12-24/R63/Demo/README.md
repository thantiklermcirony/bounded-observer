# Three shapes, one clock

**R63 · [Open the exhibit](index.html)**  
[Gravitating experiment](../README.md) · [Reader and calibration](../Memory/README.md) · [Node replay](test.js) · [Transcript](results.txt)

Save the folder and open the HTML file locally. All artwork and computation are embedded. Choose an internal surface with the top buttons and try the phase gain and x-axis bias settings. Keyboard users can tab between controls and move the slider with arrow keys. The bars and dial have numerical counterparts. No network connection or installation is needed to open the exhibit.

## Three experiments on the display

1. **Balanced, 1×.** The three alternatives start with equal geometry, expansion and total stress in this matched construction. The final phase of a three-level quantum system distinguishes the alternatives. The rounded inputs give over 99.999% correct on every row. The three drawings illustrate the local curvature sign of the internal controls.
2. **Balanced, 0× and 2×.** At the formal zero-gain limit every input produces the flat label with certainty. At 2× the two curved alternatives largely exchange labels. The phase wraps. More energy alone cannot guarantee the same decoding convention works.
3. **Try biased flat.** At gain 1× and $d_x=-0.15$, a flat trial gives the hyperbolic label with probability approximately $0.995676$. The comparison button switches to the balanced hyperbolic trial. The two displayed phases are close, but different. The exact degeneracy occurs at an intermediate bias.

The table applies one gain and one bias to every input. Rows are conditional probabilities of a reported label **given** an input. The average correct rate weights the three inputs equally and uses the stated labels without recalibration. A permutation of three reliable labels could be relearned if the bias and calibration were known. An unknown bias that exactly reproduces a phase presents a different problem.

## What is calculated here

In the homogeneous model $u=\log(a_x/a_y)$ measures a difference in stretch and $V$ is volume normalized to one initially. The coupling vanishes when $V$ reaches two. The accumulated response is

```math
 I=\int_{t_i}^{t_{V=2}}(2-V)^3u\,dt .
```

The exhibit uses the following rounded values for the $\epsilon=1$ runs. The entries in this table are $10^7 I$.

| Bias $d_x$ | $K=-1$ | $K=0$ | $K=+1$ |
|---|---:|---:|---:|
| $0$ | 3.835880859 | 0 | −3.844377909 |
| $-0.15$ | 7.822118144 | 3.987896982 | 0.145184654 |
| $+0.15$ | −0.150356317 | −3.987896915 | −7.833940449 |

The reader's mean energy and pressure are part of the background evolution used to compute these responses. The exhibit does not integrate the coupled equations. It varies the phase scale at fixed response according to the supplied model. With gain $g$, the phase is $\varphi=\Omega I$, $`\Omega=5\,454\,000\,g`$. The displayed energy is the initial material energy per cell, $16\Omega\hbar_{\rm eff}$ including rest energy, in the experiment's units for $L=1/16$. It is neither dissipated energy per read nor a bound for arbitrary readers. At zero gain the formula gives the limiting signal, without asserting a physical cell with zero volume.

Up to a common phase the equal-weight components carry phases $n\varphi$, $n=-1,0,1$. For reported label $k=-1,0,1$ the amplitude is
$$
 \frac13\sum_{n=-1}^1 e^{in(\varphi+2\pi k/3)}
   =\frac{1+2\cos(\varphi+2\pi k/3)}{3}.
$$
The three squared magnitudes sum to one by orthogonality of the three Fourier vectors. The dial's white marker runs counterclockwise for positive phase. The arc shows the fractional turn, the center shows the full accumulated phase and the three outer color bands locate the nearest ideal label. The angular markers are at $+120^\circ$, $0^\circ$ and $-120^\circ$ respectively. The readout uses the exact probability formula before rounding. The values here are simulations, not measured data or evidence for one particular control surface.

## Why the bias matters

The balanced flat integral vanishes, while the biased flat value at $d_x=-0.15$ exceeds the balanced hyperbolic value by $0.152016123\times10^{-7}$. Under continuous dependence of the active solution and the doubled-volume event on bias, the intermediate value theorem gives some bias strictly between $-0.15$ and zero with exactly the same integral as the balanced hyperbolic preparation. This reproduces the entire phase state for the same gain. **Even a sweep of gains cannot separate this pair from the integral alone.** A separately measured bias, another observable or a different excitation could change that conclusion. The discrete presets do not interpolate the underlying dynamics or locate the exact crossing.

The z-axis statement in the exhibit uses the accompanying calculation for $d_x=0$, $|d_z|\le0.15$ and $g=1$. It is a bound preserving the x–y symmetry. The exhibit does not invent a pointwise z-axis curve or extrapolate the bound to other gains.

## Reproduction

Run `node test.js` in this directory. The test executes the HTML's script in a simulated document. Across all 2,001 slider settings, three bias choices and three inputs, it compares the probabilities to a direct complex sum and checks normalization, periodicity and energy scaling. It also checks the balanced and biased classifications and exercises the controls, dial and table. It does not independently validate the supplied integrals, the interval claim for z bias or a browser's visual layout.
