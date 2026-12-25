# Can a field that exchanges energy with matter have its own speed?

**R174 · Classical neutral scalars and source-free Abelian fields** · [Guide](README.md) · [Exact replay](gauge.py) · [Transcript](gauge.txt)

Imagine a box that balances when its total momentum is zero. We do not know which local quantity the box weighs. Could it give one kind of wave a different weight and so hide a different wave speed?

**Yes, but in the class below every wave with the wrong speed must belong to a completely independent part of the gauge field.** A fixed change of field labels separates it out. Every gauge mode that actually couples to the scalars must share their principal cone, on every tested background. For a single electric and magnetic pair, *any* variation of its constitutive matrix with the scalar fields rules out a different speed.

Two controls matter. An independent wave at twice the speed really can pass the test with one quarter the weight. And a nonlinear electromagnetic energy can couple to the scalars, pass the balance with its ordinary energy, and depart from their cone on a magnetic background. The restriction on the field energy does real work.

The most discriminating example is in §6. The speeds stay exactly the same as a scalar setting changes. Every separate uniform test passes. Yet comparing the energy coefficients at two settings rules out **every** balance of the proposed kind, even allowing for finite measurement errors in those coefficients.

## 1. Inputs and result

Work on an oriented three-dimensional translation patch with a chosen volume and a time parameter. Write $\phi$ for real scalar fields, $q$ for their canonical momenta and $k_i=-\partial_i\phi$. At each spatial index stack the electric displacements and magnetic fluxes of $s\ge1$ Abelian fields into $V^i$ with label space $E=\mathbb R^{2s}$. These are flux densities with

```math
\partial_i V^i=0,\qquad
J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
```

Use columns in a fixed oriented volume basis and its dual. Define the numerical arrays

```math
E(u)_{jk}=\epsilon_{ijk}u_i,\quad K(u)=E(u)\otimes J,\quad K_i=K(e_i).
```

The same array represents two different pairings. In the momentum $j_i$ the volume form sends two fluxes to a covector. In the curl the inverse volume sends two covectors to a flux. The entries of the two alternating symbols agree in this chart. No spatial length, right angle, rotational invariance or Hodge star is specified. The transpose of a column below uses the corresponding coordinate pairing. The symmetric matrices $K_i$ have both signs. For nonzero $n$ the image of $K(n)$ is exactly the transverse space $`T_n=\{v:n_i v^i=0\}`$ and its kernel consists of the columns $n\otimes p$ for $p\in E$.

Take a smooth Hamiltonian

$$
H=\tfrac12 q^Tg(\phi)^{-1}q+U(\phi,k)+\tfrac12 V^T M(\phi)V .
\tag{1}
$$

The positive symmetric matrix $g$ acts on scalar labels. The positive symmetric $6s$ by $6s$ matrix $M$ can mix every spatial direction, electric and magnetic component and species. It has no dependence on $q,k,V$. This is linear constitutive response at fixed scalar values. Scalar forces include the derivative of the gauge energy, so the joint equations can be nonlinear. Assume

```math
\begin{aligned}
\dot\phi&=H_q,& \dot q&=-H_\phi-\partial_i H_{k_i},&
\dot k_i&=-\partial_i H_q,\\
\dot V&=-K_i\partial_i H_V,&
j_i&=q^T k_i+\tfrac12 V^T K_i V .
\end{aligned}
\tag{2}
```

Here $`\dot D=\mathrm{curl}\,H_B`$ and $`\dot B=-\mathrm{curl}\,H_D`$ in electric and magnetic notation. The signs match $k=-d\phi$. Divergence stays zero by antisymmetry. In components $K_iK_l=(\delta_{il}I-e_l e_i^T)\otimes I_E$. For compact data this and the divergence constraint give the integrated gauge momentum rate $\int H_V^T\partial_i V$. The scalar contribution is $\int(H_\phi^T\partial_i\phi+H_q^T\partial_i q+H_{k_l}^T\partial_i k_l)$ by gradient compatibility. Together they give $\int\partial_i H=0$.

**Balance input.** Let $\rho(\phi,q,k,V)$ be an unknown smooth local density with the vacuum value subtracted. Require

$$
\int x^i\dot\rho=0\qquad\text{on every preparation with}\qquad\int j=0 .
\tag{3}
$$

