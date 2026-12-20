# How far from the cut does the clock difference survive?

**20 December 2026 · Supplementary derivation [D] · [Wall limit](Limit.md) · [Independent arithmetic](distance.py)**

Move the walls away first. Change the stiffness at a **single site** a distance $p/2$ links from the cut, with $p=|2r-1|$ a positive odd integer. Integrate the signed first responses with measure $`m\,dm`$ up to **any fixed** $M>0$. In the scalar chain of the [wall calculation](Limit.md), let $R_p$ be the integrated direct clock divided by the integrated sharp entropy response. Both are negative. The prediction is

$$
\boxed{R_p=1+\frac{1}{10p^2}-\frac{587}{2800p^4}+O_M(p^{-6}).} \tag{1}
$$

Tripling the distance therefore reduces the leading excess by a factor of nine. The first two coefficients are independent of the chosen fixed upper mass. They are specific to this lattice, observable, perturbation and measure. The result does not compare any optimized strip with the sharp cut.

## A clock calibration without the entropy gradient

Use the exact half-chain input in [§4 of the wall calculation](Limit.md), from [Eisler and colleagues, equations 27–29](https://arxiv.org/pdf/2007.01804#page=8). Its multiplier $F$ obeys

$$
\frac1{F(m)}
=\frac{\mathrm{AGM}(1,k)}{\sqrt{k}}
=\mathrm{AGM}\left(1,\sqrt{1+m^2/4}\right),
\qquad k=e^{-2\mathrm{arsinh}(m/2)}.
$$

Here AGM denotes iteration of the arithmetic and geometric means to their common limit. The first equality follows directly from the elliptic integral. Indeed for $a,b>0$ write $J(a,b)=\int_0^\infty dx/\sqrt{(x^2+a^2)(x^2+b^2)}$. Substituting $y=(x-ab/x)/2$ and using evenness gives $J(a,b)=J((a+b)/2,\sqrt{ab})$. Iteration gives $\pi/(2\mathrm{AGM}(a,b))$. Taking $a=1,b=k$ and $x=k\tan\theta$ gives the required elliptic integral. One iteration and homogeneity give the second equality.

In particular, the reciprocal lies between $(1+m^2/4)^{1/4}$ and $(1+\sqrt{1+m^2/4})/2$. Two more iterations agree through fourth order, so Taylor expansion with these bounds gives

$$
1-F(m)=\frac{m^2}{16}-\frac{9m^4}{1024}+O(m^6).
$$

A single calibration at all masses would overlook this dependence.

## The large-distance expansion

In equation (5) of the wall calculation set $\rho=\sqrt{m^2+\omega^2}$, $t=\omega/\rho$, $x=2p\mathrm{arsinh}(\rho/2)$, $z=x/(2p)$, $u=1-t^2$. Then $m=2\sinh(z)\sqrt u$ and $`m\,dm\,d\omega=\rho^2\,d\rho\,dt`$. Apart from the same factor $-1/(16p)$, write the two integrals as $D$ and $D-A$, with

```math
W=e^{-x}\mathrm{sech}\, z\left(1+2p\tanh(z)t^2\right),
\quad D=\int W\,dx\,dt,\quad A=\int W(1-F(m))\,dx\,dt .
```

The domain is $x\ge 0$, $0\le t\le1$, $m\le M$. Put $q=p^{-2}$. To sufficient order,

$$
e^xW=1+xt^2-q\left(x^2/8+5x^3t^2/24\right)+O((1+x)x^4 q^2),
$$

$$
1-F(m)=qx^2u/16+q^2x^4\left(u/192-9u^2/1024\right)+O(x^6q^3).
$$

Choose $`0<c<2\mathrm{arsinh}(M/2)`$. On $x\le cp$ the cap is inactive. Taylor remainders on this compact $z$ interval are uniform in $t$, using $\tanh(z)/z$ at zero by continuity. The error in the product for $A$ is bounded by a constant times $e^{-x}(1+x)x^6q^3$. The exact tails beyond $cp$ are bounded by the integral of $e^{-x}(1+x)$ there. The polynomial tails also decay exponentially. It is therefore legitimate to integrate each displayed coefficient on the full rectangle. Using $`\int e^{-x}x^at^b\,dx\,dt=a!/(b+1)`$ gives

$$
D=\frac43-\frac23q+O(q^2),\qquad A=\frac{2}{15}q-\frac{151}{420}q^2+O(q^3).
$$

Expanding $1+A/(D-A)$ proves (1). No fourth-order term of $D$ is needed.

## A way to test the coefficient

Use measurements at $p$ and $3p$ in the same model, with the same cap, after controlling the walls. The combination $9p^2(R_p-R_{3p})/8$ tends to $1/10$ and cancels a common additive offset. An unknown multiplicative calibration survives. One can also test $p^4(R_p-1-1/(10p^2))$ against $-587/2800$ if the precision suffices. No bound on the distance needed by a laboratory instrument is claimed.

| $p$ | $p^2(R_p-1)$ at $M=1$ | Fourth-order test | $p^2(R_p-1)$ at $M=10/p$ |
| ---: | ---: | ---: | ---: |
| 11 | 0.09825013 | −0.21173452 | 0.09814686 |
| 41 | 0.09987566 | −0.20901518 | 0.09970411 |
| 161 | 0.09999191 | −0.20960195 | 0.09982158 |
| 641 | 0.09999949 | −0.20964027 | 0.09982924 |

A cap $M=C/p$ changes the leading coefficient. In the limiting integrals retain only $x\sqrt{1-t^2}\le C$. The coefficient is the weighted mean of $x^2(1-t^2)/16$ on this domain with weight $e^{-x}(1+xt^2)$. This follows by dominated convergence since $p^2(1-F)\le p^2m^2/16\le C^2/16$ there. A finite cap removes the upper tail of the averaged variable, so the mean is strictly smaller. Moving a wide Gaussian source also changes the question. The result for the Gaussian at distance 20 in [Limit.md](Limit.md) uses its full profile.

Run `python -B distance.py` with NumPy. It checks the coefficients with rational arithmetic and integrates the exact transformed equations at orders 64 and 96. Truncating $x$ at 60 costs at most $62e^{-60}$ in each unscaled integral. The decimal comparison is a numerical check. The derivation rests on the stated chain and its published half-chain generator.
