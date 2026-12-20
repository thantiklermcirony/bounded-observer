# From a moving body to an exterior clock in a mixed theory

[Guide](Where-the-Reference-Goes.pdf) · [Equilibrium and constraints](TensorBody.md) · [Radial energy](RadialEnergy.md) · [Pulse profile](TwoShell.md) · [Filtered detector](Reference.md) · [Radio link](LightTest.md) · [Numbers](MixedSignal.py) · [Output](MixedSignal.txt)

One can predict three different measurements from a single parameter in a restricted class of gravity theories. What fraction $\sigma$ of the Newton force between weak test masses comes from a massless scalar? The rest comes from the Einstein metric. How does that fraction enter the reading of two exterior clocks when all the motion of a spherical source is internal?

**[P] A conditional relation.** Keep Newton's constant fixed. Use the equilibrium and linear radial dynamics of [TensorBody](TensorBody.md) and [RadialEnergy](RadialEnergy.md), and the calibrated two-shell protocol below. Prepare a signed **material** displacement, with zero initial perturbation of the scalar and its velocity. Denote the difference of the two integrated fractional rate changes by $Y$, and let $\beta_N=\sqrt{4\pi G}$. The sign-corrected clock result is

```math
 \boxed{\frac{zY}{\beta_N}=\sigma M,\qquad
            0.8740<M<0.8742.} \tag{1}
```

This is an interval for a model coefficient. At zero scalar fraction the exterior result vanishes. At small positive fraction the error scales with the fraction too. We never prescribe a sign-carrying wave at the start.

In the common weak-source limit the [perpendicular vacuum correlation and the radio-delay coefficient](LightTest.md) are $\rho_\perp=-1/2+5\sigma/4$ and $\gamma=1-2\sigma$. Thus (1) has two independent calibrations in this model. Section 5 explains why the pressure of an actual astronomical source qualifies the second.

## 1. Use the same normalization for every force split

Take $R=0.1$, $\lambda_N=\beta_N\sqrt{\rho_c}=10^{-15}$, $k=\lambda_N^2 R^2=10^{-32}$, and write $b=\sqrt\sigma$, $\lambda_s=b\lambda_N$. Use the family $j=0$ of TensorBody, including its material calibration in each background. The radius, coordinate period, density scale and normalized initial motion are held fixed. The label count, spring and bag calibrations that realize those values need not be identical in different theories. This is a comparison of a specified family of preparations.

Write $U=(f,x,y)$ for the canonical scalar fluctuation, the normalized material displacement and the clock displacement. Use $D=\nabla\cdot x$ and

```math
 J(U)^2=\|\nabla f\|^2+\|D\|^2+\|y\|^2 .
```

Let $m$ denote the kinetic form and $a$ the stiffness. All unweighted norms use reference volume. The energy estimates give $`J(U)\le 2|U|_a`$, with $`|U|_a^2=a(U,U)`$, and the scalar gradient squared has coefficient at least 0.99 in the lower bound. The kinetic weights differ from unity by at most $3k$. The flat comparison stiffness $`a_*`$ is

```math
 \|\nabla f\|^2+\int_{B_R}\left[D^2/2-2\kappa yD+m_c^2y^2
       +6\lambda_s (D/6-\kappa y)f\right]
       +2\lambda_s\int_{\partial B_R} f x_n .
```

Here $m_c^2$ denotes the clock coefficient. By polarization of the estimates in RadialEnergy,

```math
 |(a-a_*)(U,V)|\le 6k J(U)J(V),\qquad
 |(a-a_*)((0,x,y),(v,0,0))|\le6kb J(0,x,y)\|\nabla v\|.
```

The last bound retains one power of the scalar coupling in every mixed entry. Using only the first bound would give a poor estimate near $\sigma=0$.

## 2. Start the clocks with the field unperturbed

Use $`P,X,D_*,Y_*`$ from section 1 of [TwoShell](TwoShell.md), writing $`Y_*`$ for the oscillator profile there. Retain exactly the same $\kappa,m_c^2,\Omega=2\pi$. Define a comparison motion

```math
 U_0=(b g,\ zX\cos(\Omega t)/\lambda_N,\ zY_*\cos(\Omega t)/\lambda_N),
 \qquad
 (\partial_t^2-\Delta)g=z(D_*+3P)\cos(\Omega t).
```

Both initial data of $g$ are zero. Use $U_0(0),\dot U_0(0)$ as data for the full constrained radial dynamics. The initial **metric constraints** are still imposed. There is no extra central mass. When $\sigma=0$ the scalar remains identically zero.

The material comparison solves the flat acoustic and spring equations with zero field force. Its pressure vanishes at the boundary. The force in the equation for $b g$ is precisely $-3\lambda_s(D_0/6-\kappa y_0)$, with $D_0=\nabla\cdot x_0$. These facts follow by direct substitution. For $T=5/4$ and $0\le t\le T$, the support and profile bounds of TwoShell give

```math
 \|\nabla g\|<10^9,\qquad
 \|\nabla\dot g\|,\ \|\ddot g\|<10^{10}.
```

