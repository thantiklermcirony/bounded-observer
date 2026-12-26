# What a finite error in twenty-four readings allows

**Daniel John Murray · The Bounded Observer · R218 · Analytical draft for review**

[Guide](README.md) · [Measurement design](Windows.md) · [Exact certification](Beyond.md) · [Noise and feedback](Limit.md)

An experiment can fit twenty-four readings to a given tolerance and still leave entire fields unseen. How much could those fields change a later experiment? Within the class below, there is a bound that does not depend on how many fields are present. Its dependence on the error is sharp. A family of three-field examples shows why the lower mass bound matters.

## 1 · Statement

Use the linear system, zero initial state, aperture, calibrated source, directions and four time intervals in [Windows](Windows.md) and [Beyond](Beyond.md). Write $\mathcal A$ for the three coordinate covectors and $\mathcal D$ for those three plus their three pairwise sums. Keep the first twenty-one readings and take three more,

```math
 \int_{I_4}U_0(t)\,dt,\qquad
 \int_{I_3}\sum_{n\in\mathcal A} U_2(t,n)\,dt,\qquad
 \int_{I_1}\sum_{n\in\mathcal D} U_4(t,n)\,dt .
```

Each sum uses one fixed spatial weighting before the reading is reported. Throughout this paper $\epsilon$ bounds the maximum absolute discrepancy of these **twenty-four scalar integrals** from a fixed two-field candidate. All units, weight normalizations and time intervals are fixed. A bound on the discrepancy of the true integrals must include errors in the recorded values.

Assume a known maximum coordinate speed $C$, a fixed $`0<T\sqrt L\le1/2`$ and

$$
 0<\kappa I\le M\le LI
$$

in both the candidate and every competing system. The candidate has nonzero coupling $`g_*>0`$ in the chosen orientation. The competitor has any finite number $N$ of fields. Use the norm of the real field coordinates for matrix operator norms. All coordinate covector norms refer to the supplied chart. Write

$$
 A_n=\mathrm{diag}(n\cdot\alpha_i),\quad
 G_n=\mathrm{diag}(n^TG_i n),\quad B_n=G_n-A_n^2 .
$$

For a unit covector the two extreme velocity projections of field $i$ are $n\cdot\alpha_i\pm\sqrt{n^TG_i n}$. The speed bound therefore bounds all these matrices on bounded sets of $n$, uniformly in $N$. A change between fixed coordinate norms only changes constants.

**Theorem.** For all sufficiently small $\epsilon$, the plane $\mathcal S=\mathrm{span}(e,Me)$ has dimension two, where $e$ is the driven coordinate. Choose its second unit vector $w$ along $(e^TMe)e-Me$. Let $Q$ be the isometry with columns $e,w$, and $\Pi=I-QQ^T$. With a star denoting the corresponding candidate matrix, each $X=M,A_n,B_n,G_n$ satisfies

```math
 \boxed{\quad \|Q^T X Q-X_*\|\le C_1\epsilon,\qquad
 \|\Pi XQ\|\le C_2\sqrt\epsilon .\quad} \tag{1}
```

For spatial matrices this holds uniformly on unit covectors. The second norm measures how much action on the plane can leave it. No estimate is asserted on the coefficients internal to the orthogonal complement.

The constants and smallness threshold depend only on the fixed candidate, the bounds $\kappa,L,C$, the trial duration, chart, and the fixed measurement normalizations. They can be poor for small $`g_*`$ or short trials. They are independent of $N$. Section 5 proves that the error in the whole visible response on bounded spatial frequencies and bounded future time is $O(\epsilon)$.

## 2 · Recovering a plane to finite accuracy

