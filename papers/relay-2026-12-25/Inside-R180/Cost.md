# What does it cost to keep the clock moving?

**R180 · A cutoff-dependent resource bound for the R179 clock**  
[Guide](README.md) · [Fixed momentum limit](Limit.md) · [Arithmetic and finite examples](cost.py) · [Recorded run](cost.txt)

There are two very different ways for a scalar clock to pass a speed test. It can remain in a specified range of ordinary, nonzero speeds. Or it can pass a lower threshold by moving arbitrarily fast. When visible momentum is unrestricted these tests have sharply different prices.

For a fixed three-dimensional cavity with a regular increasing cutoff $\Lambda$, a fixed positive clock mass and a common positive derivative coupling, the following are **instantaneous state-preparation costs**. Fix a required probability $`0<q\le1`$, independent of cutoff. Energy is measured above the uncoupled rest vacuum of the retained oscillators.

| Event with probability at least $q$ | Minimum mean excitation energy, in order of growth |
|---|---|
| Speed in a fixed interval $[a,d]$, $`0<a<d<\infty`$ | $\Theta(\Lambda^8)$ |
| Speed at least $a$, with no upper limit | $\Theta(\Lambda^2)$ |

Here $\Theta$ means matching lower and upper bounds up to positive constants independent of the cutoff. The first result includes a leading constant below. The cheaper construction uses high velocities on a specific continuation of the nonconvex kinetic law. The lower bounds apply to every state, including those accessible through visible controls alone. The upper constructions allow arbitrary state preparation, including direct squeezing of hidden momenta. They do not establish that an observer has that access. Neither price includes a mechanism for producing the state, a measurement of the velocity, or maintaining a stable rate for an interval. A sustained requirement implies the instantaneous lower bounds. An instantaneous construction alone does not prove sustained operation.

There is a more general exact test. Along nested modes with $k_i\to\infty$, **every** family of uniformly bounded mean excitation energy has clock velocity tending to zero in probability exactly when $\sum_i b_i k_i$ diverges. Visible momenta need no a priori bound. Convergence of the velocity times the state in Hilbert norm is a stronger assertion and can fail even under a hard energy ceiling.

## 1. Energy and the velocity being tested

Take the free homogeneous clock of R179, $\hbar=1$, with bare inertia $M>0$, conjugate momentum $p$ and finitely many oscillator modes at each cutoff. Denote their momenta and positions by $P_i,Q_i$, with positive wave numbers $k_i$ and nonnegative couplings $b_i$. Use the momentum representation, with $Q_i=i\partial_{P_i}$. The clock and oscillator momenta themselves are real and unrestricted. Define

```math
 \begin{aligned}
 H_{\rm rest}&=\tfrac12\sum_i(P_i^2+k_i^2Q_i^2-k_i),\\
 J_p(v;P)&=pv-\tfrac M2v^2-\tfrac12\sum_iP_i^2\frac{b_i v^2}{1+b_i v^2},\\
 D_p(P)&=\max_{v\in\mathbb R} J_p(v;P),\qquad H=H_{\rm rest}+D_p .
 \end{aligned}                                                       \tag{1}
```

Both terms of $H$ are nonnegative. The state is normalized, with $\langle H\rangle=E$. Additional reference systems can be spectators. The probability bounds also apply to mixed states by purification. Zero-coupling modes can be omitted from all active sums.

The velocity observable is the joint momentum multiplier given by a maximizing $v$. At differentiability points it is $\partial_p D_p$, the clock's Hamiltonian velocity. Convexity in $p$ gives differentiability almost everywhere in each momentum line, and a tie between two distinct velocities entails nondifferentiability there. For ordinary wave packets such sets are null. The bounds allow either maximizing choice at a tie. With a bounded momentum range in $p$ the formula also follows on suitable test vectors from the commutator with $i\partial_p$. No velocity is inferred from $p/M$ alone.

