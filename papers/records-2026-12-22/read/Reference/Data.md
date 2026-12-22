[All studies](../../ORDER.md) · [Original source](../../collection/Reference/Data.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the extra particles hide from both the Higgs and the Z?

[Overview](README.md) · [Classification](Classification.md) · [Calculation](../../collection/Reference/bounds.py) · [Results](../../collection/Reference/bounds.txt)

**Answer in a restricted model.** Hiding four or five ordinary net families from a Higgs coupling test would put at least 34 or 82 MeV, respectively, into extra positive Z partial widths. The shifted alternatives face either a Higgs ratio below 0.682 or at least 101 MeV of extra width. This argument uses a leading-order model of experimental summaries. It is neither a likelihood fit nor a new measurement.

## 1. Set the comparison before applying it

Take the weak doublet as the observed scalar direction. Use one renormalizable Higgs doublet, canonical kinetic terms, full-rank charged colour masses, arbitrary compatible weak-singlet quark mixing, and perturbative couplings. Take $\kappa_Z=1$ at tree level. Use the one-loop quark amplitude for Higgs to gluons with no additional cancelling sources. Work with the usual choice of overall chirality, or conjugate everything. Give the simple fit the following two tolerances.

* Require $\lambda_{Zg}=\kappa_Z/\kappa_g\ge0.86$. [CMS Table 12](https://arxiv.org/pdf/2602.18611#page=52) gives $`1.10^{+0.09}_{-0.08}`$. The floor subtracts three times the lower quoted error, an illustrative stress test. [ATLAS Table 12](https://arxiv.org/pdf/1909.02845#page=45) gives $`1.12^{+0.15}_{-0.13}`$. No combined confidence level is claimed. The ratio reduces sensitivity to an overall unknown Higgs width. We explicitly assume the coupling extraction remains applicable. Bound the ordinary reference gluon amplitude by 1.10 in units of one infinitely heavy quark. A sample set of masses gives 0.971.
* Allow **10 MeV** of new positive Z partial widths, assuming the familiar partial widths remain close enough to their fitted values. [The LEP and SLD electroweak report, electroweak fit](https://arxiv.org/pdf/hep-ex/0509008#page=219) compares a total $2.4952\pm0.0023$ GeV with a fit value $2.4965\pm0.0015$ GeV. The 10 MeV is a chosen budget. The total by itself cannot guarantee this budget because mixing can suppress existing channels. For example, a new 34 MeV contribution needs at least 24 MeV of offset to stay within a 10 MeV net allowance. The fit value uses data and should not be treated as an independent measurement.

Use $m_h=125.38$ GeV as in the [CMS fit](https://arxiv.org/pdf/2602.18611#page=53), [PDG reference values](https://pdg.lbl.gov/2019/mobile/reviews/pdf/rpp2019-rev-standard-model-m.pdf#page=3) $M_Z=91.1876$ GeV and $G_F=1.1663787\times10^{-5}\ \mathrm{GeV}^{-2}$, and $s=\sin^2\theta_W=0.23122$ as a [weak-angle benchmark](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf#page=23). These are leading-order inputs. No precision scheme matching is implied.

## 2. The sign of a mirror quark contribution

Write $A=\sum |p_j|$. Per colour, there are $A$ net weak doublets counting either handedness. In every alternative to the ordinary three, $W\ge16$. A further vectorlike coloured weak-doublet pair costs at least six, which cannot fit below 22. Higher weak representations with colour cost at least twelve. Each coloured doublet is thus required by the signed content. Arbitrary additional weak-singlet triplet pairs may still mix if the colour budget permits. Other weak-singlet colour representations cannot couple to the triplet doublets through a colourless Higgs.

In each sector of fixed electric charge use the left and right doublet projectors $P_L,P_R$. A doublet-to-doublet bare mass would require a conjugate pair before breaking, already excluded by the index count. One Higgs insertion only connects doublets and singlets. Singlet bare masses can be arbitrary. Thus the mass matrix at vacuum value $v$ satisfies
$$
vM'=P_LM+MP_R .
$$
For singular vectors $Mw_i=m_i u_i,\ M^\dagger u_i=m_i w_i$ the normalized diagonal Higgs coupling is

```math
\kappa_i=\frac{v\,u_i^\dagger M'w_i}{m_i}
=\|P_Lu_i\|^2+\|P_Rw_i\|^2\ge0,\qquad
\sum_i\kappa_i=2A .
```

Sum once per Dirac quark, excluding the common colour factor. The second equality for the total counts doublet components over all charge sectors. The trace is the mass determinant derivative familiar from [Higgs low-energy theorems](https://arxiv.org/pdf/1110.5646#page=9). Here the individual signs matter even for light states. Reversing a doublet's chirality does not reverse this contribution.

## 3. A bound valid through the loop threshold

Use $t=4m^2/m_h^2$ and the [one-loop form factor, Eqs. 2–3](https://arxiv.org/pdf/1006.5939#page=4) written in reciprocal argument. For $t\ge1$ take $f=\arcsin^2(1/\sqrt t)$. Below one take $f=(\pi/2+ia)^2$ with $a=\mathrm{arcosh}(1/\sqrt t)$. Then
$$
F=\tfrac32 t[1+(1-t)f],\qquad J(F)=\Re F+\tfrac2\pi\Im F,\qquad |J(F)|\le L|F|,\quad L=\sqrt{1+4/\pi^2}.
$$

**For $m\ge m_h/4$, $J(F)\ge1$.** Above $t=1$, expand $\arcsin^2\sqrt u=\sum_{j\ge1}c_j u^j$, $u=1/t$, $c_j=4^j/[2j^2\binom{2j}j]$. The coefficients decrease with $c_1=1,c_2=1/3$. Thus $F=\tfrac32\sum_{j\ge1}(c_j-c_{j+1})u^{j-1}\ge1$. Equivalently the series follows by expanding the differential equation $2u(1-u)f''+(1-2u)f'=1$. On $1/4\le t\le1$, $`0\le a\le\mathrm{arcosh}\,2<2`$, and
$$
J(F)=\tfrac32t[1+(1-t)(\pi^2/4+2a-a^2)].
$$
Drop $2a-a^2\ge0$. The remaining concave quadratic exceeds one at both endpoints.

**For every mass, $J(F)\ge-\epsilon$ with $\epsilon<0.01082$.** Negativity requires $a>1+b$ with $b=\sqrt{2+\pi^2/4}$. Put $x=a-1-b>0$. In the negative region use $t\le4e^{-2a}$ and bound the magnitude of the bracket by $2bx+x^2$. Maximizing $xe^{-2x}$ and $x^2e^{-2x}$ separately gives
$$
\epsilon=6e^{-2(1+b)}(b/e+e^{-2}).
$$

Let $K$ be the sum of the $\kappa_i$ for masses below $m_h/4=31.345$ GeV. The assumed Higgs floor $\ell$ and reference cap $B$ imply
$$
2A-(1+\epsilon)K\le J\left(\sum_i\kappa_i F_i\right)
\le L B/\ell.
$$
This inequality does not presume all additional quarks are heavy.

## 4. Where the missing contribution goes

For chiral Z couplings $g_{L,R}=T^3_{L,R}-Qs$, put $r=m^2/M_Z^2,\ \beta=\sqrt{1-4r}$ and $P=3G_FM_Z^3/(3\sqrt2\pi)$. The two-body spin trace for a triplet gives
$$
\Gamma=P\beta[(1-r)(g_L^2+g_R^2)+6r g_Lg_R]
=P\beta[\beta^2(g_L^2+g_R^2)+3r(g_L+g_R)^2].
$$
The vector and axial combinations carry factors $1+2r$ and $1-4r$, respectively. We neglect radiative and hadronic corrections. New off-diagonal channels only add positive rates.

**Ordinary four or five.** Every quark with Higgs weight has just one doublet chirality, so $\kappa_i\le1$. The five established light quarks can absorb at most five units of $K$. Each additional one contributes at least
$$
P\beta^3[(\kappa_i/2-u)^2+u^2]\ge P\beta^3(\sqrt2-1)u\kappa_i,\qquad u=|Q|s\ge s/3 .
$$
This is the square $(\kappa_i/2-\sqrt2u)^2\ge0$. At the upper light mass boundary the floor is 24.337 MeV per unit. Taking $\ell=0.86,B=1.10$ gives the following necessary costs.

| Ordinary families | Required $K$ at least | Extra light quarks at least | Extra width at least |
|---|---:|---:|---:|
| 4 | 6.414 | 2 | 34.42 MeV |
| 5 | 8.392 | 4 | 82.57 MeV |

**Every shifted pair.** For $n\ge1$, the two outer electric charges in triplet convention are $n+2/3$ and $-n-1/3$. Each has exactly one doublet component of one chirality, either handedness. If any quark in either sector is light, one Z coupling is fixed to $-Qs$. Minimizing the width over the other gives
$$
\Gamma\ge P Q^2s^2(1-4r)^{3/2}\frac{1+2r}{1-r}\ge101.58\ \mathrm{MeV}.
$$
The mass factor decreases over the light interval. If neither sector is light, two full units of Higgs weight must be above the cutoff and at most eight units are below it. Then
$$
\left|\sum_i\kappa_i F_i\right|\ge(2-8\epsilon)/L>1.614,\qquad
\lambda_{Zg}\le B L/(2-8\epsilon)<0.682 .
$$
The two branches exhaust the mass choices in this model. Even with $\ell=0.73$ and $B=1.15$ the corresponding heavy ceiling is 0.713 and the ordinary four-family width floor exceeds 25 MeV. [Sensitivity calculations](../../collection/Reference/bounds.txt)

**What survives.** Only the net three-family pattern can pass both benchmarks in this class. Ordinary three-family matter supplies an example. The conclusion does not exclude arbitrary completions with compensating width shifts, more Higgs fields, new loop contributions, strong coupling, modified production templates or nonrenormalizable masses. A precision claim requires a common electroweak and Higgs fit including those effects. The data were known when constructing the tests. This is a retrospective restriction on alternatives, with no independent confirmation of the observer postulates.
