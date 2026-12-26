# Density clocks alone suffice at any fixed nonzero threshold

**Daniel John Murray · The Bounded Observer · R233 · Mathematical draft**

[Guide](README.md) · [Alternative expansion meter](Expansion.md) · [Exact bounds and sample tests](density.py) · [Report](density.txt)

Can a clock with a gap controlled **only by local density** distinguish tiny changes to the gravitational equation? It cannot measure the instantaneous derivative of the density. A way around that limitation is to take four short timings close enough together that the competing equation itself controls how much can happen between observations.

## 1 · Result

Let $0<\mu\le 1/4096$ and $1\le B<\infty$. In the model below choose eight windows and a finite bank of tags. On the reference every tag passes with certainty. For every expanding competitor with

$$
 \mu\le|\beta|\le B,\qquad |K|\le6\mu/B,\qquad S\ge(1-\mu/16)Y,
$$

the probability that all tags pass is at most **1/256** in the ideal product model. The settings are fixed before measurement. For a larger lower cutoff use $\mu=1/4096$ and restrict the alternatives. The result covers each fixed positive cutoff by a separate finite test. A single finite bank here cannot exclude all nonzero coefficients.

For $\mu=1/4096$, $B=1$, this takes **376 two-level tags**, permits $|K|\le0.00146484375$, and needs a timing contrast of only $2^{-28}$ to be resolved. The last number is a stringent precision requirement. Tiny calibration gains can matter. The [94-tag alternative](Expansion.md) uses much broader windows and a different physical coupling.

Use the same homogeneous material and conventions as [Expansion §1](Expansion.md). In particular $`x=n/n_*=a^{-3}`$ decreases from 1536 to 1, $\dot x=-3Hx$, and $H>0$ in proper time. The calibration $`H_*^2=\kappa m n_*/3`$ and carrier response are fixed. Set

```math
 Y=x+x^2/576,\quad y=(H/H_*)^2,\quad z=y^{3/4},
 \quad u=Kx^{2/3},\quad S=\kappa\rho/(3H_*^2).
```

The flat Einstein reference has $y=Y$. The source includes the recording material and can include the [compensated messenger bath](Light.md). The trial action $`R+\beta R^2/H_*^2`$ requires

$$
 72\beta x^2 y^{5/4}\frac{d^2z}{dx^2}
 =(1+12\beta u)y-(S-u+6\beta u^2).
 \tag{1}
$$

Assume $y$ is positive and twice continuously differentiable along the crossing. No uniform upper or lower bound on its value or derivatives is assumed. The proof uses only this necessary time equation.

## 2 · How to place the windows

Take two density scales $p=4,512$. In each use $r=x/p$ and $h=4\mu$. Place four windows at

$$
 r_j=1+(j-1)h,\qquad |r-r_j|\le h/16,\qquad j=0,1,2,3 .
$$

They lie in $0.99\le r\le1.01$. Each has density width $\ell=ph/8=p\mu/2$. For lower endpoint $a$ take $q=(x-a)/\ell$ and use the nonnegative normalized weight $w(x)=2772[q(1-q)]^5/\ell$ on the window and zero outside. Its ideal timing integral is

```math
 M=\int w(x)\sqrt{Y(x)/y(x)}\,dx.
```

**Claim.** Some $|M-1|>d$ with $d=h^2/256=\mu^2/16$. For $\beta<0$ the four windows at $p=4$ suffice. For $\beta>0$ use $p=512$.

## 3 · A one-sided bound that gets stronger near agreement

Write $b=|\beta|$, $`\sigma=\mathrm{sign}\,\beta`$. Throughout both ranges $x^{1/3}<9$. The curvature allowance gives $1+12\beta u\le3$, $S-u+6\beta u^2\ge0.99Y$ since $|u|/Y\le 6\mu$ and $6b u^2/Y\le6(6\mu)^2\cdot9$. By (1), maximizing over $y>0$ at $y=5\cdot0.99x/3$ gives

$$
 \sigma\frac{d^2z}{dx^2}
 \le\frac{3^{5/4}}{90b(5\cdot0.99)^{1/4}}x^{-9/4}
 \le \frac{x^{-9/4}}{24\mu}.
 \tag{2}
$$

Let $C=Y(p)$, $R_0=Y(pr)/C$, $V=R_0^{3/4}$, $v=z(pr)/C^{3/4}$ and $F=\sigma(v-V)$. From now on primes refer to $r$. We have $0.98\le R_0,V\le1.03$ and

$$
 V''=\frac{3p^2}{16C^2}R_0^{-5/4}\big(4Y(pr)/576-1\big).
$$

