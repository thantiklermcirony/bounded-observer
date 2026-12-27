# Which update is best for an unknown message?

**R262 · The full archive and the earliest usable deadline select different speeds**

[Guide](README.md) · [Model](Spectrum.md) · [Critical regime](Crossover.md) · [Interval calculation](optimum.py) · [Deadline calculation](deadline.py)

Hold the position of the sender, the two internal modes, the moving receiver and the allowable class of reversible rules fixed. Optimize the probability guaranteed for an unknown single excitation. The optimal coin parameter depends on how long the receiver can wait.

## 1 · The lifetime limit

Use the one-parameter family and Gram matrix of [Spectrum](Spectrum.md). First take the full lifetime archive, then the limit of large separation. The limiting minimum eigenvalue is zero at $0\le c\le1/2$ and $c=1$. For $`1/2<c<1`$ define

$$
s=\sqrt{1-c^2},\quad D=\sqrt{4c^2-1},\quad
K=\arctan(D/s),\quad W=\arctan(D/(2s)).
$$

Only $`0\le k<K`$ survives. On it $\phi=\arcsin(c\sin k)$, $W=\phi(K)$, $d=\phi'=c\cos k/\cos\phi$, $J=2d-1$, and

$$
w=e^{ik}(\cos\phi-c\cos k)/s,\qquad
|w|^2=\frac{1-d}{1+d},\qquad
2c\Re w=s(1-|w|^2).
$$

Consequently, with $C$ the real coin,

$$
G_\infty=\frac{A+B}{2}I+\frac{A-B}{2c}C,
$$

$$
A=\frac2\pi(2W-K),\qquad
B=\frac{2}{\pi s^2}\left[sD+(1+2c^2)(W-K)\right].
$$

To evaluate $B$ use $(2d-1)(1-d)/(1+d)=5-2d-6/(1+d)$ and $1/(1+d)=(1-d)\cos^2\phi/s^2$. The integrals of $\cos^2\phi$ and $d\cos^2\phi$ are $(1-c^2/2)K+c^2\sin(2K)/4$ and $W/2+\sin(2W)/4$, respectively. The identity $\sin(2W)-c^2\sin(2K)=2sD/3$ gives the result.

Since $A>B$, the minimum is on the negative coin eigenvector. It equals

$$
F(c)=\frac{(4c-1)W-c(c+2)K+sD}{\pi c(1-c)}.
$$

The matrix is positive definite throughout this open interval. At the left endpoint the arc shrinks away. At the right endpoint $\phi\to k$ and $|w|\to0$ almost everywhere on the growing arc, giving $G_\infty\to\mathrm{diag}(1,0)$.

The large-distance optimum remains valid even if a different homogeneous setting is chosen at each distance. Indeed $G_L$ decreases in the positive semidefinite order by the integral formula. Each finite-$`L`$ matrix is continuous in $c$ including the endpoints. On the damped interval, writing $r=e^{2v}$, the left eigenvector norm gives $r(1+|w|^2)=r^2+|w|^2/r^2$. Hence $|w|^2=r^3/(r^2+r+1)\le r$. For $L\ge1$ this gives an integrable uniform bound with $J\le3$. On the propagating interval $|w|\le1$. Pointwise limits away from the joining angle now give the endpoint continuations, including zero at $c=0$. The smallest eigenvalues converge monotonically on the compact parameter interval to a continuous limit. Dini's theorem gives uniform convergence. Thus maxima converge and, by uniqueness below, any sequence of maximizing parameters tends to the same value.

## 2 · One maximizing parameter

Differentiate using $K'=1/(csD)$ and $W'=2c/(sD)$. Put

$$
h=\pi(1-c)^2 F'=(4-2/c+1/c^2)W-3K+\frac{(1-c)(3c-1)D}{c^2s},
$$

$$
f=\frac{-4c^4+2c^3+4c^2-1}{s(c+1)D}-W.
$$

Direct differentiation and collection of terms yields

$$
h'=\frac{2(1-c)}{c^3}f,\qquad
f'=\frac{1-c}{(2c+1)s^5D}P(c),
\qquad P(c)=8c^6+16c^5-12c^4-12c^3+2c+1.
$$

