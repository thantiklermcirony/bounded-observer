# A local pressure test and a clock-triggered comparison

**R66 · Local Einstein constraints and a classical alternative**  
[R65 model](../../R65/Coupled/README.md) · [Numerical tests](check.py) · [Output](results.txt) · [Lean identities](Constraint.lean) · [Compiler output](Lean-log.txt)

An angle that already winds around space can deliver momentum directly to the geometry. Replacing its waves by an average energy misses this effect. Here we solve the constraints exactly on a class of nonuniform launch slices, then follow one fully constrained linear polarization. The elastic medium cannot indefinitely cancel its gravitational signal.

**A second route uses the result rather than trying to suppress it.** Push an angle and the material carrying the apparatus in opposite directions so their momenta cancel locally. Compare two such pairs. In a homogeneous core of an activated region, the ratio of two local angular speeds is exactly the target metric coefficient $f_K(\sigma)^2$. The clock and material participate in the equations. This requires a new, matched interaction with the fields. It is a conditional classical experiment. It has neither the input restrictions nor the measurement model of the [R65 memory theorem](../../R65/Coupled/Threshold.md).

## 1. What the local lapse and shift demand

Use $8\pi G=c=1$, signature $(-+++)$, spatial metric $h$, future unit normal $n$, and $K_{ij}=-\mathcal L_n h_{ij}/2$. A scalar $K$ without indices labels internal curvature. The gravitational Lagrangian density is $`N\sqrt h({}^{(3)}R+K_{ij}K^{ij}-(\mathrm{tr}\,K)^2)/2`$ up to boundary terms, with
$2NK_{ij}=D_iN_j+D_jN_i-\partial_t h_{ij}$. Vary the lapse $N$ and shift $N^i$ **at each point** before imposing any restriction. With $\rho=T(n,n)$ and $j_i=-T(n,\partial_i)$ the equations are

```math
 {}^{(3)}R+(\mathrm{tr}\,K)^2-K_{ij}K^{ij}=2\rho,\qquad
 D_j K^j{}_i-D_i\mathrm{tr}\,K=j_i .
```

