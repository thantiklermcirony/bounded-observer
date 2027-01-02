# A finite guarantee with the square root left intact

**R596 · A bound on the actual nonlinear propagation in the reduced model**

[Reproduce the bounds](nonlinear.py) · [Transcript](nonlinear.txt) · [Classical reference](../Draft-R595/Material.md) · [Spectral design](../Draft-R595/Spectrum.md) · [Operator setting](Limit.md)

## 1. Result

Use the specified 14 canonical pairs, the positive expanding square root, coherent-state quantization, an isotropic initial geometry and gas packet, and the **nominal** symmetric 31-level R595 register at each of $N$ sites. Test one site with the fixed polar measurement built from the six midpoint actions. The optional operation is a single common unitary on the register ensemble,

```math
 \exp[-i\,51034\,(\textstyle\sum_i x_i)^2/N],
 \qquad x_i=A_i-1/16 .
```

It requires collective control of the sites. It has no input specifying the gas bias.

For **every one of the six preparations** and $N\ge10^4$ the failure probabilities obey
$$
 \sqrt{P_{\rm bare}}\le70.6/\sqrt N+3\cdot10^{-12},
 \qquad
 \sqrt{P_{\rm echo}}\le9.6/\sqrt N+3\cdot10^{-12}.
$$
For $10^5\le N\le 10^{20}$ the uncorrected failure is **above** $2500/N$ and the corrected failure **below** $100/N$. Thus the operation reduces error by a factor exceeding 25 in this range. At 100,000 sites it converts a guaranteed error above 2.5% into a guaranteed error below 0.1%. The proof uses a common classical trajectory per preparation **only to bound the error**. Neither that trajectory nor its response coefficients enter the nonlinear Hamiltonian as an externally prescribed drive.

These are conservative mathematical guarantees for one initial packet, one ordering and one measurement. They concern the state of one selected site, with all others and the continuous modes traced out. They give no independent-site success claim, optimal measurement claim, microscopic mechanism for implementing the operation, or physical test of the ordering.

## 2. Exact and auxiliary dynamics

Use $v=\log V$ from zero to $\log(8/3)$ and $h=1/(N\Omega)$, $\Omega=320000000$. Use $X$ for canonical positions and momenta before any change of scale. With $a=1/16+\delta$ and $\delta=N^{-1}\sum_i x_i$, set
$$
 F=H^2=\tfrac23|\pi|^2+12(e^{2q_1}-e^{2q_2})^2+
 4V\left(m+af+b e^{-q_3}+\tfrac13\sum_{j=1}^{12} E_j\right).
$$
Here $q_i$ is $v/3$ plus the traceless shape in the orthonormal chart of [the central calculation](tangent.py). Each $E_j$ is the Euclidean norm of

```math
 (1,e^{-q_1}(\cos(2z)+\sin(2z)), e^{-q_2}(\cos(2z)-\sin(2z)), e^{-q_3}p_3),
 \qquad z=\sqrt3\,Q_j,\quad p_3=\sqrt3\,P_j .
```

The Schrödinger generator is $\mathcal Q_h(H)/h$, where $`\mathcal Q_h(r)=T_h^* r T_h`$ denotes coherent-state (anti-Wick) quantization **before** any scaling. See [the domain argument](Limit.md). In particular for a Gaussian $\psi$ and symbol $r$ of at most exponential growth the isometric coherent-state transform gives

```math
 \|\mathcal Q_h(r)\psi\|^2\le \int |r(X)|^2\,d\mu_\psi(X)
```

with $\mu_\psi$ the normalized Husimi distribution. Gaussian packets lie in the required operator domains. The same estimate applies to each spectral sector.

Let $c(v)$ be the R595 central trajectory at $a_0=1/16$. As a proof device scale deviations by $y=S(X-c)$, multiplying the two shape positions by $7/2$, the twelve group positions by $3/2$, and conjugate momenta by their reciprocals. This $S$ is symplectic. Derivatives below refer to these scaled variables. Take the joint Taylor polynomial $P_2$ of $H$ to second order at $(y,\delta)=(0,0)$, including both mixed and pure parameter terms. The operator $\mathcal Q_h(P_2)$ differs from the Weyl quadratic by a common time-dependent scalar, since its spatial Hessian is the same in every sector. Its conditional states are displaced Gaussians.

