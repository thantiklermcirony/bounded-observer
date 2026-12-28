# Paying for a third direction outside the plane

**R360 · Lower bound for three late questions**

For the exact unbiased late table $qI_3$ with $q=7/10$, the action must exceed $\arccos\sqrt{30/37}=0.44999256\ldots$. The [three-level construction](Qutrit.md) gives an upper bound of $0.47694831$. Both bounds count all shared preparation.

Use local purifications, a common Schmidt basis and local Hermitian involutions as in the late protocol. Pad with zero amplitudes as needed. Suppose the action is at most the claimed lower threshold. Write $c,b,d$ for the three largest Schmidt amplitudes in decreasing order. Thus $c^2\ge30/37$. Set

$$
g=7/30,\quad h=(1-c^2)/c^2\le g,\quad x=b/c,\quad z=d/c .
$$

We have $x\ge z\ge0$ and $x^2+z^2\le g$. The case $x=0$ would be a product state, impossible for the specified correlations. Put

$$
\lambda=\frac{2z-z^2+x^2}{2x}.
$$

This number is in $(0,1]$ since $2z-z^2\le2x-x^2$.

For a local sign $A$, let $F$ be the squared norm of its weighted Gram vector with entries $\sqrt{s_i s_j}A_{ij}$, where $s_0=c,s_1=b,s_2=d$. Work in the real space of Hermitian matrices. Use the transpose on Bob's side. Put $a=|A_{00}|$, $y=|A_{01}|^2$, and $`P=2cb\,y`$, the squared length in the two real coordinates of the $(0,1)$ entry and its conjugate. Zero mean implies $a\le h$.

## Bound the cost of a single vector

Using $2s_i s_j\le s_i^2+s_j^2$ on the block $i,j>0$ and the unit row lengths gives

$$
\sum_{i,j>0}s_i s_j|A_{ij}|^2
\le 1-c^2-\sum_{i>0}s_i^2|A_{i0}|^2 .
$$

The remaining entries give

$$
F-(1-\lambda)P
\le 1-c^2+c^2a^2+(2\lambda cb-b^2)y
+(2cd-d^2)(1-a^2-y).
$$

The choice of $\lambda$ gives $2\lambda cb-b^2=2cd-d^2$. Consequently

$$
F-(1-\lambda)P\le1-(c-d)^2(1-a^2)
\le1-(1-g)(1-z)^2=:U .
$$

The final step uses $c^2(1-h^2)=1-h$.

## Three vectors have to span three directions

Collect Alice's and Bob's Gram vectors as the columns of real matrices $L,R$ with $L^TR=qI_3$. Let $\Pi$ denote projection onto the two-coordinate plane. By Cauchy–Schwarz, $`(\|L\|_F^2+\|R\|_F^2)/2\ge3q`$. Take a unit right null vector $v$ of $\Pi L$. Then $q=\langle(I-\Pi)Lv,(I-\Pi)Rv\rangle$. Hence the average squared Frobenius norm of the two projected remainders is at least $q$. Multiply the full inequality by $\lambda$ and the remainder inequality by $1-\lambda$. The single-vector bound on the six columns yields

$$
q(1+2\lambda)\le3U .
$$

## Scalar contradiction

Since $3g=q$, this would require

$$
q\left(x+\frac{2z-z^2}{x}\right)\le3(1-g)z(2-z).
$$

For $z=0$ this is impossible. For $`0<z\le g/2`$ the left side is at least $2q\sqrt{2z-z^2}$, strictly greater than the right side since $4q^2>9(1-g)^2(g/2)(2-g/2)$.

For $g/2\le z\le\sqrt{g/2}$, one has $x\le\sqrt{g-z^2}\le\sqrt{2z-z^2}$. The left side thus decreases up to the allowed upper endpoint for $x$. Substituting that endpoint and squaring would require the following polynomial to be nonpositive,

$$
q^2(g+2z-2z^2)^2-9(1-g)^2 z^2(2-z)^2(g-z^2).
$$

The [rational check](plane.py) expands the polynomial in the degree-six Bernstein basis on $[0.115,0.23]$ and $[0.23,0.35]$, covering the full interval. Every coefficient exceeds $1/200$. The basis functions are nonnegative and sum to one. This contradiction completes the proof in every finite dimension.

## Error tolerance for the exclusion

The same threshold holds if **every raw sign product** differs from the corresponding entry of $qI_3$ by at most $\epsilon=0.002$, and every local sign mean has magnitude at most $\delta=0.001$. These are population tolerances.

Keep the uncentered Gram vectors used above. Now $a\le h+\delta/c^2$. The bound on $F-(1-\lambda)P$ increases by at most $D=2g\delta+(1+g)\delta^2$. Replacing $d$ by $b$ and using weight one gives $F\le1-(1-g)(1-x)^2+D$ without any projection. The diagonal products are at least $q-\epsilon$, so $x>0.35$ by Cauchy–Schwarz. In particular $x$ is positive.

The trace bound on the average full squared lengths becomes $3(q-\epsilon)$. The bound along the null vector becomes $q-3\epsilon$, since the error matrix has operator norm at most its Frobenius norm. Thus the weighted argument requires

$$q(1+2\lambda)-3U\le 3\epsilon+3D<1/120.$$

For $0\le z\le g/2$, the left side equals $qx+(q/x-3(1-g))z(2-z)$. Since $`0.35<x<0.5`$, it is at least $0.35q-0.9(g/2)(2-g/2)>1/120$.

For larger $z$, set $`x_*=\sqrt{g-z^2}`$, $A=q(g+2z-2z^2)$ and $`B=3(1-g)z(2-z)x_*`$. The same monotonicity gives the lower bound $`(A-B)/x_*`$. The polynomial certificate above gives $A^2-B^2>1/200$, and $`x_*<0.5`$, $z<0.35$ give $A+B<1.2$. Hence $`(A-B)/x_*>1/120`$. This proves the exclusion with the stated errors, including at arbitrarily large finite dimension. A sample-based interpretation would additionally require a simultaneous confidence region for the means and products.
