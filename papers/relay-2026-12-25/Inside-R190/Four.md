# Four returns can locate energy between the readings

**Daniel John Murray · The Bounded Observer · R190 · One port, unknown instrument**

[Guide](README.md) · [Two ports](Two.md) · [Exact checks](four.py) · [Measured resonator](Data.md)

Give one observer a way to apply an additive load, send a wave and compare its reflection against a fixed reference. Unknown coupling, gain and background can scramble the readings. A particular combination survives every fixed nonsingular fractional-linear transformation. Under an explicit lossless model it can certify an accessible energy inside an interval **without an upper bound on the number of internal levels**.

## 1. A stationary instrument

Take a free half-line lead with kinetic operator $-\partial_y^2$ and one internal vector space with Hermitian operator $h$. At the origin impose

```math
 \psi'(0)=\ell\psi(0)+g w^\dagger z,\qquad
 (H_s(\psi,z))_{\rm int}=(h+sI)z+g w\psi(0).
```

$\ell,g$ are real and $w$ is a fixed nonzero coupling vector. For finite internal dimension this comes from the closed form on $H^1\oplus\mathbb C^n$ given by the free kinetic and internal energies plus $\ell|\psi(0)|^2+2g\mathrm{Re}(z^\dagger w\psi(0))$. The boundary term is infinitesimally form bounded by the trace inequality. The total operator is self-adjoint and bounded below. A common constant can shift it and the energy reference together.

Keep incident momentum $k>0$ fixed. Write $E=k^2$ in these units, $X=E I-h$. The additive load $s$ acts equally on all internal levels. Solving the internal row and then reflecting $e^{-iky}+Y e^{iky}$ gives

$$
 F(s)=w^\dagger(X-sI)^{-1}w,\qquad Z(s)=(\ell+g^2 F(s))/k,\qquad
 Y(s)=\frac{1-iZ(s)}{1+iZ(s)} .
$$

Thus $|Y|=1$. A second, free reference arm and two output quadratures can read the real and imaginary parts. All incident energy is accounted for at each setting. A setter and phase-sensitive reference are resources. The construction assumes the same clock can be interrogated with the designated additive shift. It does not infer that ability from the clock's ordinary motion. For scattering context see [Christiansen and Zworski](https://arxiv.org/abs/0903.3611).

Allow in general $Y=(AF+B)/(CF+D)$ with $AD-BC\ne0$ fixed. This covers the displayed contact and compositions with fixed fractional-linear fixtures. The latent response is the real transform

$$
 F(s)=\int \frac{d\mu(x)}{x-s},\qquad d\mu(x)=d\langle w,P_X(x)w\rangle\ge0 .
$$

The proof below applies to any finite positive measure with support disjoint from the test interval, independently of the particular instrument realization.

## 2. A gap test

Use $`a<b<c<d`$. For $Y_a=Y(a)$ etc. define

$$
 J=\frac{(Y_b-Y_a)(Y_d-Y_c)}{(Y_d-Y_a)(Y_c-Y_b)}
 \frac{(d-a)(c-b)}{(b-a)(d-c)} .
$$

Require distinct finite outputs. The second factor is 3 for equally spaced settings. Each difference of transformed values is the difference of latent values times the determinant divided by two endpoint denominators. All these factors cancel. This also makes the statistic insensitive to a common affine change of the load axis. A nonlinear miscalibration is different.

**Gap theorem.** If all accessible energies lie outside $[a,d]$ and the response is nonconstant, then $J$ is real and $J\ge1$. Equality holds exactly for a measure on one point. Thus $`0<J<1`$ forces spectral support in the interval under these assumptions. With discrete energies and no poles at the sampled endpoints this forces a mode **strictly inside**. A nonreal value challenges the model's real-response or fixed-fixture assumption. It does not locate an energy.

**Proof.** A divided difference at $s,t$ is $L_{st}=\int d\mu/[(s-x)(t-x)]$. For the hypothesized gap, normalize $d\mu/[(b-x)(c-x)]$ to a probability and put

$$
 u(x)=\frac{c-x}{a-x},\qquad v(x)=\frac{b-x}{d-x}.
$$

Both are positive on the support. Direct cancellation gives $`J=L_{ab}L_{cd}/(L_{ad}L_{bc})=\mathbb E u\,\mathbb E v/\mathbb E(uv)`$. For any two supported energies,

$$
 (u(x)-u(y))(v(x)-v(y))
 =-\frac{(c-a)(d-b)(x-y)^2}{(a-x)(d-x)(a-y)(d-y)}\le0 .