For the first inequality use $`T\|D_*+3P\|`$. The differentiated wave has initial velocity $`z(D_*+3P)`$ and driving norm at most $`\Omega\|D_*+3P\|`$. Thus use $`(1+T\Omega)\|D_*+3P\|`$ for the other two. The field and its accelerations vanish outside radius $T+1/20=1.30$. Direct bounds are

```math
 J(U_0),\ J(\dot U_0)<2\cdot10^{25},\qquad
 \|\ddot x_0\|<10^{23},\qquad
 J(0,x_0,y_0)<2\cdot10^{24}.
```

## 3. Separate the total error from the scalar error

Test the residual $m(\ddot U_0,V)+a(U_0,V)$ on $V=(v,\xi,u)$ of unit stiffness norm. The mass residual is an ordinary force with kinetic dual norm below $10^{-8}$, using the acceleration estimates, $m_y=1$ and $m\ge1$. The form remainder has stiffness dual norm at most $`6k(2\cdot10^{25})\,2`$, including its first time derivative. The only unaccounted comparison terms are

```math
 3\lambda_s b\int_{B_R} g(\nabla\cdot\xi/6-\kappa u)
       +\lambda_s b\int_{\partial B_R}g\,\xi_n .
```

There is no boundary term from $x_0$ since it vanishes there. Use $`\|\nabla\cdot\xi\|\le2`$, $`\|u\|\le1`$, $`\|\xi_n\|_{\partial}\le2`$, and bound the ball and surface norms of $g$ by $`\|\nabla g\|`$ since $R<1$. With $|\kappa|\le1/2$ these terms and their derivatives are below $5\lambda_N 10^{10}$. Thus the total **form** forcing and its derivative cost less than $6\cdot10^{-5}$ each.

Denote the error by $E=U-U_0$. For the positive operator in the kinetic inner product use the ordinary sine propagator for the mass residual and integrate the form forcing once by parts as in TwoShell. Zero error data give

```math
 |E(t)|_a\le T\,10^{-8}+(2+T)6\cdot10^{-5}<0.0002,
 \qquad J(E)<0.0004 .
```

The field component of this estimate alone would leave an absolute error after division by a very small $b$. We now use the fact that it takes a coupling to excite the field.

For $b>0$ write $f=b(g+e)$ in the full solution. Restrict the true kinetic and stiffness forms to the scalar block. The unknown $e$ has zero data. In its equation the material contribution to $`a_*`$ from $(x_0,y_0)$ cancels the driving force of $g$. Against $`\|\nabla v\|\le1`$ the remaining forcing after division by $b$ has the following bounds.

* The scalar mass correction costs at most $`6k\,10^{10}`$, since $\ddot g$ is supported within 1.30 and $`\|v\|`$ there is at most 2 by radial integration.
* The scalar stiffness correction on $g$ costs at most $`6k\,10^9`$.
* The material coupling from $`a_*`$ acting on the material error costs at most $5\lambda_N J(E)$, using the same trace and ball inequalities.
* The mixed remainder on the complete motion costs at most $6k(2\cdot10^{24}+0.0004)$. This is where the factor $b$ in the mixed estimate is necessary.

The sum is below $2\cdot10^{-7}$, also in the scalar stiffness dual norm after division by $\sqrt{0.99}$. Only the **integral** $`e_I=\int_0^T e(t)\,dt`$ is needed. For the scalar operator $A_f$ in its kinetic inner product the time integral of the sine propagator is $A_f^{-1}(1-\cos((T-t)\sqrt{A_f}))$. In scalar energy norm this has norm at most two from the dual space. Apply it first on finite spectral intervals bounded away from zero and then take the form limit. The result is

```math
 \|\nabla e_I\|\le 2T(2\cdot10^{-7})/\sqrt{0.99}<10^{-6}. \tag{2}
```

This step needs no time derivative of the material error. It bounds the reading directly, uniformly as $b$ decreases.

## 4. The initial field can be removed exactly in the comparison

The difference between $g$ and the comparison wave of TwoShell is the homogeneous solution $z\cos(t\sqrt{-\Delta})P/\Omega^2$. The integral of that solution up to $T$ is the free wave with zero displacement and velocity $zP/\Omega^2$ at time zero, evaluated at $T$. By the three-dimensional spherical means formula its value at a detector involves only initial values on the sphere of radius $T$ about that detector. This sphere misses the support of $P$ on **both** shells because $|r-T|>1/20$. Thus removing the initial scalar profile leaves the measured average unchanged in this comparison.

For the two normalized uniform volume densities on $[0.96,1.04]$ and $[1.64,1.72]$, write $F=f_1-f_2$. Only the first shell receives the wave before $T$. With $l=0.96,h=1.04$ the [retarded integral](TwoShell.md) gives

```math
 M_0=z\int_0^T\!\langle F,g\rangle\,dt
 =\frac{3\sqrt\pi\,\mathrm{sinc}^6(\Omega/120)}{2(h^3-l^3)}
        \int_l^h r\cos(\Omega(r-1))\,dr
 =0.874059289\ldots .
```