We use the global Legendre–Fenchel choice in (1). It agrees with the unique ordinary Legendre branch for $|p|\sqrt{\max b_i}<2M$ by R179. At larger $p$ this continuation is an input. In particular a bound on $D_p$ concerns the energy of the coupled system, including the change in oscillator kinetic energy. Its value can be much smaller than $p^2/(2M)$.

Write $B=\sum_i b_i P_i^2$. At a maximizer,

$$
 p=v\left(M+\sum_i\frac{b_iP_i^2}{(1+b_i v^2)^2}\right),\qquad
 \frac{p^2}{2(M+B)}\le D_p\le\frac{p^2}{2M}.                        \tag{2}
$$

The lower estimate follows by testing the quadratic obtained by replacing every denominator in (1) by one. The upper estimate drops the penalty. In particular $|p|/(M+B)\le |v|\le |p|/M$.

## 2. An exact criterion without fixing the visible momentum

Keep $M$ fixed and the list of modes nested, with the wave numbers tending to infinity. Let $E\le E_c$ uniformly.

**One mode controls large velocities.** Fix an active mode $i$, a threshold $A>0$ and an energy allowance $L>0$. Define $c_i(A)=b_iA^2/[2(1+b_iA^2)]$. At fixed $p$ and all other momenta, let $x=P_i^2$. On the event $|v|\ge A$, $D_p\le L$, the possible $x$ lie in an interval of length at most $L/c_i(A)$. In fact if $`x_1<x_2`$ are both in that event, testing the maximizer at $x_2$ in the first objective gives
$$
 L\ge D_p(x_1)\ge D_p(x_2)+c_i(A)(x_2-x_1).
$$

The projection onto that oscillator's vacuum misses squared norm at most $E_c/k_i$ by its gap. In the projected state its momentum has density $(\pi k_i)^{-1/2}e^{-P_i^2/k_i}$. The inverse image of an interval of length $l$ in $P_i^2$ has total length at most $2\sqrt l$. The triangle inequality and Markov's inequality therefore give

$$
 \Pr(|v|\ge A)\le\frac{E_c}{L}+
 \left[\left(\frac{2}{\sqrt\pi}\sqrt{\frac{L}{k_i c_i(A)}}\right)^{1/2}
          +\sqrt{E_c/k_i}\right]^2 .                               \tag{3}
$$

This is uniform over all clock packets and correlations. If there are infinitely many active modes, one can first take $L$ large, fix one sufficiently high active $k_i$, and then take $A$ large enough that $b_i A^2\ge1$. For all later cutoffs the probability of this very large speed is as small as desired. This gives uniform tightness for large cutoffs. If the $b_i$ are unbounded, a subsequence with $b_i\ge1$ and $k_i\to\infty$ already proves vanishing probability at every fixed positive threshold by (3).

**Finite speeds when $b_i\le b_+<\infty$.** For $a\le |v|\le d$, (2) implies
$$
 D_p\ge \frac{a^2}{2(1+b_+d^2)^4}(M+B).
$$
If $\sum_i b_i k_i$ diverges, $B$ diverges in probability under every such state family. To see this project a whole tail of the retained oscillators, starting at index $j$, onto its joint vacuum. The squared norm missed is at most $E_c/\inf_{i\ge j}k_i$. In the projected state, for any fixed $z>0$ and $C>0$,

```math
 \Pr\!\left(\sum_{i=j}^{N}b_iP_i^2\le C\right)
 \le e^{zC}\prod_{i=j}^{N}(1+z b_i k_i)^{-1/2}\longrightarrow0.
```

The product tends to zero because $\sum\log(1+z b_i k_i)$ diverges. First send $N$ to infinity at fixed $j$, then $j$ to infinity, using the projection norm bound. Splitting at $B=C$ and using the energy estimate excludes every compact speed band away from zero. Together with (3) this proves vanishing in probability.

**Converse.** If $\sum b_i k_i$ converges, take the joint vacuum and a fixed normalized visible packet in $`[p_*,2p_*]`$ with $`p_*>0`$. Its excitation energy is at most $`2p_*^2/M`$ and $\langle B\rangle=\sum b_i k_i/2$ is bounded. With probability at least one half, $B$ is bounded by a fixed constant, so the lower velocity bound in (2) keeps a nonzero speed with positive probability.

