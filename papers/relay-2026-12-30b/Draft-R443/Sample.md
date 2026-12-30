# A finite list works for all starts

**Daniel John Murray · Bounded Observer R443 · Written proof for review**

[Guide](README.md) · [Rate theorem](Main.md) · [Device](Room.md) · [Finite variance proof](Sample.lean)

Suppose the reference statistics are an average over a finite distribution of scripts, each defining a physical operation on the laboratory including its visible flag. A script specifies all visits, independently of which experiment the observer will select. No independence between successive letters of a script is required here. Let $N$ be the horizon, $D$ the maximum working dimension, $Q=(N+1)D$ the maximum terminal dimension and $J$ the number of designs. For error $0<\delta<1$ take a uniform list, repetitions allowed, of length
$$
 L=\left\lceil\delta^{-2}\big(4Q+8(2D\ln9+\ln(JN)+1)\big)\right\rceil .
$$
There exists such a list giving error at most $\delta$ simultaneously for all designs, all starting states, all stopping visits and all final binary effects.

## One input first

Sample scripts independently according to the target distribution at design time. Fix a design, pure input and terminal visit. Let $Y$ be the accessible density matrix produced by one draw and $\bar Y$ the empirical average over the $L$ draws. In the real Hilbert space of Hermitian matrices, with Hilbert–Schmidt norm, the centered cross terms vanish. Hence

```math
 \mathbb E\|\bar Y-\mathbb E Y\|_2^2
 =L^{-1}(\mathbb E\|Y\|_2^2-\|\mathbb E Y\|_2^2)\le1/L .
```

[Sample.lean](Sample.lean) checks this finite averaging calculation. By Cauchy–Schwarz, the expected trace distance is at most $\tfrac12\sqrt{Q/L}\le\delta/4$.

Changing one draw changes the distance by at most $1/L$. Reveal the draws one at a time and take conditional means of the distance. Given the previous draws, each successive difference is centered and confined to an interval of width at most $1/L$, because the remaining draws can be matched term by term. For a centered variable of width $w$, its log moment generating function at real $t$ is at most $t^2w^2/8$. Indeed its value and derivative at zero vanish, and its second derivative is a tilted variance bounded by $w^2/4$ by comparison with the interval midpoint. Multiplying conditional bounds gives at most $\exp(t^2/(8L))$ for the exponential moment of the deviation. Optimizing the exponential tail gives $\exp(-2L u^2)$ for an upward deviation of $u$. Use $u=\delta/4$.

## One list for all inputs

Take a $1/4$-net on the unit vectors in each working laboratory. Disjoint open balls of radius $1/8$ about separated centers fit in a ball of radius $9/8$, so a maximal separated set has at most $9^{2D}$ points. The union bound over designs, ticks and net points is at most

```math
 JN\,9^{2D}\exp(-L\delta^2/8)<1 .
```

Fix a successful list. For each terminal effect the difference of its two pullbacks is a Hermitian matrix $B$ on the working input space. Its quadratic form on the net has absolute value at most $\delta/2$. An extremal unit eigenvector is within $1/4$ of a net point, so $`\|B\|_\infty\le\delta/2+\|B\|_\infty/2`$. Thus the discrepancy is at most $\delta$ on all density matrices. No union bound on terminal effects is needed.

The geometry used for this estimate is the Hilbert norm on amplitudes. No spatial coordinates are required. A large description cost for the script table, the controls or an arbitrary terminal effect is allowed. These costs would matter in an experiment with an explicit gate or energy budget.
