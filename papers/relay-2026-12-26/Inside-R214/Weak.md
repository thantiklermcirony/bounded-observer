# Recovering a hidden wave operator without differentiating the record

**Daniel John Murray · The Bounded Observer · R214 · Analytical draft**

[Guide](README.md) · [Both operators unknown](Kernel.md) · [Calculation](weak.py) · [Results](weak.txt)

One field is measured. Its own propagation law has already been calibrated. Can a finite, noisy record of this field reveal how the other field propagates, including its tilt, and the strength of their interaction?

**Yes, conditionally.** Ten independent integrated equations suffice. For fixed windows, positive margins, controlled smoothness and a well-conditioned matrix, the parameter error is bounded by a constant times the uniform error in the visible field. A first smoothing step gives a square-root error bound. A second use of the same record removes the leading error. Noise need not be random or independent between uses.

For the particular plane preparations in §5 even the first operator can remain unknown. The price of these conclusions includes a model, amplitude and coordinate calibration, sufficient variation and regularity information beyond the samples. The missing field's overall sign is invisible.

## 1 · What the instrument has to recover

Use the conventions of [the two-operator problem](Kernel.md). In fixed lab coordinates take constant real symmetric contravariant matrices $A,B$ with $A^{00}=B^{00}=1$, $A^{0i}=\alpha_i$, $B^{0i}=\beta_i$ and negative definite spatial blocks. Assume

$$
A:D^2u=-\lambda uv^2,\qquad B:D^2v=-\lambda u^2v,\qquad \lambda>0 .
$$

Here $A$ is known and the data are values of $u$. Full contraction counts each mixed entry twice. Work in connected open windows strictly inside the bounded observation region. Allow different signs in different windows. Flip $u$ and its readings together if needed so that $u>0$ locally. Put

$$
z=-A:D^2u=\lambda uv^2,\qquad H_m(u,z)=u^{m-1/2}\sqrt z,\quad m=0,2 .
$$

Assume $u,z$ take values in a known compact rectangle inside the positive quadrant and have bounded first and second derivatives on the windows including the smoothing margins below. Thus $v$ has one sign per window. The hidden quantities are $`H_0=\sqrt\lambda\,|v|`$ and $H_2=u^2 H_0$. Consequently $B:D^2 H_0+\lambda H_2=0$. For a real compactly supported $C^4$ test $\psi$, write $I_m(\theta)=\int\theta H_m$. Two integrations by parts give

```math
\sum_{i=1}^3 2\beta_i I_0(\psi_{0i})
+\sum_{i=1}^3 B^{ii} I_0(\psi_{ii})
+\sum_{1\le i<j\le3}2 B^{ij} I_0(\psi_{ij})
+\lambda I_2(\psi)=-I_0(\psi_{00}). \tag{1}
```