Write $\nu$ for the competitor's mass spectral measure at $e$, $`m_j=\int x^j\,d\nu`$, and $\lambda_-<\lambda_+$ for the two candidate eigenvalues. Set $q(x)=(x-\lambda_-)(x-\lambda_+)$. By [Beyond §2](Beyond.md), a fixed linear combination $P$ of the five functions $w_0,\ldots,w_4$ is positive away from the candidate eigenvalues and has zeros of exactly order two there. Consequently $P/q^2$ extends continuously and positively to $[\kappa,L]$, including any endpoint roots. Normalization and the four zeroth-order measurements give

```math
 \|q(M)e\|^2=\int q^2\,d\nu\le C_3\int P\,d\nu\le C_4\epsilon .
```

We need the first three moments more accurately than this norm bound by itself suggests. For each $j=1,2,3$, choose a linear combination $h_j$ of $w_0,\dots,w_3$ matching $x^j$ in value and first derivative at both roots. These four conditions form an invertible system by the four-point confluent cosine argument of [Windows §2](Windows.md). Indeed a null vector combining the evaluation and derivative columns would give three zero interval integrals and zero total weight, hence a combination of four cosine functions including derivatives with at least four distinct zeros. Independence forces the vector to vanish. Now $|x^j-h_j(x)|\le C_5q(x)^2$ on the compact interval. Its integral against the candidate vanishes. The measurements control the integral of $h_j$ against the difference of measures. Thus

```math
 |m_j-m_{j,*}|=O(\epsilon),\qquad 1\le j\le3 .
```

Put $g=\sqrt{m_2-m_1^2}$. For sufficiently small errors $`g\ge g_*/2`$ and $w=(m_1 e-Me)/g$ is defined. Direct multiplication gives

```math
 Q^T M Q=
 \begin{pmatrix}
 m_1&-g\\
 -g&(m_3-2m_1m_2+m_1^3)/g^2
 \end{pmatrix},\qquad
 \Pi Me=0,\qquad \Pi Mw=-\Pi q(M)e/g .
```

This proves both parts of (1) for $M$. Set $M^0$ equal to the candidate block on $\mathcal S$ and the actual complementary compression on $\mathcal S^\perp$, with no cross terms. The complementary eigenvalues $\eta_j$ lie in $[\kappa,L]$ by the Rayleigh quotient.

## 3 · Why a first-order error can disappear

We record an estimate valid for the moment calculations even on intermediate triples of symmetric matrices $M,A,B$ that need not be diagonal in any common basis. The normalized vector coefficients $Y_j$ in a fixed direction solve, up to order four,

$$
 Y_j''=-M Y_j+2A Y_{j-1}'+B Y_{j-2}+\mathbf1_{j=0}e ,
 \qquad Y_j(0)=Y_j'(0)=0,\qquad U_j=e^TY_j ,
$$

with negative indices zero. This follows by expanding the normalized spatial generating expression in [Windows §3](Windows.md). A first-order system for the ten vectors $`Y_j,Y'_j`$ has a coefficient matrix affine in the triple. Its norm and the norm of its linear dependence on perturbations are bounded independently of the number of fields on any bounded set of triples. There are only ten vector slots, with the Euclidean direct sum norm. For a system matrix of norm at most $B_0$, the first and second derivatives of its exponential at time $t\ge0$ have bounds $te^{tB_0}$ and $t^2e^{tB_0}$ on unit directions. This follows by differentiating the power series and counting insertion positions. Integrating the constant forcing and then taking any indicated report preserves dimension-independent derivative bounds.

Split each triple into its diagonal blocks $D$ relative to $\mathcal S\oplus\mathcal S^\perp$ and its cross blocks $H$. Write $F_0(D,H)$ for any one of the scalar reports in this argument, with sums of operator norms on the triple. Reflecting the complementary coordinates conjugates the whole system by an orthogonal map fixing $e$. Hence $F_0(D,H)=F_0(D,-H)$ and the first derivative in $H$ vanishes at zero. For two bounded triples the preceding estimates imply

```math
 \left|F_0(D,H)-F_0(D',H')\right|
 \le C_6\left(\|D-D'\|+(\|H\|+\|H'\|)\|H-H'\|\right). \tag{2}
```

