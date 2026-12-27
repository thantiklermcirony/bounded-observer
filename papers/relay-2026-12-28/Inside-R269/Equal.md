# Two orthogonal launches that every phase setting confuses

[Guide](README.md) · [Exact calculation](equal.py) · [Output](equal.txt)

Start distinguishable carriers at $-1,+1$. At ticks one and two record and remove a pair as soon as $g=X_2-X_1$ is zero or one. Retain the gap or a miss, discarding the site and the directions. If the two coins and both stay probabilities agree, there are **orthogonal pure direction states** that this measurement cannot distinguish. Even retaining the first-hit tick fails to separate them. Retaining a site can do it.

## 1 · The hidden direction

Use a common coin $C$ with rows $(c,s),(s,-c)$, $`0<c<1`$, $s=\sqrt{1-c^2}$. Let $`0<p<1`$ be the common stay probability and $q=1-p$. The stay phases $z,w$ are arbitrary and independent on the unit circle, fixed throughout each flight. In the basis $RR,RL,LR,LL$ **immediately after the first coins** put

```math
d=\frac{c\,[q^2s^4+qps^2+p^2(s^2-c^2)]}{q s^3},\qquad
N=\begin{pmatrix}
d&c^2&-s^2&0\\
c^2&0&0&c^2\\
-s^2&0&0&-s^2\\
0&c^2&-s^2&-d
\end{pmatrix}.
```

Here $d$ is a matrix entry local to this proof. Let $E_{t,g}$ be the first-hit effect summed over sites. Then $\mathrm{tr}(NE_{t,g})=0$ for all four choices of $t,g$, whatever $z,w$. The miss effect also annihilates $N$ since it is the identity minus these four effects and $`\mathrm{tr}\,N=0`$. Thus the real effect span including the identity has dimension at most 15.

To see the state consequence write

$$
u=(1,0,0,1)^T,\qquad v=(d/2,c^2,-s^2,-d/2)^T,\qquad N=uv^T+vu^T .
$$

The two vectors are orthogonal and nonzero. The orthogonal normalized states $`(u/\|u\|\pm v/\|v\|)/\sqrt2`$ have density difference $`N/(\|u\|\|v\|)`$. Apply $C\otimes C$ to each to obtain the actual input before the first coins, since $C^{-1}=C$. Equal probabilities hold for each distinct setting, so any adaptive sequence of these independent trials remains blind. This statement fixes $p$ and $c$. It gives no obstruction to varying them across trials.

## 2 · Reflection reduces the calculation to one site

After each coin use displacement blocks

```math
M_1=-\sqrt q\,P_R,\quad M_{-1}=\sqrt q\,P_L,\quad
M_{0,z}=\sqrt p\,F_z,\qquad
F_z=\begin{pmatrix}0&z\\\bar z&0\end{pmatrix},
```

where $P_R,P_L$ are the direction projections. The second carrier uses $w$. Relative to the convention with positive shifts and stay $`i\sqrt p\,F_z`$, this multiplies a block of displacement $j$ by $-i e^{-i\pi j/2}$. All paths at a given tick and pair of positions acquire the same phase.

Reflect the line and interchange the carriers, applying $J$ with rows $(0,-1),(1,0)$ to both directions. Then $JCJ^\dagger=-C$, $JM_{j,z}J^\dagger=-M_{-j,\bar z}$. The operation on the joint input is a swap followed by $J\otimes J$. It fixes $u$ and negates $v$, so the trace against $N$ changes sign. Write $m=X_1+1$. At gap one the reflected tag is $1-m$ and the phases become $(\bar w,\bar z)$.

At tick one the effects are $q^2P_R\otimes P_L$ and $qp(P_R\otimes I+I\otimes P_L)$, both of zero trace against $N$. Survivors have first displacements $i\le j$. For gap zero at tick two one needs $i=j$ and final shifts $+1,-1$. The $i=\pm1$ traces cancel by reflection since phases are absent. For $i=0$ the effect is $q^2p^2 A_z\otimes(I-A_w)$ where

```math
A_z=F_z C P_R C F_z=\begin{pmatrix}s^2&csz^2\\cs\bar z^2&c^2\end{pmatrix}.
```

Multiplication gives zero trace against $N$.

At gap one and tick two the tags $m=-1,2$ each have a single displacement history, so their traces cancel by reflection since the last stay drops out of its squared norm. It remains to calculate $m=0$ and subtract its reflected value.

## 3 · The cancellation at the middle pair

At $m=0$ the three surviving first-displacement pairs are $(0,0),(-1,-1),(-1,0)$. Their amplitudes add to $A+B$ where

```math
\begin{aligned}
A&=\sqrt{qp^3}\,F_z C F_z\otimes P_L C F_w,\\
B&=-\sqrt{q^3p}\,s\,|R\rangle\langle L|\otimes(F_w C P_L+P_L C F_w).
\end{aligned}
```

Temporarily keep $d$ free. Put $Z=\Re z^2$, $W=\Re w^2$, $H=\Re(z^2w^2)$. For direct verification the first row of $F_z C F_z$ is $(-c,s z^2)$, the last row of $P_L C F_w$ is $(-c\bar w,s w)$, and the second factor in $B$ has rows $(0,-cw),(-c\bar w,s(w+\bar w))$. With $[T]=\mathrm{tr}(NT)$ this gives

```math
\begin{aligned}
[A^\dagger A]&=qp^3(c^2-s^2)(d-2cs W),\\
[B^\dagger B]&=q^3p s^2\big[2cs^3(1+W)-d(c^2+2s^2(1+W))\big],\\
2\Re[A^\dagger B]&=2q^2p^2\big[(d s^4-cs^5)Z+c^3s^3 W+d s^4 H-2cs^5 ZW\big].
\end{aligned}
```

Reflection exchanges $Z,W$ and preserves $H$. The mixed terms cancel. Subtracting the reflected trace and using $p+q=c^2+s^2=1$ leaves

$$
\mathrm{tr}(NE_{2,1})=
2qps(Z-W)\left[q s^3 d-c\big(q^2s^4+qps^2+p^2(s^2-c^2)\big)\right].
$$

The value in §1 makes the bracket vanish identically. This is why scanning more phases cannot recover this direction.

**Which record was lost?** If $d\ne0$, the single site tag $(t,g,m)=(1,1,1)$ has trace $qpd$ against $N$. If $d=0$, choose $z=e^{i\pi/4}$ and $w=e^{-i\pi/4}$. Then $(2,1,0)$ has trace $2q^3pcs^5>0$ by the same calculation. Thus a site distinguishes these two states in every interior case. This does not by itself prove complete recovery from any specified enlarged detector.

The [integer replay](equal.py) independently propagates all four basis inputs, adds paths before squaring, and checks the identities as Laurent polynomials. Conjugation inverts the phase powers. Reducing $c^2$ and the squared shift amplitude by the two normalization equations checks all phases without angular sampling.
