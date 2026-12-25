# Can equilibrium population ratios pick out a light cone?

**R167 · A finite test, a geometric reconstruction and a redshift calibration**

[Overview](README.md) · [Checks](Checks.md) · [Exact examples](gravity.py) · [Transcript](gravity.txt)

Take four preparations and resolve the same four excitations in each. The sixteen population ratios below pass every available triangle comparison. **No Lorentz cone of any dimension can represent them as positive energy readings.** Adding unobserved transfers or extra spatial directions cannot rescue this table. Yet independent two-level systems at equilibrium realize it immediately.

There is also a positive result. For a sufficiently rich family of preparations, a reciprocity condition on log population ratios selects an ellipsoid and its Lorentzian cone. The resulting cone bounds the energy cost of transfers. A separate test has to link it to the fastest signal. At stationary sites a different comparison fixes the gravitational redshift if a local gap is held fixed. We give failures for both identifications.

## 1. What the observer records

Index preparations by $i$ and resolved transfers by $j$. Measure the probabilities of the two ends of each transition, both positive. Use

$$
L_{ij}=\log\frac{p_i(\text{lower state of }j)}{p_i(\text{upper state of }j)}>0.
$$

Choose the orientation consistently across preparations. Count individual states, or correct for known degeneracies. Independent preparations multiply probabilities and add these costs. A Gibbs state with inverse temperature $\beta$ gives cost $\beta\Delta E$ in the absence of other exchanged charges. Extra conserved charges, reservoirs and conditioning can alter that formula. A positive table alone does not establish Gibbs preparation.

**Hypothesis to test.** In some finite dimension, one future timelike vector $b_i$ per preparation and one future causal vector $k_j$ per transfer satisfy

$$
L_{ij}=b_i^0 k_j^0-\mathbf b_i\cdot\mathbf k_j,\qquad
b_i^0>|\mathbf b_i|,\qquad k_j^0\ge|\mathbf k_j|.
\tag{1}
$$

This is a single Lorentz cone with a linear energy pairing. The scale of each preparation is free. These vectors need not have known coordinates. Here and below a causal vector may lie on the boundary. The physical interpretation of (1) would require the same neutral transfers and a common energy and momentum accounting across preparations. A failure can reject that interpretation even when spacetime itself is Lorentzian.

### A complete criterion for a finite positive table

Normalize each row by its sum over the selected columns, $P_{ij}=L_{ij}/\sum_h L_{ih}$. These are shares of total log cost. They are not the measured populations.

**Theorem.** Equation (1) holds exactly when there is a closed solid ellipsoid in the affine hull of the normalized rows, contained in the probability simplex, with every row in its relative interior. A point counts as a zero-dimensional ellipsoid. The minimum vector dimension, including the time coordinate, is then $`\mathrm{rank}\,L`$, allowing a one-dimensional positive ray.

**Proof.** If $\sum_j k_j$ is null, equality in the triangle inequality forces the transfers onto one common ray and all normalized rows are identical. Otherwise their sum is timelike. Choose a time axis along it by taking its normalized vector and a basis orthonormal for the negative of the form on its orthogonal complement. The complement is negative definite by Cauchy–Schwarz. This gives

$$
P_{ij}=w_j+\mathbf h_j\cdot\mathbf v_i,\qquad
|\mathbf v_i|<1,\quad |\mathbf h_j|\le w_j,\quad
\sum_j w_j=1,\quad\sum_j\mathbf h_j=0 .
\tag{2}
$$

Indeed $\mathbf v_i=\mathbf b_i/b_i^0$, and $(w_j,-\mathbf h_j)$ is $k_j$ divided by the time component of the sum. The image of the closed unit ball under this affine map is an ellipsoid inside the simplex, possibly of smaller dimension than the ball by singular value decomposition. Images of interior points are relatively interior. Intersect with the affine hull of the rows. Restricting the defining quadratic to this hull gives another solid ellipsoid since the intersection meets the interior.

Conversely parameterize such an ellipsoid by the unit ball in its affine dimension. Coordinate nonnegativity and the unit row sum give exactly the inequalities and sum conditions in (2). Take $k_j=(w_j,-\mathbf h_j)$ and $b_i=(\sum_h L_{ih})(1,\mathbf v_i)$. The affine dimension of the rows is $`\mathrm{rank}\,L-1`$ since each row sums to one. This gives the claimed dimension, and any bilinear factorization needs at least the matrix rank.

