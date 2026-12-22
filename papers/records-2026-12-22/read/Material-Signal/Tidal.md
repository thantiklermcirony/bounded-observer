[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Tidal.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A local quantum pointer for tidal radiation

[Guide](README.md) · [Rotation tests](Polarization.md) · [Exact calculation](../../collection/Material-Signal/tidal.py) · [Output](../../collection/Material-Signal/tidal.txt) · [Previous obstruction](../Clock-Network/Patches.md) · [Constraint reduction](../Clock-Network/Constraint.md)

Can the angular test survive if no single clock operator controls a whole region? **Yes for a linear tidal field coupled to a continuum of material pointers.** Each pointer stores its own local displacement. A transmitted sign has exactly zero influence on the receiver until the wave can arrive. In one calibrated comparison a receiver bit has probability below 20% for a transverse gravitational wave and above 52.8% for a matched scalar. A second sender operation can leave a signed record after the mean driving charge has returned to zero.

There is also a reason the fourth-position rule of [chapter 21](../Local-Clock/Angular.md) works. For a massless carrier with the specified frequency scaling, exact locality **forces** a polynomial of degree at most four in the directional response. In that class the earlier sixth-power counterexample already responds too early. Change the frequency scaling and a strictly local third-derivative probe can fail the angular rule.

These are results in a specified positive-energy quantum model of the linear radiation sector. The matter is an ideal continuum with a preferred rest frame and a conserved local momentum field. We include the linear quadrupole source and its constraint correction. The gravitational stresses of the pointer's own free energy, the support and the final electronics are outside the model. The geometry of flat spacetime, calibrated sites, preparations and times of interrogation remain inputs. The bit tests below measure response. They do not certify entanglement.

## 1. Why a moving oscillator can fail

Set $c=\hbar=1$ and take length unit $\ell=1$. Energies given below are in units $1/\ell$. Fix a unit tensor $e=\mathrm{diag}(1,-1,0)/\sqrt2$. First try a conventional material coordinate $b$ with free Lagrangian $(\dot b^2-c_b^2|\nabla b|^2-m_b^2 b^2)/2$ and quadrupole $F=\lambda e b/\sqrt{8\pi G}$. Couple it directly to linearized Riemann curvature as in [Constraint §1](../Clock-Network/Constraint.md). On a region of constant coupling, for wave vector along $z$, $e$ itself is transverse and traceless. The normalized shifted radiation mode has kinetic coefficient 1. The local contact term adds $-\lambda^2(\dot b^2+|\nabla b|^2)/2$ in this direction. The mixed term couples the normalized radiation mode to $\lambda k^2 b$.

The high-frequency squared speeds $y$ solve
$$
 (1-y)[c_b^2+\lambda^2-(1-\lambda^2)y]-\lambda^2=0.
$$
For $0<|\lambda|<1$ and $`0<c_b\le1`$ the kinetic and gradient matrices are positive in this direction. Yet the polynomial is negative at 1 and eventually positive. One mode outruns the original light cone. At $c_b=1/2,\lambda=1/4$ its speed lies between 1.04 and 1.05. Cancelling the contact term alone still leaves a negative determinant at 1. This rules out that direct replacement if the original cone is required. It does not rule out every material completion.

## 2. Use a conserved local charge

Use two disjoint boxes of side $5/2$, with centres at the origin and $L\hat z$, $L=3,6,9$. In each box introduce real canonical variables $q_j(\mathbf x),p_j(\mathbf x)$ with $[q_i(\mathbf x),p_j(\mathbf y)]=i\delta_{ij}\delta^3(\mathbf x-\mathbf y)$ for $i,j=S,R$. The letter S on a site means sender. There is **no** shared quantum variable multiplying an entire shape. The continuum of local momenta supplies the quadrupole density.

For gravity use the free normalized electric tidal field $`\mathcal A=e^{ij}R^{(1)}_{0i0j}/\sqrt{8\pi G}`$ in vacuum. For the scalar alternative use $`\mathcal A=\sqrt3\,e^{ij}\partial_i\partial_j\varphi`$ for a canonically normalized free scalar. Write $H_0$ for the corresponding vacuum-subtracted free energy. With $k=|\mathbf k|$ the two free commutators have the form
$$
 i[\mathcal A^0(t,\mathbf x),\mathcal A^0(0,\mathbf y)]
 =\int\frac{d^3k}{(2\pi)^3}e^{i\mathbf k\cdot(\mathbf x-\mathbf y)}
 P(\mathbf k)\frac{\sin kt}{k},
$$
$$
 P_T=k^2 k_z^2+(k_x^2-k_y^2)^2/4,\qquad
 P_S=3(k_x^2-k_y^2)^2/2 .
$$
For T, contracting the two transverse traceless polarizations gives $k^4 e:\Lambda:e=P_T$, as in [Curvature §1](../Local-Clock/Curvature.md). For S the two spatial derivatives at each end give $P_S$ immediately. Both local response kernels are derivatives of the massless commutator.

Let $f_S,f_R$ be real static shapes supported inside their boxes, and put $u=f_Sp_S+f_Rp_R$, extended by zero. Choose the fixed generator

```math
 H=H_0+\tfrac12\sum_j\int p_j^2\,d^3x+2\int|\nabla u|^2\,d^3x-\mathcal A(u),\qquad
 \mathcal A(u)=\int u(\mathbf x)\mathcal A(\mathbf x)\,d^3x.
```

The coefficient 2 is a sufficient local stabilization choice. The pointer momenta are conserved because $H$ contains no $q_j$. They source the radiation, and the radiation moves their conjugate coordinates. Their zero propagation speed is intentional. There is no independent spatial propagation of the material before or after a reading.

**How the gravitational constraints are treated.** In the tensor case start with the same linearized Einstein action and $F=e u/\sqrt{8\pi G}$. The action contains the fixed material term $\sum_j\int(p_j\dot q_j-p_j^2/2)-2\int|\nabla u|^2$. In addition specify a bare local term $-C[F]$, with

```math
 C[F]=4\pi G\int\left(2|\mathrm{div}\,F|^2-|\nabla F|^2-|\partial_tF|^2\right)d^3x .
```

As derived in [Constraint §§1–2](../Clock-Network/Constraint.md), eliminating the nonradiative variables and shifting the transverse traceless metric by $16\pi G\Lambda F$ adds exactly $C[F]$ for trace-free sources. This cancels the chosen bare term **before quantization**, for arbitrary histories. In particular the derivative of $p_j$ there does not leave an additional propagating higher-derivative degree of freedom. The residual dynamical coupling to the normalized shifted wave is $\mathcal A(u)$ in the Lagrangian and hence $-\mathcal A(u)$ in $H$. The shifted curvature variable stands for the free expression in that canonical variable. To reconstruct the original Riemann contraction one must add the local functional derivative of $C$ with respect to $u$. This follows by varying the reduced sourced action at fixed original source on shell. It does not change the transfer between disjoint regions. The subtraction is an engineered constitutive term, not a prediction of general relativity. The two models share the prescribed momentum and gradient terms in the **reduced** generator.

**Initial data.** The tensor preparation is on the shifted canonical variables with the constraints already solved. For a static change of $F$ with the shifted wave held fixed, the spatial metric change equals $-16\pi G F_{ij}$ plus a spatial gauge derivative. Indeed the scalar metric component contributes $8\pi G(n^TFn)\delta_{ij}$ for $n=\mathbf k/k$, cancelling the pure trace in $-16\pi G\Lambda F$. The remaining terms besides $-16\pi G F$ have an explicit $n_i$ or $n_j$ in a symmetric gradient. The extrinsic data are unchanged for static $F$. A local change of the sender charge need not initialize any measurable remote curvature. This uses the signed, identically conserved quadrupole source of [Constraint](../Clock-Network/Constraint.md), with zero integrated mass perturbation. A real body's full stress is a different source.


## 3. Positivity and exact locality

Quantize the pointer momenta by multiplication in a Gaussian representation. The state in §6 is supported on configurations with two square-integrable spatial derivatives. Each box can be treated separately. At fixed $p$ the field is a linearly forced free field. In Fourier conventions $`\widehat u=\int e^{-i\mathbf k\cdot\mathbf x}u\,d^3x`$ the creation coefficient $c_u$ of $\mathcal A(u)$ satisfies

```math
 \|c_u\|^2=\int\frac{P(\mathbf k)}{2k}|\widehat u|^2\frac{d^3k}{(2\pi)^3},
 \qquad \|c_u/\sqrt k\|^2\le\tfrac32\|\nabla u\|_2^2 .
```

Here we used $0\le P\le3k^4$. The shift $c_u/k$ is square integrable as well. Completing the field square by a Weyl displacement on each configuration gives a lower bound

```math
 H\ \ge\ \tfrac12\sum_j\|p_j\|_2^2+\tfrac12\|\nabla u\|_2^2 .
```

The measurable family of shifted free Hamiltonians defines a positive self-adjoint direct integral. No cutoff on wave number appears. It has no requirement of a normalizable zero-energy pointer state. Smeared $q_j$ are the generators of translations in smooth momentum directions with the Gaussian measure factor included. The field evolution is a displacement linear in $p$ times a quadratic phase. Its derivative along a smooth pointer translation is the following Heisenberg equation, also obtained on the canonical polynomial domain by Hamilton variation. All point formulas below are distributions.

Write $D=-\Delta$, $G(X,Y)=i\mathbf1_{t_X>t_Y}[\mathcal A^0(X),\mathcal A^0(Y)]$ with the retarded spatial Fourier kernel $\mathbf1_{t>0}P\sin(kt)/k$. For $t\ge0$,

```math
 p_j(t)=p_j,\qquad
 \mathcal A(t,\mathbf x)=\mathcal A^0(t,\mathbf x)
  +\int_0^t dr\int d^3y\,G(t,\mathbf x;r,\mathbf y)u(\mathbf y),
```

```math
 q_j(t,\mathbf x)=q_j(0,\mathbf x)+t[p_j(\mathbf x)+4f_j(\mathbf x)D u(\mathbf x)]
   -f_j(\mathbf x)\int_0^t\mathcal A(v,\mathbf x)\,dv .
```

The common early-time origin just specifies the initial state. The Hamiltonian is the same at all times. Sharp temporal integrals can be defined after the spatial smearings used below. For example the regularity $u\in H^2$ controls the fixed source and the time-integrated displacement. For the equal-time field shifts the factor $(1-\cos kt)P/k^2$ costs at most two spatial derivatives.

Here is a direct test of the **interacting** commutators, including points within the same box.

1. The $p$-dependent part of $\mathcal A$ commutes with itself and with the free field. Thus the field-field commutator is unchanged. The field and $p$ commute. The $q,p$ commutator remains a spatial delta function.
2. At a common reference time zero the field commutes with $q_j(0,\mathbf y)$. At later $t$ the only contribution to $[\mathcal A(t,\mathbf x),q_j(0,\mathbf y)]$ is proportional to the retarded kernel integrated over a segment at $\mathbf y$. It vanishes for $|\mathbf x-\mathbf y|>t$. The $q(t),q(0)$ commutator has the same support property. The term $4f_j D u$ adds derivatives of delta functions at coincident points only. The $q(t),\mathcal A(0)$ commutator integrates the free commutator and has the same bound.
3. By time translation under this **fixed** $H$, these checks suffice for any pair of times. The operators are linear in the initial canonical fields and the commutators are numbers after smearing. Their Weyl operators therefore commute at spacelike separation, as do bounded observables generated locally by them. Adding local contact terms to curvature leaves this statement intact. For a different electric tensor component the same proof uses the corresponding mixed polynomial from $k^4\Lambda$.

This proves exact causality for the stated pointer and tidal algebra, including local operations made from it. A local unitary kick of the pointer cannot carry a signal to a separated receiver faster than the wave cone. No finite matrix spans a box. This escapes the hypothesis of [Patches §5](../Clock-Network/Patches.md) by using a continuum of commuting sources and a free field with no hard energy band. The ideal material has no restoring force for $q$. A conventional reciprocal oscillator is not a small change in the principal equations, as §1 illustrates.

## 4. A delayed signal and the three offsets

Take the radial density $w$ of the sum of eight independent uniform directions each of length $1/8$. Its support is the unit ball and $\widehat w=\mathrm{sinc}^8(k/8)$, with $`\mathrm{sinc}\,x=\sin x/x`$. Use $`f=10\sqrt{8\pi}\, w/8^3`$ translated to each site. At time zero use independent pointer states and the shifted radiation vacuum. The source has mean $p_S=sA/2$ throughout its box, $s=\pm1$, $A>0$, and the receiver has zero mean. This is a displacement of the source state by $\exp(i s A\int q_S/2)$, localized in that box. Equal-time local translations commute, so it can be distributed. The initial source signs are prepared independently of the receiver.

Choose the readout

```math
 Z(t)=-\int_R q_R(t,\mathbf x)d^3x
 +t\int_R[\,1+4 f_R D f_R\,]\,(\mathbf x)\,p_R(\mathbf x)d^3x .
```

This removes the known free and stabilization drift by integration by parts. The spatial weight is smooth enough because $f$ and its derivatives vanish at the box boundary. **Both** hypotheses use the same quadrature. It does not subtract the unknown tidal response. To obtain the reading, integrate local quadratures with the displayed coefficients. Multiplying both coefficients by each member of a smooth partition of unity gives mutually commuting readouts, since the two symplectic cross terms agree pointwise. Their outcomes must be compared in the common future. We assume such local measurement and classical comparison resources. No instant access to a box-wide value or physical implementation of the final electronics is inferred.

For the azimuthally averaged responses define $x=\hat k\cdot\hat z$ and $`\langle h\rangle=\int_{-1}^1h(x)\,dx/2`$. Normalize the mean of $P/k^4$ to one by dividing by $2/5$. This gives
$$
 W_T=5(1+6x^2+x^4)/16,\qquad W_S=15(1-x^2)^2/8.
$$
Define $B$ as the density of the sum of 16 independent uniforms on $[-1/8,1/8]$ with transform $\mathrm{sinc}^{16}(k/8)$. Put $c=80/8^6$. The retarded commutator of the two spatial drives at positive delay $v$, divided by two, is

```math
 \theta(v,L)=\frac c\pi\int_0^\infty k^5\mathrm{sinc}^{16}(k/8)
 \sin(kv)\langle W(x)\cos(kLx)\rangle\,dk
 =-c\langle W(x)B^{(5)}(v+Lx)\rangle .
```

The division by two matches the source mean. The first formula follows from §2 by integrating solid angle. The second differentiates the cosine transform. Thus

```math
 \frac{\mathbb E Z(t)}{sA}=M(t,L)=\int_0^t(t-v)\theta(v,L)\,dv
 =t C_L-c\langle W(x)B^{(3)}(t+Lx)\rangle,\qquad
 C_L=c\langle W(x)B^{(4)}(Lx)\rangle.
```

For $W=w_0+w_2x^2+w_4x^4$ and $L>2$, integration by parts gives $C_L=12c w_4/L^5$. Until $t=L-2$ the entire mean is zero because the fifth derivative kills the polynomial in the interior integral. From $t=L+2$ onward $M=tC_L$. The far static slope in S is six times that in T. At $L=3$,
$$
 C_3^T=25/5308416,\qquad C_3^S=25/884736 .
$$
As a separate check, static inverse transformation at disjoint sites eliminates the polynomial $k_z^2$ in $P_T/k^2$. The remaining term is exactly one sixth of $P_S/k^2$. The transient is different even in sign. At $t=L=3$ the two responses are about $-0.001945801$ and $+0.000161698$ respectively.

This is a new preparation for the same directional question. It uses separated unit balls, a constant interaction and the motion of a local pointer. Its response is a second time integral of the retarded kernel rather than the controlled-displacement phase in [Curvature](../Local-Clock/Curvature.md). No early-time field measurement is assumed in taking that integral.


## 5. Locality, the angular degree and a nine-reading test

**Why degree four?** Suppose a translation-invariant observable has a free commutator of the form in §2 with $P(\mathbf k)=k^4 W(\hat k)$, where $W$ here is a bounded full directional weight. If the commutator vanishes outside the unit cone, its time derivative at zero must be supported at the spatial origin. Indeed testing against a function supported away from zero gives zero in an open interval of time. The derivative's Fourier transform is $P$. A distribution supported at a point is a finite sum of derivatives of a delta function, so $P$ is a polynomial. Equivalently its transform is smooth at zero and homogeneity makes the degree-four Taylor term the whole function. Conversely a polynomial of this form differentiates the free commutator without enlarging support. Azimuthal averaging a real homogeneous quartic leaves an even polynomial of degree at most four in the axial cosine. The same necessary conclusion follows for compact profiles alone if the common radial transform squared is smooth and nonzero at the origin. The derivative then has compact support, and division near zero gives the same Taylor test.

This argument assumes the massless dispersion and the homogeneous power. It does not select the tensor column. In fact **any** nonnegative even quartic angular pattern can be synthesized from independent free scalars. Write its unnormalized polynomial as $a R^2+b R k_z^2+d k_z^4$ with $R=k_x^2+k_y^2$. Positivity requires $a,d\ge0$ and $b+2\sqrt{ad}\ge0$. Then
$$
 aR^2+b R k_z^2+d k_z^4=(\sqrt a R-\sqrt d k_z^2)^2+
 (b+2\sqrt{ad})[(k_xk_z)^2+(k_yk_z)^2].
$$
Use one scalar per square with the indicated spatial derivatives. The scalar competitor of §2 is a particular calibrated choice. Rejecting that one rival does not prove the carrier is gravity.

**Two ways to test the angular family.** For T, S and the vector pattern $W_V=5(1-x^4)/4$ from [Angular](../Local-Clock/Angular.md), the detrended trace $Y(t,L)=M(t,L)-t C_L$ is compact and odd with support $|t|\le L+2$. The sampled cancellation in that paper applies to $Y$, with only 22 positive delays $t=j/2$ needed here. Define $S_L=\sum_{j=1}^{22}Y(j/2,L)\sin(\pi j/6)$. Then $5S_3+128S_6+243S_9=0$ exactly.

There is a shorter test using **three times at each of three positions**. For $`0<z<2`$ set
$$
 D_L(z)=M(L+z,L)-M(L-z,L)-\frac{z}{L+2}M(L+2,L).
$$
Then
$$
 \boxed{5 D_3(z)-128 D_6(z)+243 D_9(z)=0}.
$$
The minus on 128 is essential. This identity requires only a common even compact $B$ supported in $[-2,2]$ with unit integral and sufficient regularity as in §4, a fixed quartic family and a common gain. It does not require knowing the shape of $B$ in that interval. The three times for $z=1$ are $(2,4,5)$, $(5,7,8)$ and $(8,10,11)$ at the respective positions.

To prove it expand $W(-1+y)=\sum_{r=0}^4 a_r y^r$ and put

```math
 I_r(z)=\int_z^2 (v-z)^r B^{(3)}(v)\,dv .
```

In the expression for $M(L+z,L)$ the angular integral is $\sum a_r I_r(z)/[2L^{r+1}]$. In $M(L-z,L)$ the full interval integral exactly cancels the linear term, as follows by integrating the cubic derivative by parts against the quartic. In the omitted piece use $v\mapsto-v$ and oddness of $B^{(3)}$. This gives
$$
 M(L-z,L)=-c\sum_r\frac{(-1)^r a_r I_r(z)}{2L^{r+1}},
\qquad
 D_L(z)=-\frac{c a_1 I_1(z)}{L^2}
 +\frac{12c w_4-c a_3 I_3(z)}{L^4}.
$$
Both inverse powers cancel in the displayed combination. If each normalized mean has absolute error at most $\varepsilon$, the residual error is at most $376(2+z/5)\varepsilon$ by the triangle inequality. This is a test using analog mean estimates. A single sign probability is not a linear substitute for $M$.

**Two failure modes.** At fixed $k^4$ dependence, take the positive pattern $7x^6$ of chapter 21. It gives a nonpolynomial $P$, and for $`0<t<L-2`$ integration by parts now gives
$$
 M_6(t,L)=-420ct^3/L^7 .
$$
This alternative already leaks before the wave can arrive. The conclusion applies to realizing that directional pattern at this homogeneous scaling as a local observable. It does not invalidate a programmed alternative input spectrum on a different apparatus.

Instead change the frequency dependence to $P=(14/5)k_z^6$. This is a **local** third spatial derivative of a free scalar with the indicated squared normalization. It multiplies the previous integrand by $k^2$ and gives $\theta_{\rm new}=-\partial_t^2\theta_6$. Hence $M_{\rm new}=-\theta_6(t,L)+t\theta_6'(0,L)$, exactly zero initially. For this response the nine-reading sum at $z=1$ is $-163402825945/46484461191168\approx -0.00351521$. The longer sine-weighted residual is between 0.006414 and 0.006415. Thus a failed test need not imply acausal propagation. These are kernel comparisons. A dynamical third-derivative apparatus would need its own higher-gradient energy stabilization and noise estimates. Neither is implicit in the bounds for T and S.

**What early measurements throw away.** For the particular spline used here, at $t=L-2+\delta$, $0\le\delta\le1/4$, the first polynomial piece of $B$ gives exactly

```math
 M(t,L)=\frac{c\,4^{16}}{2L}\sum_{r=0}^4
 \frac{(-1)^r W^{(r)}(-1)\delta^{13+r}}{(13+r)!\,L^r}.
```

Use the same omitted-interval argument and $B^{(3)}(-2+v)=4^{16}v^{12}/12!$ on the first piece. T, V and S start at powers 13, 14 and 15. This formally separates the columns with precise early data. At $L=3$ the maximum absolute row sum of the inverse response matrix for times $13/12,14/12,15/12$ exceeds $2\cdot10^{22}$. For times $2.5,3,3.5$ it is below 7612. The [exact inversion](../../collection/Material-Signal/tidal.py) uses normalized analog responses as rows and T, V, S as columns. Time of sampling matters even if the underlying equations are known.


## 6. Finite preparation energy and a binary prediction

Write $V=(5/2)^3$ for one box volume. For the independent pointer states use the real product Neumann cosine basis in each box with $\mathbf l=(2\pi/5)\mathbf n$, $\mathbf n\in\mathbb N_0^3$. The Gaussian covariances at launch are
$$
 C_p(\mathbf l)=\sigma^2(1+4|\mathbf l|^2)^{-6},\qquad
 C_q=(4C_p)^{-1},\qquad \sigma=1/4 ,
$$
with zero symmetrized $q,p$ covariance. Use the means of §4 with zero initial $q$. Let $m$ be the number of nonzero indices of a mode. The weighted sum $\sum 2^m(1+4|\mathbf l|^2)^{-4}$ equals the corresponding signed-lattice sum with multiplicity one. Grouping by maximum coordinate magnitude $j\ge1$ with at most $26j^2$ points and using $\sum j^{-6}\le6/5$ bounds it by $1+26(5/(4\pi))^8(6/5)<1.02$. Thus the Gaussian measure on $p$ has finite mean squared $H^2$ norm and the constant shift is an allowed Gaussian translation. The conjugate $q$ is distributional. Smear with smooth functions constant in the normal coordinate near each face, including the constant box mode. Such partitions of unity can be chosen locally by taking products of one-dimensional partitions flat near endpoints. No individual test needs to connect opposite faces. The choice of modes specifies a preparation and leaves the local generator unchanged.

For a translated unit drive $f$ define $`Z_a=\|c_f/k^{a/2}\|^2`$. For either model, Fourier integration and $`|\mathrm{sinc}\,u|^{16}\le\min(1,u^{-16})`$ give
$$
 Z_a\le\frac{80}{\pi 8^a}\left(\frac1{6-a}+\frac1{10+a}\right),
\qquad
 Z_0<8,\quad Z_1<1,\quad 4Z_2<1,\quad 5Z_3<1 .
$$
In particular $`\|\nabla f\|_2^2=5Z_1<5`$ and $`\|f\|_2^2=5Z_3<1`$ because the angular mean of $P/k^4$ is $2/5$. For zero-mean pointer fluctuation $r=p-\mathbb E p$, the normalized basis function $\phi_{\mathbf l}$ is bounded by $\sqrt{2^m/V}$ and its gradient by $|\mathbf l|\sqrt{2^m/V}$. Therefore

```math
 \|\nabla(f\phi_{\mathbf l})\|_2^2
 \le (2^m/V)(\sqrt5+|\mathbf l|)^2
 \le (2^m/V)(21/4)(1+4|\mathbf l|^2),
 \qquad
 \mathbb E\|\nabla(fr)\|_2^2<6\sigma^2/V .
```

It follows that $`\mathbb E\|c_{fr}/\sqrt k\|^2<\sigma^2`$ by §3. The initial coupling expectation vanishes in the radiation vacuum. The total mean energy satisfies
$$
 \mathbb E H <(V/2+10)(A/2)^2+2\sigma^2(1+20/V) .
$$
This excludes the static structure holding the boxes in position and their own gravitational self-energy.

The readout $Z(t)$ is Gaussian because the model is quadratic. Its fluctuating pieces are the initial integrated receiver coordinate, the integrated free field and two terms driven by the initial pointer momenta. The first contributes variance $V/(4\sigma^2)<64$. The second contributes at most $4Z_2<1$ by integrating $e^{ikt}$ in time. The retarded effect of $fr$ on the reading is the real momentum integral of the creation coefficients paired with the factor $2(t/k-\sin(kt)/k^2)$, using reality to remove the odd spatial part. Thus its absolute value is bounded by $`4t\|c_f/\sqrt k\|\|c_{fr}/\sqrt k\|`$. The variance from either box is at most $16t^2\sigma^2$. These contributions add in variance by the symmetrized covariance rule, even though the initial $q_R,p_R$ do not commute. We obtain

```math
 \boxed{\mathrm{Var}\, Z(t)<65+2t^2.}
```

At $A=4096$, $t=L=3$, $s=+1$, the mean is about $-7.97000$ for T and $+0.662316$ for S. The variance is below 83 in both. For a binary record of $Z>0$,
$$
 \Pr_T(1)<0.20,\qquad \Pr_S(1)>0.528 .
$$
Indeed the mean magnitudes in standard-deviation units exceed 0.87 and 0.072. Integrating the Gaussian density from zero to $x$ gives a lower bound $0.398(x-x^3/6)$ in this range. In 128 fresh independent trials with threshold 0.36 the one-sided error under each hypothesis is below 0.002 by Hoeffding. The sufficient input energy bound is $`75\,000\,000/\ell`$. These are loose design bounds for the two stated models. Before arrival the same bit is exactly fair at either sender sign. No physical trials have been made.

## 7. A record after the sender removes the mean drive

For a distinct memory test set $L=3$, $A=2^{20}$ and at time 5 apply the inverse of the initial charge displacement in the source box. This is a second prepared local operation. It does not reset the sender's conjugate coordinates or undo the emitted field. The mean source momentum returns to zero, and the covariance is unchanged by the displacement. The field accumulated up to the release propagates freely in the mean. Linearity gives
$$
 \mathbb E Z(t)=sA[M(t,3)-M(t-5,3)]\quad(t\ge5).
$$
After $t=10$ the mean freezes at $5sA C_3$. In T this is $`s\,2000/81`$. The driving wave's mean at the receiver has vanished by then. A smooth release distributed around 5 in $[4.75,5.25]$ with unit integral and mean time 5 gives the same plateau from time 10.25 by averaging the second term. The externally supplied release is an intervention, not an autonomous reset process.

At every time in $[11,15]$ the T sign success exceeds 0.84 by the variance bound and the same Gaussian inequality at 1.08. The sign requires the local drift correction in §4 with a known elapsed time. The mean remains fixed but increasing uncertainty from the material can erase reliability at later times. With the sharp release the initial energy is below $5\cdot10^{12}/\ell$. Immediately after, the free coherent field contribution is at most $4(A/2)^2 Z_1/\ell$ from its displacement. The centered fluctuation energy is unchanged under the linear displacements and is bounded by the second term in the energy estimate. The release therefore leaves finite energy. This is a cost estimate for one normalized weak-field Hamiltonian. It is not a consistent nonlinear Einstein solution for a device of this energy.

## Checks and remaining assumptions

[The program](../../collection/Material-Signal/tidal.py) uses the positive-part expansion of the 16-box density. It integrates each monomial on its active interval exactly, then sums the sine weights as two rational coefficients of $1,\sqrt3$. It also checks the short test, onset powers, two inverses, the oscillator speed bracket, energy, noise and probability bounds. Decimal mean values are illustrations. [Replay](../../collection/Material-Signal/tidal.txt) uses only the Python standard library.

The mathematical construction settles the delayed response of the specified linear tidal algebra coupled to local momenta. It replaces the single extended quantum clock by a continuum and permits an internal local displacement. Supplying a normal material with restoring forces and an autonomous time standard, deriving the initial squeezing, accounting for the memory's own gravity and demonstrating entanglement rather than signed response all require further work. The classical [Einstein construction](Einstein.md) addresses different parts of that problem.

