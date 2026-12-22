[All studies](../../ORDER.md) · [Original source](../../collection/Matter/Forces.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can one trace also set the three force strengths?

[Main result](README.md) · [Selection theorem](Selection.md) · [Independent arithmetic](../../collection/Matter/running.py) · [Outputs](../../collection/Matter/running.txt)

**The minimal proposal fails this test.** The charge pattern fixes useful ratios of trace norms. Equating those ratios with physical kinetic coefficients at a common scale is a much stronger demand. With the ordinary particle spectrum at one loop, no choice of that scale works. We can bound how much mass splitting a particular extension needs to repair it.

## 1. A scale-independent obstruction

For the charged family, the traces of $Y^2$, of a normalized colour generator squared and of a normalized weak generator squared are respectively $10/3,2,2$. This follows by summing the [weights](../../collection/Matter/spectrum.txt). If a single quadratic trace sets all three inverse kinetic coefficients at a scale $M$, then
$$
 g_1^2=\tfrac53 g_Y^2=g_2^2=g_3^2
$$
there. This extra identification is related to the [earlier comparison metric](Matter.md) and [composition rule](../Return-Field/Composition.md). Invariance under the separate simple factors generally permits independent coefficients. The equality is a hypothesis.

Write $a_i=\alpha_i^{-1}$, $\alpha_i=g_i^2/(4\pi)$. Use a one-loop common starting scale $M_Z$ with all ordinary fields active, one complex Higgs doublet, no threshold matching corrections, no gravitational running and no two-loop terms. For a numerical benchmark take $A=\hat\alpha^{-1}=127.930$, $s=\sin^2\hat\theta=0.23122$, $\alpha_s=0.1187$ following the representative [PDG electroweak inputs](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf#page=15) and [Table 10.2](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf#page=23). This uses a five-flavour electromagnetic input and the example strong coupling from its discussion as approximate boundary conditions. It omits finite top and electroweak matching. It is a transparent leading-order benchmark, not a precision fit.

$$
 a=(3A(1-s)/5,As,\alpha_s^{-1})=(59.0100,29.5800,8.4246).
$$
With $d a_i/d\log\mu=-b_i/(2\pi)$, the [one-loop rule](https://arxiv.org/pdf/hep-ph/0211440#page=3) gives
$$
 b=(4g/3+1/10,\ (4g-22)/3+1/6,\ (4g-33)/3).
$$
In the abelian coefficient use index $(3/5)Y^2$ including multiplicities. Each family shifts all three coefficients equally. Write $B=b_1-b_2=109/15$, $C=b_2-b_3=23/6$ and
$$
 R(v)=B(v_2-v_3)-C(v_1-v_2).
$$
A common inverse coupling adds the same number to each entry. A common change of scale moves the inverse couplings along $b$. Both shifts give zero under $R$. The observed benchmark gives **$R(a)=40.9139$**. The first two couplings meet at $\log(M/M_Z)=25.447$, while the last two meet at 34.676. If the first pair set the answer the implied $\alpha_s(M_Z)$ would be **0.07115**. This calculation illustrates the familiar failure of simple nonsupersymmetric unification. Extra complete unsplit families cannot change this one-loop mismatch.

## 2. How much freedom could the same labels supply?

Restrict this test to exactly three chiral families plus any number of extra vectorlike pairs from entire binary exterior multiplets, one ordinary complex Higgs doublet and no other charged content. Extra singlets make no difference. This is **narrower** than the selection theorem, which constrains net chirality alone. Write $p$ for the number of conjugate fundamental pairs and $q$ for the conjugate rank-two pairs. Every fermion has an ordinary positive kinetic term. Allow arbitrary masses for each irreducible fragment between $M_Z$ and $M$, treating them as step thresholds. For repeated fragments use the lists of mass eigenvalues.

The weak running sign gives
$$
 4g+2p+6q+\tfrac12<22.
$$
At $g=3$ this means $p+3q\le4$. This restriction matters. Without it, adding ever more charged matter could hide the discrepancy in ever smaller individual splittings. The strong running bound is weaker here.

A Dirac fragment contributes $c_i=4T_i/3$ to $b_i$. The following labels stand for conjugate pairs with either orientation.

| Parent | Fragment | $(c_1,c_2,c_3)$ | $R(c)$ |
|---|---|---|---:|
| 5 | colour triplet D | $(4/15,0,2/3)$ | $-88/15$ |
| 5 | weak doublet L | $(2/5,2/3,0)$ | $88/15$ |
| 10 | quark doublet Q | $(2/15,2,4/3)$ | $12$ |
| 10 | conjugate up U | $(16/15,0,2/3)$ | $-134/15$ |
| 10 | charged singlet E | $(4/5,0,0)$ | $-46/15$ |

Within either parent the last column sums to zero. With $\ell_j=\log(M/m_j)$, a common coupling would require
$$
 2\pi R(a)=\sum_j R(c_j)\ell_j .
$$
Let $D$ be the largest log mass span within any added parent. When equal fragments mix, the bound holds for any grouping into complete parents. Subtract the smallest $\ell$ within each group. The remaining log intervals are between zero and $D$, giving
$$
 2\pi R(a)\le(88p/15+12q)D\le (352/15)D.
$$
Thus at least one parent must span a mass factor of **$\exp D\ge57,220$** on these central inputs. The optimum uses four fundamental pairs. For a single such pair the required span is larger than the entire interval up to the proposed matching scale, excluding that repair. A single rank-two pair would require a factor of about two billion.

The bound is attainable within the stated approximation. Set all four doublet log masses relative to $M_Z$ to 13.10028944 and all four triplet log masses to 24.05496078. The matching log scale is 27.05496078 and the common inverse coupling is 37.29287549. [The calculation](../../collection/Matter/running.py) checks the three equations together. This example was constructed to solve those equations. It supplies no evidence those particles exist or that such mass ratios arise dynamically.

For a sensitivity check take $127.85\le A\le128.01$, $0.23092\le s\le0.23152$, $0.1137\le\alpha_s\le0.1237$. The extrema of $R$ occur at corners since it is separately affine in $A,s,1/\alpha_s$. The lower bound on the mass ratio runs from about 23,841 to 129,586. These are input boxes, not confidence intervals or a higher-order uncertainty budget. The [extra rows](../../collection/Matter/running.txt) at four families are formal common-starting-scale comparisons, excluding realistic sequential mass thresholds.

## 3. Decision

Keep the result about the representation. Reject the simplest one-scale trace hypothesis in this approximation. An actual explanation of the coupling strengths would require a physical reason for the boundary relation, a mechanism setting any extra masses or other corrections, and a matched calculation at the precision of the data. The result here neither establishes a high-energy unified force nor rules out other unification mechanisms. See [vectorlike threshold models](https://arxiv.org/abs/hep-ph/0701136) for earlier work with differing assumptions.
