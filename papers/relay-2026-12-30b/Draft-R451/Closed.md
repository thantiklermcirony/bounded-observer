# Can looking at the record create a false alarm?

**Daniel John Murray · Bounded Observer R451 · 30 December 2026 · Written proof for review**

[Record and notation](Main.md) · [Failure at a revival](Revival.md) · [Numerical test](false.py) · [Output](false.txt)

Even if the first read is reliable, it changes the state seen by the next reader. We bound the probability of **any** false light over an arbitrary finite sequence of ideal reads of the flag, uniformly in their times and number on a unit interval. Its order in detector size can be attained. The proof relies on the spread of detector frequencies.

## 1 · Setup and bound

Work on the invariant pointer space in [Main.md](Main.md). Write $P=|u\rangle\langle u|$ for a blank read and $Q=I-P$ for a lit read. Tensor with identities on port and private systems. The closed device has total generator $C+H$, with $C$ diagonal in the port sign and $C_+u=0$. The centered $H$ acts on port and private system only, with $`\|H\|\le K`$. The initial state has plus sign and blank pointer. Purify the private start if necessary. No independent Poisson flips occur.

Let $\omega$ be an eigenvalue of $C_-$ drawn from its spectral distribution at $u$. Assume $\omega\ge a>0$. Put $\mu=\mathbb E\omega$, $`V^2=\mathrm{Var}\,\omega`$, $r(t)=\mathbb E e^{-i\omega t}$. Suppose that on $0\le t\le1$,

```math
 1-|r(t)|\ge c\min(1,V^2t^2),\qquad 0<c\le1. \tag{1}
```

Then the probability that at least one observer reads lit satisfies
$$
 \boxed{P_{\rm any}\le 2(4+4/c)K^2(1+K)/a.} \tag{2}
$$

A blank branch is an unnormalized vector propagated by the joint unitary and projected by $P$ at each read. Its final squared norm is the probability that every read was blank. This suffices also for adaptive choices of read times based only on previous outcomes. Follow the unique branch on which every result was blank. Additional interventions on the port or pointer are outside the claim.

For the triangular law, $\omega=a+\pi(X+Y)$ with independent uniforms on $0,\ldots,M-1$, $M\ge2$. Then $V^2=\pi^2(M^2-1)/6$ and $|r(t)|=\mathbb E\cos(\pi(X-Y)t)$. At $t\le1/M$, use $1-\cos x\ge2x^2/\pi^2$ for $|x|\le\pi$. This gives $1-|r(t)|\ge2V^2t^2/\pi^2$. For $1/M\le t\le1$, the Fourier formula gives $|r(t)|\le[M\sin(\pi/(2M))]^{-2}\le1/2$ by concavity of sine on $[0,\pi/4]$. Thus $c=2/\pi^2$ works.

## 2 · Why errors at many reads need not add up

Consider the forced equation on pointer and private system,
$$
 i\dot z=C_-z+u\otimes y(t),\qquad z(0)=0,
$$
with projection onto $u$ at every blank read. For constant $y$ write $z=u\otimes\eta$ at a read. After elapsed time $t$ the next projection gives
$$
 \eta'=r(t)\eta+b(t)y,\quad b(t)=\mathbb E g_t(\omega),\quad
 g_t(\omega)=(e^{-i\omega t}-1)/\omega .
$$
The part that could accumulate is controlled by the same quantity that damps the previous response.

Indeed, $g_t=-i\int_0^t e^{-i\omega s}ds$ is $t^2/2$-Lipschitz in $\omega$. Therefore
$$
 \left|b(t)-\frac{r(t)-1}{\mu}\right|
 =\left|\mathbb E[(1-\omega/\mu)(g_t(\omega)-g_t(\mu))]\right|
 \le \frac{V^2t^2}{2\mu}.
$$
A direct absolute bound on the left side is $4/a$. Using (1), the smaller bound is at most $4(1-|r|)/(ca)$. Thus $\eta+y/\mu$ evolves by multiplication by $r$ plus an error of norm at most $`(1-|r|)4\|y\|/(ca)`$. Starting from $\eta=0$, induction bounds the shifted norm by $`4\|y\|/(ca)`$ at all reads. Between reads the additional driven response has norm at most $`2\|y\|/a`$ by spectral calculus. Hence the whole solution satisfies

