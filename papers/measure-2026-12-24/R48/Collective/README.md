# Two collective readings distinguish the balanced clocks

**R48 · Uniform bounds for a family of quantum states**  
[Pair calculation](../Pairs.md) · [Material law](../Current.md) · [Simulation](check.py) · [Results](results.txt)

The clocks have the same classical motion at balanced composition. A single quantum factor also approaches that motion as the number $N$ grows. Yet the **fluctuations of the sum** of the readings distinguish every member of this one-parameter family. The effect survives large $N$ if the entire ensemble is accessible.

Here is one example at a finite stopping point. Start with 64 factors and stop when the density reaches a quarter of its initial value. Choose the two measurement axes in section 1 once, independently of the unknown $\lambda$.

| Material parameter $\lambda$ | Mean alignment $\mu$ | Normalized second moment $V$ | Entanglement test $2\mu-1-V$ |
|---:|---:|---:|---:|
| 0 | 0.999870 | 0.900773 | 0.098967 |
| 1/2 | 0.999967 | 0.949578 | 0.050357 |
| 1 | 1 | 1 | 0 |

The values are calculated. A positive last column rules out mixtures of product states for the specified spin measurements. Within this family $V$ alone determines $\lambda$. Neither statement identifies the underlying cause of the interaction.

## 1. State, apparatus and theorem

Adopt the expanding branch, spectral substitution and balanced initial product of the [pair calculation](../Pairs.md). Take $N\ge2$, $x=k/N$, $k$ the number of ones, $0\le\lambda\le1$, and stop at $0\le z_f<1$. The endpoint zero denotes a limit. The dimensionless expansion rate $h=H/H_0$ and the phase on each string of weight $k$ are

```math
 h^2=1+2z+2xz^2+\lambda (x-1/2)^2z^4/(1+z)^2,\qquad
 F(k)=4N\int_{z_f}^1\frac{h(z,k/N)-h(z,0)}{z^2}\,dz .
```

The string amplitude is $2^{-N/2}e^{-iF(k)}$. Write $\delta_k=F(k+1)-F(k)$ and $\theta=4\log[2/(1+z_f)]$. Use

```math
 X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 Y=\begin{pmatrix}0&i\\-i&0\end{pmatrix},\quad Z=\mathrm{diag}(-1,1),\qquad
 X_\theta=X\cos\theta+Y\sin\theta,\quad Y_\theta=Y\cos\theta-X\sin\theta .
```

Define $P=(Y_\theta+2Z)/\sqrt5$ and $S_A=\sum_{j=1}^N A_j$. Here $P$ is a signed spin observable. On one preparation measure $S_{X_\theta}/N$ and on a fresh preparation measure $S_P$, square the observed sum and divide by $N$. Denote the two expectations by
$$
 \mu=\langle S_{X_\theta}\rangle/N,\qquad V=\langle S_P^2\rangle/N .
$$
Here $V$ is a raw second moment, unrelated to the physical volume. These observables can be measured collectively on the symmetric sector. Alternatively measure each factor along the chosen common axis and sum the signs. Either procedure needs the complete count. The axes are incompatible on a single preparation.

Put

```math
 t=1-\lambda,\qquad
 B=4\int_{z_f}^1\frac{z^2\,dz}{(1+2z)^{3/2}},\qquad q=tB .
```

For every such $N$ and endpoint, the following bounds hold.
$$
 \boxed{\displaystyle
 \mu^2-V\ \ge\ 2\mu-1-V\ \ge\ 0.03q,\qquad
 \frac{\partial V}{\partial\lambda}\ge\frac{(N-1)B}{8N}\ge\frac B{16}.}
$$
At $\lambda=1$ the state remains a product and $\mu=V=1$. For any $\lambda<1$ there is a positive gap. At $z_f=0,\lambda=0$ the guaranteed gap exceeds $0.0107$. For two possible values in this family,

```math
 |\lambda_1-\lambda_2|\le16\,|V_1-V_2|/B .
```

The inverse is stable uniformly in $N$ at fixed endpoint. As $z_f\to1$, $B$ tends to zero because the observation interval vanishes.

## 2. From the pair formula to a collective test

