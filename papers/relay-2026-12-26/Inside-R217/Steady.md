# How much of the second field survives a whole turn?

**Daniel John Murray · The Bounded Observer · R217 · Analytical draft for review**

[Guide](README.md) · [Moving cost](Budget.md) · [Binding](Binding.md) · [Noisy observations](Channels.md)

Suppose a pair of waves carries a record by rotating together. One can bind even on its own. Close to its wave front a single cycle takes a long time, so a weak signal in the other field might still be readable by averaging over a full turn. We bound that entire opportunity for observation. The estimate grants access to the second field in all of space, even to its first derivatives.

## 1 · The estimate

Write $b$ for the velocity of the pair. The two wave operators have drift vectors $\alpha_i$ and positive definite spatial matrices $G_i$. Put

$$
 w_i=b-\alpha_i,\qquad
 \tau_i^2=1-w_i^TG_i^{-1}w_i,\qquad H_i=G_i-w_iw_i^T .
$$

Work inside both open velocity ellipsoids. Approach a compact patch of the first boundary strictly inside the second, so that

$$
 a=\tau_1^2\downarrow0,\qquad \tau_2^2\ge\rho>0 .
$$

We call field 2 the fast field on this patch. The terminology need not order the two speeds in other directions. Assume a finite-energy steadily translating and rotating solution

$$
 \phi_i(t,X)=e^{i\omega t}U_i(X-bt),\qquad U_i\in H^1(\mathbb R^3;\mathbb C)
$$

of the mixed model below. Its signed total rotation charge has magnitude $q>0$. Assume the rate is at or below the unbound linear threshold, $|\omega|\le\tau(b)$, or that the second variation of the moving action has finite negative index at fixed charge. This includes constrained local minima and global minimizers.

For all sufficiently small $a$ there is a constant $C$, independent of $a,q$ and the particular profile, such that

```math
 \boxed{\ 
 \int_0^{2\pi n/|\omega|}\!\!\int_{\mathbb R^3}
 \big(|\phi_2|^2+|\nabla_X\phi_2|^2+|\partial_t\phi_2|^2\big)\,dX\,dt
 \ \le\ C n\big(\sqrt a\,q^2+a q\big) .
 \ } \tag{1}
```

One may restrict the integral to any measurable part of the observation window, including a moving region. The integration can begin at any time. The constants throughout can depend on the supplied laws, the fixed chart and the boundary patch. The estimate is small for fixed bounded charge and a fixed number $n$ of turns. The long duration is already included.

## 2 · Energy, charge and the threshold

Write $x=|\phi_1|^2$, $y=|\phi_2|^2$, $S=x+y$, $x_1=x,x_2=y$ and

$$
 V=\tfrac12 S+\tfrac12|\phi_1-\phi_2|^2
   -\gamma\frac{xy}{1+S}-\kappa\sum_{i=1}^2\frac{x_i^2}{1+x_i},
 \qquad
 \kappa>0,\quad\gamma\ge0,\quad c=1-2\kappa-\gamma/2>0 .
$$

Use the real inner product on the two components of each complex field. With $\pi_i=(\partial_t+\alpha_i\cdot\nabla)\phi_i$ the equations are

$$
 (\partial_t+\alpha_i\cdot\nabla)\pi_i-G_i:D_X^2\phi_i+
 \nabla_{\phi_i} V=0 .
$$

Define the total charge $Q=\sum_i\int(i\phi_i)\cdot\pi_i$. By conjugating both fields we can take $Q=q>0$. Let $F_b$ be the moving energy and $F_2$ its quadratic part, with the subscript 2 here indicating polynomial degree. Explicitly,

```math
 F_b=\frac12\sum_i\int \big(|\pi_i+w_i\cdot\nabla\phi_i|^2+
 |\nabla\phi_i|_{H_i}^2\big)+\int V,\qquad
 F_2=F_b+\int\left(\gamma\frac{xy}{1+S}+\kappa\sum_i\frac{x_i^2}{1+x_i}\right).
```

The norm with $H_i$ contracts the spatial gradient of each real component. All spatial integrals are over the entire chart. Put $\tau(b)=\inf_{Q>0}F_2/Q$ over finite-energy states with arbitrary momenta.

A rotating translating solution is critical for $F_b-\omega Q$. The momentum variation gives $\pi_i+w_i\cdot\nabla\phi_i=i\omega\phi_i$. The field variation gives the profile equations below, also obtained by direct substitution. Varying the common amplitude of both fields and momenta by $\sqrt\theta$ and differentiating at $\theta=1$ gives

$$
 F_2-\omega q=\int B,\qquad
 B=\gamma\frac{xy(2+S)}{(1+S)^2}
       +\kappa\sum_i\frac{x_i^2(2+x_i)}{(1+x_i)^2}
 \le(\gamma/4+\kappa)S . \tag{2}
$$

The last bound uses $4xy\le S^2$ and $s(2+s)\le(1+s)^2$ for $s\ge0$. Thus $\omega>0$ and

