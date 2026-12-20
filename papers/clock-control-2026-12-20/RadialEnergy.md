# Radial energy of a clock with Einstein and scalar gravity

[Guide](Where-the-Reference-Goes.pdf) · [Mixed timing signal](MixedSignal.md) · [Static body and constraints](TensorBody.md) · [Pure scalar limit](MetricBody.md) · [Reference signal](TwoShell.md) · [Calculation](RadialEnergy.py) · [Output](RadialEnergy.txt)

A star in hydrostatic equilibrium can still be unstable. Giving the fluid an internal clock with a tunable pressure adds another way for that to happen. We calculate the radial energy with the metric constraints imposed and the surface free to move.

**[P] The radial second variation is positive on the weak branch of TensorBody.** The estimate is uniform in the fraction of the measured attraction carried by the scalar. At the proposed size and density the error in the reference stiffness below is at most $6\times10^{-32}$ in a specified norm. The reference retains a larger term, linear in the scalar coupling, which carries the signal. Dropping it on grounds of weak gravity would discard the experiment.

This is stability of the coupled linear radial evolution. It does not establish nonlinear fluid regularity, stability against arbitrary angular perturbations, a detector response or a microscopic model for the internal spring.

## 1. Variables and estimates

Use the $j=0$ calibration of [TensorBody](TensorBody.md), with Einstein-frame areal radius $R$ at the reference surface. The physical metric is $e^{2s}g$, $s=\beta\varphi$ and
$$
 ds_E^2=-e^{2\nu}dt^2+e^{2\Lambda}dr^2+r^2d\Omega^2,\qquad
 F=e^{-2\Lambda}=1-2\mu/r,\qquad L=e^{\nu+\Lambda}.
$$
Use the same $G$ measured between weak bodies, $a_T=1-\sigma$, $K=4\pi G_T=4\pi G a_T$ and $\beta^2=4\pi G\sigma$. Define

```math
 \rho_c=4B e^{4s_R},\quad \lambda_N^2=4\pi G\rho_c,\quad
 0<k=\lambda_N^2R^2\le10^{-3},\quad
 \lambda_s=\beta\sqrt{\rho_c}=\sqrt\sigma\,\lambda_N .
```

Take $0\le\sigma\le1$. All metric coefficients in the quadratic forms below are static. With $S=\varphi'$ the static radial derivative, write $s=\sigma h$, so $K S=a_T\beta h'$. On the ball set
$$
 w=e^{4(\nu_R-\nu)},\qquad A=e^{4(s-s_R)},\qquad
 \mathcal W=e^{4s}(\rho+p)=\rho_c w,\quad
 \mathcal T=e^{4s}(\rho-3p)=\rho_c A,\quad
 \Pi=e^{4s}p=(\mathcal W-\mathcal T)/4 .
$$
All five matter profiles vanish outside. Here $\rho,p$ are proper density and pressure of the bag fluid. The spring constants are $C_s=1/6$, $|\kappa|\le1/2$, $38\le m^2\le41$ as in MetricBody.

For a radial perturbation $U=(f,x,y)$, $f=\delta\varphi$ is Eulerian, $x=\sqrt{\rho_c}\xi$ is the scaled outward displacement and $y$ is the internal oscillator. Write $D=x'+2x/r$. Primes are radial derivatives. Integrals use $dV=4\pi r^2dr$ and the surface measure $d\Sigma$ of the reference coordinates. Norms are on the whole space for the field and on the ball for material variables. Set

```math
 J(U)^2=\|f'\|^2+\|D\|^2+\|y\|^2,\qquad
 J_\sigma(U)^2=\sigma\|f'\|^2+\|D\|^2+\|y\|^2 .
```

The quadratic Lagrangian is $\frac12(\langle\dot U,M\dot U\rangle-a(U,U))$. The positive kinetic multipliers are
$$
 M_f=e^{\Lambda-\nu},\qquad M_x=w e^{3\Lambda-\nu},\qquad M_y=1,\qquad
 1\le M_f\le 1+0.9k,\quad 1\le M_x\le1+2.3k. \tag{1}
