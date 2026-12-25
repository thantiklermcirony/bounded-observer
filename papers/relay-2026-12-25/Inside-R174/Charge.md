# Do charged matter and its gauge field have to share one wave cone?

**R174 · Classical matter and gauge fields** · [Guide](README.md) · [Exact checks](charge.py) · [Output](charge.txt)

A balance can hide two speeds by putting different weights on two types of energy. A charged field gives a way to catch it. Put a twist in the field inside a patch of electric field, initially with **zero charge density, magnetic field and momentum**. A suitably oriented twist starts exchanging energy with the electric field immediately. Use two different sizes of the twist. A possible correction to the balance has the wrong dependence on size to hide unequal weights.

Here is a conditional theorem with a smooth, initially unknown local balance, including multiple Abelian fields and compact simple Yang–Mills factors. It starts from a specified classical Hamiltonian class. The key step is third order in the prepared amplitudes. Looking only at the linearized waves misses it.

## 1. Statement

Use a three-dimensional translation patch with oriented volume coordinates. Spatial covectors and vectors are distinct. In the formulas below, crossing two covectors gives a vector by the alternating volume symbol. Crossing two vectors gives a covector by its inverse. A dot between a spatial vector and a covector is evaluation. Inner products on **internal** labels are specified separately.

Take a compact connected gauge group with Lie algebra a sum of a center and compact simple ideals. Use an invariant positive inner product to choose initial color coordinates. Each real matter multiplet $r$ carries an orthogonal representation with constant skew generators $T_{ra}$. Couplings can be included in consistent choices of generators, brackets and gauge normalization. Assume joint faithfulness at the **Lie algebra** level. Each nonzero generator acts on at least one multiplet. Individual neutral multiplets are allowed.

Let $A_i$ be a connection, $-D^i$ its canonical momentum, $\mathcal D_i$ the covariant derivative and $B^i=\epsilon^{ijk}(\partial_j A_k+[A_j,A_k]/2)$ the magnetic field. For example $\mathcal D_i\phi_r=\partial_i\phi_r+A_i^a T_{ra}\phi_r$. Write $q_r$ for the momentum of $\phi_r$, and $k_{ri}=-\mathcal D_i\phi_r$. Consider

$$
 H=\tfrac12\sum_r(q_r^Tq_r+G_r^{ij}k_{ri}^Tk_{rj})
 +V(|\phi_1|^2,\ldots,|\phi_N|^2)
 +\tfrac12 D^T Y D+\tfrac12 B^T Z B .
$$

All $G_r,Y,Z$ are constant symmetric positive definite matrices. Both $Y$ and $Z$ act on combined spatial and color indices, and are gauge invariant. No relation between them or the $G_r$ is assumed. The potential is smooth with vacuum subtraction. Assume smooth short holds near the zero fields. These choices restrict the theorem, in particular the derivative terms, radial form of the potential and absence of electric–magnetic cross terms.

In temporal gauge write $E=YD$, $H_B=ZB$. With color indices summed where appropriate the equations are

```math
\begin{aligned}
 \dot\phi_r&=q_r,&
 \dot q_r&=-\mathcal D_i(G_r^{ij} k_{rj})-V_{\phi_r},\\
 \dot A_i&=-E_i,&
 \dot k_{ri}&=-\mathcal D_i q_r+E_i^a T_{ra}\phi_r,\\
 \dot D_a^i&=(\mathrm{curl}_A H_B)_a^i-\sum_r G_r^{ij}k_{rj}^T T_{ra}\phi_r,&
 \dot B&=-\mathrm{curl}_A E .
\end{aligned}
```

Here $`\mathrm{curl}_A`$ uses $\epsilon^{ijk}\mathcal D_j$ on component $k$. Impose Gauss' constraint and use translation momentum

```math
 (\mathcal D_i D^i)_a=\sum_r q_r^T T_{ra}\phi_r,\qquad
 P_i=\int\left(\sum_r q_r^T k_{ri}+\sum_a(D_a\times B_a)_i\right).
```

