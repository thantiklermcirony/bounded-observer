# What two distributions of waiting times can certify

**Daniel John Murray · Bounded Observer R432 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [R431 direction test](../Draft-R431/Directions.md) · [R431 stability bound](../Draft-R431/Stability.md)

An experiment can draw a waiting time at random, read a signed response and keep only the average. Can a small collection of these averages predict the response to other probes at other times, even if the apparatus has arbitrarily fast hidden motion?

For a fixed proposed network from R431, two waiting-time distributions suffice for a quantitative bound. A uniform wait controls the size of the motion. A wait biased towards the end of the same interval measures its direction. The proof uses the spectral diameter of the **proposal only**. It constructs one auxiliary Hermitian matrix from all the averages and uses the group law of the actual motion to reach later times.

## 1. The experiment and result

There are $n$ identified qubits with calibrated axes, an arbitrary finite spectator and one time-independent Hermitian matrix $H$ on their tensor product. Write $U_t=e^{-itH}$. Use normalized traces $\tau_a,\tau_s$ on the active and spectator factors and $\tau=\tau_a\otimes\tau_s$. Square norms are normalized Hilbert–Schmidt norms $`\|X\|_2^2=\tau(X^\dagger X)`$ with the trace on the appropriate space. Active operators have implicit spectator identity.

The fixed proposal, with scalar removed, is
$$
 K=\sum_i h_i\cdot\sigma_i+
   \sum_{ij\in E}\sigma_i^\top J^{ij}\sigma_j .
$$
Use a simple graph, invertible real edge matrices and a fixed elimination order with the directions of [R431](../Draft-R431/Directions.md). At each removal choose independent unit vectors $x,z$. On each remaining edge oriented out of that vertex put $m_e=J_e^\top x,\ n_e=J_e^\top z$. The test uses one signed projection along $x$ when $m_e\perp n_e$. Include the second projection along $z$ on any edge lacking this orthogonality. All these choices concern the proposal. The actual $H$ can have interactions of any order. Section 6 gives a separate design for arbitrary edge ranks that pools the readings into two numbers.

With Hermitian contractions $A,D$, the record and its prediction are
$$
 f_{AD}(t)=\tau(D U_t^\dagger A U_t),\qquad
 f^0_{AD}(t)=\tau_a(D e^{itK} A e^{-itK}).
$$
Assume the same trace experiment on every trial, with a fresh preparation, a wait independent of the system and no intermediate intervention. The zero-time value $\tau_a(DA)$ is known. Fix time units and $h>0$. Write $\mathbb E$ for uniform averaging over $[0,h]$. Use the following two sets of means.

* **Uniform** $\bar f_{AD}=\mathbb E f_{AD}(t)$. Read both orders of every pair of singleton Pauli axes on each site and across each proposed edge, including all self-returns. Bound each discrepancy from the corresponding proposal mean by $\delta_U$.
* **Ramp** $\widetilde f_{AD}=\mathbb E[(2t/h) f_{AD}(t)]$. Read the within-site first-response settings and the signed edge settings. For the projection along $x$ take orthogonal unit $a,b$ with $a\times b=x$, $A=a\cdot\sigma_i$ and $D=(b\cdot\sigma_i)(y\cdot\sigma_j)$, $`y=m_e/\|m_e\|`$. For the additional projection replace $x,m_e$ by $z,n_e$. Bound each discrepancy from the proposal mean by $\delta_R$.

The two probability densities are $1/h$ and $2t/h^2$ on the interval. The bounds must include measurement and calibration uncertainties. No individual waiting-time label is needed after the trial.

**Theorem.** Put $\ell=h/\sqrt3$. For every real $T$ and **any** active contractions $A,D$, the error obeys

```math
 |f_{AD}(T)-f^0_{AD}(T)|
 \le \min\left\{2,\,
  2\sqrt{10}\left\lceil |T|/h\right\rceil
 \left(\ell b_*+\frac{h^2\|K^2\|_2}{2\sqrt5}\right)\right\}.
 \tag{1}
```

Sections 3 and 4 specify $`b_*`$ from the proposal and the two error bounds. With $\delta=\max(\delta_U,\delta_R)$, fixed proposal and directions, $h\to0$ and $\delta/h^2\to0$, the refined bound is

```math
 O\!\left((|T|+h)(h+\sqrt\delta/h)\right).
```

Thus $h$ proportional to $\delta^{1/4}$ yields an order $\delta^{1/4}$ guarantee at fixed $T$. Constants can be large for a poorly conditioned network. There is no upper bound assumed on the spectator dimension or the frequencies of $H$.

