[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Write.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Quantum propagation through the nonlinear writer

[Guide](README.md) · [Classical reference](../Local-Record/Lift.md) · [What can be decided](Decision.md) · [Checks](Checks.md)

**Result and regime.** In the two-symmetry branch of the four-field model there is a positive spatially discrete quantum theory with every clock, input, storage and output variable dynamical. The resulting states become reliably distinguishable in a receiving region during the read window as the mesh is refined **and** the total action in units of $\hbar$ grows sufficiently rapidly. We prove this for the full nonlinear evolution on the finite interval of the experiment, without linearizing the quantum Hamiltonian, conditioning on a favourable clock path or assuming vacuum noise stays small.

The estimate is a joint semiclassical and spatial limit. It does not construct a continuum interacting quantum field theory at fixed action or an exact quantum Einstein constraint algebra. The matter dynamics are quantized after reduction. [Decision](Decision.md) identifies the gravitational statements that survive in this regime.

## 1. What is held fixed

Use the same classical action, couplings, clock origin, initial geometry and preparation as [the four-dimensional writer](../Local-Record/Lift.md). In particular $k=K=10^{12}$. Use $`C=\sqrt k\,\chi`$ and $Q=(C,X,q,W)$ as coordinates on the target, and denote by $G$ its metric in these coordinates. Then

```math
 d\ell^2=a^2 dC^2+dX^2+(dq+l\,dX)^2+dW^2,\quad
 a=1+(100/k)h(\chi)H(q)\sin W .
```

The shear $l$, the gate $h$ and the asymmetric response $H$ are precisely those of Lift §1. There is no gate prescribed as a function of coordinate time. Set $s=\log t$, $t=R$, $0\le s\le S=\log(101600)$. The continuum matter action after integrating the symmetry orbits is

```math
 \tfrac12\int\big(Q_s^T G Q_s-e^{2s}Q_x^T G Q_x\big)\,dx\,ds .
```

The expansion factor is fixed by the choice of area coordinate, with proper time determined by the constraints. Define $A=G^{-1}$ and $P=G Q_s$. The reference solutions $Q^c,P^c$ refer to the two different sign launches. In either one, $P_W=W_s$.

The eigenvalues of $G,A$ lie in $[1/2,2]$. The shear and its inverse have norm at most $1.2$, and $|a-1|\le10^{-10}$. Both matrices have bounded derivatives through order three on the entire target. We use the coarse bound 1 for each of these three derivative norms, with the ordinary Euclidean norms of the chosen canonically normalized field coordinates. Indeed the shear derivatives through order three are bounded by $100 k^{-j/2}$ at order $j=1,2,3$ by the cosine formula. The two ramp widths in $C$ are 1000 and 2000. Differentiating $630u^4(1-u)^4$ up to twice bounds all three rescaled ramp derivatives in magnitude by one. The ramps never vary at the same point. Derivatives of $H$ through order three have magnitude at most 4. The product and reciprocal rules applied to $a^{\pm2}$ and the shear block give the stated bound with slack. The joins are $C^3$. Bounded third derivatives suffice.

The dimensionless parameter $\eta>0$ is the commutator scale in these units. Equivalently, set $\hbar=1$ and multiply the **whole** reduced action, including gravity, by $1/\eta$. This leaves the classical trajectories and the ratio of matter to gravitational couplings unchanged. It increases the preparation and clock costs in quantum units. Shrinking $\eta$ is a physical resource assumption.

## 2. A local regulator with no unused classical driver

Divide $[0,\pi]$ into $N$ cells of width $b=\pi/N$ with centres $x_i=(i+1/2)b$, $`0\le i<N`$. Use reflecting ends, forward differences $D_b$ between neighbouring centres and the arithmetic mean $m_b$ at each interior bond. A sum over bonds excludes missing exterior neighbours. Define

```math
 \widehat P_i=-i(\eta/b)\partial_{Q_i},\qquad
 \widehat{\mathcal H}_s=\frac b2\sum_i\widehat P_i^T A(Q_i)\widehat P_i+
 \frac{b e^{2s}}2\sum_{i\sim i+1}
   (D_bQ)_i^TG((m_bQ)_i)(D_bQ)_i . \tag{1}
```

Use the flat Lebesgue measure on all $4N$ real variables and divergence ordering in the first term. The momentum denotes a density. This is a specified positive quantization, not an assertion that ordering or target coordinates are unique. Each site has a full infinite-dimensional Hilbert space. The unperturbed equation is $`i\eta\,\partial_s\Psi=\widehat{\mathcal H}_s\Psi`$. Clock and output operators occur inside the coefficients. The only explicit time dependence is the area term already in the reduced action. Interactions use site variables and nearest neighbours. At finite spacing the lattice has no exact relativistic propagation theorem here.

For each fixed $N,\eta$ the form domain is the common dense intersection of $H^1(\mathbb R^{4N})$ with the domain of multiplication by the bond differences. The positive forms are closed by uniform equivalence to the corresponding sum of squares plus the norm. They depend smoothly on $s$. The constant-form-domain evolution theorem, for example [Balmaseda, Lonigro and Pérez-Pardo, theorem 3.1](https://arxiv.org/pdf/2306.10203#page=4), gives a unitary propagator preserving that domain and a strong solution for initial vectors in the operator domain. We use Gaussian data there. No finite field-amplitude or number truncation is invoked.

## 3. Compare with the continuum, not a fitted discrete solution

Put $q_i^c(s)=Q^c(s,x_i)$, $p_i^c(s)=P^c(s,x_i)$. Let $\mathcal H_s$ denote the classical version of (1), and use gradients in the cell inner product $\langle u,v\rangle_b=b\sum u_i^T v_i$. Write
$$
 (q^c)'=\nabla_p\mathcal H_s(q^c,p^c),\qquad
 (p^c)'=-\nabla_q\mathcal H_s(q^c,p^c)+\rho(s) .
$$
Only the second equation has a spatial residual. For the fixed classical data there is a constant $C_{\rm sp}$ independent of $N$ and sign with

```math
 \sup_{0\le s\le S}\|\rho(s)\|_b\le C_{\rm sp} b. \tag{2}
```

Indeed the continuum force consists of the on-site derivative of the inverse kinetic form, the divergence of $t^2G(Q)Q_x$, and the local term $-t^2 Q_x^T(\partial G) Q_x/2$. The on-site term is exact. On a bond the flux $G(m_b q^c)D_b q^c$ differs from the true midpoint flux by $O(b^2)$ by Taylor expansion, hence its differenced divergence has error $O(b)$. Each local gradient term is the average of the adjacent bond terms and differs by $O(b)$. Even continuation gives the missing face with zero difference and flux at either end. Uniform spatial bounds through three derivatives suffice, with bounded weak third derivatives allowed. These follow on the finite interval by twice spatially differentiating the characteristic equations of Lift §2, using bounded derivatives of the target connection through two and the stated launch regularity. The derivative equations at each order are linear in the highest derivatives with bounded lower-order sources. The constants can depend strongly on the interval and the prescribed action.

## 4. A modulated energy with constants independent of mesh size

Write $r=Q-q^c$ and $u=\widehat P-p^c$. We use the expectation of the Hamiltonian minus its classical tangent plane at the sampled solution. This choice cancels large spatial differences before estimating anything. Denote the relative form, without taking an expectation, by

```math
 F_s=\widehat{\mathcal H}_s-\mathcal H_s(q^c,p^c)
   -\langle\nabla_q\mathcal H_s,r\rangle_b
   -\langle\nabla_p\mathcal H_s,u\rangle_b .
```

The classical gradients are at $(q^c,p^c)$. In the translated position and momentum frame each site or bond contributes a block with arguments as follows.

| Block | Coefficient $B$ | Centre $x$ | Change $y$ | Centre $z$ | Change $v$ |
|---|---|---|---|---|---|
| Site | $A$ | $q^c$ | $r$ | $p^c$ | $u$ |
| Bond | $G$ | $m_b q^c$ | $m_b r$ | $t D_b q^c$ | $t D_b r$ |

For each block, with the two factors containing momenta kept on the outside, the expected remainder before multiplication by $b$ is
$$
 \tfrac12\langle v\Psi,B(x+y)v\Psi\rangle
 +\Re\langle v\Psi,[B(x+y)-B(x)]z\Psi\rangle
 +\tfrac12\langle\Psi,z^T[B(x+y)-B(x)-DB(x)y]z\Psi\rangle . \tag{3}
$$
Here the square brackets in (3) group ordinary matrix differences. There is no differentiation of an operator coefficient past a quantum momentum. Set $Z\ge1$ large enough to bound all $|z|$ and take $L\ge Z$ bounding $|x'|$ and $|z'|/Z$ for both signs. Such finite bounds are independent of $N$ by the classical derivative estimates. Define

```math
 U^2=\mathbb E(\|u\|_b^2+t^2\|D_b r\|_b^2),\quad
 R^2=\mathbb E\|r\|_b^2,\quad
 {\cal E}=\mathbb E F_s+6 Z^2 R^2 .
```

The expectation means a quadratic form, including for the squared norm of a vector of operators. No joint probability law of $r,u$ is required.

Let $`V=\|v\Psi\|`$, $`Y=\|y\Psi\|`$ for one block, with tensor norms on the component columns. By Taylor's inequality (3) is at least $V^2/4-ZVY-Z^2Y^2/4\ge V^2/8-9Z^2Y^2/4$. The upper estimate is $V^2+ZVY+Z^2Y^2/4$. The weighted sum of $Y^2$ over both kinds of blocks is at most $2R^2$ by convexity. Therefore
$$
 \frac18(U^2+Z^2R^2)\le {\cal E}\le 8(U^2+Z^2R^2). \tag{4}
$$

With the translated deviations held fixed, $v'=0$ on sites and $v'=v$ on bonds. Bound the partial derivative of the three terms in (3) in order by
$$
 (2+L/2)V^2,\qquad (1+2L)ZVY,\qquad 3 L Z^2Y^2/4 .
$$
For instance the derivative of the matrix remainder with respect to $x$ uses the second-order remainder of $DB$, so is bounded by $|x'||y|^2/2$. Thus the total partial derivative is bounded in magnitude by $L(4U^2+4.5 Z^2 R^2)$.

The exact expectation identities are

```math
 \begin{aligned}
 \frac{d}{ds}\mathbb E F_s
 &=\mathbb E(\partial_s F_s)_{r,u}
    -\Re\langle\rho,\mathbb E V_p\rangle_b ,\\
 (R^2)'&=2\Re\mathbb E\langle r,V_p\rangle_b,\qquad
 (V_p)_i=A(Q_i)\widehat P_i-A(q_i^c)p_i^c .
 \end{aligned} \tag{5}
```

For the first line the real part takes the symmetrized velocity. The second line uses the real part of the form with $r\Psi$ on the left and $V_p\Psi$ on the right. The norm of this ordered velocity difference is at most $2U+ZR$. These identities follow by translation in phase space. In the frame centered on $q^c,p^c$ the generator, up to a scalar, is $F_s+\langle\rho,r\rangle_b$. Only the residual generates a commutator in the first line. We give the domain details below.

The absolute contribution of the added position term is at most $12 Z^2 R(2U+ZR)\le 12Z U^2+24Z^3 R^2$. The residual contributes at most $`1.5(U^2+Z^2R^2)+\|\rho\|_b^2`$ using twice the product bound. Combining with (4),

```math
 {\cal E}'\le 256 L{\cal E}+\|\rho\|_b^2,\qquad
 \boxed{\ U^2+Z^2 R^2\le
 8e^{256LS}\left({\cal E}(0)+\int_0^S\|\rho\|_b^2ds\right).\ } \tag{6}
```

The prefactor is intentionally crude. It is not a practical estimate of the number of cells needed. Its independence of $N,\eta$ is what allows the two limits to be taken together.

## 5. Why (5) is a form identity

For fixed $N,\eta$ one can work entirely with the original positive Hamiltonian. The time derivative of its expectation is the expectation of its explicit derivative. For a strong solution this follows by differencing the two quadratic forms, using form continuity, $`\widehat{\mathcal H}_s\Psi(s)=i\eta\Psi'(s)`$ and the cancellation of the real part of the Schrödinger contribution. Equivalently use the common-domain form evolution theorem above. The needed continuity in the form norm follows also from strong continuity of the vector and of its Hamiltonian image, local equivalence of form norms and the estimate on the form difference at nearby times.

Here are regularizations for the linear and quadratic tangent terms. The momentum expectation equations follow by testing with translations of all $Q_i$ by a fixed vector times a real parameter $\lambda$. These bounded unitaries preserve the form domain, as do multiplication by phases linear in $Q$. Divide the integrated commutator equations by $\lambda$ and take $\lambda\to0$. Translations are strongly continuous in the form norm, first on compact smooth functions, then by density. The translated Hamiltonian difference quotients as forms are bounded by a fixed multiple of the squared form norm for $|\lambda|\le1$, using the bounded first derivatives of $G,A$, and linearity of differences in the bond variables. For the phases the momentum shifts are constants. Thus the first moments satisfy the canonical equations with the derivatives of the forms, including the symmetrized velocity. These arguments require no uniformity in $N$ at this domain step.

For the missing position norm use bounded smooth truncations of $`\|Q\|_b^2`$, for example $`\|Q\|_b^2/(1+\|Q\|_b^2/M)`$, whose gradient norms in the cell metric are at most twice their square root. Their expectations obey the integrated first-derivative bound from the kinetic form by the product rule. The square roots of the expectations grow by at most the integral of the root mean squared ordered velocity, finite on every compact time interval for fixed $N,\eta$. Monotone convergence gives a uniform position moment on that interval, including the free uniform coordinates. One may now remove truncations by dominated convergence in the integrated identity for the translated square. Differentiating the original tangent subtraction then gives (5). In particular the proof does not assign a positive spectral meaning to a moving-frame Hamiltonian with a linear residual potential.

## 6. What the initial state costs

Use the cell normalization on coordinates and momentum densities. At $s=0$ take independent real Gaussian packets per site and component, translated by the sampled classical data, with
$$
 {\rm Var}(Q_i^\alpha)=\eta/2,\qquad
 {\rm Var}(P_i^\alpha)=\eta/(2b^2).
$$
These saturate the uncertainty relation $[Q_i^\alpha,P_j^\beta]=i\eta\delta_{ij}\delta_{\alpha\beta}/b$. Only the input momentum is translated differently between signs, inside the original support. The clock and meter are not classical or sharply fixed in these states. With the four components,
$$
 R^2(0)=2\pi\eta,\qquad
 U^2(0)\le 6\pi\eta/b^2.
$$
In fact the momentum part is $2\pi\eta/b^2$, and each first difference has position variance $\eta/b^2$ per component. For $b\le1$, (2), (4) and (6) give
$$
 \boxed{\displaystyle
 \sup_{s\le S}(U^2+Z^2R^2)
 \le C\big(\eta/b^2+b^2\big),\quad
 C=8e^{256LS}\big[8\pi(6+2Z^2)+S C_{\rm sp}^2\big].} \tag{7}
$$
One may use the smaller residual integral in (6) instead. For example $\eta=b^4$ makes the bound tend to zero like $b^2$. The same argument propagates any preparation with vanishing initial modulated energy. It does not assume a Gaussian state after launch.

**Why the same proof cannot take the fixed-action continuum limit.** Even with entanglement at launch the ordinary sum of all the fluctuation energies has a floor. For each disjoint adjacent pair and component define $r_-=(r_{2i}-r_{2i+1})/\sqrt2$ and $u_-=(u_{2i}-u_{2i+1})/\sqrt2$. These have commutator $i\eta/b$. The contribution at launch from the pair's two momenta and its internal bond is at least

```math
 b\,\mathbb E(u_-^2+2r_-^2/b^2)\ \ge\ \sqrt2\,\eta/b
```

by the uncertainty product. Sum over all four components and $\lfloor N/2\rfloor$ disjoint pairs. This gives the same order $\eta/b^2$ from below. Vanishing **unsubtracted** mean-square phase-space error is possible in the refinement limit precisely if $\eta/b^2\to0$. It is stronger than demanding one reliable sign. This argument is not a no-go theorem for finite-action quantum records, for a renormalized continuum limit, or for locally smeared errors. It identifies the exact cost of this strong notion of tracking.
