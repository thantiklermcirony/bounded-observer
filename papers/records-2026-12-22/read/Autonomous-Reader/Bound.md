[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Bound.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A safe range for the moving clock and rods

[Guide](README.md) · [The original receiver](../Physical-Reader/Receiver.md) · [Exact arithmetic](../../collection/Autonomous-Reader/bound.py) · [Results](../../collection/Autonomous-Reader/bound.txt)

**A sufficient condition for the full classical equations.** Take the smooth two-window receiver with gain $216\pi$, output radius $1/4$ and either of the interactions below. For an incoming plateau of height $x$, let $t_s,b_s>0$ be the initial time and spatial slopes of the labels. Uniformly for probe mass $1/2\le m\le2/3$, the condition
$$
|x|\le 0.01\min(t_s,b_s)
$$
keeps the material coordinates regular and limits the error of each signed reading to **0.96% of the input magnitude**. In fact
$$
\boxed{\displaystyle |M_j-x|\le |x|^3
\left(\frac{72}{t_s^2}+\frac{24}{b_s^2}\right).} \tag{1}
$$
The clock and rods move during the measurement. A special feature of massless waves in three spatial dimensions makes their displacements **exactly zero near the final readings**. The error in (1) comes from the altered earlier interaction. This is a conservative operating region. It gives no failure threshold at larger amplitudes.

## 1. The fields and the reading

Work on Minkowski space in radius units, with $y\in\mathbb R^3$ and light speed one. All fields have canonical kinetic terms. Write $D=\partial_t^2-\Delta_y$ and $(s,z)=(T/t_s,\mathbf R/b_s)=(t+A,y+H)$ for the four material labels. Initially $A,H$ and their velocities vanish, as do both probes and their velocities. Use the potential

```math
V=\tfrac12m^2|\chi|^2-\psi\,g(s,z)\cdot\chi+
\tfrac12\beta |g(s,z)|^2\psi^2 ,
\qquad \beta=1/m^2\ \text{or}\ 0 .
```

The first choice is $\tfrac12m^2|\chi-g\psi/m^2|^2$. Each choice uses its own inverse switch. Put $\tilde g=g(s,z)$ and $p=\chi-\beta\tilde g\psi$. The equations are

```math
\begin{aligned}
D\psi&=\tilde g\cdot p,& (D+m^2)\chi&=\tilde g\psi,\\
DA&=t_s^{-2}\psi\,g_s(s,z)\cdot p,&
DH&=b_s^{-2}\psi\,D_z g(s,z)^\top p .
\end{aligned} \tag{2}
```

Here subscripts and $D_z$ on $g$ denote derivatives of its arguments. With $\Phi(t,y)=(s,z)$ define the material readout

```math
M_j=-216\pi\int h(z)\,\chi_j(\Phi^{-1}(3,z))\,d^3 z .
```

The nonnegative smooth $h$ has integral one and support $|z|\le1/4$. This is the prescribed weighting in **label coordinates**.

For the plateau take $\psi=x,\ \partial_t\psi=0$ initially on $|y|\le2.52$, with a smooth continuation outside. In fact let $\psi_{\rm in}$ be any smooth free continuation obeying
$$
|\psi_{\rm in}|\le a,\qquad |\nabla_y\psi_{\rm in}|\le0.01a
\quad\text{on}\quad 0\le t\le1.51,\quad |y|\le2.52-t .
$$
Put $\lambda_t=a^2/t_s^2,\ \lambda_r=a^2/b_s^2$. For both at most $10^{-4}$ we will prove

```math
|M_j-X_j|\le a(72\lambda_t+24\lambda_r),\qquad
X_j=\int f_j\,\psi_{\rm in}\,dt\,d^3y . \tag{3}
```

This includes finite variations of the incoming signal without spherical symmetry. For the plateau $a=|x|$ and $X_j=x$ by finite propagation. At $a=0$ the claim follows directly. Section 5 also allows errors in the initial velocities of the labels.

## 2. Bounds on the actual smooth switch

Use the normalized targets of [the original construction, section 5](../Physical-Reader/Receiver.md). Their support $K$ is the unit ball in the two windows $[0,1/2]$ and $[1,3/2]$. Let $A_m$ denote the advanced solution operator for $D+m^2$. Define

```math
u_j=A_0 f_j,\quad v=A_m[-216\pi h\,\delta(t-3)],\quad
E_{ji}=A_m(g_i u_j),\quad
\mathcal A(f,g)=E-\beta u g^\top .
```

The switch used in (2) solves $(vI+\mathcal A(f,g))g=f$, extended by zero off $K$. Use the sum norm for vectors $g,f,u$, its induced matrix norm, Euclidean spatial directions of unit length, and the supremum over events. All spatial second derivatives below allow two arbitrary unit directions.

| Quantity | Value | Time derivative | Spatial derivative | Two time | Mixed | Two spatial |
|---|---:|---:|---:|---:|---:|---:|
| $f$ upper bounds | 0.62 | 24.8 | 12.4 | 5952 | 496 | 1488 |
| $v$ lower bound and derivative upper bounds on $K$ | 4.85 | 4 | 1.7 | 2.23 | 2.23 | 2.23 |
| $g$ upper bounds | 0.14 | 6.3 | 3.15 | 1590 | 180 | 400 |

**Taper.** The spatial factor is $S(10(1-r))$, the temporal one $S(20t)S(20(1/2-t))/0.45$ or its translate. Inside $`0<u<1`$ the step is $S(u)=(1+\exp(1/u-1/(1-u)))^{-1}$, with constant extensions. Its reflection symmetry gives spatial normalization volume at least $4\pi(0.95)^3/3$. Indeed it has the same unweighted radial integral as the indicator up to $0.95$, moving weight outward where $r^2$ is larger. This gives the first entry. Each window separately has

```math
\int |\partial_t f|_1\le 2/0.45,\qquad
\int \|D_y f\|\le 3/(0.95)^3<3.5 ,
```

by the total rise and fall in time and the single radial drop.

To verify the derivatives, on the upper half set $\xi=2u-1$, $w=2\xi/(1-\xi^2)$, $c=\sqrt{1+w^2}$ and $d=(1+c)/2$. Then $S=(1+\tanh w)/2$, $w'=4cd$ and $S'=2cd/\cosh^2w\le2$. Here $cd\le1+3w^2/4\le\cosh^2w$. Also
$$
S''=\frac{8cd}{\cosh^2w}
\left[\frac{(1+2c)w}{2c}-2cd\tanh w\right].
$$
The bracket is nonpositive since $\tanh w\ge w/c$. Thus $|S''|\le16(cd/\cosh w)^2<24$ using $1+3w^2/4\le1.2(1+w^2/2+w^4/24)$. Reflect for the lower half. The temporal ramps never overlap, and the tangential spatial second derivative uses $|S'|10/r$ only for $r\ge0.9$.

**Massive tail.** On $K$, $v$ is $54m^2$ times the $h$-average of $J_1(\sqrt u)/\sqrt u$, with $u=m^2[(3-t)^2-|y-y'|^2]$. All pairs are timelike. On $[0,4]$ the alternating series starting $1/2-u/16+u^2/384$ gives lower bound $1/2-u/16$ and absolute first and second derivative bounds $1/16,1/192$. Now $54m^2(1/2-9m^2/16)\ge54(1/4)(1/2-9/64)>4.85$. The derivative row follows from $|u_t|\le8/3$, $|\nabla u|\le10/9$ and second derivatives bounded by $8/9$.

**Differentiating the inverse.** Write $F=0.62,\ G=0.14$. On the first and second windows $`\|u\|_1`$ is bounded respectively by $0.75F,0.125F$ by integrating the spherical wave kernel. The absolute massive kernel at delay $\tau$ has spatial mass at most $\sinh(m\tau)/m$ by iterating the mass term in the wave equation. This is below $1.18\tau$ for $0<\tau\le1.51$. Thus the bilinear bounds for $E$ and $\mathcal A$ have constants
$$
L=0.203>1.18(0.125\cdot0.75+0.625\cdot0.125),\qquad
K_0=L+4\cdot0.75=3.203 .
$$
In particular $`\|\mathcal A(f,g)\|\le K_0 FG`$. On the $G$ ball, iteration of $(vI+\mathcal A)^{-1} f$ stays inside since $4.85-K_0FG>4.57$ and $`F/4.57<G`$. Its Lipschitz constant is below $0.06$ by the inverse difference identity. Pointwise $`|g|_1\le |f|_1/4.57`$.

Translations commute with the advanced convolutions on the smooth compact sources. In the differentiated iteration the highest derivative of the old switch has the same contraction coefficient. Induction gives bounded derivatives of each fixed order, then summable successive differences at that order by summing the contraction with the lower-order differences. This justifies differentiating the limit. Denote upper bounds by $F_i,G_i,v_i$ and similarly for second derivatives. With $d_0=4.85-2K_0FG$, it suffices to choose

```math
\begin{aligned}
d_0G_i&\ge(1+K_0G^2)F_i+v_iG ,\\
d_0G_{ij}&\ge (1+K_0G^2)F_{ij}+v_{ij}G+v_iG_j+v_jG_i\\
&\quad +2K_0(FG_iG_j+G F_iG_j+G F_jG_i).
\end{aligned}
```

These follow by the product rule on the two copies of $g$ in $\mathcal A(f,g)g$. The [arithmetic check](../../collection/Autonomous-Reader/bound.py) verifies the table.

## 3. No loss of the material chart

Until a first failure assume $|A|,|H|\le0.01$ and $`|\nabla A|,\|D_y H\|\le0.05`$. All sources involving the switch are then confined to $|y|\le1.01$ in
$$
I=[0,0.51]\ \cup\ [0.99,1.51] .
$$
For zero initial data the retarded wave operator integrates $\tau$ times the spherical mean of the source at delay $\tau$. Up to time $1.51$ the integral of $\tau$ over the contributing times is at most $a_0=0.776$, or $0.131$ through time $0.51$. The massive bound is $a_m=0.92>1.18a_0$.

Measure $\psi,\chi$ and their spatial derivatives in units of $a$, taking the maximum over probe components. The following are strict upper bounds through $1.51$ in the shrinking cone of section 1,
$$
P=1.09,\quad C=0.141,\qquad P'=4.6,\quad C'=4.25 .
$$
Indeed the spatial derivative of $\tilde g$ is bounded by $D_1=3.63>0.05G_t+1.05G_y$. Moving spatial derivatives onto the sources gives the four respective bounds

```math
\begin{aligned}
1+a_0(G C+4G^2 P)&<P,& a_m G P&<C,\\
0.01+a_0[G C'+4G^2P'+D_1(C+8GP)]&<P',&
a_m(GP'+D_1P)&<C'.
\end{aligned}
```

These strict inequalities exclude a first exit. Put $R=C+4GP$ and $R'=C'+4(D_1P+GP')$ to bound $p/a$ and its spatial derivative. For $i=t,y$ the two label sources in (2), divided by $\lambda_t,\lambda_r$ respectively, have bounds

```math
PRG_i\le S_i,\qquad
(P'R+PR')G_i+PR(0.05G_{it}+1.05G_{iy})\le S'_i ,
```

where $(S_t,S_y)=(5.2,2.6)$ and $`(S'_t,S'_y)=(398,441)`$. The second inequality controls the spatial derivative, including the variation of the switch gradients.

For **all** future times replace $a_0$ in the massless label estimate by $a_\infty=1.041$. Indeed a sphere of radius $\tau>1.01$ has at most a fraction $(1.01/\tau)^2$ of its area in the source ball, by the angular cap seen from its centre. Thus $\tau$ times the fraction is at most $1.01$ for every radius. Multiply by the total duration $1.03$. For either label displacement $q_i=A,H$ use $\lambda_i=\lambda_t,\lambda_r$ and $b=a_0$ on the early slab or $a_\infty$ globally. Differentiating the retarded integral at fixed source time gives

```math
|q_i|\le bS_i\lambda_i,\quad
\|D_yq_i\|\le bS'_i\lambda_i,\quad
|\partial_t q_i|\le(1.03S_i+bS'_i)\lambda_i .
```

This improves both bootstrap assumptions strictly. Local existence follows by contraction of the retarded equations on short intervals for bounded smooth data, since the sources depend smoothly on field values alone. Spatial derivatives commute through the integrals. Higher derivatives obey linear integral bounds with lower derivatives already controlled, so smooth continuation holds on each finite slab. After $1.51$ the bounds keep the switches off. Only free evolution remains.

In the Euclidean spacetime norm, summing the squares of the two spatial operator bounds and two time bounds gives $`\|D\Phi-I\|^2<0.09^2`$ globally and $<0.07^2$ through $1.51$. In particular the clock gradient is future oriented in the sense $\partial_t s>|\nabla s|$. Extend the labels by the identity before zero. The inverse at any event exists uniquely by contraction of the map subtracting the displacement from the requested labels. This proves a global regular chart.

At $t=3$, $|y|\le1/4$ every source lies at delay at least $1.49$ and spatial distance at most $1.26$. The retarded **massless** spherical means for the labels vanish in a neighbourhood of this region. Consequently $\Phi^{-1}(3,z)=(3,z)$ on the entire readout. The massive probes can still carry a signal there.

## 4. Bound the bias without multiplying a uniform error by the gain

Set $\delta g=\tilde g-g(t,y)$, $\delta W=\beta(|\tilde g|^2-|g|^2)$. Relative to the prescribed linear receiver the additional sources are $\rho_\psi=\delta g\cdot\chi-\delta W\psi$ and $\rho_\chi=\delta g\psi$. Pair the first equation with $u_j$ and the second with the advanced weights. Equivalently substitute $\chi=R_m(g\psi+\rho_\chi)$ with $R_m$ retarded. The inverse equation cancels the term multiplying $\psi$ alone, leaving exactly

```math
M_j-X_j=\int [u_j\rho_\psi+((vI+E)\rho_\chi)_j]\,dt\,d^3y .
```

On the enlarged support $`\|u\|_1\le0.482`$, $`\|E\|\le0.92G(0.482)`$ and $`|\delta W|\le8G|\delta g|_1`$. Hence the absolute integrand divided by $a$ is bounded by $`(Pv+0.725)|\delta g|_1`$.

To estimate the integral, interpolate $\Phi_\theta=I+\theta(A,H)$ for $0\le\theta\le1$. Each map is injective, with inverse volume factor at most $0.93^{-4}<1.34$ on the contributing slab. On the preimage of either window, $v(t,y)\le v(\Phi_\theta(t,y))+0.06$ by the tail derivatives there, bounded by 4 and 1.8. To bound the derivative of the switch at the interpolated event, keep the factor $v$ in its equation. Differentiating gives pointwise on $K$

```math
[v-(L+6)GF]\|D_i g\|
\le\|D_i f\|+c_i |g|_1,\qquad
c_i=v_i+K_0GF_i+LFG_i .
```

Here the derivative of $\beta|g|^2 u$ contributes at most $`8G(0.75F)\|D_i g\|`$ plus the derivative of $u$. The derivative of $E$ has norm at most $L(FG_i+GF_i)$. The ratio $[P(v+0.06)+0.725]/[v-(L+6)GF]$ is below $1.42$ for $v\ge4.85$. The integrals of the right side over **each** window are bounded by $8$ and $5.2$ for time and space, from section 2 and $`\int |g|_1\le1/4.57`$ per window.

Finally use $`\delta g=\int_0^1 Dg(\Phi_\theta)(A,H)\,d\theta`$. The displacement bounds on the two preimages use $b=0.131$ and $0.776$ respectively. Changing variables under each interpolated map gives
$$
\frac{|M_j-X_j|}{a}
\le1.42(1.34)(0.131+0.776)
\big[8(5.2)\lambda_t+5.2(2.6)\lambda_r\big]
\le72\lambda_t+24\lambda_r .
$$

## 5. An imperfect start for the clock and rods

The chart conclusion also admits finite errors in the initial label velocities. Keep the initial positions fixed. Give $A,H$ smooth initial velocities supported in $|y|\le2$, with their pointwise norms and first spatial derivative norms each at most $\delta\le10^{-4}$. The slopes $t_s,b_s$ now denote the reference values. Then
$$
|M_j-X_j|\le a(72\lambda_t+24\lambda_r+51\delta) .
$$
At the largest allowed values of all three parameters this is $0.0147a$.

Indeed the free response to a velocity $w$ is $t$ times its spherical mean at radius $t$. The same cap estimate as in section 3 gives additional displacement and spatial derivative at most $2\delta$ each, and time derivative at most $3\delta$. Both bootstrap conditions and the two operator bounds $0.07,0.09$ remain strict. The identity extension to negative time is still Lipschitz in the displacement, which suffices for the inverse argument. The free disturbances vanish near the readout because the initial support misses the past cone surface. Finally on the preimages of the two windows, their displacements are bounded by $0.51\delta$ and $1.51\delta$ respectively. The addition in section 4 is therefore at most $1.42(1.34)(0.51+1.51)(8+5.2)\delta<51\delta$.

The [log](../../collection/Autonomous-Reader/bound.txt) checks the scalar inequalities with rational arithmetic. The field argument is analytical. Its assumptions include the specified smooth switch, a free exterior, flat spacetime and zero incoming probes. The cone cancellation in particular needs rechecking in curved spacetime or with massive labels. The result gives no guarantee for quantum stress, bit storage or the energy supply of a full apparatus.