```math
 \tfrac12\sum_i\int
 \left(|\pi_i+w_i\cdot\nabla\phi_i|^2+
       |\nabla\phi_i|_{H_i}^2+c|\phi_i|^2\right)\le\omega q . \tag{3}
```

For clarity, subtract $\lambda Q$ from the left side of (3). Completion of the squares gives, inside the half sum,

```math
 |\pi_i+w_i\cdot\nabla\phi_i-i\lambda\phi_i|^2
 +|\nabla\phi_i+i\lambda H_i^{-1}w_i\phi_i|_{H_i}^2
 +(c-\lambda^2/\tau_i^2)|\phi_i|^2 ,
```

since $1+w_i^TH_i^{-1}w_i=1/\tau_i^2$. Taking $\lambda=\sqrt{ca}$ gives $\omega\ge\sqrt{ca}$ for $a\le\rho$. For an upper bound on $\tau(b)$ set the second field to zero. The remaining quadratic mass coefficient is two. Use the same squares with this coefficient and $\lambda=\sqrt{2a}$. Give the first component a real broad compact envelope times $e^{-i\lambda (H_1^{-1}w_1)\cdot X}$ and choose the momentum killing the first square. Charge density is $\lambda|\phi_1|^2/a$, while the only excess cost is the envelope gradient, negligible per charge under dilation. Therefore

$$
 \sqrt{ca}\le\omega\le\tau(b)\le\sqrt{2a}. \tag{4}
$$

**Why finite negative index suffices.** If $\omega>\tau(b)$ there is a compact smooth test state $Z$ with $F_2(Z)-\omega Q(Z)<0$ by density. At the vacuum the Hessian on this state is twice that negative value. Translate $Z$ arbitrarily far from the profile. The correction tends to zero since the nonlinear Hessian vanishes at zero and is bounded in magnitude by a constant times the field magnitude, by the bounded third derivatives of the rational terms. The background has arbitrarily small $L^2$ tails. Disjoint sufficiently distant translates yield a negative definite subspace of arbitrarily high dimension by locality. Intersecting with the tangent to fixed charge loses at most one dimension. The same argument works for any finite-codimension restriction. Thus finite index implies the upper bound in (4). A constrained local minimum at nonzero charge has index zero on the tangent, by the second derivative test and regularity of the charge constraint under amplitude scaling. This argument uses the availability of distant disturbances in an unbounded medium.

**Unequal self-attractions.** The proof also covers the full parameter range of [Binding §2](Binding.md). Replace the two occurrences of the self-coefficient in each sum by the corresponding $\kappa_i$ and use the positive lower coefficient $c$ defined there. In (2) the upper bound becomes $B\le\gamma xy/S+\kappa_1x+\kappa_2y$, with the first term zero at $S=0$. Retaining the alignment term in $F_2$ gives exactly the lower bound (3) by that definition of $c$. In the following force formula use $\kappa_i$ in $N_i$. The same estimates then apply when one of the two self-attractions is absent.

## 3 · Separating the spatial frequencies

Use a fixed linear change giving $G_1=I$ and rotate the axes to put $w_1$ along the first axis. The volume factor from the fixed transformation is absorbed into constants. Write $z=(z_1,z_\perp)$ for these spatial coordinates. Then $H_1=\mathrm{diag}(a,1,1)$ and $H_2$ is bounded and uniformly positive definite. From (3) and (4),

```math
 \|U\|_2^2+\|\nabla_\perp U\|_2^2\le C\sqrt a\,q,\qquad U=(U_1,U_2). \tag{5}
```

The estimate by itself would only bound the integrated signal over a whole rotation by order $q$. The next step uses the field equations.

Take the spatial Fourier transform with gradient represented by $ik$. The equations take the form

```math
 \begin{pmatrix} A&-1\\-1&D\end{pmatrix}
 \binom{\widehat U_1}{\widehat U_2}
 =\binom{\widehat N_1}{\widehat N_2},
 \quad
 A_i=2-\omega^2+2\omega w_i\cdot k+k^T H_i k,\quad A=A_1,\ D=A_2 .
```

Here $N_i$ is the attractive part of the force. At the profiles let $x_i=|U_i|^2$ and $S=x_1+x_2$. For $j\ne i$,

$$
 N_i=2\gamma\frac{x_j(1+x_j)}{(1+S)^2}U_i
      +2\kappa\frac{x_i(2+x_i)}{(1+x_i)^2}U_i.
$$

In particular $|N|\le C\min(|U|,|U|^2)$, using cubic vanishing at the origin and the global linear bound. The fast equation alone gives

```math
 D\ge 1.8+d|k|^2,\qquad
 \|U_2\|_{H^2}^2\le C\sqrt a\,q \tag{6}
```

for some fixed $d>0$ and small $a$. Indeed absorb the linear term with half of $k^TH_2 k$, at cost $O(\omega^2)$, then use $D\widehat U_2=\widehat U_1+\widehat N_2$ and (5).