Indeed change the diagonal blocks first. Then integrate the cross-block derivative on the segment from $H$ to $H'$, bounding it by its distance from zero times a second derivative bound. The same estimate holds for any fixed sum of reports. The projections defining these blocks stay fixed during each comparison.

## 4 · Controlling both types of spatial mixing

Define

```math
 v_n=\Pi A_nw,\quad z_n=\Pi B_nw,\quad
 V=\max_{\mathcal D}\|v_n\|,\quad Z=\max_{\mathcal D}\|z_n\|,
 \qquad E=\epsilon+\sqrt\epsilon(V+Z).
```

Each of $A_n,B_n$ has $e$ as an eigenvector, so its compression to $\mathcal S$ is diagonal in the oriented basis. Its cross-block norm is exactly the corresponding vector norm. The speed bound gives a uniform bound on $V+Z$ before using any measurement.

**First comparison.** Replace $M$ by $M^0$. The diagonal change is $O(\epsilon)$, the cross-block change is $O(\sqrt\epsilon)$, and the original total cross-block size is $O(\sqrt\epsilon+V+Z)$. Equation (2) bounds every change of report by $O(E)$. In the first moments only the compression of $A_n$ contributes now, since there is one insertion of $A_n$ between block-diagonal resolvents. The two-interval first-moment system in [Windows §3](Windows.md) has fixed invertible candidate columns. Thus

```math
 Q^TA_nQ-A_{n,*}=O(E)
```

for all axes and therefore all six directions by linearity. Correct these projected drifts to the candidate values while retaining $v_n$ and the complementary compression. This costs another $O(E)$ by (2). Such corrections are comparisons of the moment equations only.

**Second comparison.** The mass matrix is now block diagonal, with correct candidate blocks for mass and drift. Let $\delta b_1,\delta\bar b$ be the two diagonal errors of $Q^TB_nQ$ relative to the candidate. Use the notation $`F,J,Z_\eta=J*S_\eta`$ of [Beyond §3](Beyond.md) for scalar time functions, distinct from the maximum $Z$. The second-moment difference from the candidate at direction $n$ in this comparison is exactly

```math
 D_n(t)=\delta b_1 F(t)+(\delta\bar b+4\|v_n\|^2)J(t)
 -4\sum_j\eta_j |v_{n,j}|^2 Z_{\eta_j}(t) . \tag{3}
```

Here $v_{n,j}$ are coordinates in a complementary mass eigenbasis. Only one insertion of $B_n$ occurs at this order, so its cross terms make no contribution. Formula (3) follows from the two drift insertions exactly as in [Beyond](Beyond.md) and does not require commutation of the corrected matrices.

Write $[f]$ for the three interval integrals of $f$ over $I_1,I_2,I_3$ as one column, and set

$$
 C(\eta)=\det([F],[J],[Z_\eta]).
$$

This is continuous and strictly positive on $[\kappa,L]$ by the sign test in [Beyond §3](Beyond.md). The column $[\sum_{\mathcal A}D_n]$ is $O(E)$ in all three entries. The first two entries sum three individual readings, and the last is a single measured sum. Thus

$$
 \left|\det\left([F],[J],\left[\sum_{\mathcal A}D_n\right]\right)\right|
 =4\sum_{n\in\mathcal A,j}\eta_j C(\eta_j)|v_{n,j}|^2=O(E).
$$

The strictly positive minimum of $\eta C(\eta)$ bounds the sum of squared axial leakages. Since $v_n$ is linear in $n$, this gives $V^2=O(E)$. For each of the six directions the known bound on the drift terms in (3), the boundedness of $Z_\eta$ and the two-interval invertibility of $F,J$ now give

```math
 Q^T B_n Q-B_{n,*}=O(E).
```

**Third comparison.** Correct the compression of $B_n$ to the candidate, at cost $O(E)$. Remove the drift cross blocks while retaining the $B_n$ cross blocks. Equation (2) bounds the additional change by $O(V^2+VZ)$. Now the exact fourth-order differences consist only of two $B_n$ insertions visiting the complementary subspace, as in [Beyond §4](Beyond.md). The measured sum therefore yields

