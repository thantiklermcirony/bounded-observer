# Two records that freeze while the detector keeps running

**R51 · Positive impedances and a finite record cost**  
[Action](Action.md) · [Beams](Beams.md) · [No expansion schedule](Stream/README.md) · [Calculation](capture.py) · [Results](capture.txt)

A stationary material element at the origin reads the $y$ component of the first field. Two independent messages arrive in the same channel at different times. Use a separate reference line to keep the stored **differences** unchanged after the corresponding waves have passed. No line needs its coefficient to vanish. The energy stored in the material changes the expansion.

## 1. Design one device for all four messages

Use the [local action](Action.md) with three line coefficients per field component. Fix $w=26$, $V=4800$, $\lambda=w V^2/(2N)\in(0,1]$. At $\lambda=1$ the choice gives $N=299520000$. These dimensionless parameters were chosen to put the two windows inside the signal plateaus with appreciable gravitational feedback. No measured cosmological parameter has been fitted.

Use dimensionless proper time $\sigma=H_0\tau$. Set $S(t)=10t^3-15t^4+6t^5$ for $0\le t\le1$ with constant continuations 0 and 1. Define $F_1=S(100\sigma)/4$, $F_2=S(100\sigma-10)/4$, $f_j=\partial_\sigma F_j$ and $F_0=f_0=0$. The pulses last 0.01 each and each consumes one quarter of the initial **conformal** radiation budget. For floor parameter $\delta=0.1$ solve for positive $B$ and a storage variable $G$ from

```math
 \begin{aligned}
 B_\sigma &= B\sqrt{(1+B^{-3})^2+\lambda Q B^{-4}+\lambda(G+\delta\log B) B^{-3}},\\
 G_\sigma&=(f_1+f_2)/B,\qquad
 Q=1-\delta(B-1)-F_1-F_2,\qquad B(0)=1,\ G(0)=0 .
 \end{aligned}
```

Choose $Q$ above as the Maxwell coefficient and use
$$
 K_j(v)=\frac{B(v)}{w}\left(\frac{\delta B_v(v)}3+f_j(v)\right).
$$
These are functions of the internal clock, shared by all sign choices. Extend them positively to negative $v$ for the blank part of each line, for example with a continuously differentiable exponential extension matching value and slope at zero. Only $v\ge0$ contributes energy in the explicit solution. The design uses the load and expansion history in advance. The [single-line construction](Stream/README.md) removes that information at the price of having to read a moving record.

Set $b=B$ and $u=\lambda(G+\delta\log b)$. Then $\sum K_j=-(b/w)Q_\sigma$ and $u_\sigma=-\lambda Q_\sigma/b$. Thus these functions and the incoming light solve the full set of equations in [the action](Action.md). A different load in this programmed version requires a different device. Integration over several loads in the replay checks a family of designs.

## 2. Timing and existence

While $Q>0$, $0\le u\le\lambda(1-Q)$ by $b\ge1$. Hence $h^2\le5$ and $b\le\exp(9\sigma/4)<2$ through $\sigma=0.30$. This ensures $Q>0.4$ and continues the solution through the entire interval. All coefficients are positive. The proper-time duration is less than the line length.

The first window has $s\le26/100<0.3$. For the second window use $1/b\ge 1-9\sigma/4$ to obtain $s(0.1)\ge26(0.1-9(0.1)^2/8)>2.3$. Conversely $b_\sigma\ge b+b^{-2}\ge3/2^{2/3}>1.88$. On integrating $26/(1+1.88\sigma)$ through 0.11, its degree-four geometric expansion is an upper bound on the integrand after multiplication by 26. This gives $s(0.11)<2.599770<2.6$. The analytic inequalities and exponential tails are checked with rational arithmetic in [capture.py](capture.py).

## 3. Reading the memory and checking the work

At every point of the radius 0.5 ball, the timing proof and the [plateau construction](Beams.md) give

```math
 (P_1-P_0)_y=\int_0^\sigma f_1(v)E_y(v)\,dv=d V F_1(\sigma),\qquad
 (P_2-P_0)_y=e V F_2(\sigma).
```

The frozen values are $dV/4,eV/4$ with no cancellation approximation. Each difference is a contrast of line momenta as well as integrated current. At one point an error smaller than $V/8$ in each of the three individual readings suffices. Each ordinate remains bounded by $`(1/4+\delta/3)V<V/2`$. A uniform three-bit binning of $[-V/2,V/2]$ with bin centers therefore suffices in this classical model. This specifies the resolution. It does not build an amplifier.

The energy of each line is positive. Relative to the corresponding reference, the extra energy stored by slot $j$ of one field in $H_0$ units is

```math
 \Delta{\cal H}_j=w V^2\int f_j(\sigma)b(\sigma)^{-1}d\sigma
```

over the window. The field loses precisely the matching transfer term. Expansion accounts for the remaining energy change. All three field directions together have the same energy histories for the four messages. Perfect knowledge of those histories does not help one guess the later bit from the earlier one.

There is a finite effect at equal scale. Compare against free radiation of the same initial energy and the same background fluid with disconnected lines and constant $Q=1$. At $b=1.5$, $b$ during the first and second writes was bounded above by 1.023 and 1.281 respectively. The idle current contributes a nonnegative additional term. Hence
$$
 b^4(h^2-h_{\rm free}^2)\ \ge\
 \frac{\lambda}{4}\left(\frac{b}{1.023}+\frac{b}{1.281}-2\right).
$$
At $\lambda=1$ this forces a rise of more than 0.8% in $H$ relative to free radiation. Rest energy redshifts more slowly than light. This is a comparison between two calculated universes. It is not a prediction of a one-percent effect in astronomical measurements.

| Configuration at $b=1.5$ and $\lambda=1$ | $H/H_0$ |
|---|---:|
| No absorption | 1.370370 |
| Reference currents alone | 1.371150 |
| Both writes and reference currents | 1.383858 |

The [numerical replay](capture.txt) integrates the expansion, pressure work, three line energies per field and three signed currents. It varies both bits and the receiver's position, compares two meshes, and recovers the energy deposited in each time window from later expansion measurements. The pressure-inclusive energy residual at the reported checkpoints was below $1.2\times10^{-13}$ in the high-resolution run. This is an ordinary numerical diagnostic. The conservation identity is analytic.

## 4. Which part of the success is specific?

This example establishes a record with an energy cost in an expanding solution. A detector dissipating energy in a different internal channel without retaining any usable record could produce the same pressure history. The [inverse theorem](Inverse.md) states exactly what the geometry fixes once the background and the redshift laws are supplied. The [mismatch test](Detune/README.md) shows how the premise that all four signal choices have identical stress can fail.