Extend $h$ by zero at both endpoints and $f$ by zero at the left. For the latter use $-4c^4+2c^3+4c^2-1=-(2c-1)(2c^3-2c-1)$. If $h$ had two distinct interior zeros, those and its endpoints would force three interior zeros of $f$ by Rolle's theorem. Including the left endpoint of $f$ forces three distinct interior zeros of $P$.

To exclude them put $d=(2c-1)/(1-c)>0$. Then $P(c)=(1-c)^6 Q(d)$, where

$$
Q(d)=3d^6-10d^5-108d^4-244d^3-204d^2-32d+24.
$$

The derivative of $Q(d)/d$ is $d^4[15-Z(1/d)]$ with $Z(y)=40y+324y^2+488y^3+204y^4+24y^6$. Strict increase of $Z$ for positive arguments allows at most one stationary point, so at most two positive zeros. This contradiction bounds $h$ to at most one interior zero. Since $F$ is positive inside and zero at the endpoints, its maximum exists in the interior and is unique.

The [Lean proof](Record.lean) formalizes the polynomial obstruction and the Rolle and maximum argument from the continuity, endpoint and derivative-zero implications. The differentiations establishing those hypotheses are on paper. The [directed interval calculation](optimum.txt) uses outward integer rounding, integer square roots, an alternating arctangent series and the Machin formula for $\pi$. Opposite signs of $h$ bracket the unique optimizer and evaluation over the whole bracket gives

```math
0.9388953394856785765433037<c_*<0.9388953394856785765433039,
```

```math
0.01873080164500561891<F(c_*)<0.01873080164500561892.
```

This is a maximum of the **limiting worst-case probability**. At finite distance a different coin can do better. The optimizer is unique in $c$ after quotienting out phases. It is no claim about a universal speed constant.

## 3 · The earliest useful receiver

At the first possible arrival only a single complex amplitude is available. One input polarization has zero overlap. The next possible arrival is four ticks later. With $n=2L-1$, the two recorded rows by tick $2L+4$ are exactly

```math
Y_{\rm early}=c^n
\begin{pmatrix}
1&0\\
n s^2 c^2&s c^3
\end{pmatrix} C .
```

For the first row every step must go right. For the second, exactly one step went left. Going left at the very start contributes the term in $s c^3$. If the launch went right, the sole left step must occur at one of the $2L-1$ times from 2 through $2L$ to avoid earlier absorption. Each contributes an identical factor $s^2 c^2$. The determinant is nonzero whenever $`0<c<1`$. Thus this is the first deadline allowing any exact heralded transfer of the whole two-dimensional input.

Set $r=n(1-c^2)$, $t=1-r/n$. The dimensionless triangular factor has lower row $`(rt,\sqrt{r/n}\,t^{3/2})`$. Let $M_n$ be the largest eigenvalue of its Gram matrix. It is at least one. The determinant gives

$$
n p_{\rm early}=\frac{t^n r t^3}{M_n}
\ \longrightarrow\ H(r)=\frac{r e^{-r}}{1+r^2}.
$$

Here $p_{\rm early}$ is the smaller squared singular value. The convergence is uniform for $r$ in compact intervals by continuity and the elementary uniform limit of $(1-r/n)^n$. The bound $n p_{\rm early}\le r e^{-r}$ prevents maximizing sequences escaping to infinity. The derivative of $H$ has the sign of $1-r-r^2-r^3$, with exactly one positive root $`r_*=0.5436890127\ldots`$. Consequently every maximizing sequence satisfies

```math
(2L-1)(1-c_L^2)\longrightarrow r_*,
\qquad
(2L-1)\max_c p_{\rm early}\longrightarrow0.2436459719\ldots.
```

In particular $c_L\to1$. The endpoint $c=1$ itself loses the left input completely. The [deadline replay](deadline.txt) compares the transfer matrix with 96 walks and checks 48 complex coin transformations.

## 4 · The selection problem

At depth 64 the earliest two arrivals with a nearly optimized coin give a worst-case probability around 0.001894. At the same deadline the whole-lifetime limiting winner gives only about $5.08\times10^{-11}$. As depth grows the early winner sacrifices the eventual guarantee, which tends to zero by uniform convergence. Both devices obey the same rules of local reversible propagation. A proposal that the physical update is selected by reliable observation must specify a time horizon, a preparation class and a performance criterion, or derive those as part of the theory.
