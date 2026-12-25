# Change the load while holding the wave number fixed

**Daniel John Murray · R188 · A second consistency condition**

[Guide](README.md) · [Frequency scan](Spectrum.md) · [Bounded interaction](Rigidity.md)

The frequency scan asks what small wave numbers tell us about a large one. Keep $k>0$ fixed instead. Does a loading that produces a phase have to cause some reflection somewhere in the loading family?

## 1. An exact budget

Use $U''+k^2(1+zb(t))U=0$ with a real nonnegative integrable profile supported on $[0,L]$. The parameter $z$ can be complex as a mathematical continuation. Normalize the incident wave to one with the sign $e^{ikt}$ and remove free propagation. Write $a(z)=1/T(z)$ for inverse transmission. Set $A=k\int b/2$.

**Result.** For real $q$ let $\ell(q)=\log|a(q)|=-\tfrac12\log(1-p_q(k))$ and unwrap $\varphi=\arg T$ from zero. Then

```math
 \int_{\mathbb R}\frac{\ell(x)}{x^2}\,dx=\pi A,\qquad
 \varphi(q)=\frac1\pi\mathrm{PV}\,\int_{\mathbb R}
   \ell(x)\left(\frac1{x-q}-\frac1x\right)dx .
```

This is the usual Herglotz dispersion argument applied to **loading**, with no large-contrast delay term. See [Ivanenko and collaborators, equations 13 and 21](https://arxiv.org/pdf/1812.08319#page=7) for the underlying representation and sum rules. Coupling-dependent phase has prior treatments, including [Azamov and Daniels, theorem 2.2](https://opuscula.agh.edu.pl/vol39/5/art/opuscula_math_3935.pdf) in a different scattering normalization. We claim no priority for the general method.

**Proof.** Propagate the solution equal to $e^{ikt}$ on the right back to the left. The incident coefficient is $a$. Finite-interval ordered integration gives an entire series in $z$. At zero $a=1$ and the first-order free Green kernel gives $a'(0)=-iA$. Explicitly, the correction for an incident unit wave is $`-(k^2 z)/(2ik)\int e^{ik|t-v|}b(v)e^{ikv}\,dv`$ to first order. This gives $T'(0)=iA$. In coordinates $(U,U'/(k s))$ with $s=\sqrt{1+|z|}$ the matrix norm is bounded by $ks(1+b)$. Grönwall's inequality gives $\log^+|a|\le ks(L+\int b)+O(1+\log s)$ including conversion back to the wave basis.

The derivative of the current $\mathrm{Im}(\bar U U')$ is $-k^2\mathrm{Im}(z)b|U|^2$. A purely outgoing solution would increase that current. Thus $a$ has no zero on the closed upper half-plane and $|T|\le1$ there. Take the branch $h=i\log a$ vanishing at zero. This analytic function has nonnegative imaginary part and continues locally across each real point. Its boundary measure is $\ell(x)dx/\pi$, with no singular part by local analytic continuation. The growth estimate gives $`\mathrm{Im}\,h(iy)/y\to0`$ at infinity. The Herglotz representation therefore has no linear coefficient. Subtract its value at zero and take boundary real parts for the phase. The imaginary part at $iy$ divided by $y$ increases to the first integral divided by $\pi$ as $y$ decreases to zero. It also tends to $A$ by the derivative. The point $x=0$ causes no divergence since $\ell(x)=O(x^2)$.

Nonzero loading cannot be reflectionless throughout an open interval. Indeed $\ell$ is real analytic on the entire real line, so that interval would force it to vanish everywhere, contradicting the first identity. This result does not place a useful lower bound on the reflection in every small accessible window. The formal negative loading side can include evanescent regions unavailable to a physical clock.

## 2. What a limited scan can rule out

At distinct transparent settings $q_i$ form a matrix with diagonal $\varphi'(q_i)$ and off-diagonal $(\varphi(q_i)-\varphi(q_j))/(q_i-q_j)$. The representation above identifies this as the Gram matrix for $1/(x-q_i)$ in the measure $\ell(x)dx/\pi$. At each transparent setting $\ell$ vanishes at least quadratically, so the diagonal follows by the same imaginary-axis limit. For $A>0$ it is strictly positive definite. A nonzero combination of these rational functions cannot vanish on an open interval with positive density. In particular

$$
 \varphi(q)^2 < q^2 A\varphi'(q)
$$

at a second transparent setting $q\ne0$. Use the unwrapped phase including all turns. If transmission is measured on any real subset, subtract the Gram integral over it. The remainder must still be positive semidefinite. [The two-point minor](ProbeClock.lean) is one algebraic test of that claim.

## 3. Why the finite-wave formula can never be exact on a continuum

For this finite scattering problem the real-axis phase exponential squared equals $`a^\#/a`$ with $`a^\#(z)=\overline{a(\bar z)}`$. Hence the exponential of twice the connected phase for four linearly scaled loads is meromorphic and regular at every real point. The sign reversal for conjugate waves inverts the quotient. [The square-root target](Rigidity.md) has a logarithmically divergent phase derivative at the analytic continuation threshold. These cannot agree on an open interval of the common strength, at any fixed finite $k$. [The narrow interval at the nominal scale](Spectrum.md) is consistent with this obstruction.

The scattering ratio describes asymptotic boundary data. It is generally meromorphic. A finite-time unitary overlap in Rigidity has different analyticity and a different resource bound. Identifying a transmitted conditional wave with an unconditional clean return would lose that distinction.
