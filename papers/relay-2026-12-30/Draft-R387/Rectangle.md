# Which switches directly depend on each other?

**Daniel John Murray · Bounded Observer · R387 · Mathematical argument**

[Return experiments](Returns.md) · [The clock law](../Draft-R386/Count.md) · [Finite checks](rectangle.py)

Consider an unknown labelling of a rectangular table of switches. Each switch requires the one above and the one to its left, whenever present. On a two-row table of length $n$, a photograph with the last top switch on and the first bottom switch off requires exactly the top row. Its probability is $(n+1)[p(1-p)]^n$, at most $(n+1)4^{-n}$. Waiting to see every possible disagreement can be expensive.

There is another way to recover the table. Reverse the order of two selected operations and look for a failure to return to blank. A direct prerequisite makes these orders disagree. The issue is whether the growing clock ever puts enough weight where that disagreement matters. The answer below is quantitative.

## Result and access

Assume the free, phase-free clock of [R386](../Draft-R386/Count.md), calibrated in units $g=1$, with $m$ named events. Its order is promised to be a rectangle or a disjoint union of rectangles. The dimensions, components and assignment of names to cells can all be unknown. All starts are blank. We use free evolution and its inverse, rotations of selected toggle terms, and one final binary measurement of whether the whole record is blank. Section 5 gives a phase-mask implementation. No intermediate measurement or setting of an arbitrary record is needed.

* A four-rotation experiment has zero failure probability on any unordered pair that is not a cover. A **cover** is a direct prerequisite with no event in between. On every cover the average failure probability is at least
  $$
  \beta=\frac{15}{16\pi^4 m^9(m+1)^2}.
  $$
* A separate one-rotation experiment orients the covers. Its signal gives the mean position of each event in a uniform random legal ordering. This part works for every positive clock satisfying R386's paired mean rule.
* Taking the transitive closure then gives the whole order with polynomial resources at any fixed confidence. These are conservative bounds for an ideal control model. The result makes no claim that direct pair counting is necessary for passive reconstruction, or that the four-rotation bound holds for arbitrary orders.

## 1. How often can a direct prerequisite be followed at once?

Write $\phi(\theta)=e^{-i\theta K}|\emptyset\rangle$, $p=\sin^2\theta$, $0\le\theta\le\pi/2$. In the rank gauge removing the phase $(-i)^k$, the amplitude of an ideal $I$ of size $k$ is

$$
C_I\sin^k\theta\cos^{m-k}\theta,\qquad
C_I=\frac{e(I)}{k!}\prod_{x\in I}\sqrt{w_x},
$$

where $e(I)$ counts legal orderings of $I$. As shown in [Returns](Returns.md), sampling $p$ uniformly and reading the record gives the prefix of a uniform legal ordering at an independent uniform rank in $0,\ldots,m$. In particular each event $x$ is addable with probability at least $1/(m+1)$, by taking the rank just before it occurs.

First take a single $a$ by $b$ rectangle and put $L=a+b-1$. For row lengths $\lambda_i$, encode a record by $a$ particles at distinct positions

$$
s_i=\lambda_i+a-i,\qquad L\ge s_1>\cdots>s_a\ge0.
$$

Every such set is allowed. At fixed $`0<p<1`$ its probability is

```math
Q_p(S)\ \propto\,
\prod_{i<j}(s_i-s_j)^2
\prod_{i=1}^a {L\choose s_i}p^{s_i}(1-p)^{L-s_i}. \tag{1}
```

Here is a derivation. Put $`\Delta(s)=\prod_{i<j}(s_i-s_j)`$, of degree $D=a(a-1)/2$. The alternating polynomial $\sum_i s_i[\Delta(s)-\Delta(s-\mathbf e_i)]$ has top part $D\Delta(s)$ by homogeneity. Its lower terms vanish since every alternating polynomial is divisible by $\Delta$. Thus $\sum_i s_i\Delta(s-\mathbf e_i)=k\Delta(s)$ since $\sum s_i=k+D$. This is precisely the last-cell recurrence for $e(I)=k!\Delta(s)/\prod_i s_i!$, with value one at the empty record. Illegal decrements either collide or have $s_i=0$. The weights in row $i$ telescope to a constant times $s_i!/(L-s_i)!$ by $w_{ij}=(a+j-i)(b+i-j)$. Squaring the amplitude gives (1).