See [Gourgoulhon, equations 4.65–66 and 4.103](https://arxiv.org/pdf/gr-qc/0703035#page=67) for the conventions with Newton's constant restored.

Use the [four-field metric](../../R63/Memory/README.md)
$d\sigma^2+f_K(\sigma)^2d\chi_1^2+d\chi_2^2+d\chi_3^2$, $f_K=\cosh,1,\cos$ for $K=-1,0,1$. The material labels $Y^i$ have Gram matrix $B^{ij}=\nabla Y^i\cdot\nabla Y^j$, $m=(\det B)^{-1/2}$, $X=\mathrm{dev}(-\log B/2)$. Use the undeformed-drive setting of R65 with proper matter Lagrangian $-E/m$,

```math
 E=E_0(m)+D(m)\|X\|^2+
 \tfrac32\beta \epsilon^4(2-m)^3(m-1)^2 X_{11},\quad
 E_0=15/16+(2-m)^3/16+\eta(m-1)^2,\quad
 D=\tfrac32((2-m)^3/16+\eta),\quad\eta=1/256 .
```

Here $\beta$ is the bias with $|\beta|\le1$. The launch on the marked torus has $h=I$, $K_{ij}=-H\delta_{ij}$, $\sigma=0$, $n\sigma=\epsilon$, $\chi_i=\epsilon x^i$ with allowed windings and zero normal velocities, $Y^i=x^i$ at rest. Then $3H^2=1+2\epsilon^2$. These calculations use classical fields, without vacuum energy or the R65 band projection.

Perturb $\chi_2$ by $u$ and its normal velocity by $v$ with the other data held fixed. Exactly,
$$
 \rho=1+2\epsilon^2+\epsilon\partial_y u+(|\nabla u|^2+v^2)/2,\qquad
 j_i=-v(\epsilon\delta_{iy}+\partial_i u).
$$
For a nonzero Fourier mode at $\epsilon>0$, keeping both geometric data homogeneous to first order forces $v=0$ and $\partial_y u=0$. Transverse displacements at rest pass this instantaneous test. Their first-order off-diagonal stresses include $\epsilon\partial_x u$ and $\epsilon\partial_z u$. They do not generally remain invisible. At $\epsilon=0$ the winding interference vanishes.

## 2. Exact nonuniform launch slices

For arbitrary smooth periodic $u(x),v(x)$ assume $\int v=\int vu'=0$. These are the two mean-momentum conditions for a flat periodic spatial metric in this class. Choose periodic primitives
$$
 T'=v u'/2,\qquad W'=-\epsilon v
$$
with $T$ near $-H$ and never zero. Set
$$
 K_{yy}=K_{zz}=T,\quad K_{xy}=W,\quad
 K_{xx}=\frac{\rho-T^2+W^2}{2T},\quad K_{xz}=K_{yz}=0 .
$$
The two nontrivial momentum equations are $-2T'=j_x$ and $W'=j_y$. The scalar equation reduces to $2T K_{xx}+T^2-W^2=\rho$. These are **exact**, include the quadratic wave energy and permit arbitrary standing-wave amplitudes for which $T$ is nonzero. A traveling wave with nonzero mean $v u'$ cannot use this flat-slice construction without balancing momentum. A continuous family of these slices through the unperturbed launch supplies integrable linear data, with the same initial slice for each internal sign. The test includes 1,542 samples. No periodic boundary data or reflected wave tell the labels apart at launch.

## 3. A constrained polarization and its gravitational signature

Take a diagonal evolving homogeneous solution with $h_{ii}=a_i^2$, $V=a_1a_2a_3$, unit lapse and zero background shift. Select a nonzero Fourier mode along axis $x$, with parity odd in $y$ and even in $z$ under simultaneous coordinate and label reflections of the corresponding axes. This sector consists of $\delta\chi_2,\delta Y^2$, the transverse shift $\delta N^y$, and $\delta h_{xy}=a_2^2\partial_x F$. A lapse fluctuation has opposite parity. Under a spatial coordinate change generated by $\lambda^y(t,x)$ the four variables shift by $-\epsilon\lambda^y,-\lambda^y,-\partial_t\lambda^y,-\lambda^y$ respectively (using $F$ for the last variable). Thus
$$
 \theta=\delta\chi_2-\epsilon F,\qquad
 \xi=\delta Y^2-F,\qquad S=\delta N^y-\dot F
$$
are gauge invariant. A scalar time transformation with this wave vector does not change these components. All dots here refer to proper time. Work in $F=0$ and use a sine or cosine of coordinate norm one and wave number $k>0$.

For time-dependent coefficients $A=V$, $C=V/a_1^2$, $R=Vk^2a_2^2/(2a_1^2)$, and $B_s,D_s$ the positive transverse inertia and gradient coefficient, the quadratic action is the integral of
$$
 \mathcal L_2=\tfrac12[A(\dot\theta-\epsilon S)^2+B_s(\dot\xi-S)^2+R S^2
                     -k^2(C\theta^2+D_s\xi^2)].
$$
Only the off-diagonal $K_{xy}=a_2^2\partial_x S/2$ contributes to the shift square in the gravitational action. The two material coefficients in the notation of [Sound §1](../../R64/Sound/README.md), using the $E$ of §1 above, are $B_s=a_2^2\mathcal M(e_2)$ and $D_s=(a_2/a_1)^2\mathcal K(e_2,e_1)$. Indeed $B^{ij}$ contains the negative square of the **normal** label velocity and the spatial gradient is in the physical direction $e_1/a_1$. The perturbed label gradient has unit triangular determinant. The homogeneous temporal field and the other two windings have no $y$ derivatives. These facts give all terms displayed. At launch $B_s=19/16$, $D_s=51/512$. In a neighborhood both remain positive.

With $p=A(\dot\theta-\epsilon S)$, $q=B_s(\dot\xi-S)$, the shift constraint is $RS=\epsilon p+q=:J$. Eliminate it to obtain
$$
 2\mathcal H_2=p^2/A+q^2/B_s+J^2/R+k^2(C\theta^2+D_s\xi^2).
$$
The last inverse-wave-number kinetic contribution comes from solving the constraint. Omitting it changes the evolution even when $J$ vanishes at launch. Its inverse spatial derivatives reflect a constraint solution in Fourier variables, with no interpretation as an instantaneous message channel.

### Does a compensating material motion remain hidden?

For this question assume $0<\epsilon\le1/8$. We prove a stronger result. At launch the values of $S,\dot S,\ddot S,\dddot S$ jointly distinguish **all four linear data** of this polarization. These are mode coefficients in a known background. Estimating derivatives from noisy data is a separate inverse problem.

Write
$$
 r=D_s/C,\quad U=\epsilon\theta+r\xi,\quad
 G=r/B_s-1/A,\quad L=-\dot r/(G B_s).
$$
The Hamilton equations give
$$
 \dot J=-k^2 C U,\qquad
 \dot U=\big[1/A+(\epsilon^2+r)/R\big]J+G(q-B_s L\xi).
$$
Suppose the four shift readings vanish. The four jets of $J$ also vanish, hence $U,\dot U,\ddot U$ vanish there. Since $G\ne0$ at launch, $q=B_s L\xi$. Differentiation yields

```math
 0=\ddot U=-G\,[k^2D_s+(B_sL)^{\cdot}+B_s L^2]\xi.
```

The bracket is strictly positive. Consequently $\xi=q=\theta=p=0$. Apply this to the difference of any two solutions with the same background.

Here are the details of the sign check. The homogeneous initial pressure is isotropic because the bias vanishes at launch. Thus the $a_i$ agree with $V^{1/3}$ through their second derivatives at the initial time. Use $M=E_0-VE_0'$, where primes are volume derivatives. For the jets used here,
$$
 B_s=V^{2/3}M,\quad C=V^{1/3},\quad
 D_s=D+\tfrac34\beta\epsilon^4(2-V)^3(V-1)^2 .
$$
The final term follows by expanding $-\log B/2$ for a unit shear in the 21 component. Its 11 entry changes by one quarter the shear squared. Only $B_s$ and its first derivative are needed. At $V=1$,
$$
 (M,M',D,D',D'')=(19/16,-49/128,51/512,-9/32,9/16).
$$
In the absence of bias set $l=(D'-D/(3V))/(M-D)$, so $L=l\dot V$ at launch. There $l=-161/557$ and $c=l'+l^2+(M'/M+2/3)l=83582231/141473544$. Bias adds $3\beta\epsilon^4/[2(M-D)]$ to the derivative of $l$. The homogeneous constraint gives $\dot V^2=3(1+2\epsilon^2)$ and $\ddot V=39/32+3\epsilon^2$ at launch by differentiating the volume energy. Hence
$$
 (B_s L)^{\cdot}/B_s+L^2=
 \left(c+\frac{3\beta\epsilon^4}{2(M-D)}\right)3(1+2\epsilon^2)
 +l(39/32+3\epsilon^2)>1 .
$$
[Lean](Constraint.lean) checks this rational inequality and selected algebraic implications.

Quantizing just this reduced oscillator pair gives another check. The equal-time commutator $[S,\dot S]=i\hbar k^2(\epsilon^2 C+D_s)/R^2$ follows directly from the two canonical commutators. It obstructs a state with sharp simultaneous shift and shift rate here. This argument does not quantize the nonlinear background.

## 4. A local comparison that balances its own impulses

We now change the experimental access. Allow a calibrated interaction with both free and curved angular coordinates, and access to their normal velocities or their ratio. The new operation is specified without knowing $K$. At the event of interest use the clock field $\sigma$ itself as a slicing, with $n$ its future unit normal and $n\sigma>0$.

**Exact slice map.** Trigger at $`\sigma_*=\epsilon/8`$ on an incoming homogeneous trajectory of §1. Add a generating functional on this surface

```math
 \int \sqrt h\,d(Y)\,[\sin(\chi_1-\epsilon Y^1)+\sin(\chi_3-\epsilon Y^3)]\,d^3x ,
```

with $0\le d(Y)\le\epsilon/8$ a smooth compact material window, equal to $\epsilon/8$ at its center. Use the convention that the momentum jump is plus the derivative of this functional. The winding condition makes the differences well defined modulo $2\pi$. On the incoming configuration the sine factors vanish. Consequently metric and metric momenta are unchanged and the jumps in canonical momenta **per proper spatial volume** for each addressed pair are $+d$ for the angle and $-\epsilon d$ for the label. They cancel in every momentum constraint since $\partial_i\chi_j=\epsilon\partial_iY^j$. This also holds at the edge of the window. The clock is spatially constant on its slice.

Write $u=n\sigma$ just before the kick, $`F=f_K(\sigma_*)^2`$, and $\Delta\rho_m$ for the increase in the elastic normal energy obtained by inverting its momentum-velocity relation. Solve the scalar constraint for the positive outgoing clock rate

```math
 (n\sigma)_+ = \sqrt{u^2-d^2(1/F+1)-2\Delta\rho_m}.
```

This is the canonical shear on the reduced slice with the time momentum eliminated. No external deposit of energy into the Hamiltonian constraint is used. At zero strength the incoming material is isotropic and at rest with positive normal inertia. The clock reaches $\sigma/\epsilon=1/8$ before doubling for small positive $\epsilon$ since at zero strength the scaled clock duration to doubling is
$\int_1^2 dV/(V\sqrt{3VE_0})>1/8$ and the scaled field equations depend smoothly on $\epsilon$. At the trigger $u>\epsilon/2$ for small strength. The local inverse function theorem gives an elastic velocity $O(\epsilon d)$ and $\Delta\rho_m=O(\epsilon^2 d^2)$ uniformly over the window. Thus for sufficiently small strength $1/F+1\le3$ and $2\Delta\rho_m\le\epsilon^2/64$, leaving a squared clock rate at least $3\epsilon^2/16$.

At the center the exact outgoing angular velocities obey
$$
 n\chi_1=d/F,\qquad n\chi_3=d,\qquad
 \frac{\nabla_\mu\sigma\nabla^\mu\chi_3}{\nabla_\mu\sigma\nabla^\mu\chi_1}=F .
$$
The last observable uses only scalars at the event. Its denominator is nonzero. A signed absolute difference $n\chi_1-n\chi_3$ equals respectively
$$
 -d\tanh^2(\epsilon/8),\quad 0,\quad d\tan^2(\epsilon/8)
$$
for the hyperbolic, flat and spherical trials. The nonzero gaps have magnitude at least $\epsilon^3/2048$ using $\tanh s\ge s/2$ and $\tan s\ge s$ for small $s\ge0$ (integrate the derivatives near zero). Thus an error at most $\epsilon^3/8192$ in the **difference** permits a symmetric dead zone of half-width $\epsilon^3/4096$. The local map assumes a sharp operation and ideal access. These assumptions motivate the following smooth version, which is a separate dynamics.

## 5. A smooth interaction in the full local equations

Use the same incoming classical model. Add to the proper Lagrangian density the potential

```math
 \mathcal U=\epsilon\,J(\sigma/\epsilon)\,W(Y)
        [b(\chi_1-\epsilon Y^1)+b(\chi_3-\epsilon Y^3)] . \tag{4}
```

Here $W$ is a smooth material window, equal to one on a central open region, vanishing outside a larger finite region. The smooth periodic function $b$ equals its argument in some neighborhood of zero. Choose a nonnegative nonzero smooth pulse $J$ supported within $1/8\le\sigma/\epsilon\le5/32$. These are extra laws of the apparatus. The interaction is local and has no derivatives. The clock field supplies and accounts for energy through its own Euler–Lagrange equation.

First solve in the homogeneous core, allowing **all six components** of the spatial metric to evolve. In proper time with zero shift take
$$
 \sigma=\epsilon r(t),\quad \chi_i=\epsilon(x^i+u_i(t)),\qquad
 Y^i=x^i+y_i(t).
$$
All spatial derivatives of the momenta and all divergences of spatial currents vanish because the differences are homogeneous and $W=1$. With $V=\sqrt{\det h}$ the angular momenta per coordinate volume and the label momenta satisfy, while $b'=1$,
$$
 \dot P_1=\dot P_3=V\epsilon J(r),\quad \dot P_2=0,\qquad
 \dot P_{Y^i}=-\epsilon \dot P_i.
$$
All start at zero. Thus $P_1=P_3=\epsilon L$, $P_{Y^i}=-\epsilon P_i$, and $\dot L=VJ$. The exact momentum flux of the angular windings cancels against that of the material **throughout**. The spatially homogeneous lapse constraint evolves consistently with the matter equations and the spatial Einstein equations. There can be nonzero off-diagonal stress. This is why a diagonal restriction after activation is unnecessary and potentially wrong.

Choose the read at $`r_*=3/16`$ after the pulse. For sufficiently small fixed pulse amplitude and sufficiently small $\epsilon>0$ the core reaches this value with $V<2$, $\dot r>0$, $L>0$ and with $b$ in its linear neighborhood. Indeed use $r,u_i,L$ as scaled variables and invert the elastic momenta near rest. Then $\dot y_i=O(\epsilon^2 L)$, $\dot u_1=L/(V f_K^2)$ and $\dot u_3=L/V$. The equation for $V\dot r$ becomes
$$
 (V\dot r)^{\cdot}
 =V\left[\epsilon f_K f_K'(\dot u_1^2-h^{11})
     + J'(r)(u_1+u_3-y_1-y_3)\right] ,
$$
where $f_K,f_K'$ are evaluated at $\epsilon r$. The spatial Einstein equations have regular coefficients in these variables. At zero pulse and zero strength the scaled clock reaches $3/16$ before doubling since $E_0\le1+\eta$ and $\int_1^2 V^{-3/2}dV/\sqrt{3(1+\eta)}>3/16$. The claim follows by continuous dependence in the scaled system and the positivity of the integrated pulse. In particular $L/V$ stays bounded away from zero for a chosen small positive pulse in the weak-launch limit.

The measured ratio is therefore exactly
$$
 \boxed{\frac{n\chi_3}{n\chi_1}= f_K(3\epsilon/16)^2} .
$$
The local clock rate and the time-dependent volume cancel without a subtraction of stress. The absolute velocity difference has order $\epsilon^3$ and the ratio differs from one by order $\epsilon^2$ for either curved law. The formula does not need a metric history, a global wave measurement, or a gravitational inverse problem. It uses matched angular momentum delivery, a free comparison field, equal kinetic normalizations at launch, a material rest preparation, and direct access to the fields. A differential gain error of order $\epsilon^2$ in the ratio can imitate the signal. An unknown change of angular kinetic normalization can do the same.

### Why a bounded region is enough for the identity

The homogeneous solution is exact on a material plateau whose boundary cannot affect the event in time. Here is the local argument near the backgrounds used above. Use a wave-coordinate reduction of Einstein gravity. The metric and scalar principal parts are wave equations. The material principal part depends on the metric and first material derivatives, with only lower-order metric derivatives. Likewise the metric equation has only first derivatives of matter in its source. The pulse (4) changes lower-order terms only. At rest and isotropy, in an orthonormal frame with the material variables normalized as in [Sound](../../R64/Sound/README.md), the inertial coefficient is $M$ and the spatial symbol is
$$
 D |k|^2 I+(C_L-D)kk^T,\qquad
 C_L=V^2 E_0''+2[(2-V)^3/16+\eta].
$$
On $[1,2]$, $`0<D<C_L<M`$ with a uniform gap. For example $C_L<0.62$, $M>0.92$. The spatial quadratic form on **arbitrary** first derivative matrices can be represented by $`D|Z|^2+(C_L-D)(\mathrm{tr}\,Z)^2`$ at the isotropic state. This has the same rank-one symbol as the true Hessian. Their difference is antisymmetric in the two spatial derivative indices after fixing the field indices, by polarization. Hence adding that difference, with the sign chosen to obtain the positive form, multiplies only commuting derivative identities. This gives a positive form on all matrices throughout a neighborhood by continuity. Equivalently freeze the adjustment at each isotropic reference point in a local time chart.

For the first-order system take velocities and spatial gradients as separate variables. The second-order equation for the velocities has positive time matrix, symmetric mixed coefficient and the adjusted spatial matrix multiplying the divergence of gradients in principal part. Multiply the equations $\partial_t\nabla Y=\nabla\partial_tY$ by that positive spatial matrix. The two off-diagonal spatial blocks then transpose into one another, giving the symmetric hyperbolic reduction. The curl identities are preserved by construction. One may use the same argument locally in smooth coordinates adapted at each event. Stress conservation for the coupled Euler–Lagrange equations supplies wave-gauge constraint propagation. The standard local existence and domain-of-dependence result for smooth symmetric hyperbolic systems applies along the compact background interval. For context on elastic hyperbolicity see [Beig and Schmidt, §§3–4](https://arxiv.org/pdf/gr-qc/0211054), whose stress-free hypotheses are not assumed here.

The comparison uses only a finite time and a bounded coordinate speed on this neighborhood. Choose the initial plateau wider than the backward cone to the read point, including the label displacement. With the same initial data the homogeneous solution restricted to this cone solves the local equations there. Interior uniqueness gives the same read independent of a continuation outside. This is a **domain** result. No numerical simulation, long-time stability or global extension of the transition region is needed or asserted. One may also shorten the measurement window toward launch for a smaller available cone. The required plateau is bounded independently of the weak launch parameter for the scaled solutions just constructed.

### What is and is not checked

The [program](check.py) first tests the flat-slice constraints, the jet inequality and the finite impulse. It uses the full nonlinear Gram matrix to recover material velocity and normal energy, differentiating the matrix logarithm by divided differences. It then integrates the homogeneous core of (4) for a smooth pulse
$$
 J(r)=\tfrac12\exp(4-1/[x(1-x)]),\qquad x=32r-4
$$
on $`0<x<1`$, zero elsewhere. A periodic $b$ agreeing with the identity for arguments of magnitude below $0.1$ suffices in the checked runs. This concrete choice is tested numerically, independently of the small-amplitude existence argument. The metric $h$ and mixed expansion $\Theta=h^{-1}\dot h/2$ obey

```math
 \dot h=2h\Theta,\quad
 \dot\Theta=-(\mathrm{tr}\,\Theta)\Theta+
 T^i{}_j+\tfrac12(\rho-\mathrm{tr}\,T_{\rm spatial}) I.
```

The pulse enters as $-\mathcal U$ in both $\rho$ and the trace-reversed isotropic spatial source. The replay checks the scalar constraint, zero total flux from the paired momenta, the symmetry of the metric and of $h\Theta$, positive clock rate and the angular ratio. It does not replace a proof of existence or quantify physical detector noise.

[Results](results.txt) include 108 impulse trials and six smooth core evolutions. Direct field access is a new hypothesis. The local classical read does not itself supply a physical memory, a precision bound for quantum detectors, a source for the matched couplings or a derivation of the target geometry. The [passive scalar test](../Medium/README.md) instead observes the incoming velocity of the clock field, without the angular comparison pulse.