These implications prove the criterion. There is no assumption that high occupation states are impossible. The energy estimate limits their weight even if the visible momentum is chosen in response to hidden fluctuations.

## 3. A compact band of nonzero speeds

In §§3–6 take a common coupling $b>0$ for the active modes. Put
$$
 S=\sum_i P_i^2,\qquad K=\sum_i k_i,\qquad k_+=\max_i k_i,\qquad
 J=\sum_i k_i^3 .
$$
Here $J$ without subscripts is a spectral sum, distinct from the objective $J_p$ in (1).

**The precise kinematic restriction.** By reflection take $p,v\ge0$. For $`x=\sqrt b\,v`$, $`y=\sqrt b\,p/M`$ and $C=bS/M$ the objective in units $M/b$ is
$$
 j(x)=yx-x^2/2-Cx^2/[2(1+x^2)].
$$
At any stationary $x>0$, $y=x+Cx/(1+x^2)^2$, and direct subtraction gives
$$
 j(z)-j(x)=\frac{(z-x)^2}{2}
 \left[-1+\frac C{(1+x^2)^2}
 \left(x^2-\frac{(xz-1)^2}{1+z^2}\right)\right].
$$
The inner maximum is attained at $z=1/x$ or approached there when $x=1$. Thus a stationary velocity is globally maximizing exactly when
$$
 C\le(x+x^{-1})^2,\qquad
 S\le M\left(|v|+\frac1{b|v|}\right)^2.                             \tag{4}
$$
Consequently $a\le|v|\le d$ forces $S\le R^2$, where

```math
 R^2=M\max\{(a+1/(ba))^2,(d+1/(bd))^2\}.
```

The maximum is at an endpoint by convexity. This restricts each occupied momentum point in the event.

**Energy lower bound.** For $K>2k_+$ an integration by parts with components $k_i P_i/(S+\delta)$ gives

```math
 (K-2k_+)\left\langle\frac1{S+\delta}\right\rangle
 \le 2\left(\sum_i k_i^2\|\partial_{P_i}\psi\|^2\right)^{1/2}
       \left\langle\frac1{S+\delta}\right\rangle^{1/2}.
```

Indeed the divergence of the vector field is at least $(K-2k_+)/(S+\delta)$, and $S/(S+\delta)^2\le1/(S+\delta)$. Apply this first on a smooth core, then by form approximation, and send $\delta\downarrow0$. Dropping nonnegative kinetic terms yields, for band probability at least $q$,

```math
 \boxed{\quad E\ge q\,\frac{(K-2k_+)^2}{8R^2}-\frac K2.\quad}          \tag{5}
```

**Sharp leading constant.** If $K\to\infty$ and $k_+/K\to0$, the infimum divided by $K^2$ tends to $q/(8R^2)$. To show attainability in the limit, choose a speed $v_c$ strictly inside the band and $`0<S_c<M(v_c+1/(bv_c))^2`$. At $p_c=v_c(M+bS_c/(1+bv_c^2)^2)$ the maximum is strict by (4). By continuity and coercivity every maximizer remains inside the band on a neighborhood of $(p_c,S_c)$. Take a narrow visible packet there and a product momentum Gaussian with variances $d_i=k_i S_c/K$. Then $\langle S\rangle=S_c$ and $`\mathrm{Var}\, S=2\sum d_i^2\to0`$.

Multiply the Gaussian by a smooth function of $S$ equal to 1 near $S_c$ and supported inside that neighborhood, and normalize. This puts the band probability at 1. The normalization tends to one. The uncut oscillator derivative energy is $\sum k_i^2/(8d_i)=K^2/(8S_c)$. The cutoff derivative contributes at most a constant times $k_+^2 S_c=o(K^2)$ to the squared gradient norm. The cross term is $o(K^2)$ by Cauchy–Schwarz. The remaining positive terms are bounded because $S,p$ have bounded support. For probability $q<1$ use weight $q$ on this state and the rest on the vacuum with a disjoint clock band approaching zero. This can be a pure superposition since the observables and Hamiltonian are diagonal in clock momentum. Approach the maximizing endpoint with $v_c$ and then its allowed radius with $S_c$. Together with (5) this proves the infimum statement.