**Low longitudinal frequencies.** On $|k_1|\le1/(40\sqrt a)$ we have $A\ge1.8+|k_\perp|^2$ for sufficiently small $a$ by (4) and $|w_1|\le1$. Thus $AD-1$ is bounded below by a fixed positive fraction of $AD$. Inverting gives

$$
 |\widehat U_2(k)|\le \frac{C}{1+|k|^2}|\widehat N(k)|.
$$

To exploit this bound, first use the two-dimensional inequality
$`\|h\|_4^2\le C\|h\|_2\|\nabla h\|_2`$ on a transverse plane. For smooth compact data bound $|h|^2$ in each of the two directions by the integral of $2|h||\partial_jh|$ along the line. Multiply the two bounds, integrate over the plane and apply Cauchy–Schwarz. The result extends by density and applies to $|U|$ since its gradient is bounded by the vector gradient. Using the quadratic force bound, the triangle inequality in the longitudinal transform and Plancherel transversely gives

```math
\begin{aligned}
 \sup_{k_1}\|\widehat N(k_1,\cdot)\|_{L^2_{k_\perp}}
 &\le C\int\|U(z_1,\cdot)\|_{L^4_{z_\perp}}^2\,dz_1\\
 &\le C\|U\|_2\|\nabla_\perp U\|_2
 \le C\sqrt a\,q .
\end{aligned}
```

Consequently the low contribution to $`\|U_2\|_{H^1}^2`$ is at most

```math
 C\int_{\mathbb R}\frac{\|\widehat N(k_1,\cdot)\|_2^2}{1+k_1^2}\,dk_1
 \le C a q^2 .
```

**High longitudinal frequencies.** On the complement $(1+|k|^2)^{-1}\le1600a$. Equation (6) bounds the high contribution to the same norm by $Ca^{3/2}q$. Thus

```math
 \boxed{\ \|U_2\|_{H^1}^2\le C(aq^2+a^{3/2}q).\ } \tag{7}
```

Time and canonical derivatives obey the same estimate since they are $i\omega U_2-b\cdot\nabla U_2$ and $i\omega U_2-w_2\cdot\nabla U_2$ up to translation and phase rotation. Multiplication by $2\pi n/\omega$ and (4) prove (1). Neither compactness of a family of shapes nor a unique ground state was used.

The radial growth, subthreshold rate and specific linear mixing were used explicitly. The Fourier argument also works for a fixed positive definite vacuum mass matrix with scalar entries on the internal pairs. For the low estimate choose the slab narrow enough to retain a fixed fraction of this matrix after subtracting the linear frequency terms and half the fast gradient. The same inversion works if the remainder still obeys both force bounds.

## 4 · Point samplers, changes of frame and limits

For a point sampler of the field amplitude, Fourier inversion split at radius $R$ gives in three dimensions

```math
 \|f\|_\infty\le C(R^{1/2}\|\nabla f\|_2+R^{-1/2}\|\nabla^2 f\|_2).
```

Indeed the integrals of $|k|^{-2}$ inside that ball and $|k|^{-4}$ outside it are proportional to $R$ and $R^{-1}$. Optimize over $R$ and apply (6) and (7). Even along an arbitrarily moving sampling point $X(t)$,

```math
 \int_0^{2\pi n/|\omega|}|\phi_2(t,X(t))|^2\,dt
 \le C n(a^{1/4}q^{3/2}+a^{1/2}q).
```

This estimate concerns field values. Point derivatives would need further regularity.

A comoving instrument may use the fast wave's own time and spatial units. Define $Y=G_2^{-1/2}(X-\alpha_2 t)$, $V_2=G_2^{-1/2}w_2$, and let $P_\parallel,P_\perp$ be the projections along and transverse to $V_2$ in these normalized coordinates. At zero drift take $P_\parallel=0$. Put

$$
 s=\frac{t-V_2\cdot Y}{\tau_2},\qquad
 \zeta=P_\perp Y+\frac{P_\parallel Y-V_2 t}{\tau_2}.
$$

This is a coordinate choice fitted to one operator. Direct substitution gives $s=\tau_2t-V_2\cdot\zeta$ and $`dX\,dt=\sqrt{\det G_2}\,d\zeta\,ds`$. The rate in $s$ at a comoving site is $\omega/\tau_2$. Since $\tau_2^2\ge\rho$ the derivative transformations and inverses remain bounded. A window of $n$ turns at each site has length $2\pi n\tau_2/|\omega|$ in $s$. The site-dependent origin makes no difference to (1) because all the squared magnitudes are stationary in the translating coordinates. At a common boundary this bounded coordinate comparison need not hold.

This rules out uniform signal strength for bounded charge over a bounded number of turns on an exposed patch. A signal vanishing in norm can still carry an exactly recoverable sign if unlimited precision is granted. The [observation calculation](Channels.md) specifies an information budget, a successful common-cone protocol and the conditions under which that distinction matters.
