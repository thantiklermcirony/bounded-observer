# How many stable modes can imitate the product energy?

**Daniel John Murray · The Bounded Observer · R224 · Analytical draft for review**

[Guide](README.md) · [Numerical checks](finite.py)

The product alternative of R223 has a smooth positive energy, bounded velocity and transitive changes of observer. Its quartic equation also has imaginary frequencies at zero momentum. This alone does not tell an experimentalist how accurately to measure the **one** branch they see. A different equation with more modes might place a real root close to the target at every measured momentum.

Here are three conclusions for linear evolution on a continuum.

* A polynomial of total degree at most $N\ge2$ with stable frequencies faces a strictly positive error floor at **$4N-2$ settings on one line**. The floor needs no bound on the coefficients, hidden frequencies, residues or separation of roots. A different mode may provide the match at each setting.
* For a Hermitian system with one channel travelling in one direction and $n-1$ channels travelling in the other, **$2n$ settings are necessary and sufficient** in the worst case. Any $2n-1$ exact target readings on the line can be matched by its upper band. On a small patch the power of the patch width in the precision threshold is sharp too.
* On a fixed bounded line interval the optimal order needed for uniform error $\varepsilon$ grows as $\log(1/\varepsilon)$ up to constants. In the specified two-speed construction with helpers below their front, the largest required helper detuning grows as **$\log^2(1/\varepsilon)$**, even if extra helpers are allowed. A large detuning is avoidable by using a different class of systems with more modes. A separate three-setting test constrains how much spectral weight one fixed probe must miss.

All statements concern the calibrated product hypothesis and the stated system classes. These are tests of possible completions. They do not claim that any particular material has the product shell or that nature supplies a finite polynomial description.

## 1 · The line and the invisible root

Use R223 Product coordinates. The four factors are $E+u_i\cdot p$, with rows $u_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$. They are positive and their product is one. This normalization can preserve the time direction. If the original positive factors are $b_i(E+v_i\cdot p)$ with $b_i>0$, absorb the product constant into common units, subtract the row mean by a linear energy tilt and use the three independent columns of the centred rows as a momentum chart. They span the same zero-sum subspace as the tetrahedral columns. This requires an independently specified chart or a calibrated hypothesis. Changing the chart separately for each reading invalidates the test.

On $p=(t,t,t)$ write

$$
 q=E-t,\qquad y=E+3t,\qquad q^3y=1,\qquad
 t(q)=(q^{-3}-q)/4,\quad E(q)=t(q)+q,\quad q>0. \tag{1}
$$

Every positive $q$ gives a distinct real setting. Fixing $t$ yields $z^4+4tz^3-1=0$. The function $(z^{-3}-z)/4$ decreases bijectively onto the real axis on **each** real half-line, hence two simple real roots and a nonreal conjugate pair. Let $z$ denote the root with positive imaginary part. For $z=r e^{i\theta}$, reality of $z^{-3}-z$ gives $r^4=1-4\cos^2\theta$. Thus for $|t|\le T$,

```math
 r_*=(1+4T)^{-1/3}\le |z|\le1,\qquad
 \mathrm{Im}\,z\ge d_*=\sqrt3\,r_*/2.
```

The lower bound uses $1=|z|^3|z+4t|$. The unobserved frequency $\zeta=t+z$ belongs to the product equation. No physical preparation at a complex frequency is used below.

## 2 · A finite test independent of the hidden spectrum

Let $D(\omega,t)$ be a nonzero polynomial of total degree at most $N$, of frequency degree at most $n\le N$. Each measured spectral line must be a zero. At every tested $t$ the frequency polynomial is nonzero and all its roots are real. A first-order Hermitian system $H(t)=A+tB$ on $n$ components has this property with $N=n$ and $D=\det(\omega I-H)$. Higher-order local equations have to count their actual total degree. Remove redundant constraints before making the assumption. A polynomial vanishing identically in frequency at a setting is no characteristic test there.

### Count the independent restrictions

Define $L(q)=D(E(q),t(q))$. A monomial $q^i y^j$ with $i+j\le N$ restricts to $q^{i-3j}$. Hence

```math
 q^{3s}L(q)=\sum_{a\in S}h_a q^a,\qquad
 s=N,\qquad S=\{i+3(N-j): i,j\ge0,\ i+j\le N\}.
```

For each $k=N-j$ this includes the integers $3k,\ldots,4k$. For $N\ge2$ the union is $0,\ldots,4N$ except $1,2,5$. Thus $m=|S|=4N-2$. For $N=1$ take $`S=\{0,3,4\}`$ and $m=3$. Put $D_{\max}=\max S$.

At any $m$ distinct positive $q_j$, interpolation in these powers is invertible. A real combination with $m$ distinct positive zeros must vanish by dividing by the smallest power, differentiating and using Rolle's theorem inductively. The real and imaginary parts give the complex statement. In particular exact zeros at all these settings would force $L(z_j)=D(t_j+z_j,t_j)=0$ too, contradicting stability. This count is exact for general polynomial restriction interpolation. We do not claim minimality among all hyperbolic polynomials. Section 4 gives a class with a sharp physical count.