Use the R173 *Bulk* assumptions on an open, small chart around a constant stationary vacuum. They include smooth short holds, translations, separated unions, momentum compensators, local variations and access to interior plateaus. Include reflected data as specified in §2. The data may vary freely in a small neighborhood subject to the displayed spatial constraints. Arbitrarily small compact variations and all needed derivatives must be testable there. No large load limit is required. A mechanical interpretation needs an independent calibration of the return displacement against this first moment, with all support and radiation accounted for.

**Scalar input.** Require positive directional stiffness $\nu_i\nu_j U_{k_i k_j}(\phi,0)$ for every nonzero $\nu$, and a nonconstant even-in-$`q`$ part of $\rho$ on the $V=0$ slice. Use a contractible chart and the mixing condition of R173. The only parallel $g$-self-adjoint maps commuting with the raised Hessian of $U(\phi,0)$ at all scalar values must be scalar multiples of the identity. One scalar suffices.

**Classification.** Under these inputs there is a positive symmetric matrix $G$ common to the whole patch. Up to a scalar spatial divergence,

```math
\begin{aligned}
H_{\rm sc}&=\tfrac12 q^T g^{-1}q+U(\phi,0)+\tfrac12 G^{ij}k_i^Tg k_j,\\
h&=\sqrt{\det G}\,G^{-1},\qquad M(\phi)=h\otimes S(\phi),\qquad S(\phi)>0 .
\end{aligned}
\tag{4}
```

There is a fixed symplectically orthogonal splitting of the **label space** $E$ into the following parts. All $S(\phi)$ are block diagonal in a fixed adapted symplectic basis.

* On the first part $SJS=J$. Every physical polarization satisfies $\omega^2=n^TG n$ at principal order. This part contains every scalar-dependent interaction.
* Each remaining block has constant $S$ and $SJS=c^2 J$ for some constant $c>0$ different from one. Its cone is $\omega^2=c^2 n^TG n$. Its energy is independent of the scalars and of all the other blocks.

Conversely every such Hamiltonian admits (3). A density is the scalar energy plus the first gauge energy plus each independent block energy weighted by $1/c^2$. This classifies the Hamiltonians admitting the test. The proof does not assert uniqueness of every term in the original density. A finite sufficient check for a single cone is

```math
\bigcap_a \ker\big(M(\phi_a)-M(\phi_0)\big)=\{0\}.
\tag{5}
```

In particular a single invertible difference suffices. A failed check (5) leaves a question, since a constant block can also have $c=1$.

## 2. How a completely unknown balance reaches the gauge field

Pair a packet with a momentum compensator and translate only the packet. Subtracting (3) gives $\int\dot\rho=0$ on that packet. Packets of the same momentum give the same first-moment rate by using the same compensator. Their separated unions and a continuous family of small scalar compensators then give a linear function of momentum. In the tested range

$$
\int\dot\rho=0,\qquad \int x^i\dot\rho=B^{ij}\int j_j .
\tag{6}
$$

For continuity one can hold a compact scalar bump fixed and vary $q$ in the span of its three independent spatial derivatives. The resulting momentum map is onto a neighborhood of zero.

The slice $V=0$ stays there under (2), so the [scalar proof in R173 *Bulk*, §§3–4](Scalar.md) applies exactly. It gives (4) for $H_{\rm sc}$ and $B=\ell G$ with one constant $\ell\ne0$. We summarize the key steps to identify the imported result. Vary $q$ in both equations of (6) and subtract $x^i$ times the first local variation from the second. Only $\dot k_i$ contains $\partial_i q$, giving $\rho_{k_i}=B^{ij}g k_j$. Mixed derivatives make $B$ symmetric. In scalar normal coordinates, comparing the coefficient of $\partial_i k_j=\nu_i\nu_j w$ in the first variation gives

$$
\rho_{qq}\big(\nu_i\nu_j U_{k_i k_j}\big)=(\nu^T B\nu)I .
\tag{7}
$$