We compare **unitary evolutions on the entire system** by Duhamel's formula, applying $\mathcal Q_h(H-P_2)$ to those Gaussians. Distinct register strings are orthogonal, so the squared norm of this residual averages exactly over the original product probabilities. No decoherence assumption is used.

## 3. Controlling all modes

Use $L=H_{yy}$, $b_1=H_{ya}$ and the infinitesimal flow $JL$ on the central trajectory. On each slab let $\lambda$ bound the operator norm of the symmetric part of $JL$. Set

```math
 g(v)=\exp\left(\int_0^v\lambda\right),\qquad
 B(v)=\int_0^v\|b_1\|.
```

The [certificate](nonlinear.py) takes upper bounds through the end of each slab. It gets $g\le3.26$, $B\le0.0064$. The scaled tangent propagator from any earlier time up to $v$ has norm at most $g(v)$ by differentiation of squared norm. The conditional Husimi distribution therefore has mean $\mu$ and covariance $\Sigma$ obeying

```math
 |\mu|\le g B|\delta|,\quad
 \mathrm{tr}(\Sigma)\le W^2/N,\quad
 W^2=\mathrm{tr}(SS^T)(g^2+1)/(2\Omega),\quad
 \|\Sigma\|\le (7/2)^2(g^2+1)/(2\Omega N).
```

The mean follows by integrating the force $Jb_1\delta$. The initial Wigner covariance in these coordinates is $hSS^T/2$. The Husimi transformation adds the same covariance after transport.

Set $s=0.0246$, $u=0.055$, $d=0.025$. The symmetric level law has $`\mathbb E x^2<s^2`$, $`|x|<u`$. Expanding moments of the sum using independence gives for $k=1,2,3$
$$
 \mathbb E\delta^{2k}\le(2k-1)!! (d^2/N)^k.
$$
For example the upper bound on $N^3\mathbb E\delta^6$ is $15s^6+15u^2s^4/N+u^4s^2/N^2$. Put $R^2=W^2+(gBd)^2$. Averaging the Gaussian over the strings gives
$$
 \mathbb E|y|^6\le15 R^6/N^3.
$$
To check the constant, the log moment generating function of $|y|^2$ for a conditional Gaussian is
$$
 \sum_{j\ge1}\frac{(2t)^j}{2j}\mathrm{tr}(\Sigma^j)
 +t\mu^T(I-2t\Sigma)^{-1}\mu .
$$
Bound traces by powers of the trace and quadratic forms by $|\mu|^2$ times the corresponding powers of the trace. All coefficients are nonnegative. After exponentiating, the first three moments are bounded by those of a scalar Gaussian with conditional displacement $gB\delta$ and variance $W^2/N$. Applying the three even-moment bounds gives the result by scalar Gaussian addition.

## 4. A cubic remainder and an unbounded tail

First Taylor expand in $y$ at fixed $a\in[0,1/8]$. Then expand the coefficients in $\delta$ only as far as required for total degree two. Write $r=|y|$. In $r\le0.1$ the error of the **spatial** Taylor expansion is at most $c_3 r^3$ with $c_3<17.41$. Here is how to reproduce it.

* On the central paths the first two spatial derivative norms of $H$ are at most 2.24 and 4.55. For a unit variation $|q_i'|\le0.234$. In the tube, $e^{-q_i}\le1.025$, $|p_3|\le1.365$, $E_j\ge1.3$. The last inequality uses the squared transverse norm of two before the scale factors and the central bound $e^{2q_{1,2}}\le2.5$.
* Write the four-vector defining $E_j$ as $Y$. For a straight unit variation in scaled coordinates, $\left|E_j'''\right|$ is bounded by
$$
 |Y'''|+3|Y'||Y''|/E_j+1.16|Y'|^3/E_j^2 .