## 2. One Hermitian matrix for both sets of averages

Introduce two quantities on their respective settings,
$$
 F_{1,AD}=\frac{\mathbb E[t(f_{AD}(t)-f_{AD}(0))]}{\ell^2}
   =\frac{3}{2h}(\widetilde f_{AD}-f_{AD}(0)),\qquad
 F_{2,AD}=\frac{\bar f_{AD}+\bar f_{DA}-2f_{AD}(0)}{\ell^2}.
$$
The second quantity is an exact second derivative for an auxiliary problem. The first needs a correction. Neither step requires a Taylor expansion of the actual motion.

Project $U_t$ onto its spectator-only part and expand the rest in active Pauli strings $P$,
$$
 C_t=(\tau_a\otimes{\rm id})(U_t),\qquad
 U_t=I\otimes C_t-i\ell B(t),\qquad
 B(t)=\sum_{P\ne I}P\otimes B_P(t).
$$
The matrices $C_t$ are contractions, being averages of compressions of a unitary. Orthogonality gives

```math
 \|C_t\|_2^2+\ell^2\|B(t)\|_2^2=1 .
 \tag{2}
```

Take the real Hilbert space of matrix-valued functions with inner product $\Re\mathbb E\tau_s(X^\dagger Y)$ and append one real coordinate. Choose the vectors

```math
 b_P=(B_P,0),\qquad
 c=\left(\frac{t C_t}{\ell},
       \sqrt{1-\mathbb E[t^2\|C_t\|_2^2]/\ell^2}\right).
```

The second coordinate is real since $\mathbb E t^2=\ell^2$, and $c$ has unit length. Their span has finite real dimension. Map it isometrically by $\iota$ into real diagonal matrices with normalized trace inner product, sending $c$ to identity. This is possible by completing $c$ and identity to orthonormal bases of the same dimension. Set

```math
 G=\sum_{P\ne I}P\otimes\iota(b_P),\qquad
 S=\|G\|_2^2=\mathbb E\|B(t)\|_2^2,\qquad
 b=\|G-K\otimes I\|_2 .
```

This Hermitian $G$ has zero spectator-only part. Use $f^G$ for its trace records on the auxiliary space.

For Hermitian $A,D$, all coefficients $\tau_a([P,D]^\dagger[Q,A])$ are real because the two commutators are anti-Hermitian. Consequently preserving the real Gram matrix suffices to give

```math
 \begin{aligned}
 -(f^G_{AD})''(0)
 &=\Re\tau([G,D]^\dagger[G,A])\\
 &=\Re\mathbb E\tau([B(t),D]^\dagger[B(t),A])\\
 &=-F_{2,AD}.
 \end{aligned}
 \tag{3}
```

Here and below the trace follows the space in the formula. For the last line use $[U_t,A]=-i\ell[B(t),A]$ and expand the unitary commutators. The two cross terms are $-f_{AD}(t)$ and $-f_{DA}(t)$. In particular,

```math
 -\frac18\sum_{i,\alpha} F_{2,\sigma_i^\alpha,\sigma_i^\alpha}
 =\sum_{P\ne I}|\mathrm{supp}\, P|\,\|\iota(b_P)\|_2^2\ \ge S.
 \tag{4}
```

At each occupied site exactly two of its three axes anticommute with $P$ and each contributes four times the squared coefficient. For a fixed axis the resulting nonzero Pauli strings remain orthogonal.

For the first response, expand in the indicated order,
$$
 U_t^\dagger A U_t-A=U_t^\dagger[A,U_t]
   =i\ell (I\otimes C_t^\dagger)[B(t),A]
      -\ell^2 B(t)^\dagger[B(t),A].
$$
The coefficients $`\tau_a(D\,i[P,A])`$ are real. The linear term after weighting by $t/\ell^2$ and taking real trace averages therefore uses exactly $\langle c,b_P\rangle$. Since $\iota(c)=I$ this yields

```math
 (f^G_{AD})'(0)=F_{1,AD}+Q_{AD}(B),\qquad
 Q_{AD}(B)=\Re\mathbb E[t\,\tau(D B(t)^\dagger[B(t),A])].
 \tag{5}
```

The correction has a **plus** sign on this side. In the signed edge setting the derivative of a visible pair matrix $M$ is $-2x^\top M y$, since $i[p\cdot\sigma,a\cdot\sigma]=-2(p\times a)\cdot\sigma$.

## 3. An explicit first bound