An exact single nonzero velocity has probability zero in ordinary normalizable wave packets, since its stationary equation fixes $p$ at each $P$. The interval can be narrow but has positive width.

## 4. A lower threshold with no upper speed limit

Select $n\ge8$ active modes with $k_i\ge\kappa>0$. Other momenta and all reference labels can be spectators in the bound. Write $c=ba^2/[2(1+ba^2)]$ and $D=2E/\kappa+3$. We claim that for any $L>0$,
$$
 \Pr(|v|\ge a)\le \frac{E}{L}+\frac{D}{n}+
         \frac{2L}{\kappa c\sqrt n}\sqrt D .                          \tag{6}
$$

Scale the selected momenta by $y_i=P_i/\sqrt{k_i}$, with the unitary change of density. Their excitation operator dominates $\kappa(-\Delta_y+|y|^2-n)/2$ because each one-dimensional number operator is nonnegative. In polar coordinates $r=|y|$, $\theta=y/r$, absorb the volume factor into $u=r^{(n-1)/2}\psi$. Dropping the angular derivative energy gives
$$
 \int \left(|\partial_r u|^2+
 \left[r^2+\frac{(n-1)(n-3)}{4r^2}-n+3\right]|u|^2\right)\le D .
$$
The integral includes $dr$, angles and all spectators. This follows by expanding the radial derivative and integrating once. The bracket is everywhere nonnegative by the arithmetic–geometric mean inequality, and at least $n$ for $r\le\sqrt n/4$. For the latter use $4(n-1)(n-3)/n-n+3\ge n$. Thus the small-radius event costs at most $D/n$ in probability.

Hold the angle and all spectators fixed. On $D_p\le L,\ |v|\ge a$, the same comparison of two objective values as in (3) bounds the range of $r^2$ by $L/(\kappa c)$, since $\sum k_i\theta_i^2\ge\kappa$. Above $\sqrt n/4$ this gives an interval of length at most $2L/(\kappa c\sqrt n)$ in $r$. For each radial slice the bound $`\sup_r|u(r)|^2\le\|u\|_2\|\partial_r u\|_2`$ follows by integrating the derivative of $|u|^2$ from both ends and averaging. The trace at zero vanishes from the radial energy. Integrate over spectators and angles by Cauchy–Schwarz, then add $\Pr(D_p>L)\le E/L$ to obtain (6). The estimates extend from smooth states by form approximation.

Optimizing $L$ gives $`q\le D/n+2D^{3/4}/(\sqrt c\,n^{1/4})`$ for threshold probability at least $q$. In particular
$$
 E\ge\frac\kappa2\left[
 \min\left(\frac{qn}{2},\left(\frac{c q^2}{16}\right)^{2/3}n^{1/3}\right)-3
 \right].                                                         \tag{7}
$$
This grows at least as a positive constant times $\kappa n^{1/3}$ for fixed $q,a,b$ as $n$ increases. The argument still works for varying couplings on the selected modes if $b$ in $c$ is replaced by their positive lower bound.

## 5. A matching high-velocity construction

The large-speed loophole in a compact-band argument is real. The following state squeezes just **one collective radius** of the hidden momentum distribution.

Write $\lambda=p^2/M$, and take $p>0$. Testing $v=p/M$ gives $D_p\ge(\lambda-S)/2$. At $S=\lambda$ the identity
$$
 j(x)=\tfrac12-\frac{(x^2-yx+1)^2}{2(1+x^2)}
$$
gives $D_p\le M/(2b)$. Decreasing $S$ changes a trial value by at most half the decrease. Consequently

