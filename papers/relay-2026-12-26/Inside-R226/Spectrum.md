# When do the amplitudes inherit the cone?

**R226 · A second route to a smooth metric**

[Guide](README.md) · [Tangents](Tangent.md) · [Boost identity](Wedge.md)

[Tangent](Tangent.md) used a local differential equation to pass from cones to differentiable geometry. There is an alternative even for a continuum of frequencies. It uses positivity and a bound on how much spectral weight can accumulate at high energy.

## 1 · Claim and inputs

At one event take the R225 sign and spanning hypotheses on a tangent response $F$ in dimension $n\ge3$. Use the resulting Lorentz cone to choose a future and a representative $G$ of signature $(+,-,\ldots,-)$. Suppose

```math
 \widehat F=\mu-\iota_*\mu,\qquad \iota(p)=-p ,
```

where $\mu$ is a positive tempered measure supported on the closed future dual cone. Ignore any zero-frequency atom. Positivity and this reflection law are additional hypotheses. Fix an interior unit future vector $e$ and write $E=p(e)$. Assume

```math
 M(R)=\mu\{E\le R\}=o(R^n)\quad(R\to\infty). \tag{1}
```

This condition is independent of the chosen interior vector since any two corresponding energies are comparable on the cone. **Then $\mu$ is invariant under the connected Lorentz group.** The little-oh condition cannot be replaced by big-oh.

## 2 · Even exponential powers

The Laplace reading $Z(v)=\int e^{-p(v)}d\mu(p)$ exists for every interior future $v$. For fixed $v$ in this region the kernel agrees near the spectral support with a Schwartz function, using a smooth angular cutoff at large radius. It can be chosen uniformly in a small neighbourhood, also for derivatives in $v$.

Choose a spatial unit direction $\omega$ orthogonal to $e$. Use the boost $L_t$ in this plane, $L_te=e\cosh t+\omega\sinh t$. The complement is fixed. With null coordinates in the plane, the two opposite missing wedges in [Wedge](Wedge.md) follow from the recovered causal supports. Apply that lemma to $F_+=\mathcal F^{-1}\mu$ and $F_-=-F_+(-x)$. The vector fields there give a finite Laurent expansion of $`L_t^* F_+`$ in $e^t$. The bound on degree depends on tempered order and weight, uniform for these rotated axes. Fourier transforming and testing against the Laplace kernel gives the same expansion for $Z(a L_t e)$ for every $a>0$.

In fact **only even powers occur** in this scalar reading. If $R$ flips the boost plane and fixes the complement, the wedge identity says $`J(A)F_+=(-R)^*F_+`$, where $J$ takes values $(-1)^j$ on exponent $j$. The map $-R$ fixes every $aL_t e$ and commutes with the boosts. Hence its action leaves the Laplace reading unchanged. Independence of the exponentials eliminates the odd powers. There is no substitution of a complex argument into an experimentally known function. The reflection and exponential identities come from the proof of the wedge lemma.

## 3 · Positivity and an average over axes

Take $t\ge1$, $r=e^{-t}$ and $\alpha=(n-2)/2$. Average over $\omega$ with the standard rotational probability in the recovered rest space. For $p$ of spatial magnitude at most $E$, the average of the exponential is at most
$$
 C_a e^{-a rE}(1+E/r)^{-\alpha}. \tag{2}
$$
Indeed pairing opposite axes replaces the spatial exponential by a hyperbolic cosine increasing with the magnitude. Its maximum occurs at magnitude $E$. Measure angle $\theta$ from the most favourable axis. The exponent there and nearby is $-aE[r+(1-\cos\theta)\sinh t]$. Use $1-\cos\theta\ge 2\theta^2/\pi^2$ and the angular density proportional to $\sin^{n-3}\theta$. Integration of the resulting Gaussian and the trivial bound give (2).

The contribution of $E<1$ is bounded. The rest is at most

```math
 C_a r^\alpha\int_{E\ge1}E^{-\alpha}e^{-arE}\,d\mu
       =o(r^{-2}).
```

