# A single matter clock rules out a hidden circulating current

**R175 · Scalar matter and the gravitational constraint** · [Guide](README.md) · [Exact checks](curl.py) · [Record](curl.txt)

An unseen flow can cross one side of a cell and leave through the other without accumulating anywhere. A clock that only tests the net accumulation might miss it.

For the gravitational branch specified below, there is an exact answer. With nonzero gravitational kinetic coefficient, **one fixed lapse or one unit-rate reading of the scalar field values is sufficient** to exclude every such circulation. Even a singular matter kinetic matrix is allowed. In contrast, a rate depending on spatial gradients can hide a current in a regular, locally convex Hamiltonian. The difference is in the clock rule. Every test here ranges over an open family of admissible initial data. A single observed motion would be insufficient.

## 1. Premises and the possible currents

On a three-dimensional oriented metric slice use the scalar-curvature constraint per volume $R+f=0$, metric momentum per volume $u$, scalar fields $\phi^A$ with momenta per volume $q_A$, and $k_i^A=\partial_i\phi^A$. In an orthonormal frame assume the split

$$
 f=-\gamma\left(\mathrm{tr}(u^2)-\tfrac12(\mathrm{tr}u)^2\right)
    -\tfrac12 b(\phi)\mathrm{tr}u + m(\phi,q,k)
$$

with constant $\gamma$. In the notation of R174 this is $a=-2\gamma$. The argument here starts **after** this split. The usual momentum constraint is $2\nabla_i u^{ij}=\sum_A q_A k^{Aj}$. Put $\beta=db$ in field space, $v=m_q$, $l_i=m_{k_i}$. A dot between field columns below is contraction over the field index. The on-constraint current and the first-order preservation test are

$$
 F_i=v\cdot l_i+(\beta-\gamma q)\cdot k_i,\qquad
 \nabla_i(N^2 F^i)=0. \tag{1}
$$

Indeed the trace-reversed metric derivative is $-2\gamma u+bI$. Its divergence supplies the second term in $F$. Integrating the scalar bracket against arbitrary test smearings gives $`2\,dN(F)+N\,\mathrm{div}F=0`$, equivalent to (1) for nonzero $N$. Here $F$ denotes the current called $J$ in R174.

Assume a smooth nonzero local scalar $N=N(\phi,q,k)$ and smooth spatially covariant $m$. Require (1) for arbitrary first derivatives of $q$ and arbitrary symmetric Hessians of $\phi$ on admissible local initial data. Work on open coordinate patches. In particular the derivatives are allowed to vary independently even if the *lapse* is prescribed. A rule that selects just a subset of data calls for a separate test.

The same analysis covers $N=N(u,\phi,q,k)$ where the divergence-free variations of the first derivatives of $u$ are available. Wherever $F\ne0$ vary $\nabla_i u$ by $n_i tt^T$ with $n\cdot t=0$. Equation (1) requires $(F\cdot n)N_u[tt^T]=0$. For each $t$ not parallel to $F$ choose $n$ with $F\cdot n\ne0$. Continuity and polarization give $N_u=0$ there. At zeros of $F$, the product $N^2 F$ is already independent of $u$.

Write $C=N^2F$. Varying the momentum derivatives first shows $C_q=0$. Independent field Hessians give

$$
 \frac{\partial C^i}{\partial k_j^A}=-\frac{\partial C^j}{\partial k_i^A}.
$$

In every higher derivative the output index alternates with each differentiated spatial index by commuting partial derivatives. A third derivative thus alternates in four spatial slots and vanishes. Hence $C$ is at most quadratic in $k$, even locally on a patch away from zero gradients. Proper rotations forbid the constant vector term and the linear term, which would require an invariant skew matrix. The remaining alternating three-index tensor is a multiple of the volume symbol. Thus, using $k^A$ for a spatial gradient and $k_i$ for all field components in one direction,

```math
 C=\tfrac12\sum_{A,B}\Omega_{AB}(\phi)\, k^A\times k^B,\qquad
 \Omega_{AB}=-\Omega_{BA},\qquad d\Omega=0.                        \tag{2}
```

The last relation follows by collecting independent triple products in the divergence. Conversely it suffices since all Hessian terms cancel. In differential form language the flux through a surface is the pullback of a closed two-form on field space. No topological assumption is needed. Even a locally exact two-form can give nonzero flux on an open surface.