```math
 0\le D_p\le \frac{M}{2b}+\frac{(\lambda-S)_+}{2}.                    \tag{8}
```

For $y\ge2$ and $S<\lambda$, all maximizing speeds satisfy $v\ge p/(2M)$. Indeed at equality the largest maximizer is $x_+=(y+\sqrt{y^2-4})/2$, and decreasing $S$ strictly favors larger positive $x$ over smaller ones. Similarly for $S>\lambda$ the velocity cannot exceed the smaller root divided by $\sqrt b$. Another useful version fixes $S$ with $C=bS/M>4$ and varies $p$. At $\lambda=S$ the two roots are reciprocal. Increasing $p$ favors the larger one, decreasing $p$ the smaller one. In particular for $`\lambda<S`$,
$$
 |v|\le\frac{2\sqrt M}{b\sqrt S}.                                   \tag{9}
$$

**Preparing a narrow interval in $S$.** Let $\Omega$ be the active rest vacuum and $w=J^{1/3}$. Assume $w\le K/8$ and $32\sum k_i^2/K^2\le1/2$, which hold eventually for the dense cutoffs below. Use

```math
 \phi_s=F((S-s)/w)\,\Omega,\qquad
 F(x)=\cos(\pi x/2)\ \ (|x|\le1),\qquad F(x)=0\ \ (|x|>1).
```

The letter $s$ here is an adjustable center of the momentum-squared interval. In the vacuum $\mathbb E S=K/2$, $`\mathrm{Var}\, S=\sum k_i^2/2`$. Chebyshev's bound gives probability at least $1/2$ in $|S-K/2|\le K/8$. Hence

```math
 \int_{K/4}^{3K/4}\|\phi_s\|^2ds\ge \tfrac w2\int F^2 .
```

By the oscillator ground-state identity, obtained by integrating the Gaussian cross term by parts,

```math
 \langle F\Omega,H_{\rm rest}F\Omega\rangle
 =\tfrac12\sum_i k_i^2\,\mathbb E_\Omega|\partial_{P_i}F|^2 .
```

Consequently $\int_{\mathbb R}\langle\phi_s,H_{\rm rest}\phi_s\rangle ds=(J/w)\int |F'|^2$, using $\mathbb E_\Omega P_i^2=k_i/2$. Some normalized member with $s\in[K/4,3K/4]$ therefore has rest excitation at most $\pi^2J/(2w^2)$. These are finite form-domain states.

Use an independent positive clock packet supported at $\lambda\in[s+2w,s+3w]$. On the whole product support $w\le\lambda-S\le4w$, so (8) bounds the mean total excitation by
$$
 E_{\rm fast}\le \left(\frac{\pi^2}{2}+2\right)J^{1/3}+\frac{M}{2b}.
                                                                    \tag{10}
$$
For $K$ large enough $y\ge2$ throughout. The speed then satisfies $v\ge\sqrt{K/M}/4$ with probability 1. The high momentum costs energy, but charging $p^2/(2M)$ on top of the unchanged oscillator vacuum energy would double count part of the kinetic energy. Equation (1) accounts for its redistribution. This construction probes the global continuation outside the uniform regular interval of R179.

**Cutoff scaling.** Suppose the retained active frequencies are at most $\Lambda$ and there are $\Theta(\Lambda^3)$ of them, including $\Theta(\Lambda^3)$ in a shell $[\alpha\Lambda,\Lambda]$ for fixed $0<\alpha<1$. These assumptions hold for a fixed periodic three-dimensional box with a fixed nonzero set of species and a wave-number cutoff. One can count lattice points by enclosing their unit cells between balls with radii shifted by a constant. Then $K=\Theta(\Lambda^4)$, $J=\Theta(\Lambda^6)$, $\sum k_i^2=\Theta(\Lambda^5)$. Equations (5), (7) and (10) prove the two different orders in the opening table. If the velocity is required to stay in the regular region of clock **momentum**, $|p|\sqrt b<2M$, then $|v|<2/\sqrt b$. The high-speed construction is excluded. For $a<2/\sqrt b$ the order $\Theta(K^2)$ can be reached there by the §3 construction with small fixed $S_c$ and $v_c$ strictly between $a$ and $2/\sqrt b$.