On the scalar slice positive stiffness and nontrivial even response exclude $B=0$. Otherwise $\rho_{qq}=0$ there and the zero-derivative variation at $q=0$ makes its even part constant. With the overall sign fixed, (7) gives a positive map $L=\rho_{qq}g$ independent of $q,k$. The scalar variation at $q=0$ forces directional stiffness to be parallel for $g$ and $L$ to commute with the raised potential Hessian. In detail, at a normal point the coefficient of a rank-one gradient squared gives $\partial_a C_{bc}=\partial_b C_{ac}+\partial_c C_{ab}$ for directional stiffness $C$. Swapping $a,b$ and adding gives $\partial_c C_{ab}=0$. The zero-gradient equation gives $\nabla_g \rho(\phi,0,0,0)=L\nabla_g U(\phi,0)$, yielding the commutator. Mixing therefore gives $L=\ell I$. The residual of $U$ after (4) has zero scalar variational derivative and is a local spatial divergence by integrating along the path from a constant field. We use that representative from here on.

Divide $\rho$ by $\ell$ so that $B=G$. Repeat the variations at nonzero $V$. Neither $\dot V$ nor the new scalar force introduces a spatial derivative of $q$ or a second derivative of $\phi$. Hence the same $k$ derivative and (7) give

$$
\rho=\tfrac12 G^{ij} k_i^T g k_j+\tfrac12 q^T g^{-1}q+a(\phi,V)^Tq+f(\phi,V).
$$

At a homogeneous jet with $q=k=0$, $\partial_i k_j=\partial_i V=0$, the local $q$ variation gives $f_\phi=\partial_\phi[U(\phi,0)+V^TM(\phi)V/2]$. In particular the arbitrary residual at $q=0$ cannot vary with $\phi$.

There is a useful symmetry of (2) in the representative (4). Send $(x,t)$ to $(-x,-t)$, reverse $q,k$, and retain the components of $\phi,V$ at the reflected point. Each equation and both constraints are preserved. The momentum density is even under this operation. In (6) the time derivative and the factor of $x$ each reverse sign. Therefore the reflected density also obeys (6) on reflected preparations, and we can average the two densities. This eliminates $a^T q$ without assuming the apparatus itself is even. It suffices to study

$$
\boxed{\rho_+=H+r(V).}
\tag{8}
$$

## 3. Extracting a matrix equation on divergence-free data

Freeze $\phi$ and $V=V_0$ on an interior plateau with $q=k=0$. Vary only $V$ by a compact transverse field $\tau\eta$ there. All such local jets can be realized. For example a constant flux is a curl of an affine potential. Multiply the potential by a cutoff before taking the curl. A profile $\eta=v f(n_i x^i)$ with $v\in T_n$ is obtained locally by applying $K(\partial)=K_i\partial_i$ to a cut-off antiderivative times a column $y$ with $K(n)y=v$. This includes the linear jets needed below. Outside the support of the perturbation the data are unchanged.

Set $F=M+r''(V_0)$. The scalar contribution to $\dot\rho_+$ vanishes there at the instant of the test, even when the scalar acceleration is nonzero. The coefficients of $\tau^2$ in (6), after moving all terms to one side, give

```math
\begin{aligned}
0&=\int\eta^T F K_j M\partial_j\eta,\\
0&=\int\left(x^i\eta^T F K_j M\partial_j\eta+
                  \tfrac12\eta^T K(G e_i)\eta\right).
\end{aligned}
\tag{9}
```

To keep Gauss' law, vary $\eta$ by $K(\partial)u$ for any compact column $u$. Put

$$
X_i=M K_i F-K(G e_i),\quad X(n)=n_iX_i,\quad
U(n)=X(n)^T-X(n).
$$

Here $U(n)$ denotes a matrix only in this calculation. Before imposing the curl on the variation the two Euler expressions are $U(\partial)\eta$ and $x^i U(\partial)\eta-X_i\eta$. The curl of each must vanish. Subtracting $x^i$ times the first curl from the second, then testing the local profiles above, gives

$$
K(n)U(n)v=0,\qquad K_i U(n)v=K(n)X_i v \qquad (v\in T_n).
\tag{10}
$$

**Why this determines the full matrix.** Contract the second equation with $n_i$. Both $U(n)v$ and $X(n)v$ belong to $n\otimes E$. Write $U(n)v=n\otimes p$. Since $K(u)(n\otimes p)=-K(n)(u\otimes p)$, (10) implies

