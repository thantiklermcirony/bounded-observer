[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Dynamics.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How the scalar readings evolve

[Guide](README.md) · [Expansion bound](Budget.md) · [Covariant action](../Sourced-Room/Dynamics.md) · [Numerical checks](../../collection/Reading-Law/flow.py)

Equal initial pressures can hide two effects. Curvature can immediately split the expansion rates. Even with isotropic spatial curvature, magnetic stress can set the position labels moving. The expanding homogeneous solutions below are future causally geodesically complete, yet the free clock traverses a **finite** range. For sufficiently strong sources even the homogeneous optimum of the expansion bound loses timelike lines of constant position labels.

## 1. Two preparations in the same family

Use $8\pi G_{\rm Newton}=1$, zero cosmological constant, and positive expansion. Write $P=p+q>0$, $W=p^2+pq+q^2$ for real $p,q$. Use the [curved kinetic metric](../Sourced-Room/Target.md) and magnetic shift
$$
 G=dz^2+e^{2pz}dx^2+e^{2qz}dy^2,\qquad
 L_B=(g/P)e^{Pz}dx\wedge dy .
$$
On the whole spatial cover $\mathbb R^3$ take
$$
 ds^2=-dt^2+A^2dZ^2+B^2 e^{2pZ}dX^2+C^2e^{2qZ}dY^2,\quad
 (z,x,y)=(Z+d(t),X,Y),\quad T=T(t),\quad F=0 .
$$
Denote $\dot d=v$, $\dot T=c$, the rates $\dot A/A,\dot B/B,\dot C/C$ by $h_A,h_B,h_C$, and their sum by $\theta$. The stretches, reading density and signed magnetic strength are
$$
 u=1/A,\quad l=e^{pd}/B,\quad m=e^{qd}/C,\qquad
 \mathcal J=ulm,\qquad b=(g/P)lm .
$$

Launch with $d=v=T=0$, $c=w>0$, $\mathcal J=J=a^3>0$, $s=gJ$,
$$
 A_0=1/U,\qquad B_0=C_0=\sqrt{U/J},\qquad b_0=s/(PU),\qquad
 h_A=h_B=h_C=H=\sqrt{(\rho(0)+WU^2)/3}.
$$
Two choices of $U$ answer different questions.

* The **equal-pressure launch** takes $U^4-JU=(s/P)^2$, $U\ge a$. This is the unique root on that interval and the pointwise matter minimum for prescribed $J$ and $ub=s/P$ on the slice. It gives $\Xi=U^2-J/U-b_0^2=0$.
* A **homothety** takes $U=a$, so $\Xi=-b_0^2$. For $s\ne0$, $p=q=P/2$, $`P=|s|/(a\sqrt{t_*})`$, this realizes the [least initial expansion](Budget.md). The optimality statement concerns the initial data only.

## 2. Check the unrestricted equations first

The shifted form and its dual are

```math
 \widehat F=(g/P)e^{P(Z+d)}dX\wedge dY,\qquad
 {*}\widehat F=Ab\,dt\wedge dZ .
```

Thus the full gauge equation $`d{*}\widehat F=0`$ holds. The magnetic current defined by $`\iota_{J_m}dV_4=d\widehat F`$ is $`g\mathcal J(\partial_t-v\partial_Z)`$. Its divergence vanishes, including the derivative of the factor $`e^{PZ}`$ in the volume. The same spatial derivative matters in the scalar equation. In

```math
 \Box\phi^i+\Gamma^i_{jk}(G)\nabla\phi^j\cdot\nabla\phi^k
 =\tfrac12G^{ij}\widehat F^{\mu\nu}
    (\phi^*\iota_{\partial_j}dL_B)_{\mu\nu}
```

both transverse equations vanish by index structure. The $z$ equation uses $\Box z=-\dot v-\theta v+Pu^2$ and force $g e^{Pz}\widehat F^{XY}=P b^2$. Together with the free clock this gives
$$
 \dot v+\theta v=F_d:=P(u^2-b^2)-p l^2-qm^2,\qquad
 \dot c+\theta c=0 . \tag{1}
$$
Substituting the homogeneous fields into the action before varying $d$ would drop $Pu^2$.

In the orthonormal spatial frame ordered along $Z,X,Y$, the density, mixed component and principal stresses are

```math
\begin{aligned}
 2\rho&=c^2+v^2+u^2+l^2+m^2+b^2,\qquad
 \mathcal T(\partial_t,e_Z)=vu,\\
 (\pi_A,\pi_B,\pi_C)
 &=\tfrac12(c^2+v^2-u^2-l^2-m^2)(1,1,1)
     +(u^2-b^2/2,l^2+b^2/2,m^2+b^2/2).
\end{aligned}
```

In particular $\dot\rho+\sum_i h_i(\rho+\pi_i)=Pu^2v$. The spatial sectional curvatures in the three planes $ZX,ZY,XY$ are $-u^2(p^2,q^2,pq)$. Adding $\dot h_i+\theta h_i$ to the corresponding spatial Ricci eigenvalues gives the spacetime spatial Ricci components. Trace-reversed Einstein evolution therefore reduces to

```math
\begin{aligned}
 \dot h_A+\theta h_A&=(1+p^2+q^2)u^2-b^2/2,\\
 \dot h_B+\theta h_B&=pP u^2+l^2+b^2/2,\\
 \dot h_C+\theta h_C&=qP u^2+m^2+b^2/2 .
\end{aligned} \tag{2}
```

All spatial off-diagonal equations and both transverse momentum equations vanish. The coordinate component $R_{tZ}=P h_A-p h_B-q h_C$ must equal $v$. The two constraints and their transport by (1)–(2) are

```math
\begin{aligned}
 \mathcal H&=h_A h_B+h_Bh_C+h_Ch_A-Wu^2-\rho,
 &\dot{\mathcal H}&=-2\theta\mathcal H+Pu^2\mathcal M,\\
 \mathcal M&=P h_A-p h_B-q h_C-v,
 &\dot{\mathcal M}&=-\theta\mathcal M .
\end{aligned} \tag{3}
```

These follow by differentiation using the energy balance above. Both constraints start at zero. The remaining time equation is then $-\dot\theta=\sum_i h_i^2+c^2+v^2+b^2/2$.

## 3. Clock and position tests

Write $A_r=A/A_0$, and likewise for $B,C$. Integrating (3) and (1) gives
$$
 \boxed{d=p\log(A_r/B_r)+q\log(A_r/C_r)},\qquad
 c=\frac{w}{A_rB_r C_r},\qquad \mathcal J=\frac{Jc}{w}e^{Pd}. \tag{4}
$$
The normal measures a signed speed $\nu=-v/u$ for a curve of fixed position labels. The scalar chart is regular when $c\mathcal J>0$. A material observer following that curve needs the **additional** condition $|\nu|<1$. A spacelike pattern of scalar levels transmits no signal by itself.

At launch $\dot v=P\Xi$. For equal pressure, $\dot v(0)=0$ but $\ddot v(0)=2HP b_0^2$, hence
$$
 v=HPb_0^2 t^2+O(t^3),\qquad
 d=HPb_0^2 t^3/3+O(t^4).
$$
Holding $d=v=0$ by hand adds $F_d$ to $\dot{\mathcal M}$ in (3). Even at equal initial pressure this produces $\mathcal M=HP b_0^2t^2+O(t^3)$ when $g\ne0$.

At either launch,

```math
 (\dot h_A-\dot h_B)_0=\Xi+q(q-p)U^2,\qquad
 (\dot h_A-\dot h_C)_0=\Xi+p(p-q)U^2 .
```

At equal pressure the two longitudinal pressure differences initially grow at rate $2Hb_0^2$. For $p=q$, symmetry gives $h_B=h_C$ and (3) gives $h_A-h_B=v/P$ exactly. Thus for $g\ne0$ even in that geometry the rates split, quadratically at equal pressure and linearly at the homothetic optimum. With $g=0$, $p=q$ and $U=a$, equal expansion and $d=0$ persist by uniqueness.

The [clock diagnostic](../Sourced-Room/TwoMeasurements.md) is spatially constant here. Using $c\partial_T=\partial_t$ on these invariants gives

```math
\begin{aligned}
 D&=-c^2\partial_T^2\log\mathcal J=\dot\theta+\theta^2-P F_d\\
  &=(1+p^2+q^2)u^2+(1+pP)l^2+(1+qP)m^2+(P^2+1/2)b^2,\\
 D(0)&=6H^2-w^2-b_0^2/2-P^2\Xi .
\end{aligned}
```

At fixed $P,J,w,g,U$ changing $p-q$ from zero to $\delta$ adds $\delta^2 U^2/2$ to $D(0)$ and $\delta^2 U^2/12$ to $H^2$. The nonzero magnetic field at every point precludes importing a regular spherical centre formula.

## 4. Unlimited proper time and a finite clock range

Let $\sigma^2=\sum_i(h_i-\theta/3)^2/2$. The constraint gives $\theta^2/3=\rho+Wu^2+\sigma^2$. The time equation gives $\dot\theta\le-\theta^2/3$, and summing (2) gives $\dot\theta+\theta^2>0$. Thus
$$
 \frac{3H}{1+3Ht}\le\theta\le\frac{3H}{1+Ht}.
$$
All rates and velocities stay bounded. No scale factor vanishes or diverges on a finite time interval. Smooth ODE continuation gives the whole future, with $c\mathcal J>0$ at every finite time by (4).

Indeed $h_i>-\theta/3$ by $\sum h_i^2<\theta^2$. Along a future causal geodesic with affine parameter $\lambda$, $E=dt/d\lambda$ satisfies $dE/d\lambda\le\theta E^2/3$, hence $E\le C_0'(1+Ht)$ for a constant $C_0'$. This gives divergent affine length as $t\to\infty$. Escape in finite $t$ is excluded by the speed bound in the complete initial metric, uniformly equivalent to the spatial metrics on each finite interval. Completeness of that metric follows directly since finite length bounds $Z$ and then also $X,Y$.

Put $\kappa=P^2/(1+p^2+q^2)\in(0,2)$. Equation (2) gives
$$
 (\partial_t+\theta)(h_B+h_C-\kappa h_A)=l^2+m^2+(1+\kappa/2)b^2>0 .
$$
The combination starts positive, so $B_r C_r\ge A_r^\kappa$. The constraint implies $A_r\ge(1+Ht)/L$ with $L=\sqrt3 H/(U\sqrt{W+1/2})$. Integrating (4) and using the upper expansion bound for the opposite inequality yields
$$
 \frac{w}{2H(1+Ht)^2}\le T_\infty-T(t)
 \le\frac{wL^{1+\kappa}}{H\kappa(1+Ht)^\kappa}.
$$

## 5. A global speed bound when $p=q$

Use conformal time $d\xi=dt/A$, primes for $\xi$ derivatives, and $\beta=A h_B>0$ by (2). Put $k=P^2+2$, $r=J/U^3$, $j=b_0^2/U^2$. Equation (4) gives $d=P\log(A_r/B_r)$. Then (1) becomes
$$
 d''+2\beta d'=P(1-r e^{kd/P}-Z_b),\qquad
 Z_b=b^2/u^2=jB_r^{-2}e^{2(k-1)d/P}.
$$
The choice to express $Z_b$ using the transverse scale makes the energy monotone. Set $x=r e^{kd/P}$ and
$$
 E_d=\tfrac12(d')^2+\frac{P^2}{k}(x-1-\log x)
      +\frac{P^2 Z_b}{2(k-1)} .
$$
Direct differentiation gives $E_d'=-2\beta(d')^2-P^2\beta Z_b/(k-1)$. Since $\nu=-d'$, this proves
$$
 \boxed{|\nu|^2\le\frac{2P^2}{k}(r-1-\log r)+\frac{P^2j}{k-1}.}
$$
At the generous-budget optimum $r=1$, $j=3P^2/2$. Hence $P^2<(1+\sqrt7)/3$ suffices for timelike position lines for the entire future.

In fact $\nu\to0$ for every launch here with $p=q$. The energy bounds $d,d'$, and $B_r=A_r e^{-d/P}\to\infty$. Thus $Z_b,Ac\to0$. The constraint
$$
 3\beta^2+2\beta d'/P=W+\big[(Ac)^2+(d')^2+1+2x+Z_b\big]/2
