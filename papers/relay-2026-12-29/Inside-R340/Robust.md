# One exchange can test an entire family

**Daniel John Murray · Bounded Observer · R340 · Quantitative comparison**

[Guide](README.md) · [Numerical checks](robust.py) · [Results](robust.txt)

Suppose one fixed interaction exchanges energy between two systems at one setting. It nearly conserves their sum on a spanning set of controls. How closely must their squared energy scales agree on **every combination**?

The answer depends on the size of the conservation error compared with the witnessed exchange. For a small ratio $e$, the largest discrepancy, in units of the squared family scale, is at most $2e+O(e^2)$. **The leading constant two is sharp.** No lower bound on the smallest energy or exchange in each direction is needed for this absolute estimate. A uniform *relative* estimate has an additional cost.

## 1. Resources and result

Use real linear families of centred Hermitian operators on distinct tensor factors, writing the identity on the other factor implicitly. Assume

$$
 A(p)^2=q_A(p)I,\qquad B(p)^2=q_B(p)I,\qquad H(p)=A(p)+B(p).
$$

For affine families include a constant coordinate and homogenize. A square identity holding on an open affine set extends by polynomial identity. A finite list of square tests alone would need separate justification. Put $`a(p)=\sqrt{q_A(p)}=\|A(p)\|`$ and likewise $b$. All matrix norms here are operator norms. Let $V$ be **the same** interaction or unitary at every setting.

Choose any control norm $N$. Assume for all $p$

```math
\max(a(p),b(p))\le\Lambda N(p),\qquad
\|[V,H(p)]\|\le\epsilon N(p).
```

It suffices to bound these quantities on a basis and use the sum of absolute basis coefficients for $N$. For an affine family one can take the lifts of affinely independent settings. The bounds continue by linearity and the triangle inequality. Large interpolation coefficients cost accuracy.

Witness $`\|[V,A(u)]\|\ge\eta>0`$ at just one $N(u)=1$. Put $e=\epsilon/\eta$. For all $p$,

```math
\boxed{|q_A(p)-q_B(p)|\le \Lambda^2 N(p)^2
\begin{cases}
2e/(1-8e)& 0\le e<1/10,\\
1 & e\ge 1/10 .
\end{cases}}
```

Also $|a(p)-b(p)|\le 7e\Lambda N(p)$. Thus a measured normalized squared discrepancy $d$ forces $\epsilon/\eta\ge d/(2+8d)$. Here $d=|q_A(p)-q_B(p)|/(\Lambda^2 N(p)^2)$ for $p\ne0$. At zero error the entire quadratic forms agree, including all cross terms by polarization. For a Euclidean norm on the **control coefficients** the boxed estimate bounds the operator norm of their matrix difference in units of $\Lambda^2$. This coordinate choice is optional.

## 2. A sharp local inequality

Fix a setting. Call the larger operator $X$ and the other $Y$, meaning $`m=\|X\|\ge n=\|Y\|`$. If $m>0$ then

```math
\boxed{(1-n/m)\|[V,X]\|\le\|[V,X+Y]\|.}
```

Put $R=X/m$ and $T=(V-RVR)/2$, the part of $V$ that changes the sign of $X$. This projection cannot increase the norm because $R$ is unitary. As $Y$ commutes with $R$, projecting the total commutator gives $[V,X]+[T,Y]$. Now $[V,X]=2mTR$ and $`\|[T,Y]\|\le2n\|T\|`$. The reverse triangle inequality gives the bound.

Equality is possible for every $m\ge n$ with identical two-level axes, scales $m,n$ and the swap of the two factors. The local result alone says little when the exchange is small in the chosen direction.

## 3. Transporting the witness

Fix $N(p)=1$ and use $X(\cdot)$ for the family that is larger at $p$. Put $r=m/\Lambda$. We claim

```math
\|[V,X(p)]\|\ge r\eta-6\epsilon .
```

Assume the right side is positive. At $u$, even if $X=B$, the triangle inequality gives $`\|[V,X(u)]\|\ge\eta-\epsilon`$. Set $`s=\|X(u)\|>0`$, $P=X(u)/s$, $Q=X(p)/m$. Both square to the identity. Their anticommutator is scalar by expanding the square of their sum. Choose a sign $\sigma$ so

$$
w=u/s+\sigma p/m,\qquad X(w)=P+\sigma Q,\qquad
X(w)^2=k^2 I,\qquad k\ge\sqrt2 .
$$