$$
X(u)v\ \in\ \mathrm{span}(u,n)\otimes E
\qquad (v\in T_n).
$$

Fix $u\ne0$. Take $v=w\otimes b$ where $u_i w^i\ne0$. Two independent covectors $n$ annihilate $w$ and together with $u$ form a basis. Intersecting the two spans gives $X(u)v\in u\otimes E$. Continuity extends this to every $w$ and linearity to all $v$. Applying the conclusion to the three basis columns and their pairwise sums yields a single linear map $L_0$ with $X(u)v=u\otimes L_0 v$ for all $u,v$.

The possible divergence ambiguity now disappears. For any $v$ with $K(u)Fv=0$,

$$
0=K(G u)v+u\otimes L_0v .
$$

Contracting with $(G u)^T$ on the spatial slot gives $(u^T G u)L_0v=0$. Thus if $Fv=0$, $K(G u)v=0$ for every $u$, forcing $v=0$. This proves invertibility of $F$. Next choose $v=F^{-1}(u\otimes p)$. These columns span the entire space, so $L_0=0$. Consequently

$$
\boxed{M K(u) F=F K(u) M=K(G u)\quad\text{for all }u.}
\tag{11}
$$

This argument uses the **vector** first moment. A radial comparison alone can fail, as §6 shows. For a finite algebra check insert $v=K(n)y$ in the second equation of (10). It is quadratic in $n$, so the three axes and their three pairwise sums suffice. That equation alone also implies the first by contracting with $n_i$ and transposing $K(n)[X(n)^T-2X(n)]K(n)=0$. These six directions check a matrix identity at a given load. They do not guarantee access to plateaus or to accurate variations.

## 4. Which blocks can have a different speed?

By the kernels in (11) both $M$ and $F$ send $(G u)\otimes E$ into $u\otimes E$ for every $u$. The same basis-and-sums argument factors off the spatial matrix $G^{-1}$. Choose its scale as $h$ in (4). The alternating tensor identity $h E(u)h=(\det h)E(h^{-1}u)=E(G u)$ gives

$$
M=h\otimes S,\qquad F=h\otimes T,\qquad
SJT=J,\qquad T=-J S^{-1}J>0 .
\tag{12}
$$

The right side fixes $F$ independently of $V_0$. Since $F-M=r''(V_0)$ cannot vary with $\phi$ either, $T-S=D$ is one constant symmetric label matrix. Therefore $r(V)$ is a quadratic with Hessian $C=h\otimes D$, plus an affine term.

**Vary the scalar in space.** The integral of $H$ is conserved by (2). Subtract it from (8) and integrate by parts. The constant derivative of the affine term drops out, leaving

```math
0=\int V^T M(\phi) K_i C\,\partial_i V .
```

Vary any scalar component $\phi^a$ locally. At a point choose $V$ freely and $\partial_i V=n_i v$ with $v\in T_n$. This gives $M_{,a}K(n)C v=0$. For $v=w\otimes p$ with $w\ne0$ and $n_i w^i=0$, $E(G n)w\ne0$ by positivity of $G$. Equation (12) now gives

$$
S_{,a} J D=0,\qquad (S(\phi)-S_0)J D=0,\qquad S_0=S(\phi_0).
\tag{13}
$$

Frozen uniform measurements alone miss this restriction.

For the splitting put $A=J S_0$. It is invertible and skew-adjoint for the **label** inner product $S_0$. The positive self-adjoint map $-A^2$ has an orthogonal decomposition into eigenspaces $E_c$ with eigenvalue $c^2$. Each space is $A$-invariant. The identity $J=-S_0 A^{-1}$ shows that distinct spaces are also symplectically orthogonal, with a nondegenerate alternating form on each one. Choose fixed symplectic bases there. From (12),

$$
J D=-A^{-1}-A .
$$

This map is zero on $E_1$ and invertible on every $E_c$ with $c\ne1$. Thus (13) says $S(\phi)$ agrees with $S_0$ on every such independent block, including its cross entries. Symmetry removes the transpose cross entries. On $E_1$ the correction $D$ vanishes and (12) gives $SJS=J$. On $E_c$ the equation $A^2=-c^2 I$ gives $SJS=c^2 J$. This proves the splitting. A symplectic block has even dimension, which gives the single-pair conclusion.

