[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R109/Spatial/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A spatial write with its own gravitational field

[R109](../README.md)

**The direction taken in field space can change the final field while the entire spacetime stays the same.** A passing wave nevertheless gives a freely falling witness a measurable velocity relative to the scalar background. Here is an exact example including the energy and momentum constraints.

## One wave

Use $c=1$, signature $(-,+,+,+)$, $\kappa=8\pi G_{\rm N}$ and $a=\sqrt{2\kappa/3}$. Couple Einstein gravity to the wave map $\Psi=(\phi,q)$ with positive target metric
$$
G=d\phi^2+e^{-a\phi}g_{ab}(q)dq^a dq^b .
$$
The matter Lagrangian is $-\frac12 h^{\mu\nu}G_{AB}\partial_\mu\Psi^A\partial_\nu\Psi^B$ for spacetime metric $h$. No potential or extra source enters. Take $T>0$, $x\in\mathbb R$ and periodic $y,z$ of coordinate area $\mathcal A$. For any smooth curve $\gamma$ whose velocity vanishes outside $[0,w]$, set

```math
\begin{aligned}
u&=T-T_0-x,\quad q=\gamma(u),\quad F(u)=|\gamma'(u)|_g^2,\\
R^2&=T/T_0,\quad\phi=a^{-1}\log(T/T_0),\\
\Lambda(u)&=\kappa T_0\int_{-\infty}^u F(s)\,ds,\quad
\epsilon=\Lambda(+\infty),\quad B=\log R+\Lambda,\\
ds^2&=e^{2B}(-dT^2+dx^2)+R^2(dy^2+dz^2).
\end{aligned}
```

The metric and stress see the full speed profile $F$, including its location and duration. They are independent of the direction of motion in the target at fixed $F$.

**Matter equations.** In the $\phi$ equation the extra term $(a/2)e^{-a\phi}g_{ab}\partial q^a\cdot\partial q^b$ vanishes because $du$ is null. The remaining equation is $\partial_T(R^2\partial_T\phi)=0$. In the $q$ equation the target connection term $\Gamma^a_{bc}(g)\partial q^b\cdot\partial q^c$ also vanishes. The rest is

```math
\partial_\mu\big(\sqrt{-h}\,e^{-a\phi} h^{\mu\nu}\partial_\nu q^a\big)=0 .
```

The longitudinal coefficient is $R^2e^{-a\phi}=1$ times the flat inverse in $T,x$. Every such curve solves the remaining wave equation. No target geodesic assumption is needed. The prescribed warp is material input and exactly compensates the expanding transverse area.

**Gravity.** In trace-reversed form Einstein's equations require

```math
\mathrm{Ric}=\kappa\left[d\phi\otimes d\phi+R^{-2}F\,du\otimes du\right].
```

The base Ricci components for the warped metric are

```math
\begin{aligned}
\mathrm{Ric}_{TT}&=-B_{TT}+B_{xx}+1/(2T^2)+B_T/T,\\
\mathrm{Ric}_{xx}&=B_{TT}-B_{xx}+B_T/T,\qquad
\mathrm{Ric}_{Tx}=B_x/T .
\end{aligned}
```

The transverse components vanish since $R^2$ is affine in $T$. Substitution gives $`3\,dT\otimes dT/(2T^2)+\Lambda'(u)\,du\otimes du/T`$, exactly the required result. In particular the off-diagonal momentum equation holds pointwise.

The scalar-slice unit normal $n=e^{-B}\partial_T$ measures stiff density $3e^{-2B}/(4\kappa T^2)$ and right-moving wave density $\rho_q=e^{-2B}F/R^2$, with longitudinal energy flux $+\rho_q$. The integral of wave energy is finite,

```math
E_q(T)=\mathcal A\int e^B R^2\rho_q\,dx
=\frac{\mathcal A}{\kappa T_0R}(1-e^{-\epsilon}) .
```

The scalar background extends to spatial infinity. The energy here counts only the wave. The longitudinal and transverse normal expansion rates differ by $e^{-B}\Lambda'(u)$.

## Who moves after the write?

At fixed $x$ the field changes from $\gamma(0)$ to $\gamma(w)$ over $T_0+x\le T\le T_0+x+w$. A witness held there has signed proper acceleration along $e_x=e^{-B}\partial_x$ equal to $e^{-B}B_x=-e^{-B}\Lambda'$. The required integrated acceleration is exactly $-\epsilon$. The worldline is geodesic before and after, generally accelerated during the write.

Instead release a test witness at rest at $x_i>0$, $T_i=T_0+x_i$. Write its unit velocity as $n\cosh\chi+e_x\sinh\chi$. The geodesic equations reduce to
$$
\frac{dx}{dT}=\tanh\chi,\quad
\frac{d\tau}{dT}=\frac{e^B}{\cosh\chi},\quad
\frac{d\chi}{dT}=\Lambda'(1-\tanh\chi)-\frac{\tanh\chi}{2T}.
$$
Put $C=R\sinh\chi$. Changing variable to $u$ gives

```math
\frac{dC}{du}=\sqrt{R^2+C^2}\,\Lambda',\qquad
\frac{dT}{du}=\frac{1+e^{2\chi}}{2}.
```

Consequently $C\ge0$, $0\le\chi\le\Lambda$ and exit at $u=w$ occurs after a coordinate duration between $w$ and $w(1+e^{2\epsilon})/2$. If $i,e$ mark entry and exit, integrate the derivative of $`\mathrm{arsinh}(C/R_*)`$ with $`R_*=R_i,R_e`$ to obtain
$$
R_i\sinh\epsilon\le C_e\le R_e\sinh\epsilon .
$$
After exit $C=C_e$ and
$$
\tanh\chi=\frac{C_e}{\sqrt{R^2+C_e^2}},\qquad
x-x_e=2T_0 C_e\left(\sqrt{R^2+C_e^2}-\sqrt{R_e^2+C_e^2}\right).
$$
Thus every nontrivial single wave gives positive relative velocity, decaying with expansion. This is gravitational drift relative to the frame defined by $\nabla\phi$. It carries no information about the choice among equal-speed curves. No material absorption or detector recoil law was assumed.

**Balanced option.** Enlarge $g$ to a product of two targets. Take independent curves of $u$ and $v=T-T_0+x$ in different factors, adding their two profiles in $\Lambda$. There are no mixed contractions in the source or connection, so the same verification applies. For identical speed profiles $B_x=0$ on $x=0$ throughout. That fixed central witness is geodesic and experiences a write with zero drift. This requires a second incoming wave and a second field sector.

## Example and checks

Take $g=dX^2+\exp(X^3/3)dY^2$. Normalize the integral of $\exp[-1/(z(1-z))]$ on $`0<z<1`$ to a smooth step $s(z)$ from zero to one, constant outside. The controls $`X=\pm s(u/w),\,Y=0`$ have identical speed. A further check uses $dY/dX=0.7\exp(-X^3/6)$, for which both speed squares acquire the factor $1.49$.

Run **python check.py** with NumPy. It computes the two connections, differentiates spacetime connection and field derivatives by complex steps, and compares the full Einstein and wave-map equations at 400 configurations. Gaussian quadrature evaluates the pulse integrals. An independent geodesic integration in $T$ checks the bounds at two resolutions. For $T_0=1$, $w=8$, $\kappa=4/3$, $x_i=1$, $Y=0$, the exit speed is about $0.23663$ in either branch. See **results.txt**. These are checks on exact solutions, with no observational data.

The front transports a prepared difference. At $T=T_0$ the left half-line behind it already has the new value. For initially compact differences one can append a plateau of duration $H$ in $u$ followed by the time-reversed step. Then the initial difference lies in $[-2w-H,0]$ and the new value lasts only until the trailing wave arrives. The geometry is identical between signs in both constructions. The single-front recoil formulas apply through the plateau. Neither construction supplies an autonomous writer, a transversely localized device or a proof of stability.
