[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Evidence/Middle.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Do intermediate muons allow a 3.08% clock discrepancy?

**The specific deformation is under pressure from an existing beam experiment.** It changes a muon's flight time as well as its proposed decay clock. Two published timing scans probe that change. One gives a direct comparison in detector units. The other would exclude the deformation under explicit conditions on the magnet settings and timing corrections. Neither scan measures decay length.

[Original alternative](README.md) · [Offline calculation](../../../../papers/signal-2026-12-25/Inside-R138/Evidence/middle.py) · [Numerical output](../../../../papers/signal-2026-12-25/Inside-R138/Evidence/middle.txt)

## What changes

Take $z=p/(m_\mu c)$, $y=2z-3$ and $g(y)=y\max(0,1-y^2)^2$. The proposed addition to the dimensionless energy is $\epsilon\max(0,1-y^2)^3$ with $\epsilon=0.003$. Keep Hamiltonian velocity, the usual magnetic force, and the conventional electron reference. For $u=v/c$, the extra travel time on a path element is

$$
u_0=\frac{z}{\sqrt{1+z^2}},\qquad u_\epsilon=u_0-12\epsilon g(y),\qquad
d(\delta t)=\frac{ds}{c}\frac{12\epsilon g(y)}{u_0 u_\epsilon}.
$$

The timing effect changes sign at **158.49 MeV/c**, using the [NIST muon rest energy](https://physics.nist.gov/cgi-bin/cuu/Value?mmuc2mev). A timing offset common to two settings drops out. A clock change at $z=1.25$ is constrained only because this *specified function* also changes speed elsewhere.

## 1. A scan with a physical position as its input

At PSI, Cline and colleagues moved a narrow collimator across a mixed electron, muon and pion beam. The horizontal coordinate is a jaw position. Electron calorimetry checks the nominal dispersion of 7 cm per percent in momentum, and target spot positions compare the three species. This supplies a relative momentum scale independent of inverting muon timing. It assumes the magnetic optics transfer between species. [Cline et al., Phys. Rev. C 105, 055201 (2022)](https://doi.org/10.1103/PhysRevC.105.055201), [Figs. 12–14 and §V E](https://arxiv.org/pdf/2109.09508#page=16).

Subtract the radio-frequency delay relative to electrons at −60 mm from that at +60 mm. The plotted phases stay on the same branch across each scan. The table uses triangle centres and the slope of the plotted G4beamline line. [Fig. 17](https://arxiv.org/pdf/2109.09508#page=18).

| Flight-time change | Measured | Conventional simulation | Difference |
|---|---:|---:|---:|
| Muon minus electron | −398 ps | −468 ps | +69 ps |
| Pion minus electron | −731 ps | −726 ps | −6 ps |

For a representative 22 m of flight and central setting 160 MeV/c, the two jaws select fractional shifts of $\pm0.06/7$. The added muon delay contrast is **+195 ps**. Adding that to the conventional simulation gives −273 ps, missing the measurement by **126 ps**. The measured discrepancy points in the direction of the deformation and covers about a third of its nominal size. The pion comparison checks the conventional template for that species. A deformation shared by pions would require recalculating their response too.

This is an estimate at fixed trajectories. The paper gives 160 MeV/c for Figs. 12 and 14 and 23.12 m for the full channel. Fig. 17 does not independently specify the setting or exact muon path to the timing detector. Changing the setting to 150 or 170 MeV/c, the path to 20 or 24 m and the dispersion to 6.5 or 7.5 cm per percent can matter substantially. The [replay](../../../../papers/signal-2026-12-25/Inside-R138/Evidence/middle.txt) reports selected combinations. The simulation is a baseline prediction, and its errors can vary with jaw position. [Table I](https://arxiv.org/pdf/2109.09508#page=4), [§V E](https://arxiv.org/pdf/2109.09508#page=16).

## 2. A stronger conditional contrast across magnet settings

The authors describe checking times against the *set* channel momenta and also using time to infer momenta. The following comparison is valid only if the plotted settings are independent magnet controls and the ordinates are timing residuals against those settings, up to a common offset and sign. The axis label alone is ambiguous. **Discard this second comparison if the settings were fitted to the same muon flight times.** We never convert a measured muon speed to a momentum. [§V B](https://arxiv.org/pdf/2109.09508#page=12), [§V D](https://arxiv.org/pdf/2109.09508#page=15), [Fig. 16](https://arxiv.org/pdf/2109.09508#page=17).

The two extreme plotted settings are 154.80 and 171.85 MeV/c. Including both high-setting repeats, the largest absolute endpoint difference is **69 ps** rounded up. The sum of plotted statistical half-bars is under 37 ps. At the nominal settings over 22 m the deformation changes the contrast by **1,081 ps**.

For a conservative conditional calculation, suppose each contributing muon travels at least 20 m and its momentum stays within 2% of its own setting throughout. This is a stress assumption. The published ±1.5% acceptance is a width at half maximum, which gives no hard tail bound. Suppose also that the fitted timing peak shifts track positive averages of the trajectory shifts, with departures charged to a differential error budget.

The two intervals lie on opposite sides of the sign change and inside $|y|<1/\sqrt{5}$, where $g$ increases. Use the inner endpoints for the smallest $|g|$. Bound $u_0 u_\epsilon$ above by $u_{0,\max}(u_{0,\max}+0.036)$ in the low interval and $u_{0,\max}^2$ in the high interval. Integrating and averaging preserves the resulting lower bound for $0\le\epsilon\le0.003$. At the proposed amplitude the contrast changes by **at least 609 ps**.

Even allowing twice each plotted half-bar, the full deformation needs **over 466 ps** of differential correction from other sources. These include the conventional timing baseline at the actual beam momentum, magnet calibration, material losses, pion flight before decay, path variation and peak fitting. With an *assumed* 200 ps total differential budget, the inequality gives $\epsilon<0.00169$ and a deficit in $Q$ at $z=1.25$ below **1.75%** for this family. The deficit increases with amplitude because $Q=z h/u-z^2$ and, at this point, $h$ and $u$ are affine in amplitude with $h/u$ decreasing. The 200 ps choice is a sensitivity example. No confidence level follows from these summaries.

**What would settle this particular comparison?** Independent magnet settings, path and momentum distributions through the material, and the measured timing peaks before momentum fitting would allow a joint transport fit. A direct survival scan near 132 MeV/c would separately test the decay law. A narrower change confined there could escape both timing scans.

Run `python middle.py` for the offline calculation. Optionally pass a local copy of the [source PDF](https://arxiv.org/pdf/2109.09508) as the sole argument to verify the figure coordinates against its pinned bytes. The figures provide graphical measurements, so extra digits in the replay describe the calculation only.