For any product state the orthogonality of $P$ and $X_\theta$ gives $1-\langle P_i\rangle^2\ge\langle X_{\theta,i}\rangle^2$. Sum the variances, divide by $N$ and use Cauchy–Schwarz to obtain $V\ge\mu^2$. Linearity of $V$ and convexity of the square extend this to every mixture of product states. This is a version of the [spin squeezing criterion of Sørensen and colleagues](https://arxiv.org/abs/quant-ph/0006111). The conclusion needs the stated spin structure. It does not establish entanglement between separately accessible spatial laboratories.

For the actual model state let $J\sim\mathrm{Bin}(N-2,1/2)$, $a=\delta_J-\theta$ and $b=\delta_{J+1}-\theta$. In the rotated frame the [two-factor identities](../Pairs.md) give
$$
 T_{yy}=\mathbb E\sin^2((a+b)/2),\qquad T_{yz}=T_{zy}=\mathbb E(\sin b-\sin a)/2,
 \quad T_{zz}=0,\quad T_{xx}=1-T_{yy}.
$$
The pair witness is $W=1-2T_{yy}/5-8T_{yz}/5$. Expanding the square of the signed sum and using exchange symmetry gives
$$
 V=1+\frac{N-1}{5}(T_{yy}+4T_{yz})=1-\frac{N-1}{2}(W-1).
$$
This identity uses the model. The test $V\ge\mu^2$ for separable states needs no such identity and admits arbitrary product mixtures, including nonsymmetric ones.

### Phase estimates

Each $\delta_k$ averages $`\Phi(x)=4\int_{z_f}^1 h_x(z,x)\,dz/z^2`$ over $[k/N,(k+1)/N]$. At $x=1/2$, $\Phi=\theta$ for all $\lambda$. The exact curvature gives

```math
 g=-\Phi'(x)=4t\int_{z_f}^1 z^2/h^3\,dz .
```

On $0\le z,x\le1$, $\sqrt{1+2z}\le h\le 1+5z/4$. For the upper bound use the affine root at $\lambda=1$ and $z/(1+z)\le1/2$. The ratio $\sqrt{1+2z}/(1+5z/4)$ is decreasing and its cube at one is $(4\sqrt3/9)^3>9/20$. Thus

```math
 \frac9{20}q\le g\le q,\qquad 0<B\le8/3-4/\sqrt3<0.36.
```

The integral follows by setting $r=\sqrt{1+2z}$, with primitive $r^3/3-2r-1/r$ in $r$. In particular $|a|,|b|\le q/2$, $9q/(20N)\le a-b\le q/N$, and $\cos v\ge0.98$ throughout the residual phase range.

Let $D$ be a fair bit and $U$ uniform on $[0,1]$, independent of each other and of $J$. The random coordinate $(J+D+U)/N$ has mean $1/2$ and variance $1/(4N)-1/(6N^2)$. Jensen's inequality for the cell average therefore gives
$$
 T_{yy}\le\mathbb E[(a^2+b^2)/2]\le q^2/(4N),\qquad
 T_{yz}\le-\frac{0.98\cdot9q}{40N}.
$$
Also $\mu=\mathbb E\cos(\delta_{J+D}-\theta)\ge1-q^2/(8N)$. Substitution yields
$$
 W-1\ge\left(\tfrac45\cdot0.98\cdot\tfrac9{20}-\tfrac q{10}\right)\frac qN
 \ge\frac{0.3q}{N}.
$$
Hence $2\mu-1-V\ge[0.15q(N-1)-q^2/4]/N\ge0.03q$ for $N\ge2$. The first part of the theorem follows.

## 3. Why two distinct material parameters cannot give the same $V$

A lower bound on the gap at each $\lambda$ alone would leave possible coincidences. We need a slope of fixed sign. Differentiate in $t$ at fixed endpoint, writing a dot for this derivative. With $D_0=(x-1/2)^2 z^4/(1+z)^2$,
$$
 \dot g=4\int_{z_f}^1\frac{z^2}{h^3}\left(1+\frac{3tD_0}{2h^2}\right)dz,\qquad
 \frac9{20}B\le\dot g\le\frac{33}{32}B .
$$
Indeed $D_0/h^2\le z^4/[4(1+z)^2(1+2z)]\le1/48$. The last rational function increases over the interval. Smooth bounded integrands justify differentiation even at $z_f=0$ by continuous extension. Endpoint derivatives in $t$ are one-sided.

Since $\dot\Phi(1/2)=0$, $|\dot b|\le33B/64$ and $\dot a-\dot b\ge9B/(20N)$. Subtract the derivatives of the two sines, and use $|\cos a-\cos b|\le0.18|a-b|$. Then
$$
 \frac{d}{dt}(\sin a-\sin b)\ge
 \left(0.98\cdot\tfrac9{20}-0.18\cdot0.36\cdot\tfrac{33}{64}\right)\frac BN.
$$
The same cell variance applied to $\dot\Phi$ gives $\mathbb E[(\dot a^2+\dot b^2)/2]\le(33B/32)^2/(4N)$. Set $c=(a+b)/2$. Using $|\sin(2c)|\le2|c|$ and Cauchy–Schwarz,

```math
 |\dot T_{yy}|\le2\sqrt{\mathbb E c^2\,\mathbb E\dot c^2}
 \le0.36\cdot\tfrac{33}{64}\frac BN .
```

Combining in $W$ gives $N\dot W\ge0.25182 B>B/4$. Since $\partial_\lambda V=(N-1)\dot W/2$, integration proves the inverse bound. Other spectra can reproduce these moments. The inverse applies only at known $N,z_f$ within the specified family.

## 4. How many preparations are required?

One sample of $S_P^2/N$ can be as large as $N$. Two different questions require different controls on that tail.

### Estimating $\lambda$ within the model

The fourth moment has a uniform bound,
$$
 \mathbb E[(S_P^2/N)^2]\le 32/3 .
$$
To see this, remove the phase $\theta$ per excitation by working in the rotated basis. Write $a_k=\delta_k-\theta$, $m=2k-N$. A vector whose amplitude on each string is its prepared amplitude times a function $f(k)$ has squared norm $\mathbb E|f(k)|^2$ under $k\sim\mathrm{Bin}(N,1/2)$. Acting by $S_P$ replaces $f$ by
$$
 (\mathcal D f)(k)=
 \frac{2m f(k)+i(N-k)e^{-ia_k}f(k+1)-ik e^{ia_{k-1}} f(k-1)}{\sqrt5}.
$$
Terms with zero coefficient are omitted at the endpoints. Let $G=\mathcal D 1$. With phases set to zero its magnitude would be $|m|$. On either cell touching $k/N$ the mean distance from $1/2$ is at most $|k/N-1/2|+1/(2N)$. Thus each relevant phase after subtracting $\theta$ has magnitude at most $q(|m|+1)/(2N)$. Using $|e^{ia}-1|\le |a|$ gives
$$
 |G(k)|\le1.1|m|+0.1,\qquad
 |G(k+1)-G(k)|\le(6+0.36)/\sqrt5.
$$
The second estimate counts four units from $2m$, two from changing the integer coefficients and at most $(N-1)q/N$ from changing adjacent phases. In $\mathcal D G-G^2$ only these differences survive, so
$$
 |\mathcal D^2 1|\le 1.32m^2+0.12+6.36N/5
 \le\tfrac43(m^2+N).
$$
Squaring and using $\mathbb E m^2=N$, $\mathbb E m^4=3N^2-2N$ proves the claim.

For $M$ independent preparations, project the empirical mean of $S_P^2/N$ to the range of the model and invert the monotone curve. Projection cannot increase the error. The rms error in $\lambda$ is at most
$$
 \frac{16}{B}\sqrt{\frac{32}{3M}}.
$$
This is deliberately conservative. It is uniform in $N$. It assumes the model and an accurately calibrated endpoint, preparation and measurement.

### Testing against arbitrary separable states

The preceding fourth moment was proved only for the proposed states. Using it for an arbitrary separable null could give a false confidence claim. Instead cap each observed $Q=S_P^2/N$ at $L>9$ and write $Q_L=\min(Q,L)$. For every separable state,
$$
 \mathbb E Q_L\ge 2\mu-1-r_L,\qquad
 r_L=4\left(1+\frac3{\sqrt L-3}\right)e^{-(\sqrt L-3)^2/2}.
$$

**Proof.** First consider a product component. Write the measured $S_P/\sqrt N=m_0+U_0$ with mean $m_0$. The centered sum has variance at most one. If $|m_0|\ge3$, Chebyshev gives probability at least $5/9$ of $|U_0|\le3/2$. Then $\mathbb E Q_L\ge(5/9)(3/2)^2>1$. Otherwise the independent signed outcomes give $\Pr(|U_0|\ge s)\le2e^{-s^2/2}$. For completeness the log moment generating function of each centered summand has value and slope zero at zero. Its second derivative is a variance under exponential tilting, at most $1/N$ because the interval length is $2/\sqrt N$. Sum, integrate twice and apply the exponential Markov bound to each sign. Consequently the expectation removed by clipping is at most

```math
 \int_{\sqrt L}^\infty4v e^{-(v-3)^2/2}\,dv\le r_L.
```

For the last inequality bound the Gaussian tail above $a=\sqrt L-3$ by $e^{-a^2/2}/a$. Use $V\ge2\mu-1$ for the product component and average the resulting linear bound over mixtures.

Take independent pairs of identically prepared ensembles, one per axis. On each pair form
$$
 U_{\rm test}=Q_L+2(1-S_{X_\theta}/N)\in[0,L+4].
$$
Every separable null has mean at least $1-r_L$. For the proposed state the mean is at most $1-0.03q$ because clipping only lowers $Q$. Choose a target $q\ge q_{\min}>0$ in advance and $L$ with $g=0.03q_{\min}-r_L>0$. Reject separability when the sample mean falls below $1-(0.03q_{\min}+r_L)/2$. With $M$ independent pairs, each of the two error probabilities is at most
$$
 \exp\left[-\frac{Mg^2}{8(L+4)}\right].
$$
Indeed for a sample in $[0,A]$ of mean $m_1$, convexity bounds its exponential moment at $s$ by $\exp[m_1(e^{sA}-1)/A]$. Apply the upper or lower tail at threshold $b$ using the respective worst allowed mean, optimize in $s$, and use $b\log(b/m_1)-b+m_1\ge(b-m_1)^2/[2\max(b,m_1)]$. This follows by integrating the second derivative $1/b$ from $m_1$ to $b$. Both boundary means here are at most one.

For $\lambda=0$ at the limiting endpoint, $L=64$ gives $r_L<0.000024$ and **14.3 million pairs** suffice for this conservative 5% bound per error. That is two preparations per pair. The bound is not an estimate of the optimal budget. Its point is that the number of repetitions need not grow with $N$ at fixed contrast. Each repetition still requires all $N$ outcomes or the corresponding collective observable.

## 5. Replay and physical limits

The [program](check.py) uses Python and NumPy. It compares the cell calculation with a separate evaluation of the action relative to the zero population, followed by tridiagonal spin operators on the $N+1$ symmetric amplitudes. The [transcript](results.txt) covers 672 choices through $N=1024$ with moment discrepancies below $10^{-9}$. It also diagonalizes the signed sums at $N=64$ and simulates 100,000 fresh preparations per axis. At $z_f=1/4,\lambda=1/2$ this seeded example recovers about $0.515$. Quadrature and the simulated reconstruction illustrate the analytic proof. No observations of a physical instrument are used.

With independent isotropic depolarization shrinking each local Bloch vector by $v$, the second moment becomes $1+v^2(V-1)$ and the alignment becomes $v\mu$. The quadratic test still detects entanglement if $v^2(1+0.03q)>1$. Unknown noise changes the calibration of the inverse. An angle error can be more serious. Even at $\lambda=1$, a rotation error $\epsilon$ in the common axes changes the raw $V$ to $1+(N-1)\sin^2\epsilon/5$. Larger ensembles can demand tighter alignment.

These results require a common phase reference, calibrated spin operations and access to sufficient outcomes by the deadline. The time and material cost of collecting them is outside this calculation. A mathematical tensor factor does not establish a separate detector. Entanglement in the specified tensor representation and identification of an effective spectral parameter leave the microscopic origin of the spectrum open.
