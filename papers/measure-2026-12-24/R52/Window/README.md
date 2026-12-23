# Finite timing and parameter tolerances for the transfer

**R52 · Two rigorous operating ranges**  
[Exact rational checks](check.py) · [Results](results.txt)

Write $\psi=(L,S)$, $p=|S|^2$, $x=1/b$, and use dimensionless proper time $\sigma$. Assume

```math
 i\dot\psi=\Omega H\psi,\qquad
 H=\begin{pmatrix}x&kx\\kx&m+k^2x\end{pmatrix},\qquad
 \dot x=-xh,\qquad h=\sqrt{(1+x^3)^2+\lambda x^3 e},\quad
 e=\langle\psi,H\psi\rangle.
```

Launch at $x=1,\ \psi=(1,0)$. In both ranges allow **any $\Omega\ge750000$ and $0<\lambda\le1$**. The parameters are constant during each run.

| Choice of read | Range of $k$ | Range of $m$ | Early condition |
|---|---|---|---|
| Calibrated to the actual $k,m$ | $[0.006,0.021]$ | $[0.42,0.54]$ | $`\lvert b/b_*-1\rvert\le0.03k`$ |
| One fixed scale interval | $[0.0196,0.0204]$ | $[0.4998,0.5002]$ | $0.512\le x\le0.5122$ |

Here $`b_*=(1-k^2-2k/\sqrt3)/m`$. Both rows give

```math
 \boxed{0.2<p<0.3\ \text{throughout the early interval},\qquad
  1-p<0.0049\ \text{whenever } x\le1/4.}
```

The calibrated interval includes $`|\sigma-\sigma_*|\le0.02k`$ about the actual crossing of $`b_*`$. At $k=1/50$ this is a time half-width of $0.0004$. The crossing time itself depends on the load. The fixed scale interval allows independent parameter and scale errors simultaneously. It requires a more precise mass parameter. No choice of an oscillation phase is required.

## 1. A bound using the falling expansion rate

Norm is conserved and $\dot e=\dot x |L+kS|^2\le0$, so $0\le e\le1$. Hence $xh$ decreases and
$$
 1\le h\le \min(\sqrt5,1+3x^3/2).
$$
In particular $x$ crosses each positive target below one exactly once. Let
$$
 G=\sqrt{((1-k^2)x-m)^2+4k^2x^2},\qquad
 \cos(2\theta)=((1-k^2)x-m)/G,\quad \sin(2\theta)=2kx/G .
$$
The upper eigenvector is $(\cos\theta,\sin\theta)$, the lower is $(-\sin\theta,\cos\theta)$, and $\dot\theta=kmxh/G^2>0$. Remove both dynamical phases from the instantaneous amplitudes $a,c$ in that order. Direct differentiation gives
$$
 \dot c=-\dot\theta e^{-i\phi} a,\quad
 \dot a=\dot\theta e^{i\phi} c,\qquad \dot\phi=\Omega G .
$$
Use $d=\sup|c|$ up to any finite endpoint. At launch $|c(0)|=\sin\theta(0)\le k/(1-k^2-m)$ by the half-angle formula.

Set $q=\dot\theta/(\Omega G)$. On a subinterval $[A,B]$ write $q=f g$ where $f=kmxh/\Omega$ is decreasing and $g=G^{-3}$ first increases then decreases, allowing either part to be empty. This follows from the quadratic form of $G^2$ and monotonicity of $x$. Therefore

```math
 q(A)+q(B)+\int_A^B |\dot q|
 =2q(A)+2\int_A^B(\dot q)_+\le2 f(A)\max_{[A,B]}g.
```

Integration by parts in the equation for $c$ bounds its change by the left side plus $\int_A^B q|\dot a|$. Over the whole run $\int|\dot a|\le d\pi/2$.

Split the range at $x_c=9m/8$. For $x\ge x_c$, $xh\le9/4$ and $G\ge m(1-9k^2)/8$. For $x\le x_c$, use $xh\le x_c(1+3x_c^3/2)$ and $G\ge 2km/(1+k^2)$ by completing the square. Thus the sum of the two bounds for $f(A)\max g$ is at most
$$
 \eta=\frac{1}{750000}\left[
 \frac{1152k}{m^2(1-9k^2)^3}
 +\frac{9(1+k^2)^3[1+3(9m/8)^3/2]}{64 k^2m}\right].
$$
This remains valid for a partially traversed range. Summing and using $\pi/2<11/7$ gives
$$
 d\le\frac{k}{1-k^2-m}+(2+11d/7)\eta .
$$

## 2. Four corners suffice for a continuum

Set $D=0.0482$ in the calibrated box and $D=0.044$ in the fixed box. Define
$$
 A_D=\frac{k}{1-k^2-m}+(2+11D/7)\eta .
$$
The rational checks at all four corners of each box give

```math
 11\eta/7<1,\qquad A_D<D,\qquad A_D+\frac{k}{4m-1}<0.07 .
```

Each left side is convex in either variable with the other held fixed. For $\eta$ the $m$ dependence is a positive sum of powers $m^{-2},m^{-1},m^2$. In $k$ use the positive power series for $k/(1-9k^2)^3$ and the expansion $k^{-2}+3+3k^2+k^4$ of $(1+k^2)^3/k^2$. The other terms are separately convex by differentiation. Linear interpolation in the two coordinates bounds each value by the maximum corner value.

The inequality for $d$ now gives $`d<D`$, then $d\le A_D$. For $x\le1/4$ the upper eigenstate has first component
$$
 \cos\theta\le\frac{kx}{m-(1-k^2)x}\le\frac{k}{4m-1}.
$$
Consequently $|L|<0.07$ for all such times.

## 3. Timing without a phase assumption

Put $u=(1-k^2-mb)/(2k)$. The upper eigenstate has
$$
 s^2=\sin^2\theta=\frac12\left(1-\frac{u}{\sqrt{1+u^2}}\right).
$$
This decreases with $u$. For the calibrated interval $|u-1/\sqrt3|\le0.015$ since $`mb_*<1`$. This places $u$ strictly between $0.562$ and $0.60$. Within the interval $x=m/(1-k^2-2ku)<0.56$, hence $h<1.3$. Up to a first exit in either direction within time $0.02k$ one would have $`|\log(b/b_*)|\le0.026k`$, giving $`|b/b_*-1|\le0.026k/(1-0.026k)<0.03k`$, a contradiction. For the fixed interval, $u$ increases with $x$ and decreases with $m,k$ there, so evaluation at corners gives $`0.554<u<0.608`$.

The following bounds follow by squaring positive rationals in the formula for $s^2$.

| Read | Lower bound on $s$ | Upper bound on $s$ | Upper bound on $\cos\theta$ |
|---|---:|---:|---:|
| Calibrated | 0.492 | 0.5051 | 0.871 |
| Fixed | 0.490 | 0.508 | 0.872 |

Finally $|a|\ge1-D^2$ and the two eigenstate contributions to $S$ obey
$$
 s(1-D^2)-D\cos\theta\le |S|\le s+D\cos\theta .
$$
Substitution and squaring prove both early bounds, allowing arbitrary relative phase. Every inequality is pointwise, so averaging probabilities over read times supported in the indicated window preserves the bounds. Jitter outside the interval, measurement backreaction and time-varying matrix parameters need separate estimates.

Run **python -B check.py** with standard Python 3 and assertions enabled. All certificates use fractions, with rounding only for display.