```math
 \sup_t\|z(t)\|\le(4+4/c)\|y\|/a .
```

The same estimate holds for a constant drive started at any intermediate time with zero initial response. For a differentiable $y(t)$, superpose the initial drive and the step drives $y'(s)ds$ starting at $s$. Linearity of projections and evolution gives the same estimate with $`\|y\|`$ replaced by $`\|y(0)\|+\int_0^1\|y'(s)\|ds`$.

## 3 · Return to the full device

Use sign blocks of $H$ and put $x(t)=e^{-iH_{++}t}x(0)$ for the unit private launch. Set $y=H_{-+}x$. Its initial norm is at most $K$ and its derivative norm at most $K^2$. Compare the exact unnormalized blank branch with
$$
 |+\rangle\otimes u\otimes x(t)+|-\rangle\otimes z(t).
$$

Its norm is at least one since $x$ stays normalized. Its only differential residual is the omitted action of $H$ on the minus component, of norm at most $`K\|z(t)\|`$. The comparison satisfies the same projections at all reads. Variation of constants between reads and contraction at each projection bound the vector error at the end by
$$
 D=(4+4/c)K^2(1+K)/a.
$$
Thus the probability of every blank is at least $`(1-D)_+^2`$. Taking the complement gives (2). This proof allows the read count to grow arbitrarily rapidly with the parameters. It makes no assumption that the reads preserve energy.

## 4 · A sequence costing order $1/M$

At fixed $K>0$ set $a=M$ and use the triangular law. Take no hidden system and $H$ equal to $K$ times the exchange of the port signs. The following lower bound explains the difference between one and many reads. Choose $`0<T<1`$, inspect at $T$, then every $1/M$ through time 1, stopping at the last such time. The probability of any light is bounded below by a positive constant times $1/M$ for all sufficiently large $M$.

Indeed, consider any unit blank start $(\alpha,\beta)\otimes u$ in sign coordinates at the beginning of one short step. Let $\kappa=K/M$ and write $w=\omega/M$. Up to a vector error of norm $O(\kappa^2)$, the minus part projected onto lit is
$$
 Q\left[\beta e^{-iw}+\kappa\alpha\frac{e^{-iw}-1}{w}\right]u ,
$$
where $w$ denotes the diagonal scaled energies. This follows by expanding the evolution once in the bounded interaction in scaled time one. The zero-order plus evolution fixes $u$. The remainder is uniform by the unitary perturbation expansion.

In the limit, $w$ has the law of $1+\pi(X'+Y')$ with independent continuous uniform variables on $[0,1]$. The displayed functions after subtraction of their means are linearly independent in this distribution. A linear relation modulo a constant would hold on an interval and therefore everywhere by analyticity. Evaluating at nonzero multiples of $2\pi$ and at odd multiples of $\pi$ forces both coefficients to vanish. Their two by two Gram matrix is positive definite. Its finite-grid versions converge entrywise by Riemann sums and have smallest eigenvalue bounded away from zero for large $M$.

Thus the leading vector has norm at least $c_0\sqrt{|\beta|^2+\kappa^2|\alpha|^2}\ge c_0\kappa$ for large $M$ and some fixed $c_0>0$. The remainder cannot cancel more than half of this. Each conditional probability of light is at least $c_0^2\kappa^2/4$. The probability of all blanks is at most $(1-c_0^2\kappa^2/4)^{\lfloor M(1-T)\rfloor}$. This proves the order claim. In contrast, the [single observation bound](../Draft-R450/Main.md) costs at most $4K^2/M^2$.

The bound for the triangular detector and the [two-frequency failure](Revival.md) describe the same readout protocol class. They separate spectra that disperse the record across many times from spectra that refocus at exactly the wrong times. A real measuring device has its own dynamics. The bounds do not certify an apparatus whose readout drives the port or changes the hidden source directly.
