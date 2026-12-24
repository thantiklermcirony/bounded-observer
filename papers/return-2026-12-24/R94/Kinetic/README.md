# What pressure must a measurement leave behind?

[Map](../README.md) · [Expansion](../Transport/README.md) · [Lean](Kinetic.lean) · [Log](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

Take the same decay at rest used in [R93](../../R93/Escape/README.md). Keep both photons and the massive daughter in the energy accounting at emission. Average over a dilute gas of independent events, using a large enough local volume. Ignore the creation interval, interaction energy after separation, coherent fields, gravitational gradients, transport out of the averaging volume and all other matter. Use trace pressure, one third of the trace of the spatial stress in the original source frame. Isotropy makes it the common directional pressure. The calculation is kinetic theory, conditional on the assumed particles and metric.

For a single decay set $M=m+d$, $S=E+F$ and $K=d-S$. The daughter energy is $m+K$, squared momentum $K(2m+K)$, and $`0\le K\le K_* = d^2/(2M)`$. The energy per original particle remains $M$. Each freely streaming particle contributes $|\mathbf p|^2/E_{\rm particle}$ to three times the volume-integrated trace pressure. Thus, per decay,

$$
3P=S+\frac{K(2m+K)}{m+K}
=d+\frac{mK}{m+K}.
$$

The original parent at rest had zero spatial stress. This is a positive contribution of at least $d/3$ even when the daughter does not recoil. Emission cannot be part of an exact pressureless total while all constituents are treated as free products with nonnegative kinetic pressure. This statement concerns the total and the emission epoch. If photons leave the sample, energy flux across its boundary must be included.

**Use one measured photon per event.** For unbiased sampling with calibrated source-frame mean $\mu$, $\bar K=d-2\mu$. The function $mK/(m+K)$ is concave and vanishes at zero. Its chord and its value at the mean bound the pressure from both sides,

```math
d+\frac{m\bar K}{m+K_*}\ \le\ 3\langle P\rangle\ \le\
d+\frac{m\bar K}{m+\bar K}.
```

The lower extremizer mixes endpoint recoils. The upper one fixes the recoil. Smooth unrestricted spectra can approximate these limits in the absence of constraints on their shape. Multiply by event count per proper volume for a pressure density. A whole distribution of emission ages needs a propagation kernel and cannot be read off from a present count alone.

[Independent arithmetic check](check.py) evaluates 1,500 rational ensembles including the two limiting cases. It does not derive the kinetic stress law.

The [transport calculation](../Transport/README.md) evolves the total stress. The [alternative readouts](../Readout/README.md) show why this particular release cost cannot be taken as a tax on every observation. The Lean file proves the event identity, pointwise chord and tangent inequalities with their exact remainders, and the two mean bounds for a normalized finite weighted ensemble. The kinetic interpretation and physical coupling are hypotheses.