The equations preserve the constraint. If $\sigma_a=\sum_r q_r^TT_{ra}\phi_r$ and $J_a^i=\sum_r G_r^{ij}k_{rj}^TT_{ra}\phi_r$, then $\dot\sigma=-\mathcal D_iJ^i$ by skewness and gauge invariance of $V$. Using $[\mathcal D_i,\mathcal D_j]X=\epsilon_{ijk}[B^k,X]$ on adjoint fields, the remaining terms in the time derivative of Gauss' constraint are $`\sum_i([B^i,(H_B)_i]+[D^i,E_i])`$. Each summed bracket vanishes by invariance of the corresponding quadratic form under infinitesimal color rotations.

The momentum agrees with the integrated canonical expression. Indeed $`(D\times B)_i`$ summed over colors is $D^j\cdot(\partial_i A_j-\mathcal D_j A_i)$. The second term cancels the connection term in the integrated matter momentum by Gauss' law. Differentiating $H$ gives the local energy flux

```math
 S^i=\sum_r G_r^{ij}q_r^T k_{rj}+\sum_a(E_a\times (H_B)_a)^i .
```

The exchange terms in $\dot k,\dot D$ cancel. This formula alone says nothing about which quantity the apparatus weighs.

**Balance input.** For a smooth gauge-invariant local density $\rho(\phi,q,k,D,B)$ without explicit coordinates assume

```math
 \int x\,\dot\rho=0\qquad\text{when }P=0. \tag{1}
```

Use all sufficiently small smooth compact preparations satisfying Gauss' law, including disjoint unions, translations and compensators with slack in the load range. The density may include arbitrary mixed terms in its arguments. Require a nonzero linear response of its first-moment rate to momentum as defined below. Equivalently here it suffices that the symmetry-averaged density be nonconstant on at least one real scalar restriction in section 2. No measurement of local energy is postulated.

In fact only three families, with the translations and compensators above, will be used. They are scalar data on fixed real lines, a matter twist inside an electric plateau, and waves in commuting gauge directions without matter.

**Result.** The system splits locally into independent sectors. Each has one positive symmetric spatial form $G$ for **all** its matter and physical gauge modes. In suitable constant dual color coordinates in that sector,

$$
 \boxed{\quad G_r=G,\qquad
 Y=L^{-1}\otimes G^{-1},\qquad
 Z=L\otimes\big((\det G)G^{-1}\big) .\quad} \tag{2}
$$

Here $L$ is positive symmetric on the gauge labels and respects gauge invariance. Omit gauge formulas for a wholly neutral sector. The sectors have forms proportional to one common matrix. Different forms can survive only across a split of this Hamiltonian, including its potential and gauge couplings. Conversely such sectors with proportional forms admit (1).

One useful special case is a single complex charged scalar with one electromagnetic field. **Any nonzero charge**, however small, suffices for the implication. There is no prediction of its magnitude. A second case is a scalar in the adjoint representation of a compact simple group. The argument uses actual constrained initial data even there.

## 2. What scalar tests measure

Pair a packet with an opposite momentum compensator and translate just the packet. Subtracting (1) gives $\int\dot\rho=0$ for that packet, since both integrals add on disjoint supports. Compact connection data as well as matter data can be combined this way. Using a common compensator shows the first-moment rate depends only on $P$. Disjoint addition and continuity near zero now give a constant matrix $M$ with

```math
 \int\dot\rho=0,\qquad \int x\,\dot\rho=M P. \tag{3}
```

Reference momenta in a neighborhood of zero can be made with one scalar bump along a fixed internal line and momenta on that line. Varying the latter in the span of the three derivatives of the bump works whenever their integral Gram matrix is invertible. Such data satisfy Gauss' law with all gauge fields zero.

Average the detector over time reversal $(q,D)\mapsto(-q,-D)$, spatial inversion $(k,D)\mapsto(-k,-D)$ at reflected points, and independent sign changes of entire matter multiplets. The connection reverses under spatial inversion, the magnetic field does not. Each symmetry preserves (3) with the same $M$, since the first-moment rate and momentum acquire the same sign. We henceforth work with the average. A term linear in the central magnetic field can survive. It contributes neither to the matter-dependent coefficient in section 3 nor to the quadratic calculation on commuting fields in section 4. The gauge quadratic part is