$$
Use a reference form retaining the flat terms and the first scalar cross terms,

```math
 \begin{aligned}
 a_{\rm ref}(U,U)={}&\int |f'|^2\,dV\\
 &+\int_{B_R}\left[D^2/3+C_sD^2-2\kappa yD+m^2 y^2
                   +6\lambda_s(C_sD-\kappa y)f\right]dV\\
 &+2\lambda_s\int_{\partial B_R}f x\,d\Sigma .
 \end{aligned} \tag{2}
```

Then the exact stiffness satisfies

```math
 \boxed{|(a-a_{\rm ref})(U,V)|\le6 k\,J(U)J(V)},\qquad
 \boxed{a(U,U)\ge(1-\delta)\|f'\|^2+
           (1/3-\delta)\|D\|^2+36\|y\|^2},\quad
 \delta=4k+0.58\sqrt{\sigma k}. \tag{3}
```

For $V=(v,\xi_V,y_V)$ a stronger bound holds after removing just the field gradient correction,

```math
 \boxed{\left|(a-a_{\rm ref})(U,V)-\int (LF-1) f'v'\,dV\right|
 \le 6 k\,J_\sigma(U)J_\sigma(V).} \tag{4}
```

In particular the error pairing a pure material input with a pure scalar test is at most $`6k\sqrt\sigma\,J(U)J(V)`$. At $\sigma=0$ this pairing vanishes exactly. Including the terms of (2) gives the full cross estimate

```math
 |a((0,x,y),(v,0,0))|
 \le 2\sqrt{\sigma k}\,(\|D\|^2+\|y\|^2)^{1/2}\|v'\| .
```

Indeed the interior and surface terms cost at most $3(0.53)/\sqrt2$ and $1/\sqrt3$ in units of $\sqrt{\sigma k}$ by section 5. Adding $6\sqrt k$ leaves the coefficient below two.

For the whole indicated range the first two stability coefficients exceed $0.97,0.30$. For $k\le10^{-4}$ the bounds $0.99,1/4,36$ used by TwoShell hold. At $R=0.1$, $\lambda_N=10^{-15}$, $k=10^{-32}$. A large initial displacement still multiplies the error through $J(U)$.

## 2. Why the mass at infinity supplies the potential

First take $K>0$. Use the spherical Einstein action with the usual [ADM boundary term at spatial infinity](https://luth.obspm.fr/IHP06/lectures/gourgoulhon/lectures_eg.pdf#page=106). In polar areal gauge the extrinsic curvature has only its radial component, so the difference of its tensor square and trace square vanishes. The spatial scalar curvature is $4\mu'/r^2$. The gravitational part of the Lagrangian integrated over a slice is therefore

```math
 G_T^{-1}\left[\int_0^\infty L\mu'\,dr-\mu(\infty)\right].
```

The sign of the last term also follows by cancelling the surface variation at fixed asymptotic lapse one. The omitted shift equation is the momentum constraint. Its linearization is checked independently by [TensorBody, section 5](TensorBody.md). The angular equation follows from the radial equations and stress balance by the contracted Bianchi identity for $r>0$, extended by centre regularity.

On a momentarily static slice the material plus scalar Lagrangian contributes
$`-\int L(\mathcal E+F\varphi'^2/2)\,dV`$, with $\mathcal E$ the full Einstein-frame rest density extended by zero outside the current body. Variation of the lapse fixes
$$
 \mu'=Kr^2(\mathcal E+F\varphi'^2/2),\qquad \mu(0)=0 .
$$
On solving it the potential is $\mathcal M=\mu(\infty)/G_T$. This is the ADM energy in the Einstein frame with physical time normalized at infinity. A coefficient inferred from the physical time delay alone would mix this mass with a scalar charge.