## 2. A Hamiltonian restriction on the curl

At fixed field values and metric define the differential operators

$$
 X_i=l_i\cdot\partial_q+v\cdot\partial_{k_i}.
$$

Commutation of mixed partial derivatives gives

$$
 X_i v=\partial_q F_i+\gamma k_i,\qquad
 X_i l_j=\partial_{k_j}F_i-(\beta-\gamma q)\delta_{ij}.
$$

Substitution into the derivative of $F_j$ gives
$$
 X_i F_j-X_j F_i=\gamma(k_i\cdot l_j-k_j\cdot l_i)=0.              \tag{3}
$$
The final equality is exactly infinitesimal rotation invariance of $m$ at fixed $\phi,q$. No inverse kinetic matrix is needed. Define $U_j=\Omega(v,k_j)$ and $W=N^{-2}$. Since $X_i$ fixes $\phi$,

$$
 X_i C=e_i\times U,\qquad
 (XW)\times C=2W U.                                                \tag{4}
$$

Here $XW$ has components $X_iW$. The second relation follows from $F=WC$ and (3), using $\sum_i e_i\times(e_i\times U)=-2U$.

Assume $C\ne0$ at a point. For a **fixed** direction $d$ perpendicular to $C$ there, write $X_d=\sum_i d_i X_i$. Since $C_q=0$, at that point

$$
 X_d v=\gamma\sum_i d_i k_i,\qquad X_d U=\gamma C\times d,\qquad
 X_d C=d\times U.                                                 \tag{5}
$$

For instance $X_d U_j=\gamma\Omega(\sum_i d_i k_i,k_j)+d_j\Omega(v,v)$. One may select $d$ at the point and keep it constant when differentiating. No derivative of the perpendicularity condition is used.

### One constant rate

If $N=N(\phi)$, then $XW=0$, so $U=0$ on the open set. Its derivative in (5) is nonzero when $\gamma\ne0$ and $d$ is nonzero and perpendicular to $C$. This contradiction proves $F=0$.

### One unit-rate material reading

Take a fixed scalar reading $T(\phi)$, $t=dT$, $s=t\cdot v\ne0$, and $K_i=t\cdot k_i$. At zero shift the reading runs at unit rate for $N=1/s$. This is a rule for advancing each point from its current reading. It places no requirement that $T$ be spatially constant. Set $W=s^2$. Then

$$
 X_i s=(t\cdot\partial_q W) C_i+\gamma K_i,\qquad
 s U=\gamma K\times C.                                           \tag{6}
$$

The second equation follows from (4). Choose $d\ne0$ perpendicular to both $K$ and $C$. Such a direction always exists in three dimensions. By (6), $d\times U=0$ even when $K\times C=0$. At this point $X_d s=0$, $X_d C=0$, $X_d K=s d$. Differentiate the **identity** $sU=\gamma K\times C$ along $X_d$. Equation (5) yields

```math
 s\gamma\, C\times d=s\gamma\, d\times C .
```

The two sides are nonzero and opposite for $\gamma\ne0$. Therefore no such point exists. **One running material reading forces $F=0$.** This uses the specified unit-rate rule on a neighborhood of preparations. If a freely chosen lapse merely lets $T$ increase at some positive speed, equation (6) need not hold.

A unit *coordinate* rate with freely adjusted spatial shift can also evade this test. The [oriented example in Freedom §8](Freedom.md) has $N=w$, $v^0=w$ and a compensating shift. In the zero-shift test it would require $N=1/w$. This distinction concerns the rate prescription on the same initial data. Spatial transport by itself preserves a vanishing constraint.

## 3. Other exclusions and the zero coefficient

