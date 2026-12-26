# A boost from two missing regions

[Guide](README.md) · [Shape proof](Shape.md) · [Four signs](Signs.md) · [Fewer contacts](Star.md)

The calculation here uses a possible change of coordinates as an analytic variable. No laboratory is assumed able to implement that change. The output is a symmetry of **where the response can occur**. Its magnitude may change.

## 1 · Statement

Split a tempered distribution $F=F_++F_-$ on a real vector space into parts with spectra in closed opposite cones $K,-K$. Let $u,v$ be independent and nonnegative on $K$ in the sense $p(u),p(v)\ge0$ for $p\in K$. Write

$$
 x=a u+b v+w,\qquad w\in H
$$

for any fixed complementary plane or subspace $H$. Suppose $F$ vanishes wherever $ab<0$, at **all** transverse $w$. Define

$$
 L_t x=e^t a u+e^{-t} b v+w,\qquad
 R x=-a u-b v+w,\qquad A=a\partial_a-b\partial_b .
$$

For some integer $N$, write $P(\lambda)=\prod_{j=-N}^N(\lambda-j)$. Then

```math
 P(A)F_\pm=0,\qquad R^*F_\mp=-J(A)F_\pm,\qquad
 J(j)=(-1)^j\quad(-N\le j\le N),
```

where $J$ is the polynomial of degree at most $2N$ with those values, and $`R^*f(x)=f(Rx)`$. Each part, their sum, and their Fourier transforms have supports invariant under the respective real flows $L_t$ and $L_t^{-T}$. The support of $F_+$ is $R$ times the support of $F_-$. Their frequency supports are related by $R^T$. The reflection need not preserve the numerical weights.

**Splitting when only the union is known.** For closed pointed convex $K$, a tempered distribution $\nu$ supported in $K\cup(-K)$ can be split into two tempered distributions supported in the respective cones. Choose a smooth degree-zero cutoff away from zero equal to one near the positive directions and zero near the opposite directions. For a Schwartz test subtract its Taylor polynomial at zero through order $m$, multiplied by a smooth compact cutoff equal to one there, with $m$ larger than the distribution order. Multiply this remainder by the angular cutoff and apply $\nu$. The resulting test is $C^m$ through the origin, with derivatives through the required order controlled by Schwartz seminorms. Equivalently cut it off at radius $\epsilon$ and pass to the limit, using the positive power of $\epsilon$ left by the Taylor remainder. This defines the positive piece. The residual is the negative piece. Any ambiguity is supported at zero in frequency. The proof below works with any such splitting.

## 2 · A uniqueness step in just two directions

A tempered distribution with spectrum $p(u),p(v)\ge0$ which vanishes on either whole open wedge, for all $w$, vanishes everywhere. Convolve with a compact smooth approximate identity. On the smaller region at fixed positive distance from the two bounding planes the smoothed function is still zero. Along either $u$ or $v$ it is continuous on the real line and holomorphic into the upper half-plane. This follows by inserting $e^{izp(u)}$ or $e^{izp(v)}$ into the frequency pairing, which already has a Schwartz multiplier from smoothing. Use a smooth cutoff one on a neighbourhood of the spectral support and zero where the relevant frequency is less than $-1$. Schwartz convergence up to the real axis on compact parameter sets, and holomorphy in the upper half-plane, follow by the product rule and polynomial bounds on derivatives. Boundary zero on an interval gives zero along the line by reflection. Extend first in $a$, then in $b$, then remove the smoothing. Negative signs use the lower half-plane.

This proof even allows spectrum on the whole transverse frequency subspace. A uniqueness argument from vanishing on only a small transverse patch would be insufficient with this hypothesis.

## 3 · Crossing the two strips

Use coordinates on the first wedge

$$
 x(\theta,r,w)=r(e^\theta u-e^{-\theta}v)+w,\qquad r>0 .
$$

For a smooth compact test $\psi(\theta,r,w)$, smearing against coordinate volume, consider the following expressions with $\theta$ replaced by $\theta+z$.

* For $0<\Im z<\pi$ use $F_+$ at the complex argument.
* For $\pi<\Im z<2\pi$ use $-F_-$ at that argument.

Here evaluation means the smeared Fourier pairing described below. The imaginary displacement pairs nonnegatively with the relevant frequencies. At real edges $F_+=-F_-$ by the missing wedges. The edge at $\pi$ uses the opposite wedge, since $x(\theta+i\pi,r,w)=R x(\theta,r,w)$. The two pieces therefore join and repeat with period $2\pi i$. There is no assumed analytic pointwise value of a distribution on an edge.

## 4 · Bounds including transverse frequencies

Here is the estimate behind the continuation. It is useful when the spectrum has derivatives of measures or touches the common edge. Use the inverse transform convention $e^{ip(x)}$ and first truncate each frequency distribution by a smooth cutoff to a large ball. Its pairing with the entire kernel

