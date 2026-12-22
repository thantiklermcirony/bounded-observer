[All studies](../../ORDER.md) · [Original source](../../collection/Collective/Weak.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can one Higgs direction recover the matter charges?

**The Bounded Observer · Daniel John Murray · Research draft · 22 December 2026**  
[Previous classification](../Reference/Classification.md) · [Collider assumptions](../Reference/Data.md)

**Result.** Fix the global gauge group with blocks of sizes three and two. Require one repeated mixed weight, pairing after ordinary weak breaking, cancellation of one mixed anomaly and two bounds on the matter indices. Then the smallest possible sum of squared integer hypercharges is **360**. Only three ordinary net families attain it, up to overall conjugation. Every different net spectrum costs at least **480**. The first net spectrum containing a fermion with electric charge of magnitude above one costs **540**.

This is a statement about all finite spectra satisfying the assumptions below. A hypothetical colour vacuum and a requirement that one channel resolve the whole centre are absent. The price is that the group is now an input. Nothing in the argument says nature minimizes the trace. A second route uses a bound on individual electric charges instead.

## 1. What is assumed

Use finite sets of left-handed Weyl fields in four dimensions, conjugating right-handed fields. Take

$$
G=S(U(3)\times U(2)),\qquad
(A,B,z)\mapsto (z^{-2}A,z^3 B)
$$

from $SU(3)\times SU(2)\times U(1)$. Label each multiplet by $`(R,d)_q`$, where $R$ is its colour representation, $d$ its weak dimension and $q=6Y$ its integer charge on the indicated circle. The kernel has $z^6=1$, $A=z^2 I_3$ and $B=z^{-3}I_2$. If the colour centre acts with triality $\tau$ modulo three, descending to the quotient requires

$$
q\equiv -2\tau+3(d-1)\pmod 6,\qquad Q=T_3+q/6 .
$$

The weak scalar is $`(1,2)_3`$ with a neutral vacuum. The equation fixes the charge lattice and the unit of electric charge. It allows arbitrarily large charges. Colour singlets have integral $Q$.

For the classification count the **net** multiplicities, subtracting each conjugate representation and using one orientation per pair. Self-conjugate representations drop out. The actual spectrum can cost more. Give a representation of colour dimension $D$ the contributions

```math
C=d\,2T_c(R),\qquad W=D I_d,\qquad H=Dd q^2,\qquad
I_d=2T_w(d)=d(d^2-1)/6 .
```

Here $T_c(R)$ and $T_w(d)$ are Dynkin indices of the two simple groups with fundamental index $1/2$. The $T_3$ in $Q$ denotes the weak diagonal generator. The weak formula follows by summing twice the squares of its eigenvalues. Use $C,W,H$ for the totals over the actual Weyl fields and $C_{\rm net},W_{\rm net},H_{\rm net}$ for the totals with absolute net multiplicities. Each actual total bounds its net counterpart from above.

1. Some weight with nonzero colour and weak projections has excess of magnitude at least three over its opposite. This is an input about repeated **weights**. Different irreducible representations can contribute to the same weight.
2. After fixing the weak scalar, the spectrum on the remaining colour and electric torus contains equally many of each charged weight and its opposite. This necessary condition for full-rank ordinary masses allows neutral modes. Equality on the torus means equality with the dual as a character. Independence of irreducible colour characters therefore permits the pairing calculation separately at each colour representation and electric charge.
3. The local $SU(2)^2 U(1)$ anomaly vanishes, so $\sum D I_d q=0$ with physical multiplicities. Conjugate pairs cancel.
4. Require $C<33$ and $W<22$. These fermion inequalities follow from the one-loop asymptotic-freedom conditions with all fields active and nonnegative scalar contributions. See the [index convention and running assumptions](../Reference/Classification.md). They are assumptions about the ultraviolet matter content.

There is substantial precedent. [Froggatt, Smith and Nielsen](https://arxiv.org/pdf/hep-ph/9605251) use the quotient charge rule, mass groupings, anomaly cancellation and a small-representation criterion. Here the question is the exact cost of departures when one starts with a tripled mixed weight and allows arbitrary representations subject to the stated budgets.

## 2. The possible coloured weak multiplets

The anomaly implies $W$ is even. For odd $d$ the index $I_d$ is even, and for even $d$ the charge $q$ is odd. Reduce the anomaly modulo two to get $W\le20$.

For a coloured multiplet with $d\ge2$ the colour constraint gives $2T_c(R)\le16$. For Dynkin labels $(u,v)$ the dimension and index are

$$
D=(u+1)(v+1)(u+v+2)/2,\qquad
2T_c(R)=D(u^2+uv+v^2+3u+3v)/12 .
$$

These expressions increase in each label. Up to duality the allowed nontrivial representations are $3,6,8,10$ with doubled indices $1,5,6,15$. The next boundary labels $(2,1),(4,0)$ already cost 20 and 35. See [Kats and Strassler, Table 1 and Appendix A](https://arxiv.org/pdf/1204.1119#page=5). Each nonzero colour weight occurs once inside each of these representations. The $3,6,10$ are symmetric powers of the fundamental with one monomial per weight. The octet has one-dimensional root spaces and only its zero weight repeats.

A coloured weak quartet or larger would cost at least 30 in $W$. A coloured weak triplet would cost at least 12, so there could be at most one. Its nonzero weak weights have $T_3=\pm1$ and cannot coincide with those of a doublet. The repeated mixed weight must therefore involve at least three doublets. They cost at least nine, excluding every coloured weak triplet. Three doublets at triality zero cost at least 24, also impossible. The three required doublets consume at least six in $C$, excluding an additional decuplet doublet of cost 30.

Choose the orientation of the repeated weight to have triality one. The only doublets contributing are then $`(3,2)_{1+6j}`$ and $`(\bar6,2)_{1+6j}`$. Write their signed multiplicities as $p_j,r_j$ for $j\in\mathbb Z$. The three weights of $3$ occur also in $\bar6$ since the three weights of the defining representation sum to zero and the antisextet is the symmetric square of its dual. The other three weights of $\bar6$ cannot alone furnish a triple since three sextet doublets cost 30 in $C$ and 18 in $W$, and pairing would require additional colour cost. More directly, a nonzero finite sextet sequence requires at least two outer residual singlets of total colour cost ten. Indeed its largest and smallest occupied charges have unshared upper and lower components. Thus

$$
|p_j+r_j|\ge3 \quad\text{at some }j .
$$

An octet doublet could still occur elsewhere. A weak doublet of charge $q$ contributes residual charges $6Q=q+3,q-3$. Whenever an endpoint has no neighbouring doublet to cancel it, pairing requires the corresponding opposite weak singlet. This remains true when vectorlike matter is added, by working with the signed character.

## 3. A sharp trace bound

Suppose $H_{\rm net}<540$. Any positive outer shift $j\ge1$ of a triplet or antisextet costs at least $6\cdot7^2+3\cdot10^2=594$ from its doublet and upper singlet alone. Any lower endpoint $j\le-2$ costs more. Only $j=-1,0$ remain. Put

$$
U=|p_{-1}|+2|r_{-1}|,\qquad T=|p_0|+2|r_0|.
$$

The lower endpoint at $-1$ costs $342U$ from the doublet with $q=-5$ and opposite singlet with $|q|=8$. Thus $U\le1$ and the triple must be at zero, giving $T\ge3$. The central doublet with its upper partner costs $54T$. The shared charge $6Q=-2$ adds at least $12|T-U|$ by the reverse triangle inequality applied separately in the two colour representations.

An octet doublet has $q$ an odd multiple of three. Magnitude nine or greater alone exceeds the budget. Magnitude three costs at least $8(2\cdot3^2+6^2)=432$ including its charged partner, incompatible with $54T\ge162$. There is no net octet doublet.

If $U=1$, then $342U+54T+12|T-U|<540$ forces $T=3$, already spending 528. The remaining trace is below 12. The cheapest colourless weak multiplet with nonzero $q$ costs 18. The mixed anomaly would require $p_0+2r_0=5(p_{-1}+2r_{-1})$, impossible since the left magnitude is at most three and the right magnitude is five.

Thus only $p=p_0,r=r_0$ remain among coloured weak multiplets. Conjugate the spectrum if needed so $p+r\ge3$. The two residual singlets per doublet give $4|p|+20|r|\le C<33$. Hence $r=0$ or $1$ and $p\ge2$. With $t=p+2r\ge3$, the coloured net sector contributes exactly

$$
H_{\rm col}=66t,\qquad W_{\rm col}=3t,\qquad
\sum_{\rm col} D I_d q=3t .
$$

All remaining net weak singlets are fixed by the charged components of the weak multiplets. Any further weak singlets alone would have to be self-dual in aggregate under the residual group, and weak singlets already have $Q=q/6$.

### The remaining lepton charges

For colourless multiplets the weak budget is at most $20-3t\le11$. A quartet costs ten, requiring $t=3$ and leaving at most one doublet. The quartet has $q=3n$ for odd $n$ and contributes $10n$ to the anomaly divided by three. The remaining doublet would need $|q|\ge21$, already too expensive. Higher weak dimensions cost at least twenty.

The remaining colourless trace is below $540-66t\le342$. Only doublets with $|q|=3,9$ and triplets with $|q|=6$ can contribute to the net weak content. A triplet with $q=0$ is self-conjugate. Write $a,b,c$ for the signed counts in the respective positive orientations. The signed excesses at $Q=1,2$ before adding singlets are $a+b+c$ and $b+c$. Consequently

$$
a+3b+8c=-t,\qquad
H_{\rm lep}=18|a|+162|b|+108|c|+36|a+b+c|+144|b+c|.
$$

The formula counts the mandatory singlets only after cancellations. It allows all residual pairing patterns, including pairings between different weak dimensions.

* If $b+c\ne0$ and $|b|+|c|\ge2$, then $H_{\rm lep}\ge216+144=360$.
* If $|b|=1,c=0$, then $H_{\rm lep}=306+18|a|+36|a+b|<342$ forces $a=-b$. This would require $t\le2$.
* If $|c|=1,b=0$, then $252+18|a|+36|a+c|<342$ forces $|a|\le2$. Thus $t\ge6$ and $66t+252>540$.
* If $b=-c\ne0$, then $H_{\rm lep}=270|b|+54|a|$. The bound forces $|b|=1$ and the anomaly gives $a=5b-t$. Now $66t+H_{\rm lep}\ge66t+270+54(5-t)>540$.

Only $a=-t,b=c=0$ survives. In particular $H_{\rm net}=120t$.

## 4. A second route using only individual charges

Drop the trace bound. Instead assume every component of each weak nonsinglet with nonzero net multiplicity has $|Q|\le1$. This hypothesis is stronger than the integrality of colourless charges. It permits tests by looking for individual particles with larger charge.

Apply §2. A doublet has $|Q|\le1$ throughout only if $|q|\le3$. The triplet and antisextet doublets must have $q=1$ in our orientation. The same colour inequality gives $r=0,1$ and $t=p+2r\ge3$. A colourless weak triplet could only have $q=0$ and drops out of the net character. Larger weak multiplets are impossible. The only colourless weak doublets have $|q|=3$.

An octet doublet could have $q=3$ with signed multiplicity $s$. The mixed anomaly then requires colourless doublet excess of magnitude $|t+8s|$. For $s\ne0$,

$$
W\ge 3t+8|s|+|t+8s|\ge2t+16|s|\ge22 .
$$

Hence $s=0$. The remaining doublet excess is $-t$ at $q=3$, and $W\ge4t$ implies $t\le5$.

## 5. What survives and where the bounds break

Both routes end in the same form. Define the charged sectors

```math
B(R)=(R,2)_1\oplus(\bar R,1)_{-4}\oplus(\bar R,1)_2,\qquad
E=(1,2)_{-3}\oplus(1,1)_6 .
```

Up to conjugation the net spectrum is $p B(3)\oplus r B(\bar6)\oplus t E$ with $t=p+2r$. The exact possibilities are below.

| $p$ | $r$ | $t$ | $C_{\rm net}$ | $W_{\rm net}$ | $H_{\rm net}$ | Conditions allowing the row |
|---|---|---|---|---|---|---|
| 3 | 0 | 3 | 12 | 12 | 360 | Either route |
| 4 | 0 | 4 | 16 | 16 | 480 | Either route |
| 2 | 1 | 4 | 28 | 16 | 480 | Either route |
| 5 | 0 | 5 | 20 | 20 | 600 | Individual charge route |
| 3 | 1 | 5 | 32 | 20 | 600 | Individual charge route |

Every row is attained with the displayed fields and one weak scalar. The scalar adds $1/2$ to the weak running inequality. In $B(R)$ both weak components pair with conjugate singlets via the Higgs or its conjugate. Their colour cubic anomaly cancels and the colour-squared charge sum vanishes by $2-4+2=0$. The linear charge sum vanishes in each sector. Each $B(R)$ contributes $-54\dim R$ to the cubic charge sum and $E$ contributes 162. These cancel by $3p+6r=3t$. There are $4t$ weak doublets counting colour, an even number. In the sextet rows, the shared weights described in §2 supply the triple.

**Sharp consequences.** The assumptions in §1 already give a unique minimum of $H_{\rm net}$ and a gap of 120 to the next net spectrum. Indeed, the proof classified every potential competitor below 540. An actual Weyl trace $H<480$ suffices to force the first row. The minimum does not determine neutral singlets, self-conjugate matter or the full physical spectrum.

At exactly 540 there is a different solution with the same three ordinary coloured sectors. Replace the three copies of $E$ by

```math
(1,2)_{-9}\oplus(1,1)_6\oplus(1,1)_{12}.
```

The weak doublet has $Q=-1,-2$. Both admit renormalizable masses with the ordinary scalar. Its mixed anomaly contribution $-9$ offsets the mixed contribution of the quarks. The colourless linear and cubic sums are zero and 486 respectively, cancelling the corresponding quark sums. The weak doublet count is even. The total is $C=12$, $W=10$, $H=198+342=540$. This is a counterexample to uniqueness from integer colourless charges, one Higgs direction, charged masses, anomaly cancellation and the running bounds alone. It is a mathematical comparison, with a different lepton sector from the observed one.

## 6. A conditional collider check on the sextet rows

Adopt the [previous Higgs and Z benchmarks](../Reference/Data.md) in full, extending the quark loop to colour sextets. In particular use one Higgs doublet with renormalizable masses, no extra cancelling amplitudes, the stated leading-order formulas, an allowance of 10 MeV for additional positive Z widths with familiar partial widths retained, and the assumed gluon coupling extraction. The ordinary four- and five-family rows already fail those joint tests in that model.

For a sextet row $W\ge16$ leaves no room for a further vectorlike coloured doublet pair, which would add at least six. Also $C\ge28$ leaves no room for a conjugate pair of sextet weak singlets, which would add ten. Colour forbids mixing with triplets. Both sextet Dirac states therefore receive their full mass from the Higgs. Their normalized diagonal Higgs couplings are one. Consider just the state of charge $2/3$.

* For $`m<m_h/4`$, its chiral couplings have magnitudes $1/2-u$ and $u$ with $u=2\sin^2\theta_W/3$. Dropping the nonnegative vector term in the previous width formula gives a partial width at least
  $$
  \frac{2G_F M_Z^3}{\sqrt2\pi}
  \left(1-\frac{m_h^2}{4M_Z^2}\right)^{3/2}
  \big[(1/2-u)^2+u^2\big] >218\ {\rm MeV}.
  $$
  The factor of two relative to a triplet counts the six colours. The benchmark treats the sextet state as additional to the familiar Z final states.
* For $m\ge m_h/4$ the previous loop projection $J$ is at least one for that state before the colour factor. The gluon amplitude contains a trace of two colour generators, giving $T_c(\bar6)/T_c(3)=5$. See [Ilisie and Pich](https://arxiv.org/pdf/1202.3420) for the exotic-quark loop. The other sextet state has weight five and the triplet sector has total Higgs weight $2p$ with nonnegative individual weights by the earlier projector calculation. The projected sum is at least $5-(5+2p)0.01082>4.88$. The benchmark requires at most $`\sqrt{1+4/\pi^2}\,1.10/0.86<1.52`$.

Within this comparison either route leaves only the three ordinary net families. The charge limits in §§3–4 are separate hypotheses. Neither follows from a collider search over a finite energy range. The collider step also depends on the adopted loop, width and mixing model. This analytic argument does not derive the group, explain the mixed triple or establish a measured upper bound on the trace.
