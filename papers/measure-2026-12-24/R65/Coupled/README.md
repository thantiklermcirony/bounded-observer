# A memory with waves in the same energy constraint

**R65 · Daniel John Murray · Conditional construction**  
[Guide](../README.md) · [Operator estimates](Control.md) · [Numerical replay](check.py) · [Output](results.txt) · [Earlier reduction](../../R64/Clock/README.md)

## Result

The instrument is part of the energy that sets its clock. Some waves record its motion. Their energy in turn changes the clock and the motion. Here we include both effects in **one reduced quantum Hamiltonian**.

Let a marked cubic torus of side $L_c$ expand from relative volume $V=1$ to $V=2$. Use $\hbar=1$, $h=L_c^{-3}$. Give all alternatives the same preparation and diagonal three-level coupling. Include a fixed nonzero band of a reference scalar field and optionally the three elastic polarizations in a fixed sufficiently low positive band as in §6. Each band contains order $1/h$ real modes with no cap on occupation. The state need not stay a product.

There is a common strain drive $w$ and a positive constant $`g_*`$ computable from the undriven response such that for $K=-1,0,1$, $|\beta|\le1$,

```math
 a=\frac{h}{g_*\epsilon^4},\qquad \frac{h}{\epsilon^8}\longrightarrow0
 \quad\Longrightarrow\quad
 \left\|\Psi_K(2)-\frac1{\sqrt3}\sum_{j=-1}^1
 e^{2\pi iKj/3}|j\rangle\otimes\Phi_{K,\beta}(2)\right\|
 \longrightarrow0 . \tag{1}
```

Here $\epsilon\downarrow0$ is the common winding strength and initial scalar momentum. $\Phi_{K,\beta}$ is the **exact undriven state** at the same parameters and size. The read uses only the memory in its Fourier basis. Choose $L_c=2\pi m/\epsilon$ with integer $m$ growing faster than $\epsilon^{-5/3}$. The bands and dose $a$ must be known. The [matching necessity proof](Threshold.md) applies to the same fully coupled family, even if allowed to vary the drive amplitude. The [lower bound for prescribed histories](../History/README.md) has different scope.

**Where the approximation enters.** Project the metric onto spatially homogeneous diagonal stretches, keep the mean energy of matter perturbations through second order in the unreduced constraint, then solve that one constraint. Keep the oscillators inside the positive operator square root. This defines the dynamics. It discards pointwise gravitational constraints, off-diagonal and nonuniform metric modes, higher material interactions and waves outside the declared bands. For the elastic field it is a quadratic model with no error estimate on higher constitutive terms. We include vacuum energy in the retained bands. There is no ultraviolet limit, local implementation of the read, or claim of full quantum gravity. This spectral ordering differs from the Weyl ordering of [R64](../../R64/Return.md).

## 1. The single generator

Use $V$ as clock. The canonical pairs $(x,p)$ lie on the trace-free plane of logarithmic stretches with its induced metric, and $(\sigma,P)$ are the homogeneous field pair. Write $s=V-1$, $F=(2-V)^3$, $\eta=1/256$, $E_0=15/16+F/16+\eta s^2$, $S=3V(F/16+\eta)$, $b_i=V^{4/3}e^{-2x_i}$, $b_\beta=3VF s^2/2$. Let $T_1=(2,-1,-1)/3$. The $d_j$ are cyclic permutations of $(1,0,-1)$ with first entry $-j$. The material on diagonal configurations has
$$
 V E_j=V E_0+\tfrac12 S|x|^2+\beta\epsilon^4 b_\beta x_1-a w(V)d_j\cdot x.
$$
The endpoints of $w$ have zeros through third derivative. In orthonormal plane coordinates the memory blocks evolve by

```math
 ih\,\partial_V\psi_j=\frac{2}{\sqrt3 V}\sqrt{\widehat D_j}\,\psi_j,\qquad
 \widehat D_j=
 \tfrac12(|p|^2+P^2)+VE_j+
 \tfrac12\epsilon^2(b_1 f_K(\sigma)^2+b_2+b_3)
 +h\sum_\alpha H_{\alpha,j}(V,x), \tag{2}
```

with $f_K=\cosh,1,\cos$ respectively. The homogeneous brackets have quantization scale $h$. Use [smooth bounded extensions](Control.md) for large homogeneous coordinates and momenta. Near the trajectories the displayed functions are unaltered. The oscillators have commutation scale one.

