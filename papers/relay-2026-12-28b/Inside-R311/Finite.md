# What can four finite readings say about the pull?

**Daniel John Murray · The Bounded Observer · R311 · Mathematical inference within a specified response model**

[Study guide](README.md) · [Pair response](Pairs.md) · [Sign conventions](Sign.md) · [Rational calculation](finite.py) · [Output](finite.txt)

An observer can measure a few wavelengths. A field equation asks what happens at arbitrarily long wavelength. A derivative inferred by extending a straight line through the available readings can give even the wrong sign. Under a restriction on the spectral response, four readings per deformation give a sharp interval without fitting the hidden spectrum. Even when either deformation on its own gives no finite upper bound on its slope, their combination can constrain both sides of the candidate gravitational coefficient.

## 1. The model and the test

Write $t=k^2$ for squared spatial wave number. Use the static energy convention of [Sign](Sign.md). On each of the two probes assume, at the measured points and for the value and derivative at zero,

$$
 F(t)=a+bt+\frac{t}{2}\int_{s>0}\frac{d\rho(s)}{s(s+t)},\qquad
 d\rho\ge0,\qquad J=\int d\rho(s)/s^2<\infty .
$$

Here $s$ is invariant mass squared. The constant and the independent local two-derivative coefficient $b$ are arbitrary for each probe. No independent contribution of order $t^2$ or higher at the sampled points is allowed in this first test. This is a stronger premise than a low-momentum expansion. Section 6 shows why it matters.

We seek the **total** slope $G=2F'(0)=2b+J$. An Einstein response about a stationary flat background requires

$$
 G_\sigma=-3B,\qquad G_h=B
$$

for the conformal and transverse shear perturbations respectively. The coefficient $B$ is $1/(4\pi G_{\rm Newton})$ in those units. We test compatibility with these two identities only. A longitudinal pure coordinate change must independently have zero response, as [Pairs](Pairs.md) demonstrates. The actual spectra and field content may have further restrictions.

## 2. Four values and one unresolved average

Take $`0<x<y<z`$. From $F(0),F(x),F(y),F(z)$ form

$$
 d_i=\frac{F(i)-F(0)}{i},\qquad
 C_{ij}=2\frac{d_i-d_j}{j-i}.
$$

The unknown $b$ cancels. Define the positive measure and its moments by

```math
 d\nu=\frac{d\rho}{s(s+x)(s+y)(s+z)},\qquad m_j=\int s^j\,d\nu.
```

Then $C_{xy}=m_1+z m_0$, $C_{xz}=m_1+y m_0$ and $C_{yz}=m_1+x m_0$. In particular

$$
 m_0=(C_{xy}-C_{xz})/(z-y),\qquad m_1=C_{xy}-z m_0.
$$

A negative $m_0$ is impossible. If $m_0=0$, the data must be affine and $G=2d_x$. Otherwise write $r=m_1/m_0$. It must be positive. Subtract the finite secant at $x$ from the desired derivative. Exact cancellation gives

```math
 \boxed{G=2d_x+x\big[m_1+(y+z)m_0+yz\,m_{-1}\big].}
```

The entire uncertainty about the derivative has reduced to the mean of the reciprocal spectral coordinate.

## 3. Sharp bounds and constructive witnesses

Suppose the support lies in $[\ell,u]$ with $`0<\ell<u`$. Then $r$ must belong to the same interval. The full attainable interval is

$$
 \frac{m_0}{r}\ \le\ m_{-1}\ \le\
 m_0\frac{\ell+u-r}{\ell u}.
$$

Indeed $1/s-(2/r-s/r^2)=(s-r)^2/(s r^2)$ and $(\ell+u-s)/(\ell u)-1/s=(s-\ell)(u-s)/(\ell u s)$. Integrate. A single atom at $r$ attains the lower bound. Put fractions $(u-r)/(u-\ell)$ and $(r-\ell)/(u-\ell)$ at the two endpoints for the upper bound. Mixtures of the two preserve the measured moments and attain every intermediate value.

For each witness take $d\rho=s(s+x)(s+y)(s+z)d\nu$, $a=F(0)$ and choose $b=d_x-\frac12\int(s+y)(s+z)d\nu$. The other two readings follow from the differences. These formulas prove sufficiency, including finite positive spectra. They characterize compatible data under the model rather than only supplying one-way inequalities.

If only $`0<s\le u`$ is known and $`0<r<u`$, move the lower endpoint toward zero. The upper limit diverges, and every finite value above the minimum can be attained. If $r=u$ the only possibility is one atom. With no specified upper limit choose any $u>r$ for the construction. The finite examples require no pole at zero.

For the two probes write their intervals for $G$ as $[L_\sigma,U_\sigma]$ and $[L_h,U_h]$. The sharp joint interval for $B$ is

$$
 [L_h,U_h]\ \cap\ [-U_\sigma/3,-L_\sigma/3].
$$

In particular, with both upper ends infinite this reduces to **$[L_h,-L_\sigma/3]$**. Either endpoint can rule out an entire sign, or the interval can be empty. This is exact when the two spectral measures and local slopes can be chosen independently. In the timelike rest-frame decomposition the nonnegative densities are $S$ and $2\mu$. Any such pair defines a positive isotropic quadratic form by setting $\lambda=(S-3\mu)/9$. This is feasibility of a spectral model. A specified local quantum field theory, fixed species or couplings could impose more.

