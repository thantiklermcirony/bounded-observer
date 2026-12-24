# The clock drift and the speed of signals

Daniel John Murray · Bounded Observer programme · R92

[Guide](../README.md) · [Two speeds and the inverse problem](../Sound/README.md) · [Lean](Ward.lean) · [Polynomial test](check.py) · [Results](results.txt)

The earlier [frame](../../R91/Frame/README.md) assigned a tick coordinate $\alpha$ and three spatial coordinates to return measurements. A claim about reality needs a rule for how one observer can carry these readings to another. Here we derive a constraint on any rule in a specified class. A clock that keeps pace with the light cone during expansion cannot have two regular longitudinal modes both travelling at light speed. A single fastest mode can still reach that speed.

## 1 · What is assumed

Work in a homogeneous expanding region $ds^2=-dt^2+a(t)^2\gamma$, using light speed one. Let $b=1/a$. The three material labels are the identity on the spatial metric $\gamma$, which can be the round three-sphere. In local orthonormal frames their gradients are $b\delta^i_j$ and their time derivatives vanish. The clock is homogeneous with $y=\dot\alpha>0$. Write $d\eta=dt/a$. Then

$$
r=\frac{d\alpha}{d\eta}=\frac yb,\qquad
s=\frac{d\log r}{d\log a},\qquad
d=\frac13\frac{d\log y}{d\log b}=\frac{1-s}3 .
$$

Here $d$ denotes a local derivative, not a clock size. Exact agreement between the order cone of this frame and the metric light cone requires $r=1$ in the given units. A constant nonunit ratio also has zero drift. We call either fixed ratio a lock.

Use a smooth local Lagrangian density $\mathcal L$ per physical volume, depending on first derivatives of the four labels, their internal spatial metric and the physical metric. Assume local Lorentz invariance, internal spatial homogeneity and rotational symmetry, exact clock shift symmetry, no other rolling field, no explicit curvature or derivative of the metric in this matter action. The local equations are for regular gradients. On this background the spatial current of the clock vanishes by isotropy. Its charge in a comoving volume is conserved. A separate source coupled only through the metric can change the expansion rate. All densities and pressures below belong only to the four-label material.

