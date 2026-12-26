# A wave that changes the geometry changes its own record

**Daniel John Murray · The Bounded Observer · R229 · Linear response with validated time integration**

[Guide](README.md) · [Curvature conventions](Curvature.md) · [Calculation](ripple.py) · [Enclosures](ripple.txt)

One can see a hidden gravity term by letting a wave produce a directional stress, letting gravity respond and then reading the change in the wave itself. The following calculation includes the waves and the recorder in the source. It solves a coupled **linearization**. A distinct [nonlinear test](Twist.md) uses different initial data and the opposite sign of the squared term.

## 1 · Preparation

Use the action density $-R/2+\beta P^2$ with the conventions of [Curvature §1](Curvature.md), $\kappa=1$. Use the pressure-bearing material and counter of [Event](Event.md) with compression energy density $41n^{4/3}/96$ in place of $5n^{4/3}/4$. Use a different, spatially flat homogeneous background with metric $dT^2-a^2dx^2-b^2dy^2-c^2dz^2$ and coordinate periods $2\pi$. Denote the three expansion rates by $u,v,w$, their sum by $\Theta$, and volume by $V=abc$. Start with unit scales, $n=1/V$ and all rates $4/3$.

The wave preparation uses two homogeneous modes of amplitudes $1,1/2$ with velocities $0,-1/4$. Each spatial direction below carries a pair of real fields $A(T)(\cos\phi,\sin\phi)$ with spatial phase $\phi$.

| Spatial phase | Number of pairs | Initial amplitude per pair | Initial velocity per pair |
| --- | ---: | ---: | ---: |
| $x,y,z$ | 3 | $1/4$ | 0 |
| $x\pm y,\ y\pm z$ | 4 | $1/4$ | $1/8$ |
| $x\pm2z$ | 2 | $1/2$ | $1/4$ |

Write $A_0$ for the counter wave and $W$ for the last two pairs' common amplitude. Put $S_i=\sum_j k_{ji}^2 A_j^2/a_i^2$ with $(a_x,a_y,a_z)=(a,b,c)$. The spatial stress is diagonal by the pairing. The sums of squared amplitudes, squared velocities and squared spatial gradients are $35/16,1/4,51/16$. The total energy is $16/3$, exactly the initial pairwise sum of expansion-rate products. Wave momentum vanishes. Each mode evolves by

$$
 \ddot A_j+\Theta\dot A_j+
  (1+n+\sum_i k_{ji}^2/a_i^2)A_j=0.
$$

For each expansion rate $u_i$ use $\dot u_i=S_i+(\rho_f-p_f+\sum_j A_j^2)/2-\Theta u_i$, with the fluid density and pressure as above including $n\sum_j A_j^2/2$ in its density. Dots are proper-time derivatives. The background has $P=0$, so all $\beta$ give this same evolution.

## 2 · The odd sector

Change the last two amplitudes to $W\pm\epsilon F(T)\cos(ky)$ respectively. Set $g_{xz}=-\epsilon ac H(T)\cos(ky)$. The two paired directions have equal background frequencies. Using both signs cancels first-order changes in total squared field, kinetic energy, diagonal spatial stresses and energy flux. Spatial phase derivatives are orthogonal to amplitude changes. The only uncancelled material gradient product is the $xz$ entry $8\epsilon WF\cos(ky)$. The material acceleration and density are unchanged to this order. The reference wave keeps the same rate $dt/dT=A_0^2$. The other spatial pairs have $k_xk_z=0$, hence their linearized scalar source vanishes.

The metric perturbation is odd under each of the $x$ and $z$ reflections. On the background, the linearized metric operator from $P^2$ preserves these parities. For a disturbance depending only on $T,y$, the only metric component with both odd parities is the chosen one. In particular the lapse and momentum constraints receive no correction in this sector. The scalar pair equations directly give

$$
 \ddot F+\Theta\dot F+
 (1+n+k^2/b^2+a^{-2}+4c^{-2})F=\frac{4W}{ac}H. \tag{1}
$$

For Einstein gravity the geometric equation is

$$
 \ddot H+\Theta\dot H+\Omega H=\frac{16W}{ac} F,\qquad
 \Omega=k^2/b^2-(u-w)^2+S_x+S_z . \tag{2}
$$

