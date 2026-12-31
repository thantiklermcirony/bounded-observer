# One estimate for every final reserve

**R494 · [Decision model](Turns.md) · [Exact optimizer](Rate.md) · [Checks](reserve.py) · [Output](reserve.txt)**

Write $S_N(R)$ for the optimal sum of contrasts with initial weight one and final coherence at least $R$. This [constraint](Turns.md) is equivalent in optimal value to requiring final trace distance at most $(1-R)/2$ from the balanced pure initial qubit. For $N\ge1$ and $0\le R<1$ put
$$
 K=5/4,\qquad a=(1-R^2)/N,\qquad b=R^2/a.
$$
Then with an absolute implicit constant,

```math
 S_N(R)^2=N(1-R^2)-K(1-R^2)\log\!\left(1+\frac{N}{1+b}\right)
 +O\!\left(\frac{1-R^2}{1+b}\right).
```

For $R=0$ the logarithm grows with $N$. For fixed $`0<R<1`$ the logarithm tends to $\log(1/R^2)$ with error $O_R(N^{-1})$. The transition occurs on the scale $R\sim N^{-1/2}$. The endpoint $R=1$ gives zero contrast exactly.

## Upper bound

For any allowed trial ratio $L\le\lambda\le1$ write $y=\sqrt{1-\lambda^2}$, $u=\sqrt{1-Ky^2}$, so $F(\lambda)=yu$. For continuation value $t$ the exact deficit is
$$
 B=t^2+1-(t\lambda+yu)^2=Ky^2+(ty-\lambda u)^2.
$$
Completing the square gives $(t^2+K)B\ge K\lambda^2 u^2\ge K[1-(1+K)y^2]$. Since $Ky^2\le B$, this yields $B\ge K/(t^2+1+2K)$. The same bound holds at the maximizing ratio. Therefore $T^j(z)^2\le z^2+j$ for the iterated [one-step optimizer](Rate.md). Summing the individual deficits improves this to
$$
 T^N(z)^2\le z^2+N-K\sum_{j=0}^{N-1}(z^2+j+1+2K)^{-1}.
$$
Take terminal value $z=\sqrt b$. Since $S_N(R)\le T^N(z)-zR$, use the tangent line upper bound for the square root at $b+N$ and subtract $zR$. As $\sqrt{b+N}=1/\sqrt a$, the result is $\sqrt a(N-KH/2)$ with $H$ the displayed sum. By integral comparison,
$$
 H=\log(1+N/(1+b))+O(1/(1+b)).
$$
The fixed shift by $2K$ changes the sum by at most a constant times $\sum_{j=0}^{N-1}(1+b+j)^{-2}=O(1/(1+b))$.

## Lower bound

Spend squared coherence uniformly, $W_j^2=1-ja$. In reverse time $k=N-j+1$ the reward divided by $\sqrt a$ is $\sqrt{1-K/(b+k)}$ whenever $b+k\ge2K$. Otherwise use the plateau setting and then reduce the coherence to the prescribed weight by a random diagonal phase with the coin discarded. On that short interval the normalized gain is $\sqrt{b+k}/\sqrt5$. In both cases the normalized gain is
$$
 1-\frac{K}{2(b+k)}+O((b+k)^{-2}).
$$
The error estimate is uniform by Taylor on $K/(b+k)\le1/2$ and boundedness on $1\le b+k<2K$. Summing gives a matching lower estimate. Together these yield
$$
 S_N(R)=\sqrt a\left[N-\tfrac K2\log(1+N/(1+b))+O((1+b)^{-1})\right].
$$
Squaring proves the claim since $\log^2(1+x)\le x$ on $x\ge0$, as is seen by differentiating $\sqrt{x}-\log(1+x)$.
