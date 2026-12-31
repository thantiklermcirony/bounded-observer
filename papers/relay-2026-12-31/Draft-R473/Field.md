# A single finite field with a quiet region

**R473 · [Guide](README.md) · [Numerical matrices](lattice.py) · [Report](lattice.txt) · [Site insertion](turns.py)**

The question left by [R472](../Draft-R472/Index.md) was whether an exactly conserved fourth phase could be reconciled with nonzero handed imbalance. It cannot. Here a single irreducible register has an exactly passive-looking region and a nonzero global imbalance. The construction requires explicit travel links and an input field. It does not derive the spatial stage.

## Geometry of the example

Choose an even $L\ge64$, $N=L^2$. Sites are $(x,y,z)$ modulo $(L,L,N)$. Put $\theta=2\pi/N$. All operators below act on kets. In the uniform version

* $T_1$ advances $x$, multiplying by $\exp(-2\pi i y/L)$ only on the edge from $L-1$ to zero.
* $T_2$ advances $y$, multiplying by $\exp(i\theta(x-L/2))$.
* $T_3$ advances $z$.
* $T_4$ acts onsite by $\exp(i\mu+i\theta(z-z_0))$.

Then $T_2T_1=e^{i\theta}T_1T_2$ also at the boundary, $T_4T_3=e^{i\theta}T_3T_4$ and the two pairs commute across factors. Each pair acts on exactly $N$ states. Starting with an eigenvector of the phase operator, successive shifts produce $N$ distinct eigenvalues and a basis. Consequently the pair is equivalent to the standard shift and clock up to scalar twists.

In the **strip version** keep the $x$ edge and set $T_2$ to plain travel. Set the increments of the phase of $T_4$ to zero except on $w=2m$ consecutive edges of the $z$ circle, where they are $\pm2\pi/w$ with total $2\pi k$ for $k=-1,0,1$. Use $`64\le w<N`$, $w$ divisible by eight. The exterior phase is $\mu$. Other geometric requirements for the arrival experiments appear in [Local](Local.md) and [Turns](Turns.md).

Define

```math
 D_j=\tfrac12(I+\Gamma_j)\otimes T_j+\tfrac12(I-\Gamma_j)\otimes T_j^\dagger,\quad
 K=\chi(3I-\sum_jD_j),\qquad \nu=-\tfrac12\mathrm{Tr}\,\mathrm{sgn}(K)
```

using the four-spin conventions of [R472](../Draft-R472/Walk.md). The trace is unnormalized. The result is
$$
 \boxed{|\nu|=|k|,\qquad \min|\mathrm{eig}(K)|^2
 \ \ge\ 1-10(\sin(\pi/L)+\sin(\pi/w))>0.}
$$
The two full turns give opposite signs. Every allowed strip profile has the same six local unsigned loop costs at each site. The sign of a phase increment drops out of the real part of a loop. The two potentially nonzero costs are those of pairs $(1,2)$ and $(3,4)$.

All these strip examples are irreducible. The first shift raised to $L$ identifies $y$. The commutator loop of the first pair identifies a single boundary column, and its translates identify $x$. The nonidentity locations of the last pair's loop are one proper cyclic interval. All its translates distinguish every $z$ since a single proper interval has no smaller translational period. These commuting diagonal tests produce every site projection. The connected shifts then give all matrix units. There is no separate component carrying the index out of reach.

## A uniform gap

Write $`C_j=\mathrm{Re}\,T_j`$, $`S_j=\mathrm{Im}\,T_j`$, $A_j=I-C_j$, $B=-I+\sum A_j$ and $`c_{jk}=\|[T_j,T_k]\|_{\rm op}`$. With $\alpha_j=-i\chi\Gamma_j$, the operator $K$ is $\chi B+\sum\alpha_j S_j$. Its square has scalar spin part

```math
 B^2+\sum S_j^2=I+\sum_{j<k}(A_j A_k+A_k A_j).
```

Since $2A_j=(I-T_j)^\dagger(I-T_j)$, the product $A_jA_k$ differs from the positive sandwich $(I-T_j)^\dagger A_k(I-T_j)/2$ by norm at most $c_{jk}$. This uses $`\|[T_j,C_k]\|\le c_{jk}`$, since taking either unitary inverse leaves the commutator norm unchanged. The remaining spin terms contain at most three commutators per pair, one of the two imaginary parts and two mixing real and imaginary parts. Each contributes at most $c_{jk}$. Hence

```math
 K^2\succeq (1-5\sum_{j<k}c_{jk})I .
```

For the strip, $c_{12}=2\sin(\pi/L)$ and $c_{34}=2\sin(\pi/w)$. The lower bound is positive even at $L=w=64$, since $\sin t\le t$ and $20\pi/64<1$. For the first pair continuously turn the phase on $T_2$ from zero up to the uniform version. The ordinary edge increments interpolate from zero to $\theta$, and the boundary increment from $2\pi/L$ to $\theta$. For the second pair interpolate the real increments to the constant $2\pi k/N$ while preserving their sum. No bound worsens. The additive phase can be changed freely. The gap stays open, so inertia is unchanged.

