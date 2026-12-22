[All studies](../../ORDER.md) · [Original source](../../collection/Origin/Kinetic.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The state that keeps a field quiet at every time

[Guide](README.md) · [History](Basin.md) · [Force and projection](Ceiling.md) · [Bounds](../../collection/Origin/kinetic.py) · [Examples](../../collection/Origin/kinetic.txt)

Can we select a state by asking for the **smallest worst uncertainty in the field throughout the early kinetic era**?

**Yes on a finite interval.** The optimal covariance is unique for each oscillator. Its two endpoint variances agree and their symmetrized covariance vanishes. No intermediate reading has greater variance. The predicted motion falls short under the [survey assumptions](Power.md). Extend the linear equations without a cutoff and no state can keep the field variance bounded into the singular past.

The observable is the separated $Q$ of [Vacuum](../Selection/Vacuum.md). This choice, the criterion, the interval, the background and the canonical quantum rule are assumptions. We compare variances of one state evolved without intervening measurements. For related kinetic backgrounds and other state prescriptions see [Handley et al.](https://arxiv.org/abs/1401.2253) and [Elizaga Navascués et al.](https://arxiv.org/abs/2106.05628).

## 1. A clock made from the volume

Use the exact decimal history of [Basin](Basin.md) and $1\le b=k_0\le30$. At the later end $c$, $H_c=1000m$. At the earlier end $s$, $10^6m\le H_s\le3\cdot10^{59}$, with $m=10^{11}$. Here $H_c$ is the actual expansion rate at $c$. Measure time towards the past by
$$
 N=\log(a_c/a),\qquad z=H_c\int_t^{t_c}(a_c/a)^3 dt,\qquad L=z(t_s).
$$
The friction term cancels. With primes in $z$,
$$
 Q''+V(z)Q=0,\qquad V=e^{-6N}\Omega^2/H_c^2,\qquad Q'(0)=-U_c/H_c.
$$
At the first backward $H=m$, $y<3.3\cdot10^8$. The barrier inequality in [Ceiling §3](Ceiling.md) implies $y_c$ is less than 11 times that value. Thus $X_c=k_c/m<1.1$ and $k_c/H_c<0.0011$. Since $H^2$ is between $H_c^2(1-0.34\cdot10^{-6})e^{6N}$ and $H_c^2 e^{6N}$,

```math
 1\le dz/dN\le1.000001,\qquad 2<L<37.
```

As $k\propto e^N$, $k/H$ tends to zero towards the past. In [Ceiling §2](Ceiling.md), with $x=v/H$, write $D=2(x^2-1)s^2+6x^2 A+4x\omega s$. Since $2|\omega s|\le m^2$, $|x|\le\sqrt3$ and $A<1$, $|D|\le8m^2$. Therefore

```math
 |V(z)|\le v_*e^{-3.99z},\qquad v_*=11\cdot10^{-6}.
```

The estimate permits changes of sign of the frequency squared.

## 2. Exact solution of the precision problem

Let $j(z),d(z)$ be the fundamental solutions with initial data $(1,0),(0,1)$ at zero. Each obeys

```math
 u(z)=u(0)+zu'(0)-\int_0^z(z-r)V(r)u(r)\,dr .
```

The integral has supremum operator norm at most $`37v_*/3.99<0.00011`$. Consequently $|j-1|<0.00012$, $\sup |d|<1.00012L$ and, by differentiating the integral, $|d'-1|<0.00012$. In particular $`1.99<d(L)<38`$.

Let $I_c=\kappa a_c^3$, $R=\hbar d(L)/(2I_c H_c)>0$. Since $[Q_c,I_c U_c]=i\hbar$, the two endpoints satisfy $[Q_c,Q_s]=-2iR$. With $l,r$ the endpoint variances and $w$ the symmetrized covariance, positivity gives
$$
 lr-w^2\ge R^2 .
$$
Hence the larger endpoint variance is at least $R$. Equality forces $l=r=R$, $w=0$. These moments are attainable. The pair $(Q_c,-Q_s)$ divided by $\sqrt{2R}$ has commutator $i$. Use its unit-frequency oscillator ground state. Choose zero means when minimizing total mean square.

At any intermediate time write $Q(z)=f(z)Q_c+g(z)Q_s$ where
$$
 g=d(z)/d(L),\qquad f=j(z)-j(L)g.
$$
For this optimizing state the variance divided by $R$ is $J=f^2+g^2$. The bounds above give $|f|<2.01$, $|g|<1.01$, $J<6$ and $g'>0.999/37$. Thus

```math
 J''=2(f'^2+g'^2)-2VJ\ge2[(0.999/37)^2-6v_*]>0 .
```

Since $J(0)=J(L)=1$, every interior reading is strictly quieter. This proves optimality over the entire interval without approximating $V$ by zero.

## 3. Price and obstruction

The endpoint relation fixes $U_c=H_c(j(L)Q_c-Q_s)/d(L)$. For zero means insert the two independent endpoint quadratures into the rms norm of [Ceiling §4](Ceiling.md), with $h_c=1000$,
$$
 F_c^2=\frac{\beta_n^2 X_c^3}{h_c}\left[d(L)(1+X_c^2)+
 h_c^2\frac{1+j(L)^2}{d(L)}\right]<(8\cdot10^{-48})^2 .
$$
Hence $F_Y\le F_c(1.1m/(bY))^2$. Including the velocity calibration of [Ceiling §5](Ceiling.md) gives
$$
 b^2\mathcal A_{\rm vel}<1.2\cdot10^{-33}.
$$
This is a deliberately conservative ceiling. Optimizing the variance alone still permits a large classical mean. A source of such a displacement would have to be supplied separately.

Extending the same equations without a physical cutoff, on any finite $`0<z\le Z`$ take the supremum of $|d(z)|/z$. The integral bound in this weighted norm is at most $`\int_0^\infty r v_*e^{-3.99r}dr<10^{-6}`$. Thus $d(z)>0.99999z$ uniformly. The commutator gives $\mathrm{Var}(Q(z))\mathrm{Var}(Q_c)\ge[\hbar d(z)/(2I_c H_c)]^2$. A finite variance at $c$ forces unbounded variance towards the past. This conclusion concerns the linear field variable under continuation of its canonical algebra. At large fluctuations the linear theory itself may fail.

Run `python kinetic.py` for the rational margins. The plotted examples use the exactly soluble $V=0$ limit at $L=35$ to illustrate the uncertainty trade. They do not provide the proof for the actual $V$.
