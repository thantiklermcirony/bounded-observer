[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/LightI.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Energy during the two windows for the lighter probe

[Guide](README.md) · [Time moment](Curvature.md) · [Earlier energy proof](../Autonomous-Reader/Price.md) · [Exact calculation](../../collection/Clock-Tail/light_i.py) · [Log](../../collection/Clock-Tail/light_i.txt)

Use the **flat frozen** positive square receiver of [Price](../Autonomous-Reader/Price.md), with $m=1/2$, unit input and the original smooth radial profiles. The final smearing can also be a point at the origin. For the energy $E(t)$ of [Curvature, section 5](Curvature.md),

```math
\boxed{I=\int_0^{3/2} E(t)\,dt>0.07241.}
```

Thus the leading time moment at read time seven is positive whenever the final energy is below $0.07241/8.5$. This calculation concerns the specified linear fields in the small-signal limit.

Write $F=g\Psi$ for the two probe sources, $L=g\cdot(\chi-4F)$ for the scattered target source. Besides the nonnegative free energies, the instantaneous energy contains $`2\|F\|_2^2-\langle F,\chi\rangle`$. We retain the large positive term by controlling its **spatial average** before squaring. We keep part of the free energy by a separate velocity test at every time.

## 1. Bounds for the switches

Index the windows by $j=0,1$ starting at time $j$, using the same indices for the principal probe of each window. Let $f_j=w_j(t)\rho(y)$ be the normalized target, with $`f_j\le f_*=0.625`$. Set $G=0.135$, $R=0.04$. The free advanced readout weight $v$ is at least
$$
v_-(t)=\frac{27}4\left(1-z/8+z^2/192-z^3/9216\right),\qquad z=(3-t)^2/4 .
$$
Use the inverse equation and bounds of [Price, section 3](../Autonomous-Reader/Price.md). In particular $`|g|_1\le G`$, $`|g|_1\le f_j/4`$, $g_j\ge0$ in its own window and $g_0=0$ throughout the late window.

On the early window the second advanced target field is bounded by $`f_*/2`$. Indeed the delay times the fraction of a wave sphere inside the unit ball is at most one, and the window has length $1/2$. The second inverse row gives

```math
v_-|g_1|\le s|g|_1,\qquad s=G(0.134+4f_*/2).
```

Since $`s/(v_-(0)-s)<R`$, the additional early source satisfies $|g_1|\le Rg_0$.

For a cell $[a,c]$ in window $j$ put

```math
v_l=v_-(a),\quad
D=v_l-G(1+R)(0.134+4f_*/8),\quad
l=1-\frac{1.18 f_*G(j+1/2-a)^4}{24\cdot4}.
```

Then throughout the cell
$$
l f_j/v\le g_j\le f_j/D .
$$
For the upper bound the own-window advanced target is at most $`f_*/8`$. For the lower bound discard its positive square correction in the inverse equation. The remaining advanced matrix row has each entry bounded by $`1.18G f_*d^4/24`$, $d=j+1/2-a$. The integral is bounded by $`1.18G f_*\int_0^d s(d-s)^2ds/2`$ because this advanced target vanishes after its own window. Multiply by $`|g|_1\le f_j/4`$.

The [earlier field bounds](../Autonomous-Reader/Price.md) with integrated delays $1/8,3/4$ give $0<\Psi\le P_j$ with $P_0=1.001,P_1=1.014$. Substitution gives $|L|<0.069,0.062$ respectively. The replay verifies these inequalities using the principal switch bound and early spill ratio above.

## 2. Spatial averages in a time cell

Let $s(r)=S(10(1-r))$ be the spatial taper with the smooth step of [Bound](../Autonomous-Reader/Bound.md). Write $`V_k=\int s^k\,dy`$ and $\mathbb E_k$ for the average with density $s^k/V_k$, $k=1,2$. Then $\rho=s/V_1$. The replay gives
$$
r_k\le\mathbb E_k r^2\le0.544,\qquad
(r_1,r_2)=(0.542,0.531),\qquad \mathbb E_k r^4\le0.36 .
$$
For the output position $y'$ the radial density decreases within radius $1/4$, so $\mathbb E |y'|^2\le3/80$ by comparison with the uniform ball. With $T=(3-c)^2$, put
$$
b_k=(T-r_k-3/80)/4,\quad
d_k=(T^2-2Tr_k+0.36+(4/3)(3/80))/16,
$$
$$
V_{+,k}=\frac{27}4\left(1-b_k/8+d_k/192-b_k^3/9216+(9/4)^4/737280\right).
$$
This bounds $\mathbb E_k v$ from above. The tail increases with time on the windows, so use the right endpoint. For the squared Bessel argument $z=(T-|y-y'|^2)/4$, angular averaging gives $\mathbb E z\ge b_k$, $\mathbb E z^2\le d_k$. For the latter use $(T-r^2-|y'|^2)^2\le(T-r^2)^2$ and the angular term $4r^2|y'|^2/3$. Use Jensen on the negative cubic and $z\le9/4$ in the alternating series. Also $v$ increases with $r$. The tail as a function of $z$ is convex decreasing here, by its differentiated alternating series. Increasing $r$ decreases the centre of the angular argument and broadens its symmetric spread, both increasing its average. Hence a positive decreasing radial weight $p$ satisfies

```math
\mathbb E_k(p/v)\ge\mathbb E_k p\,\mathbb E_k(1/v)\ge\mathbb E_k p/V_{+,k}.
```

Bound $|1-\Psi|$ by the retarded massless wave applied to the absolute source bound. The contribution from the same window is at most $C_j(c-j)^2/2$ with $(C_0,C_1)=(0.069,0.062)$. In the later window the angular average of the earlier source ball can be bounded using $s^k\le1$. At delay $u$ it gives at most the overlap volume of two unit balls divided by $V_k$. Two spherical caps give the overlap fraction $1-3u/4+u^3/16$. Evaluate that decreasing fraction at the smaller delay from $a$, and increase the delay prefactor by at most $c-a$. Thus
$$
\mathbb E_k|1-\Psi|\le e_k=
\frac{C_j(c-j)^2}{2}
+\mathbf1_{j=1}\frac{0.069(4\pi/3)}{V_k}
\left[B(a)-B(a-1/2)+(c-a)/2\right],
\qquad B(t)=t^2/2-t^3/4+t^5/80 .
$$

## 3. Three contributions to the integral

Divide each window into 1000 equal cells. Let $\Delta=c-a$ and $w_-,w_+$ bound the time density on each cell by its endpoint values.

**Positive square.** Keeping just the principal component and using Jensen in the squared-profile measure gives the cell lower bound

```math
2\int_a^c\|F\|_2^2dt\ge
2\Delta w_-^2\,\frac{V_2}{V_1^2}\,
\left[l(1/V_{+,2}-e_2/v_l)\right]^2 .
```

The bracket is positive in all cells. Its source is the spatial mean of the lower bound on $g_j\Psi/f_j$.

**Mixed term.** The cell integral of $`\|F_j\|_2`$ is at most $`h=\Delta w_+\,0.528P_j/D`$. For a cell in the early window use $Rh$ for the additional probe. For each probe separately sum $h_{\rm current} h_{\rm prior}(c_{\rm current}-a_{\rm prior})$ over all ordered pairs of cells including the diagonal. This bounds the absolute integrated mixed term by the operator norm $`\|\sin(t\Omega)/\Omega\|\le t`$ with $\Omega=\sqrt{-\Delta+m^2}$.

**Free probe energy.** At each time propagate the current probe data freely to its own window centre. Test the velocity there against $`\phi=(1-r^2/d^2)_+`$, $d=5/4$. By [the polynomial projection](../Autonomous-Reader/Price.md) the test on a completed cell in that window has positive lower weight $1-r^2/d^2-(3/d^2+1/8)\tau^2$ with $\tau$ the largest absolute offset of either endpoint from the centre. Its pairing is therefore at least
$$
\Delta w_- l\left[
\frac{1-0.544/d^2-(3/d^2+1/8)\tau^2}{V_{+,1}}
-\frac{e_1}{v_l}\right].
$$
A partial cell has nonnegative contribution. At each cell start sum the completed lower pairings for that probe. For probe two subtract $1.37$ times the accumulated early spill bound using the cosine contraction and $`\|\phi\|_2<1.37`$. Take the positive part, square, divide by $`2\|\phi\|_2^2`$ and multiply by the cell duration. For the first probe continue its final bound for one more time unit since its source has stopped. Discard the other positive free energies.

## 4. Arithmetic and result

The [script](../../collection/Clock-Tail/light_i.py) bounds the smooth ramp on a grid of 1000 equal subintervals of its argument. It integrates radial powers exactly between nodes using endpoint taper bounds. For $S(u)$ use reflection and $1-1/(1+\exp z)$ with $z=1/(1-u)-1/u\ge0$ on the upper half. Above $z=28$ the error in replacing it by one is below $10^{-11}$. Else sum through order 108, rounding each recurrence down at scale $10^{30}$. Each rounding contributes at most $e^{28}<3^{28}$ integer units to the eventual sum. The omitted terms are bounded by a geometric series. Other roundings are directed rational bounds.

The [results](../../collection/Clock-Tail/light_i.txt) give a positive square above $0.069659$, mixed magnitude below $0.001733$, and retained free probe contribution above $0.004485$. Keeping the full rational bounds gives $I>0.07241$. This lower bound uses no numerical solution of the interacting field equations.
