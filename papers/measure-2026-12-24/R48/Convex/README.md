# What changes if the material can redistribute?

**R48 · A conditional sign reversal and a sharp bound**  
[Current action](../Current.md) · [Symmetric quantum reduction](../Pairs.md)

The balanced clock fixes two functions of density. If material can also exchange composition between nearby regions and the uniform state minimizes bulk energy, these two functions put a lower bound on a third. The resulting quantum correlation has the opposite sign to the one in the original family.

With the same positive-root quantization and axis conventions, the limiting signed correlation $s=\lim_{N\to\infty}N T_{yz}$ obeys
$$
 \boxed{\displaystyle s\ \ge\ \frac4{1+z_f}-\frac1{(1+z_f)^2}-\frac74 .}
$$
The bound is attained. At infinite dilution it gives $s\ge5/4$. The original family gives $s\le0$. This separates two **material assumptions**. The common balanced clock cannot tell them apart.

## 1. Specify the energy comparison

Write $z=n/(KH_0)>0$, $x=\xi^\dagger P\xi\in[0,1]$, $q=z(x-1/2)$ and $f(z,q)=\rho/(6KH_0^2)$. At a common instant in a local rest frame, $z$ and $z/2+q=zx$ are proportional to the total and projected amounts per proper volume. Volumes therefore average $(z,q)$ linearly. Averaging $x$ instead would give the wrong comparison at unequal densities. The allowed set $|q|\le z/2$ is convex.

Suppose that two homogeneous subregions may redistribute both amounts at fixed total values and fixed total proper volume. Compare their rest-frame bulk energies at a fixed external geometry, keeping any other relevant conditions unchanged. Neglect interfacial costs and assume no separately fixed entropy, phase or other constraint rules out these comparisons. A uniform state stable against every such separation must obey

```math
 f(\gamma v+(1-\gamma)w)\le\gamma f(v)+(1-\gamma)f(w),\qquad
 v,w\in\{(z,q):z>0,\ |q|\le z/2\},\quad 0\le\gamma\le1.
```

We only need this domain through $z=1$. For the differential bound, even stability against infinitesimal equal-volume splits at balanced states suffices. Global convexity gives a further finite-grid result below. Both are local material conditions. Minimizing the gravitational energy of different spacetimes is outside this comparison.

In the original [current action](../Current.md), $x$ is advected along each worldline. If all elements start balanced, the given equations keep them balanced. A redistribution of projected population between elements needs extra physics. The energy test above does not prove a growing mode in that constrained flow. In particular a subluminal sound speed at fixed $x$ can coexist with a lower-energy configuration when composition is allowed to vary.

## 2. An explicit lower-energy split

The original family in these coordinates is
$$
 f_\lambda(z,q)=2z+z^2+2zq+\lambda a(z)q^2,\qquad
 a(z)=\frac{z^2}{(1+z)^2},\qquad 0\le\lambda\le1 .
$$
From $(z,0)$ compare two equal volumes with states $(z+\epsilon,-\epsilon)$ and $(z-\epsilon,\epsilon)$. Any $`0<\epsilon<z/3`$ works, also requiring $z+\epsilon\le1$ when the density interval ends at one. Both conserved amounts match. The new mean energy minus the old, in normalized units, is exactly

```math
 \epsilon^2\left[-1+\frac{\lambda}{2}\{a(z+\epsilon)+a(z-\epsilon)\}\right]<0 .
```

All members fail this second test, including the factorizing quantum model at $\lambda=1$. Equal-density mixing alone misses the instability because this variation changes both density and composition.

## 3. A lower bound forced by the balanced measurements

Now let $f$ be any twice continuously differentiable material energy on the interior with continuous limits of the relevant derivatives at the positive-density endpoints. Assume the balanced records at **each** $`0<z\le1`$ fix
$$
 f(z,0)=2z+z^2,\qquad f_q(z,0)=2z.
$$
The first identity follows from the measured $h=H/H_0=1+z$ if this is the only material and the flat constraint is $h^2=1+f$. The second follows from the signed local rate $\rho_x/n=6H_0 f_q=12H_0z$. A single integrated phase or an uncalibrated clock does not determine these functions. Subscripts on $f$ hold its other argument $(z,q)$ fixed.

Along the balanced line $f_{zz}=f_{zq}=2$. Stability against the infinitesimal split above gives

```math
 0\le(1,-1)\begin{pmatrix}2&2\\2&f_{qq}\end{pmatrix}
 \binom{1}{-1}=f_{qq}-2 .
```

This condition also suffices for the Hessian on the balanced line to be positive semidefinite. It says nothing by itself about convexity away from that line.