To check the coefficient, the mixed expansion perturbation in the positive spatial metric is $`\delta K^x{}_z=c[\dot H+(u-w)H]/(2a)`$ after removing the spatial cosine. The spatial Ricci perturbation in that component is $ck^2 H/(2ab^2)$. In $\dot K+\Theta K$ use $\partial_T(u-w)+\Theta(u-w)=S_x-S_z$. Raising the source index also contributes $-cS_z H/a$. Together these yield (2). The two wave amplitudes have total kinetic coefficient $V$ on $\dot F^2$ per unit mean-square spatial factor, the metric coefficient is $V/4$ on $\dot H^2$, and the joint action contains $8VWHF/(ac)$. These normalizations give the reciprocal right sides of (1) and (2).

With $D,E$ from [Curvature (1)](Curvature.md), the additional quadratic density is $16\beta Vk^2(D\dot H+EH)^2/b^2$ in the same normalization. Set $m=64\beta k^2/b^2$. Replace (2) by

$$
 p_H=\dot H+mD(D\dot H+EH),\qquad
 \dot p_H=-\Theta p_H-\Omega H+\frac{16W}{ac}F+mE(D\dot H+EH). \tag{3}
$$

For $\beta\ge0$ the coefficient of $\dot H$ in the momentum is at least one. No claim about other perturbation sectors is made.

## 3 · A finite window

Initialize $H=\dot H=0$ and $F=1,\dot F=0$. The initial geometry and its rate are identical for the two gravity laws. Nevertheless $D(0)=S_x-S_z=-3/2$, $E(0)=0$, so

$$
 (1+144\beta k^2)\ddot H(0)=8 .
$$

With $\Delta$ denoting the corrected value minus Einstein, (1) now gives $\Delta F^{(4)}(0)=2\Delta\ddot H(0)$. All lower differences of $F$ vanish. The counter starts at unit rate. These two leading differences are unchanged if derivatives are taken in the counter coordinate.

At $y=0$, compare the stored phases corresponding to the two last pairs. Sum the component phases in each pair before subtracting. Use a nonnegative window $G(s)=1-3s^2+2s^3$ for $0\le s\le1$, ending at $t=\ell$ with a complementary gate to maintain the mean source. Differentiate the phase contrast at $\epsilon=0$. The signed response is

```math
 J(\ell)=\int_0^\ell G(t/\ell)\frac{4WF}{A_0^2}\,dt,\qquad
 \Delta J(\ell)=\frac{\Delta\ddot H(0)}{280}\ell^5+O(\ell^6).
```

Here $4W(0)=2$ and $`\int_0^1s^4 G(s)\,ds=3/140`$. Thus a measurement on the wave channel itself is sensitive to the modified kinetic term. For a measured response slope $h=\ddot H(0)\ne0$ the coupling in this normalization is $(8/h-1)/(144k^2)$ when $k$ is known.

[Interval Taylor calculations](ripple.py) for $\beta=1/144$ and Einstein give the following differences in $J$, rounded for display.

| Duration in counter units | Einstein minus corrected, $k=1$ | Einstein minus corrected, $k=2$ |
| --- | ---: | ---: |
| 1/16 | 0.0000000110 | 0.0000000187 |
| 1/8 | 0.0000002852 | 0.0000005074 |
| 1/4 | 0.0000059261 | 0.0000114979 |
| 1/2 | 0.0000832977 | 0.0001777292 |

The code evolves in $t$ on steps of $1/128$. At each step it encloses the solution by verifying the initial box plus the step interval times the vector field on the trial box lies strictly inside that box. The series recursion divides each right-side coefficient by its new power. It evaluates orders through fourteen at the starting enclosure and order fifteen over the entire step box for the Taylor remainder. Initial and propagated Hamiltonian constraints are tested for interval consistency. Every gap exceeds $10^{-8}$ and each interval radius is below $10^{-10}$. The derivative differences are small and change strongly with duration.

**Limit of this evidence.** These are differences in phase derivatives with respect to disturbance amplitude. The program does not enclose the nonlinear remainder at a nonzero disturbance. A finite-amplitude preparation must also satisfy the higher-order constraints. Extracting the derivative experimentally would require calibrated amplitudes, repetitions, composition of pointer phases, and control of other stresses. The finite duration should not be confused with a finite-shot detection guarantee.