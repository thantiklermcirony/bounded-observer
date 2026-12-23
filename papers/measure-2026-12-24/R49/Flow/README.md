# How fast can two conserved currents move relative to each other?

**R49 · Local matter action, acoustic modes and a counterflow test**  
[Exact checks and numerical diagnostic](check.py) · [Results](results.txt)

A balanced clock can keep precisely the same time in materials whose disturbances behave very differently. Here each component can move separately. The material with the smallest composition curvature in the quadratic family loses a sound mode at zero drift. Even when both sounds travel below light speed together, a sufficiently large relative speed can destabilize the mixture.

**Selection within this action.** Require causal, strongly hyperbolic propagation at every pair of positive proper densities and every subluminal relative velocity in three spatial dimensions. Within the specified family this picks $\eta=3$, exactly the case with no direct cross term in the material energy. The requirement concerns the local principal equations at each state. There is no single uniform positive margin as density vanishes or a velocity approaches light speed. Allowing dependence on the scalar product of the two currents, changing the state space or restricting the permitted drift changes the problem.

## 1. Local law

Use $c=\hbar=1$, signature $-+++$ and the gravitational action $`K\int\sqrt{-g}(R-2\Lambda)\,d^4x`$, $K>0$, $\Lambda=3H_0^2$, $H_0>0$. For each $i=0,1$ take a future timelike current density of weight one and a compact phase $\ell_i$ of period $2\pi$. Write

```math
 J_i^\mu=\sqrt{-g}\,n_i u_i^\mu,\qquad
 n_i=\frac{\sqrt{-g_{\mu\nu}J_i^\mu J_i^\nu}}{\sqrt{-g}},
 \qquad u_i^\mu u_{i\mu}=-1,\quad r_i=\frac{n_i}{K H_0}.
```

Keep both $r_i>0$. Set $z=r_0+r_1$, $q=(r_1-r_0)/2$, $x=r_1/z$, and choose

```math
 \begin{aligned}
 S_m&=\int\left[\sum_i J_i^\mu\partial_\mu\ell_i-\sqrt{-g}\,\rho\right]d^4x,\\
 f&=\rho/(6K H_0^2)=2z+(z+q)^2+\eta q^2,\qquad \eta\ge0.
 \end{aligned}
```

In these units $K$ has dimension length$`^{-2}`$, $n_i$ length$`^{-3}`$ and $\rho$ length$`^{-4}`$. This is an irrotational version of a variational current theory. The independent norms enter the energy. There is no explicit dependence on $u_0\cdot u_1$, no conversion of species and no dissipation. The scalar $\rho$ is the energy density in the common rest frame when one exists. In relative flow an observer must contract the stress tensor with their velocity.

