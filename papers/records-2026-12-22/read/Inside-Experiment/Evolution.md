[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Experiment/Evolution.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One metric for the light, clocks and stations

[Guide](README.md) · [Selection argument](Selection.md) · [Interaction action](Action.md) · [Exchange](Exchange.md) · [Simulation](../../collection/Inside-Experiment/meeting.py)

## 1. Local field equations

Use $ds^2=-dt^2+a^2 dz^2+r^2(dx^2+dy^2)$ on a regular patch, with $t$ the proper time of a geodesic dust congruence. Let $H=\dot a/a$, $D=a^{-1}\partial_z$, $U=\dot r$, $V=Dr$ and $X=(U^2-V^2)/r^2$. Write $B$ for rest density, $P_\pm$ for radial null densities, $Q=P_++P_-$, $J=P_+-P_-$. For freely moving beams and matter use
$$
 \dot B=-(H+2U/r)B,\qquad
 (\partial_t\pm D)P_\pm=-2[H+(U\pm V)/r]P_\pm .
$$
These follow by conservation of the rank-one stresses. In particular the null directions $\ell_\pm=\partial_t\pm D$ have acceleration $H\ell_\pm$ and divergence $H+2(U\pm V)/r$. Keeping the pressure while dropping the momentum density, or conversely, would not describe a freely travelling pulse.

Take the response functions from [Selection](Selection.md), derivatives in $X$. Set
$$
 h=1/(2m'),\qquad f=3hm-X,\qquad
 G=-f+2(X+f)f'-2h f' B-2hh'[(B+Q)Q-J^2].
$$
Then evolve
$$
 \dot a=aH,\quad \dot H=G-H^2,\quad \dot r=U,\quad
 \dot U=-r(f+hQ),\qquad \dot V=r h J .
$$
Enforce initially and monitor
$$
 E=Dr-V,\qquad C=DU-HV-rhJ,\qquad
 L=DV-HU-r[f-h(B+Q)] .
$$
These three expressions must vanish. When evolving the density variables independently the principal speeds are $0,\pm1/a$ in $(t,z)$. The equations are diagonal in their first derivatives, with smooth coefficients for $r,a,m'>0$. Thus ordinary local hyperbolic evolution applies for smooth data. At finite regularity one needs enough derivatives to form the constraints classically. This is a local result before any vanishing radius, pressureless caustic or loss of the regular mass branch.

**Propagation.** Differentiate $(E,C,L)$ using $[\partial_t,D]=-HD$. Substitute $Dr=V+E$, $DU=HV+rhJ+C$ and $DV=HU+r(f-h(B+Q))+L$. Derivatives of the null densities cancel by transport. The right side for $\dot E$ is $C-HE$. The other two right sides are affine in these residuals since each differentiated source contains only one spatial derivative. Their constant terms vanish by (2) and (4) of [Selection](Selection.md), as checked in [the algebra](../../collection/Inside-Experiment/Meeting.lean). Thus zero constraints remain zero by uniqueness for a linear ordinary system on each material line. The [additional calculation](../../collection/Inside-Experiment/law.py) evaluates the unshortened chain rule, including tests that deliberately break the response.

## 2. Check that the linear mass case really is Einstein gravity

In the orthonormal base frame $(u,n)$, the four independent Einstein tensor components are

```math
 \begin{aligned}
 \mathsf G_{uu}&=X-2(DV-HU)/r,&
 \mathsf G_{un}&=-2(DU-HV)/r,\\
 \mathsf G_{nn}&=-X-2\dot U/r,&
 \mathsf G_{xx}^{\rm orth}=\mathsf G_{yy}^{\rm orth}
 &=(-\dot U+DV-HU)/r-\ddot a/a .
 \end{aligned}
```

For a direct derivation, the base Ricci tensor gains $-2\nabla\nabla r/r$ from the two transverse factors. Each orthonormal transverse Ricci component is $-\Box_g r/r+X$, where $\Box_g r=-\dot U+DV-HU$ uses only the two-dimensional base. The base scalar curvature is $2\ddot a/a$. Taking the trace reversal gives the displayed expressions.

Set $m=(X-\Lambda/3)/\kappa$, so $h=\kappa/2$, $f=(X-\Lambda)/2$, $G=X-\kappa B/2$. Substitution gives $\mathsf G_{\mu\nu}+\Lambda g_{\mu\nu}^{(4)}=\kappa T_{\mu\nu}$ with the stress in §1 and zero transverse pressure. In particular for an affine null crossing with energy factor $\omega$ obeying $\ell_\pm\omega=-H\omega$,
$$
 \frac{d^2r}{d\lambda^2}
 =-\omega^2 r h(X)(B+4P_{\mp}),\qquad
 \frac d{d\lambda}=\omega\ell_\pm .
$$
Here the same formula also holds for the nonlinear member by the Hessian response. A null beam does not focus a ray going in its own direction in this ansatz. The dust and opposing beam enter the cross-section the ray actually traverses.

## 3. A finite initial room

Use spatial periods $5,1,1$ for $z,x,y$, $a=r=1$, $V=0$, $B=0.0075$ initially. Define the unit-mass bump

```math
 b_w(s)=\frac{15\binom{14}{7}}{2\,4^7 w}
             (1-(s/w)^2)_+^7
```

with periodic distance to the center. Two pulses have initial $P_+=e b_{0.11}(z+0.3)$ and $P_-=e b_{0.11}(z-1.9)$, $e=0.001$. Their equal integrated momenta allow a periodic primitive of $J$. The common eigenvalue parameterization in the comparison is $m(X)=X+\alpha X^2-\Lambda/3$, with $\Lambda=0$ unless stated. For a zero-mean periodic primitive $\mathcal P$ with $\mathcal P'=J$ solve
$$
 2U+\tfrac43\alpha U^3=2U_0+\tfrac43\alpha U_0^3+\mathcal P,\quad U_0=0.05,
 \qquad H=\frac{h(U^2)(B+Q)-f(U^2)}{U}.
$$
This is exactly $C=L=0$. For the displayed $\alpha\ge0$ the cubic is increasing, and the positive mean term dominates $`\|\mathcal P\|_\infty\le2e`$, so $U>0$. The laws are compared at the same input densities and integration constant. The constraints determine the initial expansion separately for each law. Arrival-time differences alone therefore do not isolate the mixed-beam effect.

Let $Z_\pm(0,z)=z$ be transported label coordinates with $(\partial_t\pm D)Z_\pm=0$. Then $\omega_\pm=D Z_\pm$ obey the frequency transport equation and

```math
 B=B(0,z)/(ar^2),\qquad
 P_\pm=e\,b_{0.11}(Z_\pm-z_{\pm,0})\omega_\pm^2/r^2 .
```

This is how [meeting.py](../../collection/Inside-Experiment/meeting.py) evaluates the sources, evolving periodic label displacements in place of full labels. The label derivative supplies the local arrival speed. The material clock and its energy are specified in [Exchange](Exchange.md).

## 4. Existence of a successful exchange beyond the numerical example

There is also a small-load argument. Fix the compact support locations and gates. Set $\Lambda=0$ and take $U_0=\delta$, positive dust density and both signal energies proportional to $\delta^2$, with $\delta>0$. Keep $\alpha$ fixed. Then the primitive is $O(\delta^2)$, $U=\delta+O(\delta^2)$, $H=O(\delta)$ uniformly with bounded spatial derivatives tending to zero. All data approach the flat static solution. Rescale both the clock inertia and payload rest mass with the density to keep the clock rate one. On the zero-load limit chart the transport equations extend smoothly, even though the tags in that auxiliary limit have no physical energy. Continuous dependence on the regular finite strip up to time 2.64 preserves strict separation of the crossings and the clock plateau for sufficiently small **positive** loads. In the flat limit the last right-going label leaves the controlling part of station B by time 0.99. The earliest return label enters that part at 1.21. The clock plateau runs from 0.54 through 1.08 and covers all relevant right-going arrivals, which begin at 0.61. The reply leaves the first station by 2.09. The finite margin is retained under sufficiently small changes of the metric.

This establishes existence for some positive loads if the tag gain stays fixed as energy is decreased. It is not a rigorous enclosure of the specific finite run. It illustrates the need for a microscopic relation between gain and energy if the model is to imply a universal minimum communication cost.