At the sign-appropriate scale $1/8<\sigma V''<1$ throughout. Equation (2) gives $\sigma v''\le1/(90\mu)$ using $C\ge p\ge4$ and $r\ge0.99$. In particular

$$
 F''\le L=\frac{1}{80\mu}.
 \tag{3}
$$

There is a much stronger local bound. Whenever $|F|\le\mu$, one has $0.97\le v\le1.04$, $|v^{4/3}-R_0|\le 2\mu$, $v^{4/3}\le1.1$ and $v^{5/3}\ge0.94$. Let $J=18$ for the lower scale and $486$ for the higher. Then $|u|\le J\mu/B$. Substituting $y=Cv^{4/3}$ in (1) gives

$$
 \sigma v''\le
 \frac{2+1.03/16+J/C+6(J\mu)^2/C+12J\mu\cdot1.1}
 {72\cdot0.99^2 C\cdot0.94}<1/32 .
$$

Here the $2$ bounds $(v^{4/3}-R_0)/b$. The coefficient checks are [rational](density.py). Thus

$$
 |F|\le\mu \quad\Longrightarrow\quad F''\le-1/16 .
 \tag{4}
$$

## 4 · Why four nearby timings suffice

Suppose all four timings at this scale satisfy $|M-1|\le d$. Continuity gives a point $s_j$ in each window with $v(s_j)=V(s_j)M_j^{-3/2}$. Consequently $|F(s_j)|\le E=2d=h^2/128$ since the derivative magnitude of $V M^{-3/2}$ in $M$ is below two there. Consecutive points are separated by between $7h/8$ and $9h/8$.

By (3), $F(r)-Lr^2/2$ is concave. On $[s_1,s_3]$ its chord between $s_1,s_3$ supplies a lower bound. The secant between $s_0,s_1$ extended to the right supplies an upper bound. In detail, with $\lambda=(r-s_0)/(s_1-s_0)\le25/7<4$,

```math
 \begin{aligned}
 F(r)&\ge-E-\tfrac L2(r-s_1)(s_3-r)\ge-E-Lh^2,\\
 F(r)&\le(1-\lambda)F(s_0)+\lambda F(s_1)
       +\tfrac L2(r-s_0)(r-s_1)\le 7E+4Lh^2.
 \end{aligned}
```

The last product uses $s_3-s_0\le25h/8$ and $s_3-s_1\le17h/8$. Both bounds lie inside $[-\mu,\mu]$ because $7E+4Lh^2<\mu$. The first timing has therefore controlled the unseen excursion between the other three.

Now (4) holds on that entire interval. Apply the chord bound to the concave function $F(r)+r^2/32$ at $s_2$. This gives

$$
 F(s_2)\ge -E+\tfrac1{32}(s_2-s_1)(s_3-s_2)
 \ge-E+\frac{49h^2}{2048}>E .
$$

This contradiction proves the timing claim. Only the effective sample points are unknown. No assumption of uniform sampling within the gates is used.

## 5 · Why infinitely many windings do not defeat the test

Consider one window $[a,D]$ and write $z_c=(a/25)^{3/4}$. For $z\le z_c$, the numerator of (1) is at most $3a/25-0.99a<-0.8a$. Hence

$$
 \sigma\frac{d^2 z}{dx^2}\le -c z^{-5/3},\qquad c=\frac{a}{90BD^2}.
$$

For any $`0<t\le z_c`$, a component of $`\{z<t\}`$ has length at most $`\sqrt{8/c}\,t^{4/3}\le32\sqrt{Bp}\,t^{4/3}`$. Indeed on every subinterval of length $l$ within the component, the curvature has fixed sign and magnitude at least $ct^{-5/3}$. Subtracting a quadratic shows the midpoint value differs from the chord by at least $ct^{-5/3}l^2/8$, and both are between zero and $t$.

For positive sign, strict concavity permits no component with both endpoints at height $t$, giving at most two components. For negative sign, two components would place an interior maximum between points below $t$. At such a maximum (1) requires $3y\ge0.99a$ and hence $z>0.4a^{3/4}$. But $t<0.1a^{3/4}$ and (2) allows a rise above the endpoints' chord of at most $\ell^2a^{-9/4}/(192\mu)<0.3a^{3/4}$. This excludes a second component.

Set $N=64\sqrt{Bp}$ and $`t_*=(\ell/N)^{3/4}\le z_c`$. Integrating the sublevel estimate gives

```math
 \begin{aligned}
 \int_a^D z^{-2/3}\,dx
 &\le \ell t_*^{-2/3}
       +\tfrac23\int_0^{t_*} t^{-5/3}|\{z<t\}|\,dt\\
 &\le \ell t_*^{-2/3}+Nt_*^{2/3}
 =16(Bp)^{1/4}\sqrt{\ell}.
 \end{aligned}
```