$$

Average over independent copies. Twice the covariance is nonpositive, strictly so unless the energy is constant. $\square$

For three ordered real latent readings any other ordered triple can be obtained by a fixed fractional-linear map. A one-mode clock outside the interval can therefore match three distinct readings with an unrestricted unknown fixture. Four is minimal for this type of obstruction. In the cyclic order used below even an orientation-preserving projective change can match the triples.

## 3. An exact false-cap witness

Use the two accessible R189 ring energies $5/4,5$ and port weights $1,1/16$ in the same order. Take $s=4,6,8,10$. The readings before the fixture are

$$
 -53/176,\quad -83/304,\quad -73/432,\quad -71/560 .
$$

They increase smoothly in the sampled order. All are negative. No single one by itself forces an energy above $15/4$ with unknown coupling. Nevertheless

$$
 \boxed{J=14993/76433\simeq0.19616<1.}
$$

A clock with $X\le15/4$ cannot give this record through **any** allowed fixed fixture. The same response arises from $h=-X,E=0$ and $h=5I-X,E=5$ if the energy reference is shifted together with the clock and the lead. Both contain the accessible energy 5. The witness excludes the low cap. It does not distinguish kinetic signs.

**Finite margin.** Choose $Z=10(F+1/5)$. The four chord lengths for $ab,cd,ad,bc$ are respectively below 0.32, below 0.66, above 1.97 and above 1.60. These rational bounds follow by squaring. A complex perturbation of at most 0.10 per point changes each chord by at most 0.20. Thus the entire four-disk neighborhood has $|J|\le3(0.52)(0.86)/(1.77\cdot1.40)<1$. This rejects the gap hypothesis whenever the true readings lie in that neighborhood. The bound tolerates a comparison of two sets of readings each within 0.05 of a common set, with one set the displayed ideal.

For binary output signs of mean $`\mathrm{Re}\,Y`$ or $`\mathrm{Im}\,Y`$ with independent resets, 4096 trials per quadrature and setting give probability at most $16\exp[-4096(0.065)^2/2]<0.003$ that any component misses by more than 0.065. This follows from the exponential moment bound for a centered sign, $\mathbb E e^{t(S-\mathbb E S)}\le e^{t^2/2}$, by bounding the second derivative of its log by one. The complex sampling error is then at most $\sqrt2\cdot0.065$. Apply the chord test to confidence disks around the **actual estimates**, not to counts assumed to equal their expectations. This calculation controls coverage. It does not promise rejection on every sample.

## 4. A sharp bound in the other direction

Suppose all energies are at or below $`B<a`$. Put $U=(c-B)/(a-B)$ and $V=(b-B)/(d-B)$. Then $1\le u\le U$, $V\le v\le1$. In this case

$$
 1\le J\le\frac{(\sqrt U+\sqrt V)^2}{(1+\sqrt{UV})^2}.
$$

To see the upper bound, write $u=1+(U-1)p$, $v=1-(1-V)q$ for random variables between zero and one. For fixed means $P,Q$, minimizing $\mathbb E(uv)$ requires maximizing $\mathbb E(pq)\le\min(P,Q)$. For the resulting bound on $J-1$, if $P\le Q$ the numerator is proportional to $P(1-Q)$ and the denominator is $\mathbb E v+(U-1)VP$. Increasing $P$ helps until $P=Q$. If $Q\le P$ the numerator is proportional to $Q(1-P)$ and the denominator is $\mathbb E u-U(1-V)Q$. Increasing $Q$ helps until equality. At $P=Q=t$ the excess is at most

$$
 (U-1)(1-V)\frac{t(1-t)}{1+(UV-1)t}
 \le\frac{(U-1)(1-V)}{(1+\sqrt{UV})^2}.
$$

The last step follows by squaring $1-(1+\sqrt{UV})t$. Mass at $B$ and a second point receding toward minus infinity approaches the bound with the prescribed reweighted proportions. For finite support it is a supremum. Spectral width and a finite ceiling can thus constrain a reading even when $J>1$.

## 5. Failure controls

An arbitrary change in the fixture across settings destroys the inference. Even a fixed translation of the impedance that changes with the load can prescribe the desired readings if its functional dependence is unconstrained. Signed spectral weights also break the proof. A lossy latent response can leave the real axis. [The microwave check](Data.md) tests only the real-cross-ratio requirement on a recorded frequency sweep. A protocol for the theorem needs fixed incident energy, independently checked shifts, a stable reference, and a reason to treat the response as a positive resolvent.
