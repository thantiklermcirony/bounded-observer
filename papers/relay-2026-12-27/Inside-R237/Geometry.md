# How much of the apparatus can reach one event?

**Daniel John Murray · The Bounded Observer · R237 · Classical geometry**

[Guide](README.md) · [Calculation](geometry.py) · [Transcript](geometry.txt)

R236's collective detector grows like the square of the wave number. How much of that apparatus could send a fresh result to one reader by the original gate?

* At most **5.141 units of carrier charge** can affect one event at area time 2 from the slice at 1. This holds for any size of the transverse torus. With fixed coupling and a growing square torus the accessible charge tends to about **4.43675**.
* Suppose the square torus carries charge proportional to $N^2$ and the coupling stays bounded. Full one-way causal access takes area time $4\log N+\log\log N+O(1)$. The comoving clock measures a duration of order $N\sqrt{\log N}$. Requiring a fresh request and a reply at every site multiplies the leading proper time by $2\cosh(\pi/4)$.

These are statements about causal paths in the exact classical metric. Access to every site is a specific task. Learning a redundant bit could need only one nearby site. The bounds grant instantaneous processing and signals of negligible stress. They place no lower bound on the error of an arbitrary quantum measurement.

## 1 · A bound that survives beyond the original gate

Use the classical equations of R236, Exchange §§1–3, with area momentum $b=1$, baseline $e_0=1/2$, integer $N\ge8$ and fixed nonnegative sector coefficient $\kappa$ within each history. The coordinate $z$ has period $2\pi$ and the two components of $\xi$ have period $L$. The area per unit transverse label area is $t$. In these units

```math
 ds^2=e^{2\sigma(t)}(dt^2-dz^2)-t\,d\xi^T M(t,z)d\xi,\qquad
 \mathrm{spec}\,M=\{e^{\sqrt2 x},e^{-\sqrt2 x}\}.
```

The rotating axes of $M$ can vary with $z$. Carrier density is $e^{-\sigma}/t$, so conserved charge is measured by $`dz\,d^2\xi`$ and totals $V=2\pi L^2$. The comoving clock reads $\tau(T)=\int_1^T e^\sigma dt$. For $(w,\lambda)=(x,0),(y,\kappa)$ set $S(w)=\sinh(\sqrt2 w)/\sqrt2$ and

```math
 \begin{aligned}
 w''+w'/t+N^2 S(w)S'(w)+\lambda w/t^2 &=0,\\
 H_\lambda &=t(w'^2+N^2 S^2)/2+\lambda w^2/(2t),\\
 \sigma' &=1/(4t)+H_0+H_\kappa .
 \end{aligned}
```

Initially $\sigma=x=y=0$ at $t=1$, with $a_w=w'(1)$ and $a_x^2+a_y^2=1/2$. We continue the same equations and couplings after the gate. Switching the detector or adding a gravitating communication network would require a new calculation.

**Completed energy.** For each mode put $F=wSS'-S^2$. Direct differentiation gives

```math
 \begin{aligned}
 K_\lambda
 &=H_\lambda+\tfrac12ww'+w^2/(4t)\\
 &=\tfrac t2[(w'+w/(2t))^2+N^2 S^2]+(\lambda+1/4)w^2/(2t),\\
 K_\lambda' &=-N^2 F/2-(\lambda+1/4)w^2/t^2 .
 \end{aligned}
```

