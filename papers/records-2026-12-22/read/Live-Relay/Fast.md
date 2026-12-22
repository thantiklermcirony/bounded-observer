[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Fast.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A second mass can replace the weakest channel

[Guide](README.md) · [Four channels](Four.md) · [Original failure](Precision.md) · [Computation](../../collection/Live-Relay/mass.py) · [Results](../../collection/Live-Relay/mass.txt)

The hardest reading in the original scheme is the doubly closed channel $C$, of order $L^4$. Replace it with a second open reference $Z$ with a different recording mass $M$. With the two half-pulse shapes of [Four](Four.md) the sign change has unit magnitude. The replacement therefore leaves the total incident light stress unchanged. The recording fields' mass terms change the evolution and are included in the simulation.

This is a different preparation. It requires equal incident lengths in the chosen frame, common gains, specified profiles and calibrated recording masses. We derive a basic estimate from these inputs. A more accurate correction also uses measured background matter and incident focusing. Neither estimate requires the values of $H$ or $k$ as inputs.

## 1. Read the duration from the two open references

Take $u=Ls,v=Lt$ with $0\le s,t\le1$. Let $w(s)$ be the nonnegative repeated half-pulse profile divided by its mean, symmetric about $1/2$. Both open edges use this shape. The slow mass is $m=1$ and write $x=ML$. Consider a family with $x$ in a fixed compact subinterval of $(0,2.4]$. Thus $M$ increases if the device is redesigned for a shorter scale. This asymptotic family is not one instrument whose duration can be taken to zero at fixed mass.

For a field with $\psi=r\chi$, the scaled mixed equation contains the term $-x^2\psi/4$ at leading order. The kernel from $(s,t)$ to $(1,1)$ for this constant coefficient problem is
$$
 J_0(x\sqrt{(1-s)(1-t)})
 =\sum_{j=0}^\infty\frac{[-x^2(1-s)(1-t)/4]^j}{(j!)^2}.
$$
This follows by iterating the rectangular integration operator. The factorials bound the resolvent uniformly for bounded $x$. With affine incident edges $E=1+O(L^2)$. The massive channel still has $\chi=O(L^2)$ and $\chi_i=O(L)$ in physical coordinates. To check uniformity, rescale $\psi/L^2$ on the unit square. Its constant mass term has the bounded resolvent above. The remaining potential is $O(L^2)$ on a bounded set of rescaled fields and first derivatives. The differentiated integral operator has the same convergent series bound with one factorial reduced. The Maxwell corrections are $O(L^2)$ in the incident first derivatives, and $M^2\chi^2=O(L^2)$ in the geometry equations. These estimates close by short-length continuity, with $r$ bounded away from zero.

Define $D(s,t)=\sqrt{(1-s)(1-t)}$ and

```math
 F(x,\tau)=\int_0^1\!\int_0^1
 w(s)w(t)[1+\tau(1/2-s)]J_0(xD(s,t))\,ds\,dt .
```

The source factor $1/r=1-L(as+bt)+O(L^2)$ and division by the slow reference give
$$
 Z/R=F(x,L(a+b))+O(L^2).
$$
The common final radius cancels. For $|\tau|<2$, $F$ is strictly decreasing on $`0<x\le2.4`$. Indeed $J_0'=-J_1$, and the alternating series for $J_1(z)$ gives $J_1(z)\ge(z/2)(1-z^2/8)>0$ in this range.

For the basic estimate invert with $\tau=0$, set $\widehat L=x/M$ and use $a_0=4A/(R\widehat L), b_0=4B/(R\widehat L)$. For the corrected estimate first insert $\tau=4(A+B)/R$, which is accurate through $O(L^2)$. Local inversion then estimates $L$ with relative error $O(L^2)$ for exact readings. Reject data outside the invertible range.

## 2. Remove the leading focusing bias

Use $g=1,p=1/2$ and the incident data from [Four](Four.md). For the following formula write $W_0$ for the background value of $W$ in [Equations](Equations.md), not the ratio used to decode the slow instrument. Let $D_0=-ab+W_0/4$. On either incident edge the leading $-r_{ii}$ is $c(s)=1/4+2f(s)^2$ with mean $\bar c$ and symmetric shape. The first quarter comes from $T,z$. Each of four light channels contributes $f^2/2$. For either a closed first edge or a closed second edge,
$$
 \frac{4A}{R}=aL-\frac{L^2}{2}
 [a(a+b)+\bar c+m^2/4-2D_0]+O(L^3),
$$
with $a$ replaced by $b$ in the first term and inside $a(a+b)$ for $4B/R$.

For a direct check use the signed normalized profile $w_c$ with opposite signs on the two halves. Its first and second moments both equal $-1/4$. The axis correction in $1/r$ contributes
$`\int w_c(s)\int_0^s(s-t)c(t)\,dt\,ds=-\bar c/8`$ by reflection. The mixed $st$ part contributes $-(2ab-D_0)/8$, the $s^2$ term $-a^2/4$, and the kernel correction $(D_0-m^2/4)/8$. The Maxwell feedback integral vanishes at this order because the closed profile and its primitive squared integrate to zero when multiplied together. Dividing by the reference adds $a(a+b)/8$. These give the displayed expansion.

Put $\widehat D_0=-a_0b_0+W_0/4$ and add $\widehat L[a_0(a_0+b_0)+\bar c+m^2/4-2\widehat D_0]/2$ to $a_0$, with the corresponding correction to $b_0$. Multiplying the two corrected rates by each other and by four gives an $O(L^2)$ estimate of $K_\perp^{(4)}$ under the stated calibration. The background term is matter information, which cannot be treated as free in a universal inference. It is held fixed while the test varies both geometric rates independently.

## 3. Comparisons and failures

At $M=40,L=0.04$ and true curvature $5/6$, the basic reading was 0.73095. The corrected reading was **0.82980**. For independent absolute errors up to $10^{-9}$ in the four records, the corrected outputs ranged within approximately **0.82688 to 0.83273** using interval propagation. The worst discrepancy from the known answer in that example is about 0.78%. This is conditional on exact mass, shape, gain and matter inputs. It does not certify a general accuracy rate or include numerical solution error.

For the error calculation, bound each ratio by its input corners. Bound $\tau$ by interval addition. At fixed $x$, $F$ is affine in $\tau$ and for each permitted $\tau$ it decreases in $x$. Thus the four endpoint inversions enclose all possible duration estimates. Ordinary interval operations propagate the rates and correction. The code uses floating-point quadrature and roots without directed rounding.

At $M=160,L=0.01$ the noise-free corrected reading was closer to the true curvature but the error interval widened to 0.67345–1.00614. A proposed 5% accuracy target failed already on the basic reading with this setting. At still shorter durations even the singly closed channels can become unusable. With a fixed $M=40$ and the same profile, [five changed corners](../../collection/Live-Relay/mass.txt) include true curvatures $+0.3675,-0.3675$ and zero. The two opposite signs are resolved. The zero case gives a small bias consistent with ambiguity under the supplied errors.

The new channel improves conditioning by measuring an order-$`L^2`$ response instead of an order-$`L^4`$ one. It requires a second physical response scale. There is no demonstration that this choice is available to a real observer or that the prescribed absolute field error can be achieved with the pulse energy.