The static constraint can be used on nearby time-symmetric configurations with the same labels. They need not be equilibria. For smooth trial paths solve the radial equation separately in the material and outside, matching at the moving radius. The enclosed mass is continuous there. On the weak branch $F$ stays positive under sufficiently small smooth changes. At the centre the regular integral equation has source of order $r^2$ and dependence on $\mu/r$ through smooth functions. This gives a local solution by iteration and continuation on the rest of the ball. Taking variations in coordinates following the edge on each side avoids differentiating a discontinuous density as an ordinary smooth function.

**Kinetic part.** All physical velocities vanish at rest and velocity terms begin at second order. Changes in constrained variables induced only at second order multiply first variations of the full action that vanish. Thus the kinetic terms are evaluated at the static metric. The scalar gives $e^{\Lambda-\nu}\dot f^2/2$. The proper speed of the fluid relative to the slicing is $e^{\Lambda-\nu}|\dot\xi|$ to first order. Expanding the Lorentz factor in the number density contributes $L\mathcal W e^{2(\Lambda-\nu)}\dot\xi^2/2$ to the Lagrangian. The background proper time factor and $I=e^{\nu+s}$ cancel in the clock kinetic energy per label volume. This proves the multipliers in (1).

## 3. Vary the bag and field energy before adding the spring

Suppress the clock term temporarily. Use arbitrary nearby radial configurations of the bag and field on the time-symmetric slice. For each, set
$$
 \frac{L'}{L}=Kr(\mathcal W/F+\varphi'^2),\qquad L(\infty)=1,\qquad
 \nu=\log L-\Lambda .
$$
This is the integrating factor for the linearized mass constraint. It also gives the radial pressure equation
$$
 \nu'=\frac{\mu+Kr^3(\Pi+F\varphi'^2/2)}{r^2F}.
$$
Here $\mathcal W,\Pi,\mathcal T$ denote the current bag quantities. The special profile $\mathcal W=\rho_c w$ is used only on the equilibrium.

Take an arbitrary test variation of scalar value $v$ and radial displacement $\eta$. In the open ball number conservation gives the Eulerian density change
$$
 \delta\mathcal E=-\mathcal W(\eta'+2\eta/r+\Lambda'\eta+\delta\Lambda)
            -\mathcal E'\eta+\mathcal T(s'\eta+\beta v).
$$
Moving the edge also contributes its inner density times $\eta$ there. The terms with $\delta\Lambda=\delta\mu/(rF)$ and $-\varphi'^2\delta\mu/r$ in the constraint give the integrating factor above. Multiplying by $L$ and integrating the displacement divergence once gives the first variation

```math
 \begin{aligned}
 \delta\mathcal M={}&
 \int L F\varphi' v'\,dV+\int_{\rm body} L\beta\mathcal T v\,dV\\
 &+\int_{\rm body} L(\Pi'+\mathcal W\nu'+\mathcal T s')\eta\,dV
      -\int_{\rm edge} L\Pi\eta\,d\Sigma . \tag{5}
 \end{aligned}
```

The surface coefficient is the difference between the moved density and the enthalpy flux from integration by parts. On the static solution all first variations vanish. The free boundary is essential here.

For the second variation return to the reference configuration and perturb it by $(f,\xi)$, leaving $(v,\eta)$ as the test. Use the abbreviations
$$
 \ell=\delta\Lambda=Kr(-\mathcal W\xi/F+Sf),\quad
 n_\nu=\delta\nu,\quad
 u_0=\xi'+2\xi/r+\ell+(\Lambda'-3\nu')\xi,\quad
 q=\frac1r+2\nu'-KrS^2=\frac{1+2Kr^2\Pi}{rF}.
$$
The formula for $\ell$ follows from the regular Hamiltonian constraint at equilibrium, including its jump. The lapse variation in the **bag-only** calculation obeys
$$
 n_\nu'=q\ell+\frac{Kr}{F}(\delta\Pi+FS f').
$$
The equation of state gives $\delta\mathcal T=4\beta\mathcal T f$ in the open ball, and
$$
 \delta\Pi+\beta\mathcal T f=-\mathcal W u_0/3,\qquad
 \delta\mathcal W=-4\mathcal W u_0/3 .