### Quantitative separation

For each setting write $E_j=t_j+q_j$, $z_j$ as in section 1 and

```math
 V_{ja}=q_j^{a-3s},\qquad W_{ja}=z_j^{a-3s},\qquad A_*=WV^{-1},
 \qquad d_j=\mathrm{Im}\,z_j,\quad
 R_j=\sqrt{1+\left(\frac{q_j-\mathrm{Re}\,z_j}{d_j}\right)^2}.
```

For every real $\lambda$,

$$
 |E_j-\lambda|\le R_j|\zeta_j-\lambda|
$$

by Cauchy–Schwarz in two coordinates. If a root lies within $\varepsilon_j$ of $E_j$, use instead $\varepsilon_j/d_j$ for that factor. Factorizing at each fixed $t_j$ cancels the entire leading coefficient, even if it varies strongly. With $v_j=D(E_j,t_j)$,

```math
 |v_j|\le \varepsilon_j C_j|(A_*v)_j|,\qquad C_j=R_j^{n-1}/d_j. \tag{2}
```

Here $v\ne0$ since otherwise the upper-half-plane values would vanish. Therefore for **any** positive weights $w_j$,

```math
 \boxed{\quad 1\le\max_j\frac{\varepsilon_j C_j}{w_j}
                 \sum_k |(A_*)_{jk}|w_k .\quad} \tag{3}
```

Apply (2) at the largest $|v_j|/w_j$. With $w_j=1$ take the reciprocal of the largest weighted row sum to get a lower bound on the worst frequency error. A violation rejects the whole class, including candidates with unobserved roots at arbitrarily large energies. It suffices that the spectrum be stable at the tested settings. No smooth continuation of the **selected root** from one setting to the next is needed.

With convention $e^{-i\omega t_{\rm time}}$, roots in the closed lower half-plane also satisfy the same two-coordinate bound, since the imaginary distance to $\zeta_j$ grows. Then $\varepsilon_j$ must bound complex distance including linewidth. More generally if every root has imaginary part at most $\gamma$ with $0\le\gamma<\min_j d_j$, replace $d_j$ in the nearest-root factor by $d_j-\gamma$ and $R_j$ in (2) by $(R_j+\gamma/d_j)/(1-\gamma/d_j)$. For a root above the axis apply the triangle inequality after projecting it to the real axis. Failure of this relaxed test forces a growing mode somewhere among these settings if the degree and line matches are maintained.

## 3 · An explicit schedule and rate

The following bound avoids numerical inversion. Choose $`0<h<1`$, $a_0=1-h$, $b_0=1+h$ and the $m$ settings

$$
 q_j=1+h\cos(j\pi/(m-1)),\quad j=0,\ldots,m-1.
$$

Use $T=\max(|t(a_0)|,|t(b_0)|)$, $`R_*=\sqrt{1+((b_0+1/2)/d_*)^2}`$ and $\kappa=D_{\max}-m+1$. For either exponent list in this paper, the worst distance from the target to a nearest stable root satisfies

```math
 \boxed{
 \varepsilon_{\max}\ge
 2d_* R_*^{1-n}(r_*/b_0)^{3s}a_0^\kappa
 \left[\frac{h}{2(1+b_0)}\right]^{m-1}.} \tag{4}
```

To prove this, consider the cardinal interpolation polynomial in the powers $S$ for node $q_i$. It vanishes at all other nodes. On division by $\prod_{k\ne i}(x-q_k)$ the remaining polynomial of degree at most $\kappa$ has coefficients of one sign. Here is an elementary verification of that fact.

For increasing exponents $`a_1<\cdots<a_m`$ let $F_a(x)$ be the determinant of $(x_i^{a_j})$ divided by the ordinary Vandermonde determinant. It is a symmetric polynomial by alternating divisibility. Its coefficients are nonnegative by the recursion

```math
 F_a(x_1,\ldots,x_{m-1},z)=
 \sum_{a_j\le b_j<a_{j+1}}
 z^{\sum a_j-\sum b_j-(m-1)} F_b(x_1,\ldots,x_{m-1}).
```

Indeed, starting at the last column, subtract $z^{a_{j+1}-a_j}$ times column $j$ from column $j+1$. Expand along the last row, divide out each $x_i-z$ and use the geometric sums. The signs cancel those of the Vandermonde. The base case is one monomial. Evaluating the determinant ratio with just node $q_i$ replaced by $x$ gives the claimed cardinal factorization. At $|z|\le1$ the residual factor relative to its value at $q_i$ is bounded by $\max(1,1/q_i)^\kappa$.

