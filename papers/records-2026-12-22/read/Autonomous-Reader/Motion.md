[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Motion.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Turn the switches over to the clock

[Guide](README.md) · [Operating range](Bound.md) · [Charge separation](Price.md) · [Solver](../../collection/Autonomous-Reader/waves.py) · [Refinement](../../collection/Autonomous-Reader/nonlinear.py) · [Results](../../collection/Autonomous-Reader/nonlinear.txt) · [Retuning](../../collection/Autonomous-Reader/retune.txt) · [Algebra](../../collection/Autonomous-Reader/Response.lean)

In the earlier [two-probe collector](../Physical-Reader/Receiver.md) someone had to operate the switches at the right places and times. Here the values of the material fields operate them. The field equations exchange energy with those same controls. In flat space the energy has no explicit time dependence. The prescribed *shape* of the response as a function of the material readings remains part of the apparatus design.

## 1. A nonnegative potential

The earlier bilinear interaction had a global classical energy estimate for a fixed bounded support. Making that support depend on dynamical rods changes what must be proved. We use instead
$$
 V=\tfrac12m^2|\chi-g(s,z)\psi/m^2|^2,\qquad
 s=T/t_s,\quad z=\mathbf R/b_s .
$$
This potential is nonnegative for all field values. The full canonical energy density is a sum of squares on a flat slice. There are seven scalar fields, one clock, three rods, one signal and two probes. The common potential in [Bound, equation (2)](Bound.md) supplies the forces on all of them. The normalization and initial slopes are physical inputs. With a compactly supported perturbation, energy conservation compares configurations against the same homogeneous background.

Completing the square adds a signal restoring term. Reusing the old switch would spoil the calibration. Put $\beta=1/m^2$ and let $u_j,v,E_g$ denote the advanced target, output and correction matrix of [Bound](Bound.md). At frozen labels use
$$
 (vI+E_g-\beta u g^\top)g=f .
$$
Pairing solutions against the advanced tests cancels the extra force exactly at first order in the incoming signal. The contraction estimates give a smooth solution uniformly for $1/2\le m\le2/3$. Only the design uses advanced propagation. The experiment starts with initial data and evolves causally.

## 2. How the first disagreement appears

Use the plateau input $x\ne0$, and rescale the interacting signal and probes by $x$, calling the resulting fields $\Psi,C_i$. Let $g'=g(s,z)$, $\delta g=g'-g(t,y)$ and $`V_{ji}=v\delta_{ji}+(E_g)_{ji}`$. Whenever the labels equal their free values at the output, [the comparison identity](Bound.md) gives

```math
 \frac{M_j}{x}-1=
 \int\sum_i \delta g_i
 \left[\Psi(V_{ji}-\beta(g_i+g_i')u_j)+C_i u_j\right]\,dt\,d^3y. \tag{1}
```

The regulated operation proved in [Bound](Bound.md) has exactly this property. The same formula compares laboratory-slice outputs outside that regime if one uses the full support of the actual forces. No initial probes are present.

Put $\lambda_t=x^2/t_s^2,\lambda_r=x^2/b_s^2$. Use subscript zero for the frozen solution. The leading displacements of the labels are $\lambda_t a$ and $\lambda_r b$ with

```math
 a=R_0[\Psi_0\,\partial_t g\cdot(C_0-\beta g\Psi_0)],\qquad
 b=R_0[\Psi_0(D_y g)^\top(C_0-\beta g\Psi_0)],
```

where $R_0$ is massless retarded propagation applied componentwise. Define $`L_{ji}=\Psi_0(V_{ji}-2\beta g_i u_j)+(C_0)_i u_j`$. The first derivatives of the two gains are
$$
 K_{jt}=\int L_{ji}(\partial_t g_i)a,\qquad
 K_{jr}=\int L_{ji}(\nabla g_i\cdot b)
$$
with the species summed and the spacetime measure understood. Smooth dependence of the retarded equations on the two squared-amplitude parameters gives
$$
 M_j=x+x^3(K_{jt}/t_s^2+K_{jr}/b_s^2)+O(x^5)
$$
for fixed positive slopes. Since $\delta g=0$ at zero load, the variations of the bracket in (1) do not enter these derivatives.

For $m=2/3$ the finest-grid estimate is

```math
 K\simeq\begin{pmatrix}0.0046335&-0.0022581\\0.0004115&-0.0032226\end{pmatrix}.
```

A clock change raises both estimates here, while rod motion lowers both. With equal slopes the first rises and the second falls. The relative sizes matter. These particular signs are numerical results at the stated design. Positive energy alone does not imply them.

## 3. Propagate without freezing the controller

The radial solver uses the seven equations in [Bound](Bound.md). Spherical symmetry reduces the three rod perturbations to a radial vector. The spatially radial force $`f_r\,\hat r`$ is the gradient of the primitive $`-\int_r^{9/8} f_r(t,q)\,dq`$ inside the support. The gradient commutes with free propagation. The implementation uses a sine basis for $r$ times each radial scalar, a radial box of length three, and causal convolution with $\sin(\omega t)/\omega$. The trapezoid endpoint correction is $\Delta t^2$ times the source divided by 12. On the inverse side the advanced convolution uses the reversed time array. The radius of the outer boundary and the elapsed time avoid a reflected wave on the switch region.

For interpolation, split the inverse into a smooth weight multiplying the two known profiles. Interpolate just those weights with bicubic splines and evaluate the tapers and their derivatives in the displaced material chart. Iterate the coupled retarded equations through $t=13/8$, $r\le9/8$. Stop a trial if its iterates leave the displacement guard or reverse the radial label. Check both the output propagated from $g'\Psi$ and the separate adjoint expression (1). For the final energy use outgoing source spectra for every field. The residual is the total energy change divided by $x^2$, including the clock's charge term. Meanings of the four margins in [the log](../../collection/Autonomous-Reader/nonlinear.txt) are the sampled minima of $s_t-|s_r|$, $z_r-|z_t|$, $z/r$ and $s_tz_r-s_rz_t$, here writing $z$ for the radial rod coordinate.

| Mass | Frozen energy per $x^2$ | First gain at $\lambda_t=\lambda_r=1$ | Second gain | Minimum clock margin on strip |
|---|---:|---:|---:|---:|
| $1/2$ | 0.00710685 | 1.008849 | 0.989996 | 0.439 |
| $7/12$ | 0.00407292 | 1.004221 | 0.995133 | 0.747 |
| $2/3$ | 0.00273367 | 1.002396 | 0.997157 | 0.868 |

The table deliberately tests loads far beyond the proved operating range. It assumes no subsequent reactivation. These entries are numerical laboratory-slice predictions under the finite support ansatz. Beyond the small-amplitude theorem, sampled margins cannot certify the global chart or continued closure of the interaction. At 80 radial steps per unit the light case's energy residual was $2.66\times10^{-4}$, a few percent of its energy. At 200 it was $-2.14\times10^{-7}$. The final refinement from 160 to 200 changed reported gains by at most $6.3\times10^{-6}$. The adjoint and direct reading share a grid and agree more closely. That agreement cannot bound their shared error.

**Failure retained.** With $m=7/12$ and both loads six the temporal and determinant margins on the finest grid were $-0.530$ and $-0.253$. The same signs occur at 120 radial steps. This suggests a breakdown of the material chart during operation. In the lighter trial at load six an iterate folded radially. A stopped iteration establishes no physical reversal. A separate [homogeneous nonlinear example](../Physical-Reader/Switch.md) has an analytical proof of reversal.

## 4. Try to hide the mass again

A pair of unknown initial reference slopes gives two tuning parameters. [The second calculation](../../collection/Autonomous-Reader/retune.py) chooses $m=2/3$ with equal loads, then uses the estimated $K$ for $m=1/2$ to adjust its two loads at fixed input. The lighter matrix on the finest grid has determinant about $-1.98\times10^{-4}$. An invertible exact derivative would imply a locally open response by the inverse function theorem on an extended parameter neighbourhood. This alone would not ensure the matching solution has two positive loads. The computation explicitly checks their signs. No rigorous determinant enclosure or exact equality at finite amplitude is claimed.

At reference load $8\times10^{-7}$, fitted light loads were approximately $2.2753\times10^{-7}$ and $2.3381\times10^{-7}$. The resulting two gains matched within $10^{-12}$ on the 160-step grid. At reference load 0.25, fitted loads were 0.07108 and 0.07303. Doubling the input exposed a small second-gain difference. The first-gain difference changed sign between grids, so its sign is unresolved.

At the small loads the two normalized clock losses were about **0.00711 and 0.00273**. Their difference is much larger than the grid change. Most importantly, [Price](Price.md) proves separation for the two specified masses throughout an explicit operating interval **even when the slopes differ and the two gains agree only approximately**. Forming the observable still requires the clock's own slope calibration. The fitted settings demonstrate how little can be inferred from two numerical readings when the apparatus can change.
