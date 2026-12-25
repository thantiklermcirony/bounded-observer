# How many coefficients reveal another direction?

**R180 · Exact series calculation**  
[Guide](README.md) · [Full inverse theorem](Layer.md) · [Forward and inverse replay](series.py) · [Recorded checks](series.txt)

For the nested periodic layers of [Layer §§1–3](Layer.md), depth $D$ is identifiable from the expansion of the point impedance $f_0(s)$ through $s^{-(3D+1)}$. This order is sharp when the masses and springs are unknown. For a point, wire, sheet and volume the decisive term can be the tenth inverse power. In the directly related point resolvent $g_0=1/f_0$ it can be the fourteenth.

These statements assume exact asymptotic coefficients in the specified family. They do not count experimental shots. All circumferences disappear from these coefficients. The separate length recovery uses the full response.

## 1. The forward map

Put $x=1/s$, $R_j=f_j(s)-s^2$ and $G_j=(1+x^2R_j)^{-1}$, so $1/f_j(s)=x^2G_j$. Brackets $[x^n]$ take a coefficient. Start with $R_D=m_D^2$. For each interface $j=D,\ldots,1$ the forward map is
$$
 [x^{n+1}]S_j=\frac{C_{n+2}}{c_j}[x^n]G_j,\qquad
 R_{j-1}=m_{j-1}^2+\frac{1}{1/\kappa_j+S_j},\qquad [x^0]S_j=0.      \tag{1}
$$
Here $\kappa_j,c_j>0$ are the spring and the speed of the newly added direction, retained on all subsequent layers. Unit kinetic density and ordinary coordinate length measure are essential.

For an independent check of the sum in (1), a term $r^{-\ell}$ at $r^2=s^2+(2\pi c_j n/L_j)^2$ contributes

```math
 \frac{s^{1-\ell}}{2\pi c_j}\,h\sum_{n\in\mathbb Z}g(nh),
 \qquad h=\frac{2\pi c_j}{L_j s},\quad g(y)=(1+y^2)^{-\ell/2}.
```

For $\ell\ge2$ every derivative of $g$ is integrable. The difference of the trapezoid sum $h\sum g(nh)$ and the integral is $\int W_h g'$ where $W_h(y)=y-(n+1/2)h$ in cell $[nh,(n+1)h)$. This follows by integration by parts on each cell. The sawtooth has mean zero over a period. Repeatedly take a periodic primitive with mean zero and integrate by parts. Each primitive gains one factor of $h$ in the sup norm. Hence the difference is $O(h^N)$ for every fixed $N$. A remainder $O(r^{-\ell-1})$ sums to $O(s^{-\ell})$ by integral comparison. This proves the coefficient rule at each finite order, with no assumption of convergence of the power series.

The constants are
$$
 C_\ell=\frac1{2\pi}\int_{\mathbb R}(1+y^2)^{-\ell/2}dy,\qquad
 C_2=\tfrac12,\quad C_3=1/\pi,\quad C_{\ell+2}=\frac{\ell-1}{\ell}C_\ell .
$$
The recurrence follows by integrating the derivative of $y(1+y^2)^{-\ell/2}$. Every $C_\ell$ is positive.

## 2. Recovery without a depth input

The first two coefficients of $G_j$ are $1,0$. Thus at a nonterminal layer write
$$
 R_{j-1}=H-Ax+Bx^2+O(x^3).
$$
Equation (1) gives $A=\kappa_j^2/(2c_j)$ and $B=\kappa_j^3/(4c_j^2)$. Recover
$$
 \kappa_j=A^2/B,\qquad c_j=A^3/(2B^2),\qquad m_{j-1}^2=H-\kappa_j .
$$
The next step is triangular. Form $S_j=1/(R_{j-1}-m_{j-1}^2)-1/\kappa_j$, divide the coefficients in (1) by their known factors, and compute $R_j=(1/G_j-1)/x^2$. Through order $N$ of $R_{j-1}$ one obtains order $N-1$ of $G_j$ and order $N-3$ of $R_j$.

Stop at the first layer with zero linear coefficient. Under the family assumptions it must be terminal, since every further spring would contribute $-A<0$. Its constant is the final squared mass. An unavailable linear coefficient is **insufficient data**. Starting at order $3D+1$ leaves order one at depth $D$, proving sufficiency without supplying $D$ to the inverse algorithm.

## 3. Exact obstruction and attenuation

Suppose two children first differ by $\Delta R_j=a x^r+O(x^{r+1})$ for $r\ge0$, with identical parent parameters. Then $\Delta G_j$ starts with $-a x^{r+2}$. Equation (1) gives

```math
 \Delta R_{j-1}=a\,\frac{\kappa_j^2}{c_j}\,C_{r+4}\,x^{r+3}
                       +O(x^{r+4}).                                 \tag{2}
```

Choose $`0<\delta<m_D^2`$. Reduce the terminal squared mass by $\delta$ and append another positive layer with spring $\delta$, speed $c_{D+1}>0$ and any positive squared mass. The old and new constants agree on layer $D$. The deeper model minus the original has leading point difference
$$
 -\frac{\delta^2}{2c_{D+1}}
 \left(\prod_{j=1}^D\frac{\kappa_j^2}{c_j}\right)
 \left(\prod_{j=1}^D C_{3j+2}\right)x^{3D+1}.                       \tag{3}
$$
Thus the entire prefix through order $3D$ can coincide. For the point resolvent, taking the reciprocal negates the leading difference and adds four powers because both impedances start with $x^{-2}$.

There is a scale cost even when all springs and speeds equal one. The recurrence gives $C_\ell C_{\ell+1}=1/[2\pi(\ell-1)]$. Strict decrease of $C_\ell$ yields
$$
 0<\prod_{j=1}^D C_{3j+2}<
      (6\pi)^{-D/2}/\sqrt{D!}\qquad(D\ge1).
$$
The first revealing coefficient itself can therefore be very small before multiplication by the inverse power of $s$. For $D=3$ with unit springs, speeds and $\delta$, (3) is $-4x^{10}/(189\pi^2)$. This is a statement about high-frequency sensitivity. Measurements at other frequencies can have different stability.

## 4. Reproducibility

Run `python -B series.py` with the standard library. The replay keeps exact rational Laurent polynomials in $z=1/\pi$, including negative powers during inversion. Every coefficient division by a polynomial is checked to have a nonzero monomial denominator. No floating-point value of $\pi$ is used.

It reconstructs unit-speed examples at depths zero through eight and unequal rational parameters at depths one through six. For each case it also builds the deeper competitor, checks the entire shared prefix, verifies (3) and the four-power shift of the resolvent, and confirms that the shorter input cannot certify termination. The infinite-sum estimate and general depth proof are written arguments.