For example split at dyadic energies $2^j$. The upper bound is a sum of terms proportional to $r^\alpha 2^{-j\alpha} e^{-ar2^j}M(2^{j+1})$. Above a fixed threshold replace $M(y)$ by $\epsilon y^n$. Summing the geometric growth up to $1/r$ and the exponentially damped tail gives $O(\epsilon r^{2\alpha-n})$ with $2\alpha-n=-2$. The finitely many low intervals give no such growth.

For fixed $a$ the Laurent coefficients depend continuously on $\omega$, by interpolation at finitely many fixed real rapidities. If the highest positive power across the sphere were present, its coefficient would be nonnegative everywhere by positivity and positive on an open set. Its average would then grow at least as $r^{-2}$, a contradiction. Reversing the axis removes negative powers as well. Thus $Z$ depends only on $G(v,v)$. Uniqueness of the Laplace transform gives invariance of $\mu$. In detail the transform extends holomorphically to the future tube. Equality on the real open set gives equality there by the power series identity, then equality of Fourier transforms of finite measures tilted by one fixed interior vector proves equality of the measures.

For sharpness start from the future massless measure $d^{n-1}k/(2|k|)$ at $E=|k|$. Weight by one squared spatial component $k_1^2$. Its reflected difference is a spatial second derivative, up to sign and normalization, of the massless wave commutator. Finite propagation puts its position support inside the double cone and both supports span. For the position span one can also use that support in a proper linear subspace would make the spectrum polynomial in a transverse variable, incompatible with that null sheet. The signs still hold. The weight breaks boost invariance and $M(R)$ grows exactly as $R^n$.

## 4 · The metric from a smooth family

Assume the required positive branches vary weakly $C^k$ in tempered distributions in local charts, with continuous choice of future. The continuity argument of [Tangent §3](Tangent.md) allows a common cutoff for the Laplace kernel near any fixed interior test vector $v$. The resulting readings and their derivatives in that vector vary $C^k$ with the event. Normalize the metric representative pointwise to $G(v,v)=1$. The scalar $dZ(v)[v]$ is strictly negative since the positive measure has nonzero support off the origin. Put
$$
 \ell(u)=\frac{dZ(v)[u]}{dZ(v)[v]},\qquad u_\perp=u-\ell(u)v.
$$
Differentiation of $Z=f(G(v,v))$ gives $\ell(u)=G(u,v)$ and
$$
 \boxed{G(u,w)=\ell(u)\ell(w)+
 \frac{D^2Z(v)[u_\perp,w_\perp]}{dZ(v)[v]}.}
$$
This determines a $C^k$ representative, even for a continuous mass spectrum. A common event-dependent gain cancels. The absolute physical scale is still missing. For a different detector-based approach to inferring geometry from correlations see [Perche and Martín-Martínez](https://arxiv.org/abs/2111.12724).

## 5 · A restriction on exact scaling

Suppose $\mu(tS)=t^q\mu(S)$ with $`0<q<n`$. Then (1) holds and $Z^{-2/q}$ is a positive constant times a quadratic form on the future cone. Necessarily $q\ge n-2$. At equality the spectral measure lies on the null sheet.

To see the restriction, homogeneity gives polar measure $`E^{q-1}dE\,d\rho(k/E)`$ for a finite positive measure $\rho$ on the closed unit ball. This follows by applying scaling to bounded-energy intervals with fixed angular set. Integrate $E$ first. Up to a constant the spherical average for each fixed spatial ratio of norm $b$ is the mean of $(\cosh t-b\cos\theta\sinh t)^{-q}$. At $b<1$ it tends to zero. By pairing opposite angles it is largest at $b=1$, by convexity. At $b=1$ the upper bound is a constant times

```math
 r^q\int_0^\pi \theta^{n-3}(r^2+\theta^2)^{-q}\,d\theta.
```

Split at $r$. This tends to zero when $`q<n-2`$, including a logarithm if $2q=n-2$, and stays bounded at equality. Thus for $`q<n-2`$ a positive invariant Laplace reading is impossible. At equality apply the same estimate to the invariant restriction to the open timelike cone. Dominated convergence makes that part zero. This conclusion concerns a homogeneous two-point spectrum. It does not establish a free interacting theory, a choice of vacuum or the existence of the required tangent limits in nature.
