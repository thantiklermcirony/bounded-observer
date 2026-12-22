[All studies](../../ORDER.md) · [Original source](../../collection/Collective/Rival.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can two signals hide a different particle spectrum?

**The Bounded Observer · Daniel John Murray · 22 December 2026 · Research draft**  
[Earlier classification](../Reference/Classification.md) · [One Higgs direction](Weak.md) · [Clock calculation](../../collection/Collective/history.py) · [Collider calculation](../../collection/Collective/collider.py) · [Results](../../collection/Collective/collider.txt)

**Two possible worlds give a reader the same rule for combining two signals.** Both admit charged masses, and the chosen apparatus can have the same total energy in both. Yet the charge assignments make different demands on an electron–positron collider. A calculation using seven CLEO measurements finds a conflict for the minimal two-colour model even with six freely chosen masses. Small changes to the allowed correction or to the particle list can remove the conflict.

## 1. Two ways to identify a central phase

Let $U,V$ be defining complex representations of sizes $n,2$ in $G=S(U(n)\times U(2))$. A central transport multiplies each by a scalar. The ordinary choice $n=3$ has centre $(z^{-2}I_3,z^3I_2)$. The rival $n=2$ has centre $(zI_2,(-1)^s z^{-1}I_2)$, where $|z|=1$ and $s\in\mathbb Z_2$. Denote the ordinary character by its exponent $q$ in $z^q$ and the rival one by $(q,r)$ in $z^q(-1)^{rs}$.

| Channel | Ordinary representation | Ordinary $q$ | Rival representation | Rival $(q,r)$ |
|---|---|---:|---|---:|
| $A$ | $`U^*`$ | $2$ | $U$ | $(1,0)$ |
| $B$ | $`V^*`$ | $-3$ | $`V^*`$ | $(1,1)$ |
| $C$ | $U\otimes V$ | $1$ | $`U^*\otimes V`$ | $(-2,1)$ |
| $D$ | $\det V$ | $6$ | $\det V$ | $(-2,0)$ |

In each row a character specifies the response to a loop in the centre. The pair $A,B$ determines the central transport. In the ordinary case the product of the two phases is $z^{-1}$. In the rival case the first gives $z$ and their ratio gives $(-1)^s$. No single character can resolve the rival centre since its subgroup of elements of order dividing two has four members and a circle has only two such elements.

In both cases $`C=(A\otimes B)^*`$. Its phase is the inverse of the product of the first two. Thus a reader can succeed at forecasting $C$ without discovering which centre it inhabits. Restricting $z$ to sixth roots gives the [finite learning problem](../../collection/Collective/Signal.lean). The phase identity itself holds on the full centre.

## 2. Can the matter actually acquire masses?

Set $W=U\oplus V$ and $t=\det V$. Use left-handed Weyl fields throughout. For three colours one ordinary copy is $\Lambda^{\rm even}W$ with an optional neutral singlet. Here $\chi\in\Lambda^2 W$ and $`\psi\in W^*\simeq\Lambda^4 W`$ contain the charged matter. With a weak defining scalar $v$, the contractions $`[\chi\wedge\chi\wedge v]_{\rm top}`$ and $\psi(\iota_{v^\dagger}\chi)$ pair the charged states. The first pairing is symmetric in the two degree-two forms. One can use nonsingular family matrices.

For two colours take three copies of the [equal-block example](../Reference/Classification.md#6-the-two-largest-physical-assumptions), each containing

```math
E=t\,\Lambda^{\rm even}W,\qquad O=t^{-1}\Lambda^{\rm odd}W.
```

A term of degree $i$ in $U$ and $j$ in $V$ has $q=i-j-2$ for even total degree and $q=i-j+2$ for odd degree. In both cases $r=j\bmod 2$. With the weak scalar assigned hypercharge $+1/2$, the ordinary convention is $Q=T_3+q/6$ and the rival convention is $Q=T_3-q/2$. The following rows give **one rival copy**.

| Simple-factor dimensions | $(q,r)$ | Copies | Electric charges in each weak multiplet |
|---|---:|---:|---|
| $(2,2)$ | $(-2,1)$ | 1 | $3/2,\ 1/2$ |
| $(2,1)$ | $(1,0)$ | 1 | $-1/2$ |
| $(2,1)$ | $(3,0)$ | 1 | $-3/2$ |
| $(1,2)$ | $(1,1)$ | 1 | $0,\ -1$ |
| $(1,2)$ | $(3,1)$ | 1 | $-1,\ -2$ |
| $(1,1)$ | $(-2,0)$ | 2 | $1$ |
| $(1,1)$ | $(-4,0)$ | 1 | $2$ |
| $(1,1)$ | $(0,0)$ | 1 | $0$ |

There is an explicit full-rank Yukawa coupling. Write $\iota$ for contraction, and take the top exterior component using $\det W=1$. Contract the two Weyl indices in the usual Lorentz scalar.

```math
\big[E\wedge (v\wedge+\iota_{v^\dagger})O\big]_{\rm top}.
```

The twists cancel. The operator in parentheses squares to $`\|v\|^2`$, so it maps the odd forms bijectively to even forms when the scalar is nonzero. The top pairing on even forms is nondegenerate. This works for one defining vacuum in either block. The displayed common coupling proves existence. The gauge group also permits separate Yukawa matrices for the two charged colour sectors. The collider calculation grants six independent masses.

Each copy costs four in the doubled index of each simple factor. Three copies give $12<22$ on each side, with room for a complex defining scalar costing $1/2$. The local anomaly sums cancel. The [calculation](../../collection/Collective/collider.py) checks the linear, cubic and both mixed sums, and each $SU(2)$ sees twelve doublets over the three copies.

One can check global gauge anomalies on ordinary spin spacetime too. Lift $SU(4)$ acting on $W$ to $\mathrm{Spin}(8)$, and use $t$ in $\mathrm{Spin}(2)=U(1)$. Under their product map to $\mathrm{Spin}(10)$, a half-spinor restricts to precisely $E\oplus O$ by choosing the orientation of the last plane. Its two eight-dimensional pieces have opposite circle charges. The parent group has no perturbative cubic gauge anomaly and $`\Omega^{\rm Spin}_5(B\mathrm{Spin}(10))=0`$ by [Wan and Wang, Table 21](https://arxiv.org/pdf/1910.14668#page=58). The representation inherits cancellation by restriction. This argument assumes a spin structure and does not add the parent group's gauge bosons.

## 3. Matching the gravitational load

In the [electric loop model](../Reference/Record.md), let $X,Y$ be the simple-factor fundamental contributions to the energies, and let $\gamma>0$ multiply the squared continuous centre charge. The ideal electric Laplacian assigns no independent cost to the discrete centre label. Write $a,b$ for the continuous integer charges of $A,B$ and $d$ for that of $D$. Then
$$
E_A=X+\gamma a^2,\quad E_B=Y+\gamma b^2,\quad
E_C=X+Y+\gamma(a+b)^2,\quad E_D=\gamma d^2.
$$

For general block sizes $n,m$ let $g=\gcd(n,m)$. Primitive continuous centre exponents on the defining blocks are $m/g,-n/g$, up to simultaneous reversal. Allow either fundamental or dual and call **the signs of the resulting charges** $\sigma_1,\sigma_2$. Then $a=\sigma_1m/g,\ b=\sigma_2n/g,\ |d|=nm/g$, so
$$
\boxed{\frac{E_C-E_A-E_B}{E_D}=\frac{2\sigma_1\sigma_2}{nm}.}
$$
This assumes the specified representations, additive Laplacians and a common energy convention. Arbitrary determinant twists or representation-dependent source costs change the test. The magnitude gives the product of the two sizes. Different factorizations can share a product.

| Blocks | $X=Y$ | $\gamma$ | $E_A$ | $E_B$ | $E_C$ | $E_D$ | Contrast |
|---|---:|---:|---:|---:|---:|---:|---:|
| $3+2$ | $47/72$ | $1/36$ | $55/72$ | $65/72$ | $4/3$ | $1$ | $-1/3$ |
| $2+2$ | $3/8$ | $1/4$ | $5/8$ | $5/8$ | $7/4$ | $1$ | $1/2$ |

In both preparations $E_A+E_B+E_C=3$ and $E_D=1$. This matches the contributions used in the [homogeneous clock calculation](../../collection/Collective/history.txt) for the same copies and clock settings. It does not match arbitrary stresses, vacuum energies or the entire cosmology. Separately measuring the four energies could distinguish the models despite their equal totals.

## 4. What the collider can test

Use the continuum ratio $R$ of the hadronic cross section to the point muon cross section at centre-of-mass energy $E$. The [CLEO measurements, Table VII](https://arxiv.org/pdf/0706.2813#page=15) give seven estimates. For each take the central value plus or minus three times the quadrature sum of its statistical, common systematic and uncorrelated systematic errors. We allow independent movement within the resulting boxes even for the common component. These are sensitivity intervals. The 21 pairs share data and do not constitute independent tests.

Use a photon-mediated, free Dirac continuum as the leading model. A colour multiplicity $N_c$, charge $Q$ and fixed mass $m$ contribute $N_c Q^2 f(4m^2/E^2)$, where
$$
f(x)=\sqrt{1-x}(1+x/2)\quad (0\le x\le1),\qquad f(x)=0\quad(x>1).
$$
This is the [Born velocity factor, Eq. 3](https://arxiv.org/pdf/hep-ph/9603313#page=2). Denote the sum by $R_0(E)$ and allow $R(E)=c(E)R_0(E)$ with **independent** $0.90\le c(E)\le1.20$. This range is a chosen stress test. No calculation of two-colour strong interactions establishes these bounds.

The rival has three colour-doublet Dirac particles of charge magnitude $1/2$ and three of magnitude $3/2$. Their individual weights are $1/2$ and $9/2$. At 6.964 GeV the lower end of the CLEO box requires $R_0\ge 3.3905006/1.20\simeq2.8254172$. The three small-charge channels together can supply only $1.5$. At least one large-charge channel must already be open.

### A bound for every choice of six masses

Let $L$ be the lower required Born sum at the low point, with $`1.5<L\le w=4.5`$. Choose one open large-charge channel contributing $y>0$ there. At a higher energy it supplies
$$
G(y)=w f\big(q f^{-1}(y/w)\big),\quad q=(E_{\rm low}/E_{\rm high})^2,
$$
where the inverse uses $[0,1]$. The other contributions cannot decrease. With $x=f^{-1}(y/w)$, differentiation gives
$$
G'(y)=q^2\sqrt{\frac{1-x}{1-qx}}\in[0,1].
$$
Thus $G(y)+\max(0,L-y)$ has its minimum at $y=L$. This proves the **sharp** lower bound $R_0(E_{\rm high})\ge G(L)$. One channel alone can attain it by choosing its mass accordingly and keeping all other thresholds above the high point. No discrete scan of masses enters the proof.

Using 6.964 GeV as the low point gives these results. The last column subtracts the experimental upper edge from the lowest permitted prediction. A positive value is a conflict.

| Energy in GeV | CLEO interval | Minimum corrected prediction | Gap |
|---:|---:|---:|---:|
| 6.964 | 3.390501–3.803499 | input | |
| 7.380 | 3.357322–3.742678 | 2.950535 | −0.792143 |
| 8.380 | 3.373306–3.778694 | 3.460031 | −0.318664 |
| 9.432 | 3.282514–3.737486 | 3.705675 | −0.031811 |
| 9.996 | 3.265377–3.728623 | 3.783521 | **+0.054899** |
| 10.330 | 3.250532–3.731468 | 3.819099 | **+0.087631** |
| 10.538 | 3.341819–3.840181 | 3.838211 | −0.001970 |

The most widely separated pair just misses a conflict. The [full comparison](../../collection/Collective/collider.txt) tests all 21 pairs. A third conflict comes from 7.380 and 10.330 GeV. A separate rational calculation avoids relying on the last digits. At the low point $L>2.8254$ and $4.5 f(0.7987)<2.8254$. At 10.330 the corrected prediction must exceed $3.8190$, while the experimental upper edge is below $3.7315$. Squaring positive quantities verifies these inequalities exactly.

## 5. Where the discrimination fails

* **Different corrections.** Keep the ceiling at 1.20. The largest compatible lower factor is approximately **0.8793491**. The strongest pair supplies the upper bound on that factor. A single large-charge particle of mass about 3.111818 GeV, with the other five thresholds closed, attains it within rounding across all seven rows. For an interior example the [script](../../collection/Collective/collider.py) uses mass 3.11 GeV and a floor of 0.879. These choices followed inspection of the data.
* **Extra coloured particles.** Add four light vectorlike Dirac copies of $U$ with charge magnitude $1/2$. Keep the three original low-charge particles light and all high-charge thresholds closed. In the massless approximation $R_0=7/2$ lies inside every interval with $c=1$. The added fields cost eight in the doubled colour index, leaving $20<22$ before scalars. This is a counterexample to a general exclusion based on this ratio.
* **Ordinary control.** Four light ordinary flavours give $R_0=10/3$. A fixed factor 1.06 puts all seven predictions inside the intervals. This checks the scale of the test. It does not estimate the strong coupling or determine the number of colours independently.
* **Reinterpreting the data.** CLEO used hadronic selection, detector simulations, backgrounds and radiative and resonance corrections [described in §§IV–VI](https://arxiv.org/pdf/0706.2813#page=11). A new confining sector could change fragmentation, visible multiplicities, thresholds and the event sample. The calculation assumes the published continuum extraction still applies. Near a heavy threshold even ordinary QCD requires more care, as discussed by [Kühn and Steinhauser](https://arxiv.org/pdf/hep-ph/0109084#page=2).

The empirical result concerns a six-channel continuum model within a specified correction range. The reader's success at combining signals and the two-colour model's failure in this test answer different questions. Neither establishes that observation determines the particle spectrum.