```math
 0\le\sum_{n\in\mathcal D,j}|z_{n,j}|^2\int_{I_1}Z_{\eta_j}(t)\,dt
 \le C_7(E+V^2+VZ).
```

The integral has a strictly positive minimum on the mass interval. Hence $Z^2\le C_8(E+V^2+VZ)$. Using $C_8VZ\le Z^2/2+C_8^2 V^2/2$ and the earlier bound on $V^2$ gives

$$
 (V+Z)^2\le C_9(\epsilon+\sqrt\epsilon(V+Z)).
$$

At zero error this forces both terms to vanish. For positive error divide by $\epsilon$ and solve the quadratic inequality in $(V+Z)/\sqrt\epsilon$. Thus $V+Z=O(\sqrt\epsilon)$ and $E=O(\epsilon)$. This simultaneous estimate avoids assuming that earlier stages matched exactly.

Finally $G_n=B_n+A_n^2$. The compression of $A_n^2$ differs from $(Q^TA_nQ)^2$ by $(\Pi A_n Q)^T(\Pi A_n Q)$, of order $\epsilon$. Its leakage is $O(\sqrt\epsilon)$ by boundedness and block multiplication. Linear expansion for $A_n$ and polarization for $B_n,G_n$ transfer the six-direction estimates to all unit covectors. This completes (1).

## 5 · What a later experiment may observe

For each spatial frequency $k$ let $H(t,k)$ be the scalar retarded impulse multiplier from the driven coordinate back to itself. For $t\ge0$ solve

$$
 y''=-2i A_k y'-(M+B_k)y,\qquad y(0)=0,\qquad y'(0)=e,\qquad H=e^Ty .
$$

These are the Fourier equations for a unit impulse. For each fixed bandwidth $K$ and time horizon $\tau$,

```math
 \boxed{\quad\sup_{|k|\le K,\ 0\le t\le\tau}|H(t,k)-H_*(t,k)|
 \le C_{K,\tau}\epsilon .\quad} \tag{4}
```

Indeed the two-vector first-order system has the same dimension-independent exponential derivative estimates as in §3 on these bounded ranges. The reflection fixes both input and output, so (2) holds for the complex multiplier, using the complex operator norm. Remove all cross terms at cost $O((\sqrt\epsilon)^2)$ by (1) and (2). Correct the compressed blocks at cost $O(\epsilon)$. The resulting multiplier is exactly the candidate's. The constant also depends on the fixed data of §1.

For a common forcing $f_{\rm new}$ through the same coordinate from zero initial states, with spatial Fourier support inside the band, time convolution and Plancherel give

```math
 \sup_{0\le t\le\tau}\|u(t)-u_*(t)\|_{L^2_x}
 \le C_{K,\tau}\epsilon\int_0^\tau\|f_{\rm new}(s)\|_{L^2_x}\,ds .
```

This estimate concerns the visible coordinate. It gives no guarantee for an independently excited hidden state, arbitrary bandwidth or an arbitrarily long horizon. The apparatus must have captured the whole calibrated measurement aperture during the original trial. A small numerical fit residual does not bound unmeasured systematic errors.

## 6 · Sharpness and a failure without a common lower bound

**A perturbation invisible to first order.** In both examples the actual system has three coordinates. Let $w=(e_2+e_3)/\sqrt2$, $p_0=(e_2-e_3)/\sqrt2$ in field space, distinct from spatial covectors. Use the ordered basis $(e,w,p_0)$ for displaying the mass matrix. Spatial drift and shape data are always specified in the original field coordinates. Take $L=4$, $T=1/4$, $C=2$. In the first example let

```math
 M_\delta=\begin{pmatrix}2&-1&0\\-1&2&\delta\\0&\delta&2\end{pmatrix}.
```

