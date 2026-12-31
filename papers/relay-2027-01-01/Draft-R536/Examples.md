# Two exact minimum errors

For a fixed binary reader with no monotonicity constraint, [the integral formula](Optimal.md) gives the following total errors over the entire two-sided orbit. The circle measure is $d\theta/(2\pi)$, and the logarithm is natural.

```math
\begin{aligned}
f_1(e^{i\theta})&=1+\cos\theta,
&E_*(f_1)&=\frac12-\frac1\pi,\\
f_2(e^{i\theta})&=\frac{(2+2\cos\theta)^2}{6},
&E_*(f_2)&=1-\frac{2}{3\pi}\big(3\sqrt 2-\log(1+\sqrt 2)\big).
\end{aligned}
```

Both densities have mean one. They vanish at $-1$ to orders two and four, respectively. The second example has $`E_*(f_2)\approx0.286716967956`$. Its optimal globally monotone cost is $D(\sqrt{f_2})=1/3$ from the Fourier coefficients $(1,2,1)/\sqrt6$ at $-1,0,1$. Thus allowing arbitrary effects saves about $0.04661637$ in total error.

## Reducing the circle integral

Write $x=\cos\theta$, $y=\cos\phi$ and $d\nu(x)=dx/(\pi\sqrt{1-x^2})$ on $(-1,1)$. Let $a(x)$ denote either $1+x$ or $\frac23(1+x)^2$. As in [equation (1)](Optimal.md), put

$$
j(a,b)=a\log\frac{2a}{a+b}+b\log\frac{2b}{a+b}
$$

with continuous extension at zero. Conditional on $x,y$, the signs of the two sines are independent and uniform. With $h=\sqrt{(1-x^2)(1-y^2)}$, the mean reciprocal squared chord for $x\ne y$ is

$$
\frac14\left(\frac1{1-xy-h}+\frac1{1-xy+h}\right)
=\frac{1-xy}{2(x-y)^2}.
$$

Integrate this kernel times $j(a(x),a(y))$ against $d\nu(x)d\nu(y)$. The two identities

$$
\frac{d}{dx}\frac{\sqrt{1-x^2}}{x-y}
=-\frac{1-xy}{\sqrt{1-x^2}(x-y)^2},
\qquad
\partial_a j(a,b)=\log\frac{2a}{a+b}
$$

give, by parts in $x$,

```math
E_*=\frac12\int_{-1}^1(1-x^2)a'(x)
\int_{-1}^1\frac{\log(2a(x)/(a(x)+a(y)))}{x-y}\,d\nu(y)\,d\nu(x).
\tag{1}
```

For fixed interior $y$, the endpoint terms vanish by the square root, and $j(a(x),a(y))=O((x-y)^2)$ near $y$ by Taylor expansion. Thus the boundary terms at the cut $x=y$ also vanish. The logarithmic quotient in (1) is nonnegative since $a$ increases, so Tonelli permits the displayed order. No principal value is needed.

## Evaluating the logarithmic quotient

For the two choices indexed by $p=1,2$, set

$$
\lambda_1=2+x,\qquad \lambda_2=1+i(1+x).
$$

For fixed $`-1<x<1`$, the numerator of the inner integral in (1) equals

```math
p\,\mathrm{Re}\big(\log(\lambda_p+x)-\log(\lambda_p+y)\big).
```

For $p=1$ this follows by division. For $p=2$ use $|\lambda_2+x|^2=2(1+x)^2$ and $|\lambda_2+y|^2=(1+x)^2+(1+y)^2$. Use principal logarithms and square roots throughout. With $\lambda=\lambda_p$, integrate along the horizontal ray from $\lambda$ towards $+\infty$ to obtain

```math
\begin{aligned}
\int_{-1}^1
\frac{\log(\lambda+x)-\log(\lambda+y)}{x-y}\,d\nu(y)
&=\int_\lambda^\infty\frac{1}{s+x}
  \int_{-1}^1\frac{d\nu(y)}{s+y}\,ds\\
&=\int_\lambda^\infty\frac{ds}{(s+x)\sqrt{s^2-1}}.
\end{aligned}
```

Indeed the integral in $s$ of $1/((s+x)(s+y))$ gives the difference quotient. For each fixed $x$ the integrand is bounded uniformly in $y$ on bounded pieces of the ray and decays as $O(|s|^{-2})$. For real $s>1$, the substitution $y=\cos\phi$, $v=\tan(\phi/2)$ gives

