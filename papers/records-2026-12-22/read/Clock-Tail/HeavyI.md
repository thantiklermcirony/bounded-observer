[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/HeavyI.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The accumulated energy of the heavier reader

[Guide](README.md) · [Clock coefficient](Curvature.md) · [Flat estimates](../Autonomous-Reader/Price.md) · [Rational certificate](../../collection/Clock-Tail/heavy_i.py) · [Output](../../collection/Clock-Tail/heavy_i.txt)

For the flat frozen positive-square design at $m=2/3$, unit input plateau and zero incoming probes, the energy of [Curvature, section 4](Curvature.md) satisfies

```math
I=\int_0^{3/2}E(t)\,dt<0.01965 .
```

At time seven the weighted source integral is $I-8.5E_0$. The certificate below uses the prescribed switch without sampling numerically propagated fields.

## 1. Keep the spatial profile

Write $F=g\Psi$, $L=g\cdot(\chi-\beta F)$, $\beta=9/4$ in the notation of [Price, section 3](../Autonomous-Reader/Price.md). Sum the free energies driven by $F_1,F_2,L$ and add $`\beta\|F\|_2^2/2-\langle F,\chi\rangle`$. Use $G=0.095$, $K=0.134+0.5475\beta$ and
$$
U=[1-0.75(\beta+1.23\cdot0.75)G^2]^{-1},\quad
M=1.23\cdot0.75GU,\quad P=1+0.75M^2/[4\beta(2-U)].
$$
The retarded estimates of Price give $2-U\le\Psi\le U$ and $`|\chi|_2\le M`$ pointwise since the probe force has Euclidean norm at most $GU$. Completing a square gives $L\le M^2/[4\beta(2-U)]$, hence $\Psi\le P$.

In either window let $i$ denote its own probe and $j$ the other. Write $f_i=\rho(y)\nu(t)$ and use $v_-,v_+$ of Price on the **whole window**. In window one $|g_2|\le r g_1$ with $r=GK/(v_--GK)<0.02$ by the second inverse row. In window two $g_1=0$ and set $r=0$. Everywhere on the respective windows
$$
F_i\ge l_i\rho\nu,\qquad l_i=(2-U)(1-0.134G/(v_--GK))/v_+ .
$$
Also $g_2\ge-0.002g_1$ in window one. The rank-one contribution in $`vg_2=\beta|g|^2u_2-(E_g g)_2`$ is nonnegative, so use $`\|E_g\|_1\le0.134G`$ and solve for the negative part.

For a cell starting at $t$ let $s$ be time left to the window end, $z=m^2(3-t)^2$ and
$$
v=12\sum_{k=0}^5\frac{(-z/4)^k}{k!(k+1)!},\quad
c=12m^2(1/8-z/96),\quad
d=v-G(1+r)0.625(\beta s^2/2+1.18s^4/24).
$$
Then $g_i\le f_i/(d+c|y|^2)$. Indeed the massive tail before output averaging is the infinite Bessel series at squared argument at most $z$. Its derivative is negative with magnitude at least $12(1/8-z/96)$ by the alternating series. The average squared distance to the radial output is at least $|y|^2$. For the inverse correction, $u_i\le0.625s^2/2$ and each advanced term $|\mathcal A_m(g_j u_i)|\le1.18G(0.625)s^4/24$ by integrating the delay. Apply $`|g|_1\le(1+r)g_i`$ and $`|g|^2\le G|g|_1`$ in the principal row.

Write $V$ for the raw spatial taper volume, $D_k=\int |y|^{2k}\rho^2dy$ and $\nu_+$ for a cell maximum. Bounds on $`\|F_i\|_2,\|F_j\|_2`$ are $A,rA$, respectively, with
$$
A=P\nu_+\sqrt{D_0-2(c/d)D_1+3(c/d)^2D_2}/d .
$$
Use $(1+u)^{-2}\le1-2u+3u^2$. During its own window $\chi_i/\Psi\ge-0.002$. The principal force is nonnegative, so only the massive tail can make it negative. Its magnitude is bounded by $m^2/(8\pi)$, giving a cost $m^2(1/2)^4 GP/24$ integrated over the past cone. Early spill into probe two adds at most $1.23(0.625)(0.02)GP$ before dividing by $2-U$. Also $M/(2-U)<0.095$. Therefore $L=\sum_k F_k(\chi_k/\Psi-\beta g_k)$ has spatial norm at most
$$
A\left[\max(0.095,0.002+\beta\min(G,\nu_+/(Vd)))+r(0.095+\beta Gr)\right].
$$

## 2. Integrate the terms

For each component accumulate these bounds times the cell lengths through each right endpoint. Half the squared cumulative bound controls its free energy throughout that cell. Include the half-unit gap at the first window's final bound. Add the integral of $\beta(1+r^2)A^2/2$. Denote the total probe force norm integrals so bounded by $P_1,P_2$ and the early spill bound by $X$.

The sine propagator $\sin(\tau\Omega_m)/\Omega_m$ has norm at most $\tau$ and differs from the massless one by at most $m^2\tau^3/6$ by one Duhamel step. In the principal same-window pairs for $\int\langle F,\chi\rangle$, use the positive massless kernel with the lower profiles $l_i\rho\nu$. The spatial pairing is at least $\tau$ times the overlap volume of two radius-$`0.9`$ balls divided by $V^2$. The overlap fraction is at least $1-3\tau/(4\cdot0.9)$. The ordered time integral of $\tau$ against two copies of $\nu$ is at least $0.075$, since quantile spacing for probability gap $u$ is at least $0.45u$ by the density cap. The ordered integral of $\tau^2$ equals the variance, below $0.018$. Subtract
$$
\sum_i l_i^2\frac{4\pi(0.9)^3}{3V^2}
\left(0.075-\frac{3(0.018)}{4(0.9)}\right).
$$
Add back $m^2(0.5)^3(P_1^2+P_2^2)/12$ for the massive correction. For cross-window pairs use the negative-part bound on $g_2$ with the massless kernel, then the massive correction on the full spill. For spill paired with itself use maximum delay $0.5$. This adds
$$
[1.5(0.002)P_1+m^2(1.5)^3X/6]P_2+X^2/4 .
$$
Already this gives **$I<0.019724$**.

## 3. Further saving from wave propagation

Use only probe one on its own window. For nonzero forces write $`p_t=F_1(t)/\|F_1(t)\|_2`$, $`p=\rho/\|\rho\|_2`$. Then $`\|p_t-p\|_2<0.081`$. Indeed for infinite Bessel value $v_0>6.9$ at zero separation the averaged tail lies in $[v_0,v_0+0.71]$ by the derivative cap $12/8$ and mean squared separation at most $1+1/16$. Section 1 bounds $F_1$ between $0.92$ and $1.08$ times $\rho\nu/(v_0+0.35)$. The sine of the angle between profiles is at most $0.08$ by projecting the reference onto the force direction.

Let $A(d)$ now denote the spatial autocorrelation of $p$ at distance $d$. The massless cosine pairing is $(dA(d))'$ by spherical propagation. The raw radial profile is a mixture of ball indicators with mixing density given by the step derivative. For two independent radii $R,S\in[0.9,1]$, the overlap decreases at rate
$$
\tfrac{\pi}{4}[(R+S)^2-d^2][1-(R-S)^2/d^2]
$$
for $`|R-S|<d\le0.5`$ by differentiating the spherical caps. Before that it is constant. Bound the first bracket below by $1.8^2-0.25$. Integrating the second bracket from $|R-S|$ to $d$ and adding $d$ times its endpoint value gives $2(d-|R-S|)$. At smaller $d$ this remains a lower bound. The symmetric unimodal mixing law has variance at most the uniform variance by central interval dominance, so $\mathbb E|R-S|\le\sqrt{2(0.1)^2/12}<0.041$. Divide by the integral of the squared raw profile, at most $V<3.62$. Thus $1-(dA(d))'\ge1.28(d-0.041)$. The mass correction to the cosine costs at most $m^2d^2/2$ by Duhamel.

The cosine pairing is the inner product of unit velocity states in free energy norm, one advanced by $d=t-s$. One minus the pairing is half the squared distance. Replacing both profiles by $p_t,p_s$ changes their difference vector by at most $0.162$. Using $`\|u+v\|^2\ge0.7\|u\|^2-(7/3)\|v\|^2`$ gives

```math
1-\langle p_t,\cos(d\Omega_m)p_s\rangle\ge(0.81d-0.068)_+ .
```

Relative to the free norm bound, ordered pairs carry weight $1.5-t\ge1$. Integrate the saving with the lower profiles, $`\|\rho\|_2^2\ge3/(4\pi)`$ and the quantile spacing bound. With $q=0.81(0.45)$ the saving is at least $l_1^2[3/(4\pi)]q(1-0.068/q)^3/6>0.000089$.

The replay divides each spatial and temporal ramp into 512 intervals. Monotone endpoint values enclose the step and radial polynomial weights integrate exactly. For the exponential at $0\le z<36$ use the Taylor sum through degree 14 at $z/64$, add twice the first omitted term for the upper bound, then square six times. Above 36 the small side is below $10^{-14}$. Arithmetic is rational with directed rounding, including integer square roots. Only the displayed results are converted to decimal approximations.
