# A finite window sets a minimum energy range for readable clocks

**Daniel John Murray · Bounded Observer · R393 · Written theorems**

[Calculation](local.py) · [Results](local.txt) · [Calibration](../Draft-R392/Network.md) · [Why exact ticks can mislead](../Draft-R392/Ticks.md)

How many clocks can turn reliably together? A handful of common energy levels can imitate an arbitrarily large collection of clocks on one exact grid. Here a reader challenges the system at delays sampled throughout a fixed interval. The average error may tend to zero at any speed.

For a specified class of interactions the answer is sharp. If each term involves at most two clocks, the total energy span must reach **twice the half-rate per clock**. Allowing three at once divides this threshold by three. In both cases the initial calibration requires a positive free energy per clock. Individual couplings can vanish with size and still change that price by a finite fraction.

These conclusions require a bound on the number of clocks in each term and a condition on hidden degrees of freedom. Neither assumption specifies distances, spatial dimensions, a preferred graph or a finite number of neighbours. The prices concern an initial state. Generating the prompts, storing the answers and restoring the reader are separate tasks.

**The role of precision.** Section 6 shows that for pair interactions, improving the window error to $o(1/n)$ already forces the full independent-clock price per site. The corresponding scale for three-body terms is $o(1/n^2)$. At unrestricted order [a different argument](Layers.md) shows why even this accuracy can miss an extensive saving.

## 1. What an observer can ask

Use the [R392 calibration](../Draft-R392/Network.md). A finite carrier starts in a faithful state $\rho$. Each binary question is immediately repeatable and restores $\rho$ when its result is ignored. Thus its sign $Q$ is a Hermitian involution commuting with $\rho$, and each unnormalized answer state is $\rho(I\pm Q)/2$. We have $n$ labelled pairs $X_i,Z_i$ with signs from different pairs commuting. The two signs in a pair can be nonorthogonal or even compatible. The free Hamiltonian is $H$, in units $\hbar=1$.

For a delay $t$ let $K_{PQ}(t)=\mathrm{Tr}(\rho P e^{itH}Qe^{-itH})$ be the mean signed product. Suppress the site subscript on the right in

$$
B_i=(K_{XX}+K_{ZZ})/2,\qquad A_i=(K_{XZ}-K_{ZX})/2.
$$

Fix a target half-rate $g>0$, a time $T>0$ and an inverse temperature $\beta>0$. Choose a site uniformly and a delay uniformly on $[0,T]$. The target is the rotation $B_i+iA_i=\exp(2igt)$. Define its mean error by

```math
\epsilon=\frac{1}{nT}\sum_i\int_0^T
 [1-B_i(t)\cos(2gt)-A_i(t)\sin(2gt)]\,dt .
```

This costs two answers per trial. Choose between measuring $B_i$ and $A_i$ with probabilities proportional to the absolute cosine and sine. Within either option choose one of its two orders equally, with the minus sign for $ZX$. Multiply by the sign of the chosen coefficient and by the sum of the two absolute coefficients. The resulting score has magnitude at most $\sqrt 2$ and mean $1-\epsilon$. No derivative or externally declared initial rate of the system enters this test. We do assume access to the sampling law and a calibrated reference for $t$ and $g$.

The actual energy span is $`W=\max\mathrm{spec}\,H-\min\mathrm{spec}\,H`$. Impose $W\le nw$ for a fixed $w$. The dimensionless initial price is

```math
C=D(\rho\Vert e^{-\beta H}/\mathrm{Tr}\,e^{-\beta H}).
```

Logs are natural. All large-size statements hold at fixed $g,T,\beta,w$ and fixed maximum interaction order $k\ge1$.

### The physical restriction

Assume there is an orthogonal decomposition into sectors reducing every sign and $H$, with the sign algebra acting irreducibly in each sector. This allows hidden classical labels selecting different devices and uncoupled spectators, since we can resolve spectator energy eigenvectors as further sectors. It excludes a hidden quantum system that couples to the visible algebra without such a decomposition. An incoming state may have coherences between sectors. Dephasing them preserves the data and energy, and increases entropy weakly by concavity under the average over sector phases. This can only lower the price. The conditional state in each occupied sector is tracial since it commutes with all signs there.

