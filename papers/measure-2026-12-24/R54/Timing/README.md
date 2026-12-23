# Can the station reach every share and get the records back?

**R54 · Travel budgets on two expanding tori**  
[Guide](../README.md) · [Rational checks](check.py) · [Certified intervals](results.txt)

A calculation that averages readings over an extended slab needs a way to prepare the apparatus and bring its records together. On the original cubic torus a single central station cannot do this. Shortening both transverse periods makes it possible in the background geometry, **provided the preparation starts before launch and the carriers travel fast enough**. Even then, sound alone cannot bring the outermost records home.

The following bounds concern signal paths. They assume independent routes with no bandwidth limit, waiting permitted and no compulsory processing delay. They do not establish a physical operation for copying arbitrary quantum states, or the ability to move material without affecting the geometry.

## 1. Exact common reach

Use the stipulated unperturbed flat expanding background. Time and comoving lengths are in units of $H_0^{-1}$, with light speed 1 and $b=1$ at launch. Put
$$
 v=b^3,\quad h=\frac{d\log b}{dt}=1+2/v,\quad
 z=(v-1+2\log v)/3,\quad c_s^2=2/(v+2).
$$
Here $t$ is dimensionless proper time and $z$ labels the windows. The volume satisfies $dv/dt=3(v+2)$. A carrier with local speed at most $c(v)$ can travel a comoving distance at most

```math
 D_c(v_a,v_b)=\int_{v_a}^{v_b}\frac{c(v)\,dv}{3v^{1/3}(v+2)}
             =\int_{b_a}^{b_b}\frac{c(b^3)b\,db}{b^3+2}.
```

For a target specified by $z$, use the unique $v>0$ giving that reading. The bound is sharp. Lift a shortest torus path to a straight segment in the periodic cover and traverse it at the allowed speed, waiting if necessary. Relays cannot exceed the bound, by additivity of the integral and the triangle inequality.

A seed leaves the central station at volume $v_a$. Each selected share must be ready before sensing from $z=1$ to 2. Local writing lasts from $z=2$ to 3. The station wants the stored results by volume $v_b$. Let $v_j$ denote the volume at $z=j$. The intersection of the seed's future reach with the final station's past reach on the material sites is precisely the ball of radius

```math
 r=\min\{D_{\rm out}(v_a,v_1),\,D_{\rm back}(v_3,v_b)\}.
```

Arrival at a closed finite deadline permits equality. A requirement of positive slack needs strict inequality. The distance to infinite future is a supremum, unattained on a finite trip. For arbitrary stations the corresponding region is the intersection of the two balls about their respective centers.

For shares at positions $\mathbf x_i$, the maximum number satisfying these path conditions is exactly $\sum_i \mathbf1_{\mathrm{dist}(\mathbf x_i,0)\le r}$ for finite deadlines. There is no bound on the count from speed alone without specifying positions or minimum spacing. A finite set strictly inside the reach allows a common positive time margin. This result counts access to all shares independently. A protocol needing only a compressed result may have different resource requirements.

## 2. What the clock allows

These are rounded distances. The [interval replay](results.txt) gives enclosing endpoints and additional windows.

| Available travel interval | Light | Sound |
|---|---:|---:|
| $v=0.1$ to launch | 0.158713 | 0.143350 |
| Launch to $z=1$ | 0.104720 | 0.078500 |
| $z=1$ to 2 | 0.080732 | 0.050498 |
| $z=2$ to 3 | 0.058201 | 0.030860 |
| $v=0.1$ to $z=1$ | 0.263433 | 0.221850 |
| $z=3$ to 23 | 0.253576 | 0.082975 |
| $z=3$ to 30 | 0.275933 | 0.086676 |
| $z=3$ to infinite future | 0.504560 | 0.100795 |
| Launch to infinite future | 0.748213 | 0.260654 |

The light path available between launch and $z=3$ is only 0.243653. A receiver that needs the fully written record cannot use that interval for its return trip. The light bound from launch also leaves the two slab centers at longitudinal separation 2, and even their edges at separation 1.5, mutually inaccessible.

## 3. Why the original geometry fails

Let the periods be $(4,L,L)$. The support is the closure of $|x|<1/4$ with every transverse position included. The distance from the central station to the farthest point is
$$
 R_L=\sqrt{1/16+L^2/2}.
$$
Wrapped displacements have shortest transverse representatives in $[-L/2,L/2]$. A longitudinal shift of the station cannot reduce the maximum longitudinal distance below $1/4$. For any transverse shift there are points opposite the station in both transverse coordinates. The centered choice therefore minimizes the covering radius. The same argument applies to the supremum on the nonzero interior of the profile.

For $L=4$, $R_L=\sqrt{129}/4>2.83$. Even a one-way trip from launch cannot cover the slab. Extending the background all the way back to $v\downarrow0$ gives less than 0.960 of light travel over its entire lifetime. This failure persists for every schedule on this background.