Write $\Lambda$ for the spectral diameter of $K$ and $`k=\|K\|_2`$. Every derivative of order $j$ of a target record is bounded by $\Lambda^j$ using the norm of the commutator in an energy basis. The target has $f^0_{DA}(t)=f^0_{AD}(-t)$. Symmetric Taylor expansion in (3) now bounds the entrywise second derivative discrepancy of $G$ from $K$ by
$$
 v=\frac{6\delta_U}{h^2}+\frac{\Lambda^4 h^2}{20}.
$$
Indeed the remainder is bounded by $\Lambda^4\mathbb E t^4/(12\ell^2)$. Applying (4) to $G$ and its derivative counterpart to $K$ gives

```math
 S\le S_*=\sum_{P\ne I}|\mathrm{supp}\,P|\,|\tau_a(PK)|^2+\frac{3n v}{8},
 \qquad b\le b_{\max}=\sqrt{S_*}+k .
```

Trace Cauchy–Schwarz gives $|Q_{AD}(B)|\le 2hS$. Taylor expansion of the first target average costs at most $\Lambda^2\mathbb E t^3/(2\ell^2)$. A first derivative error bound for $G$ is therefore

```math
 u_c=\frac{3\delta_R}{2h}+\frac{3\Lambda^2 h}{8}+2h S_* .
```

For clarity, define $\mathcal B(u,v)$ by the explicit recurrence in [R431 stability, Sections 1–4](../Draft-R431/Stability.md). Its field, site, cofactor and signed projection bounds here are

```math
 r_i=\sqrt3\,u/2,\qquad b_i=9v/8+(2\|h_i\|+r_i)r_i,\qquad
 \omega_e=3v/8,\qquad a_e=\|m_e\|u/2,\qquad a'_e=\|n_e\|u/2 .
```

Use $`a'_e`$ only where the second reading is included. Each field coordinate is obtained from one first derivative divided by a signed two. A $3\times3$ block with entry errors at most $v$ has Frobenius norm error at most $3v$. The site inverse costs another factor $3/8$ in operator norm, the cross-site cofactor a factor $1/8$. The quantity $\mathcal B$ is the final square root of the sum of the squared field and residual bounds. Its hypotheses hold for the finite Hermitian $G$ by (3) and (5). Its spectator-only component vanishes, so

```math
 b\le b_*=\min\{b_{\max},\mathcal B(u_c,v)\}.
 \tag{6}
```

This already suffices for (1). The next refinement improves its rate.

## 4. Cancel the leading ramp error

Write $K=\sum_{P\ne I}k_P P$. By the isometry,

```math
 b^2=\sum_{P\ne I}\|b_P-k_Pc\|^2 .
```

Dropping the appended coordinate can only lower this sum. Thus for $`B_*(t)=(t/\ell)K\otimes C_t`$,

```math
 \mathbb E\|B(t)-B_*(t)\|_2^2\le b^2,\qquad
 \mathbb E\|B_*(t)\|_2^2\le k^2.
 \tag{7}
```

Expanding the difference of the two quadratic terms in (5) in one factor at a time then gives

```math
 |Q_{AD}(B)-Q_{AD}(B_*)|\le 2h(\sqrt{S_*}+k)b .
```

Let $q_K=\Re\tau_a(DK[K,A])=-(f^0_{AD})''(0)/2$. The identity follows by averaging the trace with its complex conjugate. For the target version of the first average, Taylor's theorem gives

```math
 F^0_{1,AD}=(f^0_{AD})'(0)-q_K\,\mathbb E t^3/\ell^2+\epsilon,
 \qquad |\epsilon|\le \Lambda^3 h^2/10 .
```

The remainder is bounded by $\Lambda^3\mathbb E t^4/(6\ell^2)$. The comparison term in (5) is

```math
 Q_{AD}(B_*)=\frac{q_K}{\ell^2}\mathbb E[t^3\|C_t\|_2^2].
```

By (2), adding this term cancels the displayed quadratic contribution up to $`|q_K| h^3 S_*\le 2k^2h^3S_*`$. Hence the actual first derivative discrepancy **of the auxiliary matrix** is bounded by $u=u_0+q b$, where

```math
 u_0=\frac{3\delta_R}{2h}+\frac{\Lambda^3h^2}{10}+2k^2h^3 S_*,
 \qquad q=2h(\sqrt{S_*}+k).
```

To solve this inequality without knowing $b$, compute $C$ once by the R431 recurrence with the independent inputs