Subscripts on $\psi$ denote known partial derivatives. This is one row for ten unknowns. It extends the weighted partner-square reading of R213. Integration against known tests is an established way to identify differential equations from noisy data. See [Messenger and Bortz](https://arxiv.org/abs/2007.02848). The issue here is how to take a nonlinear square root of an unobserved curvature without losing the error rate.

## 2 · One correction to a smoothed estimate

Let $y$ be the recorded or reconstructed field with $`\|y-u\|_\infty\le\epsilon`$. Fix a nonnegative even compact $C^4$ kernel $\phi$ of integral one supported in the unit coordinate box. Scale it to $\phi_h(x)=h^{-4}\phi(x/h)$. All translations used in convolution stay in the window. Compute two preliminary estimates

```math
U=\phi_h*y,\qquad Z=-(A:D^2\phi_h)*y .
```

These and their first two derivatives use only weighted field values. They estimate $u,z$ since $`-(A:D^2\phi_h)*u=\phi_h*z`$. Let $H,H_u,H_z$ now mean $H_m$ and its two partial derivatives evaluated at $(U,Z)$. Use

```math
\boxed{\displaystyle
\widehat I_m(\theta)=
\int \theta\,[H+H_u(y-U)-H_z Z]
-\int y\,A:D^2(\theta H_z) .} \tag{2}
```

All spatial and temporal differentiations act on known weights or their convolutions. In particular the final term includes the derivatives of $H_z(U,Z)$ through both smoothed estimates.

To prove (2), expand the true $H_m(u,z)$ to first order about $(U,Z)$. Integrate $\theta H_z z$ twice by parts using $z=-A:D^2u$. Replacing the two remaining unsmoothed factors of $u$ by $y$ costs at most

```math
\epsilon\left(\|\theta H_u\|_1+\|A:D^2(\theta H_z)\|_1\right).
```

The weights can depend on the same noise. The identity and bound hold for each fixed record. The remaining Taylor error is quadratic in the preliminary errors.

## 3 · Explicit error and resolution

Write $U_j,Z_j$ for **prior upper bounds** on the largest absolute coordinate derivatives of order $j$ of the true $u,z$ for $j=1,2$. Let

```math
\begin{aligned}
a&=\sum_{\mu,\nu}|A^{\mu\nu}|,\qquad
\mu_2=\int |x|_1^2\phi(x)\,dx,\\
C_j&=\max_{|\gamma|=j}\|\partial^\gamma\phi\|_1,\qquad
e_u=\epsilon+\tfrac12 h^2\mu_2 U_2,\qquad
e_z=\epsilon a C_2 h^{-2}+\tfrac12 h^2\mu_2 Z_2 .
\end{aligned}
```

The last two numbers bound $|U-u|,|Z-z|$ by evenness and Taylor's theorem. Derivatives of the preliminary estimates are bounded for $j=1,2$ by

$$
P_j=U_j+\epsilon C_j h^{-j},\qquad
Q_j=Z_j+\epsilon a C_{j+2}h^{-j-2}.
$$

Use a rectangle covering both the true and the preliminary ranges and still strictly positive. Check this from errors and priors or the observed ranges with errors. If positivity cannot be certified, do not apply this estimate. Let $D_{ij}$ bound $|\partial_u^i\partial_z^jH_m|$ on that rectangle. For powers $r=m-1/2$, $s=1/2$, these constants are the absolute falling factorials of $r,s$ times the maxima of $u^{r-i}z^{s-j}$ at the corners. Put

```math
\begin{aligned}
G_1&=D_{11}P_1+D_{02}Q_1,\\
G_2&=D_{21}P_1^2+2D_{12}P_1 Q_1+D_{03}Q_1^2+D_{11}P_2+D_{02}Q_2,\\
t_j&=\max_{|\gamma|=j}\|\partial^\gamma\theta\|_1 .
\end{aligned}
```

The chain rule bounds the first two derivatives of $H_z$ by $G_1,G_2$. The error in an entry before any factor of two in (1) is at most

```math
\begin{aligned}
\eta_m(\theta)={}&\tfrac12 t_0(D_{20}e_u^2+2D_{11}e_ue_z+D_{02}e_z^2)\\
&+\epsilon\,[t_0 D_{10}+a(t_2D_{01}+2t_1G_1+t_0G_2)] . \tag{3}
\end{aligned}
```

In fixed dimensionless lab units take $h=c\epsilon^{1/4}$ for fixed $c>0$. Then $e_u,e_z=O(\sqrt\epsilon)$ and $P_j,Q_j$ stay bounded. Thus (3) is $O(\epsilon)$ for each fixed outer weight. Shrinking the outer windows as well can increase $t_2$, which involves up to four derivatives of $\psi$. There is no uniform constant at a node, at an arbitrarily narrow window or at a rank failure.

**Finite data.** A nearest-sample reconstruction with sample error $\xi$ and maximum coordinate $\ell^1$ distance $\rho$ costs $\epsilon=\xi+\rho U_1$. On a rectangular mesh use a tensor product of polynomial box kernels such as those in §6. All inner convolutions of the piecewise constant record can be integrated cell by cell by polynomial antiderivatives. For outer integration, subdivide inside the sample cells and any polynomial pieces. On a subcell $C$ of $\ell^1$ diameter $d_C$ add

$$
|C|d_C\max_\mu\sup_C |\partial_\mu W|
$$

for a one-point rule with integrand $W$ from (2). This follows by integrating the difference from the chosen point. The derivative here holds the cell value of $y$ fixed. The bound is computable from the polynomial pieces and positive ranges of $U,Z$ by the product rule, using piecewise fifth kernel derivatives if needed. Add all integration and arithmetic allowances to the entry budgets. This can require many samples. Ten integrated equations do not mean ten measured amplitudes.

## 4 · Inversion and two ways to reject a fit

Stack ten rows of (1) as $Mc=b$ in the displayed order. Use maximum absolute vector norm and maximum absolute row sum for matrices. From (3) and numerical allowances form bounds $r_M,r_b$ on $`\|\widehat M-M\|_\infty,\|\widehat b-b\|_\infty`$ by adding absolute errors within each row. Let $`K=\|\widehat M^{-1}\|_\infty`$. If $Kr_M<1$, the exact matrix is invertible and the calculated solution $\widehat c$ obeys

```math
\|c-\widehat c\|_\infty\le
R_c=\frac{K(r_b+r_M\|\widehat c\|_\infty)}{1-Kr_M}. \tag{4}
```

Multiply the difference equation by $\widehat M^{-1}$ and move the term $`Kr_M\|c-\widehat c\|_\infty`$ to the left. A numerical solve residual can be added to $r_b$. Without the rank margin the method can return an inconclusive result. Spatially uniform histories, for example, do not resolve spatial coefficients.

* **Before fitting**, for any nonnegative test $w$ in a positive-$`u`$ window one must have $`-\int y\,A:D^2w\ge-\epsilon\|A:D^2w\|_1`$ up to integration errors. Violating this contradicts $z\ge0$ even if $v$ has zeros.
* **After fitting**, reserve a row $`\widehat m_*,\widehat b_*`$ with row and right-hand-side errors $`r_*,s_*`$. Any consistent fit must obey

```math
|\widehat m_*\widehat c-\widehat b_*|
\le s_*+r_*\|\widehat c\|_\infty+
(\|\widehat m_*\|_1+r_*)R_c . \tag{5}
```

A larger residual rules out the assumptions together, including the calibration and error budgets. It need not identify the failed assumption. The box (4) must also permit $\lambda>0$ and a negative definite spatial block. Passing finitely many tests does not verify the law on all solutions.

## 5 · Ten independent weights occur in actual solutions

Choose $p=(1,k)$ close enough to the time covector that $a_p=A(p,p)>0$ and $b_p=B(p,p)>0$. With $s=p(x)$ take

```math
u=U_*(s),\qquad v=V_*(s),\qquad
a_p U_*''=-\lambda U_* V_*^2,\quad b_p V_*''=-\lambda U_*^2 V_* .
```

Positive initial values and finite slopes give a local positive solution by ordinary differential equation existence. Put $`r=\sqrt{\lambda}V_*`$. For any nonnegative compact weight of positive integral inside it,

$$
I_0(\psi_{\mu\nu})=p_\mu p_\nu J,\qquad
J=\int\psi r''<0,\qquad
I_2(\psi)=-b_p J/\lambda .
$$

After dividing by $J$, the nine matrix columns are $2k_i,k_i^2,2k_i k_j$ for $`i<j`$ in the last group. The last column is $-b_p/\lambda$, with nonzero constant coefficient $-1/\lambda$. Use

```math
k=0,\qquad k=\pm l e_i,\qquad k=l(e_i+e_j)\quad (i<j)
```

with $l>0$ sufficiently small. A quadratic polynomial vanishing at these ten labels has zero constant, linear, diagonal and then mixed coefficients in turn. Hence the matrix is invertible. The construction also works when $A=B$.

**An uncalibrated first operator in this special case.** Suppose the visible wave really is a function of the known phase alone, with $a_p>0$ and the stated positive margins. The first equation forces $|v|$ to depend only on that phase. Then

```math
\sqrt{-U_*''/U_*}=\sqrt{\lambda/a_p}\,|V_*| .
```

Replacing $a_p$ by one in the phase calculation simply divides the **whole** row of (1), including the right-hand side, by $\sqrt{a_p}$. Even (2) scales exactly this way with noisy input. $Z$ is proportional to $a_p$, $H,H_u$ are proportional to $\sqrt{a_p}$ and $H_z$ to its reciprocal. Thus one can determine $B,\lambda$ without learning $A$ from these records. For error bounds with unit factor use priors for $`-U_*''`$ instead of $`-a_p U_*''`$. A general spacetime dependence does not enjoy this cancellation.

These patches can belong to **one** compact-data experiment. Prescribe the indicated field values and time derivatives on disjoint spatial balls on the same lab slice, with smooth cutoffs outside. For sufficiently short times the smaller domains see only their own profiles by finite propagation. For these constant Lorentz principal parts the free evolution has a bounded finite-time estimate in $H^s\times H^{s-1}$, $s\ge4$, by Fourier transformation and a linear change of variables. The cubic forces are locally Lipschitz into $H^{s-1}$ by Sobolev multiplication. Short-time iteration gives the common solution and preserves domains of dependence using a speed bound covering both cones. This is an existence argument. The rank certificate in (4) can instead be evaluated on arbitrary measured patches with calibrated $A$.

## 6 · A reproducible finite calculation

[The script](weak.py) uses only the Python standard library. Run `python3 -B weak.py` with Python 3.12. The exact coefficients are

```math
A=\frac1{100}
\begin{pmatrix}100&3&-4&2\\3&-90&8&-6\\-4&8&-80&4\\2&-6&4&-90\end{pmatrix},
\quad
B=\frac1{100}
\begin{pmatrix}100&8&-6&4\\8&-80&6&-10\\-6&6&-70&9\\4&-10&9&-90\end{pmatrix},
\quad\lambda=1/2 .
```

Take $l=0.4$ and reserve $k=(-0.20,0.24,0.12)$. Repeat the reserved label with $\lambda=0.625$ to create a deliberately incompatible record. For this benchmark the forward solution is

```math
u(s)=f(\kappa s),\qquad v(s)=\sqrt{a_p/b_p}\,f(\kappa s),
\quad \kappa^2=\lambda/b_p,\qquad f''=-f^3,\quad f(0)=1,\quad f'(0)=0.
```

The inverse receives phase labels, $A$ and visible samples only. For the one-dimensional reduction use compact product weights in $(s,\mathbf x)$ with a transverse factor of integral one. Transverse derivatives integrate to zero, leaving $\psi(s)$ and $p_\mu p_\nu\psi''(s)$ in (1). The convolution in §2 can likewise use $s$ alone and the known coefficient $a_p$ in place of $A$. A second fit replaces every $a_p$ by one. The numerical change is less than $10^{-30}$.

Use $T=0.25$, $h=0.01$, $S=T+h$ and

```math
\chi(t)=\tfrac{693}{512}(1-t^2)_+^5,\qquad
\psi(s)=\chi(s/T)/T,\qquad \phi_h(s)=\chi(s/h)/h .
```

Here $\mu_2=1/13$ and $C_0,\ldots,C_4\le(1,4,14,70,410)$ componentwise by polynomial integration and $`\|g\|_1^2\le2\int_{-1}^1 g^2`$ on this support. The test derivatives therefore obey $t_j\le C_{j+2-m}/T^{j+2-m}$. Across the selected settings $0.7\le a_p\le1$ and $0.5\le\kappa^2\le0.8$. On the real interval $|s|\le S$ one has $1-(\kappa s)^2/2\le f(\kappa s)\le1$ by integrating the equation up to a possible first zero, which the lower bound excludes. Thus $u\in[0.95,1.05]$, $z=a_p\kappa^2 u^3\in[0.3,1]$ and one can take $(U_1,U_2,Z_1,Z_2)=(0.25,1,0.75,4)$. The rectangle $[0.9,1.1]\times[0.25,1.1]$ covers both preliminary and true values.

**Input reconstruction.** Sample at $n=36$ points $S\cos((j+1/2)\pi/n)$ for $`0\le j<n`$ with a deterministic perturbation of magnitude at most $10^{-12}$. Reconstruct the degree-35 interpolating polynomial by the discrete cosine formula. Its operator norm in uniform error is at most $2n-1$, since cosine orthogonality gives one coefficient of size at most the sample maximum and the others at most twice that. All Taylor coefficients of $f$ have modulus at most one. Indeed the coefficient of degree $j$ of the cube has at most $(j+1)(j+2)/2$ terms and the recursion divides by $(j+1)(j+2)$. The series converges inside the unit disk and solves the initial problem. With $|\kappa s|\le0.3$, interpolation of the tail and the sample errors costs at most

```math
(2n-1)10^{-12}+2n\,0.3^n/(1-0.3)<10^{-10}.
```

Use $\epsilon=10^{-10}$. The forward simulation truncates after degree 44. The bound still follows by comparing the simulated samples and the true field separately to the degree-35 Taylor polynomial.

**Quadrature.** Inner integrands have degree at most 45, so order 24 Gauss–Legendre integration is exact in real arithmetic. The outer integrand includes square roots. Section 7 gives a $7\times10^{-15}$ allowance at order 192. The replay also compares order 64. Decimal operations use 45 digits. The recorded numerical matrix inverse, nodes and final numbers have no formal roundoff certificate.

| Quantity | [Recorded result](weak.txt) |
|---|---:|
| Largest coefficient error | $2.87\times10^{-7}$ |
| Conditional radius from (4) | $0.00134$ |
| Unchanged reserved row, residual vs allowance | $9.38\times10^{-9}$ vs $0.00176$ |
| Changed coupling, residual vs allowance | $0.0988$ vs $0.00218$ |

The altered record fails the single-law check with the stated margin. The small error on the unchanged records benefits from the special profiles. The analytical bound allows substantially worse errors than those observed.

## 7 · Outer quadrature allowance

Let $x=s/T$ range in the filled ellipse parametrized on its boundary by $x=(w+w^{-1})/2$, $|w|=\rho=1.3$. Each $(Tx+ht)/S$ for real $|t|\le1$ stays in this ellipse by convexity. There $|\kappa(Tx+ht)|<1/4$. The degree-$`j`$ Chebyshev polynomial has modulus at most $\rho^j$ by its formula $(w^j+w^{-j})/2$. Comparing again to the degree-35 Taylor polynomial bounds the complex interpolation error by

$$
2\big(10^{-12}+0.3^{36}/0.7\big)\sum_{j=0}^{35}\rho^j
+(1/4)^{36}/(1-1/4)<10^{-7}.
$$

Evenness of $f$ gives $|u-1|\le1/15$. Thus $|U-1|<0.07$ and, with $c=a_p\kappa^2\in[0.35,0.8]$,

$$
|Z-c|\le c[(16/15)^3-1]+14h^{-2}10^{-7}.
$$

The second estimate uses the exact smoothed $z=c u^3$ plus the kernel error. Both preliminary values stay in the right half-plane, with $|Z|>0.25$. Consequently (2) has an analytic integrand on and inside the ellipse. To check a loose upper bound, $|y|\le1.1$ gives $|U'|\le440$, $|U''|\le154000$, $|Z'|\le7.7\times10^7$, $|Z''|\le4.51\times10^{10}$ by the kernel norms. These imply $|H_z|\le4$, $|(H_z)'|<10^9$, $|(H_z)''|<10^{18}$ by differentiating $H_z=U^{m-1/2}Z^{-1/2}/2$. For $0\le j\le4$, $|T\psi^{(j)}(Tx)|<3\times10^8$ by continuing the interior polynomial and using $|x|<1.04$. Thus $10^{28}$ bounds the modulus of the whole integrand including the change of variable.

For a function bounded by $M$ on this ellipse the Chebyshev coefficients after the constant have modulus at most $2M\rho^{-j}$ by the Laurent coefficient estimate on the $w$ circle. Truncate at degree 383. The integral and the order-192 rule agree on the truncation and each has norm two by the [positive Gauss weights and polynomial exactness](https://dlmf.nist.gov/3.5#v). Their difference on the tail is bounded by $8M\rho^{-383}/(\rho-1)<7\times10^{-15}$ at the stated $M$. This allowance concerns quadrature of the interpolated signal. It is separate from the cost of reconstructing that signal from measurements.