$$
bounds $\beta$ above and away from zero. Hence $\dot A=\beta+d'/P$ is bounded and $\xi\to\infty$. The energy identity makes $d'$ square integrable and its derivative bounded, forcing $d'\to0$. The equation then forces $x\to1$ since any fixed departure would persist over a fixed interval with $d''$ bounded away from zero in one direction. Thus $d\to-P\log(r)/k$ and $\dot A,\beta\to\sqrt{1/2+P^2/4}$.

## 6. Strong sources can still defeat timelike tracking

Keep $a,w$ fixed on the generous-budget optimum, increasing the allowed density with the source. Here $U=a$, $p=q=P/2$, $|b_0|=aP\sqrt{3/2}$. Let $P\to\infty$ and use $\zeta=P|b_0|t$, $y=Pd$. Then
$$
 y_{\zeta\zeta}+\frac{\theta}{P|b_0|}y_\zeta
 =\frac{u^2-l^2}{b_0^2}-\frac{e^{2y}}{B_r^4}.
$$
On any fixed compact $\zeta$ interval the limiting scale ratios are one. To see this, adjoin $h_i/|b_0|$ and the log scale ratios to $(y,y_\zeta)$, eliminating $c$ by (4). Their derivatives are $O(P^{-1})$ on bounded sets by (2), and the initial scaled rates tend to $1/\sqrt3$. The resulting smooth vector fields converge locally with their first derivatives. Continuous dependence along the finite limiting trajectory gives
$$
 y\longrightarrow-\log\cosh\zeta,\qquad
 \frac{\nu}{P}\longrightarrow\sqrt{3/2}\tanh\zeta .