## 4. An exact example in which the visible slope points the wrong way

Take $x=1,y=2,z=3$ in arbitrary units. The data below are **constructed**, with $\nu$ placing half its mass at 1 and half at 3 on each probe. The true doubled slopes in this construction are $-6$ and $2$.

| Squared pitch | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Conformal response | 0 | $-17/2$ | $-22$ | $-75/2$ |
| Shear response | 0 | $-9/2$ | $-14$ | $-51/2$ |

Every observed shear secant points down. Nevertheless **every compatible shear slope at the origin points up** under the stated model.

* With only zero and one, $G\ge 2d_x$ on each probe gives $-9\le B\le 17/3$. This permits both signs.
* With all four readings, both probes give $m_0=1,m_1=2$. Without a known positive lower edge, the respective doubled slopes satisfy $G_\sigma\ge-7,G_h\ge1$. The sharp joint interval is **$1\le B\le7/3$**. The [calculation](finite.py) constructs exact witnesses at 401 values. The proof covers the intervening continuum.
* If independent physics places both spectra in $[1,3]$, the doubled slopes lie in $[-7,-6]$ and $[1,2]$. The only joint coefficient is **$B=2$**. The supplied support restriction has done real work.

The result estimates an aggregate coefficient from responses containing the local terms. It does not compute that coefficient from a list of particles.

## 5. Measurement errors and additional points

For an immediate conservative check use the tangent $1/s\ge 1-s/4$ at $s=2$ in both bounds. This is valid even when the actual mean differs from two. At the displayed knots it yields

$$
 G\ \ge -\frac{17}3 F(0)+\frac{27}2 F(1)-12F(2)+\frac{25}6 F(3).
$$

The coefficients have absolute sum $106/3$. With each reading uncertain by at most $0.01$, the joint outer interval becomes $[97/150,1103/450]$. It still excludes the opposite sign. This calculation accounts for the shared zero reading once. It does not claim optimality of the error allowance.

**An exact interval method when a positive support envelope is supplied.** For three or four distinct positive pitches $t_i$ in addition to zero, let $d\eta=d\rho/(s^2\prod_j(s+t_j))$ and $n_k=\int s^k d\eta$. The raw values obey linear equations

```math
 2F(t_i)=2a+G t_i-t_i^2\int\prod_{j\ne i}(s+t_j)\,d\eta,\qquad F(0)=a.
```

Use the original measurement intervals in place of equalities. Impose the two relations with the same $B$ and minimize or maximize it. There is no need to fit a spectral density point by point. Let

```math
 H=\begin{pmatrix}n_0&n_1\\n_1&n_2\end{pmatrix},\qquad
 K=\begin{pmatrix}n_1&n_2\\n_2&n_3\end{pmatrix}.
```

* For three positive pitches the exact additional constraints are $H\succeq0$ and $(\ell+u)n_1-\ell u n_0-n_2\ge0$. The first bounds variance below by zero. The second bounds it above by the variance of an endpoint distribution with the same mean. For $n_0>0$ the mean lies in the interval and mixing that distribution with the mean atom realizes every allowed variance. If $n_0=0$ these constraints force both other moments to vanish.
* For four positive pitches use $\ell H\preceq K\preceq uH$. Necessity follows by integrating squares of linear polynomials times $s-\ell$ or $u-s$. Conversely the inequalities imply $H\succeq0$. Use its Gram space with vectors $e_0,e_1$, quotienting out zero lengths. The bounds make $K$ a well-defined symmetric form there, represented by a self-adjoint operator $L$ between $\ell I$ and $uI$. The first column gives $Le_0=e_1$. The spectral measure of $L$ at $e_0$ has the four prescribed moments, including $\langle e_1,Le_1\rangle=n_3$. This proof covers a singular Gram matrix.

Recover $\rho$ by multiplication and take $b=(G-J)/2$. Feasibility is therefore exact under the free-affine-term hypothesis. These are small positive-matrix conditions on moments. The [rational examples](finite.txt) implement the four-value formulas and tangent bound, not a noisy semidefinite optimization.

## 6. The experiment that would make this inference invalid

Allow arbitrary further local powers of $t$. Adding

```math
 \Delta F(t)=c\,t\prod_i(1-t/t_i)
```

changes the slope at zero by $c$ and changes none of the finite readings. Its terms beyond the first are $o(t)$. Thus an unspecified higher-order remainder in a Taylor law is enough to defeat this finite-data method. One can make this failure compatible with a common Einstein shift by taking $c_\sigma=-3\Delta B/2$ and $c_h=\Delta B/2$. A microscopic model must restrict the remainder or independently bound it at the chosen wavelengths. A verified bound can be folded into the measurement intervals if the remainder has zero value and derivative at zero.

The [Lean results](Balance.lean) cover the finite weighted reciprocal inequalities and other supporting algebra. The full spectral argument and the experimental assumptions remain separate. No laboratory values or cosmological measurements were used.