The criterion tests existence for the selected entries. A fit does not prove that the rest of the transfers obey it. A failure excludes every larger table with these entries because (1) restricts to every subtable. This is a cone factorization question. For the general framework see [Gouveia, Parrilo and Thomas](https://arxiv.org/abs/1308.2162).

## 2. Finite tests immune to missing channels

First, (2) implies $\sum_j\max_i P_{ij}<2$, since each entry is strictly below $2w_j$. The sum of column maxima also occurs in communication matrix theory. [Heinosaari, Kerppo and Leppäjärvi, Proposition 8](https://arxiv.org/pdf/2003.05264) A three-by-three cost table with diagonal nine and other entries one gives $27/11$, already impossible. Any positive table with at most two rows or two columns has normalized affine dimension at most one and fits by extending its interval slightly inside the simplex. Thus a three-by-three exclusion uses the smallest possible numbers of rows and columns.

A different test catches tables passing the first bound. Label four rows by $`(s,t)\in\{-1,1\}^2`$. Use four columns and write $\mathbb E$ for the equally weighted mean over the rows. Put

```math
a=\mathbb E\,s(P_1-P_2),\qquad b=\mathbb E\,t(P_3-P_4).
```

Then (1) forces

$$
\boxed{|a|^{2/3}+|b|^{2/3}<1.}
\tag{3}
$$

Indeed let $`x=\mathbb E\,s\mathbf v_{st}`$, $`y=\mathbb E\,t\mathbf v_{st}`$. Orthogonality of the two sign functions gives $|x|^2+|y|^2\le\mathbb E|\mathbf v_{st}|^2<1$. With $w=w_1+w_2$, (2) gives $|a|\le w|x|$ and $|b|\le(1-w)|y|$. Hölder with exponents $3/2,3$ bounds the left side by $(w+1-w)^{2/3}(|x|^2+|y|^2)^{1/3}$. This proves (3). If null preparation vectors were allowed, the weak inequality would still hold.

Consider the family

```math
L_{st}=(1+rs,\,1-rs,\,1+rt,\,1-rt),\qquad 0<r<1 .
\tag{4}
```

The column maxima sum is $1+r<2$. Both contrasts are $r/2$, so the cube of the left side of (3) is $2r^2$. The critical value $1/\sqrt2$ is sharp. Below it, take $\mathbf v_{st}=r(s,t)$ and the four transfer vectors with unit time components and spatial parts $-e_1,e_1,-e_2,e_2$. At $r=4/5$ the cubed score is $32/25>1$.

All four rows can be obtained by equilibrating four independent binary modes with the gaps in that row at inverse temperature one. Equivalently, on the same four mode labels the logarithms are linear in three conserved quantities with coefficients $(1,rs,rt)$. The gap of an isolated mode changes with the preparation setting. This is an example of additive equilibrium records, with no claim that they are neutral excitations of a common relativistic vacuum. Every pair of distinct rows has the same minimum ratio $1/9$ in **both** directions. Even all twenty-four ordered triangles on these rows miss the failure.

### A finite population budget

Here is one possible rejection rule in the binary model. For each entry estimate its excited probability $p$, with cost $\log((1-p)/p)$. Use $`160\,000`$ independent binary trials per entry, with fixed settings and no measurement bias. The sixteen simultaneous intervals of radius $0.005$ miss any true value with probability at most $32e^{-8}<0.05$ by the two-sided Hoeffding bound and a union bound. No independence across entries is needed.

Suppose observed proportions are within $[0.137,0.147]$ at the intended high costs and $[0.445,0.455]$ at the low costs. The population intervals then imply high costs in $[1.71,1.90]$ and low costs in $[0.15,0.25]$. These bands include (4) at $r=4/5$. Every signed contrast contribution, before averaging, is at least

$$
\frac{1.71-0.25}{1.71+0.25+1.90+0.25}=\frac{146}{411}.
$$

The ratio increases with the high entry in its numerator and decreases with each other entry. Since $8(146/411)^2>1$, the whole confidence region violates (3). The [replay](gravity.py) encloses the needed exponentials by rational series. This describes a hypothetical outcome. No such data were collected.

## 3. What a continuum of equilibrium comparisons can force

The converse problem needs greater coverage. Assume the costs of all tested preparations are functions $\ell(x)>0$ on the **same** set of nonzero transfers $x$, with a finite-dimensional real span $S$. Write

```math
C=\{f\in S:f(x)\ge0\ \text{for every }x\},\qquad
M_{uv}=\inf_x\frac{\ell_v(x)}{\ell_u(x)}.
```

Use preparations in the interior of $C$. For infinitely many transfers pointwise positivity alone need not imply this interior condition. The cone is closed and pointed since $S$ consists of actual functions. Choose $\Lambda$ to be a sum of finitely many evaluations spanning the dual, possible because evaluations separate elements of $S$. It is strictly positive on $C$ away from zero. Hence the section $\Lambda(f)=1$ of the cone is compact by finite dimensionality. Denote its relative interior by $V$. Write $\ell_u=b_u u$ with $u\in V$ and $b_u>0$, choosing one representative per tested ray.

For distinct $u,v$ let the line $u+s(v-u)$ exit $V$ at parameters $a<0$ and $b>1$. Directly from the definition of positivity,

$$
M_{uv}=\frac{b_v}{b_u}\frac{b-1}{b},\qquad
M_{vu}=\frac{b_u}{b_v}\frac{-a}{1-a}.
\tag{5}
$$

In fact $v-\lambda u$ stays in the cone up to $\lambda=\inf_x v(x)/u(x)$. For $\lambda<1$ its normalization is the point at parameter $1/(1-\lambda)$. This proves the formula without requiring an attained infimum. All ratios are finite and bounded away from zero by interiority.

The best possible fit of a **single gain** to the entire change of log costs has exact residual

$$
\min_{\gamma>0}\sup_x\left|\log\frac{\ell_v(x)}{\gamma\ell_u(x)}\right|
=-\tfrac12\log(M_{uv}M_{vu})=:d(u,v).
\tag{6}
$$

The optimal log gain is the midpoint of the extreme log ratios. This is the Hilbert distance of the rays, using the half-log convention. The ordered ratios are related to the Funk metric. [Walsh, Section 2](https://arxiv.org/pdf/1312.7871) Additive combinations of transfers cannot change the extremes when their costs add with nonnegative coefficients, since each new ratio is a weighted average.

### A reciprocity theorem

Assume the sampled rays contain a nonempty open patch of $V$. Suppose the **full-transfer** minima satisfy

$$
M_{uv}M_{vw}M_{wu}=M_{vu}M_{wv}M_{uw}
\tag{7}
$$

on that patch. Then $C$ is linearly a Lorentz cone. Conversely a Lorentz cone gives (7) on all its interior rays. Thus the hypothesis concerns the relative weighting of all transfers, even though only a patch of the preparation directions is needed. For a cone of dimension one the statement is trivial.

**Proof.** Equation (5) has the same chord factors $A_{uv},A_{vu}$ as [R103, Three clocks](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/observation-2026-12-24/Inside-R103/Cone/README.md). The $b$ factors cancel in (7). In an open box inside the patch, fix $o$ and put $h(u)=A_{ou}/A_{uo}$, with $h(o)=1$. The triangles through $o$ give $h(u)A_{uv}=h(v)A_{vu}$. Along a line with actual section endpoints at coordinates $\alpha,\beta$ this gives

$$
h(x)=c_{\rm line}(x-\alpha)(\beta-x),\qquad c_{\rm line}>0
$$

on the part in the box. Interpolate at three points per coordinate to obtain a polynomial of degree at most two in each coordinate there. Restriction to every line through the box centre has degree at most two, so all higher homogeneous terms about that centre vanish. This is a single quadratic. Each line through the centre has a strictly negative quadratic coefficient and roots at its actual endpoints. Thus the quadratic describes the whole section, by following the lines to the boundary. Completing the square gives $`V=\{u:g(u-u_*,u-u_*)<1\}`$ for a positive definite form $g$. Homogenizing this ellipsoid gives a Lorentz cone. Conversely the defining quadratic has the stated chord restrictions, yielding (7). This proof is the R103 interpolation argument applied to a cone of log records.

In the ellipsoid coordinates take $`h(u)=1-g(u-u_*,u-u_*)`$. Actual equality $M_{uv}=M_{vu}$ for all pairs selects $b_u\sqrt{h(u)}$ constant. This is an additional calibration. The distance in (6) becomes the hyperbolic distance, with

```math
\cosh d(u,v)=\frac{1-g(u-u_*,v-u_*)}{\sqrt{h(u)h(v)}} .
```

For example, polarize the chord quadratic at $0,1$ and divide by the geometric mean of its values there. Substituting (5) gives exactly $(\sqrt{M_{uv}M_{vu}}+1/\sqrt{M_{uv}M_{vu}})/2$.

If only finitely many transfer rays generate all positivity constraints, a section of dimension at least two is a polytope and cannot be an ellipsoid. A finite table may **fit** some larger Lorentz model while failing to generate such a cone by itself. Conversely adding more rows to (4), for example the three directions $(0,0),(1/2,0),(1/2,1/2)$ in place of $(rs,rt)$, gives triangle ratio $3/4$ on those rows. Finite agreement on selected rows and columns is insufficient for the continuum conclusion.

## 4. From a log record to a moving clock

To interpret the section physically, independently identify a spanning set of transfers $x=(\omega,k)$ with additive energy and momentum. Suppose the cost rows use all these coordinates and take the form

$$
\ell_v(x)=b_v[\omega-v(k)].
\tag{8}
$$

Here $v$ is a linear functional on momenta. The subtraction uses the rate of a phase $\omega t-k(\mathbf x)$ along a straight trajectory $\mathbf x=vt$ in an affine chart. Relating this phase to a measured frequency is physical input. Neutral Gibbs comparisons for the generators $H-v(P)$ are an example, conditional on these being the relevant generators. We are comparing different preparations. We do not assign a single reservoir the same equilibrium property in all moving frames. See [Sewell](https://arxiv.org/abs/0808.0803) for the distinct, operator-algebraic equilibrium obstruction.

Assume the unit energy axis lies in the interior of the closed conical hull of the transfers, so that fixing its evaluation to one gives the bounded section used in (5). Under (7), with section centre $w$ and inverse form $G=g^{-1}$ on momenta, the transfer cone itself is

$$
\boxed{\omega\ge w(k)+\sqrt{G(k,k)} .}
\tag{9}
$$

Indeed $S$ here is the whole dual in the chosen coordinates. The closed transfer cone consists of points nonnegative on its dual, by separation from a closed convex cone. Taking the supremum of $v(k)$ over the ellipsoid gives (9). The formula describes the **closed conical hull** of the measured transfers. A particular excitation need not attain its boundary.

If straight pulse trajectories independently realize exactly the boundary of $V$, a pulse emitted on ray $u$ at chart time $t$ and received on $v$ at time $T$ uses velocity $`u+[T/(T-t)]\,(v-u)`$. Hence $t/T=A_{uv}$. With $r_u$ local ticks per chart time, one emitted mark per sender tick gives a measured mark count per receiver tick

$$
D_{uv}=(r_u/r_v)A_{uv},\qquad
\frac{D_{uv}}{M_{uv}}=\frac{r_u b_u}{r_v b_v}.
\tag{10}
$$

This is a cross-check between two experiments. Agreement on a connected graph requires and suffices that $r_u b_u$ be constant. When the log costs are themselves reciprocal this gives $r_u\propto\sqrt{h(u)}$. Only with that additional clock identification does the quadratic give the measured interval, up to units,

```math
d\tau^2=dt^2-g(d\mathbf x-w\,dt,d\mathbf x-w\,dt).
```

### A faster signal can leave every extreme unchanged

Consider two massless bands in two spatial dimensions with positive energies $|k|$ and $2|k|$. The Euclidean norm is a choice in this counterexample. Both are realized by the positive branches of finite Hermitian generators $H_c(k)=c(k_1 X+k_2 Z)$ for $c=1,2$, with $X,Z$ the Pauli matrices. The negative branches give the same positive hole energies. On data independent of the second coordinate, the first-order wave equation with symbol $H_c$ transports the $X=+1$ component at exactly speed $c$.

For all costs (8) the closed cone of positive transfers is generated already by the slow branch. Opposite rays supply the positive energy axis and linear combinations fill $\omega\ge |k|$. Every fast transfer is a positive combination of slow ones. Thus even complete knowledge of the extreme ratios recovers the unit disk and misses the speed-two front. Individual branch readings can detect the extra modes. For actual summable Gibbs weights one can take independent binary occupations at nonzero integer momenta on a periodic box. The directions are dense and the costs for $|v|<1$ grow at least as $b_v(1-|v|)|k|$, so the sum of excitation weights converges. The same closed cone follows. This is a model of occupation statistics and free propagation, with no assumption of conversion amplitudes.

Two independent tests expose the missing identification.

* The fast-to-slow comparison of [R155](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/relay-2026-12-25/Inside-R155/README.md) gives $2|3k|-2|k|-|k|-|k|=2|k|>0$. The test fails throughout the ray. The [detector supplement](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/relay-2026-12-25/Inside-R155/Local.md) distinguishes the velocity range set by low energies from that of a fast pulse.
* In the continuum version, add a pair channel with individual energies $\sqrt{15^2+4|k|^2}$. These also leave (9) unchanged. Convexity gives the joint threshold $F(P)=\sqrt{30^2+4|P|^2}$ by equal sharing. For slow incident beams on one line at $35,-15$ the energy is $50=F(20)$. The opposite fractional changes of [R154](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/relay-2026-12-25/Inside-R154/README.md) with $h=-1/5$ give $28,-18$ and energy $46>F(10)=\sqrt{1300}$. This is a kinematic failure even though the equilibrium cone has exactly the desired form.

Thus log reciprocity does not imply the separate channel hypotheses of those studies.

## 5. What one stationary equilibrium tells the clocks

Here the sites share **one** equilibrium. At each site $i$ take a neutral two-level transition of frequency $\nu_i>0$ per local proper time, in units with $\hbar=k_{\rm B}=1$. Assume the local costs for the tested transitions obey $\ell_i(\nu)=\beta_i\nu$ with one positive $\beta_i$ at that site. This can be checked on multiple gaps. It is not automatic for a reduced state of a strongly interacting bath.

On each edge suppose there is an exchange of a single excitation between two such transitions that leaves the local populations stationary, without other contributions to their changes. For example, implement a full swap between $10$ and $01$, leaving $00,11$ alone. Alternatively use a nonzero symmetric exchange probability on diagonal populations. The change of population is proportional to $p_{10}-p_{01}$. Thus stationarity gives equal excitation probabilities at the two ends, since both also include $p_{11}$. This needs no independence of their diagonal occupations. A coherent partial exchange with interference or several compensating currents need not give this inference.

The equal log costs now give

$$
\frac{\nu_j}{\nu_i}=\frac{\beta_i}{\beta_j}.
\tag{11}
$$

Every product of such frequency ratios around a closed path is one. Conversely on a connected network positive oriented ratios with inverse reverse edges and unit cycle products determine consistent positive $\beta_i$ up to scale, by multiplication from any base point. This is consistency of the ratios only. It does not construct a bath or an exchange interaction.

There is a direct distinction from (10). If a forward and reverse pulse on distinct separating rays were *both* interpreted as stationary exchanged frequencies of this kind, their product would have to be one. Equation (10) gives $D_{uv}D_{vu}=e^{-2d(u,v)}<1$. For any proposed single equilibrium the two errors in log ratio sum to $-2d$, hence at least one absolute error is at least $d$. Once the rates are fixed by a single passive link, the reverse mismatch cannot be removed by a different choice of clock units.

### When does this measure gravitational redshift?

Supply a stationary chart with $`d\tau_i=N_i\,dt`$, $N_i>0$, and a lossless exchange conserving the common time-translation frequency. Then $N_i\nu_i=N_j\nu_j$. Equation (11) gives $\beta_i/N_i$ constant, equivalently $T_iN_i$ constant. This is the Tolman–Ehrenfest relation under the stated stationary conditions. Compare the thermal time argument in [Rovelli and Smerlak, Eqs. (8)–(9)](https://arxiv.org/pdf/1005.2985).

A clock standard of independently fixed proper gap $\Delta$ at each site has cost $u_i=\beta_i\Delta$. The prediction for a separate neutral resonant signal is $\nu_j/\nu_i=u_i/u_j=N_i/N_j$. Only ratios are fixed. If the proper gaps $\Delta_i$ can vary, every site admits an independent transformation

$$
N_i\mapsto c_iN_i,\quad \beta_i\mapsto c_i\beta_i,\quad
(\nu_i,\Delta_i)\mapsto(\nu_i,\Delta_i)/c_i,\qquad c_i>0 .
$$

All the local log costs, local frequency-to-gap ratios and conserved link frequencies stay fixed while lapse ratios change. This is the calibration ambiguity raised in [R104, Volume](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/observation-2026-12-24/Inside-R104/Volume/README.md). A common proper gap, or another independent standard with known relative variation, removes this ambiguity. A clock with unknown environmental dependence cannot do so.

The two results answer different questions. Reciprocity among many equilibrium preparations can fix a cone for positive transfers. Stationarity on connected exchanges can fix ratios of local clock rates after a physical standard is supplied. Neither derives a gravitational field equation, proves that log costs propagate at the signal front or chooses which material gap is universal.

## Reproduction

Run `python -B gravity.py` with Python 3.10 or later and assertions enabled. The [script](gravity.py) checks the finite witnesses, interval margins, chord and pulse formulas, the stationary ambiguity and two failed channel tests using exact arithmetic. The [transcript](gravity.txt) is synthetic. The geometric arguments here are written proofs. No priority claim is made.
