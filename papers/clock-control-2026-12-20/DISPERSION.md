# Does the stable grid leave a trace in gravitational waves?

[Illustrated account](Stability-and-the-Sky.pdf) · [Stability proof](ORDER.md) · [Reproduction](Dispersion.py) · [Compact transcript](Dispersion.txt) · [Archive comparison](Archive.txt)

**Finding.** If this regulator is taken literally as a fixed physical lattice, stability forces one sign for the leading change in wave speed. A reconstruction of 83 public event curves is compatible with zero dispersion. The comparison below constrains one extra model of how paths sample the lattice. It gives no evidence that spacetime has a grid.

## 1. Derivation before choosing directions

Use physical spatial spacings $a_i$, tick $\tau$, long-wave speed $c$ calibrated along all three axes, and $b_i=(c\tau/a_i)^2$. Use angular frequency $\Omega$ and physical wave numbers $k_i$. The [bounded-mode criterion](ORDER.md) gives $\sum b_i<1$ and
$$
\sin^2(\Omega\tau/2)=\sum_i b_i\sin^2(k_i a_i/2).
$$
Define $k^2=\sum_i k_i^2$, $n_i=k_i/k$ in those calibrated coordinates, $E=\hbar\Omega$ and $p=\hbar k$. The quadratic spatial form here is inferred from the long-wave equation in the chosen registration. The particle notation is a conversion of frequency and wave number. Expanding $\sin^2(x/2)=x^2/4-x^4/48+O(x^6)$, evaluating the fourth power of frequency at leading order, gives
$$
 E^2=(pc)^2+A_4(n)(pc)^4+O((pc)^6),\qquad
 A_4(n)=\frac{(c\tau)^2-\sum_i a_i^2 n_i^4}{12(\hbar c)^2}.
$$
By Cauchy, $1\le(\sum_i a_i^2 n_i^4)(\sum_i a_i^{-2})$. Strict stability gives $(c\tau)^2\sum_i a_i^{-2}<1$. Hence **every direction has $A_4<0$**. The radial group velocity divided by $c$ is $1+3A_4(pc)^2/2$ at this order. A fixed anisotropic grid can also deflect the group velocity.

For the example $a_i=a=2c\tau$, $A_4=-G(a/\hbar c)^2/12$ where $G=\sum n_i^4-1/4$. The [angular inequalities](Signature.lean) give $1/12\le G\le3/4$, with a factor of nine between body diagonal and axis. This ratio and the sign do not specify a length. Refining the grid away erases the coefficient.

The four-order premise matters. A [finite reciprocal alternative](Shift.md) passes three of those orders and all the mode stability tests while reversing the sign in one axial direction. The comparisons below retain all four orders.

## 2. What was compared

Use the LIGO Scientific, Virgo and KAGRA collaborations' [GWTC-4.0 parameterized tests](https://dcc.ligo.org/LIGO-P2500066-v7/public), [section 3.1 and table 5](https://arxiv.org/pdf/2603.19020#page=20), and [data release LIGO-P2600129-v2](https://dcc.ligo.org/LIGO-P2600129/public). Use the paper's group-velocity convention and a single quartic correction. This inherits the source waveforms, polarizations, redshift and distance law and nuisance priors. The coefficient is constant in physical units with higher orders negligible. These data are marginalized event curves. We did not reanalyse detector strain.

**Additional path hypothesis.** Suppose each ray samples orientations so uniformly along its path that its accumulated leading coefficient equals the spherical mean, with no other leading effect. One component is uniform on $[-1,1]$, so $\mathbb E n_i^4=1/5$ and $\mathbb E G=7/20$. This makes the comparison a common-coefficient test. We have no derivation of orientation changes or of transmission across them. An isotropic population of sources on one fixed grid would be a different model.

