[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/Route.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can someone read the record after the field passes?

[Guide](README.md) · [Pulse limit](Cycle.md) · [Trajectories](../../collection/Finite-Memory/route.py) · [Output](../../collection/Finite-Memory/route.txt)

The [quantum meter](Meter.md) sees the write as it happens. A different reader can start afterwards if the transverse direction closes into a loop. This calculation tests whether two charged paths can actually meet before the return pulse.

## What is left to measure?

Assume a compact $U(1)$ field with a probe of charge $e$. On the unit circle the holonomy is $W=\exp(i e X/\hbar)$, invariant under allowed large gauge shifts for that charge. A pulse changing $X$ by $\Delta X$ changes $W/W_{\rm blank}$ by the corresponding phase. The local field strength vanishes on the plateau. A simply connected laboratory restricted to it can gauge away a constant $X$. A probe that winds can detect the phase. The need for topology and a charged probe is essential.

This uses the [Aharonov–Bohm phase](https://doi.org/10.1103/PhysRev.115.485). [Hamada, Seo and Shiu](https://arxiv.org/abs/1711.09968) discuss a related use of phase in electromagnetic memory at null infinity. Here the loop is an imposed compact transverse direction and the field is deliberately returned to its initial potential.

## Arrival condition

Take $u=t-Z$, $v=t+Z$. Emit two arms at $Z=0,x_1=0$ and collect at $Z=0,x_1=1/2$ after coordinate duration $\tau$, entirely inside the plateau. The arms travel $\Delta x_1=\pm1/2$ on the cover. At fixed endpoints $\Delta u=\Delta v=\tau$, and a causal trajectory satisfies
$$
 (\Delta x_1)^2\le\Delta v\int\frac{du}{r^2}
 =\frac{\tau^2}{r_i r_f}.
$$
The inequality is Cauchy–Schwarz applied to $dv/du\ge r^2(dx_1/du)^2$. Vertical null pieces can only spend additional $v$. The equality on the right uses the affine radius on the empty plateau. In particular an available double path for massive particles requires
$$
 \boxed{2\tau>\sqrt{r_i r_f}.}
$$
It suffices as well. Set $H=\tau/(r_i r_f)$, $p=\pm1/(2H)$ and
$$
 dx_1/du=p/r^2,\qquad dv/du=\beta^2+p^2/r^2,\qquad
 \beta^2=1-r_i r_f/(4\tau^2).
$$
These geodesics have conserved transverse momentum in the affine parameter $u$, hit the endpoints and have equal proper durations $\beta\tau$. The dynamical phases agree, while the two path integrals of $A$ differ by $X$. The energy in the fixed-coordinate laboratory frame satisfies $E/m=(1+\beta^2+p^2/r^2)/(2\beta)$ and diverges at the null threshold for fixed nonzero limiting radii.

The full plateau maximizes the causal allowance since it maximizes both $\Delta v$ and the integral of $1/r^2$. For duration $dL$ and normalized start and end radii $y_1,y_2$, the condition is
$$
 R/L< 2d/\sqrt{y_1 y_2}\le 2d/\eta .
$$
Strict feasibility permits emission and collection a little inside the endpoints.

## Signal and time together

In an ideal two-arm experiment with a calibrated blank, the two classical signs produce orthogonal path states first at $|e\Delta X|/\hbar=\pi/2$. Thus $`R\ge R_{\min}=\pi\hbar\sqrt\Gamma/(2|e|Q_*)`$ by the [cycle theorem](Cycle.md), and every such experiment needs $L>\eta R_{\min}/(2d)$. For the actual optimal bare waveform the sharper condition is $L>R_{\min}\sqrt{y_1y_2}/(2d)$ at $R=R_{\min}$. This last expression does not optimize over nonmaximal waveforms.

For $\Gamma=\hbar=|e|=1$, unit write, hold, reset and grace ratios and $\eta=1/2$, the optimal shape gives $R_{\min}\simeq5.13889$ and $L>2.33391$ in the same units. [Four runs](../../collection/Finite-Memory/route.txt) check both endpoint integrals and energies. The arrival is at the antipodal station. Returning an answer to the emitter would require additional time.

This calculation treats the field classically and neglects the stress and radiation of the charge, splitter and collector. The orthogonality statement for a prescribed background cannot be used as a perfect discrimination of nonorthogonal quantum inputs. The quantum calculation uses a separate apparatus and includes the corresponding vacuum noise.