```math
 r_i=\sqrt3/2,\quad b_i=9/8+\sqrt3\|h_i\|+3/4,\quad
 \omega_e=3/8,\quad a_e=\|m_e\|/2,\quad a'_e=\|n_e\|/2.
```

With $\rho=u+u^2+v$ in the chosen units, each field error in Section 3 is bounded by $\sqrt\rho$ times its displayed input here, all other errors by $\rho$ times theirs. The recurrence is monotone in each input. Under this scaling the row and residual bounds scale by $\sqrt\rho$, the pair bounds and budget increments by $\rho$. This follows at every removal from the root formula $R(\rho s,\sqrt\rho t)=\sqrt\rho R(s,t)$ of R431. Thus $\mathcal B(u,v)^2\le C^2(u+u^2+v)$.

Set $L=1+u_0+q b_{\max}$. We have $b^2\le C^2(Lu_0+Lqb+v)$. The refined $`b_*`$ is the smaller of (6) and
$$
 \frac{C^2Lq+\sqrt{(C^2Lq)^2+4 C^2(Lu_0+v)}}{2}.
 \tag{8}
$$
For $\delta/h^2\to0$ as $h\to0$, $`S_*`$ and $L$ stay bounded, $q=O(h)$ and $u_0+v=O(h^2+\delta/h^2)$. This proves $`b_*=O(h+\sqrt\delta/h)`$.

## 5. From average motion to every later record

By (7) the mean square distance of $U_t$ from $(I-itK)\otimes C_t$ is at most $`\ell^2 b_*^2`$. Taylor expansion of the target exponential with unitary remainder and $\mathbb E t^4=h^4/5$ give

```math
 \left(\mathbb E\|U_t-e^{-itK}\otimes C_t\|_2^2\right)^{1/2}
 \le \ell b_*+\frac{h^2\|K^2\|_2}{2\sqrt5}=:M .
```

For composition we need genuine spectator unitaries. Define

```math
 d(t)=\min_{W\ {\rm unitary}}\|U_t-e^{-itK}\otimes W\|_2,\quad
 D_t=(\tau_a\otimes{\rm id})((e^{itK}\otimes I)U_t).
```

Projection onto spectator-only matrices has squared residual $`1-\|D_t\|_2^2`$, at most the squared residual with $C_t$. Completing a polar factor of $D_t$ to a unitary gives $d(t)^2=2(1-\tau_s|D_t|)$ by maximizing the real trace overlap. Since $D_t$ is a contraction, $`\tau_s|D_t|\ge\|D_t\|_2^2`$. Consequently $\mathbb E d(t)^2\le 2M^2$.

The group laws of $U_t$ and $e^{-itK}$ make $d$ even and subadditive. Multiply two candidate approximations and use unitary invariance of the norm. For $r,s\in[0,h]$ we obtain $d(r)\le d(s)+d(|s-r|)$. Under uniform $s$ the density of $|s-r|$ relative to uniform measure is, almost everywhere,
$$
 N_r(t)=\mathbf1_{t\le r}+\mathbf1_{t\le h-r}.
$$
Its mean is one and it is bounded by two. Thus $\mathbb E(1+N_r)^2\le5$ and Cauchy–Schwarz gives

```math
 d(r)\le\mathbb E[(1+N_r(t))d(t)]\le\sqrt{10}\,M .
```

Split a nonzero $T$ into $\lceil |T|/h\rceil$ equal pieces and apply subadditivity again. Replacing each propagator once in the active record costs at most $d(T)$ per replacement by trace Cauchy–Schwarz. The spectator unitary cancels. This proves (1), with zero error at $T=0$. The minimizing unitaries can depend on time. No single spectator generator has been inferred.

## 6. A second design with just two pooled means

There is a short alternative if one can afford up to three signed directions on a link. Adapt the weighted comparison of [R427](../Draft-R427/Drift.md) and [R431, Section 4](../Draft-R431/Tolerances.md). This version permits arbitrary ranks and needs no elimination order. Choose settings independently of the waits and the device.

1. With a uniform wait, choose one of the $3n$ singleton Pauli self-returns uniformly. Keep the pooled mean.
2. Write each edge as a sum of positive singular terms $J_e=\sum_j s_{ej}x_{ej}y_{ej}^\top$. Give the signed projection along $x_{ej},y_{ej}$ weight $2s_{ej}$. Give each nonzero field's signed projection along $`h_i/\|h_i\|`$ weight $`\|h_i\|`$, using the same perpendicular input and output prescription without a second site. Draw proportionally to these weights, use a ramp wait and keep the pooled mean. If the total weight $`W=\sum_i\|h_i\|+2\sum_{e,j}s_{ej}`$ vanishes, omit this step.

