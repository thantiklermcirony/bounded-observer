[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R133/Floor/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can a single unread record select the kinetic law?

**Daniel John Murray · Bounded Observer R133 · A conditional equivalence**

[Proof of the recurrence step](Walk.md) · [Finite tests](Finite.md) · [Lean](../../../../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean) · [Dependency report](../../../../papers/signal-2026-12-25/Inside-R133/Floor/Floor-log.txt) · [Calculations](../../../../papers/signal-2026-12-25/Inside-R133/Floor/check.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R133/Floor/check.txt)

R132 assumed that a second identical record never adds more mean charge than the first. Here one can replace that comparison with a test of **one** record. There is a trade. The new reader can vary the shape and strength of its response. The test uses no spatial coordinates, lengths, dispersion formula, differentiability of the generator or clock model.

## Result

Let $U$ be a unitary mark and $K$ a nonnegative self-adjoint observable. Write $`E[v]=\|K^{1/2}v\|^2`$ with value infinity off the form domain. A fixed lower bound may be subtracted. For one unit vector $\psi$ assume only that every translated launch has finite charge

$$
F_j=E[U^j\psi],\qquad j\in\mathbb Z .
$$

The following are equivalent.

1. The single binary reading below, averaged over offsets with the prescribed preparation weights, never lowers the mean charge for any translate and any positive blur.
2. $F_j=F_0+\ell j+g j^2$ for real $\ell$ and $g\ge0$.

In the forward implication, it suffices to check any sequence of blurs tending to zero and any sequence tending to infinity. The claim is about the charge of the target. Its change can be offset by a supply. The postulate is an empirical choice about the sign of this change. Conservation of total charge by itself cannot decide the sign.

## The experiment

For offset $t$ on a full circle and blur $b>0$ define

```math
C_t=(e^{it}U+e^{-it}U^*)/2,\qquad W_t=(C_t^2+b^2I)^{1/2}.
```

On the input $W_t v$, where $v=U^j\psi$, make a fresh two-state record by the isometry

$$
z\longmapsto |0\rangle C_t W_t^{-1}z+|1\rangle b W_t^{-1}z .
$$

Its two outputs are $C_t v$ and $b v$ before normalization. The sum of the squared operator amplitudes is identity. A phase $\theta$ of $U$ supplies a memory proportional to $(\cos(\theta+t), b)$. Opposite signs can be distinguished through the relative phase. The memory is ignored when measuring charge. This is equivalent to averaging the two opposite unitary phases $(C_t\pm ibI)W_t^{-1}$. They are generally different from $U$ and its inverse.

Prepare normalized $W_t v$ with offset density $`\|W_t v\|^2/(b^2+1/2)`$ relative to uniform circle measure $dt/(2\pi)$. Equivalently draw the offset uniformly and accept a successful filter $W_t/\sqrt{1+b^2}$. Compare identically prepared accepted launches with and without the reading. Acceptance averaged over offsets is $(b^2+1/2)/(1+b^2)$, at least one half. The filter and phase functions are assumed possible. The comparison excludes the expense of preparing the input, discarding failed attempts and resetting the memory.

Write $\langle\cdot\rangle_t$ for uniform averaging. Our entire sign postulate is

$$
\langle E[W_t v]\rangle_t
\ \le\ \langle E[C_t v]\rangle_t + b^2 F_j
=\frac{F_{j+1}+F_{j-1}}4+b^2F_j . \tag{1}
$$

The weights in the preparation are essential for this equation. An average of normalized outcomes with uniform offsets is generally different. The assumption excludes infinite input energy under the specified average.

## Reduce the reading to a statement about integers

Use the Fourier coefficients $c_k(b)$ of $w_b(s)=\sqrt{\cos^2 s+b^2}$. They are real, even and vanish at odd indices. There is an exact identity

$$
\langle E[W_t v]\rangle_t=\sum_{k\in\mathbb Z}|c_k(b)|^2 F_{j+k}.
$$

First cap $K$ spectrally at a finite height. In Hilbert norm the Fourier coefficients of $W_t v$ are $c_k(b)U^k v$ by the unitary spectral calculus. Apply the bounded square root of the capped observable, use vector Parseval and increase the cap by monotone convergence on both sides. This argument does not assume the filter converges in the original energy norm. It works also at zero blur as a statement of extended nonnegative integrals.

Put $A_n(j)=(F_{j+n}+F_{j-n})/2-F_j$ and $G_j=A_1(j)$. Scalar Parseval gives $\sum_k|c_k(b)|^2=b^2+1/2$. Thus (1) becomes

$$
4\sum_{n\ge1}|c_{2n}(b)|^2 A_{2n}(j)\le G_j . \tag{2}
$$

**Weak limit.** Each $A_{2n}(j)\ge-F_j$. The nonconstant Fourier mass is at most $\langle(w_b-b)^2\rangle\le1/(4b^2)$. Hence $G_j\ge-F_j/(2b^2)$. Send $b$ to infinity to conclude $G_j\ge0$. Even this sign is derived.

**Sharp limit.** Nonnegative $G$ makes all $A_m$ nonnegative by summing second differences,

```math
A_m(j)=\sum_{|k|<m}(m-|k|)G_{j+k}.
```

Send $b$ to zero in finite partial sums of (2), then increase the number of terms. Integration of $|\cos s|$ against the even harmonics gives $|c_{2n}(0)|=2/(\pi(4n^2-1))$ for $n\ge1$. We obtain

```math
G_j\ge\sum_{k\in\mathbb Z} p_k G_{j+k},\qquad
p_k=4\sum_{n\ge1}|c_{2n}(0)|^2(2n-|k|)_+ . \tag{3}
```

These weights sum to one. Indeed $`\sum_k(m-|k|)_+=m^2`$ and the squared derivative of $|\cos s|$ has mean $1/2$, so Parseval gives $4\sum_{n\ge1}(2n)^2|c_{2n}(0)|^2=1$. All weights are positive.

The decisive step is that the walk with these weights returns often enough to force **every nonnegative solution of (3) to be constant**. The [proof](Walk.md) includes an explicit lower bound on returns. Thus $G_j=g$ and subtracting $gj^2$ leaves zero second difference, proving the forward implication.

## Converse

For a quadratic sequence $A_n(j)=gn^2$. The left side of (2) becomes $2g\langle |w_b'|^2\rangle$. Because

```math
|w_b'(s)|^2=\sin^2 s\,\frac{\cos^2 s}{b^2+\cos^2 s}\le\sin^2 s,
```

it is at most $g$. The Fourier sum for the input is finite, so (1) holds. This proves the converse for the **specified average**. Positivity at every individual offset is stronger.

## What this buys the programme

R132's rule for two copies of one fixed mark and R133's rule for one adjustable reading are equivalent on a lower-bounded bilateral orbit. R133 uses different physical capabilities. Neither rule follows just from a finite observer or from quantum unitarity. On a bounded nonconstant orbit some first reading **must lower** the target mean. The possibility of doing so has to be tested, even though a compensating supply can keep the total exactly constant.

The same argument can be applied to each direction and launch in the R132 local derivation. On a supplied scalar chart, those additional assumptions bound the interior generator by order two. Nonzero stiffness, space, the clock, matter content and a physical implementation of the filters remain separate questions.
