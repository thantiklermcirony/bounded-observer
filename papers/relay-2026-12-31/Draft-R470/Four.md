# Four labels suffice for a complete two-state input

[Balance and lower bound](Balance.md) · [Finite tests](Room.md) · [Circuit](tables.py)

Use the ordered coordinates $I,iX,iY,iZ$ of [R468](../Draft-R468/Pair.md). Write $X_x=e^{ixX}$, $Y_y=e^{iyY}$ and $Z_z=e^{izZ}$, for the three Pauli matrices. Let $D(B)=\mathrm{diag}(I,B)$ and let $R(b)$ mix the two rails by the real rotation with first row $(\cos b,\sin b)$ and second row $(-\sin b,\cos b)$, acting identically on spin. Choose
$$
 2b=\arctan 2,\qquad 2t=\arccos\sqrt{2/5}.
$$
The four-state step is
$$
 W=R(t)D(X_x)R(b)D(Y_y)R(-b)D(Z_z)R(-t).
$$
The selected upper-left pair has block

```math
 A=f(x)r(z)+g(x)Y_y s(z),\qquad
 f=\cos t\cos b-\sin t\sin b\,X_x,\quad
 g=\cos t\sin b+\sin t\cos b\,X_x,
```

where $r,s$ use $Z_z$ instead of $X_x$ in $f,g$ respectively and scalar terms denote multiples of $I$. All blocks are real quaternions in these coordinates, so $A^\dagger A=P I$ with $P$ the squared quaternion norm.

## Why the winding is one

We have $`0<t<b<\pi/4`$ and $`\pi/4<b+t<\pi/2`$. Both $g$ and $r$ stay nonzero. Multiplication on the left by $g^{-1}$ and the right by $r^{-1}$ preserves winding since these factors depend on one angle each. The resulting quaternion is
$$
 B=h(x)+Y_y j(z),\qquad h=f/g,\quad j=s/r .
$$
Here $h=h_0+iXh_1$, $j=j_0+iZj_1$. Direct complex division gives $h_0,j_0>0$ since $\sin(2b)\cos(2t)>\cos(2b)\sin(2t)$. The imaginary parts are $h_1=-\cos t\sin t\sin x/|g|^2$ and $j_1=\cos t\sin t\sin z/|r|^2$. The three imaginary coordinates of $B$ are

```math
 (h_1-\sin y\,j_1,\ \sin y\,j_0,\ \cos y\,j_1).
```

They vanish only at corners. The two endpoint values of $h$ are $\cot(b+t),\cot(b-t)$, and those of $j$ are $\tan(b+t),\tan(b-t)$. Among the corners, $B$ is negative only at $(0,\pi,0)$ and zero nowhere on these corners. Indeed $2b<\pi/2<2(b+t)$. At the negative preimage the three imaginary derivatives are diagonal and all negative. Outward orientation at the south pole reverses the sign, giving degree $+1$. Hence the other diagonal block has degree $-1$ by [balance](Balance.md).

## A sharp probability within this wiring

For each of $u=x,z$ define three real numbers
$$
 a_u=\sin(2b)\cos(2t)+\cos(2b)\sin(2t)\cos u,\quad
 h_u=\sin(2t)\sin u,\quad
 c_u=\cos(2b)\cos(2t)-\sin(2b)\sin(2t)\cos u .
$$
Here the subscripted $h_u$ is a real component distinct from the function $h$ above. The triple has squared length one. The first two components come from $2\bar f g$ and the third is $|f|^2-|g|^2$. Quaternion multiplication gives
$$
 2P=1+c_x c_z+a_x a_z\cos y+h_x h_z\sin y .
$$
For any common angles $b,t$ in this symmetric wiring with everywhere invertible nonzero-winding block, some $c_u$ must vanish. Otherwise either $fr$ or $gY_y s$ strictly dominates at every point. Contracting the smaller summand then leaves a product of single-coordinate factors, which has winding zero. Set both $x,z$ to a balanced point and minimize over $y$. Since $a_u^2+h_u^2=1$, the worst probability is at most $(1-1/\sqrt2)/2$.

**Attainment.** For the chosen gates put $c=c_x$, $d=c_z$ and $q=\sqrt2$. Then $a_x=(q-c)/2$, $h_x^2=1-c^2-a_x^2$, and likewise for $z$. Both $c,d$ lie between $-9/20$ and one since $c_u=(\sqrt2-2\sqrt3\cos u)/5$. Put $S=c+d$ and $p=cd$. The required squared comparison is
$$
 (q/2+p)^2-a_x^2a_z^2-h_x^2h_z^2
 = S^2/2+(q-2)p+(3q/4)Sp-(5/8)p^2\ \ge0 .
$$
For $p\ge0$, $S^2\ge4p$. When both are nonnegative this leaves at least $(q-5/8)p$. When both are nonpositive, $S\ge-9/10$ and $p\le81/400$, giving the lower bound $(13q/40-81/640)p$. The case $p=0$ is immediate. For $p<0$ write $v=-p\le9/20$. The expression is
$$
 \tfrac12(S-3qv/4)^2+(2-q-19v/16)v\ge0 .
$$
Since $q/2+p>0$, minimizing the two trigonometric terms in $y$ proves
$$
 P\ \ge\ (2-\sqrt2)/4=0.1464466094\ldots .
$$
Equality occurs at $x=z=\arccos(1/\sqrt6)$ and $y=5\pi/4$. Thus four internal states are sufficient and the bound on the worst return is optimal for the stated symmetric two-angle family. We make no such optimization claim over all four-state devices.

This target differs from the exact normalized coefficients required by R468's 4% theorem. There is no contradiction. [Direct calculations](tables.txt) · [Independent signed volumes](winding.txt).
