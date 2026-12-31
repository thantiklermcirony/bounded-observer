# Certifying a read at a specified tick

**R477 · [Guide](README.md) · [Paper](Main.md) · [Short reads](short.txt) · [Long waits](phases.txt)**

## 1. A two-dimensional recurrence

In each [invariant plane](Main.md), $x=(8+\lambda)/16$, $h=2x-1$, $\theta=\arccos x$. Define
$$
 C_t=\cos(t\theta),\qquad B_t=\sin(t\theta)/\sin\theta
      =(C_{t-1}-xC_t)/(1-x^2).
$$
The characteristic polynomial gives $W^t=C_t I+B_t(W-xI)$ on the plane. Write $f(\lambda)=C_t+(h-i)B_t/2$, $g(\lambda)=(i-1)B_t/2$. Then
$$
 W^t V=V f(L)+S V g(L).
$$
This follows by applying $W$ to $V$ and using $RSV=2V(L/8)-SV$. In particular the real part of the launch overlap on a plane is $C_t$.

[phases.py](phases.py) encloses each $x$ with integer square roots on a grid of spacing $2^{-512}$. It propagates the pair $C_j,C_{j+1}$ along the binary digits of $t$ using $C_{2j}=2C_j^2-1$ and $C_{2j+1}=2C_jC_{j+1}-x$. Every product is rounded outwards. The [short calculation](short.py) uses the same grid for sums, products, positive-denominator divisions and square roots. Complex intervals are rectangles. The trigonometric notation describes exact algebraic numbers. No evaluation of floating-point sines or cosines enters the certificates.

## 2. Recovering the visible signs

Fix $s_0=+1$, $s_1=\sigma$. Use a spin basis with $\chi=Z$ and $\alpha_4=X$ on a two-dimensional invariant subspace. For spin choice $s=\pm1$ take

```math
 q=(7+3s\sqrt6,\sqrt5)^t,\qquad r=\|q\|^2.
```

Then $Kq=s\sqrt6 q$ for $K=(7\chi+\sqrt5\alpha_4)/3$. The physical spin is $q/\sqrt r$. Keep the unnormalized vector until the final division.

For either scalar function $p=f,g$, define three vectors. In the sector $A=-B$, $p(L)$ applied to the launch has only vertex zero, with spin $p_0=p(s\sqrt6)q$. For $A=B=+1$ denote its two vertex vectors $p_e,p_o$ respectively. For $A=B=-1$ they become $p_e,-p_o$ by conjugation with $Z_z$.

* If $\sigma=+1$, diagonalize the vertex flip. For $w=\pm2$ let $H_w=K-w\chi$, $\ell_w=\sqrt{6-14w/3+w^2}$. Form
$$
 p_w=\frac{p(\ell_w)+p(-\ell_w)}2 q+
       \frac{p(\ell_w)-p(-\ell_w)}{2\ell_w}H_wq .
$$
Then $p_e=(p_2+p_{-2})/2$ and $p_o=(p_2-p_{-2})/2$.
* If $\sigma=-1$, the commuting involution $\chi X_z$ preserves the $Y=s\sqrt6$ launch subspace of [the main proof](Main.md). Put $p_\pm=p(s\sqrt6\mp2)q$. Then $p_e=(p_++p_-)/2$ and $p_o=\chi(p_+-p_-)/2$.

The ready displays give equal weights to all four flip labels. For output $++$ all amplitudes add. For $--$ weight by $AB$. Removing a common factor $\sigma$ of unit magnitude gives the three combinations
$$
 F=(f_0+\sigma f_e)/2,\qquad G=(g_0+\sigma g_e)/2,\qquad J=\sigma g_o/2.
$$
Both correct signs force vertex zero. The two moving routes use the odd vertex vector because $S$ flips position on these routes. Before route normalization the five spin amplitudes on the correct signs are $2U,D,D,B,C$, where
$$
 U=F+\chi G,\quad D=F-\chi J,\quad B=F-\chi G,\quad
 C=F+(-2\chi+\sqrt5\alpha_4)G/3.
$$
Consequently the visible and stricter probabilities are exactly

```math
 P=\frac{4\|U\|^2+2\|D\|^2+\|B\|^2+\|C\|^2}{8r},
 \qquad
 P_{\rm reset}=\frac{|\langle q,4U+2D+B+C\rangle|^2}{64r^2}.
```

The second projection is onto the initial position, spin and route. The [output](short.txt) gives the lower endpoint of an interval of width $10^{-10}$ for every listed probability. Every time choice is checked for both signs. [The separate numerical simulation](Direct.md) uses a different spin basis and also builds the full physical matrix.

## 3. A guarantee independent of spin

For the [ten cosines](Angles.md) let $a$ be the smallest $C_t$ in the $A=-B$ sector. Let $b$ be the smallest $C_t$ for the four remaining equal-label angles, and $c$ the smallest $-C_t$ for the four opposite-label angles. The two flip parities have weights one half each for ready $++$. The real target overlap for any launch spin is therefore at least $(a+b)/2$ for equal labels or $(a+c)/2$ for opposite labels. Clip these values below at zero and square to bound the joint probability of two correct signs and full carrier restoration. These guarantees do not depend on which reference label is used.

The [search](search.py) uses a reduced lattice basis to propose waits. Its first row consists of 1 followed by the ten angular frequencies in turns scaled by $10^p$ and rounded. Other rows allow full turns in separate coordinates. The target is half a turn on the last four coordinates. A nearest-plane approximation proposes an integer time. Taking its absolute value preserves the real targets. This is a heuristic for finding examples, with no claim of optimality. [Integer replay](phases.py) uses only the proposed ticks and exact algebraic cosine intervals.

| Ticks | Equal labels, joint bound | Opposite labels, joint bound |
|---:|---:|---:|
| 1,888,949,559 | 0.8715991684 | 0.8649896326 |
| 8,616,312,912,518 | 0.9912420693 | 0.9909620509 |
| 21,704,728,982,929,515 | 0.9968058001 | 0.9961842701 |
| 31,566,626,058,788,559,020 | 0.9998477654 | 0.9991734731 |
| 1,970,146,800,683,321,856,552,414 | 0.9999402745 | 0.9999465123 |

The large costs in this table are for a sufficient test uniform over spin. The much faster selected-spin read and the [loss with an unknown tick](Time.md) are compatible with these figures. The ticks have no assigned physical duration.