$$
 \tfrac12 D^T C D+\tfrac12 B^T F B .
$$

Here $C,F$ are symmetric, initially unconstrained in sign.

Restrict each multiplet to an arbitrary fixed unit internal line, $\phi_r=u_r f_r$, $q_r=u_r p_r$, with $A=D=0$. These data stay on those lines because $u_r^TT_{ra}u_r=0$ and $V$ is radial in each multiplet. Write $h_{ri}=-\partial_i f_r$, $v(f)=V(f_1^2,\ldots,f_N^2)$. The $p_r$ are unconstrained. Put $R=\dot\rho$ on this restriction. Vary $p_r$ in both equations (3), integrate by parts and subtract $x^i$ times the first local variation from the second. Only the spatial derivative of the moment arm remains on the left. Thus

$$
 -R_{\partial_i p_r}=\rho_{h_{ri}}=M^{ij}h_{rj}.
$$

In particular $M$ is symmetric. Write $\rho=\tfrac12\sum_r h_r^T M h_r+f_0(f,p)$. In the local variation of $\int R$ the coefficient of $\partial_i h_{sj}$ gives

```math
 (f_0)_{p_r p_s}\,G_s^{ij}=\delta_{rs}M^{ij}.
```

Indeed $\dot p_s=-G_s^{ij}\partial_i h_{sj}-v_{f_s}$ and the gradient part of $R$ is $-\sum_r M^{ij}h_{rj}\partial_i p_r$. Symmetric second derivatives of each $f_s$ are free. Evenness under simultaneous momentum reversal and the remaining terms now give

$$
 M=a_r G_r\quad\text{for every }r,\qquad
 f_0=\tfrac12\sum_r a_r p_r^2+W(f),\qquad
 W_{f_r}=a_r v_{f_r}.
$$

The constants $a_r$ are independent of the chosen lines. If $M=0$ the averaged detector is constant on all such restrictions. Otherwise fix its overall sign so that all $a_r>0$. Commuting derivatives shows $v_{f_r f_s}=0$ across unequal weights. Therefore the potential separates across these groups in a product neighborhood of zero, as does the original radial potential.

There is a small subtlety. The measured vacuum Hessian in the gradients of multiplet $r$ has blocks

$$
 K_{ij}=M^{ij}I+N_{ij},\qquad N_{ij}^T=-N_{ij},\qquad N_{ji}=-N_{ij}.
$$

The tests on real lines fix only the symmetric internal part. Gauge invariance implies each $N_{ij}$ commutes with every $T_{ra}$. Consequently $N_{ij}T_{ra}$ is symmetric, and $\int(\partial_j\phi_r)^T N_{ij}T_{ra}\phi_r=0$ for compact fields. This removes a possible undetected term from the next experiment.

## 3. A compact exchange that forces the weights to agree

Take $A=q=0$. Choose $D=\delta d$ constant on a ball and smoothly cut off outside a larger ball, retaining zero divergence. For each color take the curl of an auxiliary cut-off potential for a constant field, for example $d\times x/2$ on the ball in the volume convention. Put $\phi_r=\epsilon u(x)$ strictly inside the ball and set all other matter to zero. These data satisfy Gauss' law **exactly**, including for noncommuting colors. At the instant of the test $B=0$, $\dot B=0$ throughout the matter support, and $P=0$. Outside the ball no term involving $\epsilon$ occurs. Let $h_j=-\partial_j u$ here, and let $m_r^2$ denote the vacuum Hessian coefficient of the potential on this multiplet.

Take the coefficient of $\epsilon^2\delta$ in $\int\dot\rho=0$. On the inner ball $\dot\phi=0$ and

```math
 \dot q_r=\epsilon(G_r^{ij}\partial_i\partial_j u-m_r^2 u)+O(\epsilon^3),\qquad
 \dot k_{ri}=\epsilon\delta (Yd)_i^a T_{ra}u,\qquad
 \dot D_a^i=-\epsilon^2 G_r^{ij}h_j^T T_{ra}u.
```

At this order the gradient and electric Hessians give

