# When a gravitational observation changes the world it records

**Daniel John Murray · The Bounded Observer · R236 · Exact classical model**

[Guide](README.md) · [Covariant and numerical checks](exchange.py) · [Results](exchange.txt)

A transverse oscillation of geometry and a material wave can leave the same expanding volume and elapsed proper time. A material sensor can distinguish them. Here the sensor itself gravitates and its coupling changes the wave. We solve for the resulting change in geometry.

For a fixed design of the detector, the recorded signal and the change in volume obey a quantitative relation. Changing the design to exploit an increasingly precise internal preparation can evade that relation. Requiring the signal to work across a fixed interval of preparations restores a lower bound on the change in volume. This distinguishes a limit on observer control from a limit on mean energy.

## 1 · Geometry and material

Use signature $+---$, $8\pi G=c=1$ and fixed reference units. Take $1\le t\le2$ and a three-torus with coordinates $(z,\xi^1,\xi^2)$ of periods $2\pi,1,1$. The area of the transverse torus is $t$. Set

```math
 ds^2=e^{2\sigma(t)}(dt^2-dz^2)-t\,d\xi^T M\,d\xi,\quad
 M=\cosh(\sqrt2 x)I_2+\sinh(\sqrt2 x)Q(Nz),\quad
 Q(a)=\begin{pmatrix}\cos a&\sin a\\\sin a&-\cos a\end{pmatrix}.
```