## 6. What probability convergence leaves open

**Rare tails at bounded mean energy.** Mix the fast family (10) with the joint rest vacuum and a disjoint, narrow positive clock packet near zero. Take weight inversely proportional to the upper bound in (10), in fixed units. This can again be a pure superposition. The mean excitation stays bounded. In the three-dimensional cutoff just described the fast weight is $\Theta(\Lambda^{-2})$, while the speed on that component is at least a positive constant times $\Lambda^2$. The mean speed stays bounded away from zero, and $`\|v\psi\|^2`$ grows at least as $\Lambda^2$. Thus no mean-energy-only theorem can replace the probability conclusion by convergence of the mean speed or of the velocity in Hilbert norm. A fixed bound on $|p|$ would of course imply a fixed bound on $|v|$, making the stronger conclusions follow from convergence in probability.

### A hard spectral ceiling has a critical value

Consider instead states in the spectral subspace $0\le H\le E_c$ for fixed $E_c>0$. Keep the three-dimensional scaling of §5 with fixed $M,b$ and the lowest active frequency bounded below by $k_{\min}>0$. There is a sharp boundary for the stronger assertion about the vector norm. In this single-coupling model, write $E_b=M/(2b)$.

* For $`E_c<E_b`$, $`\|v\psi\|\to0`$ uniformly in the spectral subspace.
* For $E_c=E_b$, some normalized states in the subspace keep $`\|v\psi\|`$ bounded away from zero.
* For $E_c>E_b$, some normalized states in the subspace have $`\|v\psi\|\to\infty`$.

The second and third cases still obey vanishing speed **in probability**. A large velocity on a small part of a momentum wavefunction can matter to its second moment. The conclusions here concern a spectral ceiling on the full coupled energy in (1), with its stated vacuum subtraction.

**Below the boundary.** Work first at fixed $p$, omitting uncoupled modes, which can only reduce the available energy. Write $m=K/2$ and $\bar S=\langle S\rangle$. Integration by parts and Cauchy–Schwarz give $`\sum k_i^2\|\partial_i\psi\|^2\ge K^2/(4\bar S)`$ for a normalized state. Consequently
$$
 \langle H_{\rm rest}\rangle\ge
 \frac{(\bar S-m)^2}{2\bar S},\qquad
 \bar S\le m+E_c+\sqrt{E_c(E_c+K)}.
$$
By (2) and Jensen's inequality,
$$
 \langle D_p\rangle\ge \frac{M\lambda}{2(M+b\bar S)} .
$$
Hence for $`E_c<E_b`$ every occupied fiber has $\lambda\le\alpha m$ with some fixed $\alpha<1$ at all large cutoffs. Take $\alpha<\beta<\gamma<1$. For $S\ge\beta m$ equation (9) gives $v^2=O(1/K)$. At smaller $S$ the crude bound is $v^2\le\lambda/M=O(K)$.

To control the latter tail let $\chi$ be a smooth cutoff equal to 1 below $\beta m$, zero above $\gamma m$, between 0 and 1, with $|\chi'|\le C/K$ as a function of $S$. The same uncertainty bound applied to $\chi\psi$ yields $`\langle\chi\psi,H\chi\psi\rangle\ge c_0 K\|\chi\psi\|^2`$ with $c_0>0$. On the other hand, localization by integration by parts gives

```math
 \langle\chi\psi,H\chi\psi\rangle
 =\mathrm{Re}\langle\chi^2\psi,H\psi\rangle+
  2\sum_i k_i^2\langle P_i^2|\chi'(S)|^2\rangle
 \le E_c\|\chi\psi\|+C_1 k_+^2/K .
```

