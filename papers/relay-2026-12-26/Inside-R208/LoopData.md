# Checking a closed path against two superconducting devices

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026**

[Guide](README.md) · [Compare curves](index.html) · [Transcribed points](Fig2.csv) · [Calculation](plate.py) · [Output](plate.txt)

The [three-contact model](Triangle.md) depends on the sign accumulated around a closed path. An open chain permits changes of basis that absorb any individual hopping sign. A closed loop retains their product. Is this distinction large enough to survive the resolution of an existing experiment?

## 1 · Source and status

Martinez, Chiu, Smitham and Houck studied two superconducting four-site loops, one with zero flux and one with $\pi$ flux. Their [published article](https://doi.org/10.1126/sciadv.adj7195) reports Aharonov–Bohm caging. We used the corrected single-particle data markers in the **upper** panels of [arXiv v2, Figure 2](https://arxiv.org/pdf/2303.02170#page=4) and the separately measured tunneling magnitudes in [Table S2](https://arxiv.org/pdf/2303.02170#page=11). We did not use the simulated curves in the lower panels.

The assignment of devices and the expected mechanism were known in advance of this analysis. This is a retrospective check of whether a single site can distinguish the two phase classes in the stated model. It does not count as a new observation of caging, a blinded prediction, a replication of the apparatus, or evidence selecting the full Bounded Observer programme over standard quantum mechanics.

## 2 · A calculation with no fitted parameters

Order the sites as left, right, top, bottom. Remove the common site energy and assume a resonant, closed, nearest-neighbor, one-excitation Hamiltonian. Absorb all phases but the loop phase into the site basis. In microseconds,

```math
 H=\begin{pmatrix}0&M\\M^\dagger&0\end{pmatrix},\qquad
 M=2\pi\begin{pmatrix}a&b\\ c&d e^{i\varphi}\end{pmatrix}.
```

| Reported flux | $a$ | $b$ | $c$ | $d$ |
|---|---:|---:|---:|---:|
| Zero | 11.879 | 11.792 | 11.587 | 11.734 |
| $\pi$ | 11.781 | 11.884 | 11.736 | 11.238 |

These are the LT, LB, RT and RB rates in MHz. The sign can be placed on any one bond by rephasing. With an initial particle on the left and a readout on the right, the even terms of the exponential give

```math
 p_R(t)=|[\cos(t\sqrt{M M^\dagger})]_{21}|^2.
```

The off-diagonal magnitude squared of $M M^\dagger$ is $(2\pi)^4(a^2 c^2+b^2 d^2+2abcd\cos\varphi)$. The data in this model cannot distinguish $\varphi$ from $-\varphi$. Equal products $ac=bd$ with $\varphi=\pi$ give an exactly dark right site. The independently measured products are unequal, so a perfect dark site is not imposed.

For each device we also recomputed the entire time series after flipping only the sign of the last hopping. No frequency, time origin, baseline, visibility or decay was adjusted.

## 3 · What survived

The common selection rule is the plotted point nearest $1/(4\bar f)$, where $\bar f$ is the arithmetic mean of that device's four measured rates. It selects about 20.93 ns on each trace.

| Device | Right population from plot | Assigned sign model | Reversed sign model | Full trace RMSE, assigned / reversed |
|---|---:|---:|---:|---:|
| Zero | 0.9331 | 0.9983 | 0.000006 | 0.0456 / 0.5016 |
| $\pi$ | 0.0298 | 0.00024 | 0.9955 | 0.0204 / 0.4687 |

All 142 visible right-site samples per device enter the root mean square errors. The assigned model's largest discrepancies are 0.1162 and 0.0393. They remain unexplained by this calculation. The late halves of both traces also favor the assigned signs. Neither the displayed decimal places nor the number of plotted points is a measure of independent statistical precision.

### What if the phase is neither zero nor pi?

Over the half of the phase circle with the **opposite sign of the cosine**, sample 1,025 equally spaced phases on the appropriate interval of length $\pi/2$ within $[0,\pi]$. The Hamiltonian difference for phase changes is at most $2\pi d|\Delta\varphi|$ in operator norm. The integral identity for two unitary evolutions bounds the probability change by $2\pi d t|\Delta\varphi|$. Enlarge the extrema by this bound at half the grid step, plus a numerical allowance of $10^{-10}$. This is a floating-point calculation with analytic interpolation control, not certified interval arithmetic.

For the first panel, the wrong half gives at most **0.449** compared with about **0.933**. For the second it gives at least **0.447** compared with about **0.030**. The observed points are therefore more than 0.41 in probability away from the entire wrong half in this model. If all combined errors relative to that family were bounded below that separation, the corresponding opposite sign would be excluded. No such complete instrumental error certificate is asserted here.

## 4 · Reproduction and limitations

The [Dryad deposit](https://doi.org/10.5061/dryad.0cfxpnw80) identifies the right site as qubit 4 and describes the readout corrections and underlying 3,000-shot averages. The archived CSV required sign-in. We used neither that CSV nor the raw shots. Our [Fig2.csv](Fig2.csv) contains a transcription of the two visible right-site traces, including plotted values at zero. The displayed figure has additional clipped paths. The parser keeps only the 142 points centered inside each experimental axis starting at time zero, in drawing order. It separates the panel traces at the horizontal reset. The pink marker centers are calibrated against the time ticks and the population ticks at zero, one half and one. A visual check identified the legend, upper panels and common time scale.

The default replay uses the transcription. To check against the paper, install pdfplumber, obtain the [arXiv v2 source PDF](https://arxiv.org/pdf/2303.02170v2) and run

~~~console
python -B plate.py --pdf /absolute/path/to/2303.02170.pdf
~~~

This checks the exact file hash, axes, grid and all values. The plotted error bars and uncertainty in the independently measured couplings were not propagated. Reported discrepancies are descriptive. The Hamiltonian comparison assumes zero detuning and no unintended edges, dissipation or pulse errors. The devices were initialized, quenched and read using laboratory procedures. They did not implement the autonomous pointer, the three-contact discrimination protocol or the general identification theorem.
