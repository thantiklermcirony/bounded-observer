[All studies](../../ORDER.md) · [Original source](../../collection/Common-Cone/Gauge.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Gauge fields on the same cone

**Conditional classical derivation for review**  
[Guide](README.md) · [Reference test](../Record-Law/Selection.md) · [Curvature argument](../Joint-Geometry/Curvature.md) · [Single-field optics](../Clock-Sky/Light.md)

Two tests do different jobs. The reference charge test separates the gravitational variables even when the gauge fields pick out spatial directions. It gives the **sum** of the material fluxes. Requiring every physical polarization to follow the rod cone is an additional restriction. For a pure gauge multiplet on an open set containing the isotropic vacuum, the second test forces a quadratic constitutive law. Kinetic mixing survives. Sections 4–6 give the multiplet proof.

## 1. Fields and hypotheses

Use the three-dimensional spatial metric, momentum and four additive, shift-symmetric reference scalars of [Selection §§1–2](../Record-Law/Selection.md). Assume the same vanishing test current and local freedom of preparations, now also at the probe values and jets used below. Work on an open product neighborhood where the regular reference clock can fill the residual energy. The other scalar constraint density is $\sqrt h F$ with
$$
 F=F(X,Y,\phi,q,k,D^a,B^a),\qquad
 X=\pi/\sqrt h,\quad Y=\mathrm{Ric}-\tfrac12 R I .
$$
Use orthonormal spatial components at the point. The extra scalars have momentum per volume $q_A$ and gradients $k_A$. For $m$ source-free Abelian pairs take potentials $\mathcal A_i^a$ and canonical momenta $\sqrt h D^{ai}$, with $B^{ai}=\epsilon^{ijk}\mathcal F^a_{jk}/2$ from $\mathcal F^a=d\mathcal A^a$. Here $\epsilon$ is the metric volume tensor. Both $D^a$ and $B^a$ are divergence free. Allow arbitrary smooth spatially covariant dependence on the listed variables, including their relative directions. Exclude derivatives of the momenta and of field strengths, additional background tensors and direct couplings to the four references. Work locally with compact tests. A charged extension is given in §3.

Modulo Gauss, the probe momentum and bracket flux are
$$
 j=\sum_A q_A k_A+\sum_a D^a\times B^a,\qquad
 J_F=\sum_A F_{q_A}F_{k_A}+\sum_a F_{D^a}\times F_{B^a}.
$$
Here $\times$ is the ordinary vector product. For instance varying a lapse smear in $\mathcal A^a$ gives $\mathrm{curl}(N F_{B^a})$. Only derivatives of the lapses survive antisymmetrization against the electric variation. Algebraic variations of the metric factors in $D,B$ cancel in the gravitational bracket.

Use $A=F_X$, $E=F_Y$ and the polarized matrix cofactor $C$ of [Curvature §1](../Joint-Geometry/Curvature.md). For a point argument $z$ put

```math
 G_z(\delta z)= C(E)\,\delta_z A-C(A)\,\delta_z E .
```

The full current per volume is $\sum_{i,z} [G_z(\nabla_i z)]^{ij}$ plus $J_F$ and the reference fluxes. At a spatially constant clock take the weak rods with zero momenta and set $`2\mathrm{div}\,X=j`$ at the mark. This does not restrict the point value of $X$. The three spatial equations solve for the rod momenta on a small patch and the remaining equation fixes the clock momentum. As in Selection, varying the first jet of $X$ and the third metric jet then gives
$$
 G_X(U_0)=-2\beta U_0,\qquad G_Y(W)n=0\quad(Wn=0).
$$
The probe momentum at the mark stays fixed in these variations. Probe jets can be held fixed, since the metric and connection there have not changed. The positive constant $\beta$ comes from the weak rods. The conclusions hold off the gravitational energy shell in the point arguments reached by varying the independent reference momentum.

## 2. Why the transverse jets suffice

Apply [Curvature §§3–5](../Joint-Geometry/Curvature.md) at fixed probe values, stopping **before** the isotropy step. Locally, with $U$ an invertible self-adjoint map of symmetric matrices,
$$
 L=X+\sigma Y,\qquad
 F=\tfrac12 L:U L+a:L+Z:Y+V,\qquad C(Z)U=-2\beta I_{\rm sym}.
$$
At this stage $\sigma,U,a,Z,V$ can all depend on the probes. The test current uses $G_Y=-2\beta\sigma I_{\rm sym}$, which contracts to zero by the spatial Bianchi identity. The independent jet variations below keep all point arguments and $`\mathrm{div}\,X`$ fixed.

* The derivatives of each probe momentum $q_A$ are arbitrary, so $G_{q_A}=0$.
* For one $k_A$, write $`T_{ij\ell}=(G_{k_{A\ell}})_{ij}`$. The Hessian variation forces antisymmetry in $i,\ell$. Symmetry in $i,j$ then forces zero, by interchanging the slots successively.
* For any one electric or magnetic vector $b$, the variations of $\nabla_i b^\ell$ fill the trace-free matrices. Affine divergence-free densities realize the electric variations in normal coordinates. A closed two-form with the required value and linear term is locally the curl data of a potential, giving the magnetic variations. Consequently $`T_{ij\ell}=(G_{b^\ell})_{ij}`$ annihilates every trace-free matrix on $i,\ell$ for each $j$. Thus $T_{ij\ell}=c_j\delta_{i\ell}$. Set $\ell=i\ne j$ and use symmetry in $i,j$ to get $c_j=0$.

For any one of those directions $z$, use $A=UL+a,\ E=\sigma A+Z$ and differentiate $C(Z)U=-2\beta I_{\rm sym}$. This gives
$$
 G_z=-\sigma_z[2\beta Y+C(A)A]-2 C(Z_z)A+C(Z_z)a+C(Z)a_z . \tag{1}
$$
The independent variables $A,Y$ range over an open set. Comparing coefficients in (1) gives $\sigma_z=Z_z=a_z=0$, hence $U_z=0$. This uses injectivity of $Z\mapsto C(Z)$ and invertibility of $C(Z)$.

Only $\phi$ remains as a possible parameter of these four coefficients. In the weak-rod limit the residual equation is
$$
 \sum_A G_{\phi^A} k_A+J_V=\beta j .
$$
Here $J_V$ has no dependence on gravitational momentum or curvature. Comparing $Y$ and $A$ in (1) while varying the $k_A$ independently makes $\sigma,Z,U$ constant. Covariance gives $Z=2\gamma I$, $\gamma\ne0$, and $a=\ell(\phi)I$. The last term $2\gamma\sum_A \ell_{,A} k_A$ can cancel against matter flux. Thus a field-dependent trace translation remains possible.

Put $b=-\gamma\ell/\beta$. The generating functional $`-\sigma\int\sqrt h R+2\int\sqrt h\, b(\phi)`$ gives the canonical translations

```math
 X'=X+\sigma Y+bI,\qquad q'_A=q_A+2b_{,A}.
```

They preserve the spatial generator. Completing the square gives
$$
 F=\frac{\beta}{\gamma}\left(\mathrm{tr}(X'^2)-\tfrac12\mathrm{tr}(X')^2\right)
       -\gamma R+\mathcal U,\qquad
 \mathcal U=V(\phi,q'-2db,k,D,B)+\frac{3\beta b^2}{2\gamma}.
$$
Dropping primes in the new variables, the remaining equation is
$$
 \boxed{\displaystyle
 \sum_A\mathcal U_{q_A}\mathcal U_{k_A}
 +\sum_a\mathcal U_{D^a}\times\mathcal U_{B^a}
 =\beta\left(\sum_A q_A k_A+\sum_aD^a\times B^a\right).} \tag{2}
$$
With the separate reference laws of Selection this suffices for the ordinary scalar bracket with structure coefficient $\beta$, modulo Gauss. A condition on each separate matter summand would require more hypotheses.

## 3. Covariance and charged fields

On a regular joint Legendre branch put $u=\mathcal U_q$, $e=\mathcal U_D$ and $\mathscr L=q\cdot u+D\cdot e-\mathcal U$. Equation (2) is precisely invariance of $\mathscr L$ under the infinitesimal transformations, with arbitrary vector $\xi$,

```math
 \delta u_A=\beta\,\xi\cdot k_A,\quad \delta k_A=u_A\xi,\qquad
 \delta e^a=\beta B^a\times\xi,\quad \delta B^a=\xi\times e^a .
```

Indeed $\mathscr L_u=q,\ \mathscr L_e=D,\ \mathscr L_{k,B}=-\mathcal U_{k,B}$. With rotations these are the local boost relations at speed $\sqrt\beta$. They do not determine the characteristics on a nonzero background.

The local argument also covers a compact Yang–Mills group with invariant positive internal pairing and gauge-invariant Hamiltonian. Use gauge-covariant curvature, $k=\mathcal D\phi$ and a linear scalar representation, with neutral references. The momentum formula is the gauge-covariant generator up to a Gauss term. Extra commutator and representation terms in the variation have no lapse derivatives. At a point choose $\mathcal A=0$.

* Gauss fixes the covariant electric divergence from the scalar charge. At fixed point data its variations are still trace free. Solve Gauss along the third coordinate for the third electric component, prescribing its transverse data and the other two components. This also accommodates changes of charge derivatives.
* The covariant magnetic Bianchi identity fixes precisely the trace at this order. In normal coordinates the jet $\mathcal A_i=\tfrac12 y^j\mathcal F_{ji}(0)+\tfrac13 y^jy^l\mathcal D_l\mathcal F_{ji}(0)$ realizes the prescribed curvature and first derivative obeying that identity. Its commutator term begins at quadratic order in $y$.
* The antisymmetric derivative of $k$ is fixed by curvature acting on $\phi$, leaving the same arbitrary symmetric variations. Gauge invariance of $b(\phi)$ makes the translation of $q$ neutral in Gauss.

These are local statements on regular patches. No global gauge fixing, boundary charge law or classification of gauge groups follows.

## 4. An additional cone test for a whole multiplet

Consider a $C^4$ gauge energy $H(D,B)$, possibly parameterized by undifferentiated scalars. Assume the gauge principal block can be tested independently. This holds for $\mathcal U=H(\phi,D,B)+U_0(\phi,q,k)$, including scalar-dependent kinetic matrices. With arbitrary derivative couplings to other fields the following is a **frozen constitutive test**. It cannot be inferred just from the spectrum of a larger coupled symbol.

Use a connected open set of all $6m$ field components containing zero. Require rotational covariance at the vacuum without external spatial tensors and a positive electric Hessian there. At **every** background in that set and in all spatial directions require a complete set of transverse gauge modes of speeds $\pm\sqrt\beta$. At unit lapse and zero shift this forces
$$
 \boxed{\displaystyle
 H=\tfrac12\sum_i(D_i+\Theta B_i)^T M(D_i+\Theta B_i)
    +\tfrac\beta2\sum_i B_i^T M^{-1} B_i+\text{constant},}
 \qquad M=M^T>0,\quad\Theta=\Theta^T . \tag{3}
$$
Here $D_i,B_i$ are internal columns. The matrices are constant in the gauge field components. They may depend on the spectator scalar values, subject to gauge symmetry. The single-pair calculation is in [Light §3](../Clock-Sky/Light.md). The proof below treats mixing between different pairs without assuming simultaneous diagonalization.

Order the variables as three spatial columns of $2m$ components $(D_i,B_i)$. Write $`J=\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)`$ on those internal components. For any orthonormal spatial pair restrict the Hessian to that plane, writing

```math
 P=\begin{pmatrix}A&C\\ C^T&B\end{pmatrix},\qquad
 K=\begin{pmatrix}0&J\\-J&0\end{pmatrix}.
```

The two curl equations have transverse symbol $\pm KP$ up to orientation. For Yang–Mills the connection terms are lower order in the first-order field-strength equations, with transverse principal Gauss and Bianchi constraints. Since $K^2=I$, the speed and completeness condition gives $PKP=\beta K$. In particular
$$
 AJC^T=CJA,\qquad AJB-CJC=\beta J . \tag{4}
$$
The argument works with a complete symbol. A repeated root of a characteristic polynomial alone would not suffice.

At zero field the Hessian is $I_3\otimes S$ and $SJS=\beta J$. Writing $`S=\left(\begin{smallmatrix}M&C_0\\ C_0^T&B_0\end{smallmatrix}\right)`$ gives $\Theta=M^{-1}C_0$ symmetric and $B_0=\Theta M\Theta+\beta M^{-1}$. Thus $S>0$ and the vacuum quadratic is (3). Divide $H$ by $\sqrt\beta$ and change each internal column by the same matrix $(S/\sqrt\beta)^{-1/2}$. This matrix is symplectic because conjugation by $J$ sends $S/\sqrt\beta$ to its inverse. The normalized equation has $\beta=1$ and the full vacuum Hessian is the identity.

## 5. Why cubic interactions cannot escape the multiplet test

All derivatives here are in gauge field space. At the identity Hessian let $T=H'''$ and $R=H''''$. For any direction $v$, let $L=T(\cdot,\cdot,v)$ with spatial blocks $L_{ij}$. Differentiate (4) on coordinate planes. The second relation gives $L_{ii}J+JL_{jj}=0$ for every $i\ne j$, so all diagonal blocks agree by using the third axis. Applying the same conclusion in rotated frames gives $L_{ij}=-L_{ji}$ for $i\ne j$. Since $L$ is symmetric, these off-diagonal blocks are skew internally. The first relation then gives $JL_{ij}+L_{ij}J=0$.

With spatial indices $i,j,k$ and internal indices $a,b,c$, a repeated spatial index in the cubic vanishes. Indeed for $i\ne k$,
$$
 T_{ia,ib,kc}=T_{ka,kb,kc},\qquad
 T_{ia,ib,kc}=-T_{ka,ib,ic}=-T_{ka,kb,kc}.
$$
The first equality uses equal diagonal blocks. The second line uses the skew exchange of spatial indices in slots one and three and then equal diagonal blocks in slots two and three. By symmetry the only possibility is
$$
 T_{ia,jb,kc}=\epsilon_{ijk}\Omega_{abc}
$$
with $\Omega$ an alternating internal three-form. For several species this possibility requires a further check.

Take $v$ supported on axis three with internal column $u$. Then $L_{12}=W(u)$ with $W_{ab}=\sum_c\Omega_{abc}u_c$, $W^T=-W$, $JW=-WJ$ and $Wu=0$. Its transpose block is the only other possible nonzero block. Let $R_i$ denote the $ii$ block of $R(\cdot,\cdot,v,v)$. Twice differentiating the second equation of (4) on planes 13, 23 and 12 gives
$$
 R_1=R_2=J R_3 J,\qquad R_1 J+J R_2=2WJW,
 \qquad R_3-JR_3J=2W^2 . \tag{5}
$$
Write $P_4$ for the symmetric fourth derivative restricted to axis three, so $R_3=P_4(\cdot,\cdot,u,u)$. Testing (5) on $u$ gives
$$
 P_4(u,u,u,u)+P_4(Ju,Ju,u,u)=0 .
$$
Average this polynomial identity over a standard real Gaussian $u$ in the internal space. If $`r=\sum_{a,b}(P_4)_{aabb}`$, the two averages are $3r$ and $r$. Indeed the fourth moment is the sum of the three pairings. In the second average both crossed pairings vanish by skewness of $J$ against symmetric slots. Hence $r=0$. Taking the trace and average of (5) now gives

```math
 0=r=\mathbb E\mathrm{tr}(W^2)=-\mathbb E\|W\|_{\rm F}^2 .
```

Thus $W$ vanishes identically, so $T=0$.

## 6. Propagate the result without assuming analyticity

Denote the plane equations by $\Phi(H'')=0$. A finite set of planes suffices for the argument above, using the coordinate frames and their rotations by $45$ degrees in each coordinate plane. At the identity the map

```math
 R\longmapsto\big[D\Phi(I)\,R(\cdot,\cdot,v,w)\big]_{v,w}
```

is injective on symmetric fourth tensors, with $v,w$ ranging over a basis. In its kernel, freeze the fourth slot. The cubic argument through the repeated-index test in §5 applies to the remaining three slots. Full symmetry permits any slot to be frozen. Four spatial indices in dimension three always contain a repeated pair, so every entry is zero.

In finite dimension this estimate persists near the identity with a bounded left inverse. Differentiating the equations twice bounds

```math
 \|H''''\|\le C\|H'''\|^2
```

there, since the other term is quadratic in third derivatives. Along each short line from the vacuum, the third derivative starts at zero and stays zero by the integral inequality. The set where $H''=I$ and $H'''=0$ is therefore open as well as relatively closed. Connectedness extends the result. Undo the normalization. A fixed spatial linear term is excluded by rotational invariance at zero.

Conversely (3) gives (4) and (2) in the gauge sector by symmetry of $M,\Theta$. A constant symmetric displacement shift and a constant change of species basis reduce the source-free Abelian quadratic locally to Maxwell form. For example the shift uses the functional $\tfrac12\int\Theta_{ab}\mathcal A^a\wedge d\mathcal A^b$. Field-dependent matrices, charges, non-Abelian gauge symmetry and global data can obstruct such a simplification.

**Scope.** Equation (2) alone allows the nonlinear Born–Infeld example of [Light §2](../Clock-Sky/Light.md), whose transverse speed changes with the background. Even a common speed at the vacuum cannot replace an open-set test. The multiplet result assumes a regular isotropic starting point and the stated polarization test. For arbitrary derivative mixing with propagating scalars see the [joint derivation](Together.md) under its own positive vacuum hypotheses. Disconnected strong-field branches and quantum anomalies remain outside these results.