Define $h(z,x)=\sqrt{1+f(z,z(x-1/2))}$ on its positive branch. Now differentiate in $x$ at fixed $z$. At $x=1/2$,
$$
 \frac{h_{xx}}{z^2}
 =\frac{f_{qq}(z,0)}{2(1+z)}-\frac{z^2}{(1+z)^3}
 =\frac{1+2z}{(1+z)^3}+\frac{f_{qq}(z,0)-2}{2(1+z)} .
$$
Under the [quantization prescription](../Pairs.md), define

```math
 \Phi(x)=4\int_{z_f}^1\frac{h_x(z,x)}{z^2}\,dz,\qquad
 \theta=\Phi(1/2)=4\log\frac{2}{1+z_f},\qquad
 s=\tfrac12\Phi'(1/2).
```

For now take $`0<z_f<1`$ with $h>0$ and smooth on the closed preparation range. Differentiation gives the **exact excess above the bound**

```math
 \begin{aligned}
 s &=
 2\int_{z_f}^1\frac{1+2z}{(1+z)^3}\,dz
 +\int_{z_f}^1\frac{f_{qq}(z,0)-2}{1+z}\,dz\\
 &=\frac4{1+z_f}-\frac1{(1+z_f)^2}-\frac74
 +\int_{z_f}^1\frac{f_{qq}(z,0)-2}{1+z}\,dz .
 \end{aligned}
```

The last integral is nonnegative. It vanishes exactly when $f_{qq}(z,0)=2$ throughout the observed interval, by continuity. If $f_{qq}\ge2+\eta$ there with $\eta>0$, the extra term is at least $\eta\log[2/(1+z_f)]$.

## 4. Sharpness, including strict convexity

The simple law

```math
 f_*(z,q)=2z+(z+q)^2
```

is globally convex, as the sum of a linear function and a square of a linear function. It has both prescribed balanced records and $f_{qq}=2$. At fixed composition $d=x-1/2$, $`f_*=2z+(1+d)^2z^2`$. The normalized pressure is $(1+d)^2z^2$ and the adiabatic sound speed squared is $(1+d)^2 z/[1+(1+d)^2 z]$. Thus the bound can be attained with positive density, pressure between zero and energy density and a subluminal sound mode.

**Positive definite Hessian.** Adding $\eta q^2/2$ gives a positive definite Hessian everywhere and attains the strengthened bound for arbitrary $\eta>0$. At fixed $d$ this just increases the coefficient of $z^2$. Without a fixed positive $\eta$ the original bound is the infimum in this class. The shear has no finite upper bound from these requirements.

**Strict convexity alone.** The bound can even be attained by a strictly convex function. Add $\epsilon b(q)$ to $`f_*`$, with $0<\epsilon\le1$ and $b(q)=(\sqrt{1+q^2}-1)^2$. Here $b''=2-2(1+q^2)^{-3/2}$ is positive except at zero. Thus $b$ is strictly convex, but $b(0)=b'(0)=b''(0)=0$. Distinct $q$ give a strict chord inequality for this term and equal $q$ with distinct $z$ give one for the first square. The shear is unchanged. For the fixed-composition function $F(z)=f(z,dz)$, one has $F'>0$, $F''\ge0$ and

```math
 F'-z F''=2-2\epsilon d\,q^3/(1+q^2)^{3/2}\ge2-\epsilon>0 .
```

Thus $0\le zF''/F'<1$. Integrating $dp/d\rho$ from zero gives the same pressure bounds. These examples distinguish strict convexity from positive second variation in every direction.

## 5. What survives before taking a large ensemble?

Global convexity gives an exact signed test of the **unwrapped** central phases. Every tangent on the balanced line supports the energy, so for $`0<t<1`$,
$$
 f(z,q)\ge f(t,0)+(2+2t)(z-t)+2tq
 =2z+2t(z+q)-t^2 .
$$
By limits we can include $t=1$. For $`0<q\le z/2`$ use $t=z-q$ for $-q$ and $t=z$ for $+q$. With $a=1+z$, define $B=\sqrt{a^2+2zq}$ and $D=\sqrt{a^2-2zq+q^2}$. The two roots at $x=1/2\pm q/z$ are bounded below by $B,D$ respectively. In particular $B<2a$, $D\le a$ and $B-a\le zq/a\le q/2$. Therefore
$$
 B+D-2a
 =\frac{q^2-2(B-a)^2}{D+2a-B}\ge\frac{q^2}{4a}.