Since $(wS'-S)'=2wS$ as a function of $w$, symmetry gives $F\ge0$. Thus $K_\lambda\le a_w^2/2$, $w^2\le a_w^2/(N^2t)$ and the solutions extend over every finite $t\ge1$. On $|\sqrt2 w|\le1/8$ we have $|S|\le9|w|/8$. Integrating the same derivative gives $F\le(2/3)(9/8)^2w^4\le w^4$. Consequently

$$
 0\le \tfrac14-\sum K_\lambda
 \le \frac{1}{N^2}\sum_w\left(\frac{a_w^4}{2}+\frac{(\lambda+1/4)a_w^2}{2}\right)
 \le \frac{3/16+\kappa/4}{N^2}.
$$

Here we integrated $t^{-2}$ and $t^{-3}$ from 1 to infinity. Write $`\sigma_*(t)=(\log t+t-1)/4`$ and $P=x^2+y^2$. Then

```math
 \begin{aligned}
 \sigma_*-\sigma
 &=\int_1^t(\tfrac14-\textstyle\sum K_\lambda)\,du
    +P(t)/4+\int_1^t P(u)/(4u)\,du,\\
 0\le \sigma_*-\sigma
 &\le B(t)=\frac{(3/16+\kappa/4)(t-1)+1/8}{N^2}.
 \end{aligned}
```

The last two terms together cost at most $1/(8N^2)$. Also $(2tH_\lambda)'=2tN^2S^2\ge0$, hence $\sigma(t)\ge(\log t)/2$ for every $\kappa$. The upper and lower bounds hold separately in both classical sectors.

## 2 · Charge in the past of any event

Write $q=1/(2N)$ and $`v(t)=e^{\sigma_*}/\sqrt t=t^{-1/4}e^{(t-1)/4}`$. A causal path parametrized by $t$ has

$$
 (z')^2+t e^{-2\sigma}(\xi')^T M\xi'\le1.
$$

On $s\le t\le T$ sandwich this cone by the isotropic transverse rules $|\xi'|\le v_\pm(t)\sqrt{1-z'^2}$ with $|z'|\le1$, where

```math
 v_-(t)=\max\{e^{-q},e^{-q-B(T)}v(t)\},\qquad v_+(t)=e^q v(t).
```

The inner rule suffices and the outer rule is necessary. This uses the eigenvalue bound $\sqrt2 |x|\le1/N$ even along paths crossing the rotating axes.

Let $C(s,T)$ be the carrier charge on slice $s$ in the causal past of a single event at $T$. Put $\Delta=T-s>0$ and let $h$ be absolute longitudinal displacement in a lift. Necessarily $h\le\Delta$. Cauchy–Schwarz and $\int_s^T z'^2dt\ge h^2/\Delta$ give transverse squared radius at most

```math
 (1-h^2/\Delta^2)\,\Delta\int_s^T v_+^2\,dt .
```

Conversely constant $z'$ and a straight transverse path can realize the disk of squared radius $(1-h^2/\Delta^2)(\int_s^T v_-dt)^2$. Integrate disks over signed longitudinal displacement. Projection to the torus can reduce their measure. Thus

```math
 C(s,T)\le\min\left\{V,\ 2\Delta L^2,\ \frac{4\pi}{3}\Delta^2 e^{2q}\int_s^T v^2\,dt\right\}.
```

For $T=2$, $v^2$ is increasing and convex since its logarithm is. Bounding by its chord gives

$$
 C(1,2)\le\frac{4\pi}3 e^{1/8}\frac{1+\sqrt{e/2}}2<5.141 .
$$

The inner ellipsoid at speed $e^{-q}$ gives $C(1,2)\ge(4\pi/3)e^{-1/8}>3.696$ for $L\ge2$. With the original unit periods the longitudinal bound alone gives $C(1,2)\le2$. For a growing square with $V=\hbar N^2$ and fixed $\hbar>0$ the fraction is at most $5.141/(\hbar N^2)$.

For any $s\in[1,2]$, $C(s,2)\le A(2-s)^3$ with $A=(4\pi/3)e^{1/8}\sqrt{e/2}$. This also limits the exposure to an interaction spread through time. The two weights below give different budgets.

$$
 \int_1^2 C(s,2)\frac{ds}{s}\le A(8\log2-16/3),\qquad
 \int_1^2 C(s,2)\frac{ds}{s^2}\le A(17/2-12\log2).
$$