Restore the Laurent prefactor $(q_i/z)^{3s}$ and bound the other factors by $(1+b_0)/|q_i-q_k|$. The sum over $i$ of the reciprocal products of node gaps is $2^{m-2}/h^{m-1}$. To see this, interpolate the alternating values of the Chebyshev polynomial $\cos((m-1)\arccos((x-1)/h))$. The signs of the leading cardinal coefficients alternate too, so their absolute sum equals its leading coefficient, given by the cosine recurrence. This choice minimizes that gap sum over $m$ nodes in the same interval, since the same polynomial has absolute value at most one there. It need not optimize every factor in (3). Substituting these estimates proves (4).

For fixed $h$, taking $n=N$ gives a positive constant times a fixed exponential in $-N$. Thus arbitrarily fine tuning at fixed degree cannot remove the discrepancy. A system with one frequency root but unbounded spatial derivative order can simply interpolate the readings by $\omega-P(t)$. Counting visible lines alone does not control total order.

## 4 · A sharp schedule for two characteristic speeds

Consider the $n$-component Hermitian pencil

```math
 H(t)=
 \begin{pmatrix}
 t+b & c^\dagger\\
 c & -3t I-S_0
 \end{pmatrix},
 \qquad S_0=S_0^\dagger.
```

It has a one-dimensional $+1$ speed eigenspace and an $(n-1)$-dimensional $-3$ eigenspace in the chosen line coordinate. All constant mixing is allowed. In a basis diagonalizing $S_0$, denote the detunings by $s_\ell$. Its characteristic determinant is

$$
 (q-b)\prod_\ell(y+s_\ell)
 -\sum_\ell |c_\ell|^2\prod_{j\ne\ell}(y+s_j).
$$

Here $q=\omega-t$, $y=\omega+3t$ before restricting. The allowed powers after restriction are now

```math
 s=n-1,\qquad S=\{3k,3k+1:0\le k\le n-1\},
 \quad m=2n,\quad \kappa=n-1.
```

Thus (3) and (4) apply with **$2n$** settings. No sign on the detunings was used.

### Matching any one fewer, with a single ordered eigenvalue

In the construction take $s_\ell>0$. For $y>0$ the scalar equation for a coupled eigenvalue is

$$
 q=R(y)=b+\sum_\ell\frac{|c_\ell|^2}{y+s_\ell}.
$$

The target is $f(y)=y^{-1/3}$. Fix a scale $Y>0$, set $\xi=y/Y-1$ and use the probability measure

```math
 d\nu(u)=C u^{-2/3}(1-u)^{-1/3}du,\qquad 0<u<1,
 \qquad
 f(y)=Y^{-1/3}\int_0^1\frac{d\nu(u)}{1+\xi u}.
```

Substitution $s=(1-u)/u$ reduces the integral to a constant times $`\int_0^\infty s^{-1/3}/(s+y/Y)\,ds`$. Rescale $s$ and normalize at $y=Y$. Each positive discrete measure with an atom at zero and $n-1$ positive interior atoms realizes this formula with $R$ in place of $f$. An atom of weight $w$ at zero gives $b=Y^{-1/3}w$, and one at $u>0$ gives

$$
 s_\ell=Y(1-u)/u,\qquad |c_\ell|^2=Y^{2/3}w/u.
$$

Let $k=n-1$ and take any $2k+1$ target readings. Write $Q(u)=\prod_i(1+\xi_i u)$ using their $y_i$. Choose the $k$ zeros of the monic degree-$`k`$ orthogonal polynomial for $`u\,d\nu/Q`$ and add the fixed node zero. The polynomial exists by positive definiteness of the moment matrix. It has $k$ simple interior roots because multiplying by the factors at all its interior sign changes would otherwise give a polynomial of degree below $k$ with nonzero inner product.

The interpolatory quadrature on these $k+1$ nodes for $d\nu/Q$ integrates every polynomial through degree $2k$ exactly. Divide by the node polynomial $u$ times the orthogonal polynomial. The quotient has degree at most $k-1$, so its contribution integrates to zero. Each weight is positive by testing the square of its cardinal polynomial. This includes $k=0$ with node zero alone.

Multiply each weight by $Q$ at its node. The resulting discrete measure integrates every $1/(1+\xi_i u)$ against $d\nu$ exactly because $Q/(1+\xi_i u)$ has degree at most $2k$. At $\xi_i=0$ this remains true since one factor is constant. Therefore $R(y_i)=q_i$ at **every** setting. The matching frequency is above every helper diagonal. The function $\omega-t-R(\omega+3t)$ is strictly increasing there, with derivative at least one. This identifies the upper eigenvalue, also by interlacing or by eliminating the helper components. The same branch passes all the measurements. This construction proves necessity of $2n$ in the worst case for fixed finite schedules without restrictions on unmeasured parameters.

### Uniform approximation and precision cost

Use the same quadrature with $Q=1$. Let $`0<y_-\le y\le y_+`$ be the target range on a bounded interval. Put $Y=\sqrt{y_-y_+}$ and $v=(y-Y)/(y+Y)$, with $`|v|\le v_*<1`$. Then

$$
 \frac{1}{1+\xi u}=\frac{1-v}{1+v(2u-1)}.
$$

