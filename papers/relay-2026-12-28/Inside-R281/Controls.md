# What changes when we restrict the hardware?

[Overview](README.md) · [Repeated contact](Collision.md) · [Five recorded sectors](Filter.md) · [Verification](Checks.md)

Different allowed operations lead to different minima. The timing test charges an integrated operator norm on one active two-particle sector. The next two models charge sums of absolute phase angles and impose different restrictions on the one-body frame.

## 1 · A repeated contact built from two product phases

At certain Bell release the two single-particle actions in [the repeated model](Collision.md) must be swaps up to phases. Move all one-body gates to the beginning by conjugating the paid projectors. Each such projector remains a product in the low and high factors. After the net swap the input is $s=|00\rangle$. The desired full-bank column is a Bell ray in the span of $01,10$. A diagonal change of coordinates fixing $s$ sets the target to $t=(|01\rangle+|10\rangle)/\sqrt2$. Only the representation of the rays changes. Allow no additional net one-body action.

A pulse is $I+(e^{i\theta}-1)|p\rangle\langle p|$ with a freely chosen unit product vector $p$. One pulse cannot suffice because the reshaped difference $s-t$ has rank two. Two can. For principal angles of either sign the exact minimum total **per contact** with two pulses is

```math
 \pi+2\arctan\left(\frac{30+\sqrt3}{39\sqrt{9+4\sqrt3}}\right)
 \simeq 1.128032190542\,\pi .
```

The attaining angles in units of $\pi$ are $-0.346024142906$ and $+0.782008047635$. With positive phases alone a construction costs $`1.353323277217\,\pi`$. Its optimality is open. This result does not cover more than two paid pulses.

**Proof route.** For an intermediate unit vector $x$ the two differences $s-x,t-x$ must be nonzero rank-one matrices. They also suffice, as each difference fixes the projector and normalization fixes a unit-modulus phase. Put $a=\langle s,s-x\rangle$ and $b=\langle t,t-x\rangle$. Their real parts are positive. The total angle is $2\pi-2(|\arg a|+|\arg b|)$. Eliminating the rank-one constraints leaves

$$
 F+|Q|=0,\quad
 F=|1-a|^2+|1-b|^2+|b-1/2|^2-1,\quad Q=2a(b-1/2)+(1-b)^2 .
$$

Write $k=(30+\sqrt3)/39$ and $L=\sqrt{9+4\sqrt3}$. For both $z=ab$ and $z=a\bar b$, [the exact certificate](cost.py) proves $\Re z\ge(k/L)|\Im z|$ by adding a nonpositive linear combination of $F,\Re Q,\Im Q$ on the feasible set to each test polynomial. The resulting quadratic forms have nonnegative elimination pivots, verified over the rational numbers extended by $\sqrt3$. Thus the sum of absolute arguments is at most $\arctan(L/k)$. The same file supplies a saturating point, recovers the product rays and checks the [actual two-gate evolution](cost.txt). This is exact algebra with a numerical circuit replay.

## 2 · Synthesizing the five recorded blocks with free pairing rotations

Here the four output modes are all the quantum modes. A branch starts Gaussian. Allow arbitrary even Gaussian rotations and charge the absolute principal angle for each pulse $\exp(i\theta n_f n_g)$ on two orthogonal orbitals. Allow classical mixtures but no heralding. Let $T=a+b+c+d+r>0$ in the notation of [the filter theorem](Filter.md). Normalize on that ensemble. Set

```math
 h=\frac{2[K(R)-\sqrt{ab}-\sqrt{cd}]_+}{T}.
```

The least possible maximum branch cost and the least possible mean cost both equal $2\arcsin h$. Here each branch cost is a sum over all its pulses. The unit of comparison is the preparation of the final state, with its one-body rotations unrestricted.

[Full proof](phase.py) uses the pure invariant $|2(wz-uv+\det M)|$ on unit vectors. Its value $C$ fixes the Gaussian orbit. The projective distance to the Gaussian orbit is $\arcsin(C)/2$. A paid phase moves the ray by at most $|\theta|/4$ after free phases are removed. A balanced product with one phased entry saturates this bound. Twirling the unmeasured coherences by local number phases reduces the completion to the five diagonal blocks. A Takagi factorization and real rotations equalize the pure invariant at $h$ across a realizing ensemble of at most eight states. Convexity gives the matching mean lower bound.

If instead every initial branch must be a Gaussian energy eigenstate and every operation conserves the specified energy, assume the required initial sector populations are supplied. Only the AB sector needs a paid phase. The minimum maximum cost becomes $2\arcsin(2K/r)$ and the minimum mean cost is $r/T$ times that quantity. Both are zero for $r=0$. Merely asking that the final ensemble be stationary would miss this extra restriction.

The proof builds on [Wootters](https://arxiv.org/abs/quant-ph/9709029), [Uhlmann](https://arxiv.org/abs/quant-ph/9909060), [Oszmaniec, Gutt and Kuś](https://arxiv.org/abs/1406.1577) and the [four-mode normal form of Hebenstreit and colleagues](https://arxiv.org/abs/1905.08584). [Calculation log](phase.txt)

## 3 · Addressing four ports separately

Allow a different energy-selective pulse at each visit to an empty port, with one bank state per integer energy from 0 to 4. The bank starts at 4. A costs 1 and B costs 3. At the second cut through AABB or BBAA all single emissions in the first pair leave the same residual energy. Their futures must be proportional. The AB amplitude matrix has rank at most one.

In each of ABAB, ABBA, BAAB and BABA the first two decisions leave four distinct energies. Every complex middle matrix $M$ and AA probability $a$ with $`a+\|M\|_F^2\le1`$ is attainable. Put the remainder on vacuum. At each cut, histories with the same energy must have proportional future amplitude rows. The first cut has distinct energies. The second has distinct energies in these four orders. At the last cut parity fixes the final bit. Factor backwards by normalizing the future rows, including the signs for reordering fermions. This constructs the pulses. [Derivation and implementation](order.py)

A separate six-mode example keeps all four AB probabilities at $1/4$ and varies a single occupation-dependent phase. Concurrence runs from zero to one as $|\sin(\theta/2)|$. Even perfect population data can miss that change. [Replay](order.txt)
