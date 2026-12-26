# What it costs to see a weakly coupled wave

**Daniel John Murray · The Bounded Observer · R218 · Analytical draft for review**

[Guide](README.md) · [Response between the fronts](Front.md)

Even perfect identification from exact response data can become arbitrarily unreliable at finite resolution. In the two-field model the source acts on the visible field and every sensor reads that same field. A change to the hidden propagation law must make a round trip through the coupling. Here we bound the information in the whole experiment, including feedback. We then give examples attaining the powers of coupling and duration.

## 1 · Two alternatives, one instrument

In three spatial dimensions write

$$
 L_j=(\partial_t+\alpha_j\cdot\nabla)^2-G_j:D^2+\mu_j,\qquad
 L_u u-gv=J,\qquad L_{v,h}v-gu=0.
$$

The fields and their first time derivatives vanish at time zero. Each $G_j$ is symmetric positive definite. The equally likely alternatives $h=+,-$ differ only in the hidden drift and spatial form. The lab clock, field normalization, source port and measurement units stay fixed. Assume

```math
 M=\begin{pmatrix}\mu_u&-g\\-g&\mu_v\end{pmatrix}>0,
 \qquad \lambda=\lambda_{\min}(M).
```

For each alternative assume some velocity $b$ lies inside both propagation ellipsoids of that alternative. The two choices of $b$ may differ. This assumption gives a simple energy estimate. We also give a bound without it below.

The controller can choose the source as it learns. On every possible history up to the common deadline $T$, require

```math
 \int_0^T\|J(t,\cdot)\|_{L^2_x}\,dt\le P .
```

This limits total applied forcing in specified units. There is no bound on source diameter or bandwidth. The sensor can use all space. Random seeds are independent of $h$. Controls are causal functions of the earlier transcript and those seeds. All feedback passes through the stated sensors. In particular no separate reading of the effort required to drive the source is available.

**Common-history comparison.** Freeze one realized sequence of instructions, random seeds and sensor answers. Recompute the two fields with the *same* resulting source $J$ for both alternatives. Write these fields as $u_+,u_-$. Every query sees only events already reached when it is made. Consequently its two conditional means at this common earlier history can be compared using the corresponding restrictions of these two fields. Later choices of $J$ cannot change those restrictions. We do not compare two independently simulated feedback loops which have already received different noise.

## 2 · A uniform bound for the visible field

Write $\mathcal D=[0,T]\times\mathbb R^3$. On every history,

```math
 \boxed{\ \|u_+-u_-\|_{L^2(\mathcal D)}
 \le D_T=2P\min\left\{
 \frac{g^2 T^{11/2}}{120\sqrt{11}},
 \frac{g^2 T^{5/2}}{2\sqrt{5\mu_u\mu_v\lambda}},
 \frac{\sqrt T}{\sqrt\lambda}\right\}.\ } \tag{1}
```

In particular these constants contain no separation or eccentricity of the hidden ellipsoids.

**Proof.** In coordinates $y=x-bt$ put $H_j=G_j-(b-\alpha_j)(b-\alpha_j)^T>0$ and write $\psi=(u,v)$ in that chart. With a dot denoting time derivative at fixed $y$, the energy is

```math
 E=\tfrac12\int\bigg(|\dot\psi|^2+
 \sum_j|\nabla\psi_j|_{H_j}^2+\psi^TM\psi\bigg)\,dy .
```

Multiplication by $\dot\psi$ and integration gives $`E'=\int\dot u\,J(t,y+bt)\,dy`$. The mixed first derivatives integrate to zero by spatial translation invariance. Thus $\sqrt{2E(t)}\le P$, by integrating first with a positive regularizer under the square root. The $L^2$ norms of spatial slices are unaffected by translation. Integrating $\dot u$ or using the mass term gives

```math
 \|u_h(t)\|_2\le P\min(t,\lambda^{-1/2}) .
```

The retarded single-field propagator $S_j(t)$ for an impulse of forcing has Fourier multiplier

```math
 e^{-it\alpha_j\cdot k}\,
 \frac{\sin(t\sqrt{\mu_j+k^T G_j k})}{\sqrt{\mu_j+k^T G_j k}} .
```

Its $L^2_x$ operator norm is at most $\min(t,\mu_j^{-1/2})$ for $t\ge0$. Denote causal time convolution by $`*`$. The equations give the exact identity

```math
 u_h-u^0=g^2 S_u*S_{v,h}*u_h,\qquad u^0=S_u*J .
```

