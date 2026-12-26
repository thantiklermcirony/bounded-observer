# What survives when three measured channels are added?

**Daniel John Murray · The Bounded Observer · R202 · 26 December 2026**

[Guide](README.md) · [Calculation](signals.py) · [Results](signals.txt)

Near the opening of proton–antiproton production, CMD-3 measured a rise in one reaction and drops in two others. Summing three fitted changes leaves **0.05 nanobarns out of 1.77 nanobarns of absolute change**. The near cancellation makes this a useful challenge for any proposed visibility theorem. It concerns the endpoints of three fitted curves. Their behavior in between can still be striking.

The evidence below uses published measurements and fits. All further contrasts are calculated here. No points were estimated from images.

## 1 · A test from individual energy settings

Use the measured cross section of electron–positron annihilation into six charged pions. In each scan with sufficient coverage take the two nearest energies below and the two nearest above the nominal proton–antiproton threshold $T=1876.54$ MeV. The second scan has only one setting above it. Keep the two measurements at 1900 MeV separate. The entries are the cross sections and quoted errors in [CMD-3, Table 1, p. 18](https://arxiv.org/pdf/1302.0053#page=18). The choice of $T$ follows [the later CMD-3 analysis, pp. 8–9](https://arxiv.org/pdf/1808.00145#page=8).

| Scan | Energy settings in MeV, increasing | Cross sections in nb in that order |
|---|---|---|
| 1 | 1800, 1850, 1900, 1925 | $1.33\pm0.09$, $1.34\pm0.10$, $1.13\pm0.07$, $1.12\pm0.07$ |
| 3 | 1840, 1872, 1900, 1920 | $1.42\pm0.06$, $1.46\pm0.07$, $0.99\pm0.05$, $1.20\pm0.08$ |

For energies $`a<b<T<c<d`$ denote the four readings by $Y$. Extrapolate a straight line to $T$ from each side and subtract the right estimate from the left. The resulting contrast is $D=w\cdot Y$ with

$$
 w=\left(\frac{b-T}{b-a},\frac{T-a}{b-a},
         -\frac{d-T}{d-c},-\frac{T-c}{d-c}\right).
$$

Any common affine background cancels. For scan 3 the weights are $(-0.141875,1.141875,-2.173,1.173)$. The displacement of the nearest right-hand setting from the threshold makes this an extrapolation with large leverage.

| Scan | $D$ in nb | Diagonal error scale in nb | Sum of absolute weighted errors in nb |
|---|---:|---:|---:|
| 1 | 0.205924 | 0.220095 | 0.402228 |
| 3 | 0.722005 | 0.164536 | 0.290934 |

The diagonal scale uses $\sqrt{\sum_j w_j^2 e_j^2}$ with the tabulated errors $e_j$. It would be the propagated standard error for independent errors of those standard deviations. Neither that assumption nor a full covariance matrix is supplied here. The last column is a deterministic error budget **if** every reading lies within its quoted error. This is a sensitivity exercise with no confidence level assigned. The paper also estimates roughly 6% overall systematics and discusses acceptance, radiation and beam calibration. [CMD-3, §§5–6](https://arxiv.org/pdf/1302.0053#page=13). Applying a separate 6% allowance to each central value in the most adverse direction costs another 0.325648 nb for scan 3. A common gain error would act quite differently.

## 2 · What can a finite contrast force?

Consider a proposed local shape in the energy coordinate $x$,

```math
 Y(x)=F(x)+u\sqrt{(T-x)_+}+v\sqrt{(x-T)_+},
 \qquad |F''|\le K,\qquad z_+=\max(z,0).
```

Here $u,v$ are real coefficients. The hypothesis must hold across all four settings, or any remainder must be included in the error budget. If $h_1=T-a$, $h_2=T-b$, $h_3=c-T$ and $h_4=d-T$, put

$$
 L=\frac{\sqrt{h_1 h_2}}{\sqrt{h_1}+\sqrt{h_2}},\quad
 R=\frac{\sqrt{h_3 h_4}}{\sqrt{h_3}+\sqrt{h_4}},\quad
 A=\tfrac12(h_1 h_2+h_3 h_4).
$$

The two square roots contribute $Lu-Rv$ by substitution. The error of two-point linear extrapolation of $F$ from each side is bounded by $K$ times half the product of its two displacements. Thus if measurement, response and approximation errors contribute at most $\delta$ to $D$, Cauchy–Schwarz gives

```math
 \sqrt{u^2+v^2}\ \ge\
 \frac{(|D|-\delta-KA)_+}{\sqrt{L^2+R^2}}.
```

This test detects only one projection of the two coefficients. $Lu=Rv$ can conceal a large pair. A second independent projection or a full shape analysis would be necessary for their reconstruction.

For scan 3, $L=1.575414$ and $R=2.792131$ in $\sqrt{\rm MeV}$, and $A=592.7316$ MeV$`^2`$. Taking the last column alone for $\delta$ and setting $K=0$ gives a conditional lower bound of 0.134461 nb per $\sqrt{\rm MeV}$. Allowing the extra 6% budget reduces it to 0.032884. Even without that extra allowance, curvature of $0.000728$ nb per MeV$`^2`$ makes the bound vacuous. Scan 1 already gives zero with just its quoted errors.

**The data do not determine a branch point.** The assumed curvature, validity range and response errors have no independent certificate here. These settings straddle both nucleon thresholds, and the nearest upper setting in scan 3 is 23.46 MeV above $T$. Even a positive analytic function can match every central value in a scan. If $\ell_j$ are the four Lagrange polynomials, $\sum_jY_j\ell_j(x)^2$ interpolates them and stays positive because $\sum_j\ell_j=1$. The script verifies the interpolations exactly. No finite set of positive samples by itself proves a singularity.

## 3 · Summing channels changes the picture

The finer study modeled each Born cross section using an asymptotic change $B$ and variation scale $\tau$. The collaboration folded its model through radiation and beam spread before comparing to observations. With $t$ the energy above the fitted threshold the change is zero below and $B(1-e^{-t/\tau})$ above. Here are the rows with the threshold fixed at 1876.54 MeV. Uncertainties in this table are statistical. [CMD-3, equations 1–3 and Table 1](https://arxiv.org/pdf/1808.00145#page=9).

| Final state | Fitted change $B$ in nb | Scale $\tau$ in MeV |
|---|---:|---:|
| Proton and antiproton | $0.91\pm0.02$ | $0.76\pm0.28$ |
| Three charged pion pairs | $-0.41\pm0.03$ | $0.0\pm2.5$ |
| A charged kaon pair and a charged pion pair | $-0.45\pm0.12$ | $2.36\pm2.01$ |

The signed change is $+0.05$ nb. Its magnitude is 2.82% of the sum of magnitudes. A diagonal statistical scale is 0.1253 nb and the sum of marginal errors is 0.17 nb. The central sum is small on either scale. Allowing three separate thresholds changes the individual fitted shifts to $+0.91,-0.42,-0.44$ nb, which again sum to $+0.05$ nb at the reported precision. The thresholds in that fit differ. This is an arithmetic check on fitted plateaus, with no common-threshold inference.

Using only the fixed-threshold **central models**, interpreting zero width as a step limit, the summed change is about $-0.3165$ nb at $+0.10$ MeV and $+0.1773$ nb at $+2.00$ MeV. These are illustrations of how distinct widths can reveal structure inside a small net change. They are model evaluations before detector effects. The very uncertain widths and the reported $0.95\pm0.10$ MeV beam spread preclude reading them as resolved measurements. The fitted exponential shape by construction has no subthreshold term. It cannot test for a pair of nonzero square-root coefficients. [CMD-3, §§5–6](https://arxiv.org/pdf/1808.00145#page=7).

A separate analysis, with a different selection, supplies a useful cross-check of the cancellation issue. [Obrazovsky and Serednyakov, p. 1 and Fig. 1](https://arxiv.org/pdf/1402.5225#page=1) compared constant fits over 1.850–1.876 and 1.876–1.920 GeV. They report a change of $-1.5\pm0.2$ nb in their six-pion combination and $+1.6\pm0.25$ nb in the proton and neutron pair combination, with $+0.1\pm0.3$ nb for the sum. The quoted errors there include systematics. Their samples overlap the earlier CMD-3 work. These numbers cannot be combined with the three-channel calculation as independent measurements.

## 4 · What an experiment must still establish

A rise and a dip can both be real while the sum of fitted changes is compatible with zero. This makes both sides of the opening and the identity of the measured quantity essential. These exclusive cross sections neither exhaust all final states nor provide the complete two-point spectral density of a specified local probe. Scanning center-of-mass energy varies the invariant mass. R201's analytic constraint compares different momenta at fixed invariant mass. Changing variables using the law under test would supply no independent comparison.

A direct test would require a justified relation to an inclusive local response, matched momentum settings across the same invariant-mass slices, both sides of the opening, a common treatment of radiation and beam resolution, and control of smooth backgrounds and neighboring thresholds. The data here demonstrate the experimental relevance of cancellation and the limited force of a finite contrast. They neither confirm nor exclude the proposed universal energy law.
