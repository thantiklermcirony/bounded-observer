# Could electrons and photons have different limiting speeds?

**Daniel John Murray · Bounded Observer · R195 · A check against published accelerator results**

[Guide](README.md) · [Energy minimum](Floor.md) · [Calculation](collider.py) · [Saved output](collider.txt)

If light were slightly slower than the fastest electrons, a high-energy electron could save energy by giving some momentum to a photon. In the opposite case a sufficiently energetic photon could save energy by becoming an electron and a positron. Accelerator evidence constrains both signs. The inference depends on **how rapidly** an allowed reaction would occur.

## 1 · What it would mean to lie at the bottom

Compare states at the same total momentum and with all exactly conserved charges equal. Assume a common momentum standard, isotropy, the same dispersion for particle and antiparticle, and separated outgoing packets with additive energy to arbitrary accuracy. A common term linear in total momentum cancels. Choose units with electron limiting speed one, define $r=c_\gamma/c_e>0$, and let $m$ be the electron rest energy. Write $p$ for momentum magnitude.

$$
 E_e(p)=\sqrt{m^2+p^2},\qquad E_\gamma(p)=rp.
$$

If a branch is the **lowest energy in its charge sector at each momentum**, no allowed packet can be cheaper. With these two competitors this premise forces $r=1$ when imposed on both branches out to arbitrarily large momenta. It is stronger than observing long lifetimes. A state can survive above a lower continuum when transitions are forbidden or slow.

**Photon.** At fixed total momentum the least costly free pair shares momentum equally. This follows from convexity of the electron energy on vectors. Its energy is $\sqrt{4m^2+p^2}$. For $r>1$ the photon first reaches this cost at photon energy

```math
 E_{\gamma,*}=\frac{2m}{\sqrt{1-r^{-2}}}.
```

Above it the neutral pair is cheaper. Varying relative momentum continuously then permits energy equality. For $r\le1$ the pair never costs less.

**Electron.** At photon momentum magnitude $k$, parallel emission minimizes the remaining electron energy. Minimize $E_e(|p-k|)+rk$ over $k\ge0$. The derivative at zero is $r-p/E_e(p)$ and the function is strictly convex. A cheaper packet exists precisely for $r<1$ and

```math
 E_e(p)> E_{e,*}=\frac{m}{\sqrt{1-r^2}} .
```

At the threshold the minimizing photon is soft, with zero momentum. Above threshold the positive minimizing momentum is $`p-rE_{e,*}`$. The cost rises without bound at large $k$, so there is also a nonzero solution with exactly equal energy. These arguments test only these competitors. Additional conservation laws can prevent a transition, and other particles can lower a sector's true minimum.

## 2 · Converting the published limits

[Hohensee, Lehnert, Phillips and Walsworth, Eqs. (8)–(14)](https://arxiv.org/pdf/0904.2031#page=3) use 104.5 GeV LEP electrons and positrons, allowing a conservative emission threshold of 104 GeV. They use 300 GeV as the lower edge for the D0 comparison. The [D0 measurement, Table II](https://arxiv.org/pdf/0804.1107#page=9) bins **photon transverse momentum** from 300 to 400 GeV with a plotted value of 340.5 GeV. Using 300 GeV for the total photon energy is the analysis's conservative leading-order treatment.

In the isotropic Standard-Model Extension at first order the relative speed parameter is $\delta=\widetilde\kappa_{\rm tr}-4c_e^{00}/3\simeq 1-r$. Here $c_e^{00}$ denotes the electron coefficient in that theory. Keeping only the isotropic photon modification in electron units gives $r^2=(1-\kappa)/(1+\kappa)$ with $\kappa=\widetilde\kappa_{\rm tr}$. The exact thresholds above agree with [Klinkhamer and Schreck, Eqs. (9a) and (13a)](https://arxiv.org/pdf/0809.3217#page=5) using $\xi=2\kappa$.

| Input threshold in GeV | Leading conversion for $\delta$ | Replay | Published |
|---|---|---:|---:|
| Electron 104 | upper $`m^2/(2E_{e,*}^2)`$ | $1.20710\times10^{-11}$ | $1.2\times10^{-11}$ |
| Photon 300 | lower $`-2m^2/E_{\gamma,*}^2`$ | $-5.80267\times10^{-12}$ | $-5.8\times10^{-12}$ |

The replay uses $m=0.00051099895$ GeV. In the single-coefficient Maxwell model the exact conversions are $x/(2-x)$ and $-y/(2-y)$, where $`x=(m/E_{e,*})^2`$ and $`y=(2m/E_{\gamma,*})^2`$. Differences from the leading conversions are below $2\times10^{-22}$ here. Extra digits in the replay check arithmetic only.

**Convention check.** [Equation (7) in the short arXiv version](https://arxiv.org/pdf/0904.2031v1#page=2) prints $1-\widetilde\kappa_{\rm tr}$ as the coefficient of squared momentum and the next sentence gives that expression as the speed. Those statements differ at first order. The speed convention, consistent with the independent Maxwell dispersion and the paper's leading thresholds, reproduces the published numbers. Reading the displayed squared coefficient literally would double the inferred leading coefficient bounds in electron units.

## 3 · Why a threshold is insufficient

The published analysis uses electromagnetic interaction rates. With $\alpha=1/137.035999$ and $\hbar c=1.973269804\times10^{-16}$ GeV m, Eq. (9) gives an estimated $1/e$ length of 94.54 cm for a 104.5 GeV electron at a 104 GeV threshold. The paper quotes about 95 cm.

For photons, the authors combine a measured-to-predicted ratio of 0.52 with a relative uncertainty of about 50% to estimate a minimum survival fraction of 0.26 over 78 cm. The distance, uncertainty budget and survival criterion are given in their [longer analysis, Eq. (17)](https://arxiv.org/pdf/0809.3442#page=6). The short paper's Eq. (12) gives survival 0.27348 for a threshold exactly 0.100 keV below 300 GeV. Solving for survival 0.26 gives **0.10795 keV**. This reproduces the approximate scale in the longer analysis. The stronger wording in the short paper at exactly 0.100 keV does not follow from these rounded inputs. The distinction has no effect on the displayed coefficient limit.

This is a replay of a historical, model-dependent bound. It uses the authors' choices for detector path, QCD comparison, isotropy and neglected coefficients. We have neither fitted raw events nor assigned a new confidence level. The evidence tests a finite energy range with specified dynamics. It leaves open exact equality of the two limiting speeds and the stronger all-momenta minimum assumption.