* For $\gamma=0$, either reading above gives $U=0$. If $m_{qq}$ is invertible on the patch, varying $q$ makes $v$ range over an open set. Thus $\Omega(v,k_j)=0$ for independent open sets of $v,k$, forcing $\Omega=0$. Singular matter can evade this. Set $b=b(\phi^1)$ and $m=q_1+\det(k^1,k^2,k^3)-b'|k^1|^2/2$. Then $N=1=1/v^1$ gives $F=k^2\times k^3$. This case lacks the quadratic gravitational kinetic term.
* With regular $m_{qq}$, even a general nonzero rule $N=N(\phi,v)$ works. From (3)–(4) one obtains $2WU=\gamma L\times C$ with $L_i=W_v\cdot k_i$, since the extra term proportional to $C$ in $XW$ drops out. Holding $v$ fixed and varying $k$ gives a polynomial identity with homogeneous degrees one and three. Thus $U=0$ and $\Omega=0$.
* If an open neighborhood around **zero gradients** is accessible with $m,N$ smooth and $N$ nonzero there, (4) gives $U=O(|k|^2)$. Its linear part requires $`\Omega(v(\phi,q,0),\,\cdot\,)=0`$ for every tested $q$. A nonsingular homogeneous momentum Hessian suffices to rule out the curl, as does a span of homogeneous velocities of codimension at most one. A skew form with a kernel this large must vanish. This conclusion holds at the corresponding field values.
* With at most two scalars the spatial vectors $l_i$ for each label lie in the span of the gradients. To see this on independent gradients, variations of the two columns perpendicular to their plane are infinitesimal rotations. Rotation invariance makes the derivative vanish in those directions. Thus $F$ is in their plane while (2) is perpendicular to it. Continuity covers dependent gradients.
* Ordinary spatial inversion of true scalar fields gives $F(\phi,q,-k)=-F(\phi,q,k)$ for an inversion-invariant Hamiltonian. Equation (2) is even in $k$. If both preparations belong to the same coefficient domain and $N$ is real nonzero, they cannot agree up to the positive factor $W$ unless $C=0$. Time reversal gives the same contradiction on a connected momentum domain containing both signs, with $b$ constant and $m$ even in $q$. For $\gamma\ne0$ one can instead test this evenness in the translated momentum $q'=q-\beta/\gamma$, for which the $\beta$ term in (1) disappears. One cannot use these arguments across disconnected charts with unrelated coefficients, or for field labels that themselves reverse without accounting for that action.

## 4. An exact exception with a gradient-dependent rate

Here is a regular counterexample on a patch with three independent spatial gradients. Choose $\gamma=1$, $b=0$, and use a local Legendre transform
$$
 q=\mathcal L_v,\qquad m=q\cdot v-\mathcal L,\qquad
 B_i=\sum_A\left(v^A\partial_{k_i^A}+k_i^A\partial_{v^A}\right).
$$
Then $m_q=v$, $m_{k_i}=-\mathcal L_{k_i}$, and $F_i=-B_i\mathcal L$. The operators $B_i$ annihilate the matrix $G_{AB}=k^A\cdot k^B-v^Av^B$.

Write $a=k^1$, $d=k^2$, $c=k^3$ and
$$
 P=a\times d,\qquad \rho=|P|,\qquad z=c\cdot P>0.
$$
Here $d$ names the second gradient. Assume that the leading two-by-two block of $G$ is invertible. Set $(\alpha,\delta)^T=G_{1:2,1:2}^{-1}(G_{13},G_{23})^T$ and
$$
 w=v^3-\alpha v^1-\delta v^2,\quad
 p=c-\alpha a-\delta d,\quad y=w/\rho .
$$

Let $g$ be the vector in the plane of $a,d$ satisfying $a\cdot g=v^1$, $d\cdot g=v^2$. Then $a\cdot p=v^1w$ and $d\cdot p=v^2w$ by the defining two-by-two equations. Consequently $p=w g+zP/\rho^2$. Differentiating $\rho^2=(a\cdot a)(d\cdot d)-(a\cdot d)^2$ gives $B_i\rho=\rho g_i$. The coefficients $\alpha,\delta$ are invariant under $B_i$, so $B_i w=p_i$. This proves
$$
 B_i y=\frac{z P_i}{\rho^3}.                                       \tag{7}
$$

For $\lambda>0$ choose
$$
 \mathcal L=\tfrac12\sum_A\left((v^A)^2-|k^A|^2\right)-\lambda y,\qquad
 N^2=\rho^3/z .
$$

The ordinary quadratic piece is annihilated by $B_i$. Hence

```math
 F=\lambda\,zP/\rho^3\ne0,\qquad N^2F=\lambda\,a\times d,\qquad
 \mathrm{div}(N^2F)=0.
```

