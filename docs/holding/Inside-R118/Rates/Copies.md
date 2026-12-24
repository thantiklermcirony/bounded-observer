[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Rates/Copies.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What if the clock stays small and the signal grows?

[Width limit](Sharp.md) · [Finite optimization](Finite.md) · [Exact sums](../../../../papers/records-2026-12-25/Inside-R118/Rates/copies.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Rates/copies.txt)

Take $N$ independent preparations with the **same** unknown sign, either all $(|0\rangle+|1\rangle)/\sqrt2$ or all $(|0\rangle-|1\rangle)/\sqrt2$, at unit energy gap. Keep the negative input exactly unchanged. For the positive input return the whole state and change the label from $\alpha$ to $\beta$, with overlap $0\le\lambda<1$. The observer receives genuine copies from the preparation. No cloning operation is assumed.

The signal energy distribution is $p_i=2^{-N}\binom Ni$ and the cross amplitudes are $c_i=(-1)^i p_i$. Only one vector per occupied signal energy is needed, even though many histories have the same sum.

## 1. The two limits

* At fixed $N$, $(1-X)^N/2^N$ has a zero of order $N$ at $X=1$. Therefore $k=N$ and $|a|=2^{-N}$ in the [width theorem](README.md). With clock width $W\to\infty$, optimal error is asymptotic to $(1-\lambda)^2 C_N/(4^N W^{2N})$.
* Hold $M=\lfloor W\rfloor\ge1$ fixed and let $N$ grow instead. The optimal selective error obeys

```math
            \boxed{\epsilon_{N,M}\ \sim\ \frac{(1-\lambda)^2}{\binom{N+M}{M}}
                     \ \sim\ (1-\lambda)^2\,\frac{M!}{N^M}.}
```

* For $M=0$ the error is $1-\lambda^2$ regardless of $N$. Every populated total energy has parallel input vectors, so exact remote return forces the near vector to be the input with the same waste in that sector. Doing nothing achieves the bound.

The asymptotics are separate. They make no uniform assertion when $M,N$ both vary.

## 2. Reduction to one ladder

Split arbitrary real clock energies into classes modulo the unit gap. Initial joint sectors in different classes never meet. Projecting on the desired near signal, whose energies are integers, sums fidelities over orthogonal waste classes. Exact return on the remote signal holds separately in every positive-weight class. Indeed its output product projects into the same classes of the waste, with norms fixed by the input weights. Thus the overall near error is an average of errors with clock support in one class at a time. Each class fits, after a shift, in $0,\ldots,M$. Conversely this ladder is allowed. The argument permits arbitrary stationary offsets and includes all time-coherent auxiliaries in the original width.

## 3. A polynomial that tests every placement

Let $T=N+M$. Use the Krawtchouk polynomial
$$
 K_j^T(n)=[x^j] (1-x)^n(1+x)^{T-n}.
$$
For $T$ independent fair bits with $n$ ones, it is the sum over $j$-element subsets of the product of the signs on that subset. Distinct subset products are orthogonal in expectation. Thus the second moment is $\binom Tj$. Complementing each subset gives $K_N^T(n)=(-1)^n K_M^T(n)$.

Hold the last $M$ bits fixed with $u$ ones, and let $X$ be the number of ones in the first $N$ fair bits. For $Q=K_N^T$,
$$
 \mathbb E[(-1)^X Q(X+u)]=1,\qquad
 \mathbb E[Q(X+u)^2]=\sum_{\ell=0}^{\min(N,M)}
     \binom N\ell [K_\ell^M(u)]^2
 \le B_{N,M}:=\sum_\ell\binom N\ell\binom M\ell^2 .
$$
Only the product of all first $N$ signs survives in the first identity. The second groups the subsets by the number of fixed bits used. The first equality also holds for any integer $u$ by polynomial continuation of the shift identity, or by taking a degree-$`N`$ finite difference. Only $0\le u\le M$ is needed for $r,h$ in the exact-remote calculation.

Apply [the energy identity](README.md) with $f=Q$. Its left side is $|1-\lambda\sum h_u|\ge1-\lambda$. The bound on the second moment is independent of the initial clock weights. Consequently $\epsilon_{N,M}\ge(1-\lambda)^2/B_{N,M}$. At fixed $M$, $B_{N,M}\sim N^M/M!$.

## 4. A clock attaining the leading coefficient

Use the coherent clock with probabilities $2^{-M}\binom Mj$. At total energy $n$ the conditional signed overlap is $Q(n)/\binom TN$, by averaging the sign product on the first $N$ bits over all strings with $n$ ones. Set $x$ equal to its absolute value. Under the fair binomial law on the total,
$$
 \mathbb E x^2=\binom TM^{-1},\qquad \mathbb E x^4=O_M(T^{-2M}).
$$
For the fourth moment, use the complementary subsets of size $M$. A nonzero product of four averaged terms in expectation uses at most $2M$ distinct bit indices, since each index must occur an even number of times. There are $O_M(T^{2M})$ such choices before dividing by $\binom TM^4$.

From the sector rotations $1-L(x)=(1-\lambda)^2 x^2/2+O_\lambda(x^4)$ with bounded remainder ratio up to 1. The near error is at most $1-(\mathbb E L(x))^2$. The leading upper coefficient therefore matches the lower bound for every fixed $M\ge1$. [Exact checks](../../../../papers/records-2026-12-25/Inside-R118/Rates/copies.txt) compare both bounds. The signal copies carry energy and require joint access. Treating them as costless to create would be a different physical claim.
