[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Spectrum/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Two more resonant outputs

[Enumeration and projection](../../../../papers/signal-2026-12-25/Inside-R138/Spectrum/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R138/Spectrum/check.txt) · [Hamiltonian](../Clock/README.md) · [Identification proof](../Resonance/README.md)

A list of frequency balances could just be arithmetic. Here the specified Hamiltonian actually produces a nonzero mixed response at every listed balance. The calculation also gives a test using the same inputs that were used for identification.

## Look at the mixed response

Prepare two small plane waves as initial data with independent amplitudes $\epsilon,\delta$ and unit profiles $\cos(kx-\omega t)$. Use the free frequency of each field. The derivative $\partial_\epsilon\partial_\delta q$ at zero amplitude has zero initial data for a linear superposition. Its force is the negative third derivative of $V_\kappa$ applied to the two free waves. This is the usual three-wave phase matching mechanism. For a different application see [Lvov and Tabak](https://arxiv.org/abs/nlin/0105007).

The cosine product has half its coefficient in the sum harmonic. The quadratic force on that harmonic is therefore

| Output from inputs | Third derivative | Cosine source $S$ |
|---|---:|---:|
| $a$ from $r,r$ | $8g$ | $-4g$ |
| $h$ from $r,r$ | $16g$ | $-8g$ |
| $h$ from $a,r$ | $8g$ | $-4g$ |

Here $g=1/8$. At output frequency $\Omega$ and wave number $K$, project onto the term proportional to $\cos(Kx)\cos(\Omega t)$. Its response from zero data solves

$$
y''+\nu^2 y=S\cos(\Omega t),\qquad \nu^2=K^2+\text{eigenvalue of } V''(0).
$$

Use spatially uniform forcing for $K=0$. When a daughter is at rest, the difference harmonic can share the spatial wave number. Separate its frequency in the force or use input phase cycling. All modes in the roster and their products fit a periodic box of side $8\pi$ in space and time for projection of the **force**. The code also checks this projection on a 128 by 128 grid. The response itself need not be periodic.

At $\nu=\Omega$ the indicated component is $St\sin(\Omega t)/(2\Omega)$. At unequal frequencies it is $S[\cos(\Omega t)-\cos(\nu t)]/(\nu^2-\Omega^2)$, bounded by $2|S|/|\nu^2-\Omega^2|$. This is a derivative at zero input for fixed time. A secular term cannot be extrapolated to permanent growth at nonzero amplitude.

## Use the next output

Enumerating all pairs of the eleven inputs with nonzero cubic vertex, allowing either sum or difference and retaining positive-frequency free modes, gives the nine internal triples and two external outputs. A possible zero-frequency mean is outside this enumeration.

* $A_0+L_0$ gives $H_{-1}=(3,-1)$, a reflection.
* $A_2+R_2$ gives $H_2=(33/4,31/4)$, a new test. No new input state is needed.

At the new wave number the three-field solution predicts $\Omega^2=1089/16$. The example four-field model has high branches $7+2K^2$ and $15/8+3K^2/2$, neither resonant. For the same source $-1/2$, the three-field mixed response at $t=50\pi$ is −4.760. Each alternative response has magnitude below 0.043 at **all** times. This compares the stated branches with a fixed source. Unknown couplings can rescale a response, which is why free mode identification and time dependence matter.

The test excludes this particular alternate spectrum if the prediction is observed. Further hidden fields could match a larger finite roster. The measured patch was never a dynamically closed eleven-state system. These are classical weak-wave calculations in a specified continuum, with no measured particle decays.
