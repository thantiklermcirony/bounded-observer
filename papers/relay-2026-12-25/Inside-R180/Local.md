# Can a local material clock keep moving in a continuum?

**Daniel John Murray · Bounded Observer · R180 · Local coupling and material resolution**  
[Guide](README.md) · [Continuum criterion](Limit.md) · [Exact bounds and numerical replay](local.py) · [Transcript](local.txt)

If every small part of a material responds to the clock speed, there are infinitely many fast modes which can load the clock. Making the sensitive region smaller does not by itself remove that problem. Can a clock remain sensitive to a three-dimensional field with no upper frequency cutoff and no instantaneous averaging of distant points?

**Within one precise class there is an obstruction.** A nonzero positive local change of the kinetic energy of ordinary spatial fields on a continuum of nonzero volume cannot meet the finite clock-response criterion. This includes adding finitely many ordinary massive fields. The argument allows mixing between the rest modes.

**There is a local escape with a physical cost.** Place the clock at a material oscillator, connect the oscillator to a wire, the wire to a sheet and the sheet to the bulk. Each spring acts at one location. The rest system has positive energy, finite propagation speed and infinitely many bulk modes. The clock feels their motion through its mechanical contact. We prove that connecting the last spring changes the clock's inverse mass strictly. A separate two-copy readout has a finite-time probability above $1/15000$ in specified units, compared with zero for closed pure visible evolution. No cutoff on mode number enters these bounds.

This changes the matter content. The point, wire, sheet, their rest frame and the clock are inputs. The clock perturbation mixes normal modes. The resulting theory does not have an independent prescribed inertia for every spatial mode. All statements concern a static compact system, not a derivation of a material detector or a gravitational source from first principles.

## 1. The response criterion without assuming simultaneous diagonalization

Use $\hbar=1$. Work on a real one-particle configuration space $\mathcal H$ with canonical rest kinetic energy $`\|\dot U\|^2/2`$. Let $K=\omega^2$ be the strictly positive stiffness operator with compact resolvent. Write $e_i$ for orthonormal real rest modes and $k_i\ge m>0$ for their frequencies in increasing order, including multiplicities. Add a clock $T$ with inertia $M>0$ and a positive quadratic interaction

```math
 L=\frac M2\dot T^2+\frac12\|\dot U\|^2
 -\frac12\langle U,K U\rangle+\frac12\dot T^2\,B[\dot U,\dot U] .
```

Here $B$ is a fixed nonnegative symmetric form defined at least on the finite mode span. Each cutoff uses its principal matrix $B_n$ on the first $n$ modes. No commutator assumption on $B_n$ and $K$ is made. Use the same free vacuum, momentum fiber, common subtraction of the rest vacuum constant and maximum prescription as in [Limit §§1–2](Limit.md). The finite-dimensional completion of the kinetic squares gives

```math
 D_{p,n}=\max_v\left[
 pv-\frac M2v^2-\frac{v^2}{2}
 P_n^T B_n(I+v^2 B_n)^{-1}P_n\right] ,
 \qquad P_i=\sqrt{k_i/2}\,Z_i ,
 \tag{1}
```

where the $Z_i$ are independent standard normals in the vacuum momentum representation. The last term is evaluated at zero loss for $v=0$. The matrix is diagonalizable at each cutoff even if the rest frequencies would mix in that basis. The maximizing speed obeys $|v|\le |p|/M$. Thus $0\le D_{p,n}\le p^2/(2M)$.

**Theorem.** For these fixed principal cutoffs the criterion is

$$
 \mathcal C=\sum_i k_i B[e_i,e_i]<\infty .
 \tag{2}
$$

If (2) holds, the limiting multiplier is positive almost surely for every fixed $p\ne0$. If (2) fails, the limiting multiplier is zero at finite $p$. In both cases convergence is strong on a bounded clock momentum band in the common vacuum representation. The inverse inertia is positive in the first case and zero in the second.

