[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Rods.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a loaded rod measures

[Local constraint derivation](../Clock-Sky/Local.md) · [Probe calculation](../Clock-Sky/Light.md) · [Exact checks](../../collection/Joint-Geometry/rods.py) · [Results](../../collection/Joint-Geometry/rods.txt)

The local constraints force a common **flux law** for the three scalar rods and the scalar clock on a regular range of initial data. They also fix the wave speed of a rod as its momentum and gradient both go to zero. A loaded rod can have a different speed along its gradient even when every transverse measurement gives the zero-load answer.

## 1. Separate the four reference fluxes

Use the hypotheses of the [local derivation](../Clock-Sky/Local.md), including separate smooth shift-invariant reference energies, ordinary spatial momentum constraint and preservation of all constraints for arbitrary lapse. Work near a point where the clock can absorb the remaining energy with $`\partial_q h_0(q_*,0)\ne0`$. Each scalar has momentum per volume $q$, gradient $g=\nabla\phi$ and $Y=|g|^2/2$. The rod energy is $h_r(q,Y)$ and the clock energy is $h_0(q,Y)$. Write

```math
\beta=(h_r)_{qq}(0,0)(h_r)_Y(0,0)>0,\qquad
E_a(q,Y)=(h_a)_q(h_a)_Y-\beta q,
```

with $h_a=h_r$ for $a=1,2,3$. The condition $`(h_r)_q(0,0)=0`$ makes this $\beta$ the derivative of the rod flux coefficient at zero load.

The gravitational bracket contributes $`-2\beta\,\nabla_iP^{ij}`$ and the scalar curvature coefficient $F_R=T$ is a nonzero constant. The optional probe contributes $J=\beta j$, where $j$ is its momentum density per volume. This last relation follows by taking the three small rod gradients to zero with zero rod momenta and a spatially constant clock. The pointwise bracket identity and the momentum constraint now give

```math
\sum_{a=0}^3 E_a(q_a,Y_a)\,g_a=0,\qquad
\sum_{a=0}^3 q_a g_a=r,\qquad r^j=2\nabla_iP^{ij}-j^j.
```

**Rods.** Set $g_0=0$. In an orthonormal frame choose three independent, arbitrarily small nonzero gradients as the columns of a matrix $G$. Use linear scalar profiles in the local coordinates. Prescribe any sufficiently small rod momenta at the point by fixing the divergence of $P$ so that $r=Gq_{\rm rods}$. On a neighbourhood set $q_{\rm rods}=G^{-1}r$ using the local gradients. Solve the scalar constraint for $q_0$ on the regular clock branch. This is possible by continuity, shrinking the neighbourhood if necessary. Independence of the three columns forces each rod coefficient $E_a$ to vanish separately. Varying the lengths and momenta and using continuity covers small $Y\ge0$ and small $q$.

**Clock.** Fix such a $G$ and choose a small clock gradient $g_0$. The momentum equations on the patch now give

$$q_{\rm rods}=G^{-1}(r-q_0g_0).$$

After substitution, the derivative of the scalar constraint per volume with respect to $q_0$ is

```math
 (h_0)_q-\sum_{a=1}^3 (h_r)_q(q_a,Y_a)(G^{-1}g_0)_a.
```

It stays nonzero for sufficiently small $g_0$ at fixed $G$ near the chosen filling. To target a nearby value of $q_0$, prescribe small rod momenta and choose $\nabla_iP^{ij}$ at the point to meet the momentum equations. Adjust the scalar curvature there to meet the energy equation, which is possible because $T\ne0$. These changes are independent in the local metric and momentum construction. Start with $G$ small enough that its energy cost keeps the curvature adjustment inside the regular region. The implicit function theorem then supplies $q_0$ on a patch, with the prescribed value at its centre. The rod coefficients already vanish there. Thus $E_0g_0=0$, giving $E_0=0$ for nonzero $g_0$ and by continuity at zero.

Consequently every accessible reference in these neighbourhoods obeys

$$\boxed{h_qh_Y=\beta q.}$$

This is local in field values as well as position. There is no assertion across singular clock branches, for inaccessible loads or for interactions between reference fields. Conversely these flux identities together with the gravitational and probe bracket identities give the momentum constraint in the lapse bracket.

## 2. Compute the two signed wave speeds

Freeze a background in an orthonormal frame at unit lapse and zero shift. Test a single scalar on that fixed geometry. The principal terms come from

$$\dot\phi=h_q,\qquad \dot q=\nabla\cdot(h_Y\nabla\phi).$$

For a plane wave with phase $k\cdot x-\omega t$ define $n=k/|k|$, $d=g\cdot n$ and $s=\omega/|k|$. The perturbation of the gradient is longitudinal. Set $u=n\cdot\delta g$. Linearization gives

```math
\begin{pmatrix}
s+h_{qY}d & h_{qq}\\
h_Y+h_{YY}d^2 & s+h_{qY}d
\end{pmatrix}
\binom{u}{\delta q}=0,\qquad
\boxed{(s+h_{qY}d)^2=h_{qq}(h_Y+h_{YY}d^2).}
```

The sign of the shift in $s$ follows from the stated phase and momentum convention. The coefficient $h_{YY}d^2$ uses $Y=|g|^2/2$. The roots describe the scalar principal part wherever the waves propagate. Full coupled gravity modes, stability and a physical clock readout require additional analysis.

For the rod at $q=g=0$ the squared speed is $\beta$. At $g=0$ and finite $q$, differentiation of the flux law instead gives $s^2=h_{qq}h_Y=\beta-h_qh_{qY}$. Even a spatially uniform running clock need not have waves at speed $\sqrt\beta$.

At $q=0$ and sufficiently small $g\ne0$, the rod has $h_Y\ne0$. The flux law gives $h_q(0,Y)=h_{qY}(0,Y)=0$ and $h_{qq}h_Y=\beta$. Hence

$$
s_\perp^2=\beta,\qquad
s_\parallel^2=\beta\left(1+\frac{2Y h_{YY}(0,Y)}{h_Y(0,Y)}\right).
$$

The transverse speed alone cannot reveal this dependence on the load.

## 3. A counterexample and a converse

In units with field scale one, take the same energy for all four references,

$$h=\sqrt{(1+q^2)(1+2\beta Y)}-1.$$

This has the required rod behaviour at the origin and a regular clock branch at any $`q_*\ne0`$ with $Y=0$. The two first derivatives are $q(1+2\beta Y)/(1+h)$ and $\beta(1+q^2)/(1+h)$, so their product is exactly $\beta q$. Substitution gives

$$
\left(s+\frac{\beta qd}{1+h}\right)^2
=\frac{\beta}{1+q^2}\left(1-\frac{\beta d^2}{1+2\beta Y}\right).
$$

For $\beta=1$ the following are the signed phase speeds. In the parallel column $n$ points along $g$ when $g\ne0$. Both directions agree when $g=0$.

| $q$ | $\lvert g\rvert$ | Parallel roots | Transverse roots |
|---:|---:|---:|---:|
| $0$ | $0$ | $-1,\ 1$ | $-1,\ 1$ |
| $0$ | $3/4$ | $-4/5,\ 4/5$ | $-1,\ 1$ |
| $3/4$ | $0$ | $-4/5,\ 4/5$ | $-4/5,\ 4/5$ |
| $3/4$ | $3/4$ | $-1,\ 7/25$ | $-4/5,\ 4/5$ |

**An initial slice for every row.** Choose a flat patch, no additional probe, $T=-1/2$ and the shifted gravitational energy $F=-R/2+2[\mathrm{tr}(P^2)-p^2/2]$. Use the table's $q,g$ for rod one, with $g$ along the first axis. Give the other two rods zero momenta and gradients $3/4$ along the second and third axes respectively. Give the clock momentum $q_0=3/4$ and gradient $g_0=-qg/q_0$. All reference momenta and gradients are spatially constant. Their net momentum vanishes. Take $P^{ij}=-A\delta^{ij}$ with $A>0$ constant and $A^2=\sum_{a=0}^3 h_a/3$. Then $F=-3A^2$ and both constraints hold throughout the patch. The four values of $A^2$ in order are $1/4,1/3,1/3,13/24$.

For $g\ne0$ the three rods are independent and the derivative used to solve for the clock is $`(h_0)_q+(q/q_0)(h_r)_q>0`$. Rows with $g=0$ are limits with one vanishing rod gradient. The departure from equal speeds already occurs at arbitrarily small nonzero gradient.

**Converse.** Suppose both signed roots are exactly $-\sqrt\beta,+\sqrt\beta$ in every direction throughout a connected open range of loads. For $g\ne0$ their sum in the parallel direction forces $h_{qY}=0$. The transverse equation gives $h_{qq}h_Y=\beta$, so $h_{qq}\ne0$. Comparing the parallel and transverse equations now gives $h_{YY}=0$. Continuity covers any accessible boundary at $g=0$. Therefore $h_Y=b$ is constant and nonzero. The flux law fixes $h_q=\beta q/b$. Integration gives

$$\boxed{h=\frac{\beta}{2b}q^2+bY+c.}$$

Conversely this family has the stated flux and both roots for all loads. Positive kinetic energy selects $b>0$. Zero energy at the rod origin sets $c=0$ on a range reaching that origin. Different scalars can still have different normalizations. The proof requires an open range of independently variable loads.

## 4. What a calibration would need

Three exactly unloaded rods have vanishing gradients and cannot label positions. One can define a limiting speed by decreasing both their momenta and their gradients while the gradients remain independent at each finite step. The local existence argument gives no uniform patch size, signal strength or measurement precision in that limit.

At zero momentum, compare longitudinal and transverse travel on the same background while varying the gradient. For the example at $|g|=3/4$ and $\beta=1$, longitudinal propagation over a fixed distance takes $5/4$ of the transverse time in the frozen frame. With momentum present, measure the two directions separately because their signed speeds can have a nonzero mean. Such comparisons require a consistent local time and distance calibration and a regime in which the principal part describes the signals. A clock's own rate $\dot\phi_0$ is a separate observable.

The extra [electromagnetic test](../Clock-Sky/Light.md) compares its modes to the fixed speed $\sqrt\beta$. Replacing that reference by the response of a particular loaded rod changes the premise. No measurement or universal equality of propagation speeds follows from the constraint calculation alone.

Run `python -B rods.py` with Python 3.8 or later. The [program](../../collection/Joint-Geometry/rods.py) checks the two energy laws, characteristic coefficients and table using exact rational arithmetic at selected loads. Its [output](../../collection/Joint-Geometry/rods.txt) checks the examples. The open-set arguments above are analytic.
