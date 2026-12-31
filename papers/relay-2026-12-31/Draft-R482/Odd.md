# The exact cost of omitting one output, odd dimension

**Daniel John Murray · Bounded Observer · R482 · Written proof · 31 December 2026**

[Even dimensions](Limit.md) · [Try it](Loss.html) · [Selected Lean bounds](Parity.lean) · [Checks](odd.py) · [Output](odd.txt)

For odd $D\ge3$ define $j=1+\cos(\pi/D)$. In the six-moving-arm experiment of [the moving trial analysis](MovingCost.md),
$$
 \boxed{e_{\rm omit}(D)=\frac{1+j/D^2}{16}.}
$$
The missing information can be bounded using just the three squared pair traces. The matching witnesses agree even on every channel obtained by discarding any one output. The key finite-dimensional constraint is an odd-row inequality for three unitary matrices.

## Reduction to an affine gap

Write $u=S/D^2$, $v=T/D^3$, $J=1-K/D$, $W=2v+J/D^2$. Then
$$
 6(1-D^{-2})F=1-6/D^2+u+W .
$$
The observed data include the mean of $u$. The normalized matrix Gram determinant is $\delta=1-u+2v$. Define $u_0=3/4+9/(4D^2)$. We prove below
$$
                        u+2\delta\ \ge\ u_0 .
$$

For the upper affine bound let $s=u/3$. The Gram inequality gives $v\le s^{3/2}$. The commutator estimate is $J\le2(1-s)$, since either factor in a matrix commutator may first have its scalar trace part removed, and a cyclic change of the base arm allows any of the three relative factors. We also have $J\le j$. Indeed $xzy$ has determinant one. Write its eigenvalues as $-e^{it_k}$, so $\sum t_k=\pi$ modulo $2\pi$. At a maximum of $\sum\cos t_k$ on this compact phase torus all sines agree. If one cosine is nonpositive the sum is at most $D-2$, since all cosines have the same magnitude. Otherwise all phases agree and the sum is at most $D\cos(\pi/D)$. The latter is larger, by $1-\cos x\le x^2/2$ and $D\ge3$.

Thus
$$
     W\le U(u)=2s+j(1-s)/D^2 .
$$
For $s\le1/2$, $2D^2(s-v)\ge2D^2s(1-1/\sqrt2)\ge js$. For $s\ge1/2$, $2D^2(s-v)\ge D^2s(1-s)\ge 2(1-s)$. These cover the possible excess of $J$ above $j(1-s)$.

Since $W=u-1+\delta+J/D^2$,
$$
 U(u)-W\le 1+j/D^2-a u-\delta\le
 (1+j/D^2)(1-u_0/3),\qquad a=(1+j/D^2)/3\le1/2.
$$
This is an affine strip of constant width. Its midpoint estimates mean fidelity from mean $u$. Dividing by $6(1-D^{-2})$ and halving gives the claimed upper error.

For equality take the negative triple of [the moving trial analysis](MovingCost.md), with relative arms $I,B,B^\dagger$ and eigenvalues of $B$ split as evenly as possible between $e^{\pm i\pi/3}$. Then $u=u_0$, $\delta=0$ and $J=0$. For the positive witness mix the aligned triple with probability $u_0/3$ and the orthogonal triple otherwise. In that triple use the diagonal matrix of consecutive $`D`$`th roots of unity and the cyclic shift by **`$(D-1)/2$ slots**. Then $u=v=0$ and $J=j$. The aligned and orthogonal triples both attain the upper line. All three squared pair traces match the negative witness in expectation. Use the hidden rotations and conjugate mixture of [the moving trial analysis](MovingCost.md). The difference of the six-slot channels has zero partial trace on every single output. Thus even the complete collection of proper output channels cannot improve the midpoint bound.

## Odd-row inequality

**Claim.** For odd $D\ge3$, any three unitary matrices with the normalized Gram data above obey
$$
                 u+2\delta\ \ge\ 3/4+9/(4D^2).
$$