Take periodic perturbations of one of the two free angle windings in [the original action](../../R63/Memory/README.md) with zero spatial average. The cross term with the constant winding integrates to zero. For each independent real sine or cosine of wave vector $\kappa n$, $|n|=1$, normalized to unit spatial integral of its square, use coefficient $Q/\sqrt\kappa$ and conjugate momentum $`\sqrt\kappa\,\Pi`$ in $d\tau=dt/V$. Its kinetic term in this time is half the squared derivative of the field coefficient. The gradient uses $V^2/a_i^2=b_i$ with $a_i=V^{1/3}e^{x_i}$. Thus
$$
 H_\alpha=\tfrac\kappa2\big(\Pi^2+b_n Q^2\big),\qquad
 b_n=\sum_i n_i^2 b_i,\qquad [Q,\Pi]=i .
$$
Keep $1\le\kappa\le2$. The two real modes at each unoriented pair count once per signed vector. The factor $h$ converts integrated energy to energy per coordinate volume. The elastic modes are specified in §6.

At $V=1$ take the normalized equal superposition, the coherent Gaussian of variance $h/2$ in each orthonormal homogeneous coordinate and momentum, centered on $(x,\sigma,p,P)=(0,0,0,\epsilon)$, and the product of initial oscillator ground states. The reference quadrature variances are $1/2$. This choice is common to the laws since the material anisotropy and its first two derivatives vanish at launch.

## 2. Which trajectory sets the calibration?

At zero drive let $d$ denote the radicand on the following deterministic solution. Replace each oscillator term by its covariance expectation. Write $H_\alpha=Z_\alpha^T G_\alpha Z_\alpha/2$ in symmetric ordering for $Z_\alpha=(Q,\Pi)$, with the vector version in §6. Use symmetrized second moments $C_\alpha$ and Poisson matrix $J$ with upper right block $I$. Evolve
$$
 \frac{d\tau}{dV}=\frac1{V\sqrt{3d}},\qquad
 \dot q=d_{p_q},\quad \dot p_q=-d_q,\qquad
 \dot C_\alpha=JG_\alpha C_\alpha+C_\alpha(JG_\alpha)^T . \tag{3}
$$
Here $q=(x,\sigma)$, dots use $\tau$ and partial derivatives hold the moments fixed. The expectation is $\mathrm{tr}(G_\alpha C_\alpha)/2$. The force includes wave stress even when every mode has mean amplitude zero. Equation (3) is a comparison system. [Control](Control.md) proves concentration on its collective observables without assuming factorization during evolution.

Sums weighted by $h$ tend to integrals with measure $d^3k/(2\pi)^3$. At $\epsilon=0$ the isotropic solution $x=p=\sigma=P=0$ has exactly zero trace-free force on every complete cubic lattice shell. Covariances stay bounded by the linear equation and the positive radicand gap. In the supremum norm on the covariance functions, derivatives of every fixed order of the ODE vector field are uniformly bounded on compact neighborhoods of the solution because $h\sum1$ is bounded. Integral iteration and Gronwall give uniform smooth dependence. The continuum solutions restricted to lattice vectors satisfy the discrete equations up to Riemann sum errors. These tend uniformly to zero also for the differentiated systems, by continuity on compact annuli with boundaries of zero measure. Subtraction and Gronwall therefore prove convergence of the responses.

No Riemann error needs to be small compared with $\epsilon^4$. To see why, set $\sigma=\epsilon u$, $P=\epsilon v$. Replace $\epsilon^2(f_K(\epsilon u)^2-1)$ in the shape and clock equations by $\xi[-u^2+O(\epsilon^2)]$, using the smooth quotient $(f_K(\epsilon u)^2-1)/(K\epsilon^2)$ for a curved law. Keep $\dot v=-\epsilon b_1 f_K f_K'=O(\epsilon^2)$ at its actual $K$. For the flat law use the limiting quotient and zero $\xi$. Put $\zeta=\beta\epsilon^4$ in the material. At $\xi=\zeta=0$ shapes, modes and clock have exact cubic symmetry **for every** $\epsilon$ and size. The scalar kinetic contribution is invariant. At the physical values $\xi=K\epsilon^4$, $\zeta=\beta\epsilon^4$ the auxiliary ODE equals the comparison system. At zero strength $u=\tau$. Only response coefficients have to converge.

## 3. Two independent responses survive the waves

First omit elastic modes. By cubic symmetry, at first order
$$
 x=\epsilon^4(K r+\beta t)T_1+O(\epsilon^6),
