# An uncalibrated field can reveal two propagation geometries

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md) · [Removing the instruments](Pulse.md) · [Finite windows](Windows.md) · [Stability](Error.md)

An observer pushes on one component of a medium and listens to that component. Neither the strength of the push nor its time course is known. The central question is what survives division by the response with zero spatial weight. The answer below uses the positivity of a distribution on the **surface** of each velocity ellipsoid in three spatial dimensions.

## 1 · The model

On one lab time and three spatial coordinates assume a finite, unknown number of real fields. Let $e$ be the first field coordinate. Use zero initial data and the retarded equations

$$
 (\partial_t+\alpha_i\cdot\nabla)^2\phi_i-G_i:D^2\phi_i
 +\sum_j M_{ij}\phi_j=e_i f ,
 \qquad M=M^T>0,\quad G_i=G_i^T>0.
$$

Only the first field is directly driven and observed. The drift vectors and spatial forms are arbitrary constants. We assume neither a shared centre nor a common propagation form. The candidate has two fields, mixing $`-g_*`$ with $`g_*>0`$, and mass coefficients $`\mu_*,m_*`$. The hidden sign is a coordinate convention. The target of identification is the response to **all** sources on $e$, measured at $e$.

Use the spatial weight $\exp(z\cdot x)$ so differentiation becomes multiplication by $-z$ on compactly supported fields. A causal time transform uses parameter $p>0$ sufficiently large. Let $R(p,z)$ be the scalar transfer of the bare medium. Define

```math
 Q_i(\xi)=(1-\alpha_i\cdot \xi)^2-\xi^T G_i\xi,\qquad
 M=\begin{pmatrix}\mu&-u^T\\-u&B\end{pmatrix},\qquad Q_h=\mathrm{diag}_{i>1}Q_i .
```

Put $\rho=p^{-2},\ \xi=z/p$. The scalar inverse, obtained by eliminating all other variables, is

$$
 R(p,z)=\frac{p^{-2}}{F(\rho,\xi)},\qquad
 F=Q_1+\rho\mu-\rho^2 u^T(Q_h+\rho B)^{-1}u .
$$

These functions are analytic near $\rho=0,\xi=0$ since all $Q_i(0)=1$. Normalize the inverse by setting

$$
 J(\rho,\xi)=\frac{F(\rho,\xi)}{F(\rho,0)}
            =\frac{R(p,0)}{R(p,z)} .
$$

The last equality uses the stated substitution. Write $`Q=Q_{2,*}`$ for the candidate's hidden form. A superscript $[k]$ denotes the homogeneous part of degree $k$ in $\xi$. All coefficient comparisons below use total spatial degree.

**Theorem.** Suppose the coefficients of $J$ and the candidate's $`J_*`$ agree through degree four in $\rho$ and through degree eight in $\xi$, including mixed coefficients up to both bounds. Then the actual first-field law is exactly the proposed two-field law for every retarded drive. In field space the two-dimensional span of $e,Me$ is invariant under the mass matrix and every principal coefficient. Conversely equality of bare responses gives equality of these coefficients.

No upper bound on the number of fields, common velocity interior, lower mass floor or ordered list of speeds is used for this exact algebraic assertion. The assertions about experimental access have separate hypotheses. [Pulse](Pulse.md) explains why the coefficients are observable even with an unknown temporal response and spatial blur. [Windows](Windows.md) supplies a finite-integral design under uniform bounds.

## 2 · What the high temporal frequencies carry

The order zero coefficient is $Q_1$, which fixes $\alpha_1$ by its linear term and $G_1$ by its quadratic term. The coefficient at first order is $\mu(1-Q_1)$, fixing $\mu$. In three dimensions $Q_i^{[2]}$ cannot vanish identically since $G_i$ has rank three and $\alpha_i\alpha_i^T$ has rank at most one.

Let $`W=\|u\|^2`$, $`W_*=g_*^2`$ and $D=Q_h^{-1}$. At order two use the equality $F=JF(\rho,0)$ to obtain

```math
 u^T D u - W Q_1 = W_*(1/Q-Q_1) \tag{1}
```

through degree eight. Thus the spatial terms of degrees three to eight agree in $u^TDu$ and $`W_*/Q`$. The subtraction that removed the time response only costs terms of degree at most two at this order.

## 3 · A positive surface test