The construction uses the current variation of [Brown (1993)](https://arxiv.org/abs/gr-qc/9304026). For context on stability of relativistic mixtures see [Gavassino (2022)](https://arxiv.org/abs/2202.06760). The dispersion equation below is the density-coupled case of [Samuelsson and colleagues, equation (58)](https://arxiv.org/abs/0906.4002). We give the argument explicitly for the present action.

Let $A$ be the dimensionless Hessian of $f$ in $(r_0,r_1)$, $m_i=\partial_{r_i}f$ and $\mu_i=\partial_{n_i}\rho$. Then

```math
 A=\tfrac12\begin{pmatrix}1+\eta&3-\eta\\3-\eta&9+\eta\end{pmatrix},
 \quad \det A=4\eta,\quad m_i=2+(A r)_i,\quad \mu_i=6H_0m_i .
```

The equations from $\ell_i$ and $J_i$ are
$$
 \nabla_\mu(n_i u_i^\mu)=0,\qquad
 \partial_\mu\ell_i=-\mu_i u_{i\mu} .
$$
Indeed $\partial n_i/\partial J_i^\mu=-u_{i\mu}/\sqrt{-g}$. At fixed $J_i$ the inverse-metric derivative of $n_i$ is $n_i(g_{\mu\nu}+u_{i\mu}u_{i\nu})/2$, giving
$$
 T_{\mu\nu}=\sum_i n_i\mu_i u_{i\mu}u_{i\nu}+\Psi g_{\mu\nu},
 \qquad \Psi=\sum_i n_i\mu_i-\rho=6KH_0^2[(z+q)^2+\eta q^2].
$$
At common velocity the pressure is $\Psi$ and $0\le\Psi<\rho$. Individual currents are conserved. A subregion can change composition when the currents cross its boundary at different rates. This is the local freedom absent from a single velocity carrying a passively advected label. It supplies neither chemical equilibrium nor a mechanism to erase a relative phase.

## 2. Homogeneous clock

On flat expanding FLRW take $u_0=u_1$ comoving. In a comoving cell of proper volume $V$, $N_i=n_i V$ are constant. Start at $z=1$, $V=V_i$, so $N=N_0+N_1=K H_0 V_i$, $z=V_i/V$, $x=N_1/N$. In proper time
$$
 \dot z=-3H z,\qquad h=H/H_0=\sqrt{1+f},\qquad
 \dot\varphi=\mu_1-\mu_0=12H_0[z+(1+\eta)q],
 \qquad \varphi=\ell_1-\ell_0 .
$$
The homogeneous kinetic term is $N\dot\ell_0+Nx\dot\varphi$. The first term is a boundary term at fixed total amount in a local phase chart. This reproduces the canonical pair of the previous single-current description. With the convention $\xi=(\sqrt{1-x},e^{-i\varphi}\sqrt x)$ the balanced relative phase from $z=1$ to $z_f$ advances by
$$
 \theta=4\int_{z_f}^{1}\frac{dz}{1+z}
       =4\log\frac{2}{1+z_f}.
$$
Here $q=0$, $h=1+z$ and the answer is independent of $\eta$. The agreement concerns the phase dynamics. Detecting the angle requires a reference or interference coupling. Quantization of a symmetric spin and a probability rule are separate inputs. Outside common flow $z$ is a sum of proper densities and need not track the inverse volume of any one cell.

## 3. An exact sound test at common velocity

Freeze the coefficients in a local inertial frame resting with the material. Ignore terms of lower derivative order. With $e_i=\delta r_i$ and $\mathbf v_i=\delta\mathbf u_i$, conservation and the curl of the phase equations give

```math
 \partial_t e_i+r_i\nabla\cdot\mathbf v_i=0,\qquad
 m_i\partial_t\mathbf v_i+\nabla(A e)_i=0 .
```

The phase description imposes the spatial gradient constraint. For $m_i>0$ write $R=\mathrm{diag}(r_i)$, $M=\mathrm{diag}(m_i)$, $D=RM^{-1}$ and

```math
 C=D^{1/2}A D^{1/2}=\begin{pmatrix}a&b\\b&d\end{pmatrix}.
```

The variable $D^{-1/2}\delta r$ obeys a wave system with symmetric speed matrix $C$. An orthogonal eigenbasis reduces it to squared speeds
$$
 c_\pm^2=\frac{a+d\pm\sqrt{(a-d)^2+4b^2}}{2}.
$$
For $\eta>0$ both are positive. The first-order density and velocity system has positive symmetrizer with blocks $A$ and $RM$ for each spatial component. This proves diagonalizability even at a coincident speed. The pressure derivative at fixed $x$ alone could not test both modes.

For $\eta>0$ the light-speed limit $C\preceq I$ is equivalent to $D^{-1}-A\succeq0$. Put $B=(3-\eta)/2$. Direct subtraction gives

```math
 D^{-1}-A=
 \begin{pmatrix}(2+B r_1)/r_0&-B\\-B&(2+B r_0)/r_1\end{pmatrix},
 \qquad \det(D^{-1}-A)=\frac{4+(3-\eta)z}{r_0r_1}.
```

If the numerator is nonnegative, both diagonal entries are strictly positive for positive densities, as are both $m_i$. At equality the fast mode is luminal. Above the allowed $\eta$, if $m_i>0$ still holds, the fast mode is superluminal. A vanishing $m_i$ loses the velocity time derivative. If a chemical potential becomes negative the other must be positive since $\sum r_i m_i>0$, and the determinant of $D A$ is negative, giving a negative squared speed.

Thus the pointwise causal, strongly hyperbolic range at common velocity is
$$
 \boxed{0<\eta\le3+4/z .}
$$
For all $`0<z\le1`$ this requires $0<\eta\le7$. For all positive densities it requires $0<\eta\le3$. Requiring speeds strictly below one removes the equality at finite $z$. At balance $r_0=r_1=z/2$,

```math
 \mathrm{tr}\,C=\frac{z[5+\eta+(3+\eta)z]}{(2+z)(2+3z)},
 \qquad \det C=\frac{\eta z^2}{(2+z)(2+3z)}.
```

**The zero mode at $\eta=0$.** Here $A(3,-1)^T=0$. In a longitudinal direction the first-order matrix is $`\mathcal L=\left(\begin{smallmatrix}0&R\\ M^{-1}A&0\end{smallmatrix}\right)`$. Put $v=(3,-1)^T$. Then $\mathcal L(0,R^{-1}v)=(v,0)$ and $\mathcal L(v,0)=0$. Both are admissible longitudinal data, since a longitudinal Fourier velocity can be obtained from a phase gradient. On the generalized eigenvector the propagator contains a term proportional to wave number times time. There is no uniform same-derivative estimate on density and velocity. Hence this limit fails strong hyperbolicity in those variables even though the spatially uniform clock is regular. At fixed balanced density $c_-^2\sim\eta z/(5+3z)$ as $\eta\downarrow0$.

## 4. Relative flow and an exact threshold

Take $\eta>0$, $m_i>0$ with $0\prec C\preceq I$ at the specified proper densities. The two currents now have arbitrary constant future unit velocities in the frozen local calculation. Define the relative rapidity $\mathcal R=\mathrm{arcosh}(-u_0\cdot u_1)$ and relative speed $\tanh\mathcal R$.

When $b\ne0$, necessarily $`0<a,d<1`$. Define a finite positive critical rapidity

```math
 \boxed{\displaystyle
 \mathcal R_c=\max\{\mathrm{atanh}\,v+\mathrm{atanh}\,w:
 v,w\ge0,\quad C-\mathrm{diag}(v^2,w^2)\succeq0\}.}
```

The diagonal condition bounds $v\le\sqrt a$ and $w\le\sqrt d$. Compactness gives the maximum, with both inequalities strict because $b\ne0$.

| Relative rapidity | Frozen principal propagation in three spatial dimensions |
|---|---|
| $\mathcal R<\mathcal R_c$ | A positive symmetrizer and causal signal cone |
| $\mathcal R=\mathcal R_c$ | A defective longitudinal characteristic |
| $\mathcal R>\mathcal R_c$ | Some spatial direction has a nonreal pair of frequencies |

The last row includes oblique directions. Restricting a high-speed test to waves parallel to the streams can miss the failure. The statements concern well-posed, causal linear propagation about a local state. They do not establish nonlinear stability of a full solution.

### Proof below threshold

Let $\psi_i=\delta\ell_i/(6H_0)$ and $U(k)=\mathrm{diag}(u_i^\mu k_\mu)$ for a covector $k$. Contracting the linearized phase equations with $u_i$ and projecting orthogonally gives

```math
 (A\delta r)_i=u_i^\mu\partial_\mu\psi_i,\qquad
 m_i\delta u_i^\nu=-(g^{\nu\mu}+u_i^\nu u_i^\mu)\partial_\mu\psi_i .
```

Insert these into current conservation. The second-order principal matrix is $U(k)(A^{-1}-D)U(k)-k^2 D$, where $k^2=g^{\mu\nu}k_\mu k_\nu$. Scaling the variables to $\varphi=D^{1/2}\psi$ and multiplying on the left by $D^{-1/2}$ gives
$$
 \mathcal P(k)=U(k) G U(k)-k^2 I,\qquad G=C^{-1}-I\succeq0 .
$$
Timelike covectors make $\mathcal P$ positive definite. This excludes timelike characteristic covectors. By itself it would not guarantee real frequencies.

In the plane of the two velocities one can choose an inertial frame with velocities $+v,-w$ along the first spatial axis, where $`\mathrm{atanh}\,v+\mathrm{atanh}\,w=\mathcal R`$. If $\mathcal R<\mathcal R_c$, choose $v,w$ by continuously scaling both maximizing speeds down by a common factor. Then $C-\mathrm{diag}(v^2,w^2)\succ0$. Indeed at the maximum the matrix has rank one with a null vector having both components nonzero, and at least one speed is positive.

Set $V=\mathrm{diag}(v,-w)$, $\Gamma=(I-V^2)^{-1/2}$. In this frame the second-order equation is
$$
 T\varphi_{tt}+B_1\varphi_{t1}-S\varphi_{11}
 -\varphi_{22}-\varphi_{33}=0
$$
with symmetric matrices
$$
 T=I+\Gamma G\Gamma,\qquad
 B_1=\Gamma G\Gamma V+V\Gamma G\Gamma,\qquad
 S=I-V\Gamma G\Gamma V=\Gamma(I-V C^{-1}V)\Gamma .
$$
The Schur complement of $`\left(\begin{smallmatrix}C&V\\V&I\end{smallmatrix}\right)`$ shows that $S\succ0$ iff $C-V^2\succ0$. We have $T\succ0$ too. Use the first derivatives as variables, writing $\partial_t\varphi_j=\partial_j\varphi_t$ for the spatial derivatives and multiplying the first of these three equations by $S$. This gives symmetric first-order coefficient matrices, with positive time matrix $\mathrm{diag}(T,S,I,I)$. Spatial integrability constraints propagate in this reduction. The change between phase derivatives and physical perturbations is algebraically invertible for $A\succ0$, $m_i>0$.

The first-order characteristic set consists of the roots of $\det\mathcal P$ and possible zero-speed constraint modes. In particular no timelike covector is characteristic. Starting at the good frame's time normal, the symmetric time matrix stays positive on all future-oriented timelike normals by continuity. The resulting energy estimate respects the metric light cone. An easy sufficient criterion is $`\tanh(\mathcal R/2)<c_-`$, by using equal and opposite speeds. The variational threshold allows unequal speeds.

### Dispersion equation and loss of a real pair

Use unit spatial wave number and direction cosine $\nu$ with the first axis. Write $c$ for frequency in these units and take the covector $(-c,\mathbf k)$, $|\mathbf k|=1$. Define
$$
 W_0=\gamma_0(c-v\nu),\qquad W_1=\gamma_1(c+w\nu),\qquad
 L_i=1-c^2+W_i^2 .
$$
Here $\gamma_0=(1-v^2)^{-1/2}$, $\gamma_1=(1-w^2)^{-1/2}$. The dispersion polynomial is
$$
 P(c)=(W_0^2-a L_0)(W_1^2-d L_1)-b^2 L_0 L_1 .
$$
It is $\det C$ times $\det\mathcal P$. This follows by expanding the two-by-two determinant with $G=C^{-1}-I$. Its degree is four since $T\succ0$. For $|c|\le1$ the factors $L_i$ are positive. Divide by their product and set $\sigma_i=W_i/\sqrt{L_i}$ to obtain
$$
 (\sigma_0^2-a)(\sigma_1^2-d)-b^2=0 .
$$
Both $\sigma_i$ are strictly increasing from $-1$ to $+1$. Indeed the derivative for signed velocity $v_i$ is $\gamma_i(1-cv_i\nu)/L_i^{3/2}$. At the endpoints the left side equals $(1-a)(1-d)-b^2\ge0$. Outside the light-speed interval $\mathcal P$ is positive and no real root occurs.

Let $`A_0=\mathrm{atanh}\,\sqrt a`$, $`A_1=\mathrm{atanh}\,\sqrt d`$ in this proof. The intervals where each factor $\sigma_i^2-C_{ii}$ is negative are the two open intervals between its simple zeros. When these intervals overlap or touch, **each exterior tail supplies exactly one simple root**, counting a possible endpoint at light speed. Both positive factors decrease strictly on the left tail and increase strictly on the right tail. The expression is $-b^2$ whenever a factor vanishes. Where the factors have opposite signs it is strictly negative. The only possible further real roots are in the central overlap, where both factors are negative.

* **Longitudinal waves.** Take $\nu=1$ and $c=\tanh t$ inside the light cone. The signed rapidities of the two $\sigma_i$ are $`t-\mathrm{atanh}\,v`$ and $`t+\mathrm{atanh}\,w`$. Thus the intervals overlap or touch when $\mathcal R\le A_0+A_1$. At a central root, $C-\mathrm{diag}(\sigma_0^2,\sigma_1^2)\succeq0$. Taking absolute rapidities and using the triangle inequality gives $\mathcal R\le\mathcal R_c$. Therefore $\mathcal R_c<\mathcal R\le A_0+A_1$ leaves only the two exterior real roots.
* **At the threshold.** Take the maximizing frame and $\nu=1$. At $c=0$ the central determinant vanishes, since strict positivity would allow an increased speed. Nearby it cannot be positive. A positive central determinant would give a strictly feasible pair of absolute speeds with rapidity sum at least $\mathcal R_c$, contradicting maximality. This is a multiple root. At zero frequency $\mathcal P$ has a one-dimensional kernel. For example the off-diagonal entry of $U G U$ is nonzero when both speeds are nonzero. In general the kernel dimension follows from the rank-one matrix $C-V^2$ and the Schur complement above. A Fourier evolution of the two second-order variables with invertible $T$ has a single eigenvector at this repeated root, since the velocity amplitude is fixed by the field amplitude. Thus the physical longitudinal system has a Jordan block and fails strong hyperbolicity.
* **Oblique waves at higher drift.** For $\mathcal R>A_0+A_1$, choose $0<\nu<1$ and frame rapidities $t_0,t_1$ by

```math
 t_i=\mathrm{arsinh}\!\left(\frac{\sinh A_i}{\nu}\right),\qquad
 t_0+t_1=\mathcal R,\qquad v=\tanh t_0,\quad w=\tanh t_1 .
```

The sum varies continuously from $A_0+A_1$ to infinity as $\nu$ decreases from one to zero. This choice makes $\sigma_0(0)=-\sqrt a$ and $\sigma_1(0)=\sqrt d$. The intervals touch at zero. There is no central overlap and again exactly two real roots.

In the two cases above threshold the other roots are a complex conjugate pair. Restoring a wave number of magnitude $k$ multiplies the growth rate by $k$. This is a short-wavelength failure of the nondispersive continuum equations. A microscopic cutoff can change their applicability.

### Evaluating the threshold

At the maximum the determinant condition is tight. Write
$$
 y=v^2,\quad 0\le y\le a-b^2/d,\qquad w^2=d-\frac{b^2}{a-y}.
$$
The maximizing pair is unique and interior to this arc. To see this, write its boundary equation as $\log(a-v^2)+\log(d-w^2)=\log b^2$ in the two nonnegative rapidities. The derivatives of the two terms with respect to their own rapidities are $-2g_a(v)$ and $-2g_d(w)$, where
$$
 g_a(v)=\frac{v(1-v^2)}{a-v^2}=v+\frac{(1-a)v}{a-v^2}.
$$
The first function increases strictly from zero while the second decreases strictly to zero along the arc. The sum of the rapidities first increases and then decreases, with its turning point at $g_a(v)=g_d(w)$. Squaring the nonnegative sides gives a rational comparison in $y$. The [check](check.py) bisects that equation and encloses $\tanh\mathcal R_c=(v+w)/(1+vw)$ by integer square roots and rational bounds.

For balanced material at $z=1$, $c_\pm^2$ and the critical relative speed are as follows. The individual stream velocities $v,w$ depend on the frame. The relative speed in this table is invariant.

| $\eta$ | $c_-^2$ | $c_+^2$ | Critical relative speed |
|---:|---:|---:|---:|
| 0.1 | 0.012480 | 0.534187 | 0.295406 |
| 1 | 0.122515 | 0.544152 | 0.727186 |
| 2 | 0.236701 | 0.563299 | 0.867190 |
| 3 | 0.333333 | 0.600000 | No threshold below light speed |
| 4 | 0.400000 | 0.666667 | 0.934441 |
| 7 | 0.466667 | 1 | 0.935414 |

As an independent example use $\eta=1,z=1,x=1/2,v=w=1/2$. The relative speed is $4/5$. For longitudinal propagation put $c=t/2$. The polynomial is
$$
 1280 P(t/2)=67t^4-40t^3-184t^2+160t-48 .
$$
The [recorded check](results.txt) gives three and one Sturm sign variations at negative and positive infinity respectively. There are exactly two real roots. Other checks cover boundary cases of the common-velocity range and an oblique example.

## 5. Which assumption selects the uncoupled law?

Since $b=(3-\eta)\sqrt{D_{00}D_{11}}/2$, every admissible coupled case has a finite threshold. For any fixed positive $\eta\ne3$ one can choose sufficiently low positive densities with both common-velocity modes subluminal and then choose a relative speed above threshold. At fixed composition and small $z$ both diagonal entries of $C$ are $O(z)$, so $\mathcal R_c\le A_0+A_1=O(\sqrt z)$. There is no positive drift tolerance independent of dilution for a coupled law. A particular expanding solution could have drift decaying even faster. The exact common-velocity solution has no drift at all.

At $\eta=3$ one has
$$
 f=2(r_0+r_1)+r_0^2+3r_1^2 .
$$
The matter principal equations separate into independent scalar waves with squared rest-frame speeds $r_0/(1+r_0)$ and $3r_1/(1+3r_1)$. Each admits a positive first-order energy in its own rest frame and this remains positive for every metric-timelike evolution normal by the argument in section 4. Taking their direct sum proves causal strong hyperbolicity at all subluminal relative velocities. Coincident characteristic speeds do not remove eigenvectors when the equations are independent. Gravity still couples the stresses.

**Scope.** The selection assumes the exact two-current kinetic structure, an energy depending only on the two proper densities, the given quadratic family and the demand for causal propagation at every allowed relative flow. Checking the balanced expansion alone leaves the full degeneracy. The test of arbitrarily moving constituents is additional physical input. Entrainment, finite allowed drift, added fields, dissipation or dispersion may alter the conclusion. The analysis freezes the metric and matter coefficients at a point for the principal test. It makes no claim of global existence, absence of shocks, stability against gravitational collapse or a quantum realization of all local states.