### Reduction to phases

After a common multiplication take the triple to be $I,B,C$. Denote its normalized mutual traces in cyclic order by $x,y,z$. Here these three letters stand for **scalar** inner products. With the spectra fixed, $x,z$ are fixed and $y$ is a convex combination of the commuting pairings of eigenvalues of $B,C$. This follows by diagonalization because the squared moduli of the change-of-basis entries form a doubly stochastic matrix. Any set of rows sends its total mass to at least as many columns, so Hall's theorem gives a positive perfect matching. Subtract the smallest entry on that matching times its permutation matrix and renormalize any nonzero remainder. Each iteration removes at least one positive entry. Since
$$
     u+2\delta=2-u+4\mathrm{Re}(xyz)
$$
is concave in $y$, it suffices to treat diagonal triples.

For diagonal $B,C$ denote their entries by $b_i,c_i$. Then $x,y,z$ are the column means of the rows $(b_i,\bar b_i c_i,\bar c_i)$, each of product one. Conversely every such list of unit phases of row product one arises this way. The separate matrix $M$ with rows $(1,b_i,c_i)$ has $\det(M^\dagger M/D)=\delta$.

### Three rows

For $D=3$ call that square matrix of diagonal lists $M$. Let $E,O$ be the respective sums of its three even and three odd permutation products. Its determinant is $E-O$. In $9u$ the three squared column overlaps have diagonal contribution 9. Their crossed terms sum to $2\mathrm{Re}(E\bar O)$, since each even-odd pair has a common entry of modulus one and exchanges the other two rows between two columns. Thus
$$
      9u+\tfrac12|\det M|^2=9+\tfrac12|E+O|^2\ge9.
$$
This gives $u+\tfrac32\delta\ge1$, which suffices.

### A row estimate

For one row let $R+iI$ be the sum of the three entries and write $d=R+3/2$. Then $d\ge0$ and

```math
   0\le3\sqrt3/2-|I|\le
   \begin{cases}
     2\sqrt3\, d & (0\le d\le3/8),\\
     3\sqrt3\, d & (\text{all }d).
   \end{cases}
```

To see this, the boundary of the region of sums is attained with two equal entries. If all three are distinct, the two derivatives of the sum with respect to the first two angles are the differences of the first and second entries from the third, multiplied by $i$. These differences are independent over the reals because three distinct points on a circle are noncollinear. At a repeated entry $e^{i\theta}$, putting $c=\cos\theta$ gives
$$
 R=2(c+1/2)^2-3/2,\qquad I^2=4(1-c)^3(1+c).
$$
These imply the global bounds on $R$ and $|I|$. When $d<1/2$ the imaginary part cannot vanish. Indeed three unit numbers of product one with real sum are the roots of a real cubic closed under conjugation, so their sum is at least $-1$. Thus at fixed $R<-1$ the minimum of $|I|$ lies on the boundary. With $t=\sqrt{2d}\in[0,1]$,
$$
          4 I^2\ge27-18t^2-8t^3-t^4.
$$
Subtract $27(1-t^2)^2$ from the right side to obtain $4t^2(9-2t-7t^2)\ge0$. For $t^2\le3/4$, instead subtract $3(3-2t^2)^2$ to obtain $t^2(18-8t-13t^2)\ge0$. Taking square roots gives the estimates. Above $d=1/2$ the global estimate is automatic.

### Five or more rows

Suppose to the contrary $`u+2\delta<u_0\le21/25`$. Since $\delta\ge0$, the identity $u+2\delta=2-u+4v$ implies $v<-2/25$. Multiply the three columns of row entries by phases of product one, choosing them to minimize $\mathrm{Re}(x+y+z)$. This preserves all quantities in the claim. By stationarity the three means have the same imaginary part $b$. Write them as
$$
          -1/2+a_i+ib\quad (i=1,2,3),\qquad
          h=\sum_i a_i,\quad A=\sum_i a_i^2,\quad p=a_1a_2a_3 .