Here $x=x(t)$, $N\ge8$ is an integer and $\det M=1$. This is the circular loop ansatz for Gowdy symmetry. In vacuum its locally homogeneous Bianchi VII$`_0`$ form and the nonlinear shape equation appear in [Rendall, equations 33–38](https://arxiv.org/pdf/1011.2317#page=8), with radial variable $\sqrt2 x$. The spatially turning axes are genuine gravitational shape degrees of freedom. In particular the trace-free transverse rate has eigenvalues $\pm e^{-\sigma}x'/\sqrt2$ in a comoving orthonormal frame. The results concern a symmetry reduction.

Add independent material with a positive hyperbolic target metric

```math
 dy^2+S(y)^2\,d\theta^2,\qquad S(y)=\sinh(\sqrt2 y)/\sqrt2,
 \qquad \mathcal L_m=\tfrac12[(\nabla y)^2+S(y)^2(\nabla\theta)^2].
```

Take $y=y(t)$, $\theta=Nz$. Signed radii are shorthand for a smooth map in target normal coordinates $(y\cos Nz,y\sin Nz)$. The square $y^2$ is smooth at the origin. The target geometry is **chosen** to give the same radial dynamics as the transverse shape when the coupling vanishes. It is an additional matter assumption. This is hyperbolicity in a space of fields.

Use a comoving medium with an active rotor and a reference rotor. Let $J$ be defined by contracting it into spacetime volume to give the exterior product of three material label differentials. Set $n=\sqrt{J^aJ_a}$ and $U=J/n$. For material labels $z,\xi^1,\xi^2$, with future orientation,

```math
 J^t=e^{-2\sigma}/t,\qquad n=e^{-\sigma}/t,\qquad
 U=e^{-\sigma}\partial_t,\qquad n\,d\tau=dt/t .
```

The action density per proper volume is

```math
 \begin{aligned}
 \mathcal L_c &= J^a(I\partial_a\chi+I_r\partial_a\chi_r)-n^2 e,\\
 e &= e_0+\tfrac12\kappa(I)y^2,\qquad
 e_0=\tfrac14+\tfrac12(I^2+I_r^2),\quad \kappa(I)\ge0 .
 \end{aligned}
```

The material couples to an actual field amplitude. There is no coupling to a prescribed coordinate curvature or an unstated strain reference. This change from a strain readout gives isotropic pressure even away from the chosen preparation. The rotor energy law is phenomenological.

Varying the angles transports their actions unchanged along $U$. Varying the actions gives $U(\chi)=n(I+\kappa'(I)y^2/2)$ and $U(\chi_r)=n I_r$. Use equal spatially constant actions $I=I_r=1/2$ unless stated, hence $e_0=1/2$. Start the angles at zero. The reference phase is $\chi_r=\log(t)/2$. A common reference phase therefore defines the final gate without comparing coordinates across worlds. Write $\kappa$ for the value of the function at the chosen action.

The material label equations also hold. At constant actions the first term of the action contributes a boundary variation because a label variation changes the current three-form by an exact form. The remaining variation pairs this exact change with $`2en U^\flat=2e(t)\,dt/t`$, a closed one-form. The homogeneity of $y^2$ is essential here. Metric variation yields a perfect fluid,

$$
 T^c_{ab}=n^2 e(2U_aU_b-g_{ab}),\qquad \rho_c=P_c=n^2 e>0 .
$$

The signal energy is included in $e$. The total carrier charge is $2\pi$. The metric-independent first term supplies canonical variables. For the material-current method compare [Brown (1993)](https://arxiv.org/abs/gr-qc/9304026).

## 2 · Full field equations

For any amplitude $w$ put

$$
 H_\lambda(w)=\frac t2\big(w'^2+N^2 S(w)^2\big)+\frac{\lambda w^2}{2t}.
$$

The reduced system is

```math
 \begin{aligned}
 w''+\frac{w'}t+N^2 S(w)S'(w)+\lambda w/t^2 &=0
 &&(w,\lambda)=(x,0),(y,\kappa),\\
 \sigma' &= (e_0-1/4)/t+H_0(x)+H_\kappa(y).
 \end{aligned} \tag{1}
```

The shape potential is $t N^2\sinh^2(\sqrt2 x)/4$ and the bare matter potential has the same form. The radial momenta per coordinate volume in this normalization are $t x',t y'$.

Here is a covariant check. With $H=tM$ and $U_a^{M}=M^{-1}\partial_a M$ for $a=t,z$, the transverse Ricci block is

```math
 R_{AB}=\tfrac12 e^{-2\sigma}
 \left[H\left(\partial_t U_t^{M}+t^{-1}U_t^{M}-\partial_z U_z^{M}\right)\right]_{AB}.
```

This follows by substituting $\Gamma^a_{AB}=\frac12 g^{ab}\partial_b H_{AB}$ and $`\Gamma^A_{bB}=\frac12(H^{-1}\partial_b H)^A{}_B`$. The mixed base-transverse components vanish. Since $U_t^{M}=\sqrt2 x' Q$ and $\partial_z U_z^{M}=-N^2\sinh(\sqrt2 x)\cosh(\sqrt2 x)Q$, the shape equation sets $R_{AB}=0$. The remaining components are

```math
 \begin{aligned}
 R_{tt}&=-\sigma''+\sigma'/t+1/(2t^2)-x'^2,\\
 R_{zz}&=\sigma''+\sigma'/t-N^2 S(x)^2,\qquad R_{tz}=0 .
 \end{aligned}
```

The angular equation $\nabla_a(S(y)^2\nabla^a\theta)=0$ holds identically. The material radial variation gives (1) with the additional force $+\kappa y/t^2$. Differentiating the last line of (1) gives

$$
 \sigma''=-(e-1/4)/t^2+
 \tfrac12\big[N^2(S(x)^2+S(y)^2)-x'^2-y'^2\big].
$$

Substitution gives the complete trace-reversed equation

```math
 R_{ab}=2n^2 e\,U_aU_b+\partial_a y\,\partial_b y+
 S(y)^2\partial_a\theta\,\partial_b\theta .
```

In particular $R_{tt}=2e/t^2+y'^2$ and $R_{zz}=N^2S(y)^2$. No other stress is needed. The fluid is geodesic and homogeneous. Since $\nabla_a(n U^a)=0$,

```math
 \nabla^a T^c_{ab}=n^2\kappa y\,\partial_b y,\qquad
 \nabla^a T^m_{ab}=-n^2\kappa y\,\partial_b y .
```

Thus the energy transfers cancel in the total conservation law, including for nonzero detector reaction.


### Relation to the reduced Hamiltonian

The estimates in sections 3–6 fix unit area momentum magnitude. To include its conjugate degree of freedom, follow [the lapse reduction](Reduction.md) with transverse area $T(\lambda)$ and lapse $e^\sigma \ell$. Keep the area clock unfixed during variation. Relative to the round transverse block, the trace-free extrinsic curvature contributes $\dot x^2/(e^{2\sigma}\ell^2)$ to the squared norm of the extrinsic curvature. The scalar curvature of an instantaneous spatial slice is $-e^{-2\sigma}\mathrm{tr}[(M^{-1}\partial_z M)^2]/4=-e^{-2\sigma}N^2S(x)^2$ because the transverse determinant is spatially constant. Both modes therefore contribute the same terms. Up to the gravitational boundary term and the two rotor canonical one-forms, the Lagrangian per coordinate volume is

$$
 L=-\frac{\dot T\dot\sigma+\dot T^2/(4T)}{\ell}
   +\sum_{q=x,y}\left(\frac{T\dot q^2}{2\ell}
                 -\frac{\ell TN^2}2 S(q)^2\right)-\frac{\ell e}T .
$$

The momentum constraint vanishes since the mixed shape trace and target inner product of the time and space derivatives vanish. Write $b=-\pi_\sigma=\dot T/\ell>0$. The constraint from varying $\ell$ gives, in time $t=T$,

$$
 -\pi_T=\frac b{4t}+\frac1b\left[
 \frac e t+\sum_{q=x,y}\left(\frac{\pi_q^2}{2t}+\frac{tN^2}2S(q)^2\right)\right].
$$

Here $\pi_q=b t q'$, the lapse is $e^\sigma/b$, and $b$ is constant. The equations also follow directly in each fixed $b$ geometry by writing $Z=bz$ and replacing $\sigma,N,e$ in the field equations by $\sigma-\log b,N/b,e/b^2$. The last replacement accounts for the material label $z=Z/b$. This is a local change in the equations. The period of $Z$ changes as well.

The [quantum comparison](Record.md) uses two different action sectors with a different constant coefficient for the bare rotor energy. It has the same $e_0=1/2$ and the two sector values $0,\kappa$ for the coefficient of $y^2/2$. The classical equations here apply sector by sector. The phase difference stored by the two classical rotors below is a different observable from the relative quantum phase between those sectors.

## 3 · What can differ at the same initial volume and expansion?

Take $\sigma(1)=x(1)=y(1)=0$, $A^2=1/2$ and

$$
 x'(1)=A\sqrt{1-r},\qquad y'(1)=A\sqrt r,\qquad 0\le r\le1.
$$

All have the same initial spatial metric, fluid state, longitudinal expansion and volume expansion. Their initial transverse rates differ. The initial material energy density is $1/2+r/4$, uniform across the torus. It includes both rotors. The comparison trades initial transverse gravitational motion for material motion. This statement uses the constraint, with no local stress tensor assigned to the gravitational field.

At $\kappa=0$ the histories $r=0$ and $r=1$ have exactly the same $\sigma(t)$ by uniqueness and interchange of the two amplitudes. Their comoving proper times and longitudinal optics agree. Intermediate shares need not agree exactly because the two radial potentials are nonlinear. At $\kappa>0$ the matter wave changes and $\sigma$ must be recomputed.

The solutions remain regular throughout the experiment. For either mode,

$$
 E_\lambda=2H_\lambda/t,\qquad
 E_\lambda'=-2w'^2/t-2\lambda w^2/t^3,\qquad
 (t^2E_\lambda)'=2tN^2S(w)^2 .
$$

Writing $a_w=w'(1)$, this gives

$$
 a_w^2/t^2\le E_\lambda\le a_w^2,\quad
 |w|\le |a_w|/N,\quad |ww'|\le a_w^2/(2N).
$$

These bounds and smoothness of the equations give existence through $t=2$. Also $0\le\sigma\le(\log 2)/4+3/8<\log 2$ at the nominal actions.

## 4 · The record and the reaction

First use $\kappa(I)=B^2 I^2$ with $B$ fixed within a run. At $I=1/2$ define the record

```math
 D(T)=2(\chi-\chi_r)=4\kappa\int_1^T y^2\,dt/t .
```

For other designs in section 6, $D$ always means the expression on the right, and the measured phase may differ. A direct finite bound for $3/2\le T\le2$ is

$$
 \frac{2\kappa a_y^2}{3(3N^2+2\kappa)}
 \ \le\ D(T)\ \le\ \frac{6\kappa a_y^2}{N^2+\kappa}. \tag{2}
$$

For the upper estimate use $y^2\le a_y^2 t^2/(N^2+\kappa)$ and integrate. For the lower estimate, $`\int_1^T E_\kappa\,dt/t\ge5a_y^2/18`$ and

$$
 \frac{E_\kappa}{t}
 = (yy'/t)' + 2yy'/t^2
 +N^2\big(S(y)^2+yS(y)S'(y)\big)/t+2\kappa y^2/t^3 .
$$

The first two terms together cost at most $3a_y^2/(4N)$ after integration. On the amplitude range, $|\sqrt2 y|\le1/8$, hence $S'\le9/8$ and $|S(y)|\le9|y|/8$. The parenthesis is at most $3y^2$. Since $5/18-3/32>1/6$, (2) follows. The largest possible $D$ from this bound is 3. The stored phases need no winding count at the nominal actions.

### A relation to volume, without neglecting the detector

Compare the history at any $r$ to the purely geometric excitation $r=0$, using $\Delta$ for the former minus the latter. Volume is $`\mathcal V(t)=2\pi\,t e^{\sigma(t)}`$, so at fixed reference phase $\Delta\sigma$ is a log volume ratio. For every $\kappa\ge0$,

```math
 \boxed{\displaystyle
 \left|\frac{\Delta\sigma(T)}T+\int_1^T\frac{D(s)}{4s^2}\,ds\right|
 \le\frac7{32 N^2}.} \tag{3}
```

To prove this put $F(w)=wS(w)S'(w)-S(w)^2$ and $`R(T)=N^2\int_1^T t\,[F(x)+F(y)]\,dt`$. Since $S''=2S$, integrating $(wS'-S)'=2wS$ on the above range gives $0\le F(w)\le w^4$ by symmetry. Thus $0\le R(T)\le3/(8N^2)$ in either history. From (1),

$$
 \big(t H_\lambda+t ww'/2\big)'=H_\lambda-tN^2 F(w)/2-\lambda w^2/t .
$$

Sum over the two amplitudes and subtract the reference. The initial total $H$ is the same. Integration and division give, with $P=x^2+y^2$,

$$
 \left(\frac{\Delta\sigma}{t}\right)'=
 -\frac{\Delta P'}{4t}-\frac{\Delta R}{2t^2}-\frac{D}{4t^2}.
$$

Each history has $0\le P\le1/(2N^2)$. Integrating its difference term by parts costs at most $1/(8N^2)$, and the integrated $\Delta R$ term at most $3/(32N^2)$. This proves (3). The sign of the leading term says which world has the smaller volume.

Because $D$ is nondecreasing, with $\tau(T)=\int_1^T e^\sigma dt$,

```math
 \begin{aligned}
 -\Delta\sigma(2)&\ge D(3/2)/12-7/(16N^2),\\
 -\Delta\tau(2)&\ge D(3/2)/48-21/(32N^2).
 \end{aligned} \tag{4}
```

For the second bound use the mean value theorem with $1\le e^\sigma\le2$. The positive contribution to $-\Delta\sigma(t)$ is at least $(t/(3/2)-1)D(3/2)/4$ for $t\ge3/2$ and at least zero before that. The error costs at most $`2\int_1^2 7t/(32N^2)\,dt`$. The same calculation gives $|\Delta\tau(2)|\le D(2)/4+21/(32N^2)$.

**Example.** Set $r=1,\ \kappa=N^2$. Then $D(3/2)\ge1/15$. The log volume drop at $t=2$ exceeds $1/300$ for $N\ge16$, and the proper-time drop exceeds $1/1500$ for $N\ge32$. These are conservative analytical margins. At $N=64$ the [simulation](exchange.txt) gives drops about 0.03395 and 0.01760. A phase readout with absolute error below $1/30$ in $D$ separates this case from $r=0$ at any gate in the stated window. Reading volume or proper time additionally would require corresponding apparatus. The comoving number density already changes inversely with volume.

## 5 · A calculable limit, including strong sensitivity

Write $\mu=\kappa/N^2$ and $P_\mu(t)=\sqrt{(1+\mu/t^2)/(1+\mu)}$. Uniformly on $1\le t\le2$,

```math
 \begin{aligned}
 H_\kappa(y)&=\tfrac12a_y^2 P_\mu(t)+O(N^{-1}),\\
 \Delta\sigma(T)&=\tfrac12a_y^2\int_1^T(P_\mu(t)-1)\,dt+O(N^{-1}),\\
 D(T)&=2a_y^2\sqrt{\mu/(1+\mu)}
 \left[\mathrm{arsinh}\,\sqrt\mu-\mathrm{arsinh}(\sqrt\mu/T)\right]+O(N^{-1}).
 \end{aligned} \tag{5}
```

In particular the phase limit at $r=1,\mu=1,T=2$ is about 0.28296. These are asymptotic formulas for exact solutions. No linearization of (1) was imposed.

For the proof set $b=\kappa/(N^2t^2+\kappa)$ and $\Omega^2=N^2+\kappa/t^2$. The equation for $w=y$ gives

$$
 2\Omega^2 w^2=2H_\kappa/t-(ww')'-ww'/t
 -N^2\big(S^2+wSS'-2w^2\big).
$$

The last term is $O(N^{-2})$ by Taylor expansion and the amplitude bound. Substitution into the derivative of $H_\kappa$ gives

$$
 H_\kappa'+bH_\kappa/t=-(1-b)(ww')'/2+O(N^{-1}).
$$

Multiplying by $1/P_\mu$ and integrating by parts on the derivative costs $O(N^{-1})$, since $|ww'|\le a_y^2/(2N)$ and $1/P_\mu$, $b$ and their first derivatives stay bounded independently of $\mu\ge0$. This proves the first estimate. Apply it also at $\mu=0$ to the geometric component and the reference to obtain the second. The integrated identity for $tH_\kappa+t yy'/2$ in section 4 gives $`D(T)=-2a_y^2\int_1^T t P_\mu'(t)\,dt+O(N^{-1})`$, yielding the last expression.

## 6 · Can the observer avoid that cost?

For general smooth nonnegative $\kappa(I)$ and equal actions $I=I_r$, the phase record actually stored is

```math
 Z(T)=2(\chi-\chi_r)=\kappa'(I)\int_1^T y^2\,dt/t .
```

Only the **value** of $\kappa$ enters the material field equation and stress at fixed actions. Its **derivative** sets the response. This distinction permits a counterexample to a universal disturbance bound based on mean energy alone.

**Increasingly precise design.** At $r=1$ set

$$
 \kappa_N(I)=N^3\left(I-\tfrac12+1/N\right)^2 .
$$

At the nominal $I=1/2$ its value is $N$, its derivative is $2N^2$, and $D=2Z/N$. Equations (2) and (3) give $Z(3/2)>1/24$, $Z(2)\le3/2$, while the change in log volume tends to zero uniformly. The proper-time difference also vanishes. Positivity and the dominant energy condition of the fluid hold throughout. The carrier actions and initial energy budget stay fixed. The design changes with $N$, and an action shift of $-1/N$ erases the response entirely.

**A fixed uncertainty in preparation.** Suppose instead one detector at each $N$ must achieve $|Z(2)|\ge d>0$ for every pair of matched actions $I=I_r$ in $[1/2-w/2,1/2+w/2]$ with $`0<w<1`$, still at $r=1$. This is only a signal requirement. It grants the common final surface $t=2$ and does not charge for calibration. The upper estimate for $\int y^2/t$ in section 4 gives

$$
 \left|\frac{d}{dI}\log(N^2+\kappa(I))\right|
 \ge\frac{2d}{3a_y^2}.
$$

The derivative has one sign throughout this interval. Integrate from the end with smaller $\kappa$ to its centre. Positivity and (2) then require, at the nominal action,

$$
 \frac{\kappa}{N^2+\kappa}\ge 1-e^{-dw/(3a_y^2)},\qquad
 D(3/2)\ge\frac{2a_y^2}9\left(1-e^{-dw/(3a_y^2)}\right).
$$

By (4) both volume and proper-time changes now have strictly positive lower limits. Thus the vanishing disturbance of the preceding example depends on lost robustness in action preparation. The argument compares different histories at the same detector settings. It does not assert that all observers have a nonzero preparation width or that quantum uncertainty has already been derived.

## 7 · What is established

The [calculation](exchange.py) builds non-diagonal metric derivatives, Christoffel symbols and all Ricci components independently on rational test data. The exact tests exercise arbitrary instantaneous carrier coefficients and an algebraic subset of the local field equations. The numerical checks integrate (1) on two meshes for the endpoint examples and test the finite bounds also at intermediate shares. The continuum estimates above are analytical.

This construction includes the gravitational effects of an ideal classical memory and its reaction on a matter wave, including the energy transfer between them. It assumes a prepared symmetry, a matched hyperbolic matter target, a specified direct coupling and coherent comoving actions. It does not supply an apparatus to prepare that state, export the reading or enforce a sharp control tolerance. It does not establish stability under general perturbations, a self-consistent quantum geometry, or the matter inventory of nature.

