# When the measuring material loses stability

**Daniel John Murray · The Bounded Observer · R242 · Local dynamics and an obstruction**

[Guide](README.md) · [Independent calculations](tilt.py) · [Replay](tilt.txt)

A material can pass every light-cone sign test and still lose its ability to carry a wave. The partial projection proposed in R241 illustrates this sharply. Put a signal gradient across one of the material axes. There is a finite strength above which a material displacement and a signal disturbance amplify one another. This happens while the action is real, the kinetic matrix positive and the speed limit respected by every real characteristic.

**Every fixed partial coupling fails somewhere on the positive branch.** For the model below, even an analytic solution of the coupled Einstein and matter equations with a timelike clock can approach the failure from its stable side. The failure can occur at a finite, regular reading of that clock. The result puts a limit on this candidate action. It does not prove a limit for every possible dynamics of an observer.

## 1 · The law and the simplest falsifying preparation

Use signature $+---$. Let $X_i$ be two material scalars, $\psi_s$ two signal scalars and let $M=-\nabla X\cdot\nabla X$, $C=\nabla\psi\cdot\nabla\psi$, $J=\nabla X\cdot\nabla\psi$ denote the three two by two blocks of scalar products. The matter law is

```math
 K=\begin{pmatrix}M&-\sqrt\eta J\\-\sqrt\eta J^{\mathsf T}&TI-C\end{pmatrix},
 \qquad \mathcal L=-\frac a2{\rm tr}\,M-\sqrt{\det K},
 \qquad a,T>0,\quad 0\le\eta<1,\quad \lambda=1-\eta .
```

Require $K>0$ as a matrix. The vacuum transverse signal speed squared is $\lambda$. At an event use an orthonormal coframe $dt,dx,dy,dz$ and set

```math
 dX_1=L_1 dx,\quad dX_2=L_2 dy,\quad d\psi_1=q\,dx,\quad d\psi_2=0,
 \qquad L_i>0 .
```

These constant gradients also solve the matter equations on a fixed flat background. The energy at rest is

$$
 \mathcal U(L_1,q)=\frac a2(L_1^2+L_2^2)+L_1L_2 T\sqrt{1+x},
 \qquad x=\lambda q^2/T .
$$

Here $x$ in formulas for dimensionless load denotes a number, distinct from the coframe coordinate. A disturbance with spatial covector $dx$ changes $L_1$ and $q$ independently. Its two-field spatial energy matrix is

```math
 D^2\mathcal U=
 \begin{pmatrix}
 a & L_2\lambda q/\sqrt{1+x}\\
 L_2\lambda q/\sqrt{1+x} & L_1 L_2\lambda/(1+x)^{3/2}
 \end{pmatrix}.
```

The determinant has the sign of

$$
 \frac{aL_1}{TL_2}-x\sqrt{1+x}.
$$

For any finite stiffness and any positive vacuum transverse speed, the second term eventually wins. By contrast, $\det K=L_1^2L_2^2T^2(1+x)$ increases throughout. Each individual diagonal stiffness stays positive. It is coupling the two disturbances that overturns the sign.

Section 2 proves the kinetic sign. These gradients have zero time component, so the time–space cross term vanishes. A negative spatial eigenvalue then gives a negative generalized squared speed. For $a=T=L_1=L_2=1$, $\eta=1/2$ and $q=\sqrt2$, the unstable mode grows as $`\exp(0.19965587\,|k|\,t)`$ to the displayed precision. Its rate increases without bound at short wavelengths in this continuum action. A physical regulator or higher derivatives would change that extrapolation. At the first zero of a spatial eigenvalue, the zero-frequency mode of the usual first-order frequency reduction is defective.

The counterexample persists under small changes introducing four independent gradients. For instance, add $\epsilon dz$ to $d\psi_1$ and let $d\psi_2=\epsilon dt$. This produces a signal matrix of mixed signature. A nonreal root persists by continuity for sufficiently small $\epsilon$. Here and below a negative spatial energy direction of a static preparation is decisive because the mixed time–space term vanishes there. That inference needs care in a moving preparation.

## 2 · The exact test at every tilt

Choose material axes by rotations so that $dX_i=L_i dx^i$ with $x^1=x,x^2=y$. Such a material rest frame exists locally since $M>0$. The possible time directions still include boosts along $z$. Put

```math
 d\psi=t\,dt+Q\,d{\boldsymbol x}_{\perp}+z\,dz,\qquad
 W=TI-tt^{\mathsf T}+zz^{\mathsf T}+\lambda QQ^{\mathsf T},
 \qquad \rho=L_1L_2\sqrt{\det W}.
```