$$
Indeed differentiating the norm three times leaves in the cubic term a factor $3|E_j'|(|Y'|^2-|E_j'|^2)\le(2/\sqrt3)|Y'|^3$. Use the product rule for the exponentials and rotating momenta. In the code the arrays **x1, x2, x3** bound $|Y'|,|Y''|,|Y'''|$ as polynomials in the norm $t_j$ of this group's two components in the unit variation. The angular rate is at most $2.31t_j$ and the longitudinal rate at most $(3\sqrt3/2)t_j$. Sum powers zero through three of $t_j$ over the groups using $12,\sqrt{12},1,1$.
* Add the beam and curvature derivatives by the product rule. The result bounds $|F'''|$ by 842. If $T$ is the spatial quadratic at fixed $a$, expand $F-T^2$ and divide by $H+T$. Both $H$ and its central value exceed 4.46. The code uses
$$
 c_3=\frac{\sup |F'''|/6+2.24\cdot4.55+0.1(4.55)^2/4}
 {2(4.46)-0.1(2.24)-0.1^2(4.55)/2}
$$
with the unrounded derivative bound.

For the complement use $|H-T|\le 200 e^{2r}$. This follows from $|\pi|\le3.28+3.5r$, $|p_3|\le1.104+(3\sqrt3/2)r$, and the scale factors changing by at most $e^{0.234r}$ in either direction. No clipping occurs in the Hamiltonian. Since $|\mu|<0.002$ and $`4\cdot10^6N\|\Sigma\|<1`$, the conditional Gaussian gives
$$
 \mathbb E e^{10^6 N|y-\mu|^2}\le2^{14}.
$$
For $r\ge0.1$, $4r-10^6N(r-0.002)^2\le-9000N$. Thus the tail contributes at most $200\cdot2^7\Omega N e^{-4500N}<0.001/\sqrt N$ in norm after integration, using $\log(8/3)<1$.

The remaining coefficient errors everywhere are bounded by
$$
 \tfrac12 C|\delta|r^2+\tfrac12 D_1\delta^2 r+\tfrac16 D_0|\delta|^3,
$$
where $C,D_1,D_0$ bound the norms of $H_{yya},H_{yaa},H_{aaa}$ at $y=0$, uniformly in $a$. Differentiating $H^2=F$ gives
$$
 H_{yya}=(2H_y H_y^T/H-L)H_a/H,\quad
 H_{yaa}=-3H_{aa}H_y/H,\quad
 H_{aaa}=-3H_{aa}H_a/H .
$$
Consequently Hölder's inequality, the coherent-state bound and Duhamel give the following **full-state norm** difference

```math
 \|\Psi-\Psi_2\|\le\frac{1}{\sqrt N}
 \left[0.001+\sqrt{15}\Omega\int
 \left(c_3 R^3+C d R^2/2+D_1 d^2 R/2+D_0 d^3/6\right)dv\right]
 <\frac{8}{\sqrt N}.
```

The bracket is evaluated slab by slab. This comparison survives any common unitary, including the collective phase applied here.

## 5. Enclosing the quadratic response

The central path and proper-time slabs come from the R595 [interval Taylor routine](../Draft-R595/fluid.py), with order 10, 52 steps of width $1/128$ and all intermediate times enclosed. It continues the active polynomial to the end of the last slab only to bound the first cutoff inside it. Use $`dv=\theta\,dt`$. The gradient and Hessian of $F$ are evaluated by interval arithmetic with $e^{-2q_i}=L_i$, $\sin(4z)=(p_1^2-p_2^2)/2$, $\cos(4z)=p_1p_2$. This avoids a floating-point angle reconstruction. The program checks bounds with integers and rationals. Printed decimals are rounded summaries.

At the centre, groups of the same initial sign follow identical paths. An orthogonal change within a sign class of size $n$ separates its normalized sum and $n-1$ orthogonal differences, in both positions and momenta. A unit change of the sum moves each member by $1/\sqrt n$. Only the sum couples to the shape, the parameter and the rank-one part of the square-root Hessian. Each difference has the same two-by-two block given by the group's energy Hessian in $F$ divided by $2H$. All difference blocks enter the growth and Hessian bounds. For a symmetric block $L$ in position-momentum order take the maximum absolute row sum of $(JL-LJ)/2$ to bound $\lambda$.

For the action gradient and the second phase derivative use a backward adjoint $w$, with $w(v_f)=0$ and

```math
 -w'=(JL)^T w+b_1,\qquad
 \ell=S^Tw(0),\qquad
 K=\int(H_{aa}+w^T J b_1)\,dv .
```