$$
\int_{-1}^1\frac{d\nu(y)}{s+y}
=\frac2\pi\int_0^\infty\frac{dv}{s+1+(s-1)v^2}
=\frac1{\sqrt{s^2-1}}.
$$

Analytic continuation in $`\mathrm{Re}\,s>1`$ and continuity at $\lambda_2$ give the identity along the complex ray as well.

Now $r=\sqrt{(s-1)/(s+1)}$ changes the integral along the ray to

```math
\int_{r(\lambda)}^1\frac{2\,dr}{1+x+(1-x)r^2}
=\frac{2}{\sqrt{1-x^2}}\big(A(x)-B_p(x)\big),
```

where

```math
\begin{aligned}
A(x)&=\arctan\sqrt{\frac{1-x}{1+x}}=\tfrac12\arccos x,\\
B_1(x)&=\arctan\sqrt{\frac{1-x}{3+x}},&
B_2(x)&=\arctan\sqrt{\frac{1-x}{1+x-2i}}.
\end{aligned}
```

The arguments of the arctangents along the path have positive real part. Use the analytic branch agreeing with the real arctangent on the positive real axis. Substitution in (1) gives

```math
E_*(f_p)=\frac p\pi\int_{-1}^1 a'(x)
\big(A(x)-\mathrm{Re}\,B_p(x)\big)\,dx.
```

For $b_1=3$ and $b_2=1-2i$, differentiation gives

$$
A'(x)=-\frac1{2\sqrt{1-x^2}},\qquad
B_p'(x)=-\frac1{2\sqrt{(1-x)(b_p+x)}}.
$$

The derivatives are integrable. At $x=1$ both angles vanish, and at $x=-1$ they stay bounded while $a(-1)=0$. Integrate by parts once more, using $`\int a\,d\nu=1`$, to find

```math
E_*(f_p)=\frac p2-\frac p{2\pi}\mathrm{Re}\,
\int_{-1}^1\frac{a(x)}{\sqrt{(1-x)(b_p+x)}}\,dx.
\tag{2}
```

## The two remaining integrals

Put $u=(1-x)/2$. For $p=1$ the integral in (2) becomes

```math
2\int_0^1\frac{1-u}{\sqrt{u(2-u)}}\,du
=2\big[\sqrt{u(2-u)}\big]_0^1=2,
```

giving $`E_*(f_1)=1/2-1/\pi`$. More generally, replacing $\theta$ by $q\theta$ for any positive integer $q$ multiplies either optimum by $q$. In the phase integral in [Optimal.md](Optimal.md), the Fourier coefficient of $\arctan(f/t)$ at $k$ moves to $qk$, so the weight $|k|$ is multiplied by $q$.

For $p=2$, let $c=1-i$ and define

```math
I_j=\int_0^1\frac{u^j}{\sqrt{u(c-u)}}\,du .
```

The integral in (2) is $\frac83(I_0-2I_1+I_2)$. Differentiating $2\arctan\sqrt{u/(c-u)}$ gives the integrand of $I_0$, so

$$
I_0=2\arctan(e^{i\pi/4})
=\frac\pi2+i\log(1+\sqrt2).
$$

The last equality follows from $2\arctan z=(\log(1+iz)-\log(1-iz))/i$. For $j=1,2$, integrate the derivative of $u^{j-1}\sqrt{u(c-u)}$ on $[0,1]$ to get

$$
j I_j=(j-\tfrac12)c I_{j-1}-\sqrt{c-1}.
$$

Consequently

```math
\begin{aligned}
I_0-2I_1+I_2
&=\left(1-c+\tfrac38 c^2\right)I_0
+\left(\tfrac32-\tfrac34c\right)\sqrt{c-1}\\
&=\tfrac i4 I_0+\tfrac{3\sqrt2}{4}.
\end{aligned}
```

Taking the real part in (2) proves the second value.

## Numerical cross-check

[The script](optimum.py) compares the finite-window spectral optimum with a chord sum on two staggered grids and an independent quadrature of the phase integral. The [transcript](optimum.txt) includes a density vanishing on a semicircle and polynomials with complex coefficients. For $f_2$ both quadratures agree with the closed form to within $10^{-11}$. For $f_1$ and its frequency-three variant, the script checks the extrapolation $(4C_{768}-C_{384})/3$ of the staggered chord sums against the exact answers. These are floating-point comparisons. They provide no rigorous bound on the quadrature error or the tail of a finite window.
