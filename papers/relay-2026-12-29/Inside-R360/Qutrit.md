# Three questions on three levels

**R360 · Upper bound for the late table $(7/10)I_3$**

One pair of three-level systems suffices at action
$\arccos(2221/2500)=0.476948304\ldots$. The construction supplies no shared random seed.

Put $q=7/10$, $c=2221/2500$ and let $A>B$ be the roots of

```math
X^2-\sqrt{17/40}\,X+7/120=0 .
```

For $s$ between $7/20$ and $9/25$, define

$$
r=\sqrt{1-c^2-s^2},\qquad
w=B/s,\qquad z=\frac{A-r(1-w)}{c-r},\qquad v=1-w-z .
$$

These are positive weights $z,v,w$ summing to one. Indeed $`r<0.3<A`$ and $c(1-w)>0.61>A$ throughout. Choose $s$ so that

$$
f(s)=c^2z+r^2v+s^2w-1/2=(c+r)A-cr(1-B/s)+sB-1/2=0 .
$$

This is possible by continuity. At $7/20$ the expression exceeds $0.00019$ and at $9/25$ it is below $-0.000005$. The [rational check](qutrit.py) bounds the square roots at both endpoints by integer squaring.

Prepare $c|00\rangle+r|11\rangle+s|22\rangle$ by a rotation between $|00\rangle$ and the normalized combination of the two remaining terms. Let $\omega=\exp(2\pi i/3)$. Alice uses

$$
u_j=(\sqrt z,\sqrt v,\omega^j\sqrt w)^T,\qquad
A_j=I-2u_ju_j^\dagger \quad (j=0,1,2).
$$

Bob uses the entrywise conjugates. These are Hermitian involutions. Each rank-one outcome occurs with probability $1/2$ by $f(s)=0$. With $R=\mathrm{diag}(c,r,s)$, the joint rank-one probability is $|u_i^\dagger R u_j|^2=|A+B\omega^{j-i}|^2$. Hence the sign correlation is

```math
4|A+B\omega^{j-i}|^2-1=
\begin{cases}4(A+B)^2-1=7/10&i=j,\\
4[(A+B)^2-3AB]-1=0&i\ne j .
\end{cases}
```

The third level matters. The three measurement directions lie in a common two-dimensional subspace, with a shared spectator direction on which every sign is positive. The state has three nonzero Schmidt coefficients. The spectator is part of the paid preparation. No optimality of this upper bound is asserted.