On each block the leading first-order matrix for a wave is $K(n)M$. Its square there is $c^2 K(n)K(G n)$, equal to $c^2(n^T G n)I$ on $T_n$. Longitudinal changes would give a spurious zero mode. Scalar derivatives of $M$ enter through $k$ and contribute at lower order in the first-order system. Scalar forcing by $V$ is algebraic as well. The scalar principal equation from (4) is $\ddot\phi=G^{ij}\partial_i\partial_j\phi$ up to lower derivatives. These are local characteristics, with no inference about every finite-frequency phase or detector.

For the converse, the energy current directly from (2) is

$$
S_H^i=H_q^T H_{k_i}+\tfrac12 H_V^T K_i H_V .
$$

Equation (12) on the interacting block gives $S_H^i=G^{ij}j_j$ there including the scalar contribution. Each independent block has its own conserved energy and its current is $c^2 G^{ij}j_j$ for that block. Weighting as in §1 gives (6) and hence (3). All this holds with scalar backreaction included.

**A test directly on the measured coefficients.** With the scalar representative and $G$ fixed, check $M=h\otimes S$ first. Then form two matrices at each scalar setting,

$$
D(\phi)=-J S(\phi)^{-1}J-S(\phi),\qquad N(\phi)=S(\phi)J S(\phi).
$$

They must both be constant. Indeed (12) makes $D$ constant and $N=J-SJD$ is constant by (13). Conversely constancy of both gives (12) and (13), so the splitting and the construction of a balance follow. Thus **two settings can disprove the existence of any admissible balance density** by changing either matrix. Agreement at two settings only tests those settings. One can also compare $M K_i M=E(G e_i)\otimes N$ without finding a symplectic basis. These identities concern independently calibrated energy Hessians in the same field coordinates throughout.

## 5. Which input could an exchange supply?

Equation (1) can be weakened in one useful way. Suppose the final term is initially $W(\phi,V)$, with $W(\phi,0)=0$ and $W_V(\phi,0)=0$. Suppose at each fixed scalar value an independent exchange comparison gives a Hessian **constant along each transverse slice**. Precisely, at any background $V$ and any nonzero $n$, the Hessian of $W$ restricted to $V+T_n$ is constant on that slice, with no restriction yet on its value or variation between slices. Positivity of the full vacuum Hessian at each scalar value is still required.

This test implies the quadratic gauge hypothesis for one pair. For more pairs it suffices together with the balance and a **stationary balance reading at zero flux**, $\rho_V(\phi_0,0,0,0)=0$. The latter holds if the pointwise density has a minimum at the vacuum. There is no need to assume evenness in the fluxes.

First, the third derivative vanishes on any three columns in one $T_n$. Give the three columns fixed label vectors and vary their three spatial factors. The resulting trilinear form vanishes when the spatial factors are linearly dependent. Thus it is alternating in the spatial factors and proportional to their oriented volume. Symmetry of the derivative forces an alternating tensor on the three label slots as well. It vanishes in a two-dimensional label space. For larger label spaces, differentiate again. For fixed labels the fourth derivative alternates in each spatial triple, by symmetry of the four slots. An alternating four-form in three dimensions vanishes. Hence at fixed $\phi$ there is only a possible cubic left,

$$
W=\tfrac12 V^T M_0 V+\tfrac16 \Theta(V,V,V),\qquad
\Theta_{i\alpha,j\beta,k\gamma}=\epsilon_{ijk}\theta_{\alpha\beta\gamma}.
$$

The determinant of three distinct flux columns is such a cubic invisible to the transverse Hessian test. The following argument uses the full vector balance to remove it.

### 5.1. Why the remaining cubic fails

The reduction to (8) still applies, since $W$ has no dependence on scalar derivatives, its value and first flux derivative vanish at zero flux, and the reflection in §2 leaves $V$ unchanged. The extra stationarity gives $r'(0)=0$ at every scalar setting by (8).

