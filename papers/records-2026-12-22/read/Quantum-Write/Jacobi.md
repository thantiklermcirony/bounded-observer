[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Jacobi.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the clock and recorder fluctuate together?

[Guide](README.md) · [Classical solution](../Local-Record/Lift.md) · [Late measurement](../Local-Record/Resolution.md) · [Checks](../../collection/Quantum-Write/jacobi.py) · [Results](../../collection/Quantum-Write/jacobi.txt)

**Result for continuum fluctuations.** Keep the full nonlinear, spatially varying classical solution of [Lift](../Local-Record/Lift.md) as the centre of each preparation. Quantize the complete linear variation in the same symmetry sector, including the scalar that powers the writing and reading. The variation is a well-defined, implementable quantum evolution through both interactions. The final comparison is a Gaussian with a nonzero variance. We bound that variance in the continuum by propagating just one classical probe **backwards**.

* With the preparation below and effective $\hbar=10^{-3}$, either sign has conditional error below $10^{-13}$ in this quadratic theory. Equivalently one can multiply the whole action, gravity included, by a thousand at $\hbar=1$. The cost of this change is real.
* With the unit-frequency zero-mode preparation at the original $\hbar=1$, the weak-output preparation has error **above 6%** for the same threshold. The clock cannot remove the prepared momentum noise of the receiving field. Changing the preparation changes this statement.
* At fixed nonzero $\hbar$, testing the original bounded, pointwise switching functions on this Gaussian field exposes a failure as the spatial cutoff is removed. The bare clock gate has vanishing probability of being open at a fixed event, even inside the classical plateau. This identifies a nonuniform limit in a specific attempted extension.

This is a leading fluctuation theory with the fields kept at all spatial frequencies. It does not bound higher quantum orders, establish a full nonlinear continuum quantum theory, or prove that the extremely small Gaussian error is the actual error of a nonlinear device. Each preparation is expanded along its own classical trajectory. We compare their predictions for the same final observable. This construction alone supplies no common linear map for a coherent superposition of the two macroscopically separated inputs. The errors concern one decision per preparation, without costs or additional errors of terminal comparison hardware.

## 1. Keep the field that drives the interaction

Use the time, target metric and initial data of [Lift §§1–2](../Local-Record/Lift.md). In particular $1\le t\le B=101600$, $0\le x\le\pi$, $C=10^6\chi$ and the four-dimensional target metric in the order $(C,X,q,W)$ is

```math
 d\ell^2=a^2dC^2+dX^2+(dq+l\,dX)^2+dW^2 .
```

We use the reduced action normalization of [Write §1](Write.md). Our effective $\hbar$ is the parameter called $\eta$ there. In this paper $\eta$ instead denotes the tangent field. The coordinates $X,q,W$ describe input, memory and output. The functions $l=l(\chi)$ and $a=1+10^{-10}h(\chi)H(q)\sin W$ are exactly those used in Lift. We retain the two symmetry directions and even reflection at the ends. Numerical bounds from that paper are used below. The gravitational constraints are solved in the increasing-area branch before quantization. The classical matter equation in this branch is the damped wave-map equation, with target Levi-Civita derivative $D$ along the solution $\Phi$.

Use $s=\log t$ and $R(U,V)=[D_U,D_V]-D_{[U,V]}$. Varying the matter equation by a tangent field $\eta$ gives
$$
 D_s^2\eta-t^2 D_x^2\eta+\mathcal J_s\eta=0,\qquad
 \mathcal J_s\eta= R(\eta,\Phi_s)\Phi_s-t^2R(\eta,\Phi_x)\Phi_x . \tag{1}
$$
Here $\Phi_s=\partial_s\Phi$ and $D_x\eta=0$ at the ends. This follows from commuting the variation and base derivatives, using torsion freedom. It includes clock recoil, spatial gradients and the readout response. The signs of the two curvature terms differ because the base metric is Lorentzian. This use of the target curvature does not identify it with the curvature of ordinary space.

The operator $\mathcal J_s$ is symmetric in the target metric by the curvature pair symmetry. Thus the integral of
$\langle \zeta,D_s\eta\rangle-\langle D_s\zeta,\eta\rangle$ is constant for two solutions. Boundary terms vanish. The variations of the metric constraints are

```math
 \begin{aligned}
 2K\,\delta\sigma_t&=t(\langle\Phi_t,D_t\eta\rangle+\langle\Phi_x,D_x\eta\rangle),\\
 2K\,\delta\sigma_x&=t(\langle\Phi_x,D_t\eta\rangle+\langle\Phi_t,D_x\eta\rangle).
 \end{aligned}
```

Their compatibility follows by variation of the classical identity. Fixed global normalization apart, these are linear field observables with finite variance on smooth parity-compatible spatial tests. This prescription does not include the stress quadratic in the fluctuations. No unperturbed scalar clock or extra frozen source is inserted into (1).

## 2. Why the quantum evolution exists at this order

Parallel transport an orthonormal frame first along the left end in time and then across the interval at each time. In that frame $D_x=\partial_x$, $D_t=\partial_t+A(t,x)$ with $A^T=-A$ and $A(t,0)=0$. The spatial derivative of $A$ is the matrix of $R(\Phi_x,\Phi_t)$ in the frame. It vanishes at both ends. At the initial and final slices the frame differs from the flat coordinate frame by at most a constant orthogonal rotation, since the target connection is zero there. In particular the final projection onto $W$ must be transformed along with the frame.

Set $`Y=\sqrt t\,\eta`$, $P=D_tY$ and
$$
 V=\frac{I}{4t^2}+\frac{\mathcal J_s}{t^2}.
$$
Then $\partial_tY=P-AY$ and $\partial_tP=Y_{xx}-VY-AP$. The Wronskian of §1 is the canonical form in $(Y,P)$. We use this pair for the nonconstant oscillators. In the cosine basis $u_0=1/\sqrt\pi$, $u_n=\sqrt{2/\pi}\cos(nx)$ use $\omega_n=\max(1,n)$. The regularity of Lift gives on this finite time interval uniform bounds for $A$ in spatial $H^2$, for $V$ in $H^1$, and for $A_t,V_t$ in $H^1,L^2$ respectively. Indeed curvature uses two derivatives of the $C^3$ target metric, the derivative of curvature uses three, and differentiating the pullback additionally uses at most second base derivatives of the classical solution. The frame equations preserve these bounds. The Neumann traces of $A_x$ allow the even $H^2$ extension. Large constants over a long evolution are possible.

For clarity we give the implementability estimate. Write $a_{\rm osc}=(\omega^{1/2}Y+i\omega^{-1/2}P)/\sqrt{2\hbar}$ and remove the free phase $e^{-i\omega(t-1)}$. The oscillator equation is $\dot a_I=D_I a_I+T_I\bar a_I$. Before conjugating by the free phases the additional linear and antilinear operators are

```math
 \begin{aligned}
 D_0&=-\tfrac12(\omega^{1/2}A\omega^{-1/2}+\omega^{-1/2}A\omega^{1/2})
         -\tfrac i2\omega^{-1/2}V_0\omega^{-1/2},\\
 T_0&=-\tfrac12(\omega^{1/2}A\omega^{-1/2}-\omega^{-1/2}A\omega^{1/2})
         -\tfrac i2\omega^{-1/2}V_0\omega^{-1/2},
 \qquad V_0=V-\Pi_0 ,
 \end{aligned}
```

where $\Pi_0$ projects onto constants. In particular the potentially dangerous term of $T_0$ is a **difference** of frequencies. The generator in the other block is given by complex conjugation of the oscillator equations.

Here are sufficient estimates on this interval.

1. Both operators are bounded on $\ell^2$ and on the space with one power of $\omega$ in its norm. For instance multiplication by $A$ is bounded on spatial $H^r$ for $r=0,1,2$ by the product rule and the one-dimensional $H^1$ supremum estimate. Interpolation and duality give the intermediate and negative indices required. Multiplication by $V$ needs only the range from $-1/2$ to $1/2$, obtained in the same way from $r=0,1$.
2. $T_0$ and $\partial_t T_0$ are Hilbert–Schmidt. Products of cosines give matrix entries at $|n-m|$ and $n+m$. The factor $|\omega_n-\omega_m|$ is at most the respective index. For each fixed index, the sum of $1/(\omega_n\omega_m)$ along the indicated diagonal or antidiagonal is uniformly bounded by Cauchy–Schwarz and $\sum\omega_n^{-2}<\infty$. Thus the squared Hilbert–Schmidt norm is bounded by a constant times $`\|A\|_{H^1}^2+\|V\|_2^2+1`$, and similarly for the derivative.
3. In $T_I$ the phase is $e^{i(\omega_n+\omega_m)(t-1)}$. For $L(t)=\int_1^tT_I(r)dr$, entrywise integration by parts gives a uniform Hilbert–Schmidt bound on $\omega L$ by step 2, since $\omega_n/(\omega_n+\omega_m)\le1$. For the propagator blocks $\alpha,\beta$, $\dot\beta=D_I\beta+T_I\bar\alpha$. Both blocks and their first derivatives are bounded in ordinary operator norm by the integral equation. Then

```math
 \beta=L\bar\alpha-\int_1^t L\dot{\bar\alpha}\,dr+\int_1^t D_I\beta\,dr .
```

Step 1 and Gronwall give $`\|\omega\beta\|_{\rm HS}<\infty`$ uniformly on the interval. One can perform the estimates at finite mode cutoff first, since projections commute with $\omega$. The bounded integral equations converge strongly by dominated iteration and the squared sum bound passes to the limit on every finite submatrix.

The symplectic propagator is therefore implementable up to phase by the bosonic [Shale criterion, theorem 24 in Dereziński](https://users.fuw.edu.pl/~derezins/derezinski.pdf#page=30). Its squeezed vacuum has finite nonconstant free excitation energy in the stated canonical variables. At $B$ these are the rescaled variables used in [Resolution](../Local-Record/Resolution.md). Finite changes of the initial zero-mode covariance and displacements of finite excitation energy preserve the conclusion. For example, to change the zero pair before the propagation one composes with a finite-dimensional shear and squeeze. The new contribution to the weighted antilinear norm is finite since $\alpha$ preserves the one-power weighted space by step 1. This concerns the adapted tangent variables. Simply treating the original coordinate fields as free oscillators while their kinetic matrix changes need not give that result.

## 3. One adjoint solution gives the entire comparison variance

Write $`\overline f=\pi^{-1}\int_0^\pi f\,dx`$ and $`\|f\|=(\overline{|f|^2})^{1/2}`$. These are normalized spatial quantities. At the final slice let the projected slope be
$$
 S=\overline{W_s}-\theta\overline{\chi_s},\qquad \theta=0.53 .
$$
Both terms are final uniform momenta up to fixed normalization, and both are conserved afterwards in the fluctuation theory. For the classical centre at $B$ the bounds in [Lift §§5–7](../Local-Record/Lift.md) give $|\chi_s-1|\le0.0024384$. The high-output branch has $W_s>B(8.6\cdot10^{-6})$ and the low-output branch $`|W_s|<B(2.21\cdot10^{-6})`$. Therefore $S_{\rm high}>0.30$ and $S_{\rm low}<-0.30$. We decide by the sign of this **signed difference**, avoiding any division by a fluctuating denominator. This is a new decision on final conserved quantities.

Solve (1) backwards with terminal data

```math
 \zeta(B,x)=e_W-\theta\,10^{-6} e_C,\qquad D_s\zeta(B,x)=0 .
```

Endpoint frames here are the original orthonormal coordinate frames. We write $e_C$ for the unit clock vector in the original target coordinates at that slice. At $B$ no term from varying the metric on the fields survives in the momentum, since the kinetic matrix is constant in a neighbourhood. At $t=1$ its first derivatives vanish. By the Wronskian identity,

```math
 \delta S=\overline{ \langle\zeta,D_s\eta\rangle-\langle D_s\zeta,\eta\rangle}\big|_{t=1}.
```

Thus one sufficiently regular adjoint, with separate backgrounds for the two alternatives, computes the response to **all** input modes.

Prepare the four fluctuation fields independently with no mean. For $n\ge1$ take the free vacuum in the rescaled $(Y,P)$ variables at 1 with frequency $n$. For $n=0$ instead use $(\eta,D_s\eta)$ with Gaussian variances $\hbar/(2\omega_0)$ and $\hbar\omega_0/2$, and no symmetrized covariance. Here $\omega_0>0$ labels the zero-pair preparation only. The preparation is identical in both input branches, including for $C$. All coefficients below are in the orthonormal cosine basis, at $t=1$. Then

```math
 \boxed{
 \frac{{\rm Var}\,\delta S}{\hbar}
 =\frac1{2\pi^2}\left[\omega_0|\zeta_0|^2+
    \frac{|(D_s\zeta)_0|^2}{\omega_0}
    +\sum_{n\ge1}\left(n|\zeta_n|^2+
       \frac{|(D_s\zeta)_n+\zeta_n/2|^2}{n}\right)\right]. }\tag{2}
```

The half in the last term comes from differentiating $\sqrt t$. The mean here is the classical value $S$, without a second-order quantum shift. The random variable $\delta S$ itself is centered.

## 4. A numerical upper bound without solving infinitely many modes

Define

```math
 E(s)^2=\|D_s\zeta\|^2+t^2\|D_x\zeta\|^2 .
```

On any interval, differentiating the energy, applying (1) and integrating by parts yields

```math
 \tfrac12(E^2)'=t^2\|D_x\zeta\|^2
 -\overline{\langle D_s\zeta,\mathcal J_s\zeta\rangle}
 +\overline{\langle t D_x\zeta,R(\Phi_s,t\Phi_x)\zeta\rangle}.
```

The sign of the first term is favourable when integrating backwards. Estimates for $E$ at zeros follow by replacing it temporarily by $\sqrt{E^2+\delta^2}$. We now give constants for the three successive parts of the backward evolution.

### 4.1 Reading, from $B$ to $A=99999$

On this interval $l=0$. For the metric $a^2dC^2+du^2$ with $u=(q,W)$ and a spectator $X$, the only curvature entries, up to symmetries, are those of $-a_{ij}/a$ in the planes spanned by $e_C=a^{-1}\partial_C$ and $e_i=\partial_{u_i}$. Indeed $D_{e_C}e_C=-\sum_i(a_i/a)e_i$, $D_{e_C}e_i=(a_i/a)e_C$ and the frame is parallel in the other directions. No second derivatives of the clock gate with respect to $C$ enter these curvature components.

Use the bounds $|W|\le0.015$, $|q|>1$ from Lift. Thus $|H'|<0.211$, $|H''|\le2|H'|<0.422$, where $H(q)=(1+\tanh q)/2$. The absolute entries of $a_{ij}/a$ are bounded by

```math
 \frac{10^{-10}}{0.999}
    \begin{pmatrix}0.00633&0.211\\0.211&0.015\end{pmatrix}.
```

Its operator norm is below $\beta=2.27\cdot10^{-11}$ by the row bound.

Take the two tangent vectors $\Phi_s,t\Phi_x$ and denote their orthonormal clock components by $c_1,c_2$ and their $(q,W)$ components by $u_1,u_2$. In the following size bounds the pair of entries is measured in the Euclidean norm. From the null derivative and energy estimates of Lift,

```math
 \begin{aligned}
 \|c\|_\infty&\le 1.003\cdot10^6=C_*,&
 \|u\|&\le\sqrt{2B(42000)/\pi}<52500=U_*,\\
 \|u_q\|_\infty&\le1.3\cdot10^7,&
 \|u_W\|_\infty&\le 2.
 \end{aligned}
```

Here $`\|u\|`$ is normalized spatial root mean square. The sharper entrywise curvature bound is useful for the clock-clock component of $\mathcal J_s$. Its absolute value is bounded by the sum over the two base directions of the quadratic terms $|u_j^T(a_{ij}/a)u_j|$, where the matrix acts on $q,W$. Its spatial norm is below

```math
 \frac{10^{-10}}{0.999} U_*
 \big[0.00633(1.3\cdot10^7)+(2\cdot0.211+0.015)2\big].
```

The $u,u$ block is bounded by $`\beta C_*^2`$, and the combined symmetric off-diagonal block in spatial norm by $`\beta C_*U_*`$. The commutator curvature uses $c_1u_2-c_2u_1$ and is bounded in spatial norm by $`\beta C_*U_*`$. The sum in quadrature of the two operator-norm estimates for $\mathcal J_s$ and the commutator is below 26. Consequently $`-E'\le26\|\zeta\|_\infty`$.

Let $M$ be the maximum of $E$ during reading. The log duration is below $0.016$. Integrate the derivative of the length of $\zeta$ and use its spatial variation, bounded by $\pi E/t$. Then

```math
 \|\zeta\|_\infty\le1.000001+(0.016+\pi/A)M,\qquad
 M\le26(0.016)\,[1.000001+(0.016+\pi/A)M] .
```

This gives $M<0.42$ and $`\|\zeta\|_\infty<1.007`$.

### 4.2 Free motion from $A$ to 8

The target is flat throughout. Thus $E$ does not increase backwards and

```math
 E(8)<0.42,\qquad \|\zeta(8)\|\le1.000001+0.42[0.016+\log(A/8)]<5 .
```

Here and below a number in the argument of $E$ or $\zeta$ can denote the area slice $t$ when stated as such. The long delay has a logarithmic effect on the bound for position.

### 4.3 Writing, from 8 to 1

Use coordinate variations $(r,z,y)=(\delta C,(\delta X,\delta q),\delta W)$ for the adjoint here. The strong clock gradient in the writing interaction makes a coordinate energy estimate more efficient. Write $\phi=(X,q)$, $T$ for the triangular matrix in Lift, and $M=T^TT$ in this subsection only. The controlled quantity is

```math
 F^2=\|(r_s,t r_x,T z_s,t T z_x,y_s,t y_x)\|^2 .
```

At both ends of this interval $F=E$. The spectator $y$ is free. The remaining equations, obtained by varying the divergence equations and eliminating $\phi_{ss}-t^2\phi_{xx}$, are

```math
 \begin{aligned}
 r_{ss}-t^2 r_{xx}
 &=\phi_s^T M_C z_s-t^2\phi_x^T M_C z_x+
       \tfrac r2(\phi_s^TM_{CC}\phi_s-t^2\phi_x^TM_{CC}\phi_x),\\
 \partial_s(M z_s)-t^2\partial_x(M z_x)
 &=-M_C(r_s\phi_s-t^2 r_x\phi_x)\\
 &\quad-r(M_{CC}-M_CM^{-1}M_C)(C_s\phi_s-t^2 C_x\phi_x).
 \end{aligned}
```

For kinetic matrices use $`\|D\|_M=\|T^{-T}D T^{-1}\|_{\rm op}`$. The derivative bounds on $l$ give $`\|M_C\|_M<4.1\cdot10^{-7}`$ and $`\|M_{CC}\|_M<2.32\cdot10^{-12}`$. Indeed the normalized second derivative is $l_{CC}(N+N^T)+2l_C^2 N^TN$, with $N$ the elementary lower shear and $|l_{\chi\chi}|\le4(\pi/2)^2/5$. From Lift, $`\|(C_s,t C_x)\|_\infty\le1.0001\cdot10^6`$ and $`\|(T\phi_s,tT\phi_x)\|_\infty\le1000`$.

Multiply each equation by its log velocity and integrate by parts. The two terms bilinear in $r_s,z_s$ cancel. Bounding the remaining two mixed products by the product of the lengths of $(r_s,t r_x)$ and $(Tz_s,tTz_x)$, the terms quadratic in first derivatives cost at most $`(\|M_C\|_M/2)(1.0001\cdot10^6+1000)F^2`$. Terms linear in $r$ cost at most

```math
 [\tfrac12(2.32\cdot10^{-12})1000^2+
 (2.32\cdot10^{-12}+(4.1\cdot10^{-7})^2)(1.0001\cdot10^6)1000]\,\|r\| F.
```

Dropping the favourable spatial contribution gives $`-F'\le0.206 F+0.0025\|r\|`$. With $`M_*=\sup F`$ on this stage and $\log 8<2.08$,

```math
 M_*\le e^{0.206(2.08)}[0.42+0.0025(2.08)(5+2.08 M_*)]<0.70
```

where the last bound follows by solving the linear inequality. Since $`\|T^{-1}\|\le1.2`$, at launch

```math
 E(1)<0.70,\qquad \|\zeta(1)\|\le 5+1.2(2.08)(0.70)<6.75 . \tag{3}
```

## 5. What this says about the probability of an incorrect record

For $n\ge1$ the quadratic form $n|z|^2+|p+z/2|^2/n$ is bounded by $1.65(n^2|z|^2+|p|^2)/n$. Indeed multiplying by $n$ leaves a quadratic bounded by the one with matrix $`\left(\begin{smallmatrix}1.25&0.5\\0.5&1\end{smallmatrix}\right)`$ in $n|z|,|p|$. Thus, using (2), (3) and Parseval, the contribution from all incoming modes above $N\ge0$ satisfies
$$
 \frac{\mathrm{Var}(\delta S_{>N})}{\hbar}
 \le\frac{1.65(0.70)^2}{2\pi(N+1)}<\frac{0.129}{N+1}.
$$
This is a cutoff error for summing the response of the **continuum** adjoint. Discretizing the background or the adjoint evolution itself requires a separate error estimate. For $\omega_0=0.1$,

```math
 \frac{{\rm Var}\,\delta S}{\hbar}
 \le\frac{0.1(6.75)^2+(10+1.65)(0.70)^2}{2\pi}<1.65 . \tag{4}
```

This uses one preparation for both messages and includes the nonconstant modes of the clock and the incoming signal. Equation (2) can refine this bound for a particular trajectory. At $\hbar=0.001$ the mean-to-standard-deviation ratio exceeds $7.38$ on either branch, so the one-sided Gaussian tail is below $10^{-13}$. This prediction uses the linear fluctuation dynamics with a specified action scale. An approximation near the central peak of a nonlinear state could miss such a small tail entirely.

Since both fields are free with kinetic weight $t$ afterwards in this theory, the joint uniform momenta have the local asymptotic interpretation in [Resolution](../Local-Record/Resolution.md). In windows with $\log(1/w)=o(t\log^2(t/B))$, the local position averages divided by $\log(t/B)$ have the corresponding limiting slopes. There is a quantitative extension to the borderline rate. At a fixed interior point suppose
$$
 \frac{\log(1/w)}{t\log^2(t/B)}\longrightarrow\rho<\infty .
$$
Take the smooth, normalized interval average of $W-\theta\chi$ from [Resolution §4](../Local-Record/Resolution.md) divided by $\log(t/B)$. Its limiting distribution is Gaussian with mean $S$ and variance

```math
 V_{\rm local}={\rm Var}\,\delta S+
   \frac{\hbar\rho}{2\pi}\left(1+\frac{\theta^2}{k}\right).
```

Use $2\rho$ in place of $\rho$ at a fixed reflecting end. Indeed the zero momentum in Resolution is $\sqrt\pi$ times the mean slope. Each canonically normalized field $W,C$ acquires independent Gaussian noise of variance $\hbar\rho/2$ in those momentum units, independent also of the initial zero pairs. This uses the local field-average limit of that paper, valid even for correlated outgoing states. The continuum evolution of §2 puts us in precisely that representation. The preparation and the subsequent shrinking of the observation region therefore have separate costs.

The limiting sign error on each branch is $\Phi_{\rm N}(-|S|/\sqrt{V_{\rm local}})$ with $\Phi_{\rm N}$ the standard normal distribution function. The threshold has no atom by (5) below. At $\omega_0=0.1$, $\hbar=0.001$ and interior $\rho=1$, the additional variance still leaves the asymptotic error below $10^{-12}$. If the ratio diverges, the best single-region contrast for the free scalar field algebra of Resolution tends to zero, excluding independent access to metric observables. Access to field positions or a calibrated reference is needed. A derivative-only observer confined to one shrinking visit does not obtain the finite-ratio conclusion.

## 6. A lower bound from the receiving field's own uncertainty

It would be wrong to read (4) as evidence that the comparison is noiseless at the original action scale. The following estimate lower bounds the coefficient of the initial $W$ momentum.

During reading the orthonormal frame of §4.1 has connection norm at most $|C_s|\cdot |\nabla_{q,W}a|$ along log time, below $0.001$ by Lift. Thus $`\|\zeta^W(A)-1\|<0.007`$, and throughout the gate $`\|\zeta^q\|,\|\zeta^C\|<0.007`$ by integrating the frame component derivatives over at most $0.016$ and using the read-stage bound $M<0.42$. Here $\zeta^C$ is the coordinate component, obtained from the orthonormal one by division by $a$.

For the two scaled directions $s,t\partial_x$, the coordinate derivative norm $`\|(\delta\chi_s,t\,\delta\chi_x)\|`$ is below $0.43\cdot10^{-6}$. Indeed the corrections to the covariant derivatives in the $C$ coordinate are bounded by the three terms from $\Gamma^C_{CC}=a_C/a$ and $\Gamma^C_{Ci}=a_i/a$. Their combined norm before the last division by $10^6$ is bounded by
$$
 \frac{1.007}{0.999}
 \left[ 5\cdot10^{-13}(1.004\cdot10^6)
       +1.01\cdot10^{-10}(1.31\cdot10^7+1.004\cdot10^6)\right]
 <0.002 .
$$
We used $|\nabla_{q,W}a|\le1.01\cdot10^{-10}$ and $|a_C|\le5\cdot10^{-13}$. The covariant component contributes at most $0.42/0.999$. The coordinate variation satisfies $`\|\delta a\|<2\cdot10^{-10}`$.

Average the linear variation of the exact $W$ equation over space. Its spatial Laplacian integrates to zero. The right side in log time is the variation of

```math
 100 a h H(q)\cos W\,(\chi_s^2-t^2\chi_x^2).
```

The term from differentiating $\cos W$ is smaller after integration since $`\int_A^B|W|_{\infty}\,dt/t\le 1.1\cdot10^{-8}(B-A)^3/(6A)=:L_W`$ by the growth estimate in Lift. Starting with zero terminal velocity, the integrated bound is

```math
 \begin{aligned}
 |\overline{\zeta_s^W}(A)|\ \le
 &100(1.003)^2\{0.016(2\cdot10^{-10})
 +1.0001[0.016(5000\cdot0.007\cdot10^{-6}+0.211\cdot0.007)
                  +1.007 L_W]\}\\
 &+200(1.0001)(1.003)(0.43\cdot10^{-6})(0.016)<0.0101 .
 \end{aligned}
```

Before $A$, the $W$ field is a free spectator including through the write. Its mean log velocity is therefore constant backwards to launch. We obtain

```math
 \overline{\zeta^W}(1)\ \ge\ 1-0.007-0.0101\log A>0.87,\qquad
 \frac{{\rm Var}\,\delta S}{\hbar}\ge \frac{0.87^2\omega_0}{2\pi}. \tag{5}
```

The mean $W_s$ in the low branch is nonnegative since the integrated classical source is nonnegative and it starts from rest. Hence $S_{\rm low}\ge-0.53(1.0024384)>-0.532$. At effective $\hbar=1$ and $\omega_0=1$ the low branch answers incorrectly with probability at least
$$
 \Phi_{\rm N}(-0.532\sqrt{2\pi}/0.87)>0.06 .
$$
With standard normal density $\varphi$, the bounds used for positive $x$ are
$$
 \varphi(x)\frac{x(x^2+5)}{x^4+6x^2+3}
 <\Phi_{\rm N}(-x)<\frac{\varphi(x)}x .
$$
Both gaps vanish at positive infinity and have negative derivative, respectively $-24\varphi(x)/(x^4+6x^2+3)^2$ and $-\varphi(x)/x^2$. Even $\omega_0=0.1$ at $\hbar=1$ gives a lower bound above $5\cdot10^{-7}$ for this same comparison. These are **lower** bounds on the error of the proposed threshold in the tangent theory. They do not bound every possible decision, nor do they establish accuracy of the tangent approximation at order-one fluctuations.

## 7. A failure of the bare pointwise gate on the Gaussian field

One way of attempting the nonlinear dynamics would be to take the classical switch $h(\chi)$ literally at every point and insert the Gaussian quantum field. This replacement is not uniform in spatial resolution. The test can be made on the actual nonhomogeneous background, even during reading.

At a fixed interior event expand the adapted parallel field $Y$ in modes up to $N$. Let $\chi_N=\chi_{\rm cl}+\delta\chi_N$ be the classical clock plus the coordinate projection of this truncated fluctuation, divided by $\sqrt t$ and with clock conversion $1/(10^6 a)$ from orthonormal units. Then

```math
 {\rm Var}\,\delta\chi_N
 =\frac{\hbar}{2\pi k\,t\,a^2}\,[\log N+O_{t,x}(1)] . \tag{6}
```

At a reflecting endpoint the leading $\log N$ doubles. To verify this, the instantaneous free-vacuum test vector in one projected frame direction has squared norm $\sum_{n=1}^N u_n(x)^2/n+O(1)=(\log N)/\pi+O_x(1)$ in oscillator units before the factor $\hbar/2$. Summation by parts bounds the cosine remainder. Call this vector $v_N$.
There is a finite correction from the entire history of squeezing, including the initial change of zero covariance. To see this, apply §2 also to the backwards propagator. Its antilinear block is $-\beta^T$ by symplecticity. Thus both $\omega\beta$ and $\beta\omega$ are Hilbert–Schmidt, giving the same bound for $\omega^{1/2}\beta\omega^{1/2}$ by $2\omega_n\omega_m\le\omega_n^2+\omega_m^2$. The operator $\omega^{1/2}\alpha\omega^{-1/2}$ is bounded by interpolation of step 1. The vectors $\omega^{-1/2}v_N$ converge in $\ell^2$ since $\sum n^{-2}<\infty$. Consequently both $`\omega^{-1/2}\alpha^*v_N`$ and $`\omega^{1/2}\beta^*v_N`$ converge there. In the projected variance $`\|\alpha^*v_N+\overline{\beta^*v_N}\|^2`$, the interference therefore converges by pairing the opposite weights. The identity $`\alpha\alpha^*-\beta\beta^*=I`$ handles the diagonal contributions after subtracting $`\|v_N\|^2`$.
 The real projection onto $\chi$ is a fixed unit direction times $1/(10^6a\sqrt t)$ at that event. This proves (6) in the stated regularization. No choice of spatially uniform classical trajectory was made.

In this Gaussian state at fixed $\hbar>0$, the probability that $h(\chi_N)$ is nonzero is at most

```math
 \min\left(1,\frac{0.014}{\sqrt{2\pi\,{\rm Var}\,\delta\chi_N}}\right)
   \longrightarrow0.
```

At fixed interior $x$ the probability in fact equals

```math
  \frac{0.014\,a\sqrt{kt}}{\sqrt{\hbar\log N}}\left(1+O_{t,x,\hbar}(1/\log N)\right),
```

by integrating the Gaussian density over the fixed support. This asymptotic applies only for sufficiently large $N$ at fixed parameters. The same upper bound using the maximum density controls the expected square of the gate and of its product with any bounded commuting equal-time position factor of norm at most one. Integration against a fixed integrable spacetime weight on the finite interval preserves the vanishing of the expectation by dominated convergence. First sending $\hbar\to0$ with fixed $N$ recovers the classical gate, which is one on the plateau. If $\hbar\to0$ and $\hbar\log N\to c<\infty$, the limiting expected gate in the interior is the classical gate convolved in its clock argument with a Gaussian of variance $c/(2\pi k t a^2)$. For $c=0$ the broadening vanishes. A huge clock inertia can delay this failure to enormous $N$ without preventing it at fixed $\hbar$.

This is an obstruction to an unrenormalized substitution on the fluctuation state. Products with derivative fields in the equations are unbounded. Their matrix elements need not follow the gate expectation. No statement here sets the full nonlinear force to zero. A nonlinear theory would have to specify its composite operators, any physical sensor width or renormalization, and how the symmetries, energy accounting and continuum limit are maintained. The sufficient small-commutator regime in [Write](Write.md) avoids this particular conflict by shrinking the commutator rapidly while removing its lattice regulator. Its lattice state and the Gaussian used here have different preparations. Conversely the finite variance (2) is not invalidated by (6). A spatially integrated linear momentum and a nonlinear function of a point value are different questions about the same field.

## Reproducing the arithmetic

Run **python jacobi.py** with NumPy and SciPy installed and compare [the saved output](../../collection/Quantum-Write/jacobi.txt). The inequalities for §§4–6 use rational bounds and positive Taylor sums with geometric tail control for exponentials. The last two checks use floating point, comparing two oscillator representations and a backward adjoint on a synthetic smooth coupling, then checking the free cosine sum in (6). These are consistency tests. The field estimates use the analytic bounds of Lift directly.