```math
 \int \sum_{a,i,j}
 [(a_rY-C)d]_i^a G_r^{ij} h_j^T T_{ra}u . \tag{4}
```

The extra gradient blocks vanish after integration by section 2. There is only one other possible contribution. A cubic detector term involving $D,q_r,k_r$ can give

$$
 \int\sum_j (G_r^{il}\partial_i\partial_l u-m_r^2 u)^T Q_j(d)h_j , \tag{5}
$$

where $Q_j$ is a constant matrix linear in $d$. Indeed only $\rho_q\dot q$ can use a cubic detector term at this order and $D q_r\phi_r$ is excluded by spatial inversion. All signs of the unknown cubic coefficients are allowed.

**Two sizes suffice.** For this multiplet choose volume coordinates diagonalizing $G_r$, with entries $\gamma_i>0$. This is a coordinate choice for the test, with no assumption of a preferred spatial metric. Pick two internal unit basis vectors $v,w$, an axis $\ell$ and a nonzero smooth compact bump $p$ even in each coordinate. Use

$$
 u(y)=p(y)v+t(y)w,\quad t(y)=y_\ell p(y),\qquad
 \phi_r(x)=\epsilon u(x/s),\qquad z_a=w^TT_{ra}v.
$$

Write $I=\int p^2$ and $I_i=\int(\partial_i p)^2$. At unit size $h_j^TT_{ra}u=-\delta_{j\ell}p^2 z_a$. Only the skew part of $Q_j$ enters (5), since the scalar differential operator is self-adjoint and commutes with the skew-adjoint derivative. Set $\lambda_j=w^T(Q_j-Q_j^T)v/2$. For $\mathcal L=\sum_i\gamma_i\partial_i^2-m_r^2$ the coefficient of $\lambda_j$ in (5) at unit size is

```math
 \begin{aligned}
 \int[(\mathcal L p)\partial_j t-(\mathcal L t)\partial_j p]
 &=\delta_{j\ell}\int p\,\mathcal L p
   -2\gamma_\ell\int(\partial_\ell p)(\partial_j p)\\
 &=-\delta_{j\ell} I (R_\ell+m_r^2),\qquad
 R_\ell=\frac{\sum_i\gamma_i I_i+2\gamma_\ell I_\ell}{I}>0 .
 \end{aligned}
```

The first equality uses $\mathcal L t=y_\ell\mathcal L p+2\gamma_\ell\partial_\ell p$, the second uses parity. Under rescaling the volume contributes $s^3$, each spatial derivative contributes $1/s$. Divide the sum of (4) and (5) by $-I$. It reads

```math
 s^2 A_\ell+\lambda_\ell(R_\ell+m_r^2s^2)=0,\qquad
 A_\ell=\gamma_\ell\sum_a z_a [(a_rY-C)d]_\ell^a .
```

The two columns at distinct positive sizes have determinant $(s_1^2-s_2^2)R_\ell\ne 0$. **Both $A_\ell$ and $\lambda_\ell$ vanish.** This holds even at zero mass. Differentiation at zero amplitudes is needed for each fixed size. Two finite noisy readings at a single nonzero amplitude would not yield this exact coefficient.

There is also a stability bound for this step. Write $d_i'=R_\ell+m_r^2s_i^2$. If independent checks bound the absolute normalized coefficients on the left by $e_i$ at the two sizes, eliminating $\lambda_\ell$ gives

```math
 |A_\ell|\le
 \frac{|d'_2|e_1+|d'_1|e_2}{|s_1^2-s_2^2|R_\ell}.
```

Nearly equal sizes can give poor sensitivity. This bound presumes calibrated $R_\ell,m_r^2$ and errors on the extracted coefficients, including any truncation error.

Define $W_r$ in dual color space as the span of the charge vectors $z$ over internal basis pairs. Taking each axis and a basis of $d$ gives by symmetry of $C,Y$

$$
 \boxed{\ (C-a_rY)(z\otimes b)=0
 \quad(z\in W_r,\ b\text{ any spatial vector}).\ } \tag{6}
$$