Use an auxiliary random vector $\omega$ uniform on the unit sphere in the chosen coordinates. The velocity variable $X_i=\alpha_i+G_i^{1/2}\omega$ is supported on the entire boundary of the individual propagation ellipsoid. The auxiliary sphere is an integration tool. No assertion that radiation is emitted uniformly in these directions is needed.

For a covector $n$, $n\cdot X_i$ is uniform on $[a-b,a+b]$ where $a=n\cdot\alpha_i$ and $b^2=n^TG_i n$. This follows by computing spherical area in the height coordinate along $G_i^{1/2}n$. In particular

```math
 [s^k]\frac1{Q_i(sn)}
 =\sum_{\ell=0}^k(a+b)^\ell(a-b)^{k-\ell}
 =(k+1)\,\mathbb E[(n\cdot X_i)^k] .
```

The identity at $n=0$ follows by continuity. Expanding as a polynomial in $n$ recovers every mixed moment of degree $k$. Let $`X_*`$ correspond to the candidate's hidden field. Equation (1) implies

```math
 \sum_{i>1}u_i^2 \mathbb E\,P(X_i)=W_*\mathbb E\,P(X_*)
```

for every polynomial with degrees between three and eight. Here $u_i$ denotes the entry corresponding to field $i$. Choose

```math
 P(x)=|x|^4\left[(x-\alpha_{2,*})^TG_{2,*}^{-1}(x-\alpha_{2,*})-1\right]^2 . \tag{2}
```

All terms have degrees between four and eight. The right side vanishes. Every term on the left is nonnegative. For each $u_i\ne0$ the actual ellipsoid surface therefore lies on the target surface except possibly at the origin. Continuity removes that exception since no boundary point is isolated.

An ellipsoid surface contained in another of the same dimension equals it. Indeed map the first to a sphere. A quadratic vanishing there has no linear term by comparing opposite points. Testing axes and normalized pairwise sums shows its quadratic part is proportional to the identity. Thus the two normalized ellipsoids have the same centre and form. We conclude $Q_i=Q$ wherever $u_i\ne0$. Taking the fourth degree in any nonzero direction in (1) now gives $`W=W_*>0`$ by strict positivity of the fourth moment.

## 4 · Can more distant fields still change the law?

Let $w=u/\sqrt W$ in the hidden space. We have $Dw=w/Q$. Write $Bw=mw+v$, with $v\perp w$. The order-three coefficient of $F$ is $u^T D B D u=W m/Q^2$. Since all lower coefficients of $F$ now agree, matching the order-three coefficients of $J$ gives

```math
 W(m-m_*)(1/Q^2-Q_1)=0
```

through spatial degree eight. The bracket has a strictly positive fourth coefficient on any nonzero ray. Indeed $1/Q^2$ is the product of two copies of the surface series. Every even coefficient is positive. The odd coefficients of $1/Q$ have the common sign of $a$, or vanish, by the uniform interval formula. Hence $`m=m_*`$.

The next coefficient of $F$ is $-u^T D B D B D u$. The new quadratic expression is

$$
 u^T D B D B D u=\frac W{Q^2}\left(\frac{m^2}Q+\sum_i\frac{v_i^2}{Q_i}\right).
$$

Both cross terms vanish by $Dw=w/Q$ and orthogonality. Comparing the normalized coefficients at order four and multiplying by $Q^2$ gives

```math
 \sum_i v_i^2/Q_i=\|v\|^2 Q^2 Q_1 \tag{3}
```

through degree eight. The right side has degree at most six. Each left coefficient at degree eight along a nonzero ray is strictly positive when its weight is positive. Thus $v=0$.

Now $M$ preserves the span of $e$ and $(0,w)$, with exactly the candidate block. So does every spatial coefficient, since all the fields supporting $w$ have the same drift and form. Symmetry splits off the complement. The input and readout on $e$ stay in the plane for all time. This proves the theorem, including the prediction for future drives that need not resemble the calibration drive.

## 5 · The distinction the proof makes

Additional field directions really can remain invisible. Replace the hidden field by two copies with its drift and spatial matrix. Couple the first field only to their normalized sum, and give their difference any independent positive mass. The response is unchanged. If instead the two hidden shapes differ on the support of the coupling vector, (2) detects it. If their shapes agree but mass mixing carries the hidden combination out of the plane, (3) detects it. No step identifies the total number of inaccessible fields.

The proof uses the specific reciprocal quadratic principal symbol in three spatial dimensions, a single physical port, symmetric positive mixing dynamics and linear superposition. Other choices need a new argument. The spatial coordinates are supplied. A common metric has not been assumed or deduced.