In fact the finite separation test (5) on the **zero-flux Hessians** $M_0(\phi)$ already implies this stationarity. To see it, write $b_0=r'(0)$ and take the coefficient of a small gauge perturbation $V=\tau\eta$ in (6) at $q=0$ with an arbitrary spatially varying $\phi$. The right side has no linear term. Integrating the left side by parts gives $\int b_0^T K_i M_0(\phi)\eta=0$. Varying $\phi$ locally and choosing the value of $\eta$ freely at that point gives $`(M_0)_{,a}K_i b_0=0`$ for every $a,i$. Thus each $K_i b_0$ lies in the common kernel in (5). If it vanishes for every $i$, then $b_0=0$.

At fixed $\phi$ on a plateau put

$$
M_V=W''(V),\qquad F_V=(W+r)''(V),\qquad w_V=(W+r)'(V)
$$

with all derivatives here in the fluxes. Use $\Theta(z)$ for the symmetric matrix obtained by inserting $z$ in one slot. Repeating the second variation (9) changes the definition of $X_i$ to

$$
X_i=M_V K_i F_V-K(G e_i)+\Theta(K_i w_V).
\tag{14}
$$

Indeed the extra term on the left of the moment equation before integration by parts is $x^i w_V^T K_j\partial_j[\Theta(\eta,\eta,\cdot)]/2$. It contributes $-\eta^T\Theta(K_i w_V)\eta/2$ after integration. This new matrix is symmetric and leaves the skew difference in (10) unchanged. The same argument through the intersection of spans proves that **all rows of $X_i$ away from spatial index $i$ vanish**. At $V=0$ the correction in (14) vanishes. The invertibility and factorization proofs of §§3–4 therefore apply at that point, giving $M_0=h\otimes S$ and $F_0=h\otimes T$ with $S,T>0$.

Choose a volume basis diagonalizing $h$ and let $z=e_1\otimes b$ for an arbitrary label $b$. Expand at $V=\lambda z$,

$$
M_V=M_0+\lambda L,\quad L=\Theta(z),\qquad
F_V=F_0+\lambda R+\lambda^2 Q+o(\lambda^2),\qquad
w_V=\lambda F_0 z+\tfrac12\lambda^2 Rz+o(\lambda^2).
$$

Here $L=E(e_1)\otimes\theta(b)$ has only spatial slots two and three. Write $P_i$ for deletion of spatial row block $i$, so $P_i X_i=0$.

1. Apply the coefficient of $\lambda$ to $z$. Both $L K_i F_0 z$ and $\Theta(K_i F_0 z)z$ vanish or have support only in row block $i$, by alternation and diagonality of $h$. Hence $P_i M_0 K_i Rz=0$ for every $i$. The kernel of $P_i M_0 K_i$ is $e_i\otimes E$, giving $Rz=0$.
2. The coefficient of $\lambda^2$ now says $P_i(L K_i R+M_0 K_i Q)=0$. For $i=2,3$ one has $P_i L K_i=0$ by the two alternating spatial matrices. Thus every column of $Q$ belongs to both $e_2\otimes E$ and $e_3\otimes E$, so $Q=0$.
3. At $i=1$ one has $K_1 F_0 z=0$. The two coefficient equations reduce to $M_0 K_1 R=-L K_1 F_0$ and $L K_1 R=0$ because each side already has zero first spatial block. Consequently $L M_0^{-1} L K_1 F_0=0$. The image of $K_1 F_0$ fills all transverse columns. Since $L$ is symmetric, annihilates the longitudinal columns and $M_0^{-1}>0$, this forces $L=0$.

Arbitrariness of $b$ gives $\theta=0$. This closes the reduction to (1) for any number of gauge pairs under the extra test. It also shows why reading the Hessian on a single plane is insufficient.

### 5.2. What remains to be supplied

R171 provides a possible route to such a comparison. It requires a reversible, momentum-preserving three-copy exchange with the appropriate local canonical response, two independent output variations and a closed energy account. In the affine active coordinates, equality of the input and output energy sums gives an identity between block diagonal Hessians related by the gate. Varying one input and taking an off-diagonal block on the output side gives $P^T\Delta H'' Q=0$ for two inverse blocks $P,Q$. Their invertibility forces constant active Hessian. Taking only transverse gauge variations then gives the condition above. This argument requires access on every indicated slice including nonzero passive backgrounds. We have not constructed that gate.

