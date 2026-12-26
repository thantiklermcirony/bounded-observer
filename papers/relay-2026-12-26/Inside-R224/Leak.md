# How large is the response where it should be silent?

[Guide](README.md) · [Interactive calculation](index.html) · [Signal lemma](Signal.md) · [Independent evaluations](leak.py) · [Output](leak.txt)

The [main result](Matter.md) excludes the product geometry with no choice of spectral weights once the two ordering requirements hold. Here we pick **one** simple spectrum to calculate a number. This number is model-dependent.

## 1 · Exactly stable frequencies

For the alternative, use $y_i=E+u_i\cdot p$ with $u_i$ the four sign triples with positive product. The mass-one band has $\prod_i y_i=1$ and each $y_i>0$. Choose dual coordinates for the displacement so the phase is $\sum_i y_i x_i$. Laboratory time equals $\sum_i x_i$ and the position is $-\sum_i u_i x_i$.

Consider the positive measure

$$
 d\mu=\delta(y_1y_2y_3y_4-1)\prod_i\mathbf1_{y_i>0}dy_i .
$$

In the first three log coordinates this is ordinary volume, with the fourth log equal to minus their sum. The portion inside a ball of radius $R>1$ has volume at most $(4\log R)^3$, so the measure is tempered. This choice keeps only stable positive frequencies. Use $W(x)=\int e^{iy\cdot x}d\mu(y)$, $F(x)=W(x)-W(-x)$. The displayed real signal is $F/(2i)=\Im W$.

## 2 · A finite inequality

For $z_i$ with positive real parts damp by $\exp(-\sum_i z_i y_i)$. The transform is

```math
 I(z)=\frac{1}{2\pi i}\int_{\Re s=1/2}
 \Gamma(s)^4\exp\!\left(-s\sum_i\log z_i\right)ds .
```

For positive real $z_i$ this follows by scaling $w_i=z_i y_i$ and Mellin inversion in the product $\prod z_i$. The delta Jacobian cancels the volume Jacobian and the Mellin transform is four independent gamma integrals. Analytic continuation gives the formula on the right half-planes, with the **sum** of the principal logs. Stirling decay gives local uniform convergence as long as the absolute sum of arguments in the sense $|\sum_i\arg z_i|$ stays below $2\pi$.

Set $z_i=\epsilon-i x_i$ and take $\epsilon\downarrow0$. On compact subsets of any open mixed-sign sector the integral and derivatives converge, agreeing with the tempered boundary value. Write $r=\prod_i |x_i|$. With two plus and two minus signs the sum of arguments is zero, so the integral is real and the signal is exactly zero. With three plus and one minus it is $-\pi$, so the log parameter is $\log r-i\pi$. Reversing all signs reverses the signal.

In the latter three-plus case move the contour to $-1/2$. The only pole crossed is at zero. Use $\log\Gamma(1+s)=-\gamma s+\zeta(2)s^2/2-\zeta(3)s^3/3+O(s^4)$, with Euler's constant $\gamma$. The imaginary part of the residue is

$$
 P(r)=\frac{\pi}{2}(\log r+4\gamma)^2+\frac{\pi^3}{6}.
$$

Indeed it comes from the cubic coefficient $B^3/6+2\zeta(2)B-4\zeta(3)/3$ for $B=-\log r-4\gamma+i\pi$. By reflection and recurrence $|\Gamma(-1/2+it)|^4=\pi^2/[(1/4+t^2)^2\cosh^2(\pi t)]$. Bounding the inverse squared quadratic by 16 and using $`\int_{\mathbb R} e^{-\pi t}/\cosh^2(\pi t)\,dt=1`$ gives

$$
 \boxed{P(r)-8\pi\sqrt r\ \le\ \Im W(x)\ \le\ P(r)+8\pi\sqrt r.}
$$

For $`0<r\le1/25`$ the lower bound is positive even on dropping the square term, since $\pi^2>48/5$. At $r=0.01$ the interval is approximately $[10.937,15.964]$, while direct quadrature gives $12.7141$. At $r=1$ the bound straddles zero and the numerical signal has changed sign. A single null or the wrong direction could miss the effect entirely.

## 3 · Consequences and limitations

Take $x=(a,a,a,-3a)$, $a>0$, so $r=3a^4$. Laboratory time is exactly zero and position is nonzero. The signal stays strictly positive on a whole open neighbourhood for sufficiently small $a$. Integrating against a nonnegative compact bump of unit mass inside it gives a positive result. Two small separated positive test functions can likewise keep all differences inside it. This violates **every** finite laboratory front with a pointlike origin for this spectrum, including fronts wider than the product cone. One can center the bumps at slightly positive time. For mass $m$ the change $y\mapsto y/m$ replaces $r$ by $m^4r$. For a finite positive mixture with bounded positive masses the sign therefore persists at sufficiently small separations.

A coupling or calibration factor scales the result. A nonzero commutator is an obstruction to exact local commutativity. A usable message still requires a preparation, a readout and enough sensitivity. This calculation supplies no measured superluminal effect in nature. For general arbitrary weights the [line proof](Signal.md) requires a compatible silent region and gives no universal numerical amplitude.

## 4 · How the interactive calculation evaluates the curve

For the three-plus case shift the line further left to $-k-1/2$. Summing the poles at $0,-1,\ldots,-k$ gives

$$
 \sum_{n=0}^k\frac{(-r)^n}{(n!)^4}
 \left(\frac{\pi}{2}(-\log r+4H_n-4\gamma)^2+\frac{\pi^3}{6}+2\pi H_n^{(2)}\right)
$$

where $H_n$ and $H_n^{(2)}$ sum $1/j$ and $1/j^2$ up to $n$, starting with empty sums. The formula follows by recurrence from the zero pole, expanding $\prod_{j=1}^n(1-s/j)^{-4}$ in the local variable. The same recurrence on the vertical line bounds the remaining absolute error by $8\pi\sqrt r\ r^k/\prod_{j=1}^k(j+1/2)^4$. The display uses $k=7$ and ordinary floating point. Its shaded band shows the much wider one-pole bound in section 2. The separate Python calculation integrates the original contour and checks against a Meijer G function.
