# How much freedom must the metric leave for a source?

**R591 · A finite local obstruction with no bound on the size of the response**

[Arithmetic and rank checks](local.py) · [Results](local.txt) · [R590 scaling test](../Draft-R590/Reach.md) · [R590 response classification](../Draft-R590/Source.md)

A source can be varied in many ways. The metric must have enough independent local variations to accommodate them. If the proposed law fails a particular conservation test even in one direction, it loses a whole function's worth of freedom. This is a statement about the number of independent responses, regardless of how large they are.

We count Taylor coefficients up to a finite order. A list of these coefficients at one event is called a **jet**. We never assume that a Taylor series converges. Counting free coefficients of differential equations has a long history, including [Einstein's discussion of the strength of field equations](https://lectures.princeton.edu/sites/g/files/toruqf296/files/2020-08/_Albert_Einstein__Brian_Greene__The_meaning_of_rel_BookZZ.org_.pdf#page=84) and [Kaparulin, Lyakhovich and Sharapov, section 7](https://arxiv.org/pdf/1210.6821#page=26). We need only an upper bound. The proof identifies an independent subset of equations so that unknown identities among the others cannot spoil the count.

## 1. Statement

Work at an event in a smooth four-dimensional Lorentzian solution. Use the conventions of [R590](../Draft-R590/Gravity.md). Suppose on the solutions being compared that total stress is conserved and

```math
 T^\circ=\Phi_g(R),\qquad T^\circ=T-\tfrac14(\mathrm{tr}_g T)g.
```

Here $\Phi$ is a common frame-independent algebraic rule in the curvature alone. Write $L=d\Phi_R$ in an orthonormal frame at the event. For covector $\xi$ and symmetric matrix $H$, let

```math
 B(\xi,H)_{ijmn}
 =\xi_i\xi_m H_{jn}-\xi_j\xi_m H_{in}
 -\xi_i\xi_n H_{jm}+\xi_j\xi_n H_{im}.
```

The obstruction tested in R590 is the matrix of homogeneous quartics

```math
 P(\xi)H=\xi\wedge\big(L(B(\xi,H))\,g^{-1}\xi\big).
```

Let $r$ be its generic rank, equivalently its rank over the field of rational functions in the four components of $\xi$. This is at most three since the output is a wedge with $\xi$. If even one entry is nonzero as a polynomial, $r\ge1$.

Compare metrics in their own Riemann normal coordinates about matched events and orthonormal frames. Let $h$ be a linearized metric response in that identification. We allow a first variation or the leading coefficient in a family $g_s=g+s^2h+o(s^2)$ with no linear term. Expansions must hold through the derivatives used. Assume sufficient smoothness, for example metric jets through $n+2$ and $\Phi$ of class $C^{n+1}$ for the linearized test at order $n\ge2$. All operators and base values are fixed across the family. The response can be nonunique.

**Upper bound.** The linear span of such metric responses through degree $n+2$ has dimension at most

$$
 U_r(n)=H(n)-r\binom{n+2}{4},
 \qquad
 H(n)=10\binom{n+6}{4}-4\binom{n+7}{4}+10.
$$

Consequently any family of prescribed source jets through order $n$ obtained by a fixed linear map from these metric jets and at most $b(n)$ additional independent scalar data has span dimension at most $U_r(n)+b(n)$. The extra data must include any independently varied fields or calibration functions needed to extract the prescribed source from the total stress. There is no bound here on singular values or amplification, and no requirement that the added stress in one trial be independent of its induced metric.

If the experimentally or mathematically available dimension exceeds $U_1(n)+b(n)$, then $P=0$ at this base point. In particular if $b(n)=O(n^3)$, any source family with dimension $6n^4/24+O(n^3)$ suffices at some finite order. This requires control of the relevant jets across sufficiently many trials. A single forced solution of an equation gives no such guarantee.

## 2. Removing coordinate freedom exactly

Put $D_k=\binom{k+3}{3}$ for $k\ge0$ and zero otherwise. This counts homogeneous polynomials of degree $k$ in four variables. In matched normal coordinates the metric obeys $g_{ij}(x)x^j=\eta_{ij}x^j$ by the radial geodesic identity. One derivation varies the geodesic $\exp_p(t(v+s w))$. Its squared speed is $\eta(v+s w,v+s w)$. At $s=0$, metric compatibility and absence of torsion give

```math
 \partial_t\,g(\partial_t,\partial_s)
 =\tfrac12\partial_s g(\partial_t,\partial_t)=\eta(v,w).
```

The initial variation vanishes. Integrating to $t=1$ gives the asserted identity at $x=v$.

It follows that $h(0)=0$ and each homogeneous degree $k\ge1$ part obeys $x^j h_{ij}=0$. The space of symmetric homogeneous matrices of degree $k$ decomposes into this radial kernel and the symmetric gradients of one-forms $X$ homogeneous of degree $k+1$. Indeed

$$
 x^j(\partial_i X_j+\partial_j X_i)=\partial_i(x^jX_j)+kX_i.
$$

If this vanishes, contracting with $x^i$ gives $2(k+1)x^jX_j=0$, then $X=0$. This map from homogeneous one-forms to homogeneous one-forms of the same degree is therefore invertible. The radial kernel has dimension $10D_k-4D_{k+1}$, zero for $k=1$. Summing for $2\le k\le n+2$ gives $H(n)$. The constant correction is $+10$ because the second sum starts at degree three.

## 3. Conservation removes another independent set of coefficients

Write $`D_b(g)=\nabla^a(\Phi_g(R))_{ab}`$. On each solution, conservation gives $`D=-d(\mathrm{tr}_g T/4)`$ and therefore $dD=0$. This identity is only required on solutions. Linearizing it yields an equation of order at most four on $h$. Its coefficient at the fourth derivatives, evaluated on four copies of $\xi$ and one $H$, is $-P(\xi)H/2$ in the curvature convention of R590. Indeed the part of $\delta R$ containing two derivatives of $h$ is $-B(\partial,h)/2$. The divergence and exterior derivative supply two further derivatives. Changes to contractions, connections and orthonormal frames contribute only lower order. Spatial variation of $L$ has lower order as well.

Choose $r$ rows of $P$ linearly independent over the rational function field. At degree $k\ge4$ these rows evaluated as constant-coefficient differential operators send degree $k$ symmetric matrices **onto** $r$ scalar polynomials of degree $k-4$. To see this, pair two homogeneous polynomials of the same degree by $a(\partial)b(0)$. This is nondegenerate, with nonzero factorials on the diagonal in a monomial basis. The transpose of the operator is multiplication by the transpose of the chosen polynomial matrix. A vector of polynomials in its kernel would give a rational-function dependence of the chosen rows. The transpose is injective.

The same surjectivity holds on the radial kernel alone. The principal operator kills the complementary symmetric gradients since $B(\xi,\xi\otimes u+u\otimes\xi)=0$. This step prevents counting a coordinate equation twice.

Now take the equations and all their derivatives through order $n-2$ at the event. At derivative order $k-4$ the coefficients of the degree $k$ metric jet are exactly the constant-coefficient operator just considered. All other terms use lower degrees. Thus the rows at this order add $rD_{k-4}$ independent constraints beyond the preceding orders. Summing gives $r\binom{n+2}{4}$. This proves the bound. The argument works for derivatives of the estimated law itself, without imposing a gauge on the original evolution equations.

A useful generalization follows from the identical proof. If **any** scalar differential constraint on these responses has order $m$, a nonzero principal symbol at the event and a principal symbol annihilating symmetric gradients, it costs at least $\binom{n+6-m}{4}$ coefficients for $n+2\ge m$. For example, a differentiable constraint $F(R)=0$ on curvature in a neighborhood of every compared solution has order two if $dF_R$ does not vanish on all $B(\xi,H)$. These tensors span algebraic curvature space by polarization of sectional values. Such a constraint costs at least $\binom{n+4}{4}$ coefficients. One cannot add this number to the fourth-order loss without proving independence. A constraint only at the central event cannot be differentiated in space.

## 4. What universal source solvability would give

On a fixed background consider arbitrary symmetric tensors $S$ with $\nabla_a S^{ab}=0$. Their projected jets $j^n S^\circ$ have dimension exactly

$$
 A(n)=10\binom{n+4}{4}-4\binom{n+3}{4}-1.
$$

To verify it use a small Gaussian normal chart with time coordinate $t$ and $g_{00}=1$, $g_{0i}=0$ for spatial $i$. Such a chart is obtained by unit normal geodesics from a spacelike slice. Fix all six spatial components $S^{ij}$ as arbitrary smooth functions and the four $S^{0b}$ as arbitrary initial data on that slice. In these coordinates

$$
 \partial_t(\mu S^{0b})
 =-\partial_i(\mu S^{ib})-\mu\Gamma^b_{ac} S^{ac},
 \qquad \mu=\sqrt{|\det g|}.
$$

For $b$ spatial this is a linear ordinary differential system for $S^{0j}$ at each spatial point, since $\Gamma^b_{00}=0$. After solving it, the time equation determines $S^{00}$. Smooth free data with prescribed finite jets can be chosen locally by polynomials. The coefficient count before projection is $6\binom{n+4}{4}+4\binom{n+3}{3}$. The recurrence needs no free derivatives beyond degree $n$ to compute the jet of degree $n$. A pure trace jet in the kernel is $p g$ through order $n$ in lowered indices, with $dp=0$ through order $n-1$ by conservation. There is precisely one constant freedom. This proves the formula, unchanged on passage to the fixed background's normal coordinates.

Suppose each such prescribed trace-free source jet is obtainable as a fixed linear function of the responding metric jet alone. For instance a known induced contribution linear in that jet may be subtracted from the total response. This entails $b(n)=0$. A nonzero obstruction would give

$$
 115699=A(23)\ \le\ U_1(23)=127900-12650=115250,
$$

a contradiction. A weaker available dimension of six arbitrary functions in four variables, $6\binom{n+4}{4}$, already suffices at $n=38$. Neither case asserts that arbitrary background-conserved tensors are physically realizable. In particular background conservation of an added tensor alone does not imply linearized conservation of total stress, which includes variations of the metric and the background matter. This distinction is why the first theorem allows the explicit $b(n)$ term.

| Generic obstruction rank | First order excluded by $A(n)$ | First order excluded by six functions |
|---|---:|---:|
| 1 | 23 | 38 |
| 2 | 14 | 22 |
| 3 | 11 | 16 |

These are thresholds for this inequality at $b=0$. They are neither optimal derivative requirements nor counts of shots. Retarded solvability implies the result only if the supported sources it permits supply the required **local** dimension in the specified identification. A formal solution in arbitrary coordinates with freely varying source labels would not suffice.

## 5. An alternative requiring only one discontinuous derivative

There is a separate sufficient condition if the physical model admits sharp changes of density slope along timelike boundaries. Let a solution be $C^2$ in the metric and continuous in total stress across a smooth hypersurface with spacelike conormal $\xi$, and respectively $C^3$ and $C^1$ up to it from each side. Assume $\Phi$ is $C^1$. At an event on the hypersurface write brackets for the difference of the two one-sided limits. Tangential derivatives of the common traces agree. Symmetry of mixed derivatives then implies

$$
 [\partial_a T_{ij}]=\xi_a S_{ij},\qquad
 [\partial_a\partial_b\partial_c g_{ij}]=\xi_a\xi_b\xi_c H_{ij}.
$$

Conservation gives $Sg^{-1}\xi=0$ because the connection and undifferentiated stress agree. Differentiating the response on the two sides, the curvature values, frames and terms involving at most two derivatives of the metric cancel. The remaining equation is

$$
 S^\circ=-\tfrac12 L(B(\xi,H)).
$$

If at the **same base curvature** six independent projected stress jumps can be produced for each of the ten conormals in [R590](../Draft-R590/Reach.md), the six corresponding curvature jumps span the full six-dimensional input at each conormal. The obstruction vanishes for all ten, so the R590 rank certificate applies. The local argument has no shrinking-wavelength limit and needs no estimate on jump amplitudes.

As a kinematic example in flat space, a constant future timelike velocity $u$ tangent to a layer $\xi(x)=0$ transports the continuous density $\rho_0+c\max(\xi(x),0)$. The dust stress has a slope jump $`c\,u^\flat\otimes u^\flat`$ and local conservation follows from $\xi(u)=0$. Different velocities span the required six projected stresses. This does not show that coupled solutions with the required common curvature and regularity exist. Smoothing the front removes the derivative jump, so this argument cannot simply substitute a smooth profile.

## 6. A missing polarization can matter

Take $\Phi(R)=f(\mathrm{Scal})\mathrm{Ric}^{\circ}$ at a curvature where $f=1$, $f'=1$ in the chosen units and $\mathrm{Ric}^{\circ}=A=\mathrm{diag}(3,1,1,1)$. Its derivative contains the extra term $`A\,\delta\mathrm{Scal}`$. The ordinary trace-free Ricci term passes the obstruction test by the contracted Bianchi identity. The extra term gives the rank-one polynomial obstruction $`\xi\wedge(A g^{-1}\xi)\,\delta\mathrm{Scal}`$.

For every non-null $\xi$ and every symmetric transverse, trace-zero stress $Y$, take $H=Y/(\xi^\top g^{-1}\xi)$. Direct contraction gives $\mathrm{Ric}(B(\xi,H))=Y$ and $\mathrm{Scal}(B(\xi,H))=0$. Thus **all five** transverse trace-zero modes have the required lifts even in this defective example. The sixth, trace-carrying contrast matters. For $\xi=(1,2,0,0)$ and $H=g$ the scalar variation of $B$ is $-18$, and the $01$ obstruction component is $144$. These numbers concern the polynomial $P$ before the overall factor $-1/2$. This is a local counterexample to the five-mode symbol test.

There is an exact nonlinear ambiguity on a trace-zero branch. Let all sources have vanishing full trace and set $s=\mathrm{Scal}$. The contracted Bianchi identity and conservation of $T=f(s)\mathrm{Ric}^{\circ}$ give

```math
 0=\left(\tfrac14 f(s)\delta_b^a+f'(s)(\mathrm{Ric}^{\circ})^a{}_b\right)\partial_a s .
```

Where the displayed matrix is invertible, $s$ is locally constant. At the chosen point its diagonal entries are $13/4,-3/4,-3/4,-3/4$. With $s=s_0$ the law is exactly $T=f(s_0)(G+s_0 g/4)$. Conversely every solution of the latter equation with trace-zero matter and $f(s_0)\ne0$ has $s=s_0$ and solves the former. Arbitrarily many experiments confined to this branch can therefore leave the value of $f'$ undecided. This shows a conditional equivalence of solutions without promising their existence for arbitrary sources.

## 7. Scope and checks

The conclusion here is $P=0$ at every tested curvature, with the dimension argument excluding a nonzero obstruction and the alternative discontinuity argument testing it directly. To infer a single response law using [R590](../Draft-R590/Source.md), one still needs control over a suitable region of curvature space or another continuation argument. [A second probe](Response.md) supplies the latter under nested availability. Conservation of total stress alone gives no guarantee that such sources can be varied independently.

[The script](local.py) checks the radial constraints after substituting homogeneous symmetric gradients. It checks explicit fourth-order rows for the rank-one example by expanding $\partial_0\partial_1$ of the linearized scalar curvature, since the extra $01$ obstruction is a nonzero multiple of this operator. The script also checks the independent flat divergence and trace-projection ranks. These matrices through degree ten use integer elimination with no rounding. The larger thresholds use the proved binomial counts and independently summed dimensions through degree 200. The final test constructs a basis of the five surviving modes and checks the failing scalar direction. These are paper proofs and exact arithmetic checks. No field equation was solved numerically and no physical measurement is included.
