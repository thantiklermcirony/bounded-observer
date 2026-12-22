[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Four.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Four internal records determine a spacetime curvature in the small-pulse limit

[Guide](README.md) · [Field law](Equations.md) · [Precision](Precision.md) · [Numerical test](../../collection/Live-Relay/four.py) · [Table](../../collection/Live-Relay/four.txt)

**Research proposition.** Two incoming waves per channel create four simultaneous field records. In the specified symmetry a ratio of the four readings, times the known squared mass of the recording field, tends to the spacetime sectional curvature of the transverse plane. Pulse duration, strength, detailed profile and the common coupling disappear from that leading invariant. No quantum resolution or physical existence of this recording field is assumed as evidence.

## 1. What is prepared

Use [the coupled system](Equations.md) on $0\le u\le L$, $0\le v\le M$ with unit corner radius $r_0=1$ and affine parameters on the incident edges, $E(u,0)=E(0,v)=1$. Set $a=r_u(0,0)$, $b=r_v(0,0)$. The transverse torus has unit initial area in these units. Other constant initial areas cancel by the same common normalization. At the corner in the frame $n=\partial_u+\partial_v,\ l=-\partial_u+\partial_v$ write
$$
 H=a+b,\qquad k=b-a,\qquad
 K_\perp^{(4)}=-|\nabla r|^2/r^2=4ab=H^2-k^2.
$$
The last identity follows from the two fibre connection coefficients $\nabla_{e_x}e_x=\nabla_{e_y}e_y=-\nabla\log r$ and zero intrinsic fibre curvature. $H$ is the transverse expansion rate. A slice orthogonal to $n$ at the corner, foliated by the same fibres, has transverse **spatial** curvature $-k^2$. No generic spatial isotropy is needed for the spacetime identity.

Take smooth incident profiles $f,c$ on $[0,L]$, $g,d$ on $[0,M]$ in this note. These letters denote amplitudes rather than the background coupling. Specify $X_u$ on the first edge and $Y_v$ on the second, respectively, with the other polarization constant there. All recording fields have zero incident data. The four channels use the same signed coupling $h\ne0$ and mass $m>0$.

| Record at the common final corner | $X_u(u,0)$ | $Y_v(0,v)$ |
|---|---|---|
| $R$ | $f$ | $g$ |
| $A$ | $c$ | $g$ |
| $B$ | $f$ | $d$ |
| $C$ | $c$ | $d$ |

Require nonzero $F_0=\int f,\ G_0=\int g$ and **closed** pulses $\int c=\int d=0$. Define the moment lengths

```math
 \ell=-\frac{\int u\,c(u)\,du}{F_0},\qquad
 j=-\frac{\int v\,d(v)\,dv}{G_0}.
```

Use positive $\ell,j$ to orient the separate readings. Shrink the rectangles with bounded positive aspect ratio and fixed bounded amplitude profiles in the rescaled variables. Assume $F_0,\ell$ have nonzero leading coefficients proportional to $L$ and $G_0,j$ to $M$. The clock and position data have bounded first derivatives and regular, fixed corner values. Solve both incoming null constraints for $r$ with the **sum** of all channel energies. In particular the four readings belong to the same physical geometry.

## 2. Readout

Write $\delta=\max(L,M)$, $\mu=m^2/4$. In the limit,

```math
\begin{aligned}
 R&=\tfrac h2 F_0G_0+O(\delta^3),&
 A/R&=a\ell+O(\delta^2),\\
 B/R&=bj+O(\delta^2),&
 C/R&=(2ab-\mu)\ell j+O(\delta^3).
\end{aligned}
```

Hence $W=(2AB-RC)/R^2=\mu\ell j+O(\delta^3)$. The core result is
$$
 \boxed{\displaystyle K_{\rm read}=\frac{m^2 AB}{2AB-RC}
              =K_\perp^{(4)}+O(\delta).}
$$
A boost that rescales the two null axes by reciprocal factors leaves $ab$ unchanged. If the two moment lengths agree in the chosen frame, the separate estimates are
$$
 \widehat H=\frac{m(A+B)}{2R\sqrt W},\qquad
 \widehat k=\frac{m(B-A)}{2R\sqrt W}.
$$
Their errors are $O(\delta)$. With unequal positive lengths these estimates instead use $a\sqrt{\ell/j}, b\sqrt{j/\ell}$. Aligning the null normalization with a particular clock therefore matters for the separate rates. A fixed common gain cancels, as do four gains obeying $G_AG_B=G_RG_C$ for the invariant only. A known mass supplies an absolute scale. With $m=0$ both numerator and leading denominator vanish and this calibration fails.

For the equal-rate homogeneous launch of [chapter 13](../Reading-Law/Examples.md) the Hamiltonian constraint reads $3(H^2-k^2)=\rho$. With the extra condition that the corner has these homogeneous initial data, the reading predicts $\rho/3$. The curvature identity by itself does not identify density for an arbitrary inhomogeneous corner.

## 3. Derivation with wave feedback

All remainders below are uniform on the shrinking rectangle at fixed parameters. The characteristic equations have the form $q_{uv}=\mathcal F(q,q_u,q_v)$, smooth for $r>0$. Integrate once for both derivatives and twice for the value. With the incident values and first derivatives bounded and $r_0>0$, the resulting map on triples in a fixed ball about the free extensions has Lipschitz constant $O(\delta)$ and maps the ball to itself for small enough $\delta$. This gives local solutions with uniform first derivative bounds. The two incoming ordinary constraint equations have bounded right-hand sides. Large derivatives of the pulse profiles beyond first derivatives of the potentials are not needed. The constraints propagate by [the field equations](Equations.md).

For one channel write its incident profiles as $x,y$, their primitives as $X_0,Y_0$ starting at zero, and $J=X_uY_v-X_vY_u$. Integration of the wave equations first gives $\chi_i=O(\delta)$ and then $X_u=x+O(\delta^2), Y_v=y+O(\delta^2), X_v,Y_u=O(\delta^2)$. Inserting those estimates back,
$$
 \chi_u=(h/2)xY_0+O(\delta^2),\qquad
 \chi_v=(h/2)X_0y+O(\delta^2).
$$
Consequently $X_{uv}=-(h^2/4)xY_0y+O(\delta^2)$ and $Y_{uv}=-(h^2/4)X_0xy+O(\delta^2)$. Thus
$$
 J=xy\left[1-\frac{h^2}{8}(X_0^2+Y_0^2)\right]+O(\delta^3).
$$
The $O(\delta^2)$ correction could have spoiled $C$. Its unweighted double integral is exactly zero in that channel because each product has an unweighted factor $\int c$ or $\int d$. Weighting it by $1/r=1+O(\delta)$ costs only $O(\delta^5)$ in the double integral. This is why neglecting feedback is unnecessary.

Put $D=r_{uv}(0,0)$. The radius equation and the bounded first derivatives give $r_{uv}=D+O(\delta)$, since the first derivatives of $r$ vary by $O(\delta)$ from their corner values by the axis constraints and mixed equation. Uniformly,
$$
 r^{-1}=1-au-bv+U_2(u)+V_2(v)+(2ab-D)uv+O(\delta^3),
$$
where the pure-axis second-order terms include all leading focusing on the incoming segments. They need no Taylor coefficients beyond a uniform $O(\delta^2)$ bound. Multiplication by $cd$ removes them in the double integral.

Finally integrate the equation for $\psi=r\chi$ in [Equations](Equations.md). To leading order $\psi=(h/2)X_0Y_0+O(\delta^3)$. In channel $C$, the source term integrated is
$(h/2)(2ab-D)F_0G_0\ell j+O(\delta^5)$.
The feedback through $(r_{uv}/r-E\mu)\psi$ contributes
$(h/2)(D-\mu)F_0G_0\ell j+O(\delta^5)$
since $\int X_0=F_0\ell$ and $\int Y_0=G_0 j$ for the two closed pulses. **The mixed radius derivative cancels.** The three other entries follow by retaining just the constant or linear terms needed. Dividing by the common final radius cancels in all ratios.

## 4. Numerical controls

In [four.py](../../collection/Live-Relay/four.py) set $r_0=1$, $E=1$ on the incident edges, $T=(u+v)/2$, $z=(v-u)/2$ there. Take $p=1/2$ and the background shifted coupling equal to one. Choose $a=(H-k)/2,b=(H+k)/2$ with $H=\sqrt{13/12},k=1/2$. This matches the homogeneous first derivatives at the corner. The incident matter profiles away from it are freely prepared characteristic data. On each half of an edge use $64s^3(1-s)^3$ in its own unit half-coordinate $s$. Negate the second half for a closed pulse. This example is $C^2$ through the joins, sufficient for the estimates. Here $\ell=L/4,j=M/4$, pulse mean $16/35$, and $8\sqrt W/m$ estimates $\sqrt{LM}$ to relative error $O(\delta)$.

| Equal lengths | Estimated $H$ | Estimated $k$ | Estimated $K_\perp^{(4)}$ |
|---:|---:|---:|---:|
| 0.10000 | 0.92024 | 0.48050 | 0.61596 |
| 0.05000 | 0.97827 | 0.48970 | 0.71721 |
| 0.02500 | 1.00895 | 0.49471 | 0.77325 |
| 0.01250 | 1.02474 | 0.49732 | 0.80276 |
| 0.00625 | 1.03275 | 0.49865 | 0.81791 |
| Exact corner | 1.04083 | 0.50000 | 0.83333 |

The [output](../../collection/Live-Relay/four.txt) includes a grid refinement at fixed length, altered shape, gain, mass and aspect ratio, a massless failure and a deliberate pulse imbalance. Changing pulse length tests physical scaling separately from numerical refinement. At the smallest equal length the fourth field was only $1.57\times10^{-12}$. See [precision](Precision.md) and [gravitational cost](Focus.md).
