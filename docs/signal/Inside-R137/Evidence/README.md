[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R137/Evidence/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can the same ion line predict four voltage changes?

**Daniel John Murray · Bounded Observer R137 · Reanalysis of published comparisons**

[Offline calculation](../../../../papers/signal-2026-12-25/Inside-R137/Evidence/check.py) · [Numbers](../../../../papers/signal-2026-12-25/Inside-R137/Evidence/check.txt)

**A calcium beam separates two questions.** The electrical work agrees closely with the usual combined rule for shifting an optical resonance and changing kinetic energy. A particular classical combination fails even if we let it adjust one common scale, under the sensitivity assumptions below. Changing only the kinetic energy law produces a much smaller difference that this comparison cannot settle.

## One transition and two instruments

Krämer and colleagues selected a velocity class of calcium-40 ions with a pump laser. They probed the same 854 nm transition in the moving ions at a reference setting and after each additional acceleration. A frequency comb and a scan of a small voltage located the resonance. An electrical divider measured the high voltage separately. The reference subtraction removes constant offsets, including the unknown starting potential. [Krämer et al., Metrologia 55, 268–274 (2018), equations 1–6, Tables 1–2 and Fig. 7](https://doi.org/10.1088/1681-7575/aaabe0).

| Nominal extra acceleration, magnitude | HVA100 deviation | PT20 deviation | Statistical width | Alignment term |
|---:|---:|---:|---:|---:|
| 5 kV | −0.6 | 6.4 | 1.6 | +0.5 |
| 10 kV | −2.9 | 5.1 | 2.4 | +1.0 |
| 15 kV | 1.8 | 6.5 | 0.4 | +2.4 |
| 19 kV | 0.7 | 5.3 | 1.8 | +2.9 |

All deviations and widths are parts per million (ppm), in the [paper's Table 2 convention](https://iopscience.iop.org/article/10.1088/1681-7575/aaabe0/pdf#page=7). Each divider has a quoted 5 ppm uncertainty. PT20 was compared to HVA100 afterwards, so those columns share information. The authors discuss the 10 kV divider discrepancy and limited alignment at 15 kV. We keep both rows.

## What the voltmeter adds

For a head-on probe, write $r=\nu_0/\nu_L$ using the resonance frequency at rest and the laser frequency in the lab. Table 1 gives $\nu_0$ by subtraction, approximately 350,862,882.82 MHz. Use the optical coordinate

$$
x=M\frac{(r-1)^2}{2r},\qquad r(x)=1+x/M+\sqrt{(x/M)^2+2x/M}.
$$

Here $M=mc^2$ sets the units. The usual Doppler and energy laws together predict $K=x$. **That rule already enters the published optical voltage.** Recovering it by inverting that voltage would be circular. The independent information is agreement with the electrical measurement of work on a single charge, assuming $W=e|\Delta V|$ and control of losses.

Use eV for work and let $s$ be the signed difference in scan work. The optical estimate of the extra work is $D-s$ with $D=x_1-x_0>0$. Thus the measured agreement restricts $D$ without requiring us to invent a single laser reading. We use the following deliberately broad sensitivity box for each effective comparison, with $V$ the nominal gain in eV.

```math
0.99V\le W\le1.01V,\quad |s|\le1000,\quad
|(D-s)-W|\le40\times10^{-6} W,\quad 37.1\le M/(10^9\,{\rm eV})\le37.3.
```

The scan bound allows opposite extremes of the [specified ±500 V amplifier](https://www.kepcopower.com/1461971.pdf#page=6). The other ranges are stress assumptions. The 40 ppm allowance exceeds the listed discrepancies and error scales, including room for a mass convention check. Table 1 lists an atomic mass. Removing one electron changes the mass by about 13.73 ppm before binding corrections. The table alone does not tell us whether the authors already applied this correction. We do not change their data. [Calcium isotope mass](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Ca) · [Electron mass in atomic units](https://physics.nist.gov/cgi-bin/cuu/Value?are=) · [Mass conversion](https://physics.nist.gov/cgi-bin/cuu/Value?muc2mev%7Csearch_for=constant).

These are conditional comparisons of fitted row summaries. Raw frequencies, scan offsets and their covariance would be needed for a full refit. We assume a representative pair of resonances per row and fixed optical alignment and peak corrections across candidate laws. No confidence level is attached to our box.

## Can a different scale repair the classical rule?

Try a Galilean wave shift $r=1+v/c$ together with $K=mv^2/2$. This gives $K=h(x)=xr(x)$. Allow a common positive multiplier $a$ on that law. Then

$$
G=\frac{h(x_0+D)-h(x_0)}{D},\qquad
aG=\frac{W+s}{D},\qquad |aG-1|\le t=\frac{40\times10^{-6}(1.01V)}{0.99V(1-40\times10^{-6})-1000}.
$$

For $z=x/M$, the derivative $h'(x)=1+2z+(2z^2+3z)/\sqrt{z^2+2z}$ increases with $z$. Its limiting value at zero is one. Thus the secant $G$ grows with starting coordinate and increment and falls with $M$. Even at $x_0=0$, the 19 kV row gives $G-1$ above **977 ppm**, while $t$ is below **44 ppm**. The unscaled combination fails.

For the stronger check allow $x_0$ independently from 13 to 15 keV around the reported typical 14 kV primary beam. This extra range is assumed. Vary all inputs over the box. The necessary intervals for $(a-1)$ in ppm, rounded outwards, are **[−1527, −1291] at 5 kV** and **[−1774, −1569] at 19 kV**. The settings cannot share one scale. This conclusion concerns the specified pair of laws.

## A nearly invisible alternative

Keep the usual Doppler law, hence $v/c=(r^2-1)/(r^2+1)$, but use quadratic kinetic energy. This gives

$$
K_N(x)=\frac{M}{2}\left[1-(1+x/M)^{-2}\right],\qquad K_N'(x)=(1+x/M)^{-3}.
$$

Across the same reference box its incremental response differs from unity by **less than 2.9 ppm**. The 5 ppm divider uncertainty alone is larger. The experiment strongly tests a connection between electrical work and a repeated optical line while leaving the mechanical law separately unresolved. It does not measure independent momentum, repeat an identical boost, or test how a full collision transforms. A stronger experiment would add an independently calibrated impulse or magnetic rigidity reading on the same selected ions and publish the paired line centers, scan settings and electrical measurements.

Run `python check.py` with Python 3. The replay uses only the standard library.
