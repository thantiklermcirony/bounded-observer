[All studies](../../ORDER.md) · [Original source](../../collection/Precursor/Rotation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Local tensor preparation from a real-axis test

[Chapter guide](README.md) · [Radial kernels and the scalar obstruction](Roots.md) · [Spherical power convention](../Forest/Domain.md)

**Sufficient condition.** On the unit three-sphere take a real continuous isotropic covariance $C$ supported at angular separations at most $s<\pi$. Suppose the first two shell powers vanish. Use [the transform of Roots §1](Roots.md) and put

```math
 J(z)=zF_C(z),\qquad p(z)=(z^2-1)(z^2-4),\qquad
 H(z)=\frac{J(z)}{z\,p(z)}=\frac{F_C(z)}{p(z)}.
```

Remove the apparent singularities by continuity. If $H(x)\ge0$ for **every real** $x$, independent Gaussian tensor white noises can generate $C$ by filters of angular radius at most $s/2$. No sign condition on $H(iy)$ is required. The test is on a continuum. Positivity of the integer shell powers alone does not establish it.

## 1. Obtain two kinds of even factors

The zero covariance is trivial. Otherwise $F_C$ is even and entire of exponential type at most $s$. Its zeros at $\pm1,\pm2$ cancel the polynomial denominator. Thus $H$ is even and entire of type at most $s$, and $H(x)=O(|x|^{-4})$ on the real axis. In particular it is integrable and square integrable with $`\int x^2H(x)\,dx<\infty`$.

Use $\widehat h(z)=\int h(t)e^{izt}dt$. The line inverse transform of $H$ is continuous, positive definite and supported in $[-s,s]$ by the $L^2$ Paley–Wiener theorem. After normalizing at zero and restoring the scale, the Boas–Kac–Krein theorem gives an $L^2$ factor $h$ supported in $[-s/2,s/2]$ with $H(x)=|\widehat h(x)|^2$. The factor can be chosen real because the inverse transform is even. See [Ehm, Gneiting and Richards, Theorem 2.1(a,b)](https://doi.org/10.1090/S0002-9947-04-03502-0). The second moment gives $h\in H^1(\mathbb R)$ by Plancherel.

Split the real factor into even and odd parts $h=e+o$. The primitive $`v(t)=\int_{-\infty}^t o(a)\,da`$ is real and even. It has the same support bound because the odd part has zero integral. Thus $v\in H^2(\mathbb R)$ and $\widehat o(x)=-ix\widehat v(x)$. Both $E=\widehat e$ and $V=\widehat v$ are real on the real axis. Therefore
$$
 H(x)=E(x)^2+x^2 V(x)^2.
$$
Equivalently, starting with a complex factor $h=a+ib$, average $|\widehat h(x)|^2$ and $|\widehat h(-x)|^2$. This cancels the cross term, leaving $|\widehat a(x)|^2+|\widehat b(x)|^2$. Applying the same even and odd split to each gives two copies of the displayed form.

## 2. Convert the factors to compact spherical filters

For $f=e,v$ set $g_f(\theta)=-\pi f'(\theta)/\sin\theta$ almost everywhere. As in [Roots §2](Roots.md), $g_f$ is supported within $s/2$, belongs to radial $L^2$ and has multiplier $\widehat f(j)$. Write $\lambda_j=j^2-1$ for the eigenvalue of $-\Delta$ on degree $j-1$. For any radial $g$ with multiplier $G$ use the scalar random field

```math
 U_g(x)=\sqrt{3/2}\,W\!\left(D_u g(d(x,u))\right)
```

where $D$ is the trace-free Hessian in the input point $u$ and $W$ is white noise on symmetric trace-free two-tensors, with probability volume measure. The integrated Bochner calculation in [Roots §3](Roots.md) gives covariance eigenvalue $p(j)G(j)^2$.

The needed derivatives are legitimate. Since $C$ is continuous and positive definite,

```math
 C(0)=\sum_{j\ge3}j^2p(j)\{E(j)^2+j^2V(j)^2\}<\infty.
```

For $j\ge3$, $p(j)$ is comparable to $j^4$. Thus $\sum j^6 E(j)^2$ and $\sum j^8 V(j)^2$ are finite, including the two finite low terms. In the spherical Sobolev norm the weights for a radial multiplier $G$ are $j^2(1+\lambda_j)^k |G(j)|^2$ for order $k$. Hence $g_e\in H^2(S^3)$ and $g_v\in H^3(S^3)$. This supplies the two input derivatives in both channels and one more derivative for $g_v$.

## 3. Supply the extra factor of $j^2$

For $`1\le a<b\le4`$ let $L_{ab}=x_a\partial_b-x_b\partial_a$ be the six rotation generators acting on the **output** variable. These tangent fields are skew-adjoint, preserve each harmonic degree and obey $`\sum_{a<b}L_{ab}^2=\Delta`$ in our sign convention. See [Casarino, Ciatti and Martini, §3.1](https://academic.oup.com/imrn/article/2022/12/9209/6165007).

Take independent copies of the tensor noise for every summand in

```math
 X= U_{g_e}+U_{g_v}^{(0)}+\sum_{a<b} L_{ab}U_{g_v}^{(ab)} .
```

If $K$ denotes the covariance operator of $U_{g_v}$, the last six fields contribute $`\sum L_{ab} K L_{ab}^*=-\Delta K`$, since $K$ commutes with rotations. The undifferentiated copy adds $K$. Together they multiply the eigenvalue by $1+\lambda_j=j^2$. The total covariance eigenvalue is $p(j)[E(j)^2+j^2 V(j)^2]=F_C(j)$, also at $j=1,2$ where both sides vanish. This proves the assertion with at most eight independent tensor noises.

One can take the derivatives first in finite harmonic sums. The summed derivative variance of a tail is $\sum_{\rm tail} j^2\lambda_j p(j)V(j)^2$, uniformly in position by rotational invariance. It tends to zero. Hence each differentiated term has a mean-square limit. The differentiated kernel is a weak derivative of the supported kernel and retains its radius. Equivalently one can differentiate the $L^2$ orbit of the kernel under rotations using the extra Sobolev derivative. Harmonic truncation by itself would not preserve support.

## 4. How to implement the map locally

The tensor pairing contracts both indices at the source point. Rotations transform the six generator labels by an orthogonal change of basis on the rotation algebra. Transform the six independent copies together by the same change of basis. Their joint law is invariant and the contraction is independent of a preferred axis.

There is also a finite-speed linear implementation. On the static unit sphere use angular time $\tau$ and the auxiliary wave equation

```math
 \partial_\tau^2 B+(1-\Delta)B=0,\quad
 B(0)=\sqrt{3/2}\,D^*W,\quad \partial_\tau B(0)=0 .
```

Here $`D^*`$ is the local formal adjoint, with the initial field interpreted as a distribution. At each point integrate $2 f(\tau) B(\tau)$ from zero to $s/2$ for $f=e$ or $v$. On degree $j-1$ the propagator is $\cos(j\tau)$, so this implements exactly $\widehat f(j)$. Apply the output derivatives and sums above. Finite propagation for smooth Cauchy data is the usual domain-of-dependence result, for example [Bär, Theorem 5.5](https://arxiv.org/pdf/1006.2354#page=10). For white noise, test against smooth functions and use the self-adjoint wave propagator on the tests. The same support bound follows by duality, and the variance estimates give the stated field at readout.

The construction specifies a possible random source, a linear propagation rule and the time weights. It does not show how those inputs arise in the proposed cosmology, whether that much preparation time is available, or that the real-axis condition holds for an arbitrary continuation of a locally measured covariance. It is a sufficient test for this mechanism, with no necessity claim for more general sources.