$$
Thus at $\zeta=1$ the label lines are spacelike for all sufficiently large $P$, even though they start timelike and eventually become timelike again. There is no loss of invertibility of the four fields at the crossing.

## 7. Reproduction and controls

Run the linked [flow.py](../../collection/Reading-Law/flow.py) with NumPy and SciPy. It evolves (1)–(2) without projecting onto (3). The following samples use $J=w=g=1$ and end at $N=\log(1+Ht)=4$. The last column is the largest sampled speed on a uniform grid of 1001 values of $N$.

| Launch | $(p,q)$ | $H$ | $D(0)$ | Final $T$ | Final $d$ | Max speed |
|---|---|---:|---:|---:|---:|---:|
| Equal pressure | $(0.5,0.5)$ | 1.082815 | 5.699407 | 0.501015 | 0.198545 | 0.123712 |
| Equal pressure | $(0.75,0.25)$ | 1.097057 | 5.885684 | 0.495013 | 0.175815 | 0.115247 |
| Equal pressure | $(1.5,-0.5)$ | 1.291986 | 8.679839 | 0.426539 | 0.126188 | 0.169816 |
| Equal pressure | $(10,1)$ | 6.153947 | 226.222261 | 0.086119 | −0.552348 | 3.624927 |
| Homothetic optimum | $p=q=(2/3)^{1/4}/2$ | 1.036781 | 5.837117 | 0.541502 | 0.005063 | 0.168994 |

With $R=dt/dN$ the sampled errors in $R^2\mathcal H$, $R\mathcal M$ and the integrated identities for $d,\log c$ were below $10^{-9}$. Changing the DOP853 relative tolerance from $2\cdot10^{-9}$ to $2\cdot10^{-12}$ changed the integrated state by less than $2\cdot10^{-8}$ in maximum component norm. Freezing $d$ in the second row produced scaled Hamiltonian and momentum defects of 0.0471 and 0.1520. A separate strong-source run at $P=3$ on the optimum gave $\nu=1.8214$ at $\zeta=1$. These floating-point checks illustrate the analytic results. They provide no error enclosure or stability theorem for spatial perturbations.
