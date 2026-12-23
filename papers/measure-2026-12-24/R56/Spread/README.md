# Recoil during a crossing

**R56 · Uniform momentum bounds for the R55 guide comparison path**  
[Base model](../Base/Guide/README.md) · [Trial orbitals](../Base/Contact/README.md) · [Exact arithmetic](check.py) · [Transcript](results.txt)

A moving carrier has nominal momentum $1.25\times10^{13}$. A pair launched in opposite directions cancels that momentum in the mean, but a finite reference body must absorb the fluctuations too. At **every** time, including all overlaps, the compact orbital comparison vector $\Phi$ satisfies

```math
\langle\Phi,\mathbf P\Phi\rangle=0,\qquad
\|\mathbf P\Phi\|<C_1=2.012\times10^7,\qquad
\|\mathbf P^2\Phi\|<C_2=5.25\times10^{14}.
```

Here $\mathbf P^2=\sum_{\nu=1}^3 P_\nu^2$ and the first norm sums the three component norms in quadrature. The second bound controls a perturbation of the **state vector** by kinetic energy. A bound on mean energy alone would be insufficient for this purpose.

## 1. What moves

Each lab uses one private unrolled line for each nonzero $`j\in\{-8,\ldots,8\}^3`$, with outward tangent $u_j=j/|j|$. There are $m=3$ orbitals per sender guide and $m=4$ per receiver guide. Their nominal momentum ratios are $(0,0,5/4)$ and $(0,0,5/4,-5/4)$ respectively, at $M=10^{13}$. All 34,384 one-body spinors $\psi_i$ are individually normalized. In one guide write

$$
\omega=\psi_1\wedge\cdots\wedge\psi_m,\qquad
P_g=\sum_{i=1}^m p_i,\quad p=-i\partial_x,\qquad
\mathbf P=\sum_g u_g P_g .
$$

Use the exterior product whose squared norm is the Gram determinant. Restriction to the ordered chamber with the factor $\sqrt{m!}$ is unitary. Translation of all positions on one line by the same amount preserves the chamber and intertwines with this restriction. Thus $P_g$ and its square are calculated before restriction. There is no derivative through a contact face. A single slot derivative by itself need not define a chamber observable.

Take the tensor product over the guides to obtain $\Phi$. Keep each exterior product **unnormalized**, so $`\|\omega\|\le1`$ even when packets overlap. The estimates act on the same trial path used for the integrated Schrödinger defect. They permit an arbitrary independent tensor factor containing entangled rank labels and fields. They do not transfer an unbounded operator estimate to the exact evolved state by norm proximity.

## 2. Envelope derivatives

Let $D_i=p-Mq_i$. The [order-eight construction](../Base/Contact/README.md) uses $a=1/25000$, the unit-normalized $`f(y)\propto(1-y^2/a^2)_+^{18}`$ and moving coordinate $y=x-X(\eta)$. Conformal time runs over $[0,T]$ with $T<0.44$ and $1\le b<2.32$. After removing the carrier phase, write the unnormalized spinor as $\sum_{j=0}^8(-i/M)^j(u g_j+w h_j)$ with orthonormal spinors $u,w$ independent of $y$. With $\Omega=\sqrt{b^2+q^2}$, $\alpha=-qb'/(2\Omega^2)$, $c=b/\Omega$ and $v=q/\Omega$, its recursion is

```math
g_0=f,\quad h_0=0,\quad
h_{j+1}=\frac{\dot h_j+\alpha g_j+c\partial_y g_j-2v\partial_y h_j}{2\Omega},\qquad
g_{j+1}=\int_0^\eta(\alpha h_{j+1}-c\partial_y h_{j+1})\,d\eta'.
```

Dots keep $y$ fixed. The largest spatial order in $g_j$ is at most $2j$. At order eight two further derivatives are allowed because the first 17 derivatives of the interior polynomial and its value vanish at the support edges. The weak derivative of order 18 is the ordinary interior derivative extended by zero. This places each trial spinor in the domain of $p^2$.