$$
The row estimate gives $h\ge0$. As $v<0$, one possible rephasing places all three means at the same argument within $\pi/6$ of $\pi$. Using $|xyz|>2/25$ and the arithmetic–geometric mean inequality gives
$$
      h\le 3/2-3(\sqrt3/2)(2/25)^{1/3}<2/5.
$$
Expanding gives the two identities
$$
  2\delta=3h-h^2-A+4p-4b^2h,\qquad
  u+2\delta=3/4+(3-4h)b^2+(2-h)h+4p.
$$

Define $Y=\max(0,-4p)$. If $p<0$ take one negative $a_i=-t$ with $`0<t\le1/2`$, since each real part is at least $-1$. Then $Y\le 2t(A-t^2)$ by twice the product bound for the other entries. Using $\delta\ge0$ gives
$$
       Y\le\frac{2t}{1+2t}(3h-h^2-t^2).
$$
When $p\ge0$ use $t=0$ throughout. In particular $Y\le h$ since $h^2+t^2\ge2ht$ and $2t(3-2t)\le1+2t$.

If $h\ge3/40$, we have
$$
 (2-h)h-Y\ge\frac{2h-h^2-2th+2t^3}{1+2t}\ge9/100.
$$
The numerator increases with $h$ on our range since $h+t<1$. At $h=3/40$ the last inequality reduces to $2t^3-33t/100+87/1600\ge0$. Its minimum on $t\ge0$ occurs at $\sqrt{11/200}$ and is positive. This contradicts the supposed strict bound.

It remains to consider $0\le h<3/40$. A convenient elementary bound here is
$$
                   Y\le (13/20+3h)h .
$$
Indeed, for $`0<h\le1/25`$, $Y/h\le 2t(3-25t^2)/(1+2t)\le3/5$. For $1/25\le h\le3/40$ instead use $Y/h\le 2t(3-40t^2/3)/(1+2t)\le3/4$. The last inequalities follow from the positivity on $t\ge0$ of $50t^3-24t/5+3/5$ and $80t^3/3-9t/2+3/4$, respectively, by minimizing the cubics. At $h=0$ use $Y\le h$.

For each row choose the sign of its imaginary part, either sign if zero. An odd number of signs has sum of absolute value at least one. The row deficits $d$ sum to $Dh$. Thus by the row estimate

```math
       |b|\ge(b_0-kh)_+,\qquad
       b_0=\sqrt3/(2D),\qquad
       k=\begin{cases}2/\sqrt3&D=5,\\ \sqrt3&D\ge7.\end{cases}
```

Indeed $3D b=\sum_i I_i$ for the row imaginary parts. Their signed extreme values sum to at least $3\sqrt3/2$ in absolute value. Subtract the sum of the absolute deficits from these signed extremes. At $D=5$ every row deficit is at most $5h\le3/8$, enabling the stronger estimate.

We need to cover the shortfall $3b_0^2-(3-4h)b^2$. Replacing $|b|$ by its lower bound gives an expression increasing in $b_0\ge0$, since $3-4h\le3$. For $D=5$ use $`b_*= \sqrt3/10`$, and for all $D\ge7$ use $`b_*=\sqrt3/14`$. If $D\ge7$ and $h>1/14$, already $(2-h)h-Y\ge h(1-h)>9/196\ge3b_0^2$. In the remaining range $`b_*\ge kh`$ and

```math
\begin{aligned}
 (2-h)h+(3-4h)b^2-3b_0^2
 &\ge (2-6b_*k-4b_*^2)h+(3k^2-1)h^2\\
 &\ge (13/20+3h)h .
\end{aligned}
```

The first inequality expands $`3(b_*-kh)^2`$ and bounds the loss $`4h(b_*-kh)^2`$ by $`4hb_*^2`$. The two pairs of coefficients are $(17/25,3)$ and $(32/49,8)$. This pays the entire bound on $Y$. Hence $u+2\delta\ge3/4+3b_0^2=u_0$ in every case, the desired contradiction.
