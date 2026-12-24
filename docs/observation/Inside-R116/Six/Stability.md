[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R116/Six/Stability.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How tightly can finite wave data constrain the action?

**R116 · Conditional stability through fourth derivatives**

[Six directions](README.md) · [Exact classification](../Material/README.md) · [Fifth-order kernel](../Material/Kernel.md)

A finite observation at one background cannot determine the response at a different load. Here is a quantitative alternative. Sample six propagation directions on a sufficiently fine set of backgrounds, bound how quickly the material response can vary, and compare the action and its first four derivatives at one initial point with a proposed exact law. The result bounds their disagreement throughout a reachable region.

For fixed conditioning, regularity bounds and path geometry the bound has order

```math
 O\!\left(\delta_0+h+\epsilon^{1/4}\right).
```

Here $\delta_0$ is the initial discrepancy through order four, $h$ the spacing of the background samples in the covering sense below, and $\epsilon$ the worst observed spread of squared centered speeds including error margins. This is an upper bound. The constants can be large, and no optimal rate is claimed.

## 1. Hypotheses and conclusion

Hold the values of $n\ge2$ scalar fields fixed. Work in fixed, scaled coordinates on the $d=4n$ entries of the gradient $X=(v,k_1,k_2,k_3)$, one column for time and three for space. Norms used for error estimates are coordinate norms. Use the Euclidean norm on vectors, the induced operator norm on matrices in propagation estimates, and the full Frobenius norm on derivative arrays, counting all ordered indices. These choices place no speed or metric in the propagation test.

Let $P$ be a compact set traced by piecewise smooth paths of length at most $\ell$ from one initial point $X_0$. Each target lies on such a path. Put $`P_b=\{X\mid \mathrm{dist}(X,P)\le b\}`$ for $b>0$. Make the following assumptions.

1. The real action density $L$ and comparison law $`L_*`$ are $C^6$ on a neighborhood of $P_b$. Their derivatives through order six lie in a fixed compact set. In particular $`\|D^j L\|_F,\|D^j L_*\|_F\le M_j`$ there for $2\le j\le6$. These are independent regularity bounds.
2. The comparison law has a regular factored symbol on this region. For every covector $\xi\in\mathbb R^4$ its field matrix $`Q_*(\xi)_{ab}=\sum_{\mu,\nu}(L_*)_{a\mu,b\nu}\xi_\mu\xi_\nu`$ equals $`P_*(X)(\xi^\top \mathfrak h_*(X)\xi)`$, with both factors nonsingular and symmetric. The subscripts on $`L_*`$ mean differentiation in gradient entries. One may take the free or determinant family on a compact regular branch, including its allowed four-row minors. The law is fixed over the region.
3. At $X_0$, $`\max_{0\le j\le4}\|D^j(L-L_*)\|_F\le\delta_0`$, including the value at order zero. This information is additional to the wave data. In particular waves alone do not fix constants or null terms.
4. A finite subset of $P_b$ is an $h$-net of $P_b$, meaning every point of the tube is within $h$ of some sample. Assume $`0<h\le b/80`$. At each sample the six tests in Section 2 obey a common upper bound $\epsilon$, with the stated conditioning and mode access.

Write $\sigma>0$ for the lower singular bound of the comparison law in Section 4. Define $\chi$ by Sections 2 and 3 and put

```math
 C_J=4\sqrt m\,(M_5+3M_4+3M_3),\qquad
 \Gamma=\max(1,C_J/\sigma),\qquad
 m=\binom{n(n+1)/2}{2}\binom{10}{2}.
```

**Stability theorem.** At every target,

```math
 \boxed{\max_{0\le j\le4}\|D^j(L-L_*)\|_F
 \le e^{\Gamma\ell}\delta_0+
 \frac{e^{\Gamma\ell}-1}{\sigma\Gamma}\,\chi .}
```

The estimate controls derivatives in the gradient variables at these field values. It does not bound derivatives in the field values or lower-order forces that depend on them.

## 2. Six spectra give a bound on the minors at each sample

Use the following blocks of $L''$ at a sample,

$$
 G=L_{vv}>0,\qquad H_e=\sum_i L_{v k_i}e_i,\qquad
 J_e=\sum_{ij}L_{k_i k_j}e_i e_j,\qquad
 A=G^{-1},\quad B_e=-A H_e,\quad C_e=H_e^\top A H_e-J_e.
$$

These are the regular Legendre formulas. For $\xi=(\lambda,e)$ the field pencil is

$$
 Q(\lambda,e)=G\lambda^2+(H_e+H_e^\top)\lambda+J_e
 =(\lambda I-B_e^\top)A^{-1}(\lambda I-B_e)-C_e .
$$

Choose six unit spatial covectors $e_s$ whose outer products span the symmetric three-by-three matrices. For every unit $e$ write $ee^\top=\sum_s l_s(e)e_s e_s^\top$ and use a common bound $\sum_s|l_s(e)|\le\Lambda$. The three coordinate axes and their three normalized pairwise sums allow $\Lambda=5$. Indeed the pair coefficients are $2e_i e_j$ and the axis coefficients $e_i^2-\sum_{j\ne i}e_i e_j$. The inequality follows from $`\sum_{i<j}|e_i e_j|\le1`$.

At each sampled ray require

```math
 \alpha I\le K_e=\begin{pmatrix}C_e&B_e^\top\\ B_e&A\end{pmatrix}\le\beta I,
 \qquad M_e=\begin{pmatrix}B_e&A\\ C_e&B_e^\top\end{pmatrix},\qquad
 \alpha>0,\quad \kappa=\beta/\alpha .
```

For the signed eigenvalues of $M_e$ subtract their mean $u=\mathrm{tr}(M_e)/(2n)$. The maximum minus the minimum of their centered squares is at most $\epsilon$. Include all modes. If the spread of the absolute centered values is at most $\delta$, take $\epsilon=4\beta\delta$ because both eigenvalues and mean have magnitude at most $\beta$. Signed errors at most $\eta$ per eigenvalue require inflating the observed absolute centered spread by $4\eta$. Conditioning bounds must cover the true matrices.

Put $Y=B_e-u I$, $g=\mathrm{tr}(Y^2+A C_e)/n$, $D_e=Y^2+A C_e-gI$, $T_e=Y A+A Y^\top$. The functions $u,g$ are respectively linear and quadratic in $e$. The top row of $(M_e-uI)^2-gI$ consists of $D_e,T_e$. At each sampled direction its norm is bounded by $`\sqrt\kappa\,\epsilon`$ since $g$ is the mean centered square and conjugation by $K_e^{1/2}$ makes $M_e$ symmetric. Quadratic interpolation applies to $D_e$. Linear interpolation applies to $T_e$ and $B_e$ since $e=\sum_s l_s(e)(e_s^\top e)e_s$ on the unit sphere. With $`\rho=\Lambda\sqrt\kappa\,\epsilon`$, homogeneity gives

```math
 \|D_e\|\le\rho |e|^2,\qquad
 \|T_e\|\le\rho |e|,\qquad
 \|B_e\|\le\Lambda\beta |e|.
```

The pencil obeys the exact identity

$$
 A Q(\lambda,e)=\big[(\lambda-u)^2-g\big]I-D_e-T_e A^{-1}(\lambda I-B_e).
$$

Thus for every unit spacetime covector the difference between $Q$ and $G[(\lambda-u)^2-g]$ has operator norm at most

$$
 r=\frac{\rho}{\alpha}\left(1+\frac{1}{2\alpha}+\Lambda\kappa\right),
$$

using $`|\lambda|\,|e|\le1/2`$. This step requires only conditioning on the six rays. No propagation assertion off those rays has been assumed.

For an arbitrary symmetric Hessian $H$ flatten the coefficients of its field pencil into the rectangular array

```math
 Z(H)_{(a,b),(\mu,\nu)}=\tfrac12(H_{a\mu,b\nu}+H_{a\nu,b\mu}),
 \qquad a\le b,\quad \mu\le\nu.
```

Let $\phi(H)$ be the vector of all $m$ two-by-two minors of $Z(H)$, and $R(X)=\phi(L''(X))$. For each field pair the pencil discrepancy is a real symmetric quadratic form in four variables bounded in magnitude by $r$ on the unit sphere. Each coefficient matrix entry therefore differs by at most $r$ from that of the factored pencil. The factored array has rank one, and each entry of the actual array is bounded by $M_2$. Comparing the two products of each minor gives the finite sample bound

```math
 \|R(X_s)\|\le E_s=\sqrt m\,(4 M_2 r+2r^2).
```

## 3. From scattered samples to third derivatives of the residual

Product differentiation of the two terms of each minor gives, for arbitrary unit directions on the tube,

```math
 \|D^4 R[a_1,a_2,a_3,a_4]\|
 \le L_4=\sqrt m\,(4 M_2 M_6+16 M_3 M_5+12 M_4^2).
```

The next estimate uses nearby observations together. Replacing each sample by a constant on its nearest cell would lose precision after three differentiations.

Fix $X\in P$ and $80h\le t\le b$. Let $p$ be the cubic Taylor polynomial of $R$ at $X$ and let $U$ be its maximum norm on the closed ball of radius $t$ there. The Taylor remainder on that ball is at most $L_4t^4/24$.

For any two points $z,y$ in the ball, the cubic $f(s)=p(z+s(y-z))$ satisfies

$$
 f'(0)=\big[-11 f(0)+18 f(1/3)-9 f(2/3)+2 f(1)\big]/2 .
$$

Consequently $`\|Dp(z)[y-z]\|\le20U`$. Subtract the estimates for $y=X+t a$ and $y=X-t a$ using the triangle inequality, with $|a|=1$. This gives $`\|Dp(z)[a]\|\le20U/t`$. Every point of the ball is within $2h$ of a sample **inside** it. To see this, shrink its displacement from $X$ by the factor $1-h/t$ and choose a sample within $h$ of the resulting point. The segment stays in the ball. Hence

$$
 U\le E_s+L_4t^4/24+(40h/t)U
 \quad\Longrightarrow\quad U\le2(E_s+L_4t^4/24).
$$

Take three centered differences of $p$ at $X$ along arbitrary unit directions, each using offsets $\pm t/3$ and divisor $2t/3$. The result is exactly the third directional derivative because $p$ is cubic. All eight evaluation points lie in the ball. Its norm is at most $27U/t^3$. Since $D^3R(X)=D^3p(X)$ and there are $d^3$ ordered direction triples in a coordinate basis,

```math
 \boxed{\|D^3 R(X)\|_F\le
 \chi=54 d^{3/2}\left(\frac{E_s}{t^3}+\frac{L_4 t}{24}\right).}
```

For $L_4>0$ take $t=(72E_s/L_4)^{1/4}$ clipped to $[80h,b]$. For $L_4=0$ take $t=b$. For fixed $b$ and regularity bounds the resulting estimate is $O(h+\epsilon^{1/4})$ as $h,\epsilon$ tend to zero. The tube matters because the target paths themselves need not explore the surrounding gradient directions.

## 4. Recovering the fifth derivative stably

Put $H=D^2 L$, $U=D^3 L$, $V=D^4 L$, $W=D^5 L$ at a path point. Define the linear map $\mathcal A(H)$ on symmetric fifth tensors and the bilinear map $\mathcal B$ by contraction in the indicated slots,

```math
 \begin{aligned}
 [\mathcal A(H)W]_{ijk}&=D\phi(H)[W_{ijk}],\\
 [\mathcal B(U,V)]_{ijk}&=D^2\phi[U_i,V_{jk}]+
 D^2\phi[U_j,V_{ik}]+D^2\phi[U_k,V_{ij}].
 \end{aligned}
```

Here $i,j,k$ are gradient coordinates and each argument inside the derivatives of $\phi$ is a Hessian-sized array. The second derivative of $\phi$ is constant. The chain rule gives

$$
 D^3R=\mathcal A(H)W+\mathcal B(U,V).
$$

**Why the exact comparison has a left inverse.** At a regular factored pencil the common kernel of the differentials of the minors is the tangent space to rank one. With a nonzero pivot, differentiate the identities expressing every entry from its pivot row and column. This gives precisely the sums of one varied row factor and one varied column factor. By invertible changes in field and spacetime coordinates over the complex numbers the two symmetric nonsingular factors become identities.

Here are the details that rule out a fifth-order kernel. If $`\mathcal A(H_*)W=0`$, form the homogeneous quintic $p(Y)=W[Y,Y,Y,Y,Y]/5!$ in the transformed coordinates, with four columns $Y_i$ and $n$ field entries per column. Tangency of every triple contraction gives

$$
 (\partial_{ia}\partial_{jb}+\partial_{ib}\partial_{ja})p/2
 =\delta_{ij}U_{ab}(Y)+\delta_{ab}V_{ij}(Y)
$$

for symmetric cubic arrays $U,V$ in this paragraph. For distinct columns $i,j,k$, put $T_{abc}=\partial_{ia}\partial_{jb}\partial_{kc}p$. Given $a\ne b$, $T_{aab}=\partial_{kb}V_{ij}$. Swapping different field entries in any two slots changes the sign by the displayed identity. Thus $T_{aba}=T_{baa}=-T_{aab}$ yet $T_{aba}=-T_{baa}$. This proves $V_{ij}$ depends only on columns $i,j$ whenever $i\ne j$.

Rotate columns $i,k$ to their normalized sum and difference. The tangent equation keeps its form. The sum $V_{ij}+V_{kj}$ depends on $Y_i,Y_k$ only through $Y_i+Y_k$, while its mixed derivative in those original columns vanishes. Hence its Hessian in the sum vanishes. It follows that $V_{ij}$ is affine separately in each of its two columns and therefore zero by cubic homogeneity. This holds in every rotated column basis, so $V$ is scalar and can be absorbed into $U$. Now $\partial_{ia}\partial_{ib}\partial_{jc}p$ for $i\ne j$ is symmetric in $a,b$ and antisymmetric in $b,c$. The two orders of three adjacent transpositions implementing the same swap give opposite signs, forcing zero. Thus $U$ is constant and by homogeneity zero. Every fifth derivative has a repeated column among the four, so the vanishing diagonal Hessian blocks give $W=0$.

This proves injectivity for the exact candidate. Use the full symmetric tensor domain with its Frobenius norm. By continuity on the compact paths,

```math
 \sigma=\min_{X\in P} s_{\min}\big(\mathcal A(H_*(X))\big)>0.
```

Any certified smaller positive lower bound suffices. No minimum singular value is assumed for the unknown law. The constants in the estimate can be bounded by finite work on the candidate. Indeed each minor has two products, so

```math
 \begin{aligned}
 \|\mathcal A(H)-\mathcal A(H')\|_{\rm op}&\le4\sqrt m\,\|H-H'\|_F,\\
 \|\mathcal B(U,V)\|_F&\le12\sqrt m\,\|U\|_F\|V\|_F .
 \end{aligned}
```

For the first inequality each ordered triple contributes at most $`4\sqrt m\,\|H-H'\|_F\|W_{ijk}\|_F`$ before summing squares. For the second, sum the squares of products $`\|U_i\|_F\|V_{jk}\|_F`$ and use the triangle inequality for the three assignments. A candidate net of radius $`h_*\le b`$ on $P$ therefore gives a lower bound by taking the least sampled singular value minus $`4\sqrt m M_3 h_*`$. Use orthonormal coordinates on the symmetric tensor domain and allow for numerical error. Refine the candidate net if this bound is nonpositive.

## 5. Propagating the discrepancy

Use stars for the corresponding derivatives of $`L_*`$. Its residual vanishes identically. Subtraction gives

```math
 \mathcal A(H_*)(W-W_*)=
 D^3R-[\mathcal A(H)-\mathcal A(H_*)]W
 -\mathcal B(U-U_*,V)-\mathcal B(U_*,V-V_*).
```

Using the least-squares left inverse of the **comparison** map costs at most $1/\sigma$. With $`\Delta=\max_{0\le j\le4}\|D^j(L-L_*)\|_F`$ at the current point, the preceding inequalities give

```math
 \|W-W_*\|_F\le (\chi+C_J\Delta)/\sigma .
```

Along an arclength path the derivative of each lower-order difference is the next derivative difference contracted with a unit tangent. The norm of this contraction is bounded by the Frobenius norm of the full array. Thus $\Delta$ is absolutely continuous with $\Delta'\le\Gamma\Delta+\chi/\sigma$ almost everywhere. Integration against $e^{-\Gamma s}$ gives the stated theorem. This argument avoids having to identify a nonsingular square subsystem of the unknown fifth-order equations at every sample.

## 6. What could still be hidden?

The regularity assumption does real work. Start from $`L_*=(|v|^2-\sum_i|k_i|^2)/2`$ and add $N^{-4}f(Nv_1)$, where $f$ is a nonzero smooth bump supported in $(1,2)$. All initial derivatives at zero agree. The squared speeds are $1$ except for the first mode, which has squared speed $(1+N^{-2}f''(Nv_1))^{-1}$. Uniform splitting tends to zero on every direction, yet the supremum of the fourth derivative discrepancy stays at $`\|f^{(4)}\|_\infty`$ on a fixed region containing the bump. The sixth derivative bound diverges. Small splitting alone does not control fourth derivatives.

Even with bounded sixth derivatives a fixed finite sample can miss a smooth perturbation supported in an unsampled ball away from the initial point. Multiplying a fixed rescaled bump of radius $r$ by $r^6$ keeps the sixth derivative bounded as $r$ shrinks. The fourth derivative can still change by order $r^2$. The theorem supplies a tolerance with explicit costs. It cannot turn finitely many readings into exact physical uniqueness.