The [replay](check.py) bounds the $L^2$ norms of $\partial_\eta^d\partial_y^s g_j/d!$ and the analogous derivatives of $h_j$ by $G_{j,d,s},H_{j,d,s}$. It integrates the squared polynomial derivatives up to order 18 on $[-1,1]$, rounds the square roots upwards and multiplies by $a^{-s}$. Products of scalar coefficients use convolution of bounds on factorial-normalized derivatives. Differentiate $b'=b^2+2/b$ and $\Omega^2=b^2+q^2$ successively using $b,\Omega\le3$ and $1/b,1/\Omega\le1$. Reciprocals follow from the product with the original function being one. The integral costs $0.44$ at $d=0$ and the integrand entry $d-1$ divided by $d$ otherwise. These are uniform bounds at every time.

Put $L=\sum_{j=1}^8(G_{j,0,0}+H_{j,0,0})/M^j<0.00046$. The norm before normalization is at least $1-L$. The phase derivative cancels against $Mq_i$, giving

```math
\|D_i^s\psi_i\|\le d_s:=
\frac{\sum_{j=0}^8(G_{j,0,s}+H_{j,0,s})/M^j}{1-L},
\qquad d_1<108468,\quad d_2<2.01\times10^{10}.
```

## 3. Overlap and centering within a guide

The two stationary packets have disjoint supports because their separation is at least $1/400>2a$. All other pairs have $|q_i-q_j|\ge5/4$. For these pairs, evaluate $(D_i-D_j)^2$ between $\psi_i,\psi_j$, moving the $D_i$ factors to the left. This gives at every separation

$$
|\langle\psi_i,\psi_j\rangle|
\le\epsilon:=\frac{2d_2+2d_1^2}{(5M/4)^2}<4.08\times10^{-16}.
$$

This estimate includes coincident centers. Define $\mu_i=\langle\psi_i,D_i\psi_i\rangle$, $e_i=(D_i-\mu_i)\psi_i$, so $e_i\perp\psi_i$ and $`\|e_i\|\le d_1`$. Let $\lambda_i$ be $\omega$ with slot $i$ replaced by $e_i$. For $i\ne j$ expand the mixed Gram determinant $\langle\lambda_i,\lambda_j\rangle$ down column $i$. That column pairs $\psi_i$ against $e_i$ and $m-1$ other original orbitals. The first pairing vanishes. Each other entry is at most $\epsilon$ in modulus and its cofactor is at most $d_1^2$ by the exterior product norm bound on the two remaining lists. Consequently

```math
\left\|\left(P_g-\sum_i(Mq_i+\mu_i)\right)\omega\right\|^2
=\left\|\sum_i\lambda_i\right\|^2
\le m[1+(m-1)^2\epsilon]d_1^2.
```

For the second derivative it is enough to center just on the nominal momentum. With $D=P_g-\sum_i Mq_i$, multilinearity gives $`\|D\omega\|\le m d_1`$ and $`\|D^2\omega\|\le m d_2+m(m-1)d_1^2`$. The last term counts **ordered** replacements in two distinct slots.

## 4. Antipodal guides and the fourth moment

Pair $j$ with $-j$ within each laboratory. In outward coordinates their orbital protocols coincide, including their site distance and all moving centers. The two orbital vectors may therefore be chosen identical up to a scalar phase. Label states need not match. Write $\varphi=\omega\otimes\omega$ and $L_g=P_j-P_{-j}$ for one pair. Either common scalar centering cancels in $L_g$. For a centered one-guide operator $`D_*`$,

```math
\|L_g\varphi\|^2=2\|D_*\omega\|^2\|\omega\|^2
-2|\langle\omega,D_*\omega\rangle|^2 .
```

Use the first centering above here and the second one in the square. This yields

```math
\|L_g\varphi\|^2\le\ell_m=2m[1+(m-1)^2\epsilon]d_1^2,\qquad
\|L_g^2\varphi\|\le r_m=2m d_2+2m(2m-1)d_1^2 .
```

Under exchange of the two complete orbital factors $\varphi$ and $L_g^2\varphi$ are even, while $L_g\varphi$ is odd. Hence the mean is zero. Terms with different sets of odd pairs are orthogonal. From here $g$ runs over 2,456 pairs of each type and $u_g$ selects one of the two orientations consistently with $L_g$. Put $S=\sum_g\ell_g,\ Q=\sum_g\ell_g^2$, with subscripts denoting the type of each pair. Cubic sign and permutation symmetries imply