Even the smaller **cube of side 0.5** used for the switch has a central covering radius $\sqrt3/4$. With a central seed released at or after launch and a return to the center, the farthest share requires travel at least $\sqrt3/2>0.748214$, even with zero sensing and writing time. More generally, for an unconstrained instantaneous common visit and a return using the same speed law, the best radius is half the total available path. Splitting the travel budget in half achieves the finite-deadline bound. The obstruction concerns centralized preparation and collection. It does not rule out prepositioned local data.

## 4. A rectangular alternative and its price

With $L=1/64$,
$$
 R_L=\sqrt{1/16+1/8192}\in[0.25024402153,0.25024402154].
$$
The longitudinal profile and the longitudinal separation are unchanged. The total reference volume is smaller, so any parameter depending on that volume requires separate accounting.

* **Light.** Arrival by $z=1$ requires starting no later than a threshold $v_a\in[0.14136624,0.14136625]$. The minimum proper lead before launch is between 0.112389409 and 0.112389412, using $\log(3/(2+v_a))/3$. Taking $v_a=0.1$ supplies 0.118891648 of lead to the shown precision. After departure at $z=3$ the earliest common return lies at $`22.1551140<z<22.1551141`$. Thus $z=23$ suffices. With $v_a=0.1$ and deadline $z=30$, even straight paths at speed 0.95 throughout both travel windows suffice.
* **Axis-constrained paths.** If only one coordinate may change at a time, the longest required route is $1/4+1/64=17/64$. The previous start $v_a=0.1$ fails this stricter test even at light speed. Starting at $v_a=0.09$ gives more than 0.266920953, and starting at 0.08 gives more than 0.270558027. Either start and $z=30$ permit the full route at light speed. These are length budgets before processing costs.
* **Sound.** Preparation alone requires a threshold start $v_a\in[0.02997881,0.02997882]$, a proper lead of at least 0.130195643. The return from $z=3$ never exceeds 0.100796, whatever the start. More strongly, the entire sound budget even from $v\downarrow0$ is below 0.456309, less than $2R_L$. A full central sound round trip fails for every choice of windows.

To quantify partial coverage, take 128 equally spaced longitudinal midpoint sheets at $x=j/512$ for odd $j=-127,\ldots,127$. A **whole** sheet qualifies when $x^2+1/8192\le r^2$. For the continuous profile $S(x)\propto(1-16x^2)^6$ on the slab, let $W(a)$ be its normalized weight between $-a$ and $a$, clipped to the source. Integrating the polynomial gives

```math
 W(a)=\frac{\sum_{j=0}^6(-1)^j\binom6j\,u^{2j+1}/(2j+1)}
 {\sum_{j=0}^6(-1)^j\binom6j/(2j+1)},\quad u=\min(4a,1).
```

The accessible weight lies between $W(\sqrt{\max(0,r^2-1/8192)})$ and $W(r)$. The first counts complete sheets and the second includes all possible partial sheets. These are fractions of the prescribed source profile, without any assertion that the received phase is proportional to this fraction.

| Start and speed, with unrestricted finite waiting after $z=3$ | Whole sheets | Accessible weight |
|---|---:|---:|
| Launch, light | 54 of 128 | 89.14% to 89.37% |
| Launch, sound | 40 of 128 | 75.87% to 76.38% |
| $v=0.1$, light | 128 of 128 | 100% |
| $v=0.1$, sound | 52 of 128 | 87.60% to 87.85% |

## 5. Why the numerical bounds enclose the integrals

Run `python -B check.py` with the standard library and assertions enabled. Before launch integrate in $t=b$ from 0 to the required endpoint. For remaining travel after launch use $t=v^{-1/6}$ so infinity maps to zero. Both variables run within $[0,1]$. The integrands are

| Parameter | Light | Sound |
|---|---|---|
| Before launch | $t/(2+t^3)$ | $`\sqrt2\,t/(2+t^3)^{3/2}`$ |
| After launch | $2t/(1+2t^6)$ | $`2\sqrt2\,t^4/(1+2t^6)^{3/2}`$ |

Floating point only suggests endpoints. Rational inequalities check their brackets by cubing or by the logarithm series with $u=(t-1)/(t+1)$. After $n$ terms of $2\sum_{j\ge0}u^{2j+1}/(2j+1)$ the absolute remainder is at most $2|u|^{2n+1}/[(2n+1)(1-u^2)]$. The endpoint width is below $4\times10^{-12}$ and the integrands are bounded by 2.

For 8,192 equal subintervals the code rounds the integrands down on a $10^{-16}$ grid by integer division and integer square roots. It adds the rounding allowance and a fourth-derivative integration error. Differentiating terms $ct^p(a+dt^m)^{-r}$ four times and summing absolute coefficient bounds gives a uniform majorant $M$ since $a\ge1$. On one Simpson panel of half-width $h$ the cubic Taylor terms integrate exactly. The integrated remainder and the two endpoint remainders contribute at most $Mh^5/60+Mh^5/36$. Thus the full error is bounded by $M/(45\cdot8192^4)$. Monotonicity of travel in its endpoints then certifies each schedule threshold.

All travel statements use the fixed homogeneous background. A perturbation of the geometry, finite processing time, limited fan-out, motion restricted to specific channels or alterations to the fluid speed must be charged against the available margins.