We take the scalar kinetic class and the **separation** of scalar derivatives from $V$ in (1) as inputs. The more general R170 matter classification permits mixed derivative terms outside this scope. Its all-load stability argument also starts with a calibrated flux. No such calibrated flux, unlimited load comparison or gravitational bracket is used in §§2–4. What replaces the flux input here is the independently testable first moment of a local density together with the specified matter class.

## 6. Exact checks and ways to fail

The [program](gauge.py) uses rational arithmetic. The reported radial residual is the maximum absolute entry of $K(n)X(n)K(n)$, and the dipole residual uses $[K_i U(n)-K(n)X_i]K(n)$ over the six directions in §3. These are algebraic diagnostics in the stated coordinates. They do not estimate measurement uncertainty.

**Two varying gauge pairs.** Take one scalar $a$, the scalar part of (4) and

```math
h=\begin{pmatrix}2&1&0\\1&2&0\\0&0&1\end{pmatrix},
\quad G=\begin{pmatrix}2&-1&0\\-1&2&0\\0&0&3\end{pmatrix},
\quad S(a)=\begin{pmatrix}I&R\\R&I+R^2\end{pmatrix},
\quad R=a\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
```

This $S$ is the Gram matrix of an invertible symplectic shear. The difference between $a=1/3$ and $a=0$ has full rank four. The squared frequencies are 2 and 6 at $(1,1,0)$ and $(1,-1,0)$. Every tested polarization gives the same answer for each covector. Imposing perpendicular coordinate axes by hand would miss the distinction.

**A hidden second speed.** In label order $(D_1,D_2,B_1,B_2)$ choose $S(a)=\mathrm{diag}(a,2,1/a,2)$ for $a>0$. The first pair couples to the scalar. The second is independent with $c=2$. Set $T(a)=\mathrm{diag}(a,1/2,1/a,1/2)$. The dipole residual vanishes even though the second pair has four times the squared speed. It carries one quarter its energy in the balance.

**A direct exclusion.** With one pair in units $G=I$, measure $M=I$ at one scalar value. This fixes $D=0$ by (12). If a second setting doubles only the electric cost, $S=\mathrm{diag}(2,1)$, then $SJS=2J$. No density of the required kind can pass. The dipole residual in the replay is one. An unknown local weighting cannot rescue this case.

**Lost information in a radial test.** Take $M=I+K_3/2$, $F=I-K_3/2$, $G=\mathrm{diag}(1,1,3/4)$. Both cost matrices are positive. On transverse slots the alternating volume with the third axis obeys

```math
v^T K_3 w = \frac{n_3}{n^T n}\,v^T K(n)w \qquad(v,w\in T_n).
```

Here $n^T n$ is numerical coordinate arithmetic in this example. Using $K(n)^2=(n^T n)I$ on that plane gives $K(n)X(n)K(n)=0$ for every $n$. But the vector dipole residual is one. Testing the component along each normal alone misses the failure.

**Lost information in a uniform medium.** Set $h=G=I$ and

```math
\begin{aligned}
S_0&=\mathrm{diag}(2,1/2,2,1/2),&
D&=\tfrac32\mathrm{diag}(-1,1,-1,1),\\
P(a)&=\begin{pmatrix}\cosh a&\sinh a\\\sinh a&\cosh a\end{pmatrix},&
Q(a)&=\mathrm{diag}(P(a),P(a)^{-1}),\quad S(a)=Q(a)^T S_0 Q(a).
\end{aligned}
```

$Q$ preserves $J$ and $D$. Thus $S(a)J[S(a)+D]=J$ at every frozen scalar value, and the correction $D$ is constant as required by (12). Yet (13) fails. At $a=0$, use the local jet $V=e_3\otimes f_4$, $\partial_1 V=e_2\otimes f_1$, other derivatives zero, with $f_j$ the label basis. It is divergence-free. The scalar variation $`V^T M'(0)K_1 C\,\partial_1 V`$ is exactly $15/4$. The whole jet can be scaled down by any positive factor, with this discrepancy scaling quadratically. A scalar variation of one sign localized around that point detects the failure. The two-setting version compares $a=0$ with $\cosh a=5/4$, $\sinh a=3/4$. The matrix $N$ changes even though all local squared speed ratios stay at $4$ and $1/4$.