**Finite case.** Since $k_i\ge m$, the sum of diagonal entries of $B$ is finite. The positive matrices define a bounded positive trace-class operator on the completion. Indeed on each finite span its norm is bounded by its trace. Write $E_n$ for the rest mode projection and $R_n=B^{1/2}E_n$. The Gaussian vectors $\xi_n=R_n P$ converge in mean square because
$`\mathbb E\|\xi_n-\xi_j\|^2=\frac12\sum_{j<i\le n}k_i B[e_i,e_i]`$ for $n>j$. Let $\xi$ be their limit. Also $`R_nR_n^*\to B`$ in norm by compactness. The quadratic expression following $v^2/2$ in (1) equals

```math
 \langle \xi_n,(I+v^2 R_nR_n^*)^{-1}\xi_n\rangle .
```

This follows by moving $R_n$ through the inverse using $`R_n^*R_n=E_nBE_n`$. The expression converges in $L^1$ uniformly over the allowed trial velocities, even with the supremum of the error taken before expectation. Use the contraction bound on both inverses and the resolvent identity. The limiting maximum is bounded below by $`p^2/(2(M+\|\xi\|^2))`$ by using the corresponding quadratic trial maximum. Its small-$`p`$ curvature is $`(M+\|\xi\|^2)^{-1}`$, since the inverse in the display converges uniformly to the identity as $|p|/M\to0$. For the ground-energy curvature take its vacuum expectation. The free gap gives only an $O(p^4/m)$ correction to the first-order expectation of the bounded perturbation, with fixed $M$, as in [Limit](Limit.md).

**Divergent case.** Put $`u=p_*/M`$ on $`|p|\le p_*`$ and $C_n=B_n(I+u^2B_n)^{-1}$. Comparing quadratic maxima gives
$D_{p,n}\le p^2/(2(M+P_n^T C_n P_n))$.
The weighted trace $\mathrm{tr}(\omega_n C_n)$ diverges. If $`\|B_n\|`$ stays bounded this follows from the scalar lower bound on the inverse factor. Otherwise the largest eigenvalue $\lambda_n$ increases without bound by nesting. For an associated unit vector $w_n$, positivity gives
$`\lambda_n |(w_n)_i|^2\le B[e_i,e_i]`$.
Thus its mass leaves every fixed finite span and $\langle w_n,\omega_n w_n\rangle\to\infty$. Its contribution to the weighted trace is this expectation times $\lambda_n/(1+u^2\lambda_n)$, proving the claim.

For any $t>0$ Gaussian integration gives

```math
 \mathbb E e^{-tP_n^T C_n P_n}
 =\det(I+t\,\omega_n^{1/2}C_n\omega_n^{1/2})^{-1/2}
 \le (1+t\,\mathrm{tr}(\omega_n C_n))^{-1/2}\longrightarrow0 .
```

Thus the quadratic penalty diverges in probability. The uniform bound on $D_{p,n}$ turns convergence in probability into strong convergence of its multiplication operators, first on bounded functions and then by density. The finite case follows the same way. The limiting dynamics on any finite band have the free Fock Hamiltonian plus a bounded self-adjoint operator. Duhamel's formula gives strong convergence of the evolutions on fixed time intervals. This argument uses neither a product of independent deformed oscillators nor a replacement of clock velocity by bare momentum divided by mass.

## 2. A locality obstruction and two tempting shortcuts

Take finitely many ordinary massive spatial fields on a compact volume with non-atomic measure, allowing position-dependent stiffness and mixing. Assume a local canonical normalization of the rest kinetic energy. Say the form $B$ is **local in space** if $B[f,g]=0$ for test functions with disjoint spatial supports. For every admissible form, including differential forms, require that spectral truncations of smooth tests converge also in its form norm, so that the normal-mode law actually represents this local coupling. Smooth coefficients and the usual smooth periodic Laplace modes suffice.

If (2) holds, the resulting trace-class operator is Hilbert–Schmidt and has a square-integrable matrix kernel. By locality this kernel is zero off the spatial diagonal, as follows by testing on pairs of disjoint open sets. The diagonal has product measure zero, so the kernel vanishes. This proves the no-go statement in this class. Lower-dimensional continuous components alone do not help if their spatial measures also have no atoms and the same locality condition applies. On a space with point masses the kernel may survive on the atoms.

