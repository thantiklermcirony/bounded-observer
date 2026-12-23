# One record, two futures

[Open the interactive exhibit](index.html) · [Write proof](../Writer.md) · [Readout proof](../Volume.md) · [Node checks](test.js) · [Transcript](results.txt)

Open the downloaded HTML directly in a current browser. All styles, code and calculations are inside the file. No server or network connection is required.

## Three things to try

1. Reverse the input sign and replay the write. The two integrated momenta change sign together and sum to zero. The same calculation applies to both backgrounds because the means have no transverse dependence.
2. Disable the gate. The initial pulse still travels, but the blank memory receives no momentum and carries no sign information.
3. On the second timeline switch between log stretch and the readout ratio. The winding curve for the ratio can **fall before it rises**. An early measurement cannot establish its eventual trend.

The two controls have independent times. The first ends at area time 1.22, shortly after the write closes at 1.16. The second covers area times 2 to 128. The percentages below the plots describe the limit of one memory-only measurement in a laboratory of fixed proper dimensions. They never estimate success at the selected finite time.

## Calculation

The first panel computes the signal and memory **means** with the transverse-constant equations of [Writer §2](../Writer.md). Distances are periodic on the unit circle. For $`0<u<1`$ use $p(u)=1/(1+\exp(1/u-1/(1-u)))$ with constant extensions 0 and 1. With distance $r$ from the station, the launch lobe is $p((r-0.04)/0.01)p((0.11-r)/0.01)$. Subtract its half-period translate and multiply by the chosen sign. The coupling weight is

```math
 \lambda=100p((0.01-|t-1.15|)/0.005)\,p((0.02-r)/0.01).
```

This realizes the specified smooth plateaus on the given background. Switching the gate off sets the coefficient to zero.

Use 1,000 periodic sites with spacing 0.001 and step 0.0005. Store momenta $`P=t\,\partial_t\phi`$. Each half kick adds half a step times $t$ times the centered spatial Laplacian plus the signed interaction inside the same parentheses. The two interaction kicks have equal magnitude and opposite signs. Between them drift each position by $P\log((t+\Delta t)/t)$. The second kick uses the advanced time and fields. Store one frame per 0.001 area time. The visible momentum values are spatial averages, with no gain applied. The display multiplies only the memory **position curve** by 40.

The second panel integrates the radial mode equations and stress integrals of [Writer §1](../Writer.md) by fourth-order Runge–Kutta with step 0.005. The marker is first integrated backwards to launch, where its accumulated integral is reset. The graph uses nearest calculated samples on a logarithmic time grid. It displays $A=\log a$ or $A/[t\log^2(t/1.16)]$. The reported extents use unit proper sides and are calculated in logarithms to avoid overflow. The classical background is prescribed independently of the test fields.

The late success bounds rely on the [three-dimensional quantum argument](../Volume.md), the specified Gaussian preparation at $\eta=10^{-8}$, equal priors and access to absolute memory-field values. The displayed PDE has no stochastic fluctuations. It cannot prove or estimate those quantum probabilities.

## Reproduction

Run `node test.js` from this directory with Node 22 or later. The script executes the embedded scripts using only Node built-ins. It checks conservation and sign reversal at all saved frames, the disabled gate, a continuum comparison before the gate, resolution changes for the wave and background calculations, the common launch and marker data, both playback timers, all 822 slider positions and the controls. It uses a minimal simulated DOM. It does not test browser rendering. The [recorded output](results.txt) is a numerical diagnostic, without certified discretization error bars.