```math
 I_z(p)=\int \psi(\theta,r,w)\exp\!\left(i p(x(\theta+z,r,w))\right)d\theta\,dr\,dw
```

is entire. For the upper strip put $t=\Re z$, $s=\Im z$, $\alpha=p(u)$, $\beta=p(v)$, $`\eta=p|_H`$. Write $h=\theta+t$ and

$$
 U=\alpha e^h+\beta e^{-h},\qquad V=\alpha e^h-\beta e^{-h}.
$$

At positive frequencies $U\ge|V|$ and $U\ge c e^{-|t|}(|\alpha|+|\beta|)$ on the test support. For distribution estimates take a neighbourhood of the positive quadrant with $\alpha,\beta\ge-e^{-|t|}$. Then $U\ge c e^{-|t|}(|\alpha|+|\beta|)-C$ and $|V|\le U+C$ for constants depending only on the test support. The kernel modulus before integration is $e^{-r U\sin s}$ and hence bounded on the closed strip there.

For every required derivative in $p$ one gains in the integrand factors of coordinates of $x$ bounded with any fixed number of $\theta$ derivatives by $C e^{|t|}$. Integration by parts in $w$ gives arbitrary decay in $\eta$. For the other two coordinates use two regions.

1. If $\sin s\ge 1/2$, the damping gives arbitrary inverse powers of $1+e^{-|t|}(|\alpha|+|\beta|)$.
2. Otherwise $|\cos s|\ge1/2$. Where $e^{-|t|}(|\alpha|+|\beta|)$ is larger than a fixed constant the phase derivative $r(U\cos s+i V\sin s)$ has modulus at least $rU/2$, with all higher $\theta$ derivatives bounded by a constant times $rU$. Every integration by parts gains one inverse power of $e^{-|t|}(|\alpha|+|\beta|)$. In the remaining region the direct bound suffices.

Consequently for every fixed nonnegative $m,L$ and all multi-indices $|\rho|\le m$,

$$
 |\partial_p^\rho I_z(p)|\le
 C_{\psi,m,L} e^{(m+L)|t|}(1+|p|)^{-L}
$$

in this neighbourhood. The exponent is independent of the test support. To apply this estimate to the positive spectral distribution insert smooth cutoffs equal to one for $\alpha,\beta\ge-e^{-|t|}/2$ and zero when either is below $-e^{-|t|}$. Their derivatives through fixed order grow at most exponentially in $|t|$. For each fixed $z$ they do not change the truncated pairing. They are used only for bounds. For the other strip reverse $p$ and translate the imaginary coordinate by $\pi$ in the two longitudinal terms. The transverse oscillation is still real.

Take $m$ at least the order and $L$ larger than the weight exponent in the tempered bound. The tail removed by the large-ball truncation tends to zero uniformly on compact subsets of each closed strip. The limit is holomorphic inside, continuous at the edges and bounded by $C_\psi e^{N|t|}$ with a common integer $N$. On the edges it is the distributional pairing in the real coordinates, whose Jacobian is smooth and nonzero on the test support. Morera's theorem now justifies the gluing in section 3.

## 5 · From a finite Laurent polynomial to support

The smeared entire function descends under $\zeta=e^z$ to a holomorphic function on the punctured plane with poles of order at most $N$ at zero and infinity. It is a Laurent polynomial. Its restriction to real $z$ is annihilated by $P(\partial_z)$ and shifting by $i\pi$ acts by $J(\partial_z)$. Since the smearing was arbitrary these give the claimed identities on the first wedge for $F_+$ and $`R^*F_-`$. First propagate these two identities by section 2. Then $`AR^*=R^*A`$, $R^2=I$ and divisibility of $J^2-1$ by $P$ give the other two. The frequency supports in each identity are in the same longitudinal quadrant, including after applying $R$. Polynomial differential operators with polynomial coefficients do not enlarge the frequency support. Section 2 therefore gives the identities globally.

For any distribution $T$ killed by $P(A)$ the curve $`L_t^*T`$ solves the constant-coefficient ODE in $t$. By testing against arbitrary functions, or Lagrange projection onto the distinct roots, it is a linear combination of $e^{jt}$ with coefficients that are polynomials in $A$ applied to $T$. Its support is contained in $`\mathrm{supp}\,T`$. Applying the same argument to the inverse flow gives equality. Fourier transformation gives the contragredient statement, because the generator has trace zero. For the reflection use both identities and locality of polynomial differential operators in the respective variables. Changing the splitting by an opposite pair of zero-frequency terms leaves the full response and both frequency supports off zero unchanged. The individual displacement-space parts can change everywhere.

The argument is related to the analytic constraints behind [Bros and Epstein on microcausality and spectral support](https://arxiv.org/abs/hep-th/0204118). Their Lorentz-cone results serve as a comparison after geometry is fixed. Here the input to the lemma is two sign restrictions in paired coordinates, with no ambient quadratic form.