The geometric series through degree $2k$ is integrated exactly. Bound its tail on the entire unit interval and use that both measures have total mass one. With $\lambda_{\max}$ the upper eigenvalue,

```math
 |\lambda_{\max}(t)-E(t)|
 \le |R(y)-f(y)|
 \le 2Y^{-1/3}\frac{1+v_*}{1-v_*}v_*^{2n-1}. \tag{5}
```

The first inequality uses the derivative bound on the secular equation between its root and the target. Both frequencies lie above the helper diagonals. For the $q$ interval of (4), $`v_*=O(h)`$ near rest. Thus for fixed $n$ the optimal uniform frequency error in this class is of order $h^{2n-1}$ as $h\to0$, by (4) and (5). On any fixed interval with nonempty interior near rest the lower and upper bounds give order $\log(1/\varepsilon)$ for the minimum total polynomial degree. The precise exponential constants need not coincide. The same degree scaling holds on any fixed compact interval of positive length by centring the node grid inside its positive $q$ interval and replacing $a_0^\kappa$ in (4) by $\min(1,a_0)^\kappa$.

These pencils can be extended to three momentum coordinates by using the linear diagonals $-u_2\cdot p$ and $-u_1\cdot p$ in place of $t$ and $-3t$. Only the chosen line is fitted. The system has real frequencies and unitary mode evolution. No lower bound on the entire first-order generator, positive many-body vacuum, or interacting completion is established by this example.

## 5 · The cost of placing the unobserved bands

Here restrict to the pencil of section 4 with $s_\ell\ge0$. The constant $b$ may have either sign. Suppose a frequency with $y>0$ is seen at each setting. Even if the visible mode is the only one recorded, it must solve the scalar equation above, since the other diagonal block is invertible there. In this section use dimensionless values $Y^{1/3}q$ for the ordinate. Each helper contributes a positive atom at $u_\ell=Y/(Y+s_\ell)$, and $b$ contributes a possibly signed atom at zero.

### Exact detuning threshold at $2k+1$ settings

Let $k\ge1$, take $2k+1$ distinct $y_i$ and put $0\le\xi_i=y_i/Y-1\le B$ by choosing $Y\le\min y_i$. Define $Q$ as above and

```math
 \lambda_Q=\min_{0\ne P,\ \deg P<k}
 \frac{\int u^2 P(u)^2\,d\nu/Q}
      {\int u P(u)^2\,d\nu/Q}.
```

This is the smallest interior quadrature node just constructed. Indeed the exact quadrature writes the ratio as an average of the positive nodes, and the polynomial vanishing on the other $k-1$ nodes attains the minimum. Any exact matching measure, even with many more helpers, integrates every polynomial through degree $2k$ divided by $Q$ correctly. The simple fractions $1/(1+\xi_i u)$ span this space, by evaluating after clearing denominators at the distinct poles, with a constant if one $\xi_i=0$. The factor $u$ kills the signed atom at zero. Thus some coupled helper must have $u_\ell\le\lambda_Q$. The quadrature construction attains equality in

```math
 \boxed{\ \max_{\ell:\,c_\ell\ne0}s_\ell
       \ \ge\ Y(\lambda_Q^{-1}-1).\ } \tag{6}
```

The right side is the sharp minimum detuning over **any number** of helpers for exact interpolation. A diagonal helper with this detuning puts at least one eigenfrequency at or below its diagonal value $-s_\ell$ at rest by the Rayleigh quotient.

### How fast does this cost grow?

Let $\lambda_0$ denote the same minimum for $Q=1$, and $K=k(k+1)$. Then

$$
 \frac{9K}{28}+\frac67\ \le\ \lambda_0^{-1}\ \le\ \frac{3K}{4},
 \qquad \lambda_0/(1+B)\le\lambda_Q\le\lambda_0. \tag{7}
$$

For the second assertion, reweighting a positive measure by a decreasing function reduces its mean. This follows by integrating $(u-v)(w(u)-w(v))\le0$ over two copies for decreasing $w$. Apply it at fixed $P$ to $1/Q$, and then to $Q/(1+Bu)^{2k+1}$. The minimum for the latter full power in the denominator is $\lambda_0/[1+B(1-\lambda_0)]$. To check, substitute $v=(1+B)u/(1+Bu)$ in the sign test for $`\int (u-a)uP^2\,d\nu/(1+Bu)^{2k+1}`$. Writing $D=1+B-Bv$, the polynomial becomes $D^{k-1}P(v/D)$, ranging over all polynomials of degree below $k$ by the invertible substitution. Up to a positive constant the new integral has factor $v-aD$ against $`v\,d\nu(v)`$ times this polynomial squared. Its threshold is as stated.

For the first assertion let $\pi$ be the degree-$`k`$ orthogonal polynomial for $`u\,d\nu`$ with $\pi(0)=1$. It satisfies

$$
 u(1-u)\pi''+(4/3-2u)\pi'+K\pi=0.
$$