In this section $t,z$ as coefficients are two-component vectors. $Q$ contains arbitrary transverse signal gradients. $K>0$ is equivalent to $W>0$ with these material lengths. Choose $G$ with $GWG^{\mathsf T}=I$ and write $R=GQ$, $Z=Gz$. These transformations of field components use the positive quadratic forms of the hypothesized law.

Vary each gradient by its amplitude times the same covector $k$. Write $D_i$ for the four background gradients and $w_i$ for the four amplitudes. Define unit vectors $s_i$ by $(1,0)$ for the material and $(\sqrt\eta,\sqrt\lambda)$ for the signals. For any $F$ with $FKF^{\mathsf T}=I$, define two four by two matrices

```math
 B=F(w_i s_i)_i,\qquad Y=F((D_i\cdot k)s_i)_i .
```

The principal form of $-\sqrt{\det K}$ divided by $\rho$ is exactly

```math
 k^2\|B\|_F^2+
 {\rm tr}(B^{\mathsf T}B Y^{\mathsf T}Y)-2\det(B^{\mathsf T}Y).
```

Indeed $FK'F^{\mathsf T}=N=-(BY^{\mathsf T}+YB^{\mathsf T})$, $FK''F^{\mathsf T}=-2k^2 BB^{\mathsf T}$. The last two terms in the principal form sum to $`\mathrm{tr}(N^2)/2-(\mathrm{tr}\,N)^2/4`$. They sum to a nonnegative number because the quadratic form of $N$ vanishes on the kernel of $B^{\mathsf T}$. It has at most two positive and at most two negative eigenvalues. Cauchy–Schwarz applied to the sign of the trace gives the claim. Adding the linear material term preserves the positive time and nonnegative metric-null signs.

For a spatial covector $(p,r)$ with transverse pair $p$ and axial component $r$, set $w=(L_1 U_1,L_2 U_2,v_1,v_2)$, $V=Gv$. Whiten the rod rows by their lengths and subtract $\sqrt\eta Q$ times these new rows from the signals before applying $G$. Thus, up to a harmless overall sign on $Y$,

```math
 B=\begin{pmatrix}U&0\\ \sqrt\eta(V-RU)&\sqrt\lambda V\end{pmatrix},
 \qquad
 Y=\begin{pmatrix}p&0\\ \sqrt\eta rZ&\sqrt\lambda (Rp+rZ)\end{pmatrix}.
```

Substitution gives the negative spatial symbol divided by $\rho$ as the block matrix

```math
 \begin{pmatrix}A&-B_1^{\mathsf T}\\-B_1&D I\end{pmatrix}
```

on $(U,V)$, where $n^2=|p|^2+r^2$, $d=1-\eta|Z|^2$, $s=Rp+rZ$ and

```math
 \begin{aligned}
 A &=n^2 A_0 + r^2d(I+\eta R^{\mathsf T}R),\qquad
 A_0=\frac a\rho\,{\rm diag}(L_1^2,L_2^2),\\
 D &=\lambda |p|^2+r^2-|\lambda Rp+rZ|^2,\\
 B_1 &=\eta d r^2 R-\lambda sp^{\mathsf T}
       -\eta\lambda r[(Z\cdot s)I-sZ^{\mathsf T}+Zs^{\mathsf T}]R .
 \end{aligned}
```

**Exact spatial criterion in the specified frame.** Strict spatial energy holds in every direction if and only if

```math
 |t|^2<T,\qquad
 D A-B_1^{\mathsf T}B_1>0\quad\text{for every } |p|^2+r^2=1 .
```

For the first statement put $B_2=(\sqrt\lambda R,Z)$. Then $D$ is the quadratic form of $I-B_2^{\mathsf T}B_2$ on $(\sqrt\lambda p,r)$. Its positivity is equivalent to positivity of $I-B_2B_2^{\mathsf T}=G(TI-tt^{\mathsf T})G^{\mathsf T}$. The second test is elimination of the $V$ block. It involves a two by two matrix of homogeneous quartics on the sphere, so it tests arbitrary loading without a perturbative expansion. The [script](tilt.py) checks the reduction directly against the original symbol.

Strict spatial energy and the positive time matrix suffice for a regular system of frozen waves. For a symmetric polynomial $A_t\omega^2+2B_t\omega-C_s$ with $A_t,C_s>0$, the generalized symmetric eigenproblem has blocks $(-2B_t,C_s;C_s,0)$ against $\mathrm{diag}(A_t,C_s)$. It gives real frequencies, complete modes and uniform control over the compact sphere at fixed strictly stable data. Timelike positivity excludes characteristic speeds outside the light cone. This is a local principal-part result.

