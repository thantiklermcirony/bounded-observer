# Do different carriers preserve the same geometry?

**Daniel John Murray · The Bounded Observer · R222 · Analytical draft for review**

[Guide](README.md) · [Local inversion](Patch.md) · [Physical references](Reference.md) · [Separate stations](Separate.md) · [Checks](motion.py) · [Numerical output](motion.txt)

Take three particles travelling together. Give them small momentum offsets of equal measured energy cost which sum to zero. An internal bit controls whether to reverse all three offsets. Can a distant receiver still use the bit as a quantum superposition without keeping track of the exact size of the offsets?

In the free propagation model below, keeping **any fixed positive interference contrast** for every such balanced preparation forces the massive square-root dispersion law. In three dimensions seven angular tests per central momentum suffice. A second experiment exchanges the small relative motions of two pairs of particles. Once the first test succeeds throughout momentum space, that second experiment at **three different velocities, even along a single line**, forces two carriers to have one common limiting velocity ellipsoid. Two velocities can be fooled.

This route is distinct from the binding premise in R216 and the separate return paths required by R217. It uses coherent relative momentum operations and ignores the outgoing motional information. The observer pays for this new premise. A receiver with arbitrary dispersive compensation can evade both tests.

## 1 · Assumptions and clock convention

Work in $d\ge2$ dimensions with a common affine clock, additive momentum coordinates and dual position coordinates. Set $\hbar=1$ and use fixed units. Each species has a translation-invariant one-particle energy $E(p)$, five times continuously differentiable on $\mathbb R^d$, bounded below, with positive definite Hessian and bounded group velocity. Boundedness in one fixed coordinate norm implies it in any other. Neither rotational invariance nor a quadratic energy surface is assumed. The launched particles occupy distinguishable paths with independent free propagation. Their energies add. The controlled operations are supplied.

