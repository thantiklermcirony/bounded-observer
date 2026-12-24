# The recoil calibrates the clock ratio

[Map](../README.md) · [Angular reconstruction](../Ring/README.md) · [Inertia](../Inertia/README.md) · [Finite mechanisms](../Probes/README.md) · [Lean](Bridge.lean) · [Log](Lean-log.txt) · [Blind trials](check.py) · [Results](results.txt)

**One unknown common amplitude and one unknown common polarization rotation per event can be eliminated.** With two tagged transitions to the same daughter, their proper gap ratio follows from the reconstructed gravitational angular patterns without a supplied distance or mass scale. This is an exact inverse in the classical leading-memory model. The [quantum](../Quantum/README.md) and [instrument](../Noise/README.md) analyses sharply limit its physical application.

## 1. Take the source scale out

Suppose each of the [ring readings](../Ring/README.md) of one event shares a nonzero complex multiplier $C$. Its modulus includes the unknown strain prefactor and its phase can include a common rotation of polarization axes. This is a restricted nuisance model. Relative station gains, time dependence and independent angular errors are different.

Scaling the rational function leaves its poles fixed. The two photon directions are unchanged. The absolute values inferred from the residues are $\tilde x=|C|x,\ \tilde y=|C|y$ in parent-normalized units. If their reconstructed unit directions are $\mathbf n_1,\mathbf n_2$, four-momentum conservation fixes the scaled recoil momentum,

$$
\widetilde{\mathbf p}=-(\tilde x\mathbf n_1+\tilde y\mathbf n_2).
$$

The two poles $w_\pm$ from the massive leg also give a speed. With daughter energy $z$ and transverse momentum magnitude $p$, their radii are $(z\pm\sqrt{z^2-p^2})/p$. Therefore

```math
v_\perp=\frac{2}{|w_+|+|w_-|}=\frac pz,\qquad
\tilde z=\frac{|\widetilde{\mathbf p}_\perp|}{v_\perp},\qquad
\tilde M=\tilde x+\tilde y+\tilde z=|C|.
```

The physical daughter-to-parent mass ratio is now

$$
\rho=\frac{\sqrt{\tilde z^2-|\widetilde{\mathbf p}|^2}}{\tilde M}.
$$

The absolute mass and the distance still trade against one another. The argument fails when the transverse recoil vanishes or the pole separation and residue assignments are unreliable. It assumes a parent rest frame known in advance. Contrary to a simple energy measurement, the angular network is providing a simultaneous velocity measurement.

## 2. Two events, two independent gains

Suppose the daughter has the same mass $m$ in two independently prepared transitions of gaps $a,b$. The measured fractions $\rho_a=m/(m+a)$ and $\rho_b=m/(m+b)$ give

$$
\boxed{\frac{a}{b}=\frac{1/\rho_a-1}{1/\rho_b-1}.}
$$

Under the [finite exchange model](../Inertia/README.md), as in the [R93 relative rotor](../History/index.html#R93), the chosen gaps are $12\lambda J_0$ and $8J_0$ for a common scale $J_0>0$. Hence the ratio is $3\lambda/2$. The proposed calibrations yield 1.5 and 4.5. Allowing a different central stiffness can yield 3. No source label can be inferred from these ratios alone. A proposed identification needs an independent preparation or tag and evidence for the common daughter.

In the [blind replay](results.txt), the forward generator selects an offset mass, a kinematically valid photon split, a rotation, and separate complex gains. The inverse takes eleven complex values per event plus known viewing directions. A second run uses the same events with the eight-station octagon reconstruction. Both runs use only the modulus of the residues and the recoil speed to fix the scale after choosing the poles. It does not consult a table of candidate spectra. In each run all 600 pairs of events across three possible inertia ratios recovered their respective gap ratios to within $10^{-5}$ in the noiseless test. Residuals grow when $\rho$ is close to one. This is an internal consistency test on simulated signals.

The formal chain uses the [R93 spectral source](../Pair/Pair.lean) with its [original prerequisite](../Escape/Escape.lean), both extracted without changes and rebuilt. The new statements prove the speed identity, cancellation of a common gain, the two-event inversion and its composition with the specified gaps. [Probes](../Probes/README.md) gives a finite implementation of the same energy differences. The full physical inference, including knowing the geometry and detecting the step, remains conditional.