Take a vertical cover $x=(i,j)$ followed by $y=(i+1,j)$. Let $A$ be the records where $x$ can be added and $B$ those where $x$ can be added and then $y$ immediately. For $A$, particle $i$ is at $q=j-1+a-i$ and $q+1$ is vacant. The nearest particle below $q$ is $r=s_{i+1}$. Membership in $B$ is exactly $r=q-1$ within $A$.

For each $S\in A$ keep all other particles fixed and make two new sets

```math
F:\{r,q\}\mapsto\{q-1,q\},\qquad
G:\{r,q\}\mapsto\{r,r+1\}.
```

Both are legal. The image of $F$ is in $B$ with at most $L$ preimages per set. The map $G$ is injective because its largest particle at or below the fixed site $q$ was moved there from $q$. Both maps leave a gap of one unchanged.

With external particles fixed, the weight of positions $`u<v`$ inside $[r,q]$ is a common constant times $(v-u)^2 f(u)f(v)$, where

```math
f(t)={L\choose t}p^t(1-p)^{L-t}
\prod_{z\in S\setminus\{r,q\}}(t-z)^2.
```

The consecutive ratios of $f$ decrease on this interval. The binomial factor has that property, and each external distance is positive and affine there. Hence $f(q-1)f(r+1)\ge f(q)f(r)$. It follows that

$$
Q_p(S)\le (q-r)^2\sqrt{Q_p(F(S))Q_p(G(S))}.
$$

Sum over $A$ and apply Cauchy–Schwarz with the two multiplicity bounds. This gives $Q_p(A)\le L^{5/2}\sqrt{Q_p(B)}$. Integrating and applying Cauchy–Schwarz again gives

```math
\int_0^1 Q_p(B)\,dp\ \ge\ \frac{1}{L^5(m+1)^2}. \tag{2}
```

Transposition proves the horizontal case. In a union of rectangles the state factors across components at each fixed $p$, so the same proof applies to the component containing the cover. Using total $m$ in (2) remains valid and $L\le m$.

## 2. The four rotations

Let $T_x$ be the real symmetric term of $K$ that toggles event $x$ when legal, of strength $\sqrt{w_x}$. Put $\tau=1/(2m)$ and choose two independent fair signs $\sigma,\rho$. Take $U=\exp(-i\sigma\tau T_x)$ and $V=\exp(-i\rho\tau T_y)$. Prepare $\phi(\theta)$ with uniform $p$, apply $(VU)^\dagger UV$, undo the preparation and ask whether the record is blank.

For incomparable events the toggles commute, since neither changes any requirement for the other. For comparable events with an intermediate event, no two-step path can toggle both. For a cover $`x<y`$, holding the other bits fixed gives either a chain $00,10,11$ or a subinterval of it. The commutator on a full chain exchanges its two ends with opposite signs and magnitude $\sqrt{w_xw_y}$. In particular

```math
\|[T_x,T_y]\phi\|^2\ \ge\ w_x w_y Q_p(B).
```

All these rotations are real orthogonal in the rank gauge. The blank amplitude $h=\langle VU\phi,UV\phi\rangle$ is real. Since $1\le w_x\le m^2$ and $`\|U-1\|,\|V-1\|\le1/2`$, the difference $UV-VU=[U-1,V-1]$ has norm at most $1/2$. Thus $h\ge7/8$ and the failure probability is

```math
1-h^2=\tfrac{1+h}{2}\|(UV-VU)\phi\|^2
\ \ge\ \tfrac{15}{16}\|(UV-VU)\phi\|^2.
```

