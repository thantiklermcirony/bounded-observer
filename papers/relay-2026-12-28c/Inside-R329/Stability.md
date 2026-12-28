# What survives imperfect ticks?

**R329 · Finite precision · Written mathematical proof for review**

[Exact statement and notation](Spectral.md) · [Calculation](stable.py) · [Numerical checks](stable.txt) · [Selected Lean steps](Stable.lean)

An exact minimum for the energy spread is difficult to establish in a real device. This result replaces it with an upper bound and allows the observed word to have errors. Everything below concerns the probability of a particular readout. A rarely occupied internal state could still move very differently.

## 1. From bad letters to imperfect Fourier moments

Let $w$ have length $L$ and least overlap period $p\ge 2$. Fix the launch $\rho$, the dimensionless generator $B=H\tau/\hbar$, and a single measurement with effects $M_a$. Tests at different times refer to fresh copies with no intermediate measurement. Write $z$ for a centered spectral sample of $B$ in $\rho$, $V$ for a simultaneous upper bound on $\mathbb E z^2$ and $e_i$ for upper bounds on the probability of failing to read $w_i$ at tick $i$. All bounds must apply to the same model and preparation. A measured variance lower bound will not suffice.

For each positive $`k<p`$, set

```math
 \delta_k=\min\left(1,\min_{0\le i<L-k:\ w_i\ne w_{i+k}}
              (\sqrt{e_i}+\sqrt{e_{i+k}})\right).
```

Every inner minimum has a witness by the definition of $p$. Purify the launch and apply the evolution on its system only. Split the overlap of the two purified states at $i$ and $i+k$ using $M_{w_i}$ and $I-M_{w_i}$. Cauchy–Schwarz bounds the two pieces respectively by $\sqrt{e_{i+k}}$ and $\sqrt{e_i}$. The shift of energy origin only changes a phase. Thus $|\mathbb E e^{ikz}|\le\delta_k$.

Use the centered nodes $\theta_j=(2j+1-p)\pi/p$ and put $v_p=\pi^2(1-p^{-2})/3$. Let $A_p(z)=P(1-\cos z)$ be the trigonometric polynomial from the [exact proof](Spectral.md). Write

```math
 A_p(z)=v_p+\sum_{k=1}^{p-1}a_k\cos(kz),\quad
 G=V-v_p+\sum_{k=1}^{p-1}|a_k|\delta_k,\quad K_p=\frac{\pi^2p}{4}.
```

The constant is the uniform node average. To compute the other coefficients take the discrete Fourier transforms $C_k=p^{-1}\sum_j\theta_j^2 e^{-ik\theta_j}$ and $S_k=p^{-1}\sum_j2\theta_j e^{-ik\theta_j}$. At these nodes $A_p$ matches both the value and the slope of $z^2$, including zero by symmetry. At mode $k$ only frequencies $k$ and $k-p$ survive in the two transforms. Eliminating the latter yields $a_k=2((p-k)C_k-i S_k)/p$. This is real by symmetry.

**Result.** Negative $G$ excludes a joint model satisfying these bounds. Otherwise, with distance to the finite set of nodes on the real line,

```math
 \mathbb E\,\operatorname{dist}(z,\{\theta_j\})^2\le K_p G.
```

The constant depends on the period. Hidden Hilbert space dimension and an upper limit on frequency do not enter it.

## 2. A global estimate for the interpolation error

Put $g(y)=4\arcsin^2\sqrt{y/2}$, $y_j=1-\cos\theta_j$, $\sigma=(-1)^{p-1}$ and $v=2u(1-u)t$ for $u,t\in[0,1]$. For $0\le y<2$,

```math
 g(y)=\sum_{r=1}^\infty\frac{2^{r+1}}{r^2{2r\choose r}}\,y^r
     =2\int_0^1\int_0^1\frac{y}{1-vy}\,du\,dt.
```

The first series follows from $y(2-y)g''+(1-y)g'=2$ with $g(0)=0$ and $g'(0)=2$. The second follows by expanding the integrand and using $\int_0^1 [u(1-u)]^{r-1}du=(r-1)!^2/(2r-1)!$.

The degree at most $p-1$ Hermite interpolation error for $y/(1-vy)$ at the multiset of nodes is exactly

```math
 \frac{v^{p-1}\prod_j(y-y_j)}
 {(1-vy)\prod_j(1-vy_j)}.
```

Subtract this expression from the function. The pole cancels at $y=1/v$, leaving a polynomial that agrees to each prescribed multiplicity. The formula at $v=0$ follows by continuity. All nodes are below 2, so their values and required derivatives can be integrated term by term. At $y=1-\cos z$, the Chebyshev polynomial identity gives $\prod_j(y-y_j)=2^{1-p}(1-\sigma\cos(pz))$ by roots with multiplicities and leading coefficient. Since $(1-vy)^{-1}\ge1$,

```math
 g(y)-A_p(z)\ge d_p(1-\sigma\cos(pz)),\qquad
 d_p=2^{2-p}\int_0^1\int_0^1\frac{v^{p-1}}{\prod_j(1-vy_j)}\,du\,dt.
```