A smooth profile multiplying a **local square** such as $`\int b(x)\dot U(x)^2\,dx`$ still satisfies the obstruction. Squaring a **spatial average** such as $`(\int f(x)\dot U(x)\,dx)^2`$ can give a finite trace but couples separated points directly at equal time. A finite number of massive mediator fields with standard local kinetic energy is covered by the same kernel argument on the enlarged space. A low-frequency effective interaction after eliminating the mediators need not retain the response of all of their modes.

**Higher spatial kinetic gradients.** Consider a translation-invariant finite-species continuum on a three-torus with rest and perturbation kinetic symbols $A(n)>0$ and $B_0(n)\ge0$ polynomial in spatial momentum $n$. Require strict finite-speed response to arbitrary local impulses in the original fields. Integrating the rest equation through a delta impulse in a coordinate source gives the initial velocity response $A^{-1}$ applied to the source. Its kernel must be supported at the source point. A distribution supported at one point is a finite sum of derivatives of a delta, so $A(n)^{-1}$ is polynomial. After normalizing the rest kinetic term, the trace of the perturbation on each momentum block is

$$
 \mathrm{tr}(A(n)^{-1}B_0(n)).
$$

This is a nonnegative polynomial on the momentum lattice. Finiteness of (2) with a frequency floor would make its sum finite. Along each coordinate line a summable nonnegative polynomial must vanish identically. Hence every block is zero. This argument assumes unconstrained kinetic equations with at most two time derivatives and a local source in every field component. Gauge constraints and restricted source algebras require their own analysis.

For example, a single field with rest inertia $A=(1-\ell^2\Delta)^3$, stiffness $A(m^2-\Delta)$ and perturbation $B_0=bI$ has positive frequencies $\sqrt{m^2+|n|^2}$ and normalized couplings $b/(1+\ell^2|n|^2)^3$. Its weighted sum converges in three dimensions. Despite the local expression for the action and the absence of extra time derivatives, a local force produces a spatially spread initial velocity through the elliptic inverse. Merely dividing the unforced rest equation by $A$ hides this effect.

## 3. A point oscillator connected locally to three spatial dimensions

Use dimensionless units with side length one and wave speed one. Let $X_3$ be a periodic three-dimensional volume, $X_2$ the sheet at $x_3=0$, $X_1$ the wire there at $x_2=0$, and $X_0$ its point at $x_1=0$. Each has its own real scalar $U_d$ with strictly positive mass $m_d$. Use unit point mass in the configuration-space measure, and unit coefficients of kinetic energy in these units. The four components and the clock are finite in number. The spatial waves retain all their modes.

Write $R_d$ for restriction from $X_d$ to $X_{d-1}$. For $\kappa_d>0$ use

```math
 \begin{aligned}
 \mathcal H&=\bigoplus_{d=0}^3 L^2(X_d),\\
 \mathfrak k[U]&=\sum_{d=0}^3\int_{X_d}
           (|\nabla U_d|^2+m_d^2 |U_d|^2)
       +\sum_{d=1}^3 \kappa_d\int_{X_{d-1}}|R_d U_d-U_{d-1}|^2,\\
 L&=\frac M2\dot T^2+\frac12\|\dot U\|^2-\frac12\mathfrak k[U]
            +\frac b2\dot T^2\dot U_0^2 .
 \end{aligned}                                                        \tag{3}
```

The point gradient is absent. $T$ and $U_0$ are ordinary dynamical coordinates at the **same point**. The springs compare displacements at the same spatial location. The material interfaces and their fixed embedding are additional physical structure. The model has a preferred rest frame. It does not assume an instantaneous sum over the bulk.