Both alternatives have the same $u^0$ on the frozen history. Bounding the three factors by $t,t,Pt$ yields $Pg^2t^5/120$ for the norm of each correction, since the threefold convolution of $t$ on the positive half-line is $t^5/5!$. Using the constant bounds instead gives $Pg^2t^2/(2\sqrt{\mu_u\mu_v\lambda})$. Add the two corrections, or use the direct bound on the two fields, and integrate their squared bounds in time. This proves (1). Smooth inputs suffice first, with extension by the energy estimate and approximation in the source norm.

**If the velocity interiors fail to meet**, keep the single-field multiplier bounds. Iterating the convolution identity gives a series whose term after $n$ visits to the hidden field has norm at most $P|g|^{2n}t^{4n+1}/(4n+1)!$. This converges on every finite interval and solves the integral equation uniquely, since the same iteration on the difference of two bounded solutions has a remainder tending to zero. Cancelling $n=0$ and using $(4n+1)!\ge 5!(4n-4)!$ for $n\ge1$ gives the first bound in (1) multiplied by $\cosh(\sqrt{|g|}T)$. This still proves uniform loss at fixed $T$.

## 3 · Feedback and noisy readings

Use the conditional Gaussian assumption from R217. Each answer is a finite vector with a positive definite covariance common to both alternatives at the same earlier history. Whiten by that covariance. Let $2d_j$ be the distance between the whitened means. For query regions $D_j\subseteq\mathcal D$ and sensitivity factors $a_j$ require, on every history,

$$
 4d_j^2\le a_j^2\int_{D_j}|u_+-u_-|^2,\qquad
 \sum_j a_j^2\mathbf1_{D_j}\le G\quad\text{almost everywhere}.
$$

The bound applies to the whole vector returned by one query. It charges repeated readings of the same region. Source and query choices, noise covariance, sensitivity and stopping decisions may all depend on previous answers. By causality the common-history comparison uses one pair of fields throughout each path. Therefore $\sum_j d_j^2\le B=G D_T^2/4$. For the standard normal distribution function $\Phi_{\rm N}$,

```math
 \boxed{\ P_{\rm success}\le\Phi_{\rm N}(\sqrt G\,D_T/2).\ } \tag{2}
```

To see why, a single normal variable with mean $\pm B$ and variance $B$ can simulate the entire transcript. Suppose the unused variable $Z$ conditionally has mean $\pm R$ and variance $R$. For a request costing $p=d_j^2>0$ take a fresh independent standard normal $\xi$ and form

```math
 Z_1=(p/R)Z+\sqrt{p(1-p/R)}\,\xi,\qquad Z_2=Z-Z_1 .
```

They are conditionally independent normals of means $\pm p,\pm(R-p)$ and variances $p,R-p$. After whitening and centering at the midpoint, the informative coordinate is simulated by $Z_1/\sqrt p$ along the mean difference. The orthogonal coordinates use independent standard normals. Undo the transformations and retain $Z_2$. A zero-cost answer can be simulated without using $Z$. This recursion also reproduces all finite prefixes of a countable record. The optimal decision from the starting variable thresholds at zero, giving (2), with success one half for $B=0$.

At fixed duration, forcing and gain, the excess over chance is at most of order $g^2$. For any fixed target success above one half, fixed positive masses and nonzero $P,G$, the second term of (1) requires duration at least of order $|g|^{-4/5}$ as $g\to0$. At fixed duration and forcing one instead needs $G$ at least of order $|g|^{-4}$. These are necessary costs for distinguishing two specified alternatives. Reconstructing an unknown continuum of parameters can cost more.

## 4 · How close can an experiment come?

For a preassigned source the optimal ideal sensor projects the entire visible field onto the normalized difference of the two templates, multiplies by $\sqrt G$ and adds a standard normal. Its success is exactly $`\Phi_{\rm N}(\sqrt G\,\|u_+-u_-\|_2/2)`$ by thresholding at the midpoint. We give two examples of the available separation. Neither requires adaptive control.

**Short duration.** Take zero drifts, visible speed one, hidden speed two or one, both masses $\mu_j=2$ and $0<|g|\le1$. In dimensionless coordinates $(s,z)$ choose nonnegative smooth compact bumps $j,w$ centred respectively near $(1/8,0)$ and $(7/8,(9/8,0,0))$. Make them small enough that every receiver-minus-source difference has time in $[1/2,1]$ and distance divided by time in $[5/4,7/4]$, with both supports inside $`0<s<1`$. Normalize $`\int\|j(s)\|_2\,ds=1`$ and $`\|w\|_{L^2_{s,z}}=1`$. For $`0<T\le1`$ take