## 3 · Sharp thresholds and observables

When $z=0$ the full spatial matrix is the sum of its transverse and axial evaluations. The pure axial block is strictly positive for $`|t|^2<T`$ since its rod complement at $r=1$ is $A_0+I+\eta\lambda R^{\mathsf T}R$. For a transverse unit vector $p$ put $\gamma=\lambda|Rp|^2$. Eliminating the signal gives $A_0-\gamma pp^{\mathsf T}/(1-\gamma)$. Thus the exact second test becomes

$$
 \gamma(1+p^{\mathsf T}A_0^{-1}p)<1
 \quad\text{for every unit transverse }p .
$$

For the static case $t=z=0$ and equal stretches $L_1=L_2$, take the two singular values $q_1\ge q_2$ of $Q$ and write $x_i=\lambda q_i^2/T$. Maximizing the left side yields the sharp condition

```math
 \boxed{x_1\sqrt{(1+x_1)(1+x_2)}<a/T}.
```

For $q_2=0$ this exactly recovers §1. If a material must carry every static tilt with $q_1\le q_{\max}$, including equal singular values at the maximum, then $`x_{\max}(1+x_{\max})<a/T`$ is necessary and sufficient under equal stretches. Hence any such positive guaranteed range imposes

$$
 c_\perp^2=\lambda<\frac{T}{2q_{\max}^2}\left(\sqrt{1+4a/T}-1\right).
$$

This selects an interval of couplings. Demanding all finite tilts rules out every $\lambda>0$, while $\lambda=0$ already has a zero transverse signal stiffness at vacuum.

For the one-axis tilt in §1 the failure is visible before it happens. Normalize the two active perturbations to $U_1,V_1$ as in §2 and set $\alpha=a L_1^2/\rho$, $\tau=q/\sqrt{T+\lambda q^2}$. For a wave along the tilt the active kinetic and spatial energy matrices are

```math
 A_t=\begin{pmatrix}\alpha+1+\eta\tau^2&-\eta\tau\\-\eta\tau&1\end{pmatrix},
 \qquad
 C_s=\begin{pmatrix}\alpha&\lambda\tau\\\lambda\tau&\lambda(1-\lambda\tau^2)\end{pmatrix}.
```

They follow from the same determinant variation. These two active polarizations decouple from the other two. The product of their squared speeds equals $\det C_s/\det A_t$. It tends to zero as the threshold is approached. The blank transverse rod speed squared for equal stretches is $d_{\rm rod}=a/(a+T)$, obtained by setting $q=0$. Thus a one-axis tilt scan with equal stretches should see a soft mode at the unique positive solution of

```math
 x_*\sqrt{1+x_*}=d_{\rm rod}/(1-d_{\rm rod}),\qquad
 x_* = c_\perp^2 q_*^2/T .
```

The dimensionless prediction needs calibrated signal gradients in tension units. It is a proposed measurement on the model.

## 4 · Tests that can mislead

**A genuinely bad oblique direction.** When $z\ne0$ it is unsafe to check only the two pure sectors. Set

$$
 T=L_1=L_2=1,\quad\eta=1/2,\quad t=0,\quad
 Q=\mathrm{diag}(1,0),\quad z=(1,0),\quad a=\sqrt{5/2}/3 .
$$

Here $A_0=I/3$. The transverse criterion of §3 remains exact for the transverse sector alone and $\gamma\le1/5$. The pure axial sector also passes. At $p=0,r=1$ its rod complement is $A_0+dI+\eta\lambda R^{\mathsf T}R$, as follows by substitution in §2. But take $p=(1,0)$, $r=1/3$, $U=(1,0)$ and $v=(-2,0)$. The normalized negative spatial symbol is **$-38/675$**. This static background has an imaginary frequency.

**A misleading observer velocity.** In vacuum take a transverse signal with speed $c=\sqrt{1-\eta}<1$. In coordinates boosted at speed $u>c$ along the wave normal, the signal polynomial is proportional to $(\omega-u k)^2-c^2(k-u\omega)^2$. Its sign at zero frequency is positive, yet both speeds $(u\pm c)/(1\pm uc)$ are real. Failure of strict spatial energy in one frame can mean that the observer has overtaken a slower wave.

