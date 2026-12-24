[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R121/Latch/Proof.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Uniform error through an arbitrarily late read

[Model](README.md) · [Exact rational audit](../../../../papers/records-2026-12-25/Inside-R121/Latch/bounds.txt) · [Numerical cross-check](../../../../papers/records-2026-12-25/Inside-R121/Latch/check.txt)

Use the symbols and hypotheses of the model. All norms below are vector norms unless identified as operator norms. For normalized pure states a norm error $\epsilon$ changes any single event probability by at most $\epsilon$, by the trace distance formula. If a comparison event has zero amplitude, its actual probability is at most $\epsilon^2$.

## 1. Approach to the gates

Put $U=72$, $m_0=2(1+k/2)=2002$, $`E_*=4.25\lambda^2`$ and

```math
 B_u(E)=\sqrt{E+D^2+2D m_0},\qquad
 s=C\int_0^u\frac{D}{B_v(E_*)}\,dv ,
```

where $D$ inside integrals is evaluated at the integration variable. In the comparison, evolve the scalar by $`\varphi(E)=C\int_0^u B_v(E)\,dv`$ and translate both pointer envelopes by $s$ without translating their carrier phases. For $0\le u\le U$, $s\le1.3U=93.6$. Both supports are wholly negative, even after taking the derivatives below.

Let $G$ be the product of the translated pointer packets, $\Delta=M-m_0$, $J=\sum_i(P_i-k)$. On this support $\Delta=J+\sum_i(P_i-k)^2/(2k)$. For $1\le j\le4$ the one-lane derivative norms $p_j$ satisfy
$$
 p_j^2=\sum_{\ell=0}^6\frac{\binom6\ell^2}{\binom{12}6}
       ((\ell-3)\pi/10)^{2j}.
$$
Expand the sine power in orthogonal exponentials over the support. Endpoint vanishing prevents boundary terms. In particular,

```math
 \|JG\|\le2p_1<0.57,\quad
 \|(\Delta-J)G\|\le2p_2/4000<2(0.137)/4000,
```

```math
 \|\Delta^2G\|\le2(p_2+2p_3/4000+p_4/4000^2)+2(p_1+p_2/4000)^2<0.44.
```

Write $B=B_u(A)$. On a product with scalar factor $\eta$,

```math
 X-B=2D\int_0^\infty e^{-tX}\Delta e^{-tB}\,dt,\qquad
 \|(X-B)(\eta\otimes G)\|\le\|\eta\|\|\Delta G\|.
```

Here $B$ acts only on the scalar. Both roots exceed $D$ and the same estimate holds with $G$ replaced by $\Delta G$. On these supported products $\Delta$ commutes through $B$ because the gate term vanishes. For $Z=X-B-\Delta D/B$ we therefore have
$$
 XZ+ZB=-(X-B)\Delta D/B .
$$
Integrating as above gives $`\|Z(\eta\otimes G)\|\le\|\eta\|\|\Delta^2G\|/(2D)`$. These integral identities follow by differentiating between the two exponential factors on regular supported products and then taking the norm limit.

The comparison translation generator is $`CDJ/B_u(E_*)`$. For the whole band, $\min E>4.23\lambda^2$, $`|E-E_*|\le0.0204\lambda^2`$. Using $`dD=D\,du`$,

```math
 \int_0^U\sup_E D|1/B_u(E)-1/B_u(E_*)|\,du
 \le \frac{0.0204\lambda^2}{2}\int_0^\infty
 (D^2+4.23\lambda^2)^{-3/2}dD = 0.0204/8.46 .
```

Integrating the residual of the comparison in the exact Schrödinger equation gives
$$
 \epsilon_1\le1.3\left(\frac{0.44}{256}
 +\frac{0.57(0.0204)}{8.46}+\frac{72(2)(0.137)}{4000}\right)<0.0105 .
$$
This also bounds all earlier vector errors. The probability of any early crossing is below $0.0105^2$.

## 2. Which side of the marker?

The radial phase derivative at $U$ is $`C\int_0^U p/B_u(E)\,du`$. Its tail to infinity is at most $Cp/D(U)$, where $D(U)>10^{33}$. Substitute $1/D$ in the complete integral. For $D_0=128$, $w=\lambda\sqrt{4+q^2}$ the result is $C a(q)$ with
$$
 a(q)=\frac{\lambda q}{w}\log
 \frac{w\sqrt{w^2+2m_0D_0+D_0^2}+w^2+m_0D_0}{D_0(w+m_0)} .
$$
At $q=1/2$ the two finite centers $r_c$ are about $1.209833$ and $1.710962$. They lie more than $0.249$ from $R=1.46$ on opposite sides. The derivative in $q$ of the integral before multiplying by $C$ is positive and at most
$\lambda\int_0^\infty du/\sqrt{w^2+D^2}=\mathrm{asinh}(w/D_0)/\sqrt{4+q^2}<3$ on this band.

Let $`z=\|mf\|^2`$ with $z_-=(1+0.52^2)^{-1}\le z\le z_+=(1+0.48^2)^{-1}$. The ratio $P_{11}/z$ is the probability that $r-Z\ge R$, where $r$ has density $|\mathcal F_\varphi[mf]|^2/z$ and $Z$ independently has cumulative distribution $h^2$. Its second moment is $\pi^2/(12\lambda^2)$. Indeed under $v=h(Z)$ the density is $2v$ on $[0,1]$, and the squared log odds is symmetric under $v\mapsto1-v$. Its uniform integral is $\pi^2/3$ by expanding $\log(1-v)$ and integrating.

By the Fourier derivative identity and the triangle inequality, the RMS distance of $r-Z$ from $r_c$ is bounded by
$$
 \sigma=\frac{(\pi/(2\delta)+1)/\sqrt{z_-}+1}{\lambda}
 +3C\delta\sqrt{(1/3-2/\pi^2)z_+/z_-}.
$$
The first term uses $`\|f'\|=\pi/(2\delta)`$ and $|m|,|m'|\le1$. The second uses the variance of $|f|^2$ and the speed derivative bound. The wrong side carries fraction at most $(\sigma/0.249)^2$. Consequently $P_{11}<0.015$ at 0.8 and $P_{11}>0.765$ at 0.4 in the comparison.

## 3. The interaction lasts forever

At $U$ keep the whole comparison state $\Xi$ and continue by a common phase $`-C\int_U^u D\,dv`$ and $U_t=e^{-iCtM}$ with $t=u-U$. The angular marginal stays fixed in this comparison. The full dynamics can change it. In the indicated order, without commuting $A$ and $M$,
$$
 X-D-M=(X+D)^{-1}\big(A-(X-D)M\big),\qquad
 X-D=(X+D)^{-1}(A+2DM).
$$
Hence

```math
 \|(X-D-M)\psi\|\le
 \frac{\|A\psi\|+\|M^2\psi\|}{2D}+\frac{\|AM\psi\|}{4D^2}.
```

For each angle $U_t$ acts on the pointers. Its first two angle derivatives in $\alpha$ are bounded by $a Ct$ and $b Ct+(aCt)^2$ with $a=2L(400)$ and $b=2L(241000)$. These follow from differentiating the propagator once and twice, since $|S'|\le2$, $|S''|\le6$. The scalar part of $\Xi$ has angular gradient norm 2 and $A$ norm below $5\lambda^2$. Thus $|\nabla_\Phi\alpha|=\sqrt2$ and $`\|K\|\le3\lambda^2`$ give

```math
 \|AU_t\Xi\|\le H(t)=\lambda^2\big(5+12aCt+6(bCt+(aCt)^2)\big).
```

At $U$ the pointers still have negative support. Thus $M\Xi$ is a product with the same scalar factor and norm below 2003. Since $M$ commutes with $U_t$, the $AM$ bound is $2003H(t)$. Section 1 also gives $`\|M^2\Xi\|<5\times10^6`$. This proves regularity for the displayed ordered products on the comparison. Integrating the last residual up to infinity with $D=D(U)e^t$ gives
$$
 \epsilon_2\le C\int_0^\infty
 \left(\frac{H(t)+5\times10^6}{2D}+\frac{2003H(t)}{4D^2}\right)dt
 <2.27\times10^{-8}.
$$
The full error is below $0.011$ for every late slice. Angular phases and their derivatives can grow without spoiling this estimate.

## 4. Position tests and decisions

For $u\ge350$, $s'=Ct>250$. At a fixed angle in the comparison the pointers evolve independently.

* A free pointer has mean $-110+s+s'$ and RMS spread at most $10+0.285s'/2000$ by free evolution of position. Its probability of staying below 1 is at most $((10+0.285s'/2000)/(s'-111))^2<0.006$.
* A fully blocked pointer has conserved mean one-lane energy below 1002 and potential at least 200000 on $y\ge1$. Its probability there is below $0.006$.
* Each half of the transition strip $|\cos(2\alpha)|<0.01$ has probability at most $1.01\arcsin(0.01)/\pi<0.0033$ by the angular density.

The sum of both half strips, both pointer errors and the norm error is below 0.03. This proves the joint sign-agreement guarantee at any one specified late volume. A wrong lone result outside the assigned sign needs the blocked pointer to pass. Thus the probability of A alone obeys

```math
 \begin{aligned}
 \kappa=0.8:\quad &P_A>1/2+0.97/\pi-0.0033-2(0.006)-0.011>0.77,\\
 \kappa=0.4:\quad &P_A<1/2-0.53/\pi+0.0033+0.006+0.011<0.36 .
 \end{aligned}
```

Binomial tails at the two conservative endpoints give the reported 100-preparation errors. No trial is dropped. The proof concerns probabilities on individual slices. It makes no assertion that along a measured history the pointer stays there forever.

## Check boundaries

[The fraction script](../../../../papers/records-2026-12-25/Inside-R121/Latch/bounds.py) uses integer square-root enclosures, a positive log series with explicit remainder, elementary bounds on $\pi$, and exact binomial sums. [The second script](../../../../papers/records-2026-12-25/Inside-R121/Latch/check.py) samples the comparison wave and tests noncommuting matrix identities. Neither script discretizes the full cosmology. [Lean](../../../../papers/records-2026-12-25/Inside-R121/Latch/Lasting.lean) proves ten scalar implications including the final separation given its input inequalities. The field reduction, domain arguments and norm estimates are written mathematics.