Using $w\le3/\ell$, $Y(D)\le2p$ and $p^{1/4}\le5$ gives the uniform bound

```math
 0<M\le 480\,B^{1/4}/\sqrt{\mu}.
```

This argument needs a finite upper cutoff $B$. The first row of [Expansion](Expansion.md) has a different way to handle slow passages.

## 6 · Finite readout and scaling

Choose the least nonnegative integers $k,f$ with $2^k\ge480 B^{1/4}/\sqrt\mu$ and $2^f\ge8/d$. In every window equip one carrier with settings $i=-k,\ldots,f$ and the signed Hamiltonian terms $\Delta_i(P_i-I/2)$ where

```math
 \Delta_i=3H_*\pi\,2^i x\sqrt{Y(x)}\,w(x).
```

Both the switch and the gap depend on the local density only. Use the balanced action in [Expansion §2](Expansion.md) with all expansion derivatives of the gaps zero. Every tag initially has equal amplitudes, its relative phase changes by $-\pi2^i M$ from number conservation, and its mean stress and reciprocal current contribution remain zero in this model. Compare with the reference pass vector at $M=1$ after the crossing. Since $f,k$ are finite this uses $8(k+f+1)$ registers.

A discrepant group has $d<|M-1|\le2^k$. For $s=\pi|M-1|/(2\cdot2^k)\le\pi/2$, repeated angle doubling and $\sin s\ge2s/\pi$ give the probability of passing all its settings,

$$
 \left(\frac{\sin(2^{k+f+1}s)}{2^{k+f+1}\sin s}\right)^2
 \le\frac1{(2^{f+1}|M-1|)^2}\le1/256 .
$$

Require all eight groups to pass. The register count grows logarithmically in $1/\mu$ and $B$. The analog requirements grow much faster. Window width is proportional to $\mu$ and the timing discrepancy scales as $\mu^2$. From $w\le3/\ell$, $|dw/dx|\le55/\ell^2$, $x/\ell\le2.02/\mu$ and $\sqrt{Y}\le32$,

```math
 \frac{|\Delta_i|}{H_*}\le 2^{11}\frac{2^i}{\mu},
 \qquad
 \frac{|x\,d\Delta_i/dx|}{H_*}\le 2^{17}\frac{2^i}{\mu^2}.
```

Thus the gap and pressure coefficient ceilings grow as $\mu^{-3}$ and $\mu^{-4}$ at the highest setting. They are sufficient allowances, without any proof of optimality. No material realization is inferred for arbitrary precision.

### Example at the current geometry tolerance

For $\mu=1/4096$ and $B=1$ take $k=15$, $f=31$. The 47 settings per window give 376 tags. The allowance $6\mu=0.00146484375$ exceeds $43(5\cdot10^{-6})/(0.4)^2$ in the separate internal geometry test. At $`H_*/m=10^{-24}`$ the sums of instantaneous absolute half-shifts per carrier are below $2\cdot10^{-8}m$ for energy and $0.005m$ for the pressure contribution divided by number density. Only one window is active at any time. Both estimates sum the rates as a geometric series.

If the accumulated absolute phase error per tag is at most $10^{-3}$ radians, conditional measurements are products and each additional bit error has probability at most $10^{-5}$, a conservative miss bound is $(1/16+47\cdot10^{-3}/2)^2+376\cdot10^{-5}=0.011156$. The reference false rejection bound is $376(10^{-6}/4+10^{-5})=0.003854$. These come from telescoping the product of cosines and a union bound. At the highest rate even a timing error of about $1.5\cdot10^{-13}$ gives a phase shift of order $10^{-3}$ radians. The requirement is on accumulated phase. Ordinary relative precision of $10^{-3}$ would be insufficient.

[The replay](density.txt) checks the coefficients and two close local competitors in flat geometry. With $z$ linear, (1) simply gives $S=y$. A tangent to $V$ for the low test and an outer secant for the high test both have $y\ge Y$ over their respective short intervals. The comparisons show how close an individual reading may come while the whole pattern fails. They are local checks, without a claim about extending these particular preparations to the full crossing.

The result leaves real limitations. The proof assumes known material calibration, density resolution, completed expansion and the stated source and curvature bounds. A lack of data gives no verdict. For successively smaller coefficients the independent curvature tolerance must tighten too. An exact alias at $|M-1|=2^{k+1}$ would pass the measurement map outside the derived range. Every calculation here is theoretical. The analytical theorem has not been fully formalized in Lean.