$$
where $r,t$ are the shape responses to unit $\xi,\zeta$ at zero strength on that lattice. The only directional source is along $T_1$. The leading forces are $-b\tau^2 T_1$ and $-b_\beta T_1$, $b=V^{4/3}$. A scalar change of clock has zero trace-free effect at this order. The free scalar fluctuation does not know which axis its background winding occupied.

Write the oscillator moments as $A=\langle Q^2\rangle$, $`B=\langle\{Q,\Pi\}/2\rangle`$, $C=\langle\Pi^2\rangle$. Set $d\mu=\kappa^3 d\kappa/(2\pi^2)$ on $[1,2]$. On the isotropic trajectory in the continuum
$$
 d=VE_0+\tfrac12\int (C+bA)d\mu,\qquad
 (\dot A,\dot B,\dot C)=\kappa(2B,C-bA,-2bB).
$$
For $y=r,t$, let $X,Y,Z$ be the anisotropic parts of the moment response divided by $n_1^2-1/3$, defined by the equations even at a zero of this factor. Put $f_r=b\tau^2,\ f_t=b_\beta$. With zero response data,

```math
\begin{aligned}
 (\dot X,\dot Y,\dot Z)&=\kappa(2Y,Z-bX+2byA,-2bY+4byB),\\
 \ddot y&=-\left(S+\tfrac{2b}{3}\int A\,d\mu\right)y
             +\tfrac{2b}{15}\int X\,d\mu-f_y .
\end{aligned}
```

Indeed the mode force before trace removal is $b_i\sum h\kappa n_i^2 A_\alpha$. Its direct derivative supplies the extra stiffness, and averaging $n_1^4-n_1^2n_2^2$ gives $2/15$. On cubic shells use the shell average. Isotropic variations give zero after trace removal.

**Rank argument.** If $r=c t$ on the open interval, uniqueness in the moment equations forces their anisotropic responses to be proportional too. Subtraction gives $b\tau^2=c b_\beta$. This is impossible at doubling, where the first is positive and the second vanishes. The same reasoning excludes $t=0$ identically. The wave response changes both shapes without erasing this distinction.

## 4. A drive fixed before the trial

In the continuum let $\nu=(4s(1-s))^4$, $`\langle f,g\rangle=\int\nu fg\,d\tau`$. Put

```math
 \lambda=\langle r,t\rangle/\langle t,t\rangle,\qquad
 w=-\nu(r-\lambda t),\quad R=\langle r-\lambda t,r-\lambda t\rangle>0,\qquad
 g_*=\frac{3R}{2\pi}.
```

Here $w$ is a function of $V$ computed using the zero-strength background. This engineered constitutive coefficient needs no feedback from a trial. It obeys $`\int wt\,d\tau=0`$ and $`\int wr\,d\tau=-R`$.

Along the undriven comparison solution evaluate $`B_j=\partial_a\widehat D_j|_{a=0}`$ using its center and moments. Call this $b_j^{\rm dr}$. Put
$$
 I_j(w)=-\int_1^2 b_j^{\rm dr}\frac{dV}{V\sqrt{3d}}.
$$
Here $B_j=-w d_j\cdot x$, so $I_j=j\epsilon^4 K R+o(\epsilon^4)$ uniformly over bounded bias. This uses $d_j\cdot T_1=-j$, exact cancellation of the order-zero term at finite size, and convergence of §2. Equivalently the response map on $w$ is $`(-\int wr\,d\tau,-\int wt\,d\tau)`$. On the basis $w_1=-\nu r,w_2=-\nu t$ it is the positive definite Gram matrix.

## 5. Pass to the measured quantum probability

The [operator proof](Control.md) establishes for the undriven evolution $\Phi$ a uniform bound, with $H_j=2\sqrt{\widehat D_j}/(\sqrt3 V)$ and $H_{\rm off}$ the generator at $a=0$,

```math
 \left\|(H_j-H_{\rm off}-a b_j^{\rm dr}/(V\sqrt{3d}))\Phi\right\|
       \le C(a\sqrt h+a^2).
```

Multiply the undriven state by the scalar phase from the subtracted term. Unitary evolution and integration of the residual give

```math
 \|\psi_j(2)-e^{iaI_j/h}\Phi(2)\|
 \le C(a/\sqrt h+a^2/h)
 =O(\sqrt h/\epsilon^4+h/\epsilon^8).
```

The bound tends to zero in the chosen regime. The phase is $2\pi jK/3+o(1)$, proving (1). Projection on the two wrong Fourier labels costs at most the squared state error. This controls phases and unobserved records together, including correlations accumulated in the undriven state. No multiplication of independently evolved wave overlaps enters this proof.

## 6. Add an elastic band without losing the read