This is possible because the two squared scalars for the two signs add to four. The normalized sum reflects one axis onto the other, since $(P+\sigma Q)P=\sigma Q(P+\sigma Q)$. The **total** unitary $U=\exp(i\pi H(w)/(2k))$ consequently carries $P$ to $\sigma Q$ by conjugation. On the chosen factor it is $iX(w)/k$ and the other factor commutes with $P$.

Integrating the derivative of conjugation gives

```math
\|[V,U]\|\le \frac{\pi}{2k}\epsilon(1/s+1/m).
```

This is an algebraic comparison. It requires no experimental synthesis of $U$. Expanding $[V,UPU^\dagger]$ shows its norm differs from $`\|[V,P]\|`$ by at most $`2\|[V,U]\|`$. With $c=\pi/\sqrt2$ we obtain

```math
\|[V,X(p)]\|\ge (m/s)(\eta-(1+c)\epsilon)-c\epsilon
\ge r\eta-(1+2c)\epsilon .
```

Here $s\le\Lambda$ and the bracket is positive. Since $1+2c<6$, the claim follows.

## 4. Combining the bounds

When $m>0$ let $z=1-n/m\in[0,1]$. We have

$$
z(r-6e)\le e,\qquad rz\le7e,\qquad d=r^2 z(2-z).
$$

The case $m=0$ is immediate. For $`0<e<1/10`$ put $r_0=\sqrt{2e/(1-8e)}$. When $r\le r_0$, use $d\le r^2$. Otherwise

$$
r-6e\ge(1-8e)r^2 .
$$

Indeed the difference is concave on $[r_0,1]$ and nonnegative at both ends, since $r_0\ge8e$ follows from $(1-16e)^2\ge0$. Thus $d\le 2r^2 e/(r-6e)\le r_0^2$. At $e=0$ the first inequality forces $rz=0$. Homogeneity finishes the proof.

The same bounds hold if **all commutators** are measured in any one unitarily invariant norm, for example the normalized Frobenius norm. Keep $a,b$ as energy scales. The proof above uses only the triangle inequality and multiplication on either side by unitaries, since $Y/n$ is unitary when $n>0$.

For sharpness take $A(p)=p_1 X+p_2 Z$ on one qubit, $B(p)=(1-e)A(p)$ on the other in matching coordinates, and $V$ the swap. Here $X,Z$ are the usual Pauli matrices. With the Euclidean control norm, $\Lambda=1$, $\eta=2$ and $\epsilon=2e$. Every unit direction has $d=2e-e^2$. The finite-error upper bound is conservative. Its linear coefficient cannot be improved.

## 5. Why noncommuting controls are insufficient for a relative guarantee

Take three controls on each qubit using Pauli matrices $X,Y,Z$. At the three basis settings use

$$
A=(X,Y,X+Y+\delta Z),\qquad B=(X,Y,X+Y+2\delta Z).
$$

For $\delta>0$ each family has three independent axes. Every pair of basis operators within a family has commutator norm at least two. The swap has exchange two at the first setting and total defect bounded by $2\delta$ on the unit coefficient ball for the sum norm. Yet the combination $(-1,-1,1)$ gives scales $\delta$ and $2\delta$. The factor of two persists however small $\delta$ becomes.

If the experiment instead bounds the defect **relative to the local larger energy scale** in all directions, take $N(p)=\max(a(p),b(p))/\Lambda$ on the quotient by the common kernel. This is a norm there. Normalize the witness with this same norm. Now $r=1$ in every nonzero direction, so $z\le e/(1-6e)$ for $e<1/6$. For $e<1/7$ the kernels must also agree. This stronger error specification cannot be inferred from the basis tests alone without conditioning information.

Finally a merely nonzero exchange or an unknown scale is inadequate. Let $S$ swap the two factors and take the unitary $V=\sqrt{1-t^2}I+itS$. For matching axes of sizes $1,2$, both exchange and conservation defect are $2t$ while the squared discrepancy is three. For sizes $1/t,1/t+1$ the exchange stays two, the defect is $2t$ and the squared discrepancy diverges as $t\downarrow0$.

The comparison presumes scalar squares, separate factors, a fixed contact and calibrated errors. It bounds agreement of energy forms inside that model. Establishing those premises and identifying a physical spacetime metric are separate tasks.