In one sector $`\{X_i,Z_i\}/2=c_i I`$ by centrality. If $|c_i|<1$, $X_i$ and $(Z_i-c_iX_i)/\sqrt{1-c_i^2}$ are anticommuting signs. Identifying the two eigenspaces of the first by the second splits off a two-level factor. All other pairs act on its multiplicity space. At $|c_i|=1$ the signs agree up to sign and are scalar in this sector. Repeating the argument exhausts the sector by irreducibility. This constructs the tensor factors used below.

**Order assumption.** In each sector the Pauli expansion of $H$ has no word acting on more than $k$ of these factors. Terms need not commute. There is no bound on how many terms involve a given factor. This restriction is additional physical information. The finite measurement score alone cannot certify it.

## 2. Main theorem

Let $d$ be the largest odd integer at most $k$. For $x\in[-1,1]$ set

$$
I(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)]
$$

with $0\log0=0$. Use real polynomials $P$ on this interval, and let $`\mathrm{osc}\,P=\max P-\min P`$.

**Sharp threshold.** There is a sequence of admissible devices with $\epsilon\to0$ if and only if

$$
\boxed{\displaystyle w\ge\frac{2g}{d}.}
$$

**Sharp price.** In this feasible range every such sequence satisfies

```math
\boxed{\displaystyle
\liminf_{n\to\infty}\frac{C}{n}\ \ge\
L_k(g,w):=\min_{\substack{\deg P\le k,\ P(0)=0\\P'(0)=-g,\ \mathrm{osc}\,P\le w}}
\ \max_{|x|\le1}[-\beta P(x)-I(x)]>0 .}
```

An explicit sequence achieves equality with a limit and $\epsilon=O(1/n)$. The minimum exists by compactness of the bounded, centered polynomials of fixed degree, for example by interpolation at $k+1$ fixed points. For each admissible polynomial the objective inside the maximum has value zero and strictly positive derivative at the origin. Its maximum is positive, giving the strict bound by attainment.

A finite-size version uses $`c_1^*=1/2`$, $`c_2^*=1/12`$, and $`c_k^*=2^{-k}3^{-3(k-1)/2}`$ for $k\ge3$. Define

```math
K=\sqrt7\left[\frac1{2T}+g+\frac{dw}{2c_k^*}\right],
\qquad
g_-=\max(0,g-g^{1/3}K^{2/3}\epsilon^{1/3}).
```

Then $w\ge 2g_-/d$ and $C/n\ge L_k(g_-,w)$ with zero price at zero target. The constants are conservative. This version uses the population mean of the observed score. An upper confidence bound on $\epsilon$ can be substituted.

### 2.1. An elementary polynomial bound

For any real polynomial $F$ of degree at most $k$ on $[-1,1]$,

```math
|F'(0)|\le d\,\mathrm{osc}\,F/2 .
```