* Read the 85 quartic probability density tables in the [section 3.1 archive](https://dcc.ligo.org/public/0206/P2600129/002/MDR.tar.gz). Omit both files for GW231123_135430, which the combined test excludes. Keep 43 earlier and 40 O4a events. Convert inverse square picoelectronvolts into inverse square electronvolts by multiplying by $10^{24}$.
* Under the released flat coefficient prior, divide each density by its value at zero and multiply the ratios for independent events. Let $L_{43},L_{40}$ denote those two products. [Our table](GWTC4-quartic.csv) contains the coefficient and the two sums of natural logs, interpolated from the densities on a common grid from $-7500$ to $4000$ in steps of 2. Normalize their product for the two-sided check.
* The reconstructed 5th and 95th percentiles are **−620.56 and +187.18** in inverse square electronvolts. The posterior mass below zero is 82.46%. The paper reports −620 to +190 and 82.5% after rounding. The peak on the compact grid is just 1.669 times the likelihood at zero. A negative median does not establish dispersion.

## 3. A retrospective prediction check

Set $B=-A_4\ge0$. Compare a prior flat in $B$ with one flat in physical spacing, proportional to $\sqrt B$ as a coordinate. For clarity, the second prior has density proportional to $B^{-1/2}$ with respect to $dB$. Use [$`\hbar c=0.1973269804`$ eV micrometres](https://physics.nist.gov/cgi-bin/cuu/Value?hbcmevf%7Csearch_for=vacuum). For each prior $\pi$ on the specified interval weight the candidates using the earlier 43 events and score the later 40 against zero dispersion,

```math
 R=\frac{\int L_{43}(-B)L_{40}(-B)\,d\pi(B)}{\int L_{43}(-B)\,d\pi(B)}.
```

This retrospective split uses the released groups. We knew the combined result. No prospective registration is claimed. A ratio above one favours that distribution of predictions on the later events. The spacing limits use **both** groups and are conditional 90th percentiles, not measurements of a length.

| Upper $B$ in inverse square eV | Later ratio, flat $B$ | Later ratio, flat spacing | Spacing 90th percentiles in micrometres, same order |
|---:|---:|---:|---:|
| 500 | 1.173 | 1.170 | 23.91 / 22.64 |
| 1500 | 0.558 | 0.798 | 27.24 / 24.84 |
| 7500 | 0.499 | 0.760 | 27.24 / 24.84 |

Changing the upper limit reverses the weak preference. There is no robust win over zero. A particular large value fares poorly even without averaging over spacing. With $a=40$ micrometres the common coefficient gives a combined likelihood ratio of 0.00164 versus zero.

## 4. Directions matter

A second sensitivity check draws one independent isotropic orientation per event, using the same one-dimensional event curves as proxies. Compute $\prod_j\mathbb E_G L_j(-G(a/\hbar c)^2/12)$, retaining each event separately. It differs from inserting the mean $G$ into every curve.

| Spacing in micrometres | Mean coefficient on every path | Independently averaged event likelihoods |
|---:|---:|---:|
| 10 | 1.304 | 1.296 |
| 20 | 1.575 | 1.384 |
| 30 | 0.266 | 0.352 |
| 40 | 0.00164 | 0.0184 |
| 50 | 0.000000576 | 0.000219 |

The [archive comparison](Archive.txt) checks $\mathbb E G=7/20$, variance $16/525$ and two angular resolutions. Letting every direction vary freely produces a much wider envelope. At 40 micrometres the sum of event log ratios can range from −31.505 to +9.500 in that relaxation. No common orientation has been shown to attain either extreme.

**Next discriminating test.** Fit one spatial orientation and one spacing using joint direction, distance and dispersion information, keeping sky correlations and detector selection. Freeze parameters or their distribution before scoring new events. At a resolved nonzero scale, incompatible angular ratios or a reproducibly positive quartic term would defeat this fixed physical model under the propagation premises. A null result alone can always be accommodated by decreasing the spacing. Neither of the two simplified tables performs that directional test. A [follow-up calculation](ORIENTATION.md) now uses joint directions and a shared orientation at four fixed spacings. A prospective test with selection and detector motion remains open.

## 5. Replay and credit

Run python -B Dispersion.py with NumPy and SciPy for the compact calculation. With the official archive, append --archive followed by its path. The script checks the SHA-256 digest, reads data tables without unpacking or executing archive contents, verifies every aggregate and recomputes the interval over the full common support at 120001 points. The full and compact endpoints differ by less than 0.02 in inverse square eV.

The CSV and numerical comparisons adapt [LVK release LIGO-P2600129-v2](https://dcc.ligo.org/LIGO-P2600129/public) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include event selection, unit conversion, normalization, interpolation, combination by observing period and the conditional fits above. Credit the collaborations for the data and their published analysis. The grid interpretation and new comparisons are our own.

We acknowledge NSF funding of LIGO Laboratory, support of Advanced LIGO and GEO600 by STFC, MPS and Niedersachsen, and Australian Research Council support of Advanced LIGO. Virgo is supported via EGO by CNRS, INFN and Nikhef with the international partners listed in the release. KAGRA support includes Japan's MEXT and JSPS, Korea's NRF and MSIT and Taiwan's Academia Sinica and NSTC. See the linked release for the full acknowledgement.