**Sharp limiting curve.** Take $N,L\to\infty$ with bounded $\kappa$. On any fixed $[s,2]$ the two cone rules converge by multiplicative squeeze to the rule with speed $v$. For $0\le h<2-s$ the maximal transverse radius satisfies

$$
 h=\int_s^2\frac{p}{\sqrt{p^2+v^2}}dt,\qquad
 \rho(h)=\int_s^2\frac{v^2}{\sqrt{p^2+v^2}}dt.
$$

Indeed $p\ge0$ is determined uniquely by the first equation. Maximizing $v\sqrt{1-z'^2}+pz'$ pointwise gives the indicated longitudinal velocity, with a fixed transverse direction. At the endpoint take $\rho=0$. Hence the limiting charge is $`C_*(s)=2\pi\int_0^{2-s}\rho(h)^2dh`$. For large enough $L$ that the outer cone does not wrap, the finite charge lies between $`e^{-2q-2B(2)} C_*(s)`$ and $`e^{2q} C_*(s)`$, uniformly in the event location. The calculation uses $p=\tan\theta$ and the derivative of $h$ to integrate this smooth curve. At $s=1$ it gives $4.43674646$ compared with $4\pi/3$ for constant unit speed.

## 3 · A sharp one-way deadline

Fix a starting slice $s\ge1$, for instance $s=2$ for newly stored data. Take $L=cN$ for fixed $c>0$, and bound $\kappa$ independently of $N$. Let $T_N$ be the infimum of times at which a single comoving reader can receive signals from every site on that slice. The farthest transverse corner in shortest torus coordinates is $D=L/\sqrt2$. The following tests bracket $T_N$.

```math
 \begin{array}{ll}
 \text{Necessary} & e^q \int_s^T v(t)dt\ge D,\\
 \text{Sufficient} & T\ge s+\pi,\qquad e^{-q-B(T)}\int_{s+\pi}^T v(t)dt\ge D.
 \end{array}
```

For necessity even zero longitudinal cost must permit the transverse crossing. For sufficiency travel any required longitudinal distance first, wait until $s+\pi$, then move transversely. The tests work in reverse spatial directions for a broadcast starting at a single site.

As $T\to\infty$, $\int_s^T v(t)dt\sim4v(T)$ by differentiating the ratio's numerator and denominator. The same holds with $s+\pi$. Both bounds have vanishing relative correction on $T=O(\log N)$ since $B(T)=O(\log N/N^2)$. Solve $4v(T)=D$ asymptotically to get

$$
 T_N=4\log D+\log(4\log D)+1-4\log 4+o(1).
$$

Indeed shifting the displayed main term by fixed $\pm\epsilon$ multiplies the leading range by $e^{\pm\epsilon/4}$. This proves the additive precision of the squeeze. Similarly integrating the lapse gives

```math
 \tau(T_N)\sim4\sqrt{T_N}\,v(T_N)\sim D\sqrt{T_N}.
```

The fixed initial clock offset $\tau(s)$ does not change the leading term. For $V=\hbar N^2$, $D=N\sqrt{\hbar/(4\pi)}$. In a static metric with the same initial square and fixed longitudinal period, the farthest distance would be $\sqrt{D^2+\pi^2}$. Expansion therefore produces a growing factor in proper time even though access looks fast in the area coordinate.

**A smaller requested charge.** For any $`0<W_N\le V`$ let $D_W$ be the smallest radius whose disk in shortest transverse coordinates cuts out area $W_N/(2\pi)$ in the square. Replace $D$ by $D_W$ in both tests. The outer rule grants every longitude over its disk. The inner construction reaches every longitude over its smaller disk. Consequently the same one-way asymptotic formulas with this substitution hold whenever $D_W\to\infty$ and $\log D_W=O(\log N)$. In particular any fixed positive fraction of $V$ still costs order $N\sqrt{\log N}$ when $L=cN$. Stretching a rectangular torus at fixed area cannot lower its corner distance below the square's.

For $W_N=\alpha N$ with fixed $\alpha>0$ and $L/\sqrt N\to\infty$, the disk fits inside the square and $D_W=\sqrt{\alpha N/(2\pi^2)}$. Its earliest proper time is therefore asymptotic to $\sqrt{\alpha N\log N}/\pi$. This isolates the extra cost of expansion for a charge growing linearly, a scale relevant to [the flat-space example](Deadline.md). Deciding how much charge actually contains a usable quantum signal on the curved background remains a separate problem.

## 4 · A request followed by a reply

Require a signal from a single site at $s$ to reach each site and a response to return to the original site. Sites may reply immediately or wait. Write $T_N^{(2)}$ for the infimum final time. Even one site at the far transverse corner **and** longitude $\pi$ relative to the reader cannot be reached earlier than the one-way main term minus $o(1)$. Conversely all sites can be reached by that main term plus $o(1)$. Hence we can bound the return leg by allowing the far corner to start at the early bound or making all sites wait until the late bound.

For either starting time $a$, $4v(a)/D\to1$. Over a bounded extra time $d$ the transverse speed at $a+u$ is squeezed to $v(a)e^{u/4}(1+o(1))$ uniformly. For this exponential comparison rule the maximal transverse displacement at longitudinal displacement $h\le d$ is exactly

$$
 4v(a)G_h(d),\qquad G_h(d)=\sqrt{e^{d/2}+1-2e^{d/4}\cosh(h/4)} .
$$

To verify it, put $Y=e^{u/4}\cosh(z/4)$ and $X=e^{u/4}\sinh(z/4)$ on the lift. Then $16(dY^2-dX^2)=e^{u/2}(du^2-dz^2)$. The comparison cone is the flat future cone in $(Y,X,\xi/(4v(a)))$. The straight segment between allowed endpoints stays inside $Y>|X|$ with increasing $u$. Its endpoint separation gives the formula. Extra winding only increases $h$.

The worst shortest longitudinal displacement is $\pi$. The positive crossing $G_\pi(d)=1$ occurs at $`d_*=4\log(2\cosh(\pi/4))>\pi`$. Values just below and above it fail and pass respectively in the limit, so

```math
 T_N^{(2)}-T_N=d_*+o(1),\qquad
 \frac{\tau(T_N^{(2)})}{\tau(T_N)}\longrightarrow 2\cosh(\pi/4)\simeq2.64922 .
```

For finite brackets the script uses the early one-way time $a$ and multiplies $4v(a)G_\pi(d)$ by $e^q$ for an upper range. At the late time $a$ it multiplies by $e^{-q-B(a+d)}(a/(a+d))^{1/4}$ for a guaranteed range. These factors bound the entire return interval. Applying the upper test from an earlier start is valid because the sender can wait. The late test covers every site even at a common turnaround slice.

## 5 · Checks and scope

Run **python -B geometry.py**. The transcript includes two meshes for the nonlinear fields and the completed energy identity, a flat-cone control and limiting charge quadrature, and deadline examples for $s=2$, $\hbar=1$, $0\le\kappa\le16\pi$. The deadline integrals use midpoint and trapezoid sums on convex functions $v$ and $`\sqrt t\,v`$. These bound the integrals in exact arithmetic. The printed decimals are floating-point approximations. The continuum arguments above are analytical.

For $N=1024$ the numerical one-way bracket is approximately $20.9495$ to $21.0189$ on the area clock and $1176$ to $1199$ on the comoving clock from $t=1$. The round-trip bracket is about $24.9080$ to $25.0120$ on the area clock.

The classical calculation does not extend the quantum state estimates of R236 beyond their stated gate, assign a classical cone to a superposition of metrics, or show that the detector retains phase coherence until the return. It quantifies the causal delay any proposed full-torus exchange would face on these backgrounds. A local protocol using less than the whole torus has a different target.