**Finite tolerance.** Suppose the two matrices above were reported as $\widehat S_0,\widehat S_1$ in fixed calibrated label units, each within $\delta$ of the true matrix in spectral norm. If a balance exists, constancy of $N$ and $`\|J\|=1`$ imply

```math
\|\widehat S_1 J\widehat S_1-\widehat S_0 J\widehat S_0\|
\le 2\delta\big(\|\widehat S_0\|+\|\widehat S_1\|+\delta\big).
```

This follows by expanding the two products in their errors. The reported norms are bounded by 2 and 8 since the second $Q$ has norm 2. At $\delta=1/10$ the right side is at most $101/50$. A single entry on the left changes by $225/64$, already larger. These are constructed data. This tolerance applies after estimating the cost matrices with a fixed spatial calibration, and gives no error bound for extracting them from noisy box displacements.

**Why the cubic needs the second-order test.** Take three gauge pairs, $M_0=F_0=I$, $G=I$, and add the real part of the determinant of the three-by-three matrix with entries $D^i_a+\mathrm i B^i_a$ to the unit quadratic field energy. Here $\mathrm i^2=-1$ and $a$ labels the pair. For the candidate $\rho=H$ the coefficient of $\lambda$ in (14) vanishes on every one of the 18 basis loads for all three rows. The cubic is also invisible to the transverse Hessian comparison. For $z$ a unit first displacement in the first spatial direction, the second-order obstruction $L K_1 L$ has maximum absolute entry one off the first row block. The calculation in §5.1 explains why adjusting the higher derivatives of a stationary balance density cannot help.

## 7. A coupled nonlinear counterexample

Remove linear constitutive response at fixed scalars. In coordinates $G=I$, use one scalar with the scalar part of (4), and one gauge pair with this scalar-dependent Born–Infeld energy in unit field scales. Here $D$ is electric displacement, replacing the label correction symbol used above.

$$
a=e^\phi,\qquad W=R-1,\qquad
R=\sqrt{(1+a|D|^2)(1+|B|^2/a)-(D\cdot B)^2}.
$$

At fixed $\phi$, this is the ordinary Born–Infeld expression under reciprocal rescaling of $D,B$. Direct differentiation gives

$$
R W_D=(a+|B|^2)D-(D\cdot B)B,\quad
R W_B=(1/a+|D|^2)B-(D\cdot B)D .
$$

The determinant of these two linear combinations is $R^2$. Hence $W_D\times W_B=D\times B$ exactly. The energy current is the total momentum, so the balance holds with $\rho=H$ even when $\phi$ varies. The zero-flux constitutive Hessian has label block $\mathrm{diag}(a,1/a)$ and changes with full rank between distinct scalar values.

Now set $\phi=0$, $D=0$, $B=b e_3$ locally, $R=\sqrt{1+b^2}$. The two Hessian blocks are $\mathrm{diag}(R,R,1/R)$ and $\mathrm{diag}(1/R,1/R,1/R^3)$, with zero mixed block. For a wave covector $e_1$ the two transverse products both give $\omega^2=1/R^2$. At $b=3/4$ this is **16/25**, while the scalar gives one. Arbitrarily small nonzero $b$ also distinguishes them. This is an instantaneous principal calculation on a background, with no assumption that the uniform scalar stays stationary.

The broader subjects have precedents. Hehl and Obukhov recover a conformal metric from linear electrodynamics with a vacuum no-birefringence condition. [Their argument](https://arxiv.org/abs/gr-qc/0508024) uses a different input from (3). Mezincescu, Russo and Townsend analyze propagation about uniform backgrounds in nonlinear Hamiltonian electrodynamics, including Born–Infeld. [Their study](https://arxiv.org/abs/2311.04278) gives context for why two gauge polarizations can agree with each other while differing from a reference cone.

**Scope.** The result is a written classification and the [replay](gauge.txt) checks examples. It leaves open the physical realization of the apparatus, the field content, couplings, derivative interactions, charged sources, non-Abelian constraints, quantum dynamics and gravitation. A decisive test within this class would combine spatially varying scalar backgrounds, gauge cost measurements, vector balance and wave speeds in the same model. A mismatch at nonzero load could indicate nonlinear response even with exact energy balance.