$$
Indeed the linear logarithmic dilution is $u_0+3[(\nu'+s')\xi+\beta f]$, and $\mathcal W'=-4\nu'\mathcal W$ at equilibrium.

The following intermediate expressions exhibit how both interface terms enter. For the first line of (5), move the derivative off $v$ only in the term multiplied by $n_\nu$. Use $(r^2 L F S)'=r^2 L\beta\mathcal T$ and continuity of $n_\nu$. This gives

```math
 \int L\left[F f'v'+4\beta^2\mathcal T fv+\beta\mathcal T\ell v
                  -F S(\ell v'+n_\nu'v)\right]dV
      +\int_{\partial B_R} L\beta\rho_c \xi v\,d\Sigma .
```

For the second line, the derivative of the interior force is $\mathcal W(-u_0'/3+n_\nu')$. After one integration by parts and addition of the moved pressure term the result is

```math
 \int_{B_R} L\mathcal W
 \left[\frac{u_0}{3}(\eta'+2\eta/r+(\Lambda'-3\nu')\eta)+n_\nu'\eta\right]dV
 +\int_{\partial B_R} L\rho_c[(\nu'+s')\xi+\beta f]\eta\,d\Sigma .
```

Terms from moving the domain of the interior force vanish by equilibrium. Terms from varying the surface measure multiply zero background pressure. The variation of the scalar source domain in the first line instead multiplies a **nonzero** inner trace.

Substituting $n_\nu'$ into the sum makes the bilinear expression symmetric. On the diagonal the bulk integrand after removing the common factor $L$ is
$$
 F f'^2+\mathcal W u_0^2/3+4\beta^2\mathcal T f^2
 +2\beta\mathcal T\ell f-2F S\ell f'
 -\frac{1+2Kr^2\Pi}{Kr^2}\ell^2 . \tag{6}
$$
The last term has a negative sign. It represents an attractive contribution of the constraint.

## 4. The full constrained form

The spring energy and its first derivatives vanish at equilibrium. Its contribution to the mass constraint starts at second order. Propagate that source to infinity with the background integrating factor $L$ from section 3. The proper spring energy density is $`n_* H_{\rm lab}/N_{\rm lab}`$ at this order, with the quadratic spring potential in $H_{\rm lab}$. Since $`n_*/N_{\rm lab}=e^{-3s-\Lambda}`$, the factor $`L e^{4s}n_*/N_{\rm lab}`$ cancels the $e^{-\nu-s}$ in the manufactured potential. Thus the spring Hessian enters directly in the label volume. There is no second insertion of its pressure into (6). Its linear pressure appears upon varying its quadratic form.

Define, in scaled coordinates,

```math
 \begin{aligned}
 b&=-w x/F + (\lambda_s/\lambda_N^2) h'f,\qquad
 p_\Lambda=\sqrt{\rho_c}\,\ell=a_T\lambda_N^2 r b,\\
 u&=D+p_\Lambda+(\Lambda'-3\nu')x
   = D+(a_T\sigma r h'^2-4\nu')x+a_T r\lambda_s h'f,\\
 d&=u+3[(\nu'+s')x+\lambda_s f] .
 \end{aligned}
```

Here $b$ is defined also outside, where the first term is zero. The interior variable $d$ is precisely $\sqrt{\rho_c}$ times the linear logarithmic dilution of TensorBody. The complete quadratic stiffness is

```math
 \begin{aligned}
 a(U,U)={}&\int L\left[F f'^2+w u^2/3+4\lambda_s^2 A f^2
        +2\lambda_s A p_\Lambda f \right.\\
 &\hspace{33mm}\left.-2F a_T r\lambda_s h' b f'
        -a_T\lambda_N^2(1+2Kr^2\Pi)b^2\right]dV\\
 &+\int_{\partial B_R}L[(\nu'+s')x^2+2\lambda_s f x]\,d\Sigma\\
 &+\int_{B_R}[C_s d^2-2\kappa y d +m^2 y^2]\,dV .
 \end{aligned} \tag{7}
```

