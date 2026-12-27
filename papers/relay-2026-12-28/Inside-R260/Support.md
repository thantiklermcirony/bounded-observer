# The cost of supporting a load together

**R260 · A bound on proper length and an energy comparison in spherical gravity**

[Guide](README.md) · [Fixed-background check](Packets.md) · [Four-station test](Echo.md) · [Prepared interiors](Hidden.md) · [Reproduction](Checks.md)

Can a very long region be held in place between two spheres whose areas barely differ? We give a negative answer for a specified static support. It allows many layers, including their mutual effect on the geometry. A change in the support assumption changes what follows. [Hidden](Hidden.md) constructs freely falling initial data well outside this bound.

## 1 · Input and statement

Use $G=c=\hbar=k_B=1$. We assume the Einstein equations in a static, spherically symmetric spacetime with zero cosmological constant. Our conventions follow [Brown, equations 3–5 and appendix C](https://arxiv.org/pdf/1207.3342#page=3). Write proper radial distance $s$, lapse $\chi$, areal radius $r$ and mass $M$ as

$$
d\mathcal S^2=-\chi^2dt^2+ds^2+r^2d\Omega^2,\qquad
a=r'>0,\quad u=M/r=(1-a^2)/2.
$$

Here primes differentiate in the outward proper direction. The stress tensor in a static orthonormal frame, with one index raised, is $\mathrm{diag}(-\mu,-T,S,S)/(4\pi r^2)$. Thus $T$ is radial tension and $S$ transverse pressure with the area factor included.

Assume the following apparatus.

* A vacuum interval extends from the initial minimal sphere $r_0=2M_0>0$ to the first load. Height $s$ starts at that sphere. We work where the lapse is positive, taking the inner endpoint by a limit.
* Below one outer supporting shell, $S=0$ and $\mu=T+L$, with $L\ge0$. One realization is a radial string component with density equal to tension plus nonnegative deadweight. Treat all excess density as load in the comparison. Use piecewise regular matter and allow finitely many pressureless thin sheets at fixed radii. All radial slopes remain positive.
* The outer support is a single static thin shell closing onto Schwarzschild vacuum. Its surface density is nonnegative. The ratio of transverse pressure to surface density is at most one, as required by the dominant energy condition. The zero-mass limit carries no surface stress. This includes a restriction on the support itself, beyond the radial energy condition in the interior.

**Length theorem.** For any $`s_1<s_2`$ below or at the inside face of that shell,

$$
r(s_2)^2-r(s_1)^2 \ \ge\ \frac5{24}(s_2^2-s_1^2).
$$

**Load theorem.** Let $`d\nu=L\,ds`$ plus the proper masses of pressureless sheets. At the same areal radii construct a second, time-symmetric datum with only this load above $M_0$. Write $m_f$ for its final enclosed mass. Then

```math
4\pi(m_f^2-M_0^2)\ \ge\ \frac{5\pi}{6}\int \min(s,4M_0)\,d\nu .
```

The same estimate holds for the original enclosed mass just below the support. In section 6 we improve $5/24$ to $9/40$ and $5\pi/6$ to $9\pi/10$. Neither improved constant is claimed optimal.

For a set of simultaneous packets with a **separately justified** total moment $\int\min(s,4M_0)d\nu\ge N/2$, the improved comparison gives at least $9\pi N/20$. One sufficient condition is that every packet $i$ has a minimum allowed height $b_i\le4M_0$ and proper energy times $b_i$ at least $1/2$. A lower bound on the mean of the capped heights works as well. The proof needs no such decomposition if the joint moment is measured directly. [Binding](Binding.md) explains why a constituent count alone can fail.

## 2 · How much tension can the support bear?

Put $P=r\chi'/\chi$, $v=a+P$, $w=1-2T$. In the body of the apparatus, [the static field and conservation equations](https://arxiv.org/pdf/1207.3342#page=15) read

$$
M'=a\mu,\qquad ra'=u-\mu,\qquad aP=u-T,\qquad rT'=LP .
$$

Differentiate $aP=u-T$ and use $ru'=a(\mu-u)$. This gives

$$
rP'=\mu-u-P^2=L-aP-P^2,\qquad rv'=-P^2.
$$

The initial vacuum has $P=u/a>0$. The equation $P'+(a+P)P/r=L/r$ and a positive integrating factor give $P\ge0$. Consequently $T$ is nondecreasing from zero. The same statements hold across a pressureless sheet. For proper mass increment $d\nu$ at fixed radius, $da=-d\nu/r$ and $v$ stays constant. These are the mass and pressure junction conditions, also obtained by integrating through a shrinking layer of fixed mass. In particular $P$ increases at that jump, and $w=2av-a^2$ decreases.

Let $b,d$ denote the slopes immediately inside and outside the supporting shell, $`0<d\le b\le1`$. The [outer junction equation 60](https://arxiv.org/pdf/1207.3342#page=17) with pressure ratio $\omega$ is

$$
w=\frac b d -g b(b-d),\qquad g=1+4\omega\le5 .
$$

At its inner face $P\ge0$ gives $w\ge b^2$. To see the additional restriction, if $w<1$ then $(b-d)(1/d-gb)<0$, so $5b^2>1$. Also

```math
w\ge b(1/d+5d)-5b^2\ge 2\sqrt5\,b-5b^2 .
```

On $[1/\sqrt5,\sqrt5/3]$ the last quadratic is at least $5/9$. Above that interval $b^2\ge5/9$. This also covers the case $w=1$ by direct comparison. Thus throughout the region inside the support,

$$
\boxed{\quad 0\le T\le 2/9,\qquad 5/9\le w\le1.\quad}
$$

The small-$`b`$ step is essential. The two displayed lower bounds without the junction sign test would tend to zero as $b$ tends to zero. The bound at the outer junction is approached algebraically as $d=1/\sqrt5$, $g=5$ and $b$ approaches $\sqrt5/3$ from below.

## 3 · An invariant across the loads

Define

$$
Z=\frac r v=\left(\frac{d}{ds}\log(r\chi)\right)^{-1},\qquad x=\frac a v .
$$

Since $P\ge0$ and $a>0$, we have $`0<x\le1`$. The preceding equations give

$$
Z'=x+(1-x)^2\ge3/4,\qquad 2ra=Z(w+a^2).
$$

The first equation contains no load density. At a thin sheet $r$ and $v$ are continuous. At the vacuum inner endpoint $Z\to0$. Integration now gives $Z\ge3s/4$, so $(r^2)'=2ra\ge5s/12$. A second integration gives the length theorem. This result controls the whole proper interval, including arbitrarily many simultaneous loads. None of these steps assumes equal spacings.

## 4 · A comparison with the support mass removed

Keep each element of the proper load measure fixed at its original areal radius. Integrate $`dm=c\,d\nu`$, $c=\sqrt{1-2m/r}$, starting with $m=M_0$. This is the time-symmetric mass constraint for the comparison. The old proper height labels the elements. The new proper length satisfies $d\tilde s=(a/c)ds$, so the required density per new length is $cL/a$.

In smooth portions the difference $D=M-m$ obeys

$$
D'+\frac{2L}{r(a+c)}D=aT\ge0 .
$$

Hence $D\ge0$ and $c\ge a$. By continuation the comparison cannot hit $c=0$ in a positive-slope segment. Across each thin sheet both slopes drop by the same proper mass divided by $r$. This keeps their order. Integrate all inequalities along the mass coordinate even inside a jump.

Take $0\le t\le\min(s,4m)$. If $c\ge2/3$, then $4mc\ge2t/3$. Otherwise $a\le c\le2/3$ and $w\ge5/9$ give $(c-a)(w-ac)\ge0$. Therefore

```math
2rc=Z\,\frac{c(w+a^2)}a\ge Z(w+c^2),\qquad
4mc\ge Z(1-c^2)(w+c^2)\ge 5Z/9\ge5t/12 .
```

The penultimate inequality uses $c^2(4/9-c^2)\ge0$. Integrating $d(4\pi m^2)=2\pi(4mc)d\nu$ with $t=\min(s,4M_0)$ proves the stated load bound. Since $M\ge m$, the original total including supports below the anchor obeys it too.

## 5 · What can physically follow?

The mass comparison is between two sets of initial data. It does not show how to detach a support reversibly or preserve packet widths in the new geometry. If an isolated process retains at least $m_f$ in a final Schwarzschild hole, then its initial-to-final stationary area change divided by four satisfies the same bound. Escaping energy, work on a rope, external matter, changes to the lapse normalization and the thermal atmosphere require their own accounting. A local enclosed mass is not generally the Killing energy delivered to infinity.

This is a conditional exclusion of arbitrarily cheap simultaneous loading for one support class. It neither compares the optimal price with a fully specified sequential device nor bounds arbitrary supports. A region with transverse stress below the shell changes the equation for $v$. An extended anchor changes the argument in section 2. A sufficiently large prepared interior can fail the length test outright, as [the examples](Hidden.md) demonstrate.

## 6 · Sharper constants

A refinement keeps the dependence of the slope on height. Let $C=27/100$, $k=5/9$ and $F=Z(1+C/v^2)$. It is continuous through the pressureless jumps and tends to zero at the inner endpoint. Differentiation gives

$$
F'=1-x+x^2+\frac{C}{v^2}(3-5x+3x^2).
$$

Use $v^2 x(2-x)=w\le1$. Then $F'\ge1$ follows from $27(2-x)(3-5x+3x^2)-100(1-x)\ge0$. Indeed the left side in $z=x-0.54$ is $0.310616-1.0988z+(165.78-81z)z^2$, positive for $z\le0.46$ by replacing the quadratic coefficient by 100 and completing a square. It follows that

$$
s/Z\le \min(4/3,1+C/v^2).
$$

For $c\ge9/20$, $4mc\ge9t/20$ immediately. Otherwise set $y=c^2$. The same comparison as in section 4 gives $4mc/Z\ge(1-y)(k+y)$. Also $1/v^2=4a^2/(w+a^2)^2\le4y/(k+y)^2$ since $a\le c<\sqrt k$.

* For $31/200\le y\le81/400$ the concave polynomial $(1-y)(k+y)$ is at least $3/5$ at both endpoints. Use $s/Z\le4/3$.
* For $0\le y\le31/200$, the inequality needed with the other estimate for $s/Z$ is

```math
[(1-y)(k+y)-9/20] (k+y)^2-(243/500)y\ge0 .
```

Its derivative is $-4y^3-2y^2+157y/270-84397/364500<0$ on this interval. The value at the right endpoint is $717513991/1166400000000>0$.

Thus $4mc\ge9t/20$ in both cases. This upgrades the integral bound. To upgrade length, set $c=a$ in the small-slope argument, which actually proved $4Ma\ge9s/20$ there, and use $2ra\ge4Ma$. For $a\ge9/20$, $2ra=Z(w+a^2)\ge 3s(k+(9/20)^2)/4>9s/20$ directly.

[Lean](Record.lean) checks the central algebra for $5/12$ and the auxiliary polynomial inequalities for the sharpening. [Propagation tests](support.txt) use exact segment formulas evaluated numerically and a control with excessive hoop stress.