At momentum $p$, define $A=E''(p)$, $Q(k)=k^TAk$, $C(k)=E'''(p)[k,k,k]$. Equal cost means equality of the even second difference to leading order,

$$
 E(p+h k)+E(p-h k)-2E(p)=h^2 Q(k)+O(h^4).
$$

Thus the local ruler used to select triples is measurable from the band. It may vary with $p$ and with species. In coordinates used for estimates, let $\delta>0$ be small and let the flight time be $T=\delta^{-7/2}$. The argument also works whenever $T\delta^3\to\infty$ and $T\delta^4\to0$.

Use a path qubit initially in equal superposition. In one arm perform an involution $S$ on the joint momenta at launch and at reception. In the other arm do nothing. Both arms undergo the same intervening propagation. All the transformations below have absolute Jacobian one and conserve the total momentum of the launched particles. They need not conserve their total energy. Supplying the endpoint operations without retaining a copy of the arm is a resource. The arm coherence, divided by its initial value, has magnitude

```math
 V=\left|\mathbb E\exp\{-iT[F(SP)-F(P)]\}\right|,
 \qquad F(P)=\sum_j E_j(p_j).
```

This follows by applying the two momentum-space propagators and tracing motion. Here $P$ denotes the list of momenta and the expectation uses the diagonal of the prepared motional density matrix. The fringe can be read from two qubit quadratures. A fixed overall arm phase does not affect $V$. No momentum-conditioned phase correction is allowed.

## 2 · The triple reversal

Choose $k_1+k_2+k_3=0$ with $Q(k_1)=Q(k_2)=Q(k_3)=1$. Launch three particles of the same species at momenta

$$
 p_j=p+\delta u k_j+\delta^2 z_j,\quad 1\le u\le 2 .
$$

Use an unobserved uniform $u$ and independent smooth packets in the $z_j$ supported in a fixed bounded set, with normalized smooth wavefunctions. A classical mixture over $u$ suffices. This is a finite-particle, finite-energy state with nonzero momentum width. The operation $S$ sends each $p_j$ to $2\bar p-p_j$ about the actual mean $\bar p$. It requires no knowledge of $u$.

Expand at $\bar p=p+O(\delta^2)$. The summed linear term cancels and every even term cancels. The total energy difference is

$$
 F(SP)-F(P)=-\frac{\delta^3 u^3}{3}\sum_{j=1}^3 C(k_j)+O(\delta^4) .
$$

The remainder is uniform on the launch support. Consequently, if $D=\sum_j C(k_j)$,

```math
 \left|V-\left|\int_1^2 e^{i T\delta^3 D u^3/3}\,du\right|\right|
 \le K T\delta^4 .
```

At $D=0$ the contrast tends to one. Otherwise integration by parts bounds the integral by $2/(T\delta^3|D|)$ and the contrast tends to zero. A positive lower bound along even a subsequence therefore forces $D=0$. A finite observation $V>K T\delta^4$ bounds $|D|$ by $2/[T\delta^3(V-K T\delta^4)]$ when a valid remainder bound $K$ is available. Randomizing the offset scale matters. A single sharp scale can hide the cubic in a common phase.

These probes can be prepared and read within apertures that are small relative to flight length in time units. The initial position root-mean-square widths are $O(\delta^{-2})$ by momentum differentiation. During free propagation $X(T)=X(0)+T\nabla E(P)$ for each slot. The width around the moving centre $T\nabla E(p)$ is therefore $O(\delta^{-2}+T\delta)$. The inverse linear operations fix the common centre and have bounded norms. An aperture of radius $\delta^{-3}$ for the chosen $T=\delta^{-7/2}$ loses $O(\delta)$ probability by the second moment bound, with vanishing effect on the limiting contrast by Cauchy–Schwarz. This is a scaling family. Neither the aperture nor the preparation time is uniformly bounded. Optical operations over a growing aperture are idealizations.

## 3 · Seven balances at a point

Use coordinates in which the measured $Q$ is the identity form just at this $p$. In any two-dimensional plane, balanced unit triples are at angles $\theta,\theta+2\pi/3,\theta+4\pi/3$. On that circle a cubic has harmonics one and three. Summing removes harmonic one and triples harmonic three. Testing $\theta=0,\pi/6$ therefore eliminates both third-harmonic coefficients. The surviving homogeneous cubic in the plane is a linear form times the measured quadratic.

Test both angles on each coordinate plane. With $a_i=C(e_i)$, the difference $C(k)-Q(k)\sum_i a_i k_i$ can now contain only products of three distinct coordinates. For each $`i<j<k`$ use the plane with axes $e_i,(e_j+e_k)/\sqrt2$ and the triple at angle zero. The sum of the monomial $x_i x_j x_k$ is $-3/8$, with every other three-distinct monomial absent. This kills the remaining coefficients. Thus the condition is exactly

$$
 E_{ijk}=\theta_i A_{jk}+\theta_j A_{ik}+\theta_k A_{ij} . \tag{1}
$$

Here $\theta$ is a covector depending on $p$ and the preceding angle variable is no longer in use. Equation (1) implies the vanishing sum on every balanced triple by linearity. The number of real scalar tests per point is $2\binom d2+\binom d3=\binom{d+2}3-d$, which is seven in three dimensions. It is minimal for these fixed scalar linear constraints on an otherwise unrestricted cubic jet. The space of cubics has dimension $\binom{d+2}3$ and the permitted subspace dimension $d$. A sufficiently small perturbation by a cubic times a smooth compact cutoff equal to one nearby realizes any residual direction of the jet without changing $A$ at the point, global bounded speed or strict convexity. This argument concerns angular tests at a point. It does not replace the requirement to test every $p$ in the next section.

## 4 · How the square root is forced

Assume (1) at every momentum. Contraction with $A^{-1}$ gives $\theta=\nabla\log(\det A)/(d+2)$. Let $s=(\det A)^{-1/(d+2)}>0$. Equation (1) becomes

$$
 \partial_k(s A_{ij})=-s_i A_{jk}-s_j A_{ik}.
$$

Differentiate in $l$ and exchange $k,l$. The third derivatives of $E$ cancel by symmetry, leaving

$$
 s_{il}A_{jk}+s_{jl}A_{ik}=s_{ik}A_{jl}+s_{jk}A_{il}.
$$

Contract in $j,k$ with $A^{-1}$ to get $s''=\mu A$ where $\mu=\mathrm{tr}(A^{-1}s'')/d$. Commuting third derivatives of $s$ now gives $\mu_k A_{ij}=\mu_i A_{kj}$. Since $A$ has rank at least two, $\nabla\mu=0$. Thus $s=\mu E+a\cdot p+b$ for constants $\mu,a,b$.

A positive concave function on every complete line must be constant, by its supporting lines. This excludes $\mu<0$. For $\mu=0$ the positive affine $s$ is constant, hence (1) makes $E$ quadratic with unbounded velocity. Therefore $\mu>0$. The identity above yields

$$
 \partial_i\partial_j\partial_k(s^2)
 =2\mu(sE_{ijk}+s_i A_{jk}+s_j A_{ik}+s_k A_{ij})=0 .
$$

So $s^2$ is quadratic. Its Hessian $2s\mu A+2\nabla s\nabla s^T$ is positive definite. Completing the square at its strictly positive minimum gives

```math
 \boxed{E(p)=\beta+\alpha\cdot p+
 \sqrt{m^2+(p-p_*)^T G(p-p_*)}},\qquad m>0,\quad G>0 . \tag{2}
```

Conversely, in (2) the square-root part $S$ has $D^3(S^2)=0$, which gives (1) with $\theta=-\nabla\log S$. This proves both directions with the initial bounded-below restriction on the tilt. In particular, bounded speed excludes an ordinary parabolic band which also passes the triple test. On a restricted momentum interval the global exclusions need not hold.

The group velocities in (2) fill $(v-\alpha)^TG^{-1}(v-\alpha)<1$ by differentiation and inversion. The trial has selected a velocity ellipsoid from a general convex band. It has not proved a causal field equation, spacelike commutativity or a law of gravity.

## 5 · Comparing different species without changing their numbers

Let two species have any overlapping open set of velocities. Strict convexity gives a unique $p_i(v)$ for each attainable velocity $v$. Use two particles of each species. For the two pairs prepare independent means $p_i(v)+\delta^2 z_i$ and opposite offsets $\pm\delta k$ and $\pm r\delta l$ respectively. Use bounded smooth packets for the $z_i$ and independent identically distributed smooth compactly supported envelopes of full dimension for $k,l$. Choose one scalar $`0<r<\infty`$ fixed throughout each limiting experiment. Exchange $k,l$ in the second arm, leaving both means and the scale conventions unchanged. In physical offsets this involution maps $(x,y)$ to $(y/r,rx)$. It preserves the total momentum of each pair separately.

For $A_i=E_i''(p_i(v))$ put $B=A_1-r^2 A_2$. The energy difference is

$$
 F(SP)-F(P)=\delta^2(l^T B l-k^T B k)+O(\delta^4) .
$$

The odd powers within each pair cancel. Hence up to error $O(T\delta^4)$, the contrast is the squared modulus of the mean of $\exp(iT\delta^2 k^T B k)$. It tends to one if $B=0$ and to zero otherwise. To see the latter diagonalize $B$ and choose one nonzero eigenvalue. Cut out a narrow strip around zero in that coordinate, of arbitrarily small probability. Outside it, integration by parts in that coordinate gives decay as $T\delta^2\to\infty$. The same aperture estimate as for triples applies at fixed $r$.

**Even without a square-root law**, if this comparison passes for some scalar at each velocity in a connected open region, the two dispersions are related on the sampled momenta by

$$
 E_2(p)=c E_1((p-a)/c)-b,\qquad c>0 .
$$

Indeed define $L_i(v)=p_i(v)\cdot v-E_i(p_i(v))$. Then $\nabla L_i=p_i$ and $L_i''=A_i^{-1}$. The comparisons give $L_2''=r(v)^2 L_1''$. The ratio is smooth by taking the trace relative to $L_1''$, and commuting third derivatives as above makes it constant $c$. Integrate twice and invert. Conversely this relation passes the pair comparison with $r=\sqrt c$. Two copies of a general nonquadratic dispersion can therefore agree with each other while failing the triple test.

## 6 · Three different motions suffice after the triple test

For (2), define $w_i=v-\alpha_i$, $\tau_i=\sqrt{1-w_i^T G_i^{-1}w_i}$ and $M_i(v)=G_i-w_iw_i^T$. Direct substitution gives

```math
 p_i(v)=p_{*,i}+m_iG_i^{-1}w_i/\tau_i,\qquad
 A_i(v)=\frac{\tau_i}{m_i}M_i(v),\qquad
 E_i(p_i)-v\cdot p_i=\beta_i-p_{*,i}\cdot w_i+m_i\tau_i .
```

Thus a pair exchange can preserve contrast exactly in the limit iff $M_2(v)=s_v M_1(v)$ for some positive scalar. The test allows the best scale separately at each velocity. The carrier energies and masses need not be known in advance.

Translate velocity coordinates so the first setting is zero. This merely subtracts the reference velocity from both drifts. Put $K_i=M_i(0)$ and use two further distinct nonzero velocities $v,w$. We have

$$
 M_i(u)=K_i+\alpha_i u^T+u\alpha_i^T-uu^T.
$$

If all three comparisons pass, then $K_2=s_0 K_1$. Restrict the form at $u=v,w$ to covectors annihilating $u$. They include a nonzero covector since $d\ge2$. Positivity forces $s_u=s_0$. For each nonzero setting,

$$
 z u^T+u z^T=0,\qquad z=\alpha_2-s_0\alpha_1-(1-s_0)u/2.
$$

This implies $z=0$ by evaluating along and transverse to $u$. Subtract the equations at $v,w$. Since the velocities differ, $s_0=1$, then $\alpha_1=\alpha_2$ and $G_1=G_2$. The converse uses one scale $r=\sqrt{m_2/m_1}$ for **all** velocities. No set of orthogonal velocity axes is required.

**Two settings fail even with one common scale.** Take $G_1=I,\alpha_1=0$, settings $0,v$ with $0<|v|<1$, and any positive $s\ne1$. Set $\alpha_2=(1-s)v/2$ and $G_2=sI+\alpha_2\alpha_2^T$. Both forms at the two settings obey $M_2=s M_1$. Since $\tau_i^2=\det M_i/\det G_i$, the ratio $\tau_1/\tau_2$ agrees at the settings, so the required $r$ agrees too. The velocity ellipsoids differ. The check below uses $s=2$ and $v=(0.4,0,0)$.

**Finite tolerance.** Suppose the three proportionalities hold in operator norm up to $\eta$, with $\lambda_{\min} K_1\ge m_0>0$ and $`\|M_1(u)\|\le L`$ at the two nonzero settings. Restriction to annihilating covectors gives $|s_u-s_0|\le2\eta/m_0$. Thus $`\|zu^T+uz^T\|\le D=2\eta+2\eta L/m_0`$. Applying the matrix to $u/|u|$ gives $|z|\le D/|u|$. In particular

$$
 |1-s_0|\le\frac{2D}{|v-w|}\left(\frac1{|v|}+\frac1{|w|}\right).
$$

The bound on $z$ then controls the drift difference. The formula $G_i=K_i+\alpha_i\alpha_i^T$ controls the remaining discrepancy. These are conditional error estimates for measured proportionalities. Converting finite visibility to them requires calibration of packet shapes, velocity and higher derivatives.

**How to read the geometry.** With the full Hessian of one carrier measured at these settings, there is a direct reconstruction. In the same translated velocity coordinates put $\lambda=m/\tau(0)$, so $K=\lambda A(0)$. Choose any nonzero covector $n$ annihilating $u$, for each $u=v,w$. Then

$$
 t_u=\frac{n^T A(u)n}{n^T A(0)n}=\frac{\tau(u)}{\tau(0)},\qquad
 N_u=A(u)/t_u-A(0)=h_u u^T+u h_u^T,\qquad
 h_u=\frac{\alpha-u/2}{\lambda}.
$$

Solve for $h_u$ by taking a covector $b$ with $u^Tb=1$. Namely $h_u=N_u b-(b^T N_u b)u/2$. Consequently $h_v-h_w=(w-v)/(2\lambda)$ fixes the positive scalar $\lambda$. Recover $\alpha=\lambda h_v+v/2$, $G=\lambda A(0)+\alpha\alpha^T$ and $m=\lambda\tau(0)$. This uses the measured curvatures in calibrated units, more information than a pass or fail. No preferred axes or prior mass scale enter the inversion. The momentum offset and constant energy are invisible to this measurement.

## 7 · Whose clock?

For a network of species with the triple property, comparisons on a connected graph of species suffice. Each link needs three distinct common velocities. They may differ from link to link. Equality of $\alpha,G$ is transitive. Every verified species then has the same elapsed-time form

```math
 d\sigma^2=dt^2-(dx-\alpha\,dt)^T G^{-1}(dx-\alpha\,dt).
```

This describes the phase of a moving plane-wave reference along $x=vt$. Write $f_i(v)=E_i(p_i(v))-v\cdot p_i(v)$. In general the frequencies contain different offsets and linear terms. A clock from a coherent difference of two modes has frequency $f_i-f_j$. Removing the affine terms by independent calibration gives $(m_i-m_j)d\sigma/dt$. Distinct masses and a phase reference permitting that comparison are required. There is also an offset-free test. With centre $\alpha$ selected by the moving probes and $x^TG^{-1}x<1$,

$$
 f_i(\alpha+x)+f_i(\alpha-x)-2 f_i(\alpha)
 =2 m_i\big(\sqrt{1-x^T G^{-1}x}-1\big).
$$

Ratios at two nonzero offsets eliminate the mass. This law for the shape of the phase is a prediction within the model. The composite dynamics of a physical clock, the availability of the references and the observer's ability to execute the controlled operations still need a physical construction. An untested sector can have an unrelated cone.

**Challenge cases and scope.** Identical copies of $E(p)=\sqrt{1+|p|^2}+\sqrt{4+p_1^2}$ give limiting pair contrast one at every common setting with $r=1$. This band is smooth, strictly convex with positive Hessian, bounded below and has bounded gradient. At $p=e_1$, take the first triple in the first two axes rescaled to unit measured cost. Its sum is

$$
 D=\tfrac34\left(\frac{E_{111}}{A_{11}^{3/2}}
             -\frac{3E_{122}}{\sqrt{A_{11}}A_{22}}\right)
 =0.402538\ldots,
$$

so the triple test fails. A spectator bit transported in an exactly degenerate internal doublet can likewise retain coherence for any dispersion. Mere successful communication cannot force (2). One may also perturb a successful band by a sufficiently small smooth bump away from any finite list of measured central momenta. This can leave **all** those limiting tests unchanged while violating (2) elsewhere. The premise over momentum is genuinely global. A dimension-one band, a massless cusp, interactions in flight, spin transport with its own matrix phases and unrestricted receiver control lie outside the theorem.

**Checks.** Run `python motion.py` with NumPy and assertions enabled. The script checks the angular rank and kernel, and integrates the exact phase of the central rays ($z_j=0$) at three scales by midpoint quadrature. For the failed band the contrast falls from about $0.271$ to $0.0031$. It also checks the two-setting impostor against the third velocity. Even the Frobenius best fit of $r^2$ at the third setting leaves residual $0.11973$. For illustration, keeping only the quadratic phase with independent standard Gaussian offsets gives contrast $\prod_j(1+4(T\delta^2)^2\lambda_j(B)^2)^{-1/2}$ by the one-dimensional Gaussian integral on each eigenaxis. This uses a different envelope from the compact packets of the proof. These numerical illustrations neither simulate a complete receiver nor supply physical data.