Indeed the differential operator without $K$ is symmetric for weight $u^{1/3}(1-u)^{-1/3}$ by integration by parts with vanishing boundary factor $u(1-u)$ times the weight. It preserves degrees, with leading coefficient multiplier $-K$, so orthogonality proves the equation. For its roots $\lambda_j$ in increasing order, evaluation and differentiation at zero give

$$
 \sum_j\lambda_j^{-1}=3K/4,\qquad
 \sum_j\lambda_j^{-2}=27K^2/112+9K/14 .
$$

The largest reciprocal is between the ratio of these sums (second over first) and the first sum. Since the first node is $\lambda_0$ in our minimum notation, this proves (7). In particular the construction (5) only needs detunings of order $Yk^2$.

### A finite error certificate

For any real polynomial $P$ of degree below $k$ and $a\in(0,1)$ let $L(u)=u(a-u)P(u)^2$. Compute coefficients by partial fractions,

```math
 \frac{L(u)}{Q(u)}=\sum_i\frac{c_i^*}{1+\xi_i u},\qquad
 c_i^*=\frac{\xi_i^{2k}L(-1/\xi_i)}
                   {\prod_{j\ne i}(\xi_i-\xi_j)} .
```

Use the continuous numerator limit at zero. These real coefficients are unrelated to the matrix couplings. Suppose $|Y^{1/3}q_i-(1+\xi_i)^{-1/3}|\le d_i$ at the actual line frequencies. If

```math
 \sum_i |c_i^*|d_i <
 \sum_i c_i^*(1+\xi_i)^{-1/3}
 =\int L\,d\nu/Q, \tag{8}
```

then some coupled helper must have $`u_\ell<a`$, or equivalently $s_\ell>Y(1/a-1)$. Indeed an atom at zero supplies nothing and all atoms at or above $a$ contribute nonpositively. This is a finite linear witness that can be evaluated from the settings. It also exposes the cost of the cancellations in the test. If the true line locations have uncertainty, the coefficients and the margin must be bounded over that uncertainty.

Here is a uniform rate, to ensure the detuning cost survives nonzero errors. Take $k\ge2$, $a=2\lambda_0<1$, $P=\prod_{j=2}^k(1-u/\lambda_j)$ for the unweighted roots just used. From the mean comparison,

```math
 \int L\,d\nu/Q\ge\lambda_0\int uP^2\,d\nu/Q.
```

On $0\le u\le2/(3K)$ one has $P\ge1/2$ by the sum of reciprocal roots, and $Q\le\exp(B)$ since $(2k+1)2/(3K)\le1$. Integrating just there gives the lower bound

```math
 \int L\,d\nu/Q\ge
 \frac{C}{4}e^{-B}\left(\frac23\right)^{4/3} K^{-7/3},
```

where $C$ is the normalization in $d\nu$. For the numerator in the coefficient formula use
$|\xi^{2k}L(-1/\xi)|=(1+a\xi)\prod_{j=2}^k(\xi+1/\lambda_j)^2$.
The differential equation by power series gives $\prod_j\lambda_j^{-1}=(2k)!/[k!\prod_{j=0}^{k-1}(4/3+j)]\le4^k$. In fact consecutive coefficient magnitudes have ratio $(K-j(j+1))/[(j+1)(j+4/3)]$. If consecutive sorted nodes $\xi_i$ are separated by at least $g/k$, then

```math
 \sum_i|c_i^*|\le
 (1+B)^{2k-1}16^k(k/g)^{2k}\frac{2^{2k}}{(2k)!}
 \le (1+B)^{2k-1}16^k(e/g)^{2k}.
```

The first bound sums reciprocal factorials on the two sides of each node, and the second follows by integrating $\log x$ to bound the factorial. Thus errors exponentially small in $k$ suffice for a detuning lower bound of order $Yk^2$.

To translate this into uniform frequency accuracy, choose a fixed positive-length subinterval of target $y$ values and take $2k+1$ equally spaced target $y$ values there. Use $t_i=(y_i-y_i^{-1/3})/4$ for the intended settings. If every frequency is within $\varepsilon$ of target then the **actual** $y_i'$ differ by at most $\varepsilon$ and remain uniformly positive. Choose $Y$ below this interval with slack. For $\varepsilon$ sufficiently small compared with $1/k$, actual $\xi_i'$ have the required spacing with fixed $g>0$ and a fixed upper bound $B$. By the mean value theorem the ordinate errors in (8) are at most $Y^{1/3}(1+y_{\rm low}^{-4/3}/3)\varepsilon$ where $y_{\rm low}>0$ bounds the actual and intended $y$ from below. Choosing $k$ the integer part of a sufficiently small positive constant times $\log(1/\varepsilon)$ makes (8) hold as $\varepsilon\to0$. The lower bound (7) on $1/\lambda_0$ and the construction (5) therefore agree in order. No bound on residues, mode count or the size of $b$ went into this detuning lower bound within the specified class.

## 6 · The exact smallest frequency error for a finite schedule