Continuity extends this estimate to $y=2$. To bound its size, put $h=\sqrt{1-2v}$ and $b_\pm=(1\pm h)/2$. Each factor $1-vy_j$ equals $|b_++b_-e^{i\theta_j}|^2$. Since the phases solve $x^p=\sigma$, their product of factors is $(b_+^p+b_-^p)^2$. For uniform independent $u,t$, the variable $s=|2u-1|$ is uniform, and $h^2=1-(1-s^2)t$. Integrating the conditional density $2h/(1-s^2)$ over $0\le s\le h$ gives $`2h\mathrm{artanh}\,h`$. Substitution $h=\tanh x$ now gives

```math
 d_p=4\int_0^\infty x\tanh x\,\operatorname{sech}^2(px)\,dx
 \ \ge\ \frac4{p^3}\int_0^\infty z\tanh z\,\operatorname{sech}^2 z\,dz
 =\frac2{p^3}.
```

Here $z=px$ in the middle integral, $\tanh(z/p)\ge\tanh(z)/p$ by concavity and the last integral is $1/2$ by parts.

For $|z|\le\pi$, let $d$ be the distance to the nearest node. Then $d\le\pi/p$ and $1-\sigma\cos(pz)=1-\cos(pd)\ge 2p^2d^2/\pi^2$ by the chord inequality for sine. Thus $d^2\le K_p(z^2-A_p(z))$.

The tails matter because shifting an energy by a full turn changes the motion between ticks. For $|z|=\pi+u$ with $u\ge0$, put $r=\pi/p$. The actual distance is $u+r$.

* For $u\le2r$ the distance after folding into the principal interval is $|u-r|$. The increase of squared distance is $4ur\le4\pi u=z^2-g(1-\cos z)$. The principal estimate and $K_p\ge1$ suffice.
* For $u\ge2r$, $(u+r)^2\le9u^2/4\le K_p(z^2-g(1-\cos z))$, since $g\le\pi^2$ and $K_p\ge9/4$.

This proves the pointwise bound on the whole real line. Taking expectations and using the Fourier moment bounds gives the result in Section 1.

## 3. A probability interval for an unseen time

At a real time $s$ in ticks and for any letter $a$ put

```math
 c_j=\frac1p\sum_{\ell=0}^{p-1}e^{-i(s-j)\theta_\ell},\quad
 J_a=\{0\le j<p:w_j=a\},\quad
 P_*=\sum_{j\in J_a}|c_j|^2.
```

Define the allowance

```math
 E=\left(\sum_{j=0}^{p-1}|c_j||s-j|\right)\sqrt{K_p G}
   +\sum_{j=0}^{p-1}|c_j|\sqrt{e_j}
   +\sqrt{2\sum_{j<k:\ j,k\in J_a}|c_j c_k|\delta_{k-j}} .
```

Then the actual probability $P_a(s)$ satisfies

```math
 \max(0,\sqrt{P_*}-E)^2\ \le\ P_a(s)\
 \le\ \min(1,\sqrt{P_*}+E)^2 .
```

Indeed $1-\sum_j c_j e^{i(s-j)z}$ vanishes at each centered node by Fourier inversion, and has Lipschitz constant at most $\sum_j|c_j||s-j|$. Squaring and averaging bounds the norm error in replacing the purified state at $s$ by this linear combination of the first $p$ purified states evolving with the centered generator. Applying the contraction $\sqrt{M_a}$ cannot increase that error. Replace its action on each integer state by identity or zero according to its target letter. This costs at most the second term since $(1-\sqrt{x})^2\le 1-x$ on $[0,1]$. The difference between the squared norm of the resulting sum and $`P_*`$ is bounded by the sum of the absolute off-diagonal contributions using $\delta_{k-j}$. Taking square roots costs at most the third term. The triangle inequality for norms gives the displayed interval.

## 4. Where the guarantee becomes empty

For 001 at one half of a tick, with $V=v_3+0.001$ and equal per-tick error allowances, the general bound gives the following numbers rounded to six decimal places.

| Each error at most | Lower probability of on | Upper probability of on |
|---:|---:|---:|
| 0 | 0.054269 | 0.188103 |
| 0.000001 | 0.000573 | 0.413092 |
| 0.00001 | 0 | 0.749158 |
| 0.0001 | 0 | 1 |

An empty guarantee here says the bound cannot decide. The [half-tick calculation](Half.md) recovers a useful interval for this particular example. No device failure has been inferred. The numbers describe assumed population bounds. They are not confidence intervals from an experiment. Estimating bounds simultaneously from finite trials requires a separate sampling analysis.

The [script](stable.py) specializes to strings of length equal to their least period. It checks the polynomial inequalities on 39 grids of 8,001 points and runs 5,600 probability comparisons. Only 2,502 of those intervals were narrower than 0.9. The tests sum incorrect channels directly to avoid cancellation when success is very close to one. A trial string 01101 was removed from that restricted test because its least period is three. The written result covers longer strings using witnesses from the entire word.

[Stable.lean](Stable.lean) checks eight supporting implications here and five for the later half-tick results including the wrap estimates, scalar combinations, expectation step and conversion of a norm allowance to a probability interval. The analytic interpolation, integral estimate and quantum state arguments are written proofs. The program has no physical evidence here that selects the energy variance of a real system.