Indeed the displacement derivative satisfies $u'=JL u+J b_1$, $u(0)=0$. Differentiate $w^T u$ and integrate to obtain $\int b_1^Tu=\int w^TJb_1$. The adjoint has no component in the difference modes. Undoing the orthogonal sign-class averages preserves its norm.

The [code](nonlinear.py) integrates the direct term by $H=2V\theta$, hence $`H_{aa}\,dv=-D f^2\,dt/(2\theta^2)`$, with 64 interval subboxes per slab. For the remaining term augment $w$ by its running integral of $w^TJb_1$ and a constant coordinate one. On each reversed slab form an interval matrix $M$ enclosing the augmented linear generator times the total slab length. On the partial last slab include all durations from zero to its upper bound. Products of $j$ ordered generators integrated over the simplex act on the starting box inside the recursively computed interval product divided by $j!$. The series through order nine leaves a max-norm error at most $`2\|M\|_\infty^{10}/10!`$ times the input max norm, since $`\|M\|_\infty<1`$. The result gives
$$
 |\ell|<0.00448,\quad 50350<\Lambda=-\Omega K/2<51700.
$$
These broad enclosures suffice to verify correction by a single coefficient 51034 across all six cases.

## 6. Why the uncorrected answer must lose more often

Let $x,x'$ be independent copies of the nominal offset and $Z$ an independent sum of $N-1$ more. Use $\Delta=x-x'$, $Y=x+x'+2Z$, $\nu=\mathbb E x^2$, $m_4=\mathbb E x^4$ and $C_0=\Omega|\ell|^2/4$. In the auxiliary dynamics the failure against the ideal action vector, for correction $t$, is exactly
$$
 p_2=1-\mathbb E\big[e^{-C_0\Delta^2/N}\cos((\Lambda-t)\Delta Y/N)\big].
$$
Here $C_0$ uses the gradient in the original unscaled coordinates. The expression follows by tracing the $N-1$ other sites and the conditional displaced packets. The displacement is linear in the summed offsets, giving the Gaussian factor. The relative quadratic phase is the difference of two squared sums. See [the quadratic computation](echo.py). Since $1-e^{-a}\cos b\le a+b^2/2$ for $a\ge0$,
$$
 Np_2\le2\nu C_0+(\Lambda-t)^2
 \left[4\nu^2(1-1/N)+(m_4-\nu^2)/N\right].
$$
Use $`\nu<s^2`$, $m_4<4s^4$ and the individual interval bounds per preparation, adding the full-state error in amplitude.

Conversely take $t=0$. Using $1-e^{-a}\cos b\ge b^2/2-b^4/24-a$,
$$
 N p_2\ge 4\Lambda^2\nu^2(1-1/N)
 -\frac{\Lambda^4}{24N^3}\mathbb E(\Delta^4Y^4)-2\nu C_0 .
$$
Expanding the conditional fourth moment of $Y$ gives
$$
 \mathbb E(\Delta^4Y^4)\le(2m_4+6\nu^2)
 \left[(2u)^4+24(2u)^2\nu N+16m_4N+48\nu^2 N^2\right].
$$
The resulting lower bound increases with $N$. At $N=10^5$ it already exceeds $59^2$, checked using $\nu>0.0006027$ and $m_4<0.00000081$. Subtracting the full-state norm error gives $\sqrt{P_{\rm bare}}\ge51/\sqrt N$ against the ideal vector.

Finally a change of the target unit vector changes the norm of the failure projection on any input by at most the vector difference. The [R595 overlap and phase certificates](../Draft-R595/Spectrum.md) give the fixed polar target error at most $5(4\cdot10^{-13})+17.56406\cdot10^6(1.7\cdot10^{-20})/2<3\cdot10^{-12}$. Thus the ideal-vector lower bound loses at most this additive amount and the two upper bounds gain it. In the stated finite range this is less than $0.031/\sqrt N$. The claim in section 1 follows.

The mathematical argument depends on the chosen homogeneous reduction, canonical chart, coherent-state ordering, initially independent cells and exactly specified packet. The interval script certifies numerical inequalities in the argument. The quantization, analytic estimates and interpretation are paper arguments outside Lean. No laboratory evidence is claimed.