The conservative lower bounds (3) and (4) leave an important experimental question. Could better tuning actually reach an error just above the rejection threshold? In a specified class one can compute the **exact** threshold, including the fact that moving a frequency changes $q$ and $y$ together.

Take the Hermitian pencil of section 4 with $k=n-1\ge1$ helpers. Fix $Y>0$ and require $s_\ell>-Y$. This includes all the helpers of section 5 and allows some negative detuning. Choose $2n=2k+2$ target points indexed from zero in order of increasing $y_i>Y$. Let $q_i=y_i^{-1/3}$ and hold $t_i=(y_i-q_i)/4$ fixed. Define

```math
 \sigma_i=(-1)^i,\qquad
 g_*=\tfrac12\min_{i\ {\rm odd},\ i+1<2n}(y_{i+1}-y_i).
```

Choose the schedule with $`g_*<y_0-Y`$. For trial error $`0\le e<g_*`$ form the alternating endpoints

$$
 \xi_i=\frac{y_i-\sigma_i e}{Y}-1,\qquad b_i=q_i-\sigma_i e.
$$

The $\xi_i$ remain positive and strictly ordered. Use these numbers to construct a symmetric matrix with entries depending only on the index sum,

$$
 H_{ab}(e)=\sum_i
 \frac{(-1)^{a+b+1}\xi_i^{2k-a-b} b_i}
      {\prod_{j\ne i}(\xi_i-\xi_j)},\qquad 0\le a,b\le k. \tag{9}
$$

**The first $e$ for which $H(e)$ ceases to be positive definite is the minimum possible worst absolute frequency error at the specified settings.** One upper eigenvalue branch attains the minimum with $b>0$ and all detunings strictly positive. A positive definite test at a trial $e$ proves no fit of that quality exists even if the observed root can be chosen freely under $s_\ell>-Y$. If the measured branch must be the upper eigenvalue, the same minimum holds for arbitrary real detunings.

### Why positivity forbids a fit

For any polynomial $P$ of degree at most $k$ define $Q=\prod_i(1+\xi_i u)$. Expand $uP^2/Q$ in simple fractions as in (8). Its coefficients are

$$
 d_i(P)=-\frac{[\xi_i^k P(-1/\xi_i)]^2}
                   {\prod_{j\ne i}(\xi_i-\xi_j)} .
$$

They have signs $\sigma_i$ when nonzero. The quadratic form of (9) on the coefficient vector of $P$ is $\sum_i d_i(P)b_i$. For a feasible system choose $P$ vanishing at all its coupled helper nodes $u_\ell=Y/(Y+s_\ell)>0$. The constant term in $R$ contributes zero since $\sum_i d_i(P)=0$. Therefore

$$
 \sum_i d_i(P) R(y_i-\sigma_i e)=0.
$$

On the trial intervals $y>Y$, every matching eigenfrequency lies above every helper diagonal and solves the scalar equation. Monotonicity of $\omega-t_i-R(\omega+3t_i)$ gives
$\sigma_i[R(y_i-\sigma_i e)-b_i]\ge0$. Thus the matrix has a nonpositive quadratic value on this nonzero $P$. At $e=0$ the target integral in section 4 makes $H$ positive definite. As $e$ increases to $`g_*`$ at least one odd node collides with its next even node. On $P=1$ the paired coefficients diverge with equal opposite leading magnitudes. The negative coefficient multiplies the larger ordinate since $q_i+e>q_{i+1}-e$. Every colliding pair contributes divergence of the same negative sign. Hence a first singularity $`e_*`$ exists strictly between zero and $`g_*`$.

### Why the singularity gives a physical pencil

At $`e_*`$ let $\mathcal L$ be the linear functional on polynomials through degree $2k$ given by the moments $H_{ab}=\mathcal L(u^{a+b})$. Its quadratic form is positive semidefinite and singular. More specifically $\mathcal L$ is integration against the positive weight $`Y^{-1/3}u\,d\nu/Q`$ **minus** positive point masses at the negative numbers $-1/\xi_i$. To see this, replace each $b_i$ by $`(y_i-\sigma_i e_*)^{-1/3}`$ in (9). This would give the integral by the simple fractions. The signed difference between this replacement and $b_i$ has sign $\sigma_i$ and strictly positive magnitude. In the quadratic form the replacement adds a positive multiple of $P(-1/\xi_i)^2$ at each node.

Consequently $\mathcal L(uP^2)>0$ for every nonzero polynomial of degree below $k$. The leading $k$-by-$`k`$ block must be positive definite. Otherwise some such $P$ has $\mathcal L(P^2)=0$, and Cauchy–Schwarz against $uP$ would give $\mathcal L(uP^2)=0$. Thus the kernel is one-dimensional, spanned by a monic degree-$`k`$ polynomial $J$.