This is an identity on a whole open chart, including nonuniform gradients. The divergence of the cross product vanishes on any oriented metric slice, since its flux form is $d\phi^1\wedge d\phi^2$. Thus one gradient-dependent lapse preserves the constraint to first order on every allowed datum there. At $v=0$ the correction $y$ is odd in $v$ and vanishes for all gradients. Consequently $\mathcal L_{vv}=I$ and $\mathcal L_{kk}=-I$ there. The Legendre transform exists locally and $m$ is strictly convex near that point. Indeed
$$
 \delta^2m=(\delta q-\mathcal L_{vk}\delta k)^T
       \mathcal L_{vv}^{-1}(\delta q-\mathcal L_{vk}\delta k)
       -\delta k^T\mathcal L_{kk}\delta k .
$$
The counterexample needs neither a singular kinetic matrix nor a negative quadratic material energy in this convention. It does require a restricted chart. The lapse formula fails at a collapsed spatial frame. Also the term linear in $y$ is odd in velocity. The regularity and symmetry exclusions of §3 are therefore respected.

For a concrete point take $a=e_1,d=e_2,c=e_3$, $\lambda=1$, $v=0$. Then $q=-e_3$ in label coordinates, $F=e_3$ in space and $N=1$. In a normal frame set only $\partial_3^2\phi^3=1$ among the field Hessians. At the mark $\mathrm{div}F=1$ but $\mathrm{div}(N^2F)=0$. This test distinguishes a rate equal to one at the point from a rate constant around it.

### How large is the exception?

For exactly three independent labels any nonzero two-form can at fixed $\phi$ be written $`\lambda\,d\phi^1\wedge d\phi^2`$ in a linear field basis at that point. No derivatives of the basis are needed in this step. On the regular chart above, $\mathcal L$ depends locally on $(G,v)$ at fixed $\phi$, because $G+vv^T$ is the spatial Gram matrix, determining an oriented triple up to a proper rotation. At fixed $G$ the $B_i$ span all three $v$ directions by independence of the spatial gradients. Equations (2) and (7) require

```math
 d_v\mathcal L\big|_G=-\frac{\lambda\rho^3}{N^2 z}\, d_v y\big|_G .
```

The last differential is nonzero. Locally every solution has the form

```math
 \mathcal L=\ell(\phi,G,y),\qquad N^2=-\frac{\lambda\rho^3}{z\,\ell_y}.
```

Conversely these formulas work wherever the Legendre transform exists, the lapse is positive and the two-form on field space is closed. Even momentum dependence of the lapse can occur. Add $\epsilon y^2$ to the example with small $\epsilon$. The factor $N^2$ is multiplied by $\lambda/(\lambda-2\epsilon y)$, with a nonzero velocity derivative at the reference point when $\epsilon\ne0$. This classification is local to the stated regular three-label chart.

## 5. Does a change of canonical variables erase it?

The weighted current can circulate with no divergence, yet its bracket with arbitrary lapse choices is detectable. If $N$ passes and one replaces it by $rN$, the weighted divergence becomes $`2r\,dr(C)`$. The example fails whenever $dr(P)\ne0$ at a tested point. In particular it has a nonzero scalar-constraint bracket on the constraint surface for suitable test smearings. One may localize a test where the residual has definite sign.

This property cannot result from a canonical transformation of a system whose complete constraints are first class, followed by an invertible regular recombination of those same constraints. The transformation preserves brackets, and derivatives of the recombination coefficients multiply constraints vanishing on the surface. An apparent spatial boundary term for a **constant** smearing can therefore still matter for the local constraint. The argument leaves open changes of the theory, including extra fields, extra constraints or a gauge fixing before comparison.

In the regular example the quadratic gravitational kinetic term is unchanged. What fails is the universal identification of the matter flux with the momentum term under all local choices of time. There is no claim of well-posed global evolution, an experimental realization, or consistency with any independently imposed energy calibration.

## 6. Reproduction

[The standard-library calculation](curl.py) differentiates the displayed Lagrangian in rational arithmetic, including its two-by-two projection. It compares independent partial derivatives with the boost derivative and the spatial divergence for 120 assigned preparations. A relative lapse tilt exposes the circulation in all 120 cases. It also checks a momentum-dependent variant, the zero-coefficient example and opposite directional derivatives in the material-clock contradiction. [Saved output](curl.txt) lists counts. These computations check algebraic examples. The local field and general exclusion arguments above are written proofs.
