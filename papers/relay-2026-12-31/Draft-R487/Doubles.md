# What two pairs can still reveal

**R487 · Conditional classification**

[Three short readings](Main.md) · [Direct joint calculations](family.py) · [Results](family.txt) · [Previous passive test](../Draft-R486/Test.md)

Keep the three exact readings of the main theorem. Now prepare two singlets independently. Send both first halves through successively, wait $n$ ticks and send the two partners in the corresponding order. Let $d_n$ be the probability that precisely one pair escapes. Each individual pair has the same escape probability $p_n$ as before.

**There is exactly one free parameter in the full set of these joint probability tables.** For some $0\le b\le1/2$,
$$
d_n=b\sin^2(n\theta),\qquad
\Pr(11)=p_n-d_n/2,\quad \Pr(00)=1-p_n-d_n/2,\quad
\Pr(01)=\Pr(10)=d_n/2 .
$$
Every value of $b$ occurs in a finite device. At $L=4$ the permitted $d_1$ ranges from zero to one quarter. One measured $d_1$ fixes every remaining table, even though different visits can still behave differently under a [third test](../Draft-R486/Echo.md).

## Why only one parameter remains

Use [the zero-delay reduction](../Draft-R486/Main.md) to write the first-visit projection as $P=\sum_i\rho_i\otimes P_i$. The $\rho_i$ are pure carrier-pair states obtained by applying the corresponding qubit unitary to one member of a singlet. Given hidden sectors $i,j$ before and after the delay, the two pairs are independent with the same singlet survival $s_{ij}=\mathrm{Tr}(\rho_i\rho_j)$. The sector weights are $w_{ij}(n)=\mathrm{Tr}(P_j V^n P_i V^{-n})/h$. Thus
$$
d_n=2\sum_{ij}w_{ij}(n)(s_{ij}-s_{ij}^2).
$$
Each carrier entry $`E_{ab}=\sum_i(\rho_i)_{ab}P_i`$ of $P$ evolves under conjugation by $V^n$ with frequencies only $0,\pm\theta$, by the block support in [the main proof](Main.md). The second moment above is the sum over $a,b,c,d$ of
$$
\mathrm{Tr}\big(E_{ba}E_{dc}\ V^n(E_{ab}E_{cd}) V^{-n}\big)/h .
$$
Conjugation preserves multiplication, so this has harmonics only up to order two. The first moment already has degree one. Interchanging $i,j$ makes the disagreement even in $n$. It therefore has the form $a_0+a_1\cos(n\theta)+a_2\cos(2n\theta)$. Vanishing at $0,L$ leaves only a multiple of $\sin^2(n\theta)$. Nonnegativity and the variance bound $d_1\le2p_1(1-p_1)$ give the claimed range.

## A continuous family realizing the bound

Use hidden basis $|\pm,j\rangle$ with $j$ modulo $2L$. The tick multiplies either sign at $j$ by $e^{ij\theta}$. Rotate the sign by $\beta$ with a real two-by-two rotation, then shift $j$ by $+1$ or $-1$ according to the resulting sign. Call that unitary $Z$. On a visit apply $Z$ to the register when the carrier is 1, identity when it is 0. Write $D$ for the diagonal sign and $\tau$ for normalized trace. Then

```math
Z_n=V^n Z V^{-n}=e^{in\theta D}Z,\quad
\mathrm{Re}\,\tau(Z_n Z^\dagger)=\cos(n\theta),\quad
\tau(DZDZ^\dagger)=\cos(2\beta).
```

In a basis diagonalizing $Z$, the conditional escape between two eigenphases differing by $\Delta$ is $(1-\cos\Delta)/2$. Average over their transition weights. The first cosine average is the middle trace above, the second is

```math
\mathrm{Re}\,\tau(Z_n^2 Z^{-2})
=\cos^2(n\theta)-\cos(2\beta)\sin^2(n\theta).
```

The conditional disagreement is $(1-\cos(2\Delta))/4$. Hence $b=\cos^2\beta/2$. All values follow by varying $\beta$ from zero to $\pi/2$. [The circuit simulation](family.txt) checks 176 complete joint tables using amplitudes before measurement.