Only a finite set of mixed derivative measurements is used in this exchange step. For example, with one two-component real multiplet and one Abelian field there are at most $2\times 3\times 3=18$ choices of size, twist axis and electric direction for the entire step. The full potential-separation step in section 2 still uses a family of fields.

**Why one size can mislead.** In the [exact example](charge.txt), $`p=\prod_i(1-y_i^2)_+^5`$, $\gamma_i=1$ and $m_r^2=4$ give $R_\ell=175/6$. A mismatch $A_\ell=-1$ is hidden at $s=1$ by $\lambda_\ell=6/199$. At $s=2$ the integrated rate coefficient divided by $I$ becomes $525/199$. The polynomial cutoff has four continuous derivatives, enough for these integrals. The proof above uses smooth bumps. This example concerns this single reading only.

No electrically charged compact body with an omitted Coulomb tail was used. A twist can have zero local charge density and a nonzero current. If the coupling tends to zero the signal in (4) can become arbitrarily small. At zero coupling that generator drops out of (6).

## 4. From the electric weights to the magnetic law

By (6) and symmetry, unequal weights imply $Y$-orthogonality of the corresponding charge subspaces tensored with space. Joint faithfulness means the $W_r$ together span dual color space, since their common annihilator acts trivially. Group the subspaces by equal $a_r$. Their sums for distinct weights are in direct sum by positivity. Take a basis adapted to that decomposition for $D$ and the dual basis for $A,B$. Thus $Y$ is block diagonal and $C=\Lambda Y$, where $\Lambda$ acts by the corresponding $a_r$ on each block.

Here and below changes on the Abelian center can be nonorthogonal. This is a local Lie algebra argument, with no claim that a change of basis preserves a chosen global charge lattice. If $D=S D'$ then $A=S^{-T}A'$, $B=S^{-T}B'$, $Y'=S^T Y S$, $Z'=S^{-1}Z S^{-T}$ on color indices. This preserves the canonical pairing and total momentum. Each $W_r$ includes every simple factor acting nontrivially on that multiplet. In fact it is the annihilator of the representation kernel, an ideal. A kernel component with nonzero projection on a simple ideal contains that whole ideal by bracketing with the ideal and simplicity. Only the center can need a mixing of bases.

For the following gauge-only test use arbitrary center components together, or a single fixed generator of a simple factor at a time. This suffices. Gauge invariance of each spatial block of $Y,Z,C,F$ excludes mixing between distinct ideals and between simple factors and the center. To check this, a commuting map takes brackets with a factor to brackets with that same factor, which span it. On each simple factor a symmetric commuting map is scalar by its invariant eigenspaces. A skew commuting map $K$ would give $`\mathrm{ad}_{KX}=K\,\mathrm{ad}_X`$, simultaneously skew and symmetric, hence zero. The center of a simple factor vanishes. This proves scalar action on each such factor.

Choose compact $A$ and divergence-free compact $D$ in the indicated commuting directions with matter absent. There are no bracket terms. Retain the quadratic part of (3). Integration by parts in the conservation equation gives

$$
 \int ((\Lambda Z-F)B)\cdot\mathrm{curl}(YD)=0. \tag{7}
$$

In particular this step does not presume a pointwise detector flux.

**Two finite widths suffice here too.** Choose a coordinate covector $\nu=dx^\ell$. Take a nonzero smooth compact envelope $\chi_s=\eta(x^\ell/s)\psi(x^\perp)$ with even $\eta$. The notation $x^\perp$ means the other two coordinate labels. Use

$$
 D=\mathrm{curl}(p\chi_s),\qquad B=\mathrm{curl}(q\partial_\ell\chi_s)
$$

for constant color arrays of covectors $p,q$. In (7) there are four derivatives of the envelopes in total, at least one in direction $\ell$. Terms with an odd count in that direction vanish by parity. The integral therefore has form $c_4 s^{-3}+c_2 s^{-1}$. Two distinct positive widths force $c_4=0$. All four derivatives for this coefficient are in direction $\ell$, so after dividing by $\int(\eta'')^2\int\psi^2$ one gets

$$
 ((\Lambda Z-F)b)\cdot(\nu\times(Yd))=0,\qquad
 b=\nu\times q,\qquad d=\nu\times p .
