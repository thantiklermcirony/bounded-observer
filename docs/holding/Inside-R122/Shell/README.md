[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Shell/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Two separated receivers can recover gravity from what each keeps

**Daniel John Murray · Bounded Observer R122 · Research draft**

[Calculation](../../../../papers/records-2026-12-25/Inside-R122/Shell/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R122/Shell/check.txt) · [Selected algebra in Lean](../../../../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R122/Shell/Shell-log.txt)

A spherical source spends some of its mass on an outward pulse. A nearer receiver stores part of the pulse and lets the rest pass. A farther receiver stores the remainder. Every one of these bodies gravitates. The pulse changes the geometry as it travels. This change makes the ratio between successive deposits drift in a measurable way.

**In the specified classical model, three pairs of cumulative energy deposits determine both the nearer receiver's unknown transmission fraction and the gravitational coupling in the chosen units.** Both are recoverable without knowing the source mass, its emission history, the masses of the receivers, a common clock origin or anything that happened to the pulse upstream of the nearer receiver. One needs calibrated local energies, the two areal radii, corresponding boundaries in the pulse and the stated physics **between** the receivers. A fourth pair tests the model. A hidden receiver can even imitate the entire energy curve and all relative clock increments at a different coupling. **The pressure supporting the far receiver resolves this ambiguity** for the matched layers studied here.

The same pulse leaves a bit readable at both sites. The example below puts numbers on a large difference in precision. Reading the bit tolerates errors of 0.02 and 0.20 energy units at the two sites. A conservative inversion certificate uses errors of at most $10^{-10}$ per cumulative energy reading. The example is synthetic. It provides a conditional consistency test of a gravitational solution.

## 1. An exact exterior, interior and material support

Take $c=1$, $G>0$, signature $(-,+,+,+)$ and no cosmological term. Use concentric timelike shells at fixed areal radii, a flat center, an initially static exterior and finite nonnegative outgoing null dust. All radii stay outside the corresponding Schwarzschild radii. In each gap use its own retarded coordinate $u$, mass $M(u)$ in energy units and metric

```math
 ds^2=-f\,du^2-2\,du\,dr+r^2d\Omega^2,\qquad
 f=1-2GM(u)/r,\qquad T_{uu}=-M_{,u}/(4\pi r^2).
```

This is outgoing Vaidya. Substitution gives Einstein tensor component $-2GM_{,u}/r^2$ along $du^2$, with the other components zero. A constant $M$ gives a Schwarzschild region. For the metric, junction convention and extrinsic curvature compare [Baccetti, Mann and Terno, Appendix B](https://arxiv.org/pdf/1610.07839#page=7). We keep both sides and allow surface pressure. The clocks in different gaps are related by the induced metric on each shell.

At a shell of radius $R$ let $x=\sqrt{f_{\rm in}}$, $y=\sqrt{f_{\rm out}}$ at the two faces, with $`0<y<x\le1`$. Proper time satisfies $`d\tau=x\,du_{\rm in}=y\,du_{\rm out}`$. For either face with lapse $z$, the outgoing local power integrated over the sphere is

```math
 L=-M_{,u}/z^2,\qquad R\,dz/d\tau=G L .
```

This follows by contracting the stress with the static orthonormal frame. Write $L_i,L_o$ for the two powers. With normal pointing toward increasing radius, $`K^\theta{}_\theta=z/R`$ and

```math
 K^\tau{}_\tau=\frac{1-z^2}{2Rz}+\frac{G L}{Rz}.
```

Indeed the radial acceleration uses $\Gamma^r_{uu}=(f_{,u}+ff_{,r})/2$ and its projection on the normal divides by $z^3$ after inserting the squared time tangent. The Israel jump with surface density $\sigma$ and tangential pressure $p$ gives
$$
 m=4\pi R^2\sigma=\frac{R}{G}(x-y),\qquad
 8\pi G R p=\frac{x-y}{2}\left(\frac1{xy}-1\right)
       +G\left(\frac{L_o}y-\frac{L_i}x\right). \tag{1}
$$
Consequently $\dot m=L_i-L_o$. The support does no area work. Between the source and the fully absorbing last receiver, each intermediate gap has an actual time-dependent mass. With no final transmission the total exterior mass is constant. The change in a gap mass generally differs from the pulse energy measured in a local frame.

**Matter assumption.** These are ideal pressure-supported layers. Equation (1) specifies the required surface stress on their static paths. It includes the momentum carried by the radiation. Local energy reservoirs and the supports contribute to $m$. The model assumes the ability to supply that stress as a function of state and local power. A dominant energy condition check below bounds its size. A causal, stable microscopic material realizing this stress during disturbances remains to be found. No off-equilibrium sound speed is inferred by differentiating the pressure along the forced trajectory.

## 2. The cost of writing a record

Let an intermediate layer transmit a fraction $k$ of the local power, $`0<k<1`$, equally for each radiation species. Choose its initial mass so that $y_0=kx_0$. Then $L_o=kL_i$ implies $y=kx$ through the whole pulse. The two power terms in (1) cancel identically. Conversely for a layer with this cancellation, differentiation of $\log(y/x)$ gives zero, forcing constant $k$ on the transmitting interval. The shell absorbs $(1-k)L_i$ while its pressure obeys $p/\sigma=(1/(xy)-1)/4$. The dominant energy condition $\sigma\ge|p|$ here holds exactly when $xy\ge1/5$. The product only increases. The matched initial mass is crucial to this cancellation. A constant transmission fraction alone suffices for the two-receiver inversion below.

The emitter has flat interior $x=1$ and no incoming power. For positive output the dominant energy condition in (1) becomes
$$
 G L_o\le (1-y)(5y-1)/2 .
$$
For $`1/5<y_0<y_1<1`$, integrating $`R\,dy/d\tau=G L_o`$ gives a sharp minimum duration within these surface-stress constraints,
$$
 \Delta\tau\ge
 \frac R2\log\frac{1-y_0}{1-y_1}+\frac R{10}\log\frac{5y_1-1}{5y_0-1}. \tag{2}
$$
Choose the power at equality in the first inequality for the fastest allowed evolution, or approximate this profile with smoothed ends. Exhausting the entire source at fixed radius takes infinite proper time. The bound can increase when other hardware constraints are included.

At the final absorber $L_o=0$ and $y$ is constant. Starting with $xy\ge1/5$, the remaining restriction is
$$
 G L_i\le (x-y)(3x+1/y)/2 .
$$
Thus a shell cannot absorb an arbitrarily abrupt finite pulse at fixed radius while respecting this stress bound. On any direct gap with positive mass the local energy received is strictly less than that emitted, by the redshift below. The sum of all proper energy deposits is therefore less than the source expenditure. If each reliable read requires its own deposit of at least $q>0$, an expenditure $P$ allows strictly fewer than $P/q$ such reads in this channel. This conditional cost does not apply to a transparent zero-deposit test.

## 3. The gap law and the clock comparison

Focus on one empty gap between layers at $`r<R`$. Here empty means that only the outgoing radiation occupies it. Write $a=r/R$, $y$ for the initial lapse on the **outer** face of the near layer, $x$ for the initial lapse on the **inner** face of the far layer. The same initial gap mass gives $x^2=1-a+a y^2$. Let $F$ be the cumulative energy leaving the near face in its local rest frame, $X$ the energy entering the far face in its frame, up to the same outgoing wavefront. The lapse changes at the two faces are $GF/r$ and $GX/R$. Thus
$$
 (x+GX/R)^2=1-a+a(y+GF/r)^2,\qquad
 X(F)=\frac R G\left[\sqrt{1-a+a(y+GF/r)^2}-x\right]. \tag{3}
$$
The speed of each wavefront is null. The outgoing radial rays have constant $u$. Corresponding time increments at the two sites satisfy
$$
 \frac{d\tau_{\rm far}}{d\tau_{\rm near}}=
 \frac{x+GX/R}{y+GF/r},\quad
 X'=\frac{y+GF/r}{x+GX/R},\quad X''=\frac{(1-a)G}{r(x+GX/R)^3}>0.
$$
The second derivative follows directly from (3). The power ratio is $(X')^2$. One factor shifts the energy and one stretches the interval. As long as the gap mass stays positive, $`0<X'<1`$. For every future causal tangent in this exterior $du\ge0$, with equality only along the radial outgoing null direction. The leading edge is the earliest causal influence of the emission. The exterior ahead of that edge stays in its old state.

For a leading edge sent after static preparation, clocks in the two initial static frames can be synchronized on one orthogonal static slice. In Schwarzschild time normalized for that gap the transit from $r$ to $R$ takes
$$
 \Delta t=(R-r)+2GM_0\log\frac{R-2GM_0}{r-2GM_0}.
$$
The far clock advances by $x\Delta t$. In a chain, multiply the prior arrival time on the near clock by $x/y$ before adding this transit. One-way delays use that synchronization convention. The energy inference uses no synchronization.

## 4. Recovering $G$ from local records alone

Expand (3). The positive constants $A=2ry/G$, $B=2rx/G$ satisfy
$$
 F^2+A F=B X+a X^2,\qquad G=2r\sqrt{\frac{1-a}{B^2-a A^2}}. \tag{4}
$$
For known $F$ and known radii, two nonzero distinct paired fluences determine $A,B$ because $X(F)/F$ is strictly increasing. Neither initial mass must be provided. With one pair only, varying $G$ near an interior solution and adjusting the initial lapse can keep the reading fixed. Indeed $X(F)=\int_0^F X'(v)dv$ increases strictly with $y$ at fixed positive $F$ and $G$.

Now drop the knowledge of $F$. A near receiver deposits $U$ and transmits $F=dU$ with unknown constant $d=k/(1-k)$. The far receiver deposits the whole $X$. Supply three distinct positive cumulative pairs $(U,X)$ identified by three successive radiation species. This uses only local deposits in matching calibrated units. Fit

```math
 U^2+A_*U=B_* X+C_*X^2 .
```

The fit is unique. Divide by $U$ and put $v=X/U$, $w=X^2/U$. The three rows are linear in $1,v,w$. The slopes $v$ strictly increase, and on the physical arc

```math
 w(v)=\frac{v^2(B_*v-A_*)}{1-C_*v^2},\quad
 B_*v>A_*,\quad 0<C_*v^2<1 .
```

Indeed $`v<d`$ for positive gap mass and $`C_*=a/d^2`$. All three factors $v^2$, $`B_*v-A_*`$ and $`(1-C_*v^2)^{-1}`$ are positive, increasing and convex there, the first strictly convex. Their product is strictly convex, so the three rows cannot be collinear. Recover

```math
 \boxed{d=\sqrt{a/C_*},\quad k=d/(1+d),\quad
 A=dA_*,\quad B=d^2B_*,\quad
 G=2r\sqrt{\frac{1-a}{B^2-aA^2}} .} \tag{5}
```

The initial lapses then follow from (4). Reject infeasible signs, lapse ranges, inferred negative masses, stress violations and any failed held-out record. In particular the fourth pair is determined by the first three. There is no general small-error guarantee when the curvature is tiny. A common unknown energy scale is degenerate with $G$. The numerical value of a dimensionful constant requires a choice of energy and length standards.

**Locality of the inference.** The source and any intermediate losses upstream of the nearer receiver can be arbitrary within the outgoing model. Equation (5) needs only the last two layers and their direct gap. Their records must eventually be compared. The outbound model by itself supplies no separate return channel or physical computation of the fit.

## 5. Hidden absorbers and a sum test

For a source at $r$ and receivers at $R_i$, choose the matched prescription of section 2 for every intermediate receiver. Take $k_N=0$ for full absorption at the end. Define $`K_i=\prod_{j<i}k_j`$, $a_i=r/R_i$. By composing squared lapses from (3), the current incoming lapse at receiver $i$ has square
$$
 x_i(F)^2=b_i+a_i K_i^2(y+GF/r)^2
$$
where $F$ is now the original source expenditure and $y$ its initial outer lapse. The constants obey $b_1=1-a_1$ and $b_{i+1}=1-R_i/R_{i+1}+(R_i/R_{i+1})k_i^2 b_i$. Receiver $i$ stores $D_i=(1-k_i)R_i(x_i(F)-x_i(0))/G$. Thus a fit $F^2+A_i F=B_iD_i+C_iD_i^2$ must obey
$$
 A_i=2ry/G,\qquad
 C_i=\frac{a_i}{K_i^2(1-k_i)^2},\qquad
 \boxed{\sum_{i=1}^N\sqrt{a_i/C_i}=1 .} \tag{6}
$$
Each positive weight is $K_i-K_{i+1}$, so omitting layers loses exactly their weights. These weights quantify fractions under the matched rule. Redshift prevents direct interpretation as ratios of raw deposits. No inference of a hidden receiver follows without testing the other assumptions. A calibration drift or different transfer physics can also break the sum.

A direct fit can give a wrong answer when an intervening absorber is ignored. In the example below, using two source-to-last energy pairs and assuming a direct gap gives $G=0.73910505$ in place of 1. An intermediate pair disagrees by about $0.0001036$ energy units. The fitted quadratic coefficient from three pairs is $0.548696845$ in place of $8/18$. It identifies the intermediate matched transmission $0.9$. A known direct gap is essential for (5). Even if unseen absorption can be detected by the larger array in (6), two final readers alone cannot certify the absence of a layer between them.

### Even all deposits and relative clock rates can give the wrong answer

Here there are just two observed receivers at $r,R$ with one or more unseen matched layers **between** them. Let $J$ be the product of the hidden transmissions. At a given boundary let $Y=y+G dU/r$ be the near outgoing lapse and $Z=x+GX/R$ the far incoming lapse. Composition gives
$$
 Z^2=b+aJ^2Y^2,\quad a=r/R,\qquad
 \frac{d\tau_{\rm far}}{d\tau_{\rm near}}=\frac{Z}{JY}.
$$
For a single hidden layer at $H$ transmitting $j$, $J=j$ and $b=1-a-(H-r)(1-j^2)/R$. The clock formula follows from multiplication of the successive lapse ratios. Put $\lambda=\sqrt{(1-a)/b}$. A fictitious direct gap with parameters
$$
 G'=\lambda G,\quad d'=Jd,\quad Y'=\lambda JY,\quad Z'=\lambda Z
$$
satisfies $Z'^2=1-a+aY'^2$. It has **the very same** $U,X$ at every boundary and $Z'/Y'=Z/(JY)$. Even a matched nearer shell has the same proper mass $rY/(Gd)$ under this substitution. The far initial proper mass can also be held fixed. The ambiguity concerns deposit curves and clock increments. An independently synchronized leading-edge measurement or additional observations are outside the comparison.

Take the two detector radii 12 and 18 below and add a hidden layer at 15 with $j=0.95$. The inferred direct $G'$ is 1.02530403 and the inferred nearer transmission 0.89528796. The actual values are 1 and 0.9. Both solutions have positive subunit lapses throughout, with the matched nearer interior lapse given by $Y'/k'$ for $k'=d'/(1+d')$. The smallest matched products exceed $1/5$. One may feed the fictitious near receiver the requisite input rate $`(1+d')\,dU/d\tau_{\rm near}`$ from an unspecified upstream region and take both histories as slow as needed to respect the terminal stress bound. This is an ambiguity of the link, with no claim that the upstream source is unchanged.

### The pressure holding the detector up breaks the ambiguity

The quadratic fit to the two deposited lists still works because $b>0$. Its coefficients now obey

```math
 B_*=\frac{2rx}{G J^2d^2},\qquad C_*=\frac{a}{J^2d^2}.
```

The strict convexity argument above still holds since the incoming energy slope is $dJ^2 Y/Z$ and $`C_*(X/U)^2<1`$. The fitted ratio

```math
 h=\frac{B_*}{2R C_*}=\frac{x}{G}
```

recovers the local lapse divided by the coupling without specifying any hidden transmission. The lapse itself depends on the upstream loads. Before arrival, measure the far shell's proper mass $m_f$ and static stress ratio $p_f/\sigma_f$. Its outer lapse is $G(h-m_f/R)$. Equation (1) now gives

```math
 \boxed{G=\Big[(1+4p_f/\sigma_f)\,h\,(h-m_f/R)\Big]^{-1/2}.} \tag{7}
```

Only the last radius is needed in (7). It uses the original surface stress law, calibrated mass and pressure, and the matched form of the hidden layers. In the direct case (5) and (7) must agree. The counterfeit scales the static factor $1+4p_f/\sigma_f$ by $1/\lambda^2$, which breaks the degeneracy for a nontrivial hidden layer. Equation (7) does not identify the individual hidden bodies. In particular $J$ and $d$ are still confounded in the transfer coefficient. Nonmatched losses, unknown pressure offsets or moving receiver surfaces can invalidate the construction.

## 6. Two enduring copies and an independent timing check

Choose $G=1$, radii $8,12,18$, source mass $m=2$ in proper units, hence initial outer lapse $y=3/4$. Send total proper energy $P=3/2$ over source duration $T=50$ with cumulative $F=P s^2(3-2s)$ for $s=\tau_{\rm source}/T\in[0,1]$. The first receiver transmits $k=0.9$ and starts matched. Its initial incoming lapse is $\sqrt{17/24}$. The final receiver begins with proper mass 2 and absorbs the remainder. The exterior mass is $4.13852758$ throughout. The pressure on the exact static trajectory is fixed by (1).

Use four distinguishable classical null species. They travel in disjoint successive portions of the pulse, all with the same absorption law. The total power is identical for both messages, so the metric and shell loads alone carry no sign of the bit. The first species ends at cumulative source energy $F_1=P/4$ for one message and $3P/4$ for the other. The next boundaries are $(F_1+P)/2$, $(F_1+3P)/4$ and $P$. Each receiver keeps the absorbed proper energy in separate stationary reservoirs by species. This assumes stable internal labels with identical contribution to pressure at equal energy and no conversion after deposition. The store grew at the expense of the passing pulse. Each shell element can use the same local rule, with known area and measured energy per area. No instantaneous communication around the sphere is required under exact spherical symmetry.

| First species ends at | First receiver's deposit for that species | Last receiver's deposit for that species |
|---:|---:|---:|
| 0.375 | 0.0338930648 | 0.2751879333 |
| 1.125 | 0.1042686834 | 0.8592679634 |
| Decision threshold | 0.07 | 0.65 |
| Certified absolute error tolerance | 0.02 | 0.20 |

These are simultaneous deterministic margins under the specified error bounds. No independent random-trial assumption is needed. The full deposits are 0.14059286 and 1.16695946. The pulse is localized radially and uniform in angle. The shell reservoirs are ideal classical memories.

For either message the first, second and final cumulative records suffice for (5). If each of those measured cumulative energies lies within $10^{-10}$ of its nominal value, exact rational interval propagation encloses $|k-0.9|<0.00013$ and $|G-1|<0.0011$. This includes both detectors' errors, with exact radii. A noise budget specified per species would need conversion to cumulative error. The unused third boundary provides a check. A fixed initial redshift model underestimates the first receiver's total incident energy by 0.06922938 units.

The two leading arrivals occur at local times approximately 5.239927 and 13.641515 under the static synchronization above. Integrating the successive clock ratios gives pulse durations 53.437930 and 58.035501 at the receivers. These are different observables from the delays. Neither receiver sees a signal before its leading front.

**Stress check and failed speedup.** Source power peaks at 0.045. Across the whole emission $3/4\le y\le15/16$, so its allowed maximum from section 2 is at least $(1/16)(11/4)/2>0.045$. At the matched receiver the initial product of lapses is $0.9(17/24)>1/5$. At the last shell the initial incoming lapse exceeds 0.8, the outer lapse exceeds 0.68, and the difference starts at $1/9$ and increases. Its allowed maximum is at least $(1/9)(3.4)/2>0.045$. The received powers are smaller than the emitted peak. Thus the stress bound holds everywhere. The source duration infimum (2) is about 5.77986. Compressing the same emission profile to duration 5 violates the source pressure bound even just at the midpoint.

## 7. What can actually be checked

Run **python -B check.py** with the Python 3.12 standard library. The [replay](../../../../papers/records-2026-12-25/Inside-R122/Shell/check.txt) includes 250 randomized direct transfers, inverse fits with known and fitted radius ratios, 2,001 pressure samples per shell, two hidden-layer checks and 150 randomly varied upstream absorbers. The final tests include 251 comparisons of the hidden-layer ambiguity and 80 pressure inversions with up to four unseen matched layers. The energy and pressure equalities are also derived above. The randomized calculations use high precision decimal arithmetic. Arrival and duration numbers are numerical illustrations. The bit margins and the last two energy-list error intervals use rational endpoints with square roots enclosed on a $10^{-15}$ grid.

Run **lean -j4 -DwarningAsError=true Shell.lean** with the project's mathlib available. [Shell.lean](../../../../papers/records-2026-12-25/Inside-R122/Shell/Shell.lean) contains 16 scalar statements on stress, lapse transfer, scaling, gain recovery, telescoping, strict energy loss and a failed timing choice. They do not formalize the Einstein equations, field junctions, continuum model, inverse rank argument or full error calculation.

The most informative attempted refutation would use the same tags with several emission profiles. Fit three pairs from the two terminal stores, then predict the fourth boundary, the ratios of infinitesimal clock intervals and the independent radial sum when the whole matched network is observable. The full transfer curve predicts a drift wherever the emitting body loses appreciable mass. In a weak and poorly resolved signal this can be indistinguishable from constant redshift.

The construction assumes the Einstein coupling it reconstructs. It does not explain why gravity has that form or supply a new measured value. Spatial propagation, energy exchange, storage and gravitational back reaction coexist in a classical solution with specified matter. Deriving the supports, the conversion from a quantum record into radiation, initial preparation, erasure and stable operation under nonspherical perturbations remain open.
