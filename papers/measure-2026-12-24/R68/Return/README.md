# The last possible reunion

**R68 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Source and initial data](../Meeting/README.md) · [General tensor identity](../Tensor/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Return.lean) · [Compiler](Lean-log.txt)

**Result.** For the two massive streams specified below, let $L$ be the launch circumference and $\delta=\rho_0 L^2$ in units $8\pi G_{\rm N}=c=1$. The partners meet again in finite time exactly when

```math
 \sqrt{\delta}<R_*,\qquad R_*=3.98352677426769761\ldots
```

where $`R_*`$ is defined by an integral below. We enclose $`\delta_*=R_*^2`$ between **15.86848556130760 and 15.86848556130762**. Approaching the threshold from below, halving the gap in $\sqrt{\delta}$ eventually multiplies the waiting time by eight. The numbers belong to the specified family of launches. They are dimensionless consequences of its dynamics.

## 1. Eliminate the travelling particles' coordinates

Use the [two streams](../Meeting/README.md) up to the first encounter, with expansion initially isotropic, $a=b=1$, masses $\mu,2\mu$, initial covariant momenta $\pm\mu$ and no other sources. Continue them transparently to define their maximum reach. Vary density or circumference while keeping the mass and momentum ratios. Use dimensionless time $`r=\sqrt{\rho_0}\,t`$ and primes for its derivatives. Set
$$
 A=a'/a,\quad B=b'/b,\quad V=ab^2,\quad z=\log(a/b),\quad S=V(A-B),\quad e_0=\sqrt2+\sqrt5,
$$
$$
 f=\sqrt{1+a^{-2}},\quad g=\sqrt{4+a^{-2}},\quad
 E=(f+g)/e_0,\quad v=a^{-2}(1/f+1/g).
$$
From the constraint and difference of the two spatial equations,
$$
 V'=\sqrt{3EV+S^2},\qquad z'=S/V,\qquad S'=v/e_0.
$$
Indeed $V^2(A+2B)^2=3EV+S^2$ and $V p_\parallel/\rho_0=v/e_0$. The expanding root stays positive. The distance covered relative to the other stream, in periods, is therefore

```math
 \mathcal D(r)=\frac1{\sqrt\delta}\int_0^r v\,dr=\frac{e_0 S(r)}{\sqrt\delta}.
```

This is a physical relation between the pressure integral and the paths, with an initial zero shear and a single known source of anisotropy. Individual speeds redshift. Simply multiplying a launch speed by elapsed time misses the cutoff. The normalized difference of expansion rates is $S/V'\in[0,1)$ and tends to zero even though $S$ retains a nonzero limit.

## 2. The infinite future fits a finite interval

Put $u=V^{-1/6}$, $x=1-u$, $`b_*=\exp(-4z/3)`$ and $W=\sqrt{3E+S^2u^6}$. Now $`a^{-2}=u^4 b_*`$, $dx/dr=u^4W/6$ and

```math
 \frac{dz}{dx}=\frac{6Su^2}{W},\qquad
 \frac{dS}{dx}=\frac{6b_*}{e_0 W}(1/f+1/g),\qquad (z,S)(0)=(0,0).
```

No singularity remains in these two equations at $x=1$. For $m=3/e_0$, we have $W\ge\sqrt{3m}$, $S,z\ge0$, $`b_*\le1`$. Thus $`0<dS/dx\le9/(e_0\sqrt{3m})<1.6`$, so $S<1.6$ and $0\le dz/dx<7$. Smooth continuation to $x=1$ follows. Bounded $W$ and $dr/dx=6/(u^4 W)$ imply $r\to\infty$ there.

Define $`R_*=e_0 S(1)`$ with $S$ now expressed in $x$. The accumulated distance increases strictly to $`R_*/\sqrt\delta`$ and never attains it. This proves the criterion including its strict endpoint. If all crossings are transparent, the finite positive winding count is $`\lceil R_*/\sqrt{\delta}\rceil-1`$. At $\delta=16$ the relative travel reaches only 0.99588169 periods in the limit.

## 3. How fast does the wait grow?

Let $z_\infty=z(1)$ and $\kappa=9\exp(-4z_\infty/3)/\sqrt{3m}$. Evaluating the endpoint derivative gives

```math
 R_*-e_0 S(1-u)=\kappa u+o(u),\qquad
 r\sim\frac{2}{\sqrt{3m}}u^{-3}.
```

The second estimate follows by bounding $1/W$ near zero between constants approaching $1/\sqrt{3m}$ and integrating $6/u^4$. At the first return $e_0 S=\sqrt\delta$. Since $T/L=r/\sqrt\delta$,

```math
 \boxed{\ \lim_{\sqrt\delta\uparrow R_*}
    (R_*-\sqrt\delta)^3\,T/L
     =\frac{2\kappa^3}{R_*\sqrt{3m}}\simeq14.0044899064 .\ }
```

| Gap in $\sqrt\delta$ | $T/L$ from separate time integration | Gap cubed times $T/L$ |
|---:|---:|---:|
| 0.1 | 14,365 | 14.3651 |
| 0.01 | 14,039,730 | 14.0397 |
| 0.001 | 14,008,010,000 | 14.0080 |
| 0.0001 | $1.40048\times10^{13}$ | 14.0048 |

The exponent has a simple explanation. In this family $a\sim c_0 r^{2/3}$ for a positive constant $c_0$ because $z$ tends to a finite value. Massive particles have relative coordinate speed proportional asymptotically to $a^{-2}$ and their remaining range falls as $r^{-1/3}$. More generally $a\sim c_0 r^\nu$ gives a finite tail for $\nu>1/2$ and an inverse exponent $1/(2\nu-1)$ when the same trajectory is used with varying target distance. Light travels as $1/a$ and has unbounded comoving range here. This result limits the specified freely moving massive carriers. Light signals, acceleration or relays would change the experiment.

## 4. What the numerical certificate covers

[The calculation](check.py) uses 192-bit Arb ball arithmetic. On each interval of length $h$, the derivative bounds above put every intermediate state in the entry enclosure plus $[0,7h]\times[0,2h]$. For a Taylor series $y'=F(x,y)$ the coefficient $y_j$ is the coefficient of degree $j-1$ in $F$ divided by $j$. The series recursion evaluates coefficients through degree $n-1$ at the entry interval and encloses the normalized $`n`$th derivative over the entire intermediate box. Horner evaluation including that remainder covers the next endpoint by Taylor's theorem. The primary run uses 128 steps with $n=14$, a second run 64 with $n=12$. This is a computer-assisted enclosure conditional on the code and arithmetic library. The table uses separate floating-point evolution of the original two directional rates in $\log(1+r)$ time.

Lean verifies the constraint derivative, shear, volume and path identities, the compact change of rate, dilution bound and the finite hitting criterion from continuity and a strict limiting range. The ODE analysis, asymptotics and interval implementation are given separately. The [six-stream example](../Tensor/README.md) shows why a scalar expansion history cannot in general certify a meeting.