Use $\delta_U,\delta_R$ as errors in the two pooled means alone. The bounds $v$ and $u$ from Sections 3–4 then apply to the respective **pooled** derivative discrepancies. Indeed the construction of $G$ works simultaneously for all settings whether recorded separately or pooled. Equations (3) and (5) are linear in the setting probabilities. The remainders and the bounds on the correction are uniform across settings. Equation (4) only needs the pooled self-return to prove $`S\le S_*`$.

For a Hermitian $V$ with no spectator-only component write $`\|V\|_w^2=\sum_P|\mathrm{supp}\,P|\,\|V_P\|_2^2`$ in its active Pauli expansion. In this real inner product, the second pool's derivative for $G$ equals $-2\langle G,K\otimes I\rangle_w/W$ when $W>0$. This follows from the signed $-2$ coefficient rule and the support weights one for a field and two for a pair. Hence

```math
 \begin{aligned}
 b^2 &\le \|G-K\otimes I\|_w^2\\
 &=\|G\|_w^2-\|K\|_w^2-2\langle G-K\otimes I,K\otimes I\rangle_w\\
 &\le (3n/8)v+W u .
 \end{aligned}
```

Here $`\|K\|_w`$ has the same value with or without the spectator. The first difference uses (4). The last term vanishes for $W=0$. Consequently (1) holds with the especially simple choice

```math
 b_*=\min\left\{ b_{\max},
   \frac{Wq+\sqrt{(Wq)^2+4((3n/8)v+W u_0)}}{2}\right\}
```

by substituting $u=u_0+qb$. This has the same asymptotic rate. Pooling assumes a fixed proposal selected before testing and access to all settings with positive probability. The errors must cover calibration of their probabilities as well. Two means can require many trials.

The same proof works for **any traceless active proposal** $K=\sum_{P\ne I}k_P P$ if products on the entire support can be read. Give string $P$ weight $`|\mathrm{supp}\,P|\,|k_P|`$. At one occupied site choose the input and output axes whose cross product is the signed axis of $P$ there, including $`\mathrm{sign}\, k_P`$. Multiply the output by the other factors of $P$. The commutator and Pauli orthogonality select precisely $-2\mathrm{sign}(k_P)\tau((P\otimes I)G)$ in the derivative. The same weighted inner product follows with $W$ the sum of the new weights. The number of possible product settings can now grow exponentially.

## 7. What the calibration buys

If a waiting-time law differs from the intended one by total variation distance $\beta$ in the supremum-over-events convention, add $2\beta$ to that mean's error margin for records bounded by one. For independent additive timing jitter $\xi$, the uniform law costs at most $\mathbb E|\xi|/h$ in total variation, the ramp at most $2\mathbb E|\xi|/h$. For a fixed shift of size $a\le h$, integrate the overlapping densities to obtain $a/h$ and $1-(1-a/h)^2$ respectively, then average the bounds. Clipping to the interval cannot increase these distances. This is one sufficient clock contract. The proof supplies no physical clock.

Two limits are worth separating.

* **A finite list of exact waits can miss rapid motion.** For $K=0$ on one qubit take $H=\Omega Z$. At any prescribed finite set of waits $t_j$, arbitrarily large $\Omega$ make all $\Omega t_j$ simultaneously close to multiples of $\pi$. To see this, partition the unit cube into small boxes and take the fractional parts of $`m(t_j/\pi)_j`$ for positive integers $m$. One box contains infinitely many points counted with multiplicity. Two indices arbitrarily far apart in that box give the claimed $\Omega$ by subtraction. All the listed records then approach the target while the $X$ self-return at $\pi/(2\Omega)$ is $-1$. A finite random sample from a calibrated continuous distribution can still estimate its mean for a fixed device. A deterministic quadrature rule needs further justification.
* **Active records can hide arbitrarily large generator errors.** In spectator dimension $d_s$ let $H=K\otimes I+\Omega P\otimes|s\rangle\langle s|$ for a unit spectator vector and a nonidentity active Pauli string $P$. Every active trace record differs by at most $2/d_s$ at every time, since only one sector changes. Even after optimal subtraction of spectator-only terms the generator error is $|\Omega|/\sqrt{d_s}$. The conclusion concerns the normalized trace experiment. It gives no uniform guarantee for a preparation concentrated in that sector.

This is a conditional prediction theorem for a calibrated finite quantum model. It does not identify the clock, the tensor factors or the physical origin of the proposed law.