On polynomials of degree below $k$ with inner product $\mathcal L(PQ_1)$, let $U$ multiply by $u$ and reduce modulo $J$. The kernel identity $\mathcal L(JR)=0$ for $\deg R\le k$ makes $U$ self-adjoint and positive definite by the preceding inequality. The vector $1$ is cyclic since its first $k$ powers under $U$ are the monomials through degree $k-1$. Thus $U$ has $k$ distinct positive eigenvalues $u_\ell$, with positive spectral weights $w_\ell$ for the vector $1$. This discrete measure represents $\mathcal L$ through degree $2k$. Indeed, reduce each of two factors of degrees at most $k$ modulo $J$ inside the inner product. Every monomial through $2k$ is such a product.

In fact every $u_\ell$ lies strictly below one. For any nonzero $P$ of degree below $k$ the signed representation gives

$$
 \mathcal L\big(u(1-u)P^2\big)>0 .
$$

The continuous part is strictly positive and each subtracted mass sits where $u(1-u)<0$. The degree is at most $2k$. In the discrete representation take $P$ vanishing at all but one node. This gives $w_\ell u_\ell(1-u_\ell)P(u_\ell)^2>0$, as required.

Give $R$ the simple fractions $[1+(y/Y-1)u_\ell]^{-1}$ with positive amplitudes $w_\ell Q(u_\ell)/u_\ell$. These realize the prescribed moments. They correspond to $s_\ell=Y(1/u_\ell-1)>0$ and squared couplings equal to amplitude times $Y/u_\ell$. The remaining mismatch to the $2k+2$ endpoint ordinates is constant. In fact the $2k+1$ moment equations annihilate the constants and have rank $2k+1$ by the distinct-node Vandermonde matrix in (9). Absorb that constant into the free diagonal $b$. The upper root then hits all the alternating endpoints, proving attainment.

To determine the sign of $b$, write $`y_i^*=y_i-\sigma_i e_*`$ and expand

$$
 \frac{J(u)^2}{Q(u)}=\sum_i\frac{\rho_i}{1+\xi_i u},\qquad
 \rho_i=\frac{\xi_i^{2k+1}J(-1/\xi_i)^2}{\prod_{j\ne i}(\xi_i-\xi_j)} .
$$

The signs are $-\sigma_i$ since the roots of $J$ are the positive quadrature nodes. The differences $`b_i-(y_i^*)^{-1/3}`$ have these same signs. Substituting the fitted $`R(y_i^*)=b_i`$, the helper contributions vanish at the roots of $J$ and the constant contributes $b J(0)^2$. Thus

```math
 bJ(0)^2=\sum_i\rho_i b_i
 >\sum_i\rho_i(y_i^*)^{-1/3}
 =Y^{-1/3}\int_0^1\frac{J^2}{Q}\,d\nu>0 .
```

This proves attainment even when all detunings and the free diagonal must be strictly positive. It also justifies bisection. Once the endpoint table first becomes singular, the attaining pencil remains a feasible fit at every larger tolerance, so the table cannot become positive definite again on $`[e_*,g_*)`$.

### If the upper branch is required, the detunings are unrestricted

Call the attaining rational function $`R_*`$. Suppose another pencil with arbitrary detunings has a strictly smaller maximum upper-branch error. Write $\widehat R$ for its secular function and $p=\max_\ell(-s_\ell)$ for its highest helper level in the $y$ coordinate, including decoupled helpers. At the first odd endpoint the competing upper eigenvalue is strictly lower than the attaining one. By the Rayleigh quotient $`p<y_1^*`$. Thus at every endpoint $i\ge1$ the helper block in the competing pencil lies strictly below the endpoint. The scalar Schur complement of $\omega I-H(t_i)$ then gives

```math
 \mathrm{sign}\big(\widehat R(y_i^*)-R_*(y_i^*)\big)=\sigma_i .
```

Indeed at an even endpoint a strict improvement places the top above the endpoint, and at an odd endpoint below it. Consequently there are at least $2k$ distinct zeros of $`\widehat R-R_*`$ between the successive endpoints from index $1$ through $2k+1$. Its numerator over the product of the two reduced denominators has degree at most $2k$, strictly less if the competitor has fewer than $k$ distinct coupled poles. In the remaining case $p$ is a coupled pole. If $`p<y_0^*`$ the same sign test at index zero gives another zero. If $`p\ge y_0^*>0`$, the difference tends to positive infinity just above $p$ and is negative at $`y_1^*`$, again giving an additional zero. Both cases contradict the degree bound. This extension uses the upper eigenvalue throughout. The free-branch rejection statement above retains its detuning hypothesis.

For a reproducible example take $Y=1/2$ and $q_i=1-i/[3(2n-1)]$. The code bisects (9) using exact rational arithmetic to interval width below $10^{-20}$. The table rounds the resulting minimax errors in the chosen frequency units.

| Total modes | Fixed settings | Smallest possible largest error |
| ---: | ---: | ---: |
| 2 | 4 | $8.41110\times10^{-4}$ |
| 3 | 6 | $3.38003\times10^{-6}$ |
| 4 | 8 | $1.22340\times10^{-8}$ |
| 5 | 10 | $4.21696\times10^{-11}$ |