The component of $U$ odd in its sign is $-i\sigma\sin(\tau\sqrt{w_x})T_x/\sqrt{w_x}$ because every allowed toggle is a two-state block. In the average squared difference, retain only the term odd in **both** signs. The four parity components are orthogonal under sign averaging. The resulting lower bound on the average failure at fixed $p$ is

$$
\frac{15}{16}\sin^2(\tau\sqrt{w_x})\sin^2(\tau\sqrt{w_y})Q_p(B).
$$

Using $\sin z\ge 2z/\pi$ for $0\le z\le\pi/2$ and (2) yields the stated $\beta$. Under ideal rotations, $\lceil\beta^{-1}\log(2m^2/\delta)\rceil$ fresh trials per unordered pair suffice for total missed-cover risk at most $\delta/2$. There are no false positives in this ideal test.

## 3. Which way does the arrow point?

Use a slightly different return time. This allows one binary detector to measure a derivative without differencing two nearly identical clock readings. Let $f_x(p)$ be the probability of finding $x$ on at parameter $p$. For each $p$ choose

$$
s=\tau,\qquad
\theta_{1,2}=\arcsin\sqrt{p\cos s+\sin^2(s/2)}\ \mp s/2.
$$

Then $0\le\theta_1<\theta_2\le\pi/2$, $\sin\theta_1\sin\theta_2=p\cos s$, and $\cos\theta_1\cos\theta_2=(1-p)\cos s$. Prepare at $\theta_1$, apply one signed rotation, undo free evolution for time $\theta_2$ and measure the blank probabilities $R_\pm^2$, where

$$
R_\pm=\langle\phi(\theta_2)|e^{\mp i\tau T_x}|\phi(\theta_1)\rangle.
$$

The amplitudes are real and at least $\cos^m s-1/2\ge3/8$, so positive square roots recover them. The exact difference is

```math
D_x(p)=\frac{R_+-R_-}{2}
=\sin s\,\cos^{m-1}s\,
\frac{\sin(\tau\sqrt{w_x})}{\sqrt{w_x}} f_x'(p). \tag{3}
```

Indeed the rate of increase of $f_x$ with $\theta$ is twice the sum of $\sqrt{w_x}$ times the two real gauge amplitudes on each legal $x$ edge. Dividing by $2\sin\theta\cos\theta$ gives

```math
f_x'(p)=\sum_{I:\,x\ {\rm addable}}
\sqrt{w_x}\,C_I C_{I+x}p^{|I|}(1-p)^{m-1-|I|}.
```

For the signed return difference, the same two amplitudes occur at different angles. Their antisymmetric product extracts $\sin(\theta_2-\theta_1)$ and the remaining powers give $\cos^{m-1}s$. This proves (3), including the endpoints by continuity.

The unknown constant cancels in a ratio. Since $f_x(0)=0$, $f_x(1)=1$, the prefix law gives

```math
\mu_x=\frac{\int_0^1 pD_x(p)\,dp}{\int_0^1 D_x(p)\,dp}
=1-\int_0^1 f_x(p)\,dp
=\frac{\mathbb E[\mathrm{position}(x)]}{m+1}.
```

Positions start at one. Every known cover points from smaller to larger $\mu$, with a gap at least $1/(m+1)$. The means alone do not tell which pairs are covers.

There is also information in the scale. The integral of $D_x$ divided by $\tau\sin s\cos^{m-1}s$ is $\sin z/z$ for $z=\tau\sqrt{w_x}\in(0,1/2]$. This strictly decreasing function identifies the normalized strength even if the order is unknown. Its derivative in $w_x$ has magnitude at least $\tau^2/(3\pi)$, by writing $`\sin z/z=\int_0^1\cos(tz)\,dt`$ and using $\sin(tz)\ge 2tz/\pi$.