$$
 J(t,x)=P T^{-5/2} j(t/T,x/T),\qquad
 w_T(t,x)=T^{-2}w(t/T,x/T).
$$

These spend exactly $P$ in source norm and have unit receiver norm. The equal-speed alternative vanishes on the receiver by finite propagation. For speed two [the response between fronts](Front.md) is bounded below by $c g^2 T^2$ on every event difference here, with $c>0$ fixed by the supports. The two spacetime integrations contribute $T^8$. Thus

```math
 \|u_+-u_-\|_2\ge|\langle w_T,u_+-u_-\rangle|
 \ge c' P g^2 T^{11/2}
```

with $c'>0$ independent of $T,g$. The small-time power in (1) is sharp in this class. A fixed bandwidth constraint would exclude arbitrarily compressed pulses.

**Long duration.** A resonance can attain the second power in (1). Use zero drifts, $\mu_u=4,\mu_v=1$, visible speed one and hidden speed two or $\sqrt2$. At $|k|=1$ the matrices of squared frequencies are

```math
 A_+=\begin{pmatrix}5&-g\\-g&5\end{pmatrix},\qquad
 A_-=\begin{pmatrix}5&-g\\-g&3\end{pmatrix}.
```

Put $f_t(x)=\sin(t\sqrt x)/\sqrt x$, $\omega=\sqrt5$. The visible impulse multipliers $K_\pm$ at this frequency are the first diagonal entries of $f_t(A_\pm)$. Diagonalization gives

```math
 \begin{aligned}
 K_+&=\tfrac12[f_t(5+g)+f_t(5-g)],\\
 K_-&=\tfrac{1+1/d}{2} f_t(4+d)
       +\tfrac{1-1/d}{2} f_t(4-d),\qquad d=\sqrt{1+g^2}.
 \end{aligned}
```

As $g\to0$, uniformly for $t\ge0$,

```math
 K_+-K_-=
 -\frac{g^2t^2}{8\omega^3}\sin(\omega t)
 +O\!\left(g^2(1+t)+g^4(1+t)^4\right).
```

Indeed the first expression is $f_t(5)+g^2 f_t''(5)/2$ up to a fourth-derivative remainder. Differentiating the sine twice gives the displayed leading term. Derivatives of order $m\le4$ on a fixed compact positive interval are bounded by $C_m(1+t)^m$. The second expression differs from $f_t(5)$ by $O(g^2(1+t))$ since $d-1=O(g^2)$.

For $T\to\infty$ and $|g|T\to0$ both error terms have time norm $o(g^2T^{5/2})$. Integration by parts gives $`\int_0^T t^4\sin^2(\omega t)\,dt=T^5/10+O(T^4)`$. Hence

```math
 \|K_+-K_-\|_{L^2(0,T)}
 =\left(\frac1{8\omega^3\sqrt{10}}+o(1)\right)g^2 T^{5/2}.
```

There is no need for an infinite plane wave or a delta source. At each finite $g,T$ take a real spatial packet of unit $L^2$ norm with smooth Fourier profile supported in small balls about $\pm(1,0,0)$, and apply it with a nonnegative time pulse of integral $P$ just after zero. By continuity of the impulse multipliers on compact frequency and time sets, Plancherel and the vanishing of the retarded multipliers at time zero, the resulting separation tends to $`P\|K_+-K_-\|_{L^2(0,T)}`$ as the balls and pulse narrow. Choose the approximation error to be $o(Pg^2T^{5/2})$ along the sequence. Spatial truncation and renormalization also work at each fixed pair by continuity in the source norm.

Thus $T=C|g|^{-4/5}$ gives a nonzero limiting separation proportional to $P C^{5/2}$. Choosing $C$ large enough reaches any fixed success below one for positive $G,P$ and small enough nonzero $|g|$. The time exponent is attainable for this particular resonant comparison with unrestricted spatial access. The required spatial extent can grow without bound. Other cone pairs, a fixed room, additional hardware constraints or a requirement to estimate several parameters simultaneously need separate analysis.

## 5 · Scope

At zero coupling the visible input and output are exactly independent of the hidden law. At nonzero coupling ideal data can encode it while any bounded-duration experiment of the stated strength still performs close to chance. These claims coexist. The calculation concerns linear waves, zero initial fields and a prescribed observation channel. Direct access to the hidden field, arbitrary derivative measurements, a preloaded hidden excitation or an extra feedback path changes the question. No claim is made about the actual value of a coupling in nature.