At $k=0$ the fourth link becomes scalar. The [R472 fourth-link bound](../Draft-R472/Index.md) gives zero index. At $k=-1$ one may use the inverse of the positive fourth link. Conjugation by $i\Gamma_1\Gamma_2\Gamma_3$ relates the two kernels by an overall minus sign after inversion. It remains to prove a unit of index for two positive uniform pairs.

## Why the integer is one at finite size

We give the size argument because a limiting density alone would not certify this finite count. Temporarily let the two uniform pairs have independent sizes $M,P\ge64$. The same estimate guarantees a gap since the sum of the two sine terms is at most $2\pi/64$.

**Changing a size by one.** Append a stationary site to the first cyclic shift and duplicate the diagonal phase at site zero. The added block, tensored with the second factor, has index zero by the R472 bound with the scalar label designated fourth. Left multiply the extended shift by a continuous path from identity to the swap of the two output rows with identical phase. For instance rotate the antisymmetric direction by $\pi$. The row operation commutes with the diagonal, preserving the commutator norm throughout. The new shift has a single cycle of length $M+1$. Redistribute the old phase spacings, including a zero spacing at the duplicate, linearly to $2\pi/(M+1)$. No spacing exceeds $2\pi/M$. Thus the gap never closes. The same argument works on the other pair. Twists can always be adjusted continuously. This proves constancy of the integer for all $M,P\ge64$.

**Evaluation for large sizes.** Use the [finite-symbol argument in R472](../Draft-R472/Sharp.md). Here are the changes needed to allow a large first factor. For a cyclic shift and a half-offset phase clock of size $M$, define
$$
 h_M(t)=X\otimes S_1+Y\otimes S_2+Z\otimes((1+t)I-C_1-C_2)
$$
with the Pauli matrices $X,Y,Z$. A cyclic rotation of the Pauli axes sends the coefficients of $h_M(0)$ to the order $(Y,Z,X)$. This is exactly the quantization of the last two-state symbol of R472, with diagonal $\pm\sin l$ and upper entry $1-\cos l-e^{ik'}$. Its signature is $-2$ for all sufficiently large multiples of four by the two-unmatched-state proof there. The kernels at $t=2,4$ have $M$ positive and $M$ negative signs by the strictly definite opposite diagonal blocks.

Now fix **one** such $M$. In the second factor use the symbol
$$
 X\otimes h_M(2-\cos k'-\cos l)+Y\otimes I_{2M}\sin k'+Z\otimes I_{2M}\sin l .
$$
It agrees with the target kernel up to spin frame and overall sign by the same five matrices as in R472. At $0,2,4$ the inertia of $h_M(t)$ matches $\mathrm{diag}(-I_M,I_{M-1},t-1)$. Deform the three values through nonsingular Hermitian matrices, interpolate their changes quadratically in $t$, then deform linearly to that diagonal function holding those values fixed. Squaring the symbol leaves a gap because the two sines can vanish together only at these three values of $t$. The constant channels have zero signature. The single variable channel is again the last two-state symbol. The compact-path inverse estimate and endpoint pairing in R472 apply at this fixed $M$ and all sufficiently large multiples $P$ of four. Thus $|\nu|=1$ for one such pair. The site insertion argument transfers the integer to **every** $M,P\ge64$, without requiring a uniform rate for the symbol approximation. This proves the boxed claim.

The overlap construction itself and nonzero indices in reduced matrix gauge models predate this project. See [Neuberger](https://arxiv.org/abs/hep-lat/9801031), [Adams](https://arxiv.org/abs/hep-lat/0109019) and [Inagaki, Kikukawa and Suzuki](https://arxiv.org/abs/hep-lat/0309067). The calculations here concern a particular family and the cost of observing it.

## How the controls relate to time

Use the full [R472 step](../Draft-R472/Walk.md) with route reflection $R$ and involution $S=\mathrm{diag}(\chi,-\chi D_1,\ldots,-\chi D_4)$. One tick is $U=e^{-i\pi/3}e^{-i\pi R/4}e^{i\pi S/4}$. With arbitrary onsite control of spin and routes, remove the first two factors after each of two ticks. Their corrected product is $iS$. Prepare the appropriate spin eigenspace of $\Gamma_j$ on each requested route and undo its known spin action afterwards. The parked route implements an idle. This realizes a coherent query in two controlled ticks.

The lower bounds on the required number of queries also bound the number of ticks under the same access conditions. Indeed $e^{i\pi S/4}=(I+iS)/\sqrt2$ expands into histories with at most one call per tick and is unitary for every interpolation phase. Thus the probability and degree argument applies directly to a controlled tick sequence. This does not assert a deterministic one-query synthesis of that linear combination. The time for an observer with these controls is bracketed between the necessary query count and twice the sufficient count. No guarantee follows for an observer seeing only uncontrolled ticks.

[Small uniform matrices](lattice.txt) check both orientations and a passive control. Their sizes lie outside the conservative analytical gap estimate. These are numerical checks. The separate small strip example checks propagation alone.
