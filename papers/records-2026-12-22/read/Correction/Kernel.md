[All studies](../../ORDER.md) · [Original source](../../collection/Correction/Kernel.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much of a spatial record reaches a point?

[Guide](README.md) · [Field and geometry](Geometry.md)

**Every part of the initial interval contributes with positive weight.** A fraction $t^{-1/2}$ of the weight travels on two sharp fronts. The rest spreads through the interval. At a fixed separation the interior density decreases strictly after the front arrives, even while the total interior weight grows.

## 1. Exact solution

In the area coordinates of the [field equations](Geometry.md), set the initial time to one. For a bounded continuous scalar or vector $h$ on the line solve
$$
 B_{tt}+B_t/t=B_{xx},\qquad B(1,x)=h(x),\qquad B_t(1,x)=0 .
$$
The solution is classical for smooth data. For continuous data the equation and initial velocity are understood in distributions. Write $R=t-1$ and let $`\langle f\rangle=(2/\pi)\int_0^{\pi/2} f(a)\,da`$. Then

```math
 B(t,x)=\frac{h(x-R)+h(x+R)}{2\sqrt t}
       +\int_{-R}^R k(t,r)h(x-r)\,dr ,
```

$$
 \boxed{\displaystyle
 k(t,r)=\frac1{4\sqrt t}
 \left\langle\frac{1-Aw}{(1+dw)^{3/2}}\right\rangle,\qquad
 w=\sin^2 a,\quad A=\frac{1-1/t}{2},\quad
 d=\frac{R^2-r^2}{4t}.}
$$
The density is zero outside the interval. Its interior limit at either end is $(3+1/t)/(16\sqrt t)$. The endpoint masses are separate. For initial time $T>0$ replace $R$ by $t-T$, $\sqrt t$ in the front term by $\sqrt{t/T}$ and the density by $T^{-1}k(t/T,r/T)$.

## 2. Derivation and sign check

Set $`v=\sqrt t\,B`$. Then $v_{tt}-v_{xx}+v/(4t^2)=0$ with initial data $(h,h/2)$. For $t>s>0$ define

```math
 u=\frac{(t-s)^2-r^2}{4ts},\qquad
 F(u)=\langle(1+uw)^{-1/2}\rangle,\qquad
 G(t,s,r)=\tfrac12\mathbf 1_{|r|<t-s}F(u).
```

Inside the cone, $t^2(u_t^2-u_r^2)=u(1+u)$ and $t^2(u_{tt}-u_{rr})=1+2u$. Direct differentiation gives
$$
 u(1+u)F''+(1+2u)F'+F/4
 =\tfrac14\left\langle\frac{d}{da}
 \frac{\sin a\cos a}{(1+u\sin^2 a)^{3/2}}\right\rangle=0 .
$$
Thus $G$ solves the transformed equation. The characteristic boundaries contribute no source for $t>s$ since $F=1$ along each. As $t$ decreases to $s$, convolution with $G$ over the shrinking interval gives initial displacement zero and initial velocity the identity. In kernel notation $G(s,s)=0$, $G_t(s,s)=\delta_0$ and $G_{tt}(s,s)=0$ by the equation. Differentiating the first two diagonal identities gives $-G_s$ initial data $(\delta_0,0)$.

Hence the kernel for $B$ is $t^{-1/2}(-G_s+G/2)$ at $s=1$. Differentiating the indicator gives both positive front masses. Inside, $u=d$ and $u_s=-d-A$, so $F-2u_s F'=\langle(1-Aw)(1+dw)^{-3/2}\rangle$. This proves the formula. Uniqueness follows by spatial Fourier transformation of the compactly supported fundamental kernels and uniqueness of each time equation. Convolution extends the result to bounded continuous data by local smooth approximation.

## 3. Probability and displacement

Let $X_t$ start at zero at time one. Its velocity $V_t$ starts at either sign of one with equal probability and reverses at independent Poisson events of rate $1/(2t)$. For the joint position measures $p_\pm$ with velocity $\pm1$, transport and switching give
$$
 \partial_t p_\pm\pm\partial_r p_\pm=(p_\mp-p_\pm)/(2t).
$$
Their sum $p$ and difference $j$ obey $p_t=-j_r$, $j_t=-p_r-j/t$. Therefore $p$ solves the same equation with data $(\delta_0,0)$ and is exactly the kernel above. No reversal has probability $\exp(-\int_1^t ds/(2s))=t^{-1/2}$. In particular

```math
 \int_{-R}^R k(t,r)\,dr=1-t^{-1/2},\qquad
 B(t,x)=\mathbb E\,h(x-X_t).
```

This is a probability representation of deterministic propagation. For background on the inverse-time switching law see [Garra and Orsingher](https://arxiv.org/abs/1411.0648). Starting at positive time retains the front masses.

The support is exactly $[-R,R]$. The value of $B$ stays in the closed convex hull of the data on $[x-R,x+R]$. For a lifted field with $\psi_x(1,x)=h(x)$ and $\psi_t(1,x)=0$, the same average acts on $\psi(1,\cdot)$ and $\psi_t(t,x)=-\mathbb E[V_t h(x-X_t)]$. The mean displacement vanishes by symmetry. Its second moment $M$ satisfies $M''+M'/t=2$ by integrating the equation against $r^2$, with both initial values zero. Consequently

```math
 M=(t^2-1)/2-\log t,\qquad
 |\psi(t,x)-\psi(1,x)|\le \|h\|_\infty\sqrt M .
```

## 4. Decay and bounds

At fixed $r$ after arrival, $A$ increases, $d_t=(t^2-1+r^2)/(4t^2)>0$ and the prefactor decreases. Thus $k$ is strictly decreasing there. This need not hold for the full average as its support grows.

For $L=\sqrt{(t+1)^2-r^2}=2\sqrt{t(1+d)}$ one has
$$
 \boxed{\frac1{\pi L}\le k(t,r)\le\frac1{2L}.}
$$
Indeed substitute $\tan b=\sqrt{1+d}\tan a$ and put $Q=\sqrt{1-d\sin^2 b/(1+d)}$. Then $2Lk$ is the uniform average over $0\le b\le\pi/2$ of
$$
 (1-A)Q+A\cos^2 b/Q .
$$
Since $\cos b\le Q\le 1$ and $0\le A\le1/2$, this lies between $\cos b$ and one by the arithmetic and geometric mean inequality. For fixed $r$, $Q\to\cos b$ almost everywhere and $L/t\to1$, hence $t k(t,r)\to1/\pi$. For compactly supported $h$ the fronts eventually pass the entire record at each fixed $x$. The bounds then give

```math
 \lim_{t\to\infty} t B(t,x)=\frac1\pi\int_{\mathbb R} h(r)\,dr .
```

Oppositely directed contributions can cancel this leading term despite positivity of the weights.
