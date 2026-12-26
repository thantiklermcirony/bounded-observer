# One species can write records by changing a phase

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [Field models](Models.md) · [Phase errors](Products.md) · [Lower bounds](Bound.md) · [Local readout](Local.md)

Can one particle leave a bit in many slower readers if there is only one kind of particle? In this model each reader can use an empty packet and a pair of occupied packets as two coherent alternatives. The collision changes the sign between them. The incoming mean count is one particle per reader, even though no branch of a reader contains exactly one.

## 1 · Sharp rapidity threshold

Take the single neutral scalar phase from [the model discussion](Models.md),

```math
 B_a(r)=\frac{\sinh r-ia}{\sinh r+ia}
       =-\exp(iA(r)),\qquad
 A(r)=2\arctan(\sinh r/a),\quad 0<a\le1.
```

Here $r$ is the absolute rapidity difference. Use the product over unordered pairs on each scattering sector as in [Lechner, Eq. 3.25 and Theorem 6.3](https://arxiv.org/pdf/math-ph/0601022#page=35). The bit selects one of two ordered rapidity packets of a single source. Put all rapidities in $[0,R]$, with each reader in a distinct connected interval below both source packets. The readers start independently of the source and each decodes only its own outgoing modes. Use equal priors and include all failures.

For any fixed finite $N\ge1$, at mean count at most one per reader, the probability of any wrong answer can approach zero **if and only if**

$$
 R\ \ge\ R_0=\mathrm{arsinh}(a).
$$

This is an infimum over allowed packets and controls, with no positive minimum width or fixed time budget. For necessity, [Bound §8](Bound.md) applies even with arbitrary particle-number coherence and initially correlated readers. The available averaged phase $`A_*`$ is at most $A(R)$. For any reader of mean count at most one and average error $\epsilon$,

$$
 A(R)\ge \pi/2-\sqrt{\pi^2+4}\sqrt{\epsilon(1-\epsilon)}.
$$

Vanishing joint error requires vanishing marginal errors, so $A(R)\ge\pi/2$. The same necessity holds with only a total mean budget $N$, since some reader has mean at most one.

## 2 · Actual packets at the endpoint

Use the available subinterval $[0,R_0]$ when $R>R_0$. Thus for this construction write $R=R_0$. Reference rapidities are $x=0$ and $y=R$ for the two source choices, with the readers referenced to zero. **No coincident sharp particles are used.** Choose $`0<h<R/4`$. Place the actual source packets strictly inside $(h,2h)$ and $(R-h,R)$, respectively. Place $2N$ separated subintervals inside $(0,h)$, grouping consecutive pairs in disjoint connected reader intervals.

For instance take a smooth function $g$ compactly supported in $(-1,1)$ with $\int |g|^2=1$. In each subinterval use $w^{-1/2}g((u-c)/w)$ in rapidity measure $du$, with center $c$ and half-width $w$ chosen so its closed support fits strictly inside. Do the same for both source alternatives. Orthogonal velocity modes permit the usual Fock occupation notation with normalized symmetric products. For reader $j$ let $|2_j\rangle$ have one particle in each of its two modes. Independently prepare each reader in

$$
 (|0_j\rangle+|2_j\rangle)/\sqrt2 .
$$

Each reader has definite even parity and mean count one. No branch is selected after the collision. In this frame its mean incident energy lies between $m$ and $m\cosh h$ and the single source energy is bounded by $m\cosh R$. This excludes the apparatus.

The reader-reader factors all target $B_a(0)=-1$. This includes the collision within each occupied pair. A pair of occupied readers contributes four factors with target product $+1$. Each collision with the source targets $z_0=-1$ or $z_1=B_a(R)=-i$. Hence the occupied alternative of a reader acquires the target factor

$$
 \lambda_b=-z_b^2,\qquad \lambda_0=-1,\qquad\lambda_1=+1 .
$$

The two ideal output states $(|0_j\rangle+\lambda_b|2_j\rangle)/\sqrt2$ are orthogonal. The source packet is unchanged in this ideal product. At finite width its distribution stays exactly in its original support since the scattering acts by phases. The source bit thus survives even if the detailed packet is distorted.

## 3 · Finite errors, including the other readers

For $r\ge0$, $|B_a'(r)|=A'(r)\le 2/a$. Each reader-reader rapidity difference is at most $h$. Each source-reader difference is within $2h$ of its reference value. Consequently the two uniform error allowances in [Products §1](Products.md) are

$$
 e=2h/a,\qquad f=4h/a .
$$

A branch containing $n$ occupied readers has $n+4\binom n2$ collisions among reader particles and $2n$ with the source. Telescoping their unit-modulus factors and using orthogonality of the occupation branches gives the following norm error for the whole outgoing vector relative to the ideal product,

$$
 \Delta\le (2N^2-N)e+2N f=(4N^2+6N)h/a .
$$

For local incoming preparation error at most $\eta$ in norm and total local readout failure at most $\rho$ on the ideal product, the chance of **any wrong answer**, including an optional source check, is at most

$$
 \left(\sqrt{\rho}+\eta+(4N^2+6N)h/a\right)^2 .
$$

This holds separately for either bit by [Local §6](Local.md). In particular, choose $h$ first so the final term inside parentheses is below $\sqrt{\epsilon}/3$. Then choose early and late finite rooms so the other two terms are each below $\sqrt{\epsilon}/3$. The source alternatives use separate cells within the source room. The local construction prepares the blank superpositions unitarily and reads the signs in mutually spacelike reader rooms. The only operation between preparation and readout is the field dynamics.

A sharper bound for the ideal outgoing mode measurements follows from [Products §2](Products.md). Give a fair answer outside the two sign projections, with no discarded outcomes. Spectator-only phases cancel in each marginal. Summing the marginal errors gives

$$
 p_{\rm any}\le\frac{Nh^2}{4a^2}\left[(4N+6)^2+16(N-1)\right].
$$

This estimates the readings rather than the entire waveform. The ideal source support check adds zero error. To approach this sharper probability locally, first approximate both actual outgoing vectors by a finite code of [Local §1](Local.md). In each occupied cell there is still just one particle. Finite sums of products of one-particle vectors are dense in the tensor product over these disjoint cells. Include the original modes and orthonormalize each enlarged finite list. Both sign projections are now matrices on the reader's enlarged code. Randomize equally between testing the plus projection and testing the complement of the minus projection. This assigns probability one half on leakage. The local effect approximations and the finite-code state approximations can make the additional probability error arbitrarily small for these fixed packets, by contraction and a finite telescoping bound. The preparation error must also be included.

## 4 · Which resource made this possible?

[The two-label construction](Records.md) at one particle per reader has the same threshold. Its source carries an internal label at a common velocity, and its reader interferes two label states at fixed count. Here the source changes rapidity with the bit, and each reader needs a phase reference between zero and two particles. The threshold coincidence concerns these two specified tasks.

If the one-species apparatus discards coherence between particle numbers, [Bound §4](Bound.md) instead gives a quadratic total count cost for many separately readable intervals at fixed accuracy. Conversely the parity constraint in [Bound §7](Bound.md) makes mean count one asymptotically minimal for vanishing error in the pair strategy. These statements concern incident scattering states. The bounded-region implementation can approximate them to arbitrary precision under the stated control assumptions. It does not put a bound on the size or duration of the apparatus and does not establish a mechanism for generating the blank readers spontaneously.