**Boundary check.** The natural condition from the displacement trace is $L_R d(R)/3+C_s d(R)-\kappa y(R)=0$. For the scalar, varying $f'$ gives the flux $L F(f'-S\ell)$. Thus with outer minus inner brackets,

```math
 [f']=S_R[\ell]+\lambda_s x(R)/F_R
      =\lambda_s(1+a_T R h'_R)x(R)/F_R.
```

These are the separately derived moving-surface conditions of [TensorBody](TensorBody.md). Setting the radial displacement to zero at the surface would change the theory.

**Endpoint checks.** For $\sigma=1$, $\nu=\Lambda=0$ and $a_T=0$. Equation (7) becomes exactly the radial form of MetricBody, with $d=D+3(s'x+\lambda_s f)$. For $\sigma=0$ the independent scalar is a free field on the static curved background. In the fluid part alone, $u=D-4\nu'x$. As a check, replace $u$ by $(D-\nu'x)-3\nu'x$ and integrate the cross term in (7). Its boundary cancels the explicit $`L_R\nu'_R x_R^2`$ term. The equilibrium lapse equation
$\nu''+\nu'^2-\Lambda'\nu'+2\nu'/r=K(\mathcal W+2\Pi)/F$
reduces this bag contribution to
$$
 \int_{B_R}Lw\left[\tfrac13(D-\nu'x)^2
       -(\nu'^2+4\nu'/r-2K\Pi/F)x^2\right]dV .
$$
This also checks the sign of the binding term independently of the scalar coupling.

## 5. Uniform control of every term

From section 3 of TensorBody,

```math
 0\le-\nu\le0.525a_T k,\quad 0\le\Lambda\le0.341a_T k,\quad
 0\le h'\le0.35 k\begin{cases}r/R^2&r<R,\\R/r^2&r>R.\end{cases}
```

The same slope bound multiplied by $a_T$ applies to $\nu'$, and $s'=\sigma h'$. The bound on $\Lambda$ uses $\mu/r\le0.34a_T k$ and $-\log(1-z)\le z/(1-z)$. Integrating the slopes inside the ball gives $0\le\nu_R-\nu\le0.175a_T k$ and $0\le s_R-s\le0.175\sigma k$. These imply (1) and

```math
 0\le1-L\le0.53k,\quad 0\le1-LF\le0.87k,\quad
 1\le w\le1+0.71k,\quad 0<A\le1,\quad
 0\le\Pi/\rho_c\le0.36k ,
```

where the last three bounds refer to the ball. In particular $L\le1$ follows from $L'\ge0$ and the value at infinity.

Put $`g=\|f'\|`$, $`X=\|D\|`$, $`Y=\|y\|`$. For regular radial displacements, $`x=r^{-2}\int_0^r t^2D(t)\,dt`$. Applying Cauchy–Schwarz to this identity and integrating gives

```math
 \|x\|\le R X/\sqrt6,\quad \|x\|_\partial\le\sqrt{R/3}\,X,\qquad
 \|f\|_{B_R}\le Rg/\sqrt2,\quad \|f\|_\partial\le\sqrt R\,g .
```

The field bounds use $|f(r)|\le g/\sqrt{4\pi r}$ by integration from infinity. This also gives the crucial all-space estimate

```math
 \|h'f\|^2\le(0.35k)^2(1/4+1/2)g^2,\qquad
 \|h'f\|\le0.31 k g .
```

The $1/2$ comes from the exterior. In particular the scalar part of $b$ on the whole space is controlled by the gradient norm without assuming a spectral gap.

To prove the stronger remainder estimate (4), remove the gradient correction $(LF-1)f'^2$ temporarily and put $\widehat f=\sqrt\sigma f$, $\widehat g=\sqrt\sigma g$. Every occurrence of $f$ or $f'$ in what remains enters through $\lambda_s f=\lambda_N\widehat f$ or its derivative. Write $J_b^2=X^2+\widehat g^2$ and use $\sqrt k\le0.032$. The following estimates follow from (7),

```math
 \begin{aligned}
 \|b\|/R&\le1.002 X/\sqrt6+0.31\sqrt{k}\,\widehat g<0.42 J_b,\\
 \|p_\Lambda\|_{B_R}&\le0.42 k J_b,\\
 \|u-D\|&\le(1.401 X/\sqrt6+0.35\sqrt{k}\,\widehat g/\sqrt2)k
                 \le0.59 k J_b,\\
 \|d-D-3\lambda_s f\|&\le(1.06 X/\sqrt6+0.35\sqrt{k}\,\widehat g/\sqrt2)k
                 \le0.45 k J_b .
 \end{aligned}
```

The last line uses $d-D-3\lambda_s f=[(3+a_T r h')s'-\nu']x+a_T r\lambda_s h'f$. All strict norm comparisons here and below are understood for a nonzero right-hand norm.

The table lists absolute errors in the bag, scalar and boundary contributions, divided by $kJ_b^2$. The first row is separate and divided by $kg^2$.

| Term after subtraction of (2) | Upper bound |
| --- | ---: |
| Gradient correction, counted separately | $0.87$ |
| $(Lw u^2-D^2)/3$ | $[0.71+1.001(0.59)(2+0.59k)]/3$ |
| $4L\lambda_s^2 A f^2$ | $2$ |
| $2L\lambda_s A p_\Lambda f$ | $2(0.42)(0.71)\sqrt k$ |
| $-2LF a_T r\lambda_s h'b f'$ | $2(0.35)(0.42)\sqrt k$ |
| Negative constraint square | $1.001(0.42)^2$ |
| Surface $L(\nu'+s')x^2$ | $0.35/3$ |
| Surface $2(L-1)\lambda_s f x$ | $0.53(0.58)\sqrt k$ |

For example the derivative cross term uses $\sup r h'\le0.35 k$, and the last row uses $2X\widehat g\le J_b^2$. The sum including the gradient row is below four. The spring difference after subtraction of the reference terms is
$$
 2(C_sD-\kappa y)(d-D-3\lambda_s f)+ C_s(d-D)^2.
$$
Use $`\|C_sD-\kappa y\|\le0.53 J_\sigma`$ and $`\|d-D\|\le2.15\sqrt{k}J_b`$. The integrated error is at most $(2(0.53)(0.45)+2.15^2/6)kJ_\sigma^2<1.25 k J_\sigma^2$. This proves both diagonal remainder bounds with room to spare. Symmetric polarization on normalized arguments gives (3) and (4) for arbitrary tests. If $\sigma=0$, the second remainder vanishes on the null space of $J_\sigma$ and the same argument works on the quotient.

For positivity retain the **exact** spring square,
$$
 C_s d^2-2\kappa y d+m^2 y^2
  =(d-6\kappa y)^2/6+(m^2-6\kappa^2)y^2\ge36y^2 .
$$
The other terms have total error bounded by $4k(g^2+X^2)$ relative to the first two squares and the leading surface cross term. That cross term is bounded by $2\lambda_s RgX/\sqrt3\le0.58\sqrt{\sigma k}(g^2+X^2)$. This proves the stability part of (3).

## 6. Linear evolution and the remaining signal estimate

Take the radial Hilbert space with kinetic inner product $\langle U,M V\rangle$. Use the completion of regular smooth radial tests in the kinetic norm plus $J$, with no essential boundary condition on $x(R)$. Equivalently the scalar is radial $H^1$ on space, the radial vector displacement is square integrable with square-integrable divergence on the ball, and the clock coordinate is square integrable there. The trace inequalities above extend by closure. The upper estimates and (3) give equivalence to the form norm. Thus (7) is closed, nonnegative and has no normalizable kernel. A zero vector of the form would require $f'=D=y=0$. Square integrability excludes a nonzero constant scalar and centre regularity excludes $x\propto r^{-2}$.

The associated positive self-adjoint operator in the kinetic space generates the conserved-energy wave evolution by its spectral sine and cosine. This includes the continuous radiation spectrum down to zero. There is no claim of a strictly positive spectral gap. In ordinary unweighted coordinates one can instead use $M^{1/2}U$ and the stiffness conjugated by $M^{-1/2}$ on each side. A field readout then needs its test transformed by $M^{-1/2}$ as well.

In the bulk the principal speeds in reference coordinates are $e^{\nu-\Lambda}$ for the scalar and
$$
 e^{\nu-\Lambda}\sqrt{1/3+C_s/(Lw)}
$$
for longitudinal sound. The oscillator has no spatial propagation of its own. The terms coupling different variables have at most one spatial derivative altogether. The quoted sound speed follows from the coefficient $Lw/3+C_s$ of $D^2$ and $M_x$, and is below the scalar speed in this range. The principal-symbol calculation does not impose a boundary condition by itself.

For a proposed comparison path $U_0(t)$ solving a reference equation, insert it into the actual weak equation. The stiffness discrepancy is bounded by (3), with the material-to-field refinement (4). The kinetic discrepancy is $\langle(M-1)\ddot U_0,V\rangle$. On the ball the test $L^2$ norms are bounded by the gradient and divergence estimates. For a field acceleration supported in a larger ball one must use that larger radius in the test inequality. These facts control the discrepancy for sufficiently regular comparison paths. They do not predict a mean score without a specified loading, time window and readout coupling.

## 7. A numerical check against the nonlinear mass

The [script](RadialEnergy.py) first checks rational margins for section 5. It then solves a different problem as a check on the derivation. In units $R=4\pi G=1$, set $k=0.001$, $C_s=1/6$, $\kappa=0.3$, $m^2=40$. Shoot from the centre to enforce $A(R)=w(R)=1$ and integrate the exterior using inverse radius, normalizing the lapse at infinity. Unlike (2), the following trial is a finite deformation of the **nonlinear** constraint.

Let $\tau$ be a small trial parameter, $c=1+\tau$. Use the dilation $r_{\rm new}=cr$, a scalar carried on that dilation with value $\varphi(r)+\tau g(r)$, and a label clock $y_{\rm new}=\tau Y$, where $g(r)=c_g\sqrt k/(1+r^2)$ and $Y=\sqrt k/4$. The actual first-order displacement and Eulerian scalar for (7) are $\xi=r$ on the ball and $f=g-rS$ on all space. The scalar has a $1/r$ tail. Its static form value is defined by cutting it off at increasing radius and taking the gradient-norm limit. We use this as a static energy test only.

For each deformation solve for $\mu_\tau$ as a function of the original radius with $F_\tau=1-2\mu_\tau/(cr)$. The logarithmic strain and dimensionless spring energy per label are
$$
 d_\tau=\sqrt k\left[3\log c+3\beta\tau g-\tfrac12\log(F_\tau/F)\right],
 \qquad H_\tau=C_s d_\tau^2/2-\kappa\tau Y d_\tau +m^2\tau^2Y^2/2 .
$$
Substitution of the conserved number density and clock calibration gives the interior equation

```math
 \frac{\mu_\tau'}{Kr^2}
 =\frac{k}{4}\left[c^3 A e^{4\beta\tau g}
       +\frac{3w}{c}(F_\tau/F)^{2/3}\right]
   +\sqrt{F_\tau}\,e^{\beta\tau g-\nu} H_\tau
   +\frac{c F_\tau}{2}(S+\tau g')^2 .
```

Only the final term remains outside. This calculation uses the actual shifted edge and no linearized pressure boundary condition on the trial data. We require the centre to be regular. Trials need not satisfy force balance.

Compare the second symmetric difference of $\mu_\tau(\infty)/K$ at steps $0.002$ and $0.001$, extrapolating out the leading step-squared error, with (7) divided by $4\pi$. At $\sigma=1/2$ and $c_g=1$, the calculated second variation in these units is about $0.00260750$. The surface part alone contributes $0.00002236$. Reversing the scalar trial amplitude gives about $0.00254465$ with a surface part of opposite sign. The check also covers $\sigma=0,1/80000,0.99$ and a grid refinement. See [numerical output](RadialEnergy.txt). Agreement is a diagnostic for the terms, signs and normalization. The stability proof uses no numerical solution of the radial equations.
