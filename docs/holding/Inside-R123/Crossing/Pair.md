[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Pair.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much space and time does a selected quantum mode need?

[One crossing](Transfer.md) · [Gravitating matter](README.md) · [Numerical checks](../../../../papers/records-2026-12-25/Inside-R123/Crossing/modes.txt)

A sender and receiver each occupy material width $a$, with an empty gap $d$ between them. One beam of label width $b$ travels from left to right. Both devices are required to transfer **only one selected mode per rail**, with the same normalized travelling mode $h$. Couplings may depend on both crossing labels, subject to the local cap $|g|\le g_0$. The incoming beam is blank. No other routes, repeated passes or auxiliary modes are used. The two crossings can overlap in time, since they act at different places on different elements then. Use units with light speed one. This is a theorem on an unwrapped ray. On the unit torus require $b\le 1$ and $2a+d\le 1$ for distinct ray labels and disjoint stations. The optimum below applies when it fits these limits.

For these hypotheses the exact best complete transmission probability per rail is

```math
 \boxed{p_{\rm pair}=\left[1-\mathrm{sech}\!\left(g_0\sqrt{2ab}\right)\right]^2.} \tag{1}
```

If a conformal travel window $L$ must include the whole rectangular schedule, $2a+d+b\le L$. At fixed $`d<L`$ the best division is $b=2a=(L-d)/2$. Therefore

```math
 \boxed{p_{\rm pair}\le \left[1-\mathrm{sech}\!\left(g_0(L-d)/2\right)\right]^2.} \tag{2}
```

Equivalently a success target $`0<p<1`$ requires a window of at least

```math
 d+\frac2{g_0}\mathrm{arcosh}\,\frac1{1-\sqrt p}.
```

These are design bounds with complete gates. A cosmological horizon reached only at infinite time gives a supremum. A clock with nonzero tails needs its own margin. The formula is not a universal communication bound.

## 1. Why the same pulse matters at the two ends

Write $t_1,t_2$ for the squared singular values of the sending and receiving converters. Assume both positive. The two rank-one maps compose with probability $t_1t_2$ on the selected sender mode. Their coupling profiles are forced by the inverse result. A sender prefers more travelling width in the latter part of its pulse to suppress its highest coupling. The receiver needs more width in the first part. A matched design shares this resource.

For the sender use $U=1-F(x)$, $V=Q(w)$, the cumulative probabilities in the [one-mode solution](Transfer.md). Its squared coupling measure is

```math
 |g|^2 dx\,dw=\frac{t_1\,|dU|\,dV}{(1-t_1 UV)^2}.
```

Restrict to $V\ge1/2$. Put
$$
 p=\frac{(1-t_1/2)U}{1-t_1 U/2},\qquad q=2V-1,\qquad
 \rho_1=\frac{t_1}{2-t_1}.
$$
Both new coordinates span the unit interval, reversing one orientation. Substitution gives $`\rho_1 |dp|\,dq/(1-\rho_1pq)^2`$. Let $b_+$ be the material width of this latter half of the pulse. Use any median to divide an empty middle interval.

Partition both new coordinates into the same subintervals $[z_i,z_{i+1}]$. In the original coordinates denote the corresponding widths by $\Delta x_i,\Delta w_i$. On each rectangle the integrated cost and the peak limit imply
$$
 g_0\sqrt{\Delta x_i \Delta w_i}\ge
 \frac{\sqrt{\rho_1}(z_{i+1}-z_i)}{1-\rho_1 z_i^2}.
$$
This argument needs no pointwise bound on a line of zero area. Allocate zero-density plateaus consistently to adjacent intervals. Summing, using Cauchy–Schwarz and refining gives

```math
 g_0\sqrt{a b_+}\ \ge\int_0^1\frac{\sqrt{\rho_1}\,dz}{1-\rho_1 z^2}
 =\mathrm{arctanh}\,\sqrt{\rho_1}=\theta_1.
```

The receiver has $V=1-Q$ and uses the other half. Thus for $b_-+b_+=b$,
$$
 \theta_1^2+\theta_2^2\le g_0^2 ab,
 \qquad t_i=1-\mathrm{sech}(2\theta_i).
$$
The function $`\log(1-\mathrm{sech}\, z)=\log 2+2\log\sinh(z/2)-\log\cosh z`$ is increasing and strictly concave for $z>0$. Composing with $z=2\sqrt x$ preserves concavity. Jensen's inequality gives (1) as an upper bound. The algebra $8ab\le(2a+b)^2$ gives (2).

For comparison, a single rank-one device on the full pulse has sharp upper bound $t\le\tanh^2(g_0\sqrt{ab})$. Repeat the same rectangle argument with $p=U,q=V,\rho=t$ and the entire width $b$. Equality follows by choosing $U=\tanh(\gamma(1-x/a))/\tanh\gamma$ and $V=\tanh(\gamma w/b)/\tanh\gamma$ with $\gamma=g_0\sqrt{ab}$. These give $g=g_0\mathrm{sech}(\gamma(1-x/a-w/b))$.

## 2. Gates that attain equality

Set $\theta=g_0\sqrt{ab/2}$, $\rho=\tanh^2\theta$, $t=1-\mathrm{sech}(2\theta)$. Take nonnegative real modes defined by the following cumulative probabilities:
$$
 p(x)=\frac{\tanh(\theta(1-x/a))}{\tanh\theta},\quad
 F(x)=1-\frac{p(x)}{1-t/2+t p(x)/2},\quad
 Q(w)=\frac12\left(1+\frac{\tanh(\theta(2w/b-1))}{\tanh\theta}\right).
$$
Use $f=\sqrt{F'}$, $h=\sqrt{Q'}$, $f_B(x)=f(a-x)$. The travelling profile is symmetric about its midpoint. Substitution into the exact converter gives

```math
 \begin{aligned}
 g_A(x,w)&=g_0\mathrm{sech}\big(\theta(2-x/a-2w/b)\big),\\
 g_B(x,w)&=-g_A(a-x,b-w).
 \end{aligned}
```

Here $x$ is local to its own strip. To check the simplification, extend $q=2Q-1$ to negative values in the first half. The transformed cost has the same formula there. The derivative factors and $1-\rho p q$ combine by $\cosh(r-s)=\cosh r\cosh s-\sinh r\sinh s$. The coupling never exceeds $g_0$. Both stages attain $t$. In the time-optimal aspect ratio $b=2a$ the argument inside each active rectangle even depends only on the sum $x+w$, up to a shift and sign. The rectangular boundaries still select two material labels.

An alternative expression useful for simulation is
$$
 F'(x)=\frac{\theta(1+\rho)}{a\sqrt{\rho}(1-\rho)}
         \mathrm{sech}^2\big(\theta(2-x/a)\big),\qquad
 Q'(w)=\frac{\theta}{b\sqrt\rho}
         \mathrm{sech}^2\big(\theta(2w/b-1)\big).
$$
The jumps of the coupling at the outer boundary are bounded. They define the mild solution of the characteristic equations. One can taper the input densities smoothly in arbitrarily thin margins and reconstruct a smooth gate. With arbitrarily small extra width or a slightly lower target efficiency the peak constraint survives. For example reparameterize each coordinate by a smooth increasing map that is flat at the endpoints and has derivative bounded by $1+\varepsilon$ times the mean. Pull back the half densities. Peak coupling grows by at most $1+\varepsilon$. Thus the sharp result is an attained maximum for the bounded class and a supremum under strict smooth-edge requirements.

## 3. Scope of the optimization

The result optimizes one matched rank-one transmission per rail. A more general filter might accept many modes, tolerate unwanted transfer or deliberately accept two nonidentical travelling modes. The determinant budget still applies to each crossing. These objectives are different. Additional carrier energy, changes in the geometry during a crossing, new material controls and timing margins enter a physical use of the formula. The [example](Readout.md) fixes the actual profiles before comparing gravity hypotheses.