Use the local extension of [Sound §1](../../R64/Sound/README.md) with

```math
 E=E_0+\tfrac32(F/16+\eta)\|X\|_F^2+
 \beta\epsilon^4 b_\beta X_{11}/V-a w(V)d_j\cdot\mathrm{diag}\,X/V .
```

This replaces the original focusing interaction. Write $A_s=\mathrm{diag}(a_i)$, and use the kinetic and stiffness forms $\mathcal M(v)$ and $\mathcal K(v,n)$ of that section for this $E$, extended quadratically in each vector. With $Q,\Pi$ each three-dimensional, define
$$
 H_\alpha=\tfrac{\kappa}{2}\big(\Pi^T V M_c^{-1}\Pi+
                       V\mathcal K(A_s Q,A_s^{-1} n)\big),\qquad
 v^T M_c v=\mathcal M(A_s v).
$$
In fact a comoving label fluctuation of amplitude $Q/\sqrt\kappa$ has proper kinetic form $M_c$ per coordinate volume. A gradient along $n$ contributes a physical covector $A_s^{-1}n$. Changing to $\tau$ divides the kinetic Lagrangian by $V$ and multiplies the gradient energy by $V$. Inverting the kinetic matrix gives the displayed Hamiltonian. At launch both matrices are common because $w$ and $b_\beta$ and their relevant derivatives either vanish or multiply zero shape. **For the bias one must check the mixed derivative as well**. Here $b_\beta(1)=b_\beta'(1)=0$ and $X=0$ at launch. The second pure volume derivative then contributes zero.

At zero shape, zero drive and zero bias the material has positive inertias and stiffness for every polarization. This follows directly from [Sound](../../R64/Sound/README.md), adding the permanent term at isotropy and setting the engineered correction to zero. By compactness it persists in a common neighborhood, also with small drive and bias. This gives a genuine local speed test for the new constitutive law near the comparison paths. It says nothing about the speed of a global read or the propagation of omitted gravitational modes.

Retain a full annulus $\ell\le\kappa\le2\ell$, $\ell>0$ fixed before taking the size limit. For each vector the vacuum covariance is bounded independently of small $\ell$ since the whole positive form scales by $\kappa$. Parameter derivatives of the matrices are $O(\kappa)$ for smooth $w$ in the two-dimensional span in §4. The remainders below concern the continuum response after the size limit. The wave energy, its force, their linear variations and the extra term in $B_j$ from differentiating the **entire** oscillator Hamiltonian each contribute $O(\ell^4)$ in aggregate by integration of $`\kappa\,d^3k`$. The variational solutions change by $O(\ell^4)$ by (3) and Gronwall, since all single-mode covariance derivatives stay bounded.

At $\xi=\zeta=0$ the linear drive expectation vanishes by permutation symmetry. At first order in either anisotropy the response is invariant under interchange of axes two and three and linear in $d_j$. Since $\sum_i d_{ji}=0$ it is proportional to $j$. This statement holds for the direct elastic part of $B_j$ as well as the changed trajectory. Consequently

```math
 I_j(w)=j\epsilon^4\big(K\,L_1(w)+\beta\,L_2(w)+o(1)\big)
```

for linear functionals $L_i$ whose matrix on $w_1,w_2$ differs from the positive Gram matrix by $O(\ell^4)$. For every sufficiently small fixed $\ell$ the determinant remains nonzero. Solve this two by two system with right hand side $(R,0)$ and use that combination as $w$. This includes the phase shifts caused by moving waves. It proves (1) with an elastic band. The existence argument gives no numerical upper endpoint for admissible $\ell$.

## Checks and limits

The [numerical replay](results.txt) evaluates the reference scalar band, **without** the elastic band. Including its vacuum energy changes the initial radicand by $15/(16\pi^2)\simeq0.09499$ and the dimensionless clock duration from 0.34533 to 0.33055. For the projection normalization in §4, $`g_*`$ changes from about $`3.23646\,10^{-10}`$ to $`2.18573\,10^{-10}`$. The script compares two quadratures and four lattice sizes. A separate nonlinear calculation groups vectors by unsigned components and retains angular dependence. It checks the signed phase response at decreasing $\epsilon$ against the prediction for that finite lattice. These are floating-point checks of the calibration equations. They do not simulate the full quantum state or certify a finite error bar.

The mathematical claim concerns a prepared finite-band system with one spatially averaged gravitational constraint. An observer confined to a small region may have no access to the assumed memory operation. Replacing that global operation and implementing the local gravitational constraints remain independent problems.
