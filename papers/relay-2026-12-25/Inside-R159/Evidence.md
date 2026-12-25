# What a published momentum scan can distinguish

**R159 · Reanalysis of a lattice simulation and a proposed precision test**

[Offline calculation](evidence.py) · [Saved transcript](evidence.txt) · [Source, Figure 3 on page 8](https://arxiv.org/pdf/hep-lat/0405002#page=8) · [Earlier three-level argument](https://github.com/thantiklermcirony/bounded-observer/blob/fe50a754a60faf9ef3d9f058de240fd18efdd2d6/papers/relay-2026-12-25/Inside-R157/Motion.md)

Six series, four momentum settings, 24 plotted intervals. Can they tell us whether the ratio of two energy gaps grows as momentum increases?

**The displayed intervals alone allow all 20 triple ratios to rise together, stay constant together or fall together.** A common square-root law fits. So do three explicit nearest-neighbour examples. The same intervals do exclude a common additive shift of all six energies if their calibration is retained. The difference matters when deciding what a clock inside an experiment needs to preserve.

## What was actually observed

[De Divitiis, Petronzio and Tantalo (2004)](https://arxiv.org/abs/hep-lat/0405002) simulated pseudoscalar mesons in the quenched approximation to lattice QCD. They used different boundary phases on two quarks to set relative momentum. Table 1 specifies diagonal boundary twists $(n,n,n)$ for $n=0,1,2,3$ in a spatial box with $L=3.2r_0$. The settings therefore have known ratios independent of the measured energies. The authors extracted energies from correlators on three lattice spacings and extrapolated to the continuum. Their Figure 3 plots squared energies for several quark mass combinations. Its reference lines use the predicted slope. We extract **only the vertical data bars**, never the reference lines. [Methods and comparison, pp. 4–8](https://arxiv.org/pdf/hep-lat/0405002#page=4)

The six colour series are labelled 1 to 6 in ascending order at zero twist, retaining colour across settings. These are different simulated mass combinations. The scan supplies neither six coherent internal levels of one detector nor direct laboratory measurements. It is a useful test of what survives reporting when the control phase itself is known.

Treat each bar as a separate interval in $Y=(r_0 E)^2$. This is an information test on the graphic. It ignores correlations between estimates, the simulation dynamics, central-value likelihoods and other information available to the authors. The rectangle of all intervals has **no assigned statistical coverage**. We cannot infer that the models have equal fit quality, that the simulations themselves are ambiguous, or that these alternatives describe QCD.

## Four assignments with the same six rest values

Use dimensionless energies $r_0 E$. Choose six trial rest values within the plotted bars,

$$
m=(1.540,1.664,1.904,2.007,2.178,2.307).
$$

These rounded choices and all rival parameters were selected after inspecting the figure. For a triple $`i<j<k`$ the tested ratio is $x=(E_k-E_i)/(E_j-E_i)$. A shared positive rate factor and an offset within one setting drop out. The continuum example uses the published momentum convention,

$$
E_i(n)=\sqrt{m_i^2+75n^2/256}.
$$

Here $75/256=3/(3.2)^2$. For the three rivals take a periodic cube of three sites per direction, six independent internal states and a boundary twist of $n$ radians in each direction. Write

$$
A_e(m)=0.133-0.031m+e(m-m_1)(m_6-m),\qquad
s(n)=18[1-\cos(n/3)] .
$$

For each state put $m+18A_e(m)$ on site and hopping $-3A_e(m)$ to each of six neighbours, with phase $n/3$ on each positive link and its conjugate on the reverse. The product of link phases around each axis is $\exp(in)$. The spatially constant vector in this gauge has energy

$$
E_i(n)=m_i+s(n)A_e(m_i).
$$

Since $A_e(m_i)>0$ and the twists used satisfy $0\le n<\pi$, this is the lowest spatial mode in each channel. The model has fixed coefficients throughout the scan. Only the boundary phase changes. The small cube is a competing interpolation in the control coordinate. It is not one of the authors' lattices.

| Energy assignment | Bars containing prediction | Direction for all 20 ratios | Minimum clearance in squared units, rounded down |
|---|---:|---|---:|
| Continuum square root | 24/24 | Rising | 0.07143 |
| Nearest neighbours, $e=-0.01$ | 24/24 | Rising | 0.06646 |
| Nearest neighbours, $e=0$ | 24/24 | Constant | 0.07164 |
| Nearest neighbours, $e=0.01$ | 24/24 | Falling | 0.07164 |

The sign is forced for each rival. Write $B_{ij}=-0.031+e(m_1+m_6-m_i-m_j)$. Then $E_j-E_i=(m_j-m_i)(1+s B_{ij})$. The factors remain positive throughout this scan since $s<9$ and $|B_{ij}|<0.04$. Differentiating $x$ with respect to $s$ gives the sign of $B_{ik}-B_{ij}=-e(m_k-m_j)$. The square-root sign follows from the common positive squared increment in R157. No assumption about inaccessible bands is needed for these specified series.

## A distinction that survives

Retain the common energy unit used in the paper. Expand each digitized bar outward by 0.01 in $Y$ as a sensitivity check. The smallest possible span from series 1 to 6 at rest exceeds 0.705. At $n=3$ the largest possible span is below 0.677. The exact endpoint comparison gives

$$
\frac{E_6(3)-E_1(3)}{E_6(0)-E_1(0)}<0.96.
$$

Thus adding a single common energy at each setting cannot work. A shared affine transformation can still work if it also compresses the gaps. A separate change of clock rate for every setting makes a pure scale change invisible to all the triple ratios.

## Which reading would separate these four examples?

For this design calculation use the reciprocal $f=1/x$, the inner gap divided by the outer gap. Suppose each energy can err by at most a fraction $\eta$ of that model's true outer gap. Provided the ordering is preserved, the possible measured $f$ interval is exactly $[f-2\eta,f+2\eta]$. The fraction increases with the middle energy and decreases with either endpoint. At the upper extreme both endpoints move down by the allowance and the middle energy moves up. The opposite shift gives the lower extreme.

Among 20 triples at each of three moving settings, the largest minimum separation of the four predicted fractions occurs at **twist 2, series 1, 3 and 6**. The smallest and largest settings were both less informative under this particular criterion.

| Fixed example | Predicted $(E_3-E_1)/(E_6-E_1)$ |
|---|---:|
| Square root | 0.462221626 |
| Rising local model | 0.466205136 |
| Constant local model | 0.474576271 |
| Falling local model | 0.482947406 |

For four disjoint intervals, $\eta$ must be strictly below a quarter of the smallest separation, approximately **0.00099588 of the outer energy gap**. This is a target for these four fixed examples. Refitting the coefficients, allowing uncertain twists or using correlated errors changes it. A new test should specify the models and tolerances in advance and keep the joint uncertainties of the energy estimates. A finite set of points cannot rule out all possible competing interpolations.

## Replay and extraction

Run **python -B evidence.py** to check the rounded boxes, the assignments, all 20 directions and all 60 design choices offline. The script uses rational enclosures for square roots and alternating Taylor sums for cosine at arguments in $[0,1]$. Lower bounds on clearances and separation scores use outward arithmetic before printed rounding.

For an independent check of the inputs, download [the source PDF](https://arxiv.org/pdf/hep-lat/0405002) and run **python -B evidence.py path/to/paper.pdf**. The optional parser accepts only the exact PDF bytes identified by the digest in the script. It reads the vector instructions on page 8, matches the six coloured groups, checks the horizontal settings against the stated twists and converts the vertical bar endpoints using the ticks at 2 and 9. The calibration misses the intermediate tick labels by less than 0.001 in squared units. Endpoints are rounded to 0.001. The extra 0.01 used for sensitivity is a chosen allowance, not an estimate of the authors' errors. Even shrinking each digitized bar by that amount preserves all four witnesses. No source PDF, figure, raw configuration or correlator is distributed here.