Symmetry replaces the last integral by $2\sin(0.04\Omega)/\Omega$. Rational bounds on the two sinc factors give $`0.87405<M_0<0.87407`$. Pairing $F$ with (2) costs less than $10^{-6}$ since $\langle F,(-\Delta)^{-1}F\rangle<0.0389$.

Finally we must include the metric of the **same** perturbed solution. Let $\mathcal L$ take a radial scalar $v$ to the shell difference of the fractional clock perturbation divided by $\beta=b\beta_N$. This includes both the direct field and the induced lapse of TensorBody, with either fixed Einstein coordinate radii or fixed physical areal radii. By (10)–(11) there,

```math
 |\mathcal L(v)-\langle F,v\rangle|
 \le\frac{2(1.45) kR}{0.96\sqrt{4\pi\cdot0.96}}\|\nabla v\|.
```

The lapse map is linear and static, so it acts on the integrated field. Apply it to $`\int_0^T g\,dt+e_I`$ with gradient norm below $2\cdot10^9$. The correction is below $10^{-22}$. The measured value is

```math
 Y=\beta_N b^2\mathcal L\left(\int_0^Tg\,dt+e_I\right).
```

This proves (1) including the zero endpoint by the uncoupled equations. The first factor $b$ comes from creating the field and the second from reading it.

## 5. What could rule this family out?

Assume the same positive, unscreened, linear massless response at all three experiments, with the normalization, vacuum and stress calibrations of [LightTest](LightTest.md). For weak test sources (1) becomes
$$
 \frac{zY}{\beta_N M}=\frac{1-\gamma}{2}
        =\frac45(\rho_\perp+1/2).
$$
The left-hand side is determined only to the interval for $M$ in (1). Incompatible intervals after accounting for material calibration, source strength, receiver physics, sampling and systematic uncertainties would reject the common family. Compatibility would not select its microscopic origin. In particular pure Einstein gravity gives the endpoint $Y=0$, $\gamma=1$, $\rho_\perp=-1/2$ under these hypotheses.

[Bertotti, Iess and Tortora](https://www.nature.com/articles/nature01997) reported $`\gamma-1=(2.1\pm2.3)\,10^{-5}`$ from Cassini. Taking twice the quoted uncertainty and intersecting with the positive weak-source model as in LightTest gives $0\le\sigma\le1/80000$ **if** the same linear fraction applies. Then $0\le zY/\beta_N<1.093\cdot10^{-5}$. The 256-trial screen for the strong scalar example in [Reference](Reference.md) has no such guarantee here.

There is an explicit qualification. If an extended source has a normalized scalar to tensor charge ratio $q=C_\infty/A_\infty>0$, its asymptotic curvature coefficient instead fixes
$$
 p=(1-\gamma_{\rm body})/2=\frac{\sigma q}{1-\sigma+\sigma q},
 \qquad \sigma=\frac{p}{p+(1-p)q}.
$$
For a charge ratio known only in $[q_-,q_+]$ one must use $q_+$ for the lower end of the inferred fraction and $q_-$ for the upper end. [TensorBody](TensorBody.md) calculates this correction for the prepared sphere. It does not supply the Sun's ratio or fit real tracking data. Without a positive lower bound on $q$, a small upper limit on $p$ alone cannot give the same upper limit on $\sigma$.

## 6. A conditional bound on the noise

There is a further calculation if one **adds** a reciprocal linear test port to the reduced radial theory. Assume a degenerate register couples with strength $0.7b$ to $\mathcal L(f)$ for the reference interval, in the displaced ground representation of the positive form. The lapse term is an ordinary volume smearing here. In (10) of TensorBody interchange the radial integrals. The single-shell weight is bounded on its annulus, and the tail from the integral is bounded by a constant times $kR/r^4$ per unit volume outside it. Thus the entire functional is represented in the kinetic Hilbert space as well as its energy dual. The dual norm is at most
$$
 \frac{\sqrt{0.0389}+2(1.45)kR/(0.96\sqrt{4\pi\cdot0.96})}{\sqrt{0.99}}<0.2.
$$
The temporal bound of Reference gives integrated variance $V<0.05$. The nominal sine score from the prepared displacement is then
$$
 S=e^{-0.98\sigma V}\sin(1.4\sigma M).
$$
At the upper edge $\sigma=1/80000$ this puts the expectation between $1.529\cdot10^{-5}$ and $1.531\cdot10^{-5}$. At zero fraction it is zero. These are probabilities expressed as mean signed outcomes of an assumed experiment. The classical relation (1) does not require this quantization.

**What remains open.** The whole calculation is radial and linearized about a manufactured equilibrium in a specified scalar-tensor theory. Normalizations, the equation of state, clock profiles, field equations and reference time are inputs. Neither a real material with this loading nor small nonlinear errors are established. Coupling an external port after solving the gravitational constraints is weaker than varying an action for the port, its supports and the source together. The physical reference and recoil estimates of Reference must not be transferred to this mixed theory without that analysis. [MixedSignal.py](MixedSignal.py) checks margins and the shell integral. No measurements of these two shell rates or of the vacuum correlation are reported.