```math
\sum_g\ell_g u_g u_g^{\mathsf T}=(S/3)I,\qquad
\big(\langle P_i\Phi,P_j\Phi\rangle\big)_{ij}\preceq (S/3)I .
```

The second assertion follows by odd-sector orthogonality and $`\|\varphi\|\le1`$. In particular $`\|\mathbf P\Phi\|^2\le S`$. Expand

```math
\mathbf P^2\Phi=\sum_g L_g^2\Phi+
2\sum_{g<h}(u_g\cdot u_h)L_gL_h\Phi .
```

The squared norm of the first sum is bounded by $\sum_g r_g^2+S^2-Q$, since $`\langle\varphi,L_g^2\varphi\rangle=\|L_g\varphi\|^2`$. The second sum is orthogonal to the first and has mutually orthogonal terms. Its squared norm is at most $`4\sum_{g<h}(u_g\cdot u_h)^2\ell_g\ell_h=2(S^2/3-Q)`$ by taking the trace of the squared frame matrix above. Hence

```math
\|\mathbf P^2\Phi\|^2\le\sum_g r_g^2+\tfrac53 S^2-3Q<C_2^2,\qquad S<C_1^2 .
```

No inverse Gram matrix or division by a crossing probability enters these estimates.

## 5. Cost to a reference, with or without a field

For a physical momentum $\mathbf P/b$ assigned with opposite sign to a body of mass $M_R$, the proper-time kinetic energy is bounded spectrally by $\mathbf P^2/(2M_R b^2)$. This holds for the relativistic positive root after subtracting $M_R$ and as equality for the quadratic choice. Since $`d\tau=b\,d\eta`$, the integrated vector defect from this term alone is less than

$$
\frac{0.44 C_2}{2M_R}=\frac{1.155\times10^{14}}{M_R}.
$$

For another commuting momentum triple $\mathbf R$ acting on a separate unit vector $\chi$ in the domain of $\mathbf R^2$, put $`F_1=\|\mathbf R\chi\|,\ F_2=\|\mathbf R^2\chi\|`$. The mixed term $2\mathbf P\cdot\mathbf R$ has odd orbital parity. Its squared norm is at most $4SF_1^2/3$ by the covariance matrix bound. The other two terms have cross contribution $`2\|\mathbf P\Phi\|^2\|\mathbf R\chi\|^2`$. Thus

```math
\|(\mathbf P+\mathbf R)^2(\Phi\otimes\chi)\|^2
\le C_2^2+F_2^2+\tfrac{10}3 C_1^2 F_1^2 .
```

With the [separate field estimates](../Field/check.py) $F_1^2\le4.56\times10^{12}$ and $F_2\le5.88\times10^{12}$ this gives a norm below $5.31\times10^{14}$ and an integrated error below $1.1682\times10^{-10}$ at $M_R=10^{24}$. The field bounds are inputs to this last substitution. The vector estimate needs no assumption of a vanishing field momentum mean.

This is a cost conditional on the chosen momentum assignment. The unrolled generator has continuous spectrum. A bare independent periodic body with discrete torus momenta would not by itself realize the cancellation as a normalizable zero-momentum sector. A common translation action, domain and reduction must be specified separately. Standing supports and transverse guides have no orbital generators here.

## 6. Projection and energy tails, including the hard edges

Fix $B>5M/4$, $t=B-5M/4$ and let $\Pi_B=\mathbf1_{|p|>B}$. We bound **sums of norms**, prior to taking the exterior products. The following bounds apply simultaneously to $k=0,1,2$.

```math
\sum_i\|\Pi_B p^k\psi_i\|\le B^k E_B .
```

| $B$ | Upper bound on $E_B$ | Upper bound on $B E_B$ |
|---:|---:|---:|
| $10^{28}$ | $2.90\times10^{-71}$ | $2.90\times10^{-43}$ |
| $10^{30}$ | $2.90\times10^{-76}$ | $2.90\times10^{-46}$ |
| $10^{32}$ | $2.90\times10^{-81}$ | $2.90\times10^{-49}$ |