$$

Both amplitudes independently span the arrays annihilated by $\nu$. The map $d\mapsto\nu\times(Yd)$ is onto this transverse subspace. Its kernel there is zero since $Yd$ parallel to $\nu$ in each color would give $d^T Yd=0$.

Any two spatial coordinate vectors share an annihilating coordinate covector in three dimensions. Taking a single color at a time in the two slots therefore proves $F=\Lambda Z$. This applies across different center colors as well. Symmetry of $F$ forces $Z$ to have no couplings across unequal weights. The detector at quadratic gauge order is the corresponding weighted energy.

Now the first moment in (3), restricted to one weight block, gives

```math
 \int\sum_a (YD)_a\times(ZB)_a=G\int\sum_a D_a\times B_a,\qquad G=M/a_r.
```

Use $D=\mathrm{curl}(p\chi_s)$ and $B=\mathrm{curl}(q\chi_s)$ this time. The integrated difference has form $`c'_2 s^{-1}+c'_0s`$. Again two widths isolate $`c'_2`$, the desired algebraic identity on $d,b$ times $\int(\eta')^2\int\psi^2$. The same coordinate-pair argument gives the full identity by bilinearity. All probes remain compact. There is no short-wavelength limit or prescribed spatial norm.

Set $YD$ to a covector $u$ in color $c$ alone and $B$ to a vector $v$ in color $e$ alone. Then

```math
 u\times Z_{ce}v = G\big((Y^{-1})_{ec}u\times v\big).
```

Pair with $u$. Since $v$ is arbitrary, $`(Y^{-1})_{ec}u`$ is parallel to $Gu$ for every $u$. A linear map preserving every line is scalar, as seen by testing sums of basis vectors. Thus $`(Y^{-1})_{ec}=L_{ec}G`$ with $L$ symmetric positive definite. The volume identity $G((Gu)\times v)=(\det G)u\times(G^{-1}v)$ now gives (2).

## 5. Meaning, converse and limits

Within each block (2) gives $S=G j$ pointwise, with $j$ the full matter plus gauge momentum density. In the gauge principal part at wave covector $\nu$ the operator on transverse $b$ is

$$
 \nu\times Y(\nu\times Z b)=-(\nu^T G\nu)b .
$$

This follows by inserting (2), cancelling $L^{-1}L$, and expanding the alternating symbols. The divergence constraint removes the longitudinal component. The physical gauge waves and the matter principal parts therefore share $\omega^2=\nu^T G\nu$. Background connection and source terms are lower order in the first-order field system. This statement concerns characteristic speeds, with no assertion that masses or finite-frequency dispersion disappear.

No potential term, representation or gauge kinetic term connects unequal weights. Each simple bracket belongs to a single block. Consequently each block has its own conserved energy, with separate flux. Conversely if the Hamiltonian splits that way and $a_rG_r=M$ across blocks, the sum of the block energies multiplied by their respective weights satisfies (3) and hence (1). We have classified the possible spatial forms in this class. Uniqueness of the whole detector functional was never needed.

Two examples show the boundary.

* With one charged scalar and one Abelian field take $G=I$, $Y=Z=I$. Different charge magnitudes and arbitrary radial potentials still pass with $\rho=H$. At fixed normalization, changing the charge changes the electric source produced by the very same initial twist. To see continuous freedom even when the compact circle has a fixed integer representation weight $n$, start instead with $Y=e^2 I$ and $Z=e^{-2}I$ where $e>0$. Normalizing $A'=A/e$, $D'=eD$ restores the unit field costs and gives effective charge $ne$. It leaves the balance law intact. The test constrains **relations between** derivative coefficients while leaving interaction strengths, particle content and masses undetermined.
* Use two independent copies of this system with $G_1=I$, $G_2=4I$, choosing (2) with $L=1$ in each. The density $H_1+H_2/4$ passes despite two different speeds. Coupling the two scalars to one common electric direction would force equal weights by (6). A genuinely mixed radial potential would do so by section 2. The obstruction is measurable in principle only if the preparations and balance can actually be realized.

## 6. A shorter test if every species is linked by charge

There is a useful strengthening in the connected case. Form a graph on the matter multiplets, joining $r,s$ whenever $W_r$ and $W_s$ tensored with space are **not** orthogonal for $Y$. If the graph is connected and joint faithfulness holds, (6) already forces all weights equal. No potential-separation argument is needed. Then the following changes are possible together.

* Allow **any** smooth gauge-invariant potential even under simultaneous reversal of all matter fields, with vacuum Hessian $\mathrm{diag}(m_r^2 I)$.
* Use just a finite collection of spatial profiles for the necessity argument, with amplitude derivatives through order three. Assume (1) to the indicated orders on those profiles, their symmetry images, and the finite compensating and translated combinations below. Require nonzero quadratic first-moment response on at least one reference.

**Finite compensation.** All scalar and gauge-only profiles used below can be multiplied by one amplitude $t$ and have momentum exactly $t^2 p_0$ for a fixed covector $p_0$. Choose six reference profiles on one real scalar line realizing $p_0=\pm e_i$ for the coordinate covectors $e_i$. The derivative-bump construction in section 2 gives these. Pair opposite references disjointly at equal amplitude. Translating just one by a fixed small displacement and subtracting forces its integrated density rate to vanish at quadratic order. The two first-moment coefficients at order $t^2$ are therefore opposite independent of their placement. Define $Me_i$ by the positive reference coefficients. For any test profile compensate component $p_{0i}$ by the opposite signed reference at amplitude $t\sqrt{|p_{0i}|}$, omitting zeros. Translate the test profile once. The same subtraction and then the original reading give both equations (3) at quadratic order by homogeneity, with this same $M$. For the matter twist the two amplitudes are independent, but momentum is identically zero. One translated copy suffices to extract the mixed conservation coefficient. Include the finite symmetry images of the tests before averaging the density.

Here are details of the replacement for section 2. Average over simultaneous matter sign reversal, time reversal and spatial inversion. For one multiplet at a time take $\phi_r=u f$, $q_r=u p$ on a unit internal line, other fields zero. This need only be an initial condition. The linearized equations preserve the line by the Hessian assumption. Terms of order three in the force have no effect at quadratic detector order. The vacuum quadratic balance there has form $(\alpha p^2+h^TK h+\beta f^2)/2$ for $h=-\partial f$. The integral of its time derivative is

```math
 \int p\,\big[(\alpha G_r^{ij}-K^{ij})\partial_i\partial_j f
                 +(\beta-\alpha m_r^2) f\big].
```

Use a fixed compact $p$ of nonzero integral. Choose $f$ constant on its support, then choose the six quadratic coordinate monomials there, cut off smoothly outside. This forces $\beta=\alpha m_r^2$, $K=\alpha G_r$. The first-moment law on three momenta spanning space now gives $M=\alpha G_r$. An even product bump $f$ and each of its three derivatives as $p$ realize such momenta at quadratic order. Test an internal orthonormal basis and its normalized pairwise sums for $u$. Polarization gives the gradient Hessian and its possible skew blocks as in section 2. In section 3 the other multiplets have $\dot q_s=O(\epsilon^3)$ on the chosen profile, so no new term contributes to $\epsilon^2\delta$. Sections 3 and 4 then apply unchanged. The gauge tests only require bases for $p,q$, three axes and two widths per family. Conversely the common law (2) still implies energy balance for the whole potential by the local cancellation in section 1.

This shorter version concerns finitely many **derivatives at zero amplitude**. Finite measurements at nonzero amplitudes do not in general determine derivatives of an arbitrary smooth response. The full nonlinear derivation of (3) in section 2 uses continuously variable reference packets and translations. The finite compensation above is sufficient at the orders used here. None of this supplies an experimental precision guarantee.

This is a written necessity and sufficiency proof for the stated model and test. A first moment of a local density for every such compact preparation is a substantive extra assumption. A general gauge theory need not have this derivative structure or a faithful matter sector. The method has not selected a quantum theory, fermionic dynamics, gravity, a detector design or the coefficients of nature. The accompanying checks sample finite identities, including the competing cubic terms and a mixed anisotropic gauge example. They do not prove the continuum implications or test an apparatus.