Indeed the odd part has degree at most $d$ and uniform norm at most $`\mathrm{osc}\,F/2`$. Interpolate it at $x_j=\cos(j\pi/d)$, $j=0,\ldots,d$. The product $D(x)=\prod_j(x-x_j)$ is even with $D(0)\ne0$. The derivatives at zero of the cardinal polynomials are $-D(0)/(x_j^2D'(x_j))$, alternating in sign. Their absolute sum is exactly the magnitude of the derivative at zero of the polynomial taking values $(-1)^j$ at these nodes. That polynomial is $T_d(x)=\cos(d\arccos x)$, with $|T_d'(0)|=d$. This proves the bound and its sharpness.


### 2.2. Why high frequencies cannot spoil all the local rates

Work in one sector and suppress its label. Write $H=\sum_\alpha h_\alpha P_\alpha$ in orthonormal Pauli words for the normalized trace, with real coefficients. Define

```math
r_i^2=\sum_{\alpha:\ i\in\mathrm{supp}\,\alpha}h_\alpha^2 .
```

Scalar sites have $r_i=0$. The key estimate, including noncommuting terms, is

```math
\boxed{\displaystyle \sum_i r_i\le \frac{dW}{2c_k^*}.} \tag{1}
```

To prove it, mark each nonscalar site independently with probability $1/2$. On every unmarked site take a pure qubit state with Bloch vector $(\pm1,\pm1,\pm1)/\sqrt3$ using independent fair signs. For each marked site $i$ form a three-component field $\ell_i$ from terms meeting the marked set only at $i$. Replace the other Pauli matrices in these terms by their sampled expectations and collect the three coefficients at $i$. At marked sites choose Bloch vectors $-x\ell_i/|\ell_i|$ for $|x|\le1$, using zero for a vanishing field.

The energy expectation of this product state is a polynomial of degree at most $k$ in $x$, with range at most $W$. Its derivative at zero is $-\sum_{i\ \mathrm{marked}}|\ell_i|$. It remains to bound the mean of this sum below.

Fix the mask and a marked $i$. Let $R_i^2$ sum the squared coefficients through $i$ retained by the mask. Orthogonality of distinct sign monomials gives $\mathbb E|\ell_i|^2\ge3^{-(k-1)}R_i^2$. For a polynomial $f$ of degree at most $s$ in independent signs,

$$
(\mathbb E f^4)^{1/2}\le 3^s\mathbb E f^2.
$$

For completeness reduce repeated signs in each monomial and split off the last sign as $f=u+\eta v$. Expanding the fourth moment and using Cauchy–Schwarz bounds its square root by $(\mathbb E u^4)^{1/2}+3(\mathbb E v^4)^{1/2}$. Induct on the number of signs using degrees $s,s-1$. Constants start the induction. For $s=1$ direct expansion, including the constant term, improves the factor $3$ to $\sqrt3$. The same bounds hold for the vector norm by summing over squared components in $L^2$. Interpolation $\mathbb E|f|\ge(\mathbb E|f|^2)^{3/2}/(\mathbb E|f|^4)^{1/2}$ for nonzero $f$ now gives $\mathbb E|\ell_i|\ge3^{-3(k-1)/2}R_i$, improved to $R_i/3$ at $k=2$.

Conditional on marking $i$, each squared coefficient survives with probability at least $2^{-(k-1)}$. Since $R_i\ge R_i^2/r_i$ for $r_i>0$, averaging over the mask and the mark at $i$ gives mean gain at least $`c_k^*\sum_i r_i`$. Apply section 2.1 to the energy polynomial to get (1).

### 2.3. From the finite window to a polynomial

Still in one sector of dimension $D$, write $g_i=A_i'(0)/2$ for its actual signed half-rate. In an energy basis the weights

```math
\nu_{ab}=D^{-1}|[(Z_i+iX_i)/\sqrt2]_{ab}|^2,\qquad
\lambda_{ab}=E_b-E_a
```

form a probability law with $B_i+iA_i=\mathbb E_\nu e^{it\lambda}$ by expanding the square. Consequently $\mathbb E_\nu\lambda=2g_i$. The second moment is the mean of the squared normalized Hilbert–Schmidt norms of $[H,X_i]$ and $[H,Z_i]$. Removing terms avoiding $i$ leaves a matrix with normalized norm $r_i$, so $\mathbb E_\nu\lambda^2\le4r_i^2$.

Let $\epsilon_i$ denote the error on this site in this sector. Integrating over the delay gives

$$
\epsilon_i=\mathbb E_\nu[1-\mathrm{sinc}((\lambda-2g)T)]
\ \ge\ \tfrac17\mathbb E_\nu\min(1,(\lambda-2g)^2T^2)
$$

where $`\mathrm{sinc}\,z=\sin(z)/z`$ at nonzero arguments and equals one at zero. For $|z|\le1$ use the Taylor bound $`1-\mathrm{sinc}\,z\ge z^2/6-z^4/120`$. From $1$ to $\pi$ the sinc decreases, and beyond $\pi$ its absolute value is at most $1/\pi$. Factor $|\lambda-2g|$ into the product of $\min(1,T|\lambda-2g|)$ and $\max(T^{-1},|\lambda-2g|)$. Cauchy–Schwarz yields

$$
|g_i-g|\le \sqrt{7\epsilon_i}\left[\frac1{2T}+g+r_i\right].
$$

Define $a_i=\max(0,\min(g,g_i))$. Thus $g-a_i\le \min(g,|g_i-g|)\le g^{1/3}|g_i-g|^{2/3}$. Average over sites and sectors with their actual weights. Hölder and (1) imply $\bar a:=\mathbb E a_i\ge g_-$. Truncation is important. Rare sectors and a small number of anomalous sites can have misleading derivatives.

For each sector use $Y_i=i[X_i,Z_i]/2$ and choose $u_i=a_i/g_i$ for positive $g_i$, zero otherwise. If $\bar a>0$, rescale all $u_i$ by the common factor $g_-/\bar a$. Starting at the sector trace state multiply it by

$$
\prod_i(I+xu_iY_i),\qquad -1\le x\le1 .
$$

This gives a product state since each $Y_i$ is traceless with eigenvalues of magnitude at most one on its own site, or zero on a scalar site. Use the original sector probabilities. Let $P(x)$ be the energy change per site from $x=0$. It is a polynomial of degree at most $k$ by the order restriction. It has oscillation at most $w$ and derivative $-g_-$ by $g_i=-\mathrm{Tr}(\rho_{\rm sector}Y_iH)$. Section 2.1 gives the finite threshold.

The loss of entropy from the dephased calibration is at most $nI(x)$ since a qubit polarized by an amount $v$ loses $I(v)$, increasing in $|v|$. Positivity of the trial state's relative entropy to the same Gibbs state therefore gives

$$
C/n\ge -\beta P(x)-I(x).
$$

Maximize over $x$. This proves the finite price bound. When $\epsilon\to0$, a converging subsequence of the centered polynomials along the lower limit has derivative $-g$ and the stated width bound. This proves the asymptotic lower bounds.

### 2.4. Attainment

The threshold polynomial $-gT_d(x)/T_d'(0)$ has oscillation $2g/d$. For any admissible polynomial choose ordinary Pauli pairs with third axes $Y_i$, tracial calibration and

$$
S=\sum_iY_i,\qquad H=nP(S/n).
$$

Repeated Pauli factors cancel in pairs so this is of order at most $k$ and width at most $nw$. Under the trace, let $s$ be the sum of the other $n-1$ independent fair signs. The signed gap at site $i$ is

$$
\lambda=n[P((s-1)/n)-P((s+1)/n)].
$$

Its mean squared deviation from $2g$ is $O(1/n)$ by $`|\lambda-2g|\le2\|P''\|_\infty(|s|+1)/n`$ and $\mathbb E s^2=n-1$. Thus $\epsilon=O(1/n)$ by $1-\cos z\le z^2/2$.

Finally $C/n=\beta\mathbb E P(S/n)+n^{-1}\log\mathbb E\exp[-\beta nP(S/n)]$. The first term tends to zero. A binomial grid value $x=(2j-n)/n$ has probability between $e^{-nI(x)}/(n+1)$ and $e^{-nI(x)}$. Indeed tilting to plus probability $j/n$ makes $j$ a mode with probability between $1/(n+1)$ and one. Undo the tilt to recover these bounds. Taking the largest term and bounding the sum by $n+1$ times it proves the price limit of section 2 for a minimizing polynomial.


### 2.5. Even a modest directional signal has a price

The sharp result concerns vanishing error. For a weaker test suppose $n^{-1}\sum_i |A_i(t)|\ge b>0$ at one fixed delay $t>0$. Within each sector $|A_i(t)|\le t\mathbb E_\nu|\lambda|\le 2tr_i$. Thus the mean of the $r_i$ across sites and sectors is at least $b/(2t)$.

Use the actual product states constructed for (1), average over masks, random signs and sectors, and call the energy change per site $Q(x)$. This polynomial has $Q(0)=0$, oscillation at most $w$ and $`Q'(0)\le-c_k^* b/(2t)`$. Its entropy cost per site is at most $I(x)/2$. To see this, first fix the mask and the unoriented cube axes on the unmarked sites. Their two equiprobable orientations are orthogonal pure states. The mixture over orientations has one fully random bit per unmarked qubit, and the marked qubits conditioned on those orientations lose at most $I(x)$ each in natural units. Further mixing cannot reduce entropy. The expected number marked is at most $n/2$.

Consequently $C/n\ge\max_{|x|\le1}[-\beta Q(x)-I(x)/2]$. The minimum of this last expression over polynomials of degree at most $k$ with the stated constraints is strictly positive by the same compactness and derivative argument. This proves linear cost even at fixed imperfect visibility. No purity or thermometer cost for the timing reference is included.

## 3. The pair model, including the exact finite answer at supplied slopes

For $k=1$ the only polynomial in section 2 is $P(x)=-gx$ and $L_1=\log\cosh(\beta g)$ for $w\ge2g$. For $k=2$ use $P(x)=-gx+ax^2$. Increasing $a$ decreases the objective at every nonzero $x$. For $0\le a\le g/2$ the range is $2g$. Above $g/2$ it is $g+a+g^2/(4a)$. Thus the optimal polynomial at $w\ge2g$ has

```math
a_*=\frac{w-g+\sqrt{w(w-2g)}}{2},\qquad
L_2=\beta(gm-a_*m^2)-I(m),\qquad
\mathrm{arctanh}\,m=\beta(g-2a_*m)
```

with a unique $`0<m<1`$. This price is strictly lower than $L_1$. The realizing model $`H=-gS+a_*S^2/n`$ has an interaction $`2a_*/n`$ for every pair, a Curie–Weiss form. This is a consequence of the price optimization without a specified neighbourhood.

**Stronger finite result with a different data requirement.** Now supply exact half-rates $g_i=g$ at all sites, as in [R392](../Draft-R392/Network.md). Allow arbitrary hidden quantum couplings, requiring only that $H$ is a sum of terms each commuting with all the signs outside some set of at most two sites. There is no need for a decomposition into irreducible invariant sectors in this paragraph.

For independent mathematical fair signs $y_i$ let $e_y=\mathrm{Tr}[\rho\prod_i(I+y_iY_i)H]$. These are genuine energy expectations with range at most $nw$, as shown in [the energy range argument](../Draft-R392/Range.md). It also gives

$$
C\ge F(e)=\log\mathbb E e^{-\beta e_y}+\beta\mathbb E e_y,\qquad \mathbb E y_i e_y=-g .
$$

Each energy term contributes a polynomial of degree at most two. Any monomial containing a site outside its set vanishes in the trace by conjugating by that site's $X_i$. The function $F$ is convex and strictly convex modulo a common shift by its Gibbs variance Hessian. Permuting the sites and averaging preserves the width bound and rates, hence the optimal array is symmetric and unique up to shift. It must be $-gS+a S^2/n$ up to a constant, writing $S=\sum y_i$ here. All these arrays are attained by the tracial Pauli realization if they fit the width. At equality the strict Jensen condition in [R392](../Draft-R392/Range.md) forces Pauli factors and this Hamiltonian on them plus only a thermal spectator, subject to the total width.

Take $n\ge2$. The endpoints require $w\ge2g$. For nonnegative $a$, the maximum energy is at $S=-n$, giving the cap

```math
a_{\rm cap}=\min_{\substack{x=(2j-n)/n\\0<j<n}}
 \frac{w-g(1+x)}{1-x^2}.
```

Define a probability $q_a(S)$ proportional to the fair binomial mass times $e^{\beta(gS-aS^2/n)}$. The derivative of $F$ is $\beta(1-\mathbb E_{q_a}S^2/n)$. It is negative at zero since the biased independent signs give $\mathbb E_{q_0}S^2=n+n(n-1)\tanh^2(\beta g)$. At large positive $a$ only the smallest absolute $S$ survives. Strict convexity gives a unique unconstrained minimum $a_0$ with $\mathbb E_{q_{a_0}}S^2=n$. Thus negative $a$ cannot help. The exact answer is

$$
\boxed{a_n=\min(a_0,a_{\rm cap}),\qquad H=-gS+a_n S^2/n.}
$$

At $n=2$ without a binding width the pair coefficient is $a_0=\beta^{-1}\mathrm{arctanh}(\tanh^2(\beta g))$, recovering [the two-clock rule](../Draft-R392/Network.md). At fixed $w$, grid density gives $`a_{\rm cap}\to a_*`$. This holds also at $w=2g$ where the infimum lies at the endpoint of the open interval.

**Removing the width restriction.** The same order restriction on its own permits a much cheaper minimum at supplied slopes. In fact

$$
\frac{a_0}{\sqrt n}\to\frac g2,\qquad
\frac{C_{\rm free}}{\sqrt n}\to\beta g,\qquad
\frac{W_{\rm free}}{n^{3/2}}\to\frac g2
$$

for the visible optimal model. To see this, set $a=c\sqrt n$ with fixed $c>0$ and $z=S/\sqrt n$. The exponent is $\beta\sqrt n[g^2/(4c)-c(z-g/(2c))^2]$. The grid point closest to $g/(2c)$ has binomial probability at least a constant times $1/(n+1)$ by section 2.4. Outside any fixed neighbourhood the relative weight is bounded by a polynomial times $e^{-\text{const}\sqrt n}$. This also controls the second moment since $z^2\le n$. The derivative condition therefore changes sign between any two fixed $c$ bracketing $g/2$. At the optimum $\beta\mathbb E H=\beta a_0$, while the log partition average divided by $\sqrt n$ tends to $\beta g/2$ by the same nearest-point estimate. The endpoint and the grid point nearest the quadratic minimum give the stated width.

The rotation in the tracial pair model is exactly

$$
B_i(t)+iA_i(t)=e^{2igt}\cos(4at/n)^{n-1}.
$$

With $a=a_0$ its envelope tends to $e^{-2g^2t^2}$, so the unrestricted slope optimum has positive window error. With $`a=a_n\to a_*`$ under the linear width cap, it matches every bounded interval in the limit. At $t=s\sqrt n$ the latter envelope tends instead to $`e^{-8a_*^2s^2}`$.

## 4. A change of three-body order changes the time scale

At $k=3$ and the smallest feasible $w=2g/3$, equality in the interpolation argument fixes the odd part of the limiting polynomial to $-gx+4gx^3/3$. The pairs of extrema at $|x|=1$ and $|x|=1/2$ must realize the full range, forcing the even quadratic part to take equal values there and hence to vanish after centering. This is uniqueness of the reduced polynomial.

In its explicit realization the gap is $2g-8g(s^2+1/3)/n^2$ with $s$ the other-sign sum. The contrast remains coherent on the $\sqrt n$ time scale. At $t=un$ the central limit theorem and the Gaussian integral give

$$
e^{-2igt}(B_i+iA_i)\ \longrightarrow\ (1+16igu)^{-1/2}
$$

using the branch continuous from one. These are testable differences among the specified model realizations. The measured interval alone does not determine later behaviour.

## 5. A finite discriminator and a limit of prediction

Choose $n=256$, $\beta=1$, $g=1/2$, $w=1.25$ in calibrated units. The pair model with **exact supplied slopes and minimum finite price** has $a_n\simeq0.65450905$. At $t=3\pi$ measure $-B_i$ by choosing equally between the two autocorrelations and reversing the product. The predicted mean is about $0.30535$. Independent ideal clocks give one.

Assume independent fresh trials, absolute timing errors at most $0.01$ and total variation error of each score law at the realized delay at most $0.01$. The maximal absolute signed gap is bounded by $2g+4a_n$ in either model. Therefore the change of either ideal mean is at most $0.02+0.01(2g+4a_n)<0.05619$. With 256 trials classify as independent when the mean exceeds $0.65$, and as the pair model otherwise. For independent scores in $[-1,1]$ a one-sided deviation $h$ has probability at most $\exp(-256h^2/2)$ by Hoeffding's inequality. The calculated error bounds are below $0.000016$ under the independent case and $0.000024$ under the pair case. Temperature, rates, width budget, model class and the requirement of optimality are assumptions. These are synthetic predictions.

**Near-optimality leaves a loophole.** Take even $n$, $w>2g$ and a constant $b>0$. In the quadratic model choose $`a=a_*(w-b/\sqrt n)`$ for large $n$, using the continuous cap formula of section 3. Pair the sites into disjoint dimers and add

```math
\frac b{\sqrt n}\sum_{\{i,j\}\ \mathrm{paired}}Y_iY_j .
```

The extra width is at most $b\sqrt n$, so the model still fits. The initial rates are unchanged. The price per site changes by $o(1)$ since the total change in operator norm from the limiting polynomial model is $O(\sqrt n)$, which bounds the mean energy change and the log partition change divided by $\beta$. For fixed $t$ the envelope is

$$
\cos(4at/n)^{n-2}\cos(4at/n+2bt/\sqrt n).
$$

It still has window error $O(1/n)$, yet at $t=s\sqrt n$ its limiting envelope acquires an extra factor $\cos(2bs)$. Thus matching the sharp price **per site** and the entire fixed observation window does not select all longer-time predictions. A physical selection principle has to justify more than the limiting cost density.

## 6. Matching the independent price needs only polynomial precision at fixed order

In [the unrestricted model](Layers.md), even very accurate records can permit a vanishing price per site. Restricting interaction order changes the scale at which accuracy forces a price. Strengthen the hypothesis of section 2 to $\epsilon_n=o(n^{-h})$ for an integer $0\le h\le k-1$.

**Precision theorem.** In the polynomial problem of section 2 impose the extra conditions

$$
[x^j]P=0\qquad (2\le j\le h+1)
$$

where $[x^j]$ denotes a coefficient. Such records are possible precisely when the resulting polynomial set is nonempty. Its minimum gives the exact least limiting price per site. In particular

$$
\boxed{\epsilon_n=o(n^{1-k})\quad\Longrightarrow\quad
 w\ge 2g,\qquad \liminf C_n/n\ge\log\cosh(\beta g).}
$$

Independent qubits achieve the last bound. For pair interactions, beating the $1/n$ error scale therefore suffices. The quadratic construction of section 3 at fixed $a>0$ has $\epsilon_n\sim 8a^2T^2/(3n)$, retaining strictly lower price at $`a=a_*`$. The minimal-width cubic construction of section 4 has $\epsilon_n\sim32g^2T^2/n^2$. These constants follow by expanding $1-\mathrm{sinc}((\lambda-2g)T)$ to second order with a fourth-order remainder. The other-sign sum has second moment $n-1$, fourth moment $3(n-1)^2-2(n-1)$ and eighth moment $O(n^4)$ by pairing the indices.

### Proof of necessity

A short-time derivative is hard to reconstruct in a large spectrum. We only need certain weighted averages of that derivative. Work sector by sector as in section 2. Use normalized trace $\mathrm{tr}$, inner product $\langle V,W\rangle=\mathrm{tr}(V^\dagger W)$ and associated norm $`\|\cdot\|_2`$. Write $L_i=(Z_i+iX_i)/\sqrt2$ and $D(V)=[H,V]+2gV$. In the energy basis, $D$ multiplies a matrix element by $2g-\lambda$. The sinc inequality and Cauchy–Schwarz give for any test matrix $V$

```math
|\langle V,D(L_i)\rangle|
\le\sqrt{7\epsilon_i}\,[T^{-1}\|V\|_2+\|D(V)\|_2]. \tag{2}
```

Indeed in each summand move $\min(1,T|\lambda-2g|)$ to the $L_i$ factor and the remaining absolute multiplier $\max(T^{-1},|\lambda-2g|)$ to $V$.

Retain sites with $r_i\le R_n$, calling this set $J$ in the sector. Choose $R_n\to\infty$ so slowly that $R_n\sqrt{n^h\epsilon_n}\to0$, for example $g(n^h\epsilon_n+1/n)^{-1/4}$. By (1) the fraction discarded is at most $`dw/(2c_k^* R_n)`$ in each sector. For $i\in J$ and a real parameter $|u|\le1$ take

```math
M=\prod_{j\in J\setminus\{i\}}(I-iuY_j/\sqrt n),\qquad V=L_i M .
```

The imaginary coefficient lets us test many correlations at once with bounded norm. In this sector $Y_j^2=b_j^2 I$ with $0\le b_j\le1$. Consequently $M$ is a scalar at most $\sqrt e$ in magnitude times $\exp(-iB)$, with $`B=\sum_{j\in J\setminus\{i\}}t_jY_j`$ and $t_j=\arctan(ub_j/\sqrt n)/b_j$ interpreted by continuity. Thus $|t_j|\le1/\sqrt n$.

The commutator with $Y_j$ preserves the exact support of every Pauli word on which it is nonzero, in the sense that it stays in the span with the same support. Grouping $H$ by support and applying Cauchy–Schwarz to the at most $k$ contributions in each support gives

```math
\|[H,B]\|_2^2\le 4k\sum_{j\in J\setminus\{i\}}t_j^2 r_j^2\le4k R_n^2.
```

In an eigenbasis of $B$ the estimate $|e^{-ix}-e^{-iy}|\le|x-y|$ gives $`\|[H,M]\|_2\le\sqrt e\,\|[H,B]\|_2`$. Since $`\|[H,L_i]\|_2\le2r_i`$ and $`\|L_i\|_{\rm op}\le\sqrt2`$, the bracket on the right of (2) is at most a constant depending only on $k$ times $T^{-1}+g+R_n$.

Now $L_iL_i^\dagger=I+Y_i$ and $L_i^\dagger L_i=I-Y_i$. Also $M$ commutes with $L_i,L_i^\dagger$, $`\mathrm{tr}\,M=1`$ and $`\mathrm{tr}\,MY_i=0`$. Cyclicity therefore gives

$$
\langle L_i M,D(L_i)\rangle
 =2[g+\mathrm{tr}(M^\dagger Y_iH)] . \tag{3}
$$

The right side is a polynomial in $u$ of degree at most $k-1$ since only supports of size at most $k$ occur. Each coefficient is bounded in magnitude by a constant depending on $k$ times its supremum on $[-1,1]$, by interpolation at $k$ fixed distinct points.

Take the energy-change polynomial $P_n(x)$ from the trial state with factors $(I+xY_j)$ at retained sites only, averaged over sectors and divided by $n$. It retains oscillation at most $w$ and the same entropy bound as in section 2.3. Sum (3) over retained $i$, divide by $2n$ and average over sectors. The resulting polynomial is exactly

```math
g\,\mathbb E_{\rm sector}(|J|/n)+
\sum_{j=1}^k j [x^j]P_n\, (iu/\sqrt n)^{j-1},
```

where $i$ in the last factor is the imaginary unit. Each word of size $j$ has been counted $j$ times. By (2) its supremum on $[-1,1]$ is $O_k((T^{-1}+g+R_n)\sqrt{\epsilon_n})=o(n^{-h/2})$, using Cauchy–Schwarz on the average of $\sqrt{\epsilon_i}$. The constant coefficient therefore forces $P_n'(0)\to-g$. The remaining coefficient bounds force $[x^j]P_n\to0$ for $2\le j\le h+1$. Take a compact subsequential limit as in section 2.3. This proves necessity and the price lower bound.

### Attainment and what can be inferred

For any polynomial satisfying the extra conditions, use section 2.4. Now $|P'(x)+g|\le C_P |x|^{h+1}$ for a finite constant $C_P$. Thus the squared gap error is bounded by $4C_P^2[(|s|+1)/n]^{2h+2}$. Its expectation is $O(n^{-h-1})$, since only products with paired indices survive in the moment of $2h+2$ independent-sign factors drawn with repetition. The price limit is unchanged. This proves the theorem.

The suppressed coefficients describe **a trial-state energy polynomial** in the converse. Vanishing of one coefficient does not imply that every microscopic interaction of that order vanishes. The exact interacting alternatives of section 5 illustrate the distinction.

The [replay](local.txt) includes a noncommuting four-site example, a direct average over fields, finite minima, later-time readings and finite-window errors. The proof uses standard Pauli algebra, finite interpolation, elementary fourth-moment inequalities and Gibbs variational bounds. No general priority, observational confirmation or universality of this order constraint is claimed.