**Proof.** Use the unitary Fourier transform with phase $e^{-ipy}$. Let $P_m$ be the $`m`$th ordinary derivative of $(1-u^2)^{18}$ on $[-1,1]$. For the compactly supported $f^{(m)}$, $0\le m\le18$, its total variation includes both boundary jumps. Cauchy–Schwarz on the open interval gives

```math
\frac{\mathrm{Var}(f^{(m)})^2}{\|f^{(m)}\|_2^2}
\le \frac{2(|P_m(-1)|+|P_m(1)|)^2+4\int_{-1}^1|P_m'|^2}
{a\int_{-1}^1|P_m|^2}
\le V^2=636400000.
```

The last inequality uses 19 exact polynomial integrations. At $m=18$ the interior derivative $P_m'$ accounts only for the continuous part of the variation. The jump term is then essential. For $F=f^{(m)}$, integration by parts against the finite derivative measure yields $|\widehat F(r)|\le\mathrm{Var}(F)/(\sqrt{2\pi}|r|)$. Integrating both tails gives

```math
\|\mathbf1_{|r|>t}\widehat F\|_2\le V\|F\|_2/\sqrt{3t}.
```

The fixed high-frequency projection in the moving coordinate commutes with time integration and spatial differentiation. The entire positive linear recursion of §2 for the projected derivatives therefore carries the **same single factor** $V/\sqrt{3t}$ from its initial data. Apply it separately at $s_j=18-2j$ additional derivatives to order $j$. On $|p|>B$ the offset $r=p-Mq_i$ satisfies $|r|>t$ and $|p|/B\le |r|/t$. Since $s_j\ge2$, Plancherel gives the claimed estimate with

```math
E_B=\frac{34384\, V}{(1-L)\sqrt{3t}}\sum_{j=0}^8
\frac{G_{j,0,s_j}+H_{j,0,s_j}}{M^j t^{s_j}} .
```

The same result holds with $p^k$ replaced by $D_i^k$. No derivative beyond weak order 18 in $L^2$ was used. For the joint projection onto all $|p|\le B$ before chamber restriction, a telescoping sum over individual orbital replacements bounds the norm lost by $E_B$ since the one-body projector is contractive. This uses the unnormalized comparison vector and incurs no postselection factor.

## 7. Free Dirac regulator

Keep the translation generator unchanged. Define $p_B=\max(-B,\min(B,p))$ by spectral calculus. Then $`\sum_i\|(p-p_B)\psi_i\|\le B E_B`$. A simpler estimate at any threshold follows from $`|p-p_B|\le(|p-Mq_i|-t)_+\le |p-Mq_i|^2/(4t)`$. Thus

```math
\sum_i\|D_i^2\psi_i\|<6.91\times10^{14},\qquad
\sum_i\|(p-p_B)\psi_i\|
\le\frac{34384\,d_2}{4(B-5M/4)}<1.73\times10^{-12}
\quad(B\ge10^{26}).
```

The replacement of $M\sigma_3+(p/b)\sigma_1$ by $M\sigma_3+(p_B/b)\sigma_1$ acts as a sum of one-slot replacements on each wedge. The Gram bound and $d\tau/b=d\eta$ give an integrated vector defect below $7.61\times10^{-13}$ using the unrounded simpler bound. No negative-energy projection is assumed.

For either free one-body choice $H$, the identity $`H^2=M^2+p_*^2/b^2`$, with $`p_*=p`$ or $p_B$, gives

```math
\|H\psi_i\|^2\le M^2+(5M/4+d_1)^2<(2M)^2,\quad
\|H^2\psi_i\|\le M^2+(5M/4)^2+2(5M/4)d_1+d_2<(2M)^2 .
```

Here $`\|p_B^2\psi_i\|\le\|p^2\psi_i\|`$. Summing single and ordered double replacements for the complete free guide generator $H_{\rm g}$ yields $`\|H_{\rm g}^2\Phi\|\le(34384\cdot2M)^2`$. The clipped operator also has a global lower bound $-34384\sqrt{M^2+B^2/b^2}$ by its one-body spectrum. The trial estimates alone give no such lower bound on the full unregulated Hilbert space.

Run **python check.py** with assertions enabled. The arithmetic uses fractions and integer square roots. Decimal displays are rounded. The packet construction and the time and scale enclosures come from [R55 Contact](../Base/Contact/README.md).