**Well-posed rest system.** Use the direct sum of the spatial $H^1$ spaces and the point coordinate as the form domain. Each restriction costs one dimension. The elementary estimate
$|f(0)|^2\le2\int_0^1(|f|^2+|f'|^2)$
along the normal coordinate, integrated over the tangential coordinates, bounds every spring by the rest form. It follows from the fundamental theorem of calculus and Cauchy–Schwarz. Thus the closed positive form has a norm equivalent to the direct-sum $H^1$ norm. Fourier truncation on each torus proves compact embedding in $\mathcal H$. The associated $K$ has compact resolvent and gap $\omega\ge\min m_d$. A direct point evaluation of a general three-dimensional $H^1$ field would lack this trace estimate.

**Propagation and stability.** For fixed clock rate $v$ the only kinetic change is the positive point inertia $1+bv^2$. Multiply the wave equations by $\chi\dot U_d$ using one spacetime weight $\chi$ restricted from the ambient space. After integration by parts the spring terms at each interface combine into the time derivative of the spring energy there. The remaining bulk fluxes are $-\dot U_d\nabla U_d$ with magnitudes bounded by the local energy densities. Thus the derivative of weighted total energy is at most the integral of $(\chi_t+|\nabla\chi|)$ times energy, including the point and spring energies. Choosing a growing function of distance from the initially excited region minus elapsed time proves zero energy outside its unit-speed future cone. Lipschitz distance weights follow by approximation, and the identity extends from regular wave data by the closed energy norm. The spring term is local in this argument because restriction commutes with multiplication by the common weight.

There is no extra time-derivative mode. For the moving clock the point energy in velocities is
$M\dot T^2/2+\dot U_0^2/2+3b\dot T^2\dot U_0^2/2$.
The finite-speed estimate above concerns the rest or constant-rate linear system. For the autonomous quantum model we use a closed momentum band strictly inside $|p|\sqrt b<2M$, so no branch choice is needed for a multivalued velocity. Section 4 extends the propagation result to that coupled quantum system. An argument for arbitrary nonlinear classical states or relativistic quantum matter with a dynamical metric is outside this construction.

## 4. A finite response with infinitely many active bulk modes

Let $e$ be the unit point vector, $c_i=\langle e,e_i\rangle$. Here $B=b|e\rangle\langle e|$ is a rank-one local operator since the point has positive mass in the measure. Then

$$
 \mu=\langle e,\omega e\rangle=\sum_i k_i|c_i|^2,\qquad
 \sum_i k_i^2|c_i|^2=\mathfrak k[e]=m_0^2+\kappa_1 .
$$

Hence

$$
 b\min m_d\le\mathcal C=b\mu\le b\sqrt{m_0^2+\kappa_1},
 \qquad
 b\sum_{k_i>L} k_i |c_i|^2\le \frac{b(m_0^2+\kappa_1)}{L}.              \tag{4}
$$

This is a genuine infinite tower. The vector $e$ is in the form domain but outside the operator domain of $K$ because $\mathfrak k[e,U]$ contains $-\kappa_1 U_1(0)$, an unbounded functional of the $L^2$ norm. Thus $e$ cannot be a finite eigenvector sum. Moreover, an eigenvector whose bulk component vanishes has zero sheet component by testing the bulk equation against arbitrary smooth traces. Repeating down the interfaces then gives zero wire and point components. In particular all eigenvectors with $c_i\ne0$ reach the bulk.

The price of this construction is explicit. In the frequency basis $B_{ij}=b c_i c_j$ mixes distinct modes. Its diagonal alone suffices in (2) but does **not** give the full dynamical law. In fact a bounded local trace-class coupling supported on finitely many atoms has finite rank. If it also commutes with $K$ its range is an invariant finite-dimensional eigenspace sum. It cannot respond to infinitely many distinct frequencies. Strictly independent mode inertias would prohibit the present escape.

The point momentum $P_e=\sum_i c_iP_i$ exists as a Gaussian variable of variance $\mu/2$ in the free vacuum by (4). Equation (1) becomes exactly

$$
 D_p(P_e)=\max_v
 \left[pv-\frac M2v^2-\frac{bv^2}{2(1+bv^2)}P_e^2\right],
 \qquad
 F(M)=\mathbb E\frac{1}{M+bP_e^2}.                                  \tag{5}
$$

Here $F(M)$ is the inverse effective clock mass from the curvature at $p=0$ of the fiber ground energy. The limiting perturbation is a bounded function of the local mechanical momentum. All oscillator zero-point constants have been removed once at rest, with no velocity-dependent subtraction. In the static vacuum formula the whole contact has the distribution of one Gaussian momentum. Counting poles as if independent modes coupled separately would misidentify this system.

**Autonomous quantum propagation.** There is a useful extra check on this evasion. In the continuum on the specified momentum band, take local observables generated by bounded Weyl operators $\exp(i(U(f)+P(g)))$ with $f\in\mathcal H$, $g$ in the form domain and both supported in the indicated closed region. Include the bounded clock algebra at the point $o=X_0$. Then observables in regions $A,C$ commute at time separation $t$ whenever $|t|<\mathrm{dist}(A,C)$ in the ambient torus.

To prove it, let $\alpha^0$ denote free evolution under $H_0$ alone, leaving the clock fixed. Free Weyl operators evolve by transporting their smearings via the classical wave group. Indeed $U(f)+P(g)$ is the canonical symplectic pairing with data $(g,-f)$, so transport uses the inverse wave group on those data. Section 3 bounds the transported support. Disjoint supports give zero symplectic pairing and thus commuting Weyl operators. Commutation passes to the von Neumann algebras they generate.

The perturbation $D_p(P_e)$ in (5) belongs to the point algebra by bounded joint functional calculus of the clock momentum and the point momentum, whose exponential is a point Weyl operator. For any observable $O_A$ localized in $A$, its free transport commutes with that perturbation for the entire interval $|s|<\mathrm{dist}(A,o)$. Bounded-perturbation Duhamel evolution then gives $\alpha_s(O_A)=\alpha_s^0(O_A)$ over that interval. This identity also holds at zero time regardless of the location.

Take $0\le t<\mathrm{dist}(A,C)$. Because $\mathrm{dist}(A,C)\le\mathrm{dist}(A,o)+\mathrm{dist}(C,o)$, split $t=s+r$ with $s,r\ge0$ each strictly below the corresponding point distance or zero. Transport $O_A$ forward by $s$ and $O_C$ backward by $r$. Both transports agree with the free ones and their supports remain disjoint. Applying $\alpha_r$ to their zero commutator gives $[\alpha_t(O_A),O_C]=0$. Negative times follow by exchange. This concerns propagation of local operations. The initial vacuum may already carry correlations across the apparatus. Finite spectral truncations need not obey this support statement.

## 5. Does the bulk itself change the clock?

Yes, if the other parameters are fixed. Set $M=b=m_d=1$ for all $d$ in the chosen units, $\kappa_1=1/16$ and $\kappa_2=1$. Compare $\kappa_3=0$ and $\kappa_3=1$. The same field is present in both cases. This changes only its connection to the sheet. The following bounds concern exact vacuum curvatures in the two theories, each prepared at rest.

For $t\ge0$ write $F_d(n,t)$ for the effective diagonal stiffness of layer $d$ at tangential Fourier index $n\in\mathbb Z^d$ in the form $K+t^2$, after eliminating only higher layers. Begin with $F_3=1+t^2+4\pi^2 |n|^2$. With the argument $t$ suppressed,

$$
 R_d^{\rm sum}(n)=\sum_{j\in\mathbb Z}F_d((n,j))^{-1},\qquad
 F_{d-1}(n)=1+t^2+4\pi^2|n|^2+
                   \frac{\kappa_d}{1+\kappa_d R_d^{\rm sum}(n)} .
 \tag{6}
$$

Indeed a trace at the next lower layer sums the transverse Fourier coefficients. Given a lower value $x$, minimizing
$\sum_j F_j|y_j|^2+\kappa|\sum_j y_j-x|^2$
gives $\kappa |x|^2/(1+\kappa\sum_j F_j^{-1})$. This follows by Cauchy–Schwarz at fixed trace, with equality for $y_j$ proportional to $F_j^{-1}$, followed by scalar minimization. The transverse sum converges because $F_j\ge1+t^2+4\pi^2j^2$. Complex Fourier pairs are simply another basis for the real form. No extra factor for multiplicity is required in (6).

In particular $\langle e,(K+t^2)^{-1}e\rangle=1/F_0(t)$ by minimizing the form at unit point value. The elementary scalar integral for a square root and positive spectral summation give

$$
 \mu=\frac2\pi\int_0^\infty\left(1-\frac{t^2}{F_0(t)}\right)dt .
 \tag{7}
$$

This is a resolvent calculation of a stationary expectation. Eliminating the higher layers here does not replace the time evolution by an instantaneous boundary law.

Connecting the bulk raises $F_2$ strictly and hence raises $F_1,F_0$ through (6). For a numerical lower bound it suffices to follow the zero tangential indices and $1/2\le t\le1$. In this interval $R_d^{\rm sum}\le4/5+1/12<1$ using the two nonzero tails of $\sum_j(4\pi^2j^2)^{-1}$. Every zero-index $F_d$ is at most three. Let $\Delta$ denote connected minus disconnected. Keeping just the zero-index difference in each transverse sum gives

$$
 \Delta F_2\ge\tfrac12,\qquad
 \Delta F_1\ge\frac{\Delta F_2}{4\cdot9},\qquad
 \Delta F_0\ge\frac{\Delta F_1}{17^2\cdot9}.
$$

Here the factors $4,17^2$ bound $(\kappa^{-1}+R^{\rm sum})^2$ and the nines bound the two stiffness factors when differencing reciprocals. Integrating only this interval in (7) gives $\Delta\mu>4\cdot10^{-8}$.

Write $s_\pm=\mu_\pm/2$ with the plus sign denoting connection, so $1/2\le s_-\le s_+<13/25$ by (4). For standard normal $Z$, the inverse mass decreases by

```math
 F_-(1)-F_+(1)
 =\frac{\Delta\mu}{2}\,
 \mathbb E\frac{Z^2}{(1+s_- Z^2)(1+s_+ Z^2)}
 \ge\frac{\Delta\mu}{\pi(1+2s_++3s_+^2)}
 >4\cdot10^{-9}.
```

Use Cauchy–Schwarz and $(\mathbb E|Z|)^2=2/\pi$. The bound is deliberately conservative. The [replay](local.txt) at transverse Fourier cutoff 24 estimates a drop near $8.90\cdot10^{-7}$. That last decimal exercise is not a certified continuum value. The explicit lower bound uses the untruncated sums.

Changing the bare clock inertia, the wire stiffness or the ground state could also change the observed curvature. The comparison requires them to be calibrated. A single clock-mass reading cannot establish what is on the other side of the contact.

## 6. A finite visible comparison without resolving a hidden mode

A response distinct from a fitted clock phase can be obtained at a finite time. Keep the connected model of §5. Start two independent identical copies, each in a pure visible clock packet times the hidden rest vacuum $\Omega$. Put half the packet probability in $0.99\le p\le1$ and half in $|p|\le1/20$. Prepare and compare the copies at the same elapsed time $t=1/2$, with no spread in that time assumed. This ideal protocol reads the projector antisymmetric under exchange of the **two visible clocks**, leaving the hidden systems alone. It presupposes the joint measurement and the specified pure preparation.

For the hidden output $\chi_p=e^{-it(H_0+D_p)}\Omega$ in a fiber, the elementary swap identity gives

```math
 P_{\rm anti}=\tfrac12(1-\mathrm{tr}\,\rho_{\rm clock}^2)
 =\tfrac12\mathbb E_{p,r}\left[1-|\langle\chi_p,\chi_r\rangle|^2\right].
 \tag{8}
```

The momenta on the right are independent draws from the packet distribution. To see the formula, the reduced kernel at $p,r$ is the initial packet kernel times the hidden overlap. Tracing its square gives the expectation. Identical pure visible evolution alone has zero antisymmetric probability.

### A two-quantum component remains after a finite time

Let $X=P_e=\sqrt s Z$ with $s=\mu/2$ and $f=\omega^{1/2}e/\sqrt{\mu}$, a unit one-particle vector. The normalized two-quantum state in $f$ corresponds in the vacuum momentum representation to $(Z^2-1)/\sqrt2$ up to a phase. Functions of $X$ times the vacuum have all their quanta in $f$, so the entire two-quantum projection of $D_p\Omega$ has magnitude

$$
 c=\frac{|\mathbb E[(Z^2-1)D_p(X)]|}{\sqrt2}
   =\frac1{\sqrt2}\mathbb E\left[\frac{v_p^2 X^2}{1+v_p^2}\right].
$$

For the second equality integrate the Gaussian by parts and use the derivative of the optimizing expression in (5). The unique maximizing velocity obeys
$p=v_p(1+X^2/(1+v_p^2)^2)$.
In the high packet $v_p\ge p/(1+X^2)$. Thus for $\lambda=49/50<0.99^2$,

```math
 c\ge\frac{\lambda}{\sqrt2}
      \mathbb E\frac{X^2}{\lambda+(1+X^2)^2}
 \ge\frac{\lambda\,2s}{\sqrt2\,\pi(\lambda+1+2s+3s^2)}
 >0.059 .
 \tag{9}
```

The second inequality again uses Cauchy–Schwarz. The last expression increases on $1/2\le s\le13/25$, so the lower endpoint suffices.

The energy of one quantum in $f$ has mean $\langle f,\omega f\rangle=(17/16)/\mu\le17/16$. Each quantum has energy at least one. In the two-quantum vector the expected excess above two is at most $1/8$, hence at least $7/8$ of its squared norm lies at energies at most three. No assumption on the number of higher modes enters this estimate.

Subtract the scalar $p^2/4$ from $D_p$ to give the bounded perturbation $W_p$ of norm at most $1/4$. This changes no projection probability. In the first Duhamel term the transition to rest energy $E$ is multiplied, up to a phase, by $`t\,\mathrm{sinc}(Et/2)`$ where $\mathrm{sinc}(x)=\sin(x)/x$. Indeed $H_0\Omega=0$ and integrating the remaining free phase gives this factor. The projected first-order norm on two-quantum energies at most three is therefore at least
$`t c\sqrt{7/8}\,(1-(3t/2)^2/6)`$.
Iterating Duhamel once more while keeping the remaining propagator unitary bounds the full norm error by $`t^2\|W_p\|^2/2\le t^2/32`$. This argument never applies powers of $H_0$ to a singular contact state.

For the low packet the norm difference from vacuum up to a phase is at most $t(1/20)^2/2$ using $D_r$ directly. The distance between rank-one projectors is $\sqrt{1-|\langle\chi_p,\chi_r\rangle|^2}$ in operator norm. Its triangle inequality through the vacuum projector gives the lower bound for opposite bands

```math
 d_*=\frac12(0.059)(0.93)\frac{29}{32}
                 -\frac{1}{128}-\frac{1}{1600}
       =\frac{105123}{6400000}.
```

Here the high-state distance to the vacuum dominates its norm on the selected two-quantum projection. Half the independent draws are on opposite bands. Consequently

```math
 \boxed{P_{\rm anti}\ge d_*^2/4>1/15000.}
```

The physical readout is entirely on the visible copies. The projected pair was used to bound its probability in the calculation. Noise, impure inputs, correlated copies, other environments and timing uncertainty could imitate this outcome. The probability test distinguishes the coupled preparation from pure visible-only evolution. It does not isolate the bulk spring. The independent comparison in §5 does that under its own calibration assumptions.

## 7. Checks and limits

Run `python local.py` with ordinary Python 3 and assertions enabled. The [script](local.py) checks the constants of §§5–6 using rational inequalities. It separately evaluates (6) on Fourier boxes with $|n_j|\le N$, including both signs in each transverse sum. The integral in (7) uses $t=\tan\theta$, followed by Simpson quadrature. The displayed inverse mass uses an ordinary Gaussian integral truncated at twelve standard deviations. Only the analytic inequalities supply the rigorous continuum lower bounds.

The obstruction uses positive kinetic corrections, a gap, fixed couplings, the ordinary vacuum representation and local support. No cancellation by counterterms, indefinite kinetic sectors, new modes at each cutoff or change of representation was tested. The escape specifies a point-supported mechanical coordinate and material interfaces of different dimensions. It gives a positive dynamical finite-response example including an actual three-dimensional field with arbitrarily high frequencies. Deriving those material components from a homogeneous three-dimensional microscopic theory, coupling them to gravity, and realizing the coherent clock comparison are separate open tasks.