By contrast, no boost can repair an actual nonreal root for the examples above. The determinant of the principal matrix is a real homogeneous polynomial, positive on the entire connected future metric-timelike cone by §2. Hyperbolicity in one direction implies hyperbolicity in every direction of its connected nonzero component. See [Harvey and Lawson, Corollary 2.7 and Theorem 2.9](https://arxiv.org/pdf/0912.5220). If any future metric-timelike evolution worked, the original rest time would also have only real roots. This contradicts the explicitly negative squared frequency.

## 5 · Can the coupled dynamics actually reach the failure?

Here is a local construction in the Einstein theory with the same material, including a clock. It establishes a loss of hyperbolicity along a regular analytic solution. Analytic continuation past the threshold gives no well-posed evolution for general data.

Use $8\pi G=1$, $T=1$, and a free scalar clock $Y$ with Lagrangian $(\nabla Y)^2/2$. Work in Gaussian time coordinates $ds^2=dt^2-\gamma_{ij}dx^i dx^j$, now writing $x$ for the spatial coordinate. For the chosen $\lambda>0,a>0$ let $`q_*>0`$ solve $`x_*\sqrt{1+x_*}=a`$, $`x_*=\lambda q_*^2`$. Put the crossing event at $t=x=0$. On the initial slice $t=0$ prescribe

```math
 \begin{aligned}
 \gamma_{ij}&=e^{2h(x)}\delta_{ij},\qquad
 -\tfrac12\partial_t\gamma_{ij}=H(x)\gamma_{ij},\\
 X_1&=x,\quad X_2=y,\quad \partial_t X_i=0,\\
 \psi_1&=q_* x,\quad \partial_t\psi_1=\kappa x,\qquad
 \psi_2=\partial_t\psi_2=0,\qquad
 Y=0,\quad \partial_tY=u_0 ,
 \end{aligned}
```

where $\kappa,u_0>0$. The conformal initial metric is a choice of data, and the geometry evolves. Put $s=e^{-h}$, $w=\kappa x$, $`W_1=1+\lambda s^2 q_*^2-w^2`$. Varying the action with respect to the metric yields the required constraint sources

```math
 E=T_{00}=a s^2+\frac{s^2(1+\lambda s^2 q_*^2)}{\sqrt{W_1}}+\frac{u_0^2}2,
 \qquad
 P=T_{0x}=\frac{\lambda s^2 q_* w}{\sqrt{W_1}} .
```

Indeed the derivative contribution to the stress is the sum of the canonical material and clock terms and $`\sqrt{\det K}\sum_{ij}(K^{-1})_{ij}(s_i\cdot s_j) D_i\otimes D_j`$ in the notation of §2. Subtract the total Lagrangian times the metric. The other two momentum components vanish.

The Einstein constraints are ordinary differential equations. With the convention $R_{\mu\nu}=\partial_\lambda\Gamma^\lambda_{\mu\nu}-\partial_\nu\Gamma^\lambda_{\mu\lambda}+\cdots$ the normal component is $2G_{00}=e^{-2h}(-4h''-2h'^2)+6H^2$ and $G_{0x}=2H'$. Thus solve

$$
 H'=P/2,\qquad h''=(6H^2-2E)e^{2h}/4-(h')^2/2,
 \qquad h(0)=h'(0)=H(0)=0 .
$$

The right sides are analytic near the center. The unique local solution has $h,H$ even and $O(x^2)$. [The replay](tilt.py) checks the constraint tensor directly along an illustrative slice with $`\eta=1/2,q_*=1,\kappa=1/4,u_0=0.4`$.

For completeness, the local existence statement uses [the Cauchy–Kowalevski theorem](https://doi.org/10.1515/crll.1875.80.1). In Gaussian coordinates the spatial trace-reversed Einstein equations solve for $\partial_t^2\gamma_{ij}$ since each spatial Ricci component has leading time term $\partial_t^2\gamma_{ij}/2$. Stress uses only first derivatives. The matter equations solve for all second time derivatives by §2 and the canonical clock term, with at most first derivatives of the metric. The coefficients are analytic on the positive branch. This gives a local analytic solution with the displayed data. To check constraint propagation, let $F_{\mu\nu}=G_{\mu\nu}-T_{\mu\nu}$. The spatial trace-reversed equations imply $F_{ij}=\gamma_{ij}F_{00}$. Stress conservation follows from the scalar equations. Then $\nabla^\mu F_{\mu\nu}=0$ is a homogeneous first-order system solved for the time derivatives of $F_{0\nu}$. Analytic uniqueness with zero data makes all constraints vanish.

The solution preserves translations in $y,z$ combined with the corresponding shift of $X_2$. Reflection of $y$ combined with $X_2\mapsto-X_2$ and reflection of $z$ keep the metric diagonal and $X_2=y$. The reflection $x\mapsto-x$ combined with sign flips of $X_1,\psi_1$ makes these two fields odd in $x$. These symmetries follow by analytic uniqueness. Thus on $x=0$ the four material and signal gradients are instantaneously static at every nearby time. In an orthonormal coframe they have the form of §1, with

```math
 L_1(t)=1+O(t^2),\qquad L_2(t)=1+O(t^2),\qquad
 q(t)=q_*+\kappa t+O(t^2).
```

This uses the vanishing initial extrinsic curvature at the center. The clock remains timelike by continuity and $Y(t,0)=u_0t+O(t^2)$. The derivative at zero of the §1 stability margin is

```math
 -2\lambda q_*\kappa\left(\sqrt{1+x_*}+\frac{x_*}{2\sqrt{1+x_*}}\right)<0 .
```

The unstable side therefore occurs for small positive proper time. The matter principal symbol is unaffected by the clock. In a wave gauge for the metric the coupled principal blocks are separate since the stress uses only first derivatives and the matter equations use at most first metric derivatives. The bad matter characteristic cannot be removed by the metric principal part.

**There is a strictly stable incoming region.** For small negative $t$ and $|x|\le 2|t|$, the spatial gradients in the orthonormal frame differ from the static reference $L_i=1$, $`q=q_*+\kappa t`$ by $O(t^2)$ uniformly. This follows by Taylor expansion using the data and metric derivatives at the origin. The time components of the material and signal gradients are $O(|t|)$. Their contribution to the spatial symbol is quadratic, since it uses spacetime contractions and the probe is purely spatial in this frame. Hence the actual spatial matrix differs from the static one by $O(t^2)$ uniformly on the unit sphere. The static minimum stiffness is bounded below by a positive constant times $|t|$. To see this, use §3 with the pure transverse complement $A_0-\gamma pp^{\mathsf T}/(1-\gamma)$. Its smallest eigenvalue over $p$ is $a/\sqrt{1+x_1}-x_1$ with $`x_1=\lambda(q_*+\kappa t)^2`$. It has a simple zero. The eliminated signal block stays positive and the triangular change of amplitudes is uniformly bounded with bounded inverse. The axial part has a fixed positive margin. This proves strict stability in the incoming region. The region contains the local past metric light cone close enough to the origin since the metric equals the Minkowski metric there in the stated coordinates.

The construction gives stable earlier slices of a local solution, a regular threshold and complex frequencies immediately beyond. It is not a numerical integration through an ill-posed region, a genericity claim, or a global cosmology.

## 6 · Why simply changing the scalar function may fail

The one-axis argument extends beyond the determinant. Hold $L_2$ fixed and write $L=L_1>0$. Suppose the static energy is $U(L,q)=A(L)+L f(q)$ with $`0<A''(L)<\infty`$, $f'(0)=0$ and $f''(0)>0$. Strict spatial positivity for every positive $q$ at this fixed $L$ would imply

$$
 f''(q)>\frac{f'(q)^2}{L A''(L)} .
$$

Pick any small $q_0>0$ with $f'(q_0)>0$. Then $(1/f')'<-1/(L A''(L))$, impossible with a finite positive derivative through $q_0+LA''(L)/f'(q_0)$. The action must lose the test or end its admissible range by then. A nonlinear choice of $f$ alone cannot give both strict stability and unlimited tilt in this factorized class.

There is also a weaker argument allowing arbitrary strain dependence. Suppose $U$ is jointly convex in $(L,q)$ for every $L>0$ and all real $q$, as required by even nonnegative spatial energy in this two-field test. Assume its limit as $L\downarrow0$ at every fixed $q$ is a common finite constant. This holds if signal energy per material element stays finite at each fixed tilt as the material density vanishes and all residual energy is independent of the signal. For $0<\theta<1$ write $(L,q)$ as a convex combination of $(\epsilon,q/\theta)$ and $((L-\theta\epsilon)/(1-\theta),0)$ with weights $\theta,1-\theta$. Let $\epsilon\downarrow0$ first, then $\theta\downarrow0$. Convexity gives $U(L,q)\le U(L,0)$. A convex function on the whole real $q$ line bounded above must be constant. This contradicts positive vacuum signal stiffness.

The alternatives have different physical meanings. The admissible gradients or strains may have a genuine boundary, other degrees of freedom or shorter scales may intervene, or the signal may retain energy even as the material vanishes. Local cone agreement and a functioning observer in a limited range do not decide between these possibilities.

[Calculation](tilt.py) · [Transcript](tilt.txt). The script checks numerical and algebraic consequences. The universal sign and local evolution arguments are analytical and remain open to independent review.
