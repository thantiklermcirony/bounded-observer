[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R112/Equations/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A finite wave train with its exact gravitational response

[R112](../README.md)

**Result.** One sine and cosine pair per wave number gives an exact spatially varying solution of the Einstein and matter equations from ordinary differential equations. The gravitational source is homogeneous but carries directional pressure. The pulse is finite in amplitude and energy on a torus. It has no spatially compact front. The full scalar equations, including perturbations outside this pairing, have positive principal energy on this family for $0\le\eta\le12$. The proof below needs no small-amplitude expansion.

## 1. Action and data

Use $\kappa=8\pi G=3/2$, signature $(-,+,+,+)$ and
$$
 ds^2=-dt^2+a^2dx^2+b^2dy^2+c^2dz^2,\qquad
 V=abc,\quad H_a=\dot a/a,\quad \theta=H_a+H_b+H_c .
$$
Dots are proper-time derivatives. Use the Einstein action with scalar curvature coefficient $1/(2\kappa)$ and the kinetic fields of R111 Nonlinear, extending $X$ to a finite vector of real components. With $F=e^{-\phi}$, $C=1/5$ the matter Lagrangian per invariant volume is
$$
-\tfrac12\left[(\partial\phi)^2+C(\partial Z)^2+(\partial w)^2+
 F\left((\partial U)^2+(\partial Y)^2+\sum_I(\partial X^I)^2\right)\right]
-\frac{\eta}{2\cdot3!}\sum_I C^I_{\alpha\beta\gamma} C_I^{\alpha\beta\gamma},
\qquad C^I=d\phi\wedge dZ\wedge dX^I .
$$
Include separately comoving pressureless dust of proper density $r=\mu/V$, $\mu=1/1000$. Its integral curves at fixed coordinates are geodesics and $\dot r=-\theta r$. This budgets mass. It specifies no internal reading force. On the torus give $Z,U$ circle targets with periods matched to their windings.

Put $q=1/\sqrt{96}$, $Z=x$, $U=qx$, $w=0$, $Y=Y(t)$, $\phi=\phi(t)$ and, for each mode,
$$
\boldsymbol X_n=u_n(t)(\cos k_n y,\sin k_n y).
$$
Additive constant field values can be included. Every $k_n$ must fit the period. Write
$$
P=\dot\phi,\quad K=\sum_n\dot u_n^2,\quad W=\sum_n(k_nu_n/b)^2,\quad
D=\eta W/a^2,\quad d=DP^2,\quad \alpha=\eta P^2/(Fa^2).
$$
For each pair separately the temporal and proper spatial derivatives are orthogonal. Their summed squared norms are $K,W$ pointwise. The three-forms have only orthonormal $0xy$ components, of squared magnitudes summing to $P^2 W/a^2$. Thus every momentum density and off-diagonal spatial stress vanishes, without averaging.

## 2. Matter equations and pressures

In these fields the scalar Lagrangian is
$$
\mathcal L=\tfrac12\big[(1+D)P^2+F(\dot Y^2+K-W-q^2/a^2)-C/a^2\big].
$$
The exact equations are

```math
\begin{aligned}
\dot Y&=q/(VF),\\
\frac{d}{dt}[V(1+D)P]&=-\tfrac12 VF(\dot Y^2+K-W-q^2/a^2),\\
\ddot u_n&=(P-\theta)\dot u_n-(1-\alpha)(k_n/b)^2u_n .
\end{aligned}
```

The first equation uses $VF\dot Y=q$ from the launch. For explicit integration $\dot D=2\eta a^{-2}[\sum_n k_n^2u_n\dot u_n/b^2-(H_a+H_b)W]$. The field $P$ therefore evolves without solving any implicit acceleration equation.

These equations also follow before restriction. The $Z$ and $U$ currents have only an $x$ component independent of $x$. The spatial part of the extra $\phi$ current is proportional to $\sum_I\dot X^I X^I_y=0$. The time derivative of each $X^I$ drops out of the three-form because $`d\phi=P\,dt`$. Its equation is $\partial_t(VF\dot X^I)=V(F-\eta P^2/a^2)X^I_{yy}/b^2$. Thus the ansatz remains closed, including at zero mode and at nodes. An unpaired cosine would generally produce inhomogeneous stress and momentum.

Varying the lapse and the three stretches gives

```math
\begin{aligned}
\rho&=r+\tfrac12\big[(1+D)P^2+F(\dot Y^2+K+W+q^2/a^2)+C/a^2\big],\\
p_x&=\mathcal L+(C+Fq^2)/a^2-d,\qquad
p_y=\mathcal L+FW-d,\qquad p_z=\mathcal L .
\end{aligned}
```

Indeed the scalar energy is the velocity contraction of the conjugate momenta minus $\mathcal L$. The spatial variation uses $\mathcal L+\partial_{\log a_i}\mathcal L$ at fixed coordinate fields. In particular the wedge contributes $(d/2)(1,-1,-1,1)$ in orthonormal covariant components. Its trace-reversed spatial contribution points entirely along $z$. Counting it as an isotropic energy would change the evolution.

## 3. Einstein equations and the launch constraint

The metric gives $`\mathrm{Ric}_{ii}/a_i^2=\dot H_i+\theta H_i`$ and $`\mathrm{Ric}_{00}=-\dot\theta-\sum_i H_i^2`$. The momentum constraints vanish and the remaining equations are

```math
\begin{aligned}
H_aH_b+H_bH_c+H_cH_a&=\kappa\rho,\\
(\dot H_a,\dot H_b,\dot H_c)+\theta(H_a,H_b,H_c)
&=\kappa\left((C+Fq^2)/a^2,\ FW,\ d\right)+\tfrac{\kappa r}{2}(1,1,1).
\end{aligned}
```

Substitution of the matter equations gives $\dot\rho=-\sum_i H_i(\rho+p_i)$. The left side minus the right side of the first equation then has derivative $-2\theta$ times itself. This propagates the Hamiltonian constraint.

At $t=0$ use the geometry of the earlier $T=3$ slice,
$$
(a,b,c)=(2,\sqrt3,\sqrt3),\quad
H_a=\tfrac12(1/6+9/20+1/64),\quad H_b=H_c=1/12,\quad
e^\phi=3,\quad\dot Y=q/2.
$$
Take $u_n(0)=0$ and $\dot u_n(0)=v_n$. The extra form vanishes initially. Keep the gravitational data fixed by taking
$$
P(0)=\sqrt{1/36-\tfrac13(\sum_n v_n^2+\mu)}
$$
with positive radicand. This compensates the wave energy $K(0)/6$ and dust energy $\mu/6$. Then $\rho_0=229/5760$ and $\theta_0=309/640$, independent of the wave numbers and $\eta$.

For the specific experiment take $y$ of period $2\pi$, $k_n=10n$, $0\le n\le6$ and

```math
d_n=(2-\delta_{n0})\binom{12}{6+n}/4096,\qquad
u_n=\sqrt{d_n}\,x_n,\qquad x_n(0)=0,\quad \dot x_n(0)=\nu=1/10 .
```

Thus $K=\sum d_n\dot x_n^2$, $W=\sum d_n(k_n x_n/b)^2$, $\sum d_n=1$ and $P(0)^2=217/9000$. The fixed projection $\sum\sqrt{d_n}X_n^{\cos}$ begins with velocity $\nu\cos^{12}(5y)$ by the binomial theorem. This **component** has peaks even though the total energy has none. The remaining components are physical fields in the model, with their full stress included.

## 4. Bounds on the expanding solution

All three spatial Ricci sources are nonnegative. Multiplying the rate equations by $V$ shows $H_i\ge0$. Each $\rho+p_i\ge0$, so $\rho\le\rho_0$. The time equation reads
$$
\dot\theta=-\sum_i H_i^2-\kappa[P^2+F(\dot Y^2+K)+r/2]\le-\theta^2/3.
$$
The constraint and $\sum_i H_i^2\ge\theta^2/3$ imply $\rho\le\theta^2/(3\kappa)$, hence $|P|\le 2\theta/3$. Put $m=1+\theta_0 t/3$. Integration gives
$$
0<\theta\le\theta_0/m,\qquad e^\phi\le3m^2,\qquad \rho e^\phi\le\theta_0^2/\kappa .
$$
The scales are positive and bounded on each finite interval. The energy then bounds all velocities there and $1+D\ge1$. Ordinary differential equation continuation gives the solution for all future finite times **if these kinetic laws continue unchanged**. For a theory with a later switch at $\phi=\log4$ use only the initial segment. Through $t=0.60$, $\phi-\log3\le0.60\sqrt{2\rho_0}<1/4<\log(4/3)$.

## 5. Scalar hyperbolicity beyond the paired modes

This check allows spatial variations in all directions at the solution. Let $z_0=1/a$, $\boldsymbol v=\dot{\boldsymbol X}$ and $\boldsymbol g=\partial_y\boldsymbol X/b$. Then $|\boldsymbol v|^2=K$, $|\boldsymbol g|^2=W$, $\boldsymbol v\cdot\boldsymbol g=0$. Define
$$
\beta=5\eta P^2 W,\qquad \gamma=\eta z_0^2 K,\qquad D=\eta z_0^2 W .
$$
Here $\beta$ is local to this algebra. There are no additional null beams. The velocity Hessian of the Lagrangian is the positive kinetic metric with $D$ added to its $\phi\phi$ entry. To test the negative spatial Hessian, vary the orthonormal spatial derivatives of $\phi,Z,\boldsymbol X$ by $p_i,r_i,\boldsymbol t_i$ respectively. Before multiplication by $\eta$ the wedge contribution to the **positive-sign** spatial Hessian is

```math
\begin{aligned}
&P^2W(r_x^2+r_z^2)-z_0^2W p_z^2
+z_0^2\sum_{i=y,z}|P\boldsymbol t_i-\boldsymbol v p_i|^2\\
&\qquad+2P^2 z_0\,\boldsymbol g\cdot(2r_x\boldsymbol t_y-r_y\boldsymbol t_x),
\end{aligned}
```

This follows by differentiating the temporal and spatial alternating minors twice, including the second variation of the temporal minor itself.

Subtract this contribution times $\eta$ from the ordinary positive spatial kinetic form. Normalize $r_i,\boldsymbol t_i$ by multiplying them by $\sqrt C,\sqrt F$ respectively. The only coupled blocks, up to signs of off-diagonal entries, are

| Variables | Diagonal | Absolute off-diagonal |
|---|---|---|
| $p_y,t_y$ along $\boldsymbol v$ | $1-\gamma,1-\alpha$ | $\sqrt{\alpha\gamma}$ |
| $p_z,t_z$ along $\boldsymbol v$ | $1-\gamma+D,1-\alpha$ | $\sqrt{\alpha\gamma}$ |
| $r_x,t_y$ along $\boldsymbol g$ | $1-\beta,1-\alpha$ | $2\sqrt{\alpha\beta}$ |
| $r_y,t_x$ along $\boldsymbol g$ | $1,1$ | $\sqrt{\alpha\beta}$ |

The remaining diagonal entries are $1,1-\alpha$ or $1-\beta$. Missing directions at zero norms can be chosen by continuity. Sufficient conditions are therefore $\alpha+\gamma<1$ and $\alpha+\beta+3\alpha\beta<1$.

There is a weaker sufficient test if only the principal equations are needed. Subtract $4P^2z_0\boldsymbol g\cdot(r_x\boldsymbol t_y-r_y\boldsymbol t_x)$ from the displayed wedge quadratic form. Its coefficients are antisymmetric in the two spatial derivative indices, so they contract to zero against commuting second derivatives. This moves the entire cross term into the last block, changing its sign but leaving its determinant unchanged. The resulting positivity test is $\alpha+\gamma<1$ and $\beta<1$. The following proof meets even the original stronger test.

**Both hold automatically.** Put $s=C/(2\rho a^2)$, so $0\le s\le1$. Positivity in the energy formula gives
$$
P^2+FK+FW\le2\rho(1-s).
$$
With $M=5\eta\rho^2 e^\phi$ this yields
$$
\alpha+\gamma\le4Ms(1-s),\qquad
\beta\le M(1-s)^2,\qquad
M\le60\rho_0\theta_0^2/\kappa<0.371 .
$$
The second bound uses $4P^2FW\le(P^2+FW)^2$. For $s\le1/4$ take $\alpha\le3M/4,\ \beta\le M$. Otherwise take $\alpha\le M,\ \beta\le9M/16$. In both cases $\alpha+\beta+3\alpha\beta<0.97$. No bound on frequency or small launch velocity beyond the constraint was used.

The two positive Hessian blocks give a symmetric first-order scalar reduction. With Hessian blocks $P^{\mu\nu}$, use the time velocities and spatial derivatives as variables. Replace mixed derivatives by spatial derivatives of velocities and multiply the gradient compatibility equations by $-P^{ij}$. The time matrix has positive blocks $P^{00},-P^{ij}$ and the spatial matrices are symmetric by Hessian symmetry. Moreover a timelike covector cannot be characteristic. In its rest frame varying only temporal derivatives makes each temporal alternating minor linear in the variation and leaves the purely spatial minor unchanged. The wedge adds a nonnegative quadratic form to the strictly positive ordinary velocity block. Thus the scalar characteristic cone respects the metric speed limit. This does not prove stability of a general gravitating dust flow or a detector with extra interactions.

## Replay

Run **python -B check.py** with SymPy. The script checks the lapse and pressure identities, scalar and gravitational evolution, all Ricci components, conservation and constraint propagation, the three-form Hessians, the seven launch weights and the rational principal bounds. See **results.txt**. It checks algebra and inequalities. No empirical waveform is used.