Here the spectral ceiling is essential for $`\|H\psi\|\le E_c`$. Solving this quadratic gives $`\|\chi\psi\|^2=O((E_c^2+k_+^2)/K^2)`$. Thus the velocity second moment tends to zero since $k_+^2/K\to0$. The estimates are uniform on the occupied fibers and integrate over $p$.

**A steep part of the lowest dispersion.** Put $V_2=\sum k_i^2$, choose fixed units for the logarithm, and set
$$
 d_K=2\sqrt{V_2\log K},\qquad \lambda_-=m-d_K,\qquad
 \lambda_+=m+d_K,\qquad p_\pm=\sqrt{M\lambda_\pm}.
$$
Here $d_K/m=\Theta(K^{-3/8}\sqrt{\log K})$ tends to zero. Write $F(p)$ for the lowest eigenvalue of $H$ in the fiber at $p\ge0$. The oscillator is confining and $D_p$ is a bounded continuous multiplier for each fixed $p$. Thus a ground vector exists. The maximum formula and $|v|\le p/M$ imply that $F$ is nondecreasing and Lipschitz on compact intervals. At a differentiability point,
$$
 F'(p)=\langle v\rangle_{\psi_p}
$$
for any normalized ground vector $\psi_p$. To see this, use that vector as a trial state at $p+\delta$ for both signs of $\delta$. For fixed $p>0$ a tie can occur only at $S=\lambda$. Indeed, by the stationary identity in §3 two different maxima must be reciprocal in scaled speed, which gives $C=y^2$. That shell has measure zero. The local velocity bound permits differentiation of the trial expectation by dominated convergence.

At $\lambda_-$ a trial vacuum gives
$$
 F(p_-)\le E_b(1-d_K/m)+o(d_K/m).                                   \tag{11}
$$
Indeed the vacuum law obeys $\Pr(S\le m-d_K)\le\exp(-d_K^2/V_2)=K^{-4}$. Its centered negative Laplace transform is at most $\exp(t^2 V_2/4)$ by $\log(1+x)\ge x-x^2/2$ for $x\ge0$. Optimize the exponential tail at $t=2d_K/V_2$. On that rare event use $D_p\le\lambda_-/2$. On $S>\lambda_-$ we have $x\le 2/y$ by §5. In the quadratic penalty of (1) this gives
$$
 D_p\le E_b(1+4/y^2)\lambda_-/S .
$$
Use $\lambda_-/S\le\lambda_-/m+|S-m|/m$ on this set and $\mathbb E|S-m|\le\sqrt{V_2/2}=o(d_K)$ to conclude (11).

At $\lambda_+$ the ground energy exceeds any fixed ceiling eventually. Otherwise the bound on $\bar S$ above contradicts $\langle D_p\rangle\ge(\lambda_+-\bar S)/2$. At $p$ between $p_-$ and $p_+$, the small and large maximizing regimes imply the pointwise inequality
$$
 p v\le \frac M b(1+4/y^2)+2M v^2.                                  \tag{12}
$$
For the smaller branch use $yx\le yx_-=1+x_-^2\le1+4/y^2$, and for the larger use $v\ge p/(2M)$. Thus large positive $pF'(p)$ forces large velocity second moment.

If $E_c>E_b$, choose a fixed intermediate energy between these values. Up to the first point where $F$ reaches that energy after $p_-$, its increase is bounded below by a positive constant, while the available momentum interval is at most $p_+-p_-=o(p_-)$. By absolute continuity, on a positive-measure set of these momenta $pF'(p)$ exceeds a bound tending to infinity. Equation (12) proves the asserted divergence using ground states on that set.

**At the boundary itself.** We give the tail estimate because (11) alone would leave the equality case undecided. Set $\xi=1/100$, $\lambda_0=m-\xi d_K$ and $p_0=\sqrt{M\lambda_0}$. We claim $F(p_0)>E_b$ for large cutoffs. Otherwise take its ground vector. The previous upper bound on $\bar S$ and the Jensen bound show
$$
 \langle H_{\rm rest}\rangle\le E_b-\frac{M\lambda_0}{2(M+b\bar S)}
       =O(d_K/m).
