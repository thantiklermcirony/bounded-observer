[All studies](../../ORDER.md) · [Original source](../../collection/Chronological/Growth.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much memory buys exponential accuracy?

[Guide](README.md) · [Finite-dimensional theorem](Pass.md) · [A matching spin](Spin.md) · [A finite reference](Clock.md)

## 1. Many linear gates

Ask for $\epsilon\le e^{-c\mathcal A}$ with some fixed $c>0$ as normalized area $\mathcal A$ grows. The rate $c$ achieved will depend on the design. Within the [ordered disjoint gate class](Pass.md) we obtain
$$
 \boxed{\displaystyle
 d=\Omega(\mathcal A/\log\mathcal A)\ \text{necessary},\qquad
 d=O(\mathcal A)\ \text{sufficient for some positive rate}.}
$$
Indeed (2) and (4) of that proof imply

```math
 c\mathcal A\le\log32+\lfloor d/2\rfloor
 \log\!\left(d[1025+2560\pi\mathcal A]\right).
```

For $d\le\mathcal A$ this yields the lower bound, and for larger $d$ it already holds.

For sufficiency use [the spin](Spin.md) at $q=1/5$ with $n=\lfloor\mathcal A\rfloor$ and $d=n+1$. Both optical tests pass for all sufficiently large $\mathcal A$. For $|\delta|\le\pi/3$ the one-factor error is at most $1/4$. The chance of at least half wrong, including all ties, is then at most $(\sqrt{3}/2)^n\le e^{-n/8}$ by applying the exponential moment bound with multiplier $3$ per failure. The complementary Gaussian tail contributes at most $2\exp[-\pi^2\mathcal A/(18B_0)]$. Consequently
$$
 \epsilon\le 2e^{-\pi^2\mathcal A/(18B_0)}+e^{-n/8} .
$$
The exact threshold dimension for unrestricted numbers of disjoint linear gates is still separated by a logarithmic factor. In binary units the gap is smaller. If $b=\lceil\log_2 d\rceil$ is the number of qubits of coherent internal space, the best possible leading coefficient of $b/\log_2\mathcal A$ is **one** when asking for some positive exponential rate. Equivalently at area proportional to $\log(1/\epsilon)$ the leading memory requirement is $\log_2\log(1/\epsilon)$ qubits. This counts dimension only, with arbitrary generator spectra, readout and control complexity granted.

## 2. A single linear gate needs dimension proportional to area

For one gate the logarithmic gap can be removed. Standardize its Gaussian result to variance one and means $\pm m$, $m\ge0$. Its actual variance is at least the exterior-noise bound, hence $m^2\le S\le5\pi\mathcal A/2$. Absorb controls into the input and decision. Conditional on coordinate $x$, a pure input vector becomes $e^{-ixH}\psi$. Pair the two Gaussian experiments using the same normal random variable but allow an offset $t$ between the paired coordinates.

Specifically let $p(x)$ be the plus density and $q(x-t)$ the minus density evaluated at $x-t$. The pointwise pair of pure vectors has overlap modulus

```math
 |f(t)|=\left|\sum_j q_j e^{i\lambda_j t}\right|,\qquad q_j=\|\Pi_j\psi\|^2 ,
```

where $\lambda_j,\Pi_j$ are the eigenvalues and projections of the rescaled generator. A binary test has sum of conditional errors at least $1-\sqrt{1-|f(t)|^2}\ge|f(t)|^2/2$. Integrate against the minimum of the two densities. Their overlap mass is $2\Phi(-|2m-t|/2)$. Hence
$$
 \epsilon\ge\tfrac12 \Phi(-|2m-t|/2)|f(t)|^2 . \tag{1}
$$
An initially mixed state is handled by averaging the final uniform bound for pure states.

Put $l=d-1\ge1$. For every $`0<w\le 2m`$ there is a $t$ within $w$ of $2m$ such that
$$
 |f(t)|\ge(w/(2Cm))^l,\qquad C=24e .
$$
To see this set $N=\lceil 2ml/w\rceil$, $s_j=f(2m(1-j/N))$. The sequence is a sum of at most $d$ powers of numbers $z_i$ on the unit circle. Pad to $d$ terms if needed. Multiplying its generating series by $\prod(1-z_i z)$ leaves a polynomial of degree at most $l$ with coefficients bounded by $2^d\max_{0\le j\le l}|s_j|$. The inverse product has degree-$`n`$ coefficient at most $\binom{n+l}{l}$. Using $s_N=1$, $\binom{N+l}{l}\le(e(N+l)/l)^l$, $N+l\le3(2m/w)l$ and $d2^d\le8^l$ gives the claim. This extrapolation also appears in the [clock argument](Clock.md).

When $2m\ge\sqrt l$, take $w=\sqrt l$. Bound $\Phi(-w/2)$ from below by integrating the Gaussian density from $w/2$ to $w/2+1$. Combining with (1) yields
$$
 \epsilon\ \ge\ \frac{\exp[-(\sqrt l/2+1)^2/2]}{2\sqrt{2\pi}}
               \left(\frac{l}{4C^2m^2}\right)^l .
$$
For $2m<\sqrt l$, (1) at $t=0$ suffices, since $f(0)=1$. If $d=o(\mathcal A)$, these lower bounds give $-\log\epsilon=o(\mathcal A)$ by $r\log(1/r)\to0$. The same argument applies on any subsequence with vanishing dimension-to-area ratio. This proves $d=\Omega(\mathcal A)$ for a fixed positive exponential rate with one gate. The spin reaches the order with one gate.

## 3. Which capacity is being counted?

A two-level pointer can record the final answer. It does not follow that two levels suffice to compute the answer in this access model. A nonlinear operation on an entire interval, as in [chapter 15](../Finite-Memory/Threshold.md), uses a different primitive. A [continuous pointer](../Finite-Memory/Pointer.md) has infinite-dimensional intermediate space. A [stationary energy-sector operation](Clock.md) can use the structure of a whole field before emitting an answer. The distinction between the final bit and the physical computation is testable in specified gate models.