This is a conditional analysis inside a relativistic theory. The metric and quantum kinematics of earlier work have yet to be derived from boundedness. The calculation has close precedents in effective theories of [self-gravitating media](https://arxiv.org/abs/1704.00322) and [two coupled scalar modes in supersolid inflation](https://arxiv.org/abs/2103.10402). We give the argument in local derivative variables so the assumptions can be changed one at a time.

## 2 · Six measurable coefficients

At one event write $\pi$ for a clock fluctuation, $u$ for the displacement of the material label aligned with the spatial propagation axis and $v$ for a transverse displacement. Prime in this section means a derivative along that spatial axis in local physical units. The longitudinal principal quadratic Lagrangian, up to integrations by parts with coefficients frozen, is

```math
\mathcal L_2=
\frac12(K\dot\pi^2-G\pi'^2+R\dot u^2-Lu'^2)
+M\dot\pi\,u' .
```

For a transverse polarization it is $(R\dot v^2-Tv'^2)/2$. These are high-frequency principal coefficients. Curvature, Hubble friction, gravity, possible instabilities at finite wavelength, and creation and detection of actual pulses are separate issues. Assume $K,G,R,L,T>0$ in the regular two-wave calculation. The sign convention for $M$ fixes the orientation of $u$.

Before setting the three spatial gradients equal, denote them by $b_i$. At the background define

$$
J=\mathcal L_y,\quad P=\mathcal L_{b_1},\quad
K=\mathcal L_{yy},\quad U=\mathcal L_{y b_1},\quad
-L=\mathcal L_{b_1 b_1},\quad V=\mathcal L_{b_1 b_2}.
$$

For $\xi=\partial_1\alpha$ and $\nu=\partial_t\chi^1$ the other derivatives are $-G=\mathcal L_{\xi\xi}$, $R=\mathcal L_{\nu\nu}$ and $S=\mathcal L_{\xi\nu}$. Since $\pi'\dot u$ and $\dot\pi u'$ differ by a boundary term at principal order, $M=U+S$. The transverse coefficient is minus the second derivative with respect to $\partial_2\chi^1$.

## 3 · A local boost and a conserved record

Apply an infinitesimal Lorentz boost in the first direction. With the other cross gradients zero, the scalar density satisfies

$$
y\mathcal L_\xi+\xi\mathcal L_y+b_1\mathcal L_\nu+\nu\mathcal L_{b_1}=0.
$$

Differentiate once in $\xi$ or $\nu$ and then evaluate at rest. The results are

$$
J+bS=yG,\qquad P+yS=-bR.
$$

Variation of the homogeneous lapse and scale gives $\rho=yJ-\mathcal L$ and $p=\mathcal L-bP$. Hence the enthalpy density is

$$
W=\rho+p=yJ-bP=y^2G+b^2R.
$$

The shift equation is $\partial_t(a^3J)=0$. Along the expanding branch differentiate with respect to $\log b$ to obtain $3dyK+3bU=3J$. This remains valid at zero charge. Subtract the boost identity to eliminate the background charge. The result fixes the mixed wave term

$$
\boxed{ b M=y(G-dK). }
$$

This is the key identity. For instance, in a regular system with no principal mixing, $G/K=(1-s)/3$. A free quadratic clock has $G=K$ and drifts as $a^{-2}$. A locked unmixed clock has speed $1/\sqrt3$. Nothing in this derivation assigns that speed to light.

## 4 · Expansion and shear

An isotropic spatial Hessian satisfies $bV=-bL+2bT+P$. To verify the sign, denote the mixed derivative on the two opposite off-diagonal spatial entries by $H$. A small rotation of the first two axes leaves the density unchanged. Differentiating that rotation twice gives $H=-T-P/b$. The trace-free diagonal perturbation $(1,-1,0)$ is equivalent by rotation to the symmetric off-diagonal perturbation with entries one. Equating their Hessians gives $-2L-2V=-2T+2H$, as required.

Write $`D=b\,d/db`$ along the background. Differentiating the density and pressure, using the shift equation and the preceding identities, gives

```math
\begin{aligned}
D\rho &= 3W,\\
Dp&=3dy(J-bU)+2bP+b^2(L-2V)\\
&=3d^2y^2K+b^2(3L-4T).
\end{aligned}
```

If $c_a^2=Dp/D\rho$ and $\mu=b^2T$ is the static shear modulus of the material, this becomes

$$
\boxed{w:=c_a^2+\frac{4\mu}{3W}=\frac{d^2y^2K+b^2L}{W}.}
$$

Here $w$ is a measured combination, distinct from the equation-of-state ratio $p/\rho$. The notation $c_a^2$ denotes a derivative that need not be positive by itself. The elastic combination is familiar for a single [relativistic solid](https://doi.org/10.1103/PhysRevD.101.086005). In the coupled case it lies **between** the squared speeds, as proved in [the next paper](../Sound/README.md).

Clock shift breaking adds a source to the charge equation. Extra rolling fields add chain-rule terms. Either can invalidate the identity. An expanding partition of a global system can also exchange charge across its boundary. This calculation uses a homogeneous conserved current with no such flux. [Rigidity](../Rigidity/README.md) separately considers fully coincident wave cones without an FLRW ansatz.

The algebra from the boost and shift inputs through the pressure formula is [checked in Lean](Ward.lean). The variational reduction is a written derivation. [The script](check.py) takes centered finite differences exact for quartic polynomials of all spacetime gradients. It checks 36 cases including mixed derivatives and transverse rotations, without using the pressure formula to construct the coefficients.