$$
By the fixed gap $k_{\min}$ its squared norm outside the vacuum is $O(d_K/m)$. On the event

```math
 I=\{m-3\xi d_K\le S\le m-3\xi d_K/2\}
```

we have $D_p\ge(\lambda_0-S)/2\ge \xi d_K/4$, so its probability in the ground vector is $O(1/d_K)$. By the triangle inequality the vacuum probability of $I$ would be $O(d_K/m+1/d_K)$.

In fact the vacuum probability is much larger. Tilt the vacuum measure by $e^{-t(S-m)}/Z_t$ with $t=4\xi d_K/V_2$. Jensen gives $Z_t\ge1$. Under this new probability the independent Gaussians have variances $k_i/[2(1+t k_i)]$. Thus the mean of $S$ shifts down by
$$
 \frac t2\sum_i\frac{k_i^2}{1+t k_i}=(2+o(1))\xi d_K
$$
because $t k_+\to0$. The variance stays at most $V_2/2$. Chebyshev shows the tilted probability of $I$ tends to one. Undoing the tilt gives vacuum probability at least $\tfrac12 e^{-3\xi t d_K}=\tfrac12 K^{-48\xi^2}$ for all large cutoffs, contradicting the preceding upper estimate. This proves the claim.

Let $p_c$ be the first crossing of $E_b$ between $p_-$ and $p_0$. By (11),
$$
 \frac{p_- [F(p_c)-F(p_-)]}{p_c-p_-}
 \ \ge\ \frac{2E_b}{1-\xi}+o(1) .
$$
Use $p_0^2-p_-^2=M(1-\xi)d_K$ and $p_-/p_0\to1$. The lower limit is strictly greater than $M/b$. Thus on a positive-measure set before that crossing, $pF'(p)$ exceeds $M/b$ by a fixed positive amount. Equation (12) forces a strictly positive lower bound on the velocity second moment there.

For both constructions choose a normalized clock packet supported on the indicated momentum set with a ground vector in each fiber. Measurable choices exist, for instance by applying the ground projection to the first nonvanishing vector of a countable dense list and normalizing. The projection is measurable as the strong limit of $\exp[-t(H_p-F(p))]$ in each fiber as $t\to\infty$, with $H_p$ the fiber generator. If other modes are uncoupled take their vacuum. This constructs states in the **hard** spectral subspace. No assertion about efficiently preparing those states is needed.

## 7. Gravitational accounting and limits

The estimates are for a static finite-mode Hamiltonian at each cutoff. The energy subtraction matters. Without subtracting the rest zero-point term, the active sector alone has energy at least $K/2$ before the added excitation. If a model couples the vacuum-subtracted *mean* excitation to a flat homogeneous expanding volume $\mathcal V$ by $\mathcal H_{\rm exp}^2=(8\pi G/3)(\rho_{\rm other}+E/\mathcal V)$, with fixed $G,\mathcal V>0$ and $\rho_{\rm other}\ge0$, the corresponding lower bounds on $E$ enter that equation directly. In that prescription the costs in the opening table imply expansion-rate lower bounds of order $\Lambda^4$ and $\Lambda$ respectively. A bound at the initial slice does not show that a static calculation remains valid under that expansion.

The coupling to mean energy, the vacuum subtraction, the fixed positive bare inertia and the persistence of the same derivative law to arbitrarily high frequency are separate assumptions. Compensating counterterms, a coupling that runs with the cutoff, a different kinetic continuation, or new short-distance dynamics change the question. This result supplies conditional energy costs and an obstruction for a specified family of clocks. It is not evidence for a physical ultraviolet cutoff or a derivation of gravity.

The [finite replay](cost.py) checks the reciprocal stationary identity, the branch bounds, radial inequalities, illustrative count and energy margins, and the tilt contradiction on one very large shell through scalar inequalities alone. The shell examples have a common frequency within each example. They are separate checks of the estimates. The nested-cutoff and asymptotic claims rely on the written arguments above.