For the extension of this orientation argument beyond rectangles, $1\le w_x\le m^2$ follows from the paired rule. Subtract the imbalance after adding $x$ from the imbalance before. It is $2w_x$ less the weights of blocked deletions and newly enabled additions, and equals two. For the upper bound the normalized spin ladder has a strictly positive eigenvector of $K$ with eigenvalue $m$, since every ideal occurs with positive coefficient in its rank vector. Nonnegativity bounds the spectral norm by $m$ (divide any eigenvector pointwise by that positive vector and take an entry of maximum absolute ratio). Every entry is therefore at most $m$ in magnitude.

## 4. Precision

For example, the denominator $\int D_x$ is at least $d_0=1/(2\pi^2m^2)$ by (3). It suffices to estimate both integrals to absolute error $\eta=d_0/[16(m+1)]$. The ratio error is at most $2\eta/(d_0-\eta)<1/[4(m+1)]$. One can use a uniform midpoint grid of $\lceil2m^2/\eta\rceil$ points. The prefix representation makes $f_x$ a mixture of binomial tails, so $|f_x'|\le m$ and $|f_x''|\le m(m-1)$ by differencing the step coefficients of each tail in Bernstein form. Both integrands have derivative bounded by $m^2$, giving quadrature error below $\eta/2$.

Estimate each blank probability to error $3\eta/16$. Taking a square root then incurs error at most $\eta/2$ since the true amplitude is at least $3/8$. For $J$ settings, $\lceil\log(4J/\delta)/(2(3\eta/16)^2)\rceil$ repetitions per setting suffice by Hoeffding's inequality and a union bound. With the cover test this gives overall failure probability at most $\delta$. These estimates assume fresh, independent starts. They are upper bounds, with no claim of practical efficiency.

## 5. Implementing selected rotations

Assign distinct binary codes $c_x$ of length $\ell=\lceil\log_2 m\rceil$ to the labels. Allow instantaneous sign masks $`(-1)^{\sum_x (c_x)_j n_x}`$, with $n_x$ the occupancy, and the total parity $(-1)^{\sum n_x}$. Total parity reverses the free Hamiltonian. For each of $M=2^\ell$ binary words $u$, conjugate $K$ by the product of the indicated masks and also use total parity when $u\cdot c_x$ is odd. The resulting Hamiltonian has coefficient $(-1)^{u\cdot(c_y+c_x)}$ on term $T_y$. Averaging over the words leaves precisely $T_x$. The masks address labels and need no prior geometry.

In each of $N$ cycles run each conjugated Hamiltonian for $\tau/(MN)$. The operator error from the target rotation is at most $\tau^2m^2/(2N)$. Indeed for a two-term split, integrating the derivative of the product relative to the exact evolution bounds its error by half the time squared times the commutator norm. Adding terms one at a time sums that bound over pairs. Each pair costs at most $2m^2$ in commutator norm. Summing the cycle errors gives the displayed estimate.

For finite synthesis use a probability threshold $\beta/2$ in the cover test. Per-rotation norm error at most $\min(\beta/64,3\eta/64)$ contributes at most $\beta/8$ to a four-rotation probability and $3\eta/32$ to a one-rotation probability. Use sampling errors $\beta/8$ and $3\eta/32$ respectively, with Hoeffding's bound as above. The separation survives at polynomial cost. This assumes controlled masks, calibrated times and negligible additional errors. The polynomial guarantee does not extend to arbitrary noise or to an apparatus with only free evolution.

Uniform continuous sampling in the cover test can also be discretized. The failure probability changes by at most $4m|\theta-\theta'|$ when the preparation and its inverse change by that angle, by the norm bound on $K$. For $p=\sin^2\theta$ and $p'=\sin^2\theta'$ one has $|p-p'|\ge\sin^2|\theta-\theta'|$. Rounding $p$ to the midpoint of bins of width at most $(\beta/(16\pi m))^2$ thus costs at most a further $\beta/8$, leaving the threshold valid.

[The finite check](rectangle.py) compares (1) to exact prefix counts, tests the two compression maps and (2), and checks the signed returns against small matrix evolutions. These are mathematical and computational tests of the specified clock.