For example, four modes can hit any seven points. These eight points rule them out below the displayed threshold, but a tuned four-mode system can attain the threshold. One should compare the total measurement and calibration uncertainty against the unrounded bracket. The small sizes also show why an exact algebraic exclusion by itself can be experimentally weak.

## 7 · Can one probe see only one band?

The constructions concern frequencies. Spectral weights provide a different test. In the pencil of section 4 let the probe be the fixed unit vector of the $+1$ channel. At a simple upper root let $Z(t)$ be its squared projection onto the normalized eigenvector. Differentiating the eigenvalue equation and multiplying by the adjoint eigenvector gives

$$
 \lambda_{\max}'(t)=4Z(t)-3.
$$

The largest eigenvalue is convex as a supremum of affine expectations. The product energy has $E(0)=1$ and $E'(0)=0$ by (1). If the top matches at $-a,0,a$ within $\varepsilon$ and is simple at zero, the two secant bounds give

$$
 \left|Z(0)-\tfrac34\right|
 \le \frac{\max(E(-a),E(a))-1+2\varepsilon}{4a}.
$$

Thus improving the frequency match with $a\to0$, $\varepsilon/a\to0$ forces **one quarter of this probe's spectral weight outside the apparent particle at rest**. The eight-mode numerical construction (5) on $1/2\le q\le3/2$ has sampled maximum error about $6.96\times10^{-7}$ and omitted weight about $0.25$. The omitted strength may be far outside a detector's band.

A more general bound needs no knowledge of which channel is measured. Take a fixed unit probe $e$ and any first-order Hermitian pencil $A+tB$ with spectral width of $B$ at most $2b_v$, $b_v>0$. Choose three measured eigenvalues $\omega_j$ at increasing $t_j$, possibly with different branch assignments. Let $Z_j$ be the norm squared of the projection of $e$ onto the selected eigenspace. Put

$$
 D=\left|\frac{\omega_3-\omega_2}{t_3-t_2}
        -\frac{\omega_2-\omega_1}{t_2-t_1}\right|.
$$

Then

$$
 \max_j(1-Z_j)\ \ge\
 \tfrac12\left[1-\frac{1}{\sqrt{1+(D/(2b_v))^2}}\right]. \tag{10}
$$

If the left side $\delta$ is at least $1/2$ the bound is immediate. Otherwise let $v_j$ be the normalized projections. Their pairwise overlap magnitudes are at least $1-2\delta$ by resolving each along and perpendicular to $e$. Subtract the two eigenvalue equations between $v_j$ and $v_2$. Each adjacent secant equals $\langle v_j,Bv_2\rangle/\langle v_j,v_2\rangle$ for $j=1,3$. The component of $Bv_2$ perpendicular to $v_2$ has norm at most $b_v$ by subtracting the centre of its spectral interval. Thus each secant is within $b_v\sqrt{1-(1-2\delta)^2}/(1-2\delta)$ of $\langle v_2,Bv_2\rangle$. Rearrange to obtain (10). For uniform frequency uncertainty $\varepsilon$ subtract $2\varepsilon[(t_3-t_2)^{-1}+(t_2-t_1)^{-1}]$ from the observed $D$, clipping at zero.

These tests assume a fixed probe, calibrated total spectral weight and resolution of a single eigenvalue or its exact degeneracy. An unresolved multiplet or a probe chosen anew for each momentum need not satisfy that interpretation.

## 8 · What the spectrum can still hide

The detuning cost is specific to the two-speed completion. On any bounded interval, take a grid of tangent lines to the product energy. The diagonal matrix of these lines has upper eigenvalue within $M\Delta^2/8$ of the target, where $M$ bounds $E''$ there and $\Delta$ is the grid spacing including endpoints. This follows by Taylor expansion at the nearest tangent point. All slopes and intercepts stay bounded under refinement. Adding a fixed positive rank-one matrix of norm $\delta$ with all entries positive raises the top by at most $\delta$ and makes it simple. Indeed the secular equation has a unique solution above the largest diagonal. Thus $O(\varepsilon^{-1/2})$ modes suffice on this line without growing detunings. This is an upper construction, with no claim of optimality at bounded detuning.

One may also add any number of decoupled invisible modes. A finite, accurate reading of one particle cannot count those. The useful exclusion goes the other way. Under an independently warranted order bound, enough observed frequencies cannot all lie too close to the product branch. Without that order bound even the upper band of a stable unitary system can imitate it on a bounded interval. Nonpolynomial spatial dynamics, continua, finite lattices, poles of an interacting response and general curved momentum charts require their own arguments.

**Reproduction.** Run the [script](finite.py) with Python, mpmath and NumPy. It checks the general and two-speed interpolation estimates, positive quadratures, the detuning threshold, finite error witnesses, rest weights and the exact rational endpoint brackets. The rational bisection tests signs of successive Schur pivots. The other calculations use high precision or ordinary floating point as indicated in the code. The full interval and limiting statements rely on the analytical arguments above. All data are synthetic.