$$
Take even $N$ and $1\le j\le N/2$. Write $F_N(k)$ for the integrated phase in [Pairs](../Pairs.md), subtracting the same reference at each weight. Put $q=zj/N$ and integrate after multiplication by $4N/z^2$. This proves
$$
 F_N(N/2+j)-2F_N(N/2)+F_N(N/2-j)
 \ \ge\ \frac{j^2}{N}\log\frac{2}{1+z_f}.
$$
This auxiliary bound need not be sharp. It requires no large-$`N`$ approximation and gives a positive central second difference on each nontrivial interval. The original family gives a nonpositive difference. A phase measured modulo $2\pi$ can hide the distinction. Continuous tracking from a zero-length interval or independent upper bounds would be required for this use of the phases. Access to separately prepared weight sectors is another assumption.

## 6. Which limit does the bound control?

Take the balanced product input, spectral substitution for the composition, the positive root in log scale and the rotated axes of [Pairs](../Pairs.md). This paragraph proves the signed-correlation statement for the broader class of laws. It does not infer the quantization rule from thermodynamic stability.

For finite $z_f>0$ assume $h$ and its first two $x$ derivatives are continuous on the closed rectangle of interest. To include $z_f=0$ or let the endpoint approach zero simultaneously with $N\to\infty$, a sufficient additional condition is

```math
 \sup_{0\le x\le1}\frac{|h_{xx}(z,x)|}{z^2}\le M(z),
 \qquad \int_0^1 M(z)\,dz<\infty .
```

This holds in all examples above because $f_q,f_{qq}$ are bounded near the apex and $h$ is bounded below. The balanced identity $h_x(z,1/2)/z^2=1/(1+z)$ then bounds $|h_x|/z^2$ by $1/(1+z)+M(z)/2$. Relative phases and $\Phi$ are well defined. Dominated differentiation gives $\Phi'$ and the two integrable envelopes give uniform convergence in $x$ of $\Phi,\Phi'$ as $z_f\downarrow0$. In fact their dependence on $(z_f,x)$ is jointly continuous on the compact square. Without a suitable safeguard the positive-endpoint inequality still holds, but neither a finite limiting shear nor exchange of limits is automatic.

Let $J\sim{\rm Bin}(N-2,1/2)$, $`\delta_j=F_N(j+1)-F_N(j)=\int_0^1\Phi((j+t)/N)\,dt`$, $a=\delta_J-\theta$, $b=\delta_{J+1}-\theta$. The two-site calculation gives
$$
 T_{yz}=\tfrac12 E(\sin b-\sin a),\qquad
 T_{yy}=E\sin^2[(a+b)/2].
$$
In particular

```math
 N(b-a)=\int_0^1\int_0^1\Phi'((J+t+v)/N)\,dt\,dv.
```

The arguments concentrate at $1/2$, $a,b\to0$ in probability, and the derivative is uniformly bounded. The mean value theorem for sine and bounded convergence in probability give $N T_{yz}\to s$.

For the other entry let $U=(J+1)/N-1/2$ and $m=(a+b)/2$. Here $E U=0$, $EU^2=(N-2)/(4N^2)$ and $EU^4=[3(N-2)^2-2(N-2)]/(16N^4)$ by expanding the independent centered bit sum. The average defining $m$ covers an interval centered at $1/2+U$ with half-width $1/N$. Taylor's formula gives

```math
 |m-\Phi'(1/2)U|\le D\,\omega(D),\qquad D=|U|+1/N ,
```

where $\omega$ is a common modulus of continuity for $\Phi'$. The expectation of the squared error multiplied by $N$ tends to zero by Cauchy–Schwarz since $N^2 E D^4$ is bounded and $E\omega(D)^4\to0$. Also $|m|\le D\sup|\Phi'|$, so $N E|\sin^2 m-m^2|\to0$ by the fourth moment. Consequently $N T_{yy}\to\Phi'(1/2)^2/4=s^2$.

For the full ensemble the limiting transverse matrix of raw second moments of sums divided by $\sqrt N$ is therefore

```math
 \begin{pmatrix}1+s^2&s\\s&1\end{pmatrix}.
```

Its smaller eigenvalue is $4/(\sqrt{s^2+4}+s)^2$ for $s\ge0$. At infinite dilution, the sharp lower bound on $s$ gives a sharp **upper** bound $(57-5\sqrt{89})/32$ on this optimized second moment. The minimizing axis depends on $s$. The original family has nonpositive signed correlation and uses different axes for its witness. In particular the same witness settings should not be assumed to work for both signs.

These are ensemble limits under the stated measurement assumptions. A fixed number of accessible factors loses the order-one collective contrast. A finite observer still needs preparation, a reference for the signed axes and a readout that reaches the relevant degrees of freedom. The infinite dilution value is a limit over experiments, without an observation event at zero density.