The candidate uses the leading two-by-two mass block, zero drifts and identity spatial forms. The actual first field has zero drift and identity form. The other two have drifts $\pm\delta h$ and forms $I+(\pm\delta+\delta^2)hh^T$, with matching signs and $h$ the first spatial coordinate vector. For $|\delta|\le1/4$ the speed bound holds and $\kappa=1/2$ works since the mass eigenvalues are $2,2\pm\sqrt{1+\delta^2}$.

The compressed coefficients $M,A_n,B_n$ agree exactly with the candidate. Their cross blocks are $O(|\delta|)$ and each has size $|\delta|$ for the first spatial direction. The compressed $G_n$ differs there by $\delta^2$. Equation (2) gives maximum report error $\epsilon_\delta=O(\delta^2)$. Conversely (1) bounds $|\delta|$ by a constant times $\sqrt{\epsilon_\delta}$, so $\epsilon_\delta$ is of order $\delta^2$. This realizes both powers in (1).

At $k=0$ the impulse series has terms $(-1)^j(e^TM_\delta^j e)t^{2j+1}/(2j+1)!$. The first changed moment occurs at $j=4$ because $`e^TM_\delta^4e=\|M_\delta^2e\|^2`$ increases by $\delta^2$. The multiplier is analytic and even in $\delta$ by reflection of $p_0$. Its coefficient of $\delta^2$ in the difference therefore begins with $t^9/9!$ and is nonzero at sufficiently small fixed positive time. The linear power of $\epsilon$ in (4) is also attained.

**A degenerating mass can defeat the summed test at finite precision.** Keep the first mass block above and set the only remaining mass entry to $`(M_\eta)_{33}=\eta>0`$ in the displayed basis, with zero cross terms. The first spatial law stays unchanged. Take actual hidden drifts $\pm h$ and equal hidden spatial forms $\mathrm{diag}(1/2,3/4,3/4)$. The fixed candidate has zero hidden drift and hidden form $\mathrm{diag}(7/2,3/4,3/4)$. All speeds satisfy the same bound. The mass lower bound tends to zero with $\eta$.

At the limiting value $\eta=0$ consider the transformed generating equations at large Laplace variable $p$ and spatial argument $sn$. Set $x=n_1$ and $\beta=-x^2/2+3(n_2^2+n_3^2)/4$. The hidden drift matrix in the $w,p_0$ coordinates has zero diagonal and entries $x$ off diagonal. Their $B_n$ block is $\beta I$. Eliminating $p_0$ gives the exact hidden diagonal in the remaining two-by-two system,

$$
 p^2+2-s^2\beta-\frac{4p^2s^2 x^2}{p^2-s^2\beta}.
$$

The candidate diagonal is $p^2+2-s^2(\beta+4x^2)$. Their difference starts with $-4s^4x^2\beta/p^2$. Thus all orders through three agree, while the fourth coefficient of the visible step response differs by

```math
 \delta\widehat U_4=\frac{4x^2\beta\,d(p)^2}{p^3},
 \qquad d(p)=\left[(p^2I+M_*)^{-1}\right]_{21}.
```

Over the six directions the sum of $x^2\beta$ is $-1/2+1/4+1/4=0$. Consequently all twenty-four reports agree in the limit. For every positive $\eta$ the coefficients belong to the exact class, and the report discrepancies tend to zero by continuity of the moment system. The drift leakage at the first axis stays equal to one. The limiting visible response also differs there. Substitution $s=-i|k|$ on this axis yields unequal resolvents at large $p$ for any fixed nonzero frequency. The time multipliers are analytic for positive time, so they differ somewhere in every positive time interval. At such a point continuity in $\eta$ prevents convergence to the candidate.

The singular limit itself lies outside the positive definite class. This example rules out a uniform vanishing stability estimate for the twenty-four readings over the larger class with no common lower mass bound. The six separate fourth-order readings would detect this particular cancellation. The example makes no claim against other measurement designs.
