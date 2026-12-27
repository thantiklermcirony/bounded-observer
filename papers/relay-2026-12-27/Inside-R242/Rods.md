# What changes when the rods gravitate?

**Daniel John Murray · The Bounded Observer · R242 · Dynamical material and an observer-independent test**

[Guide](README.md) · [Independent checks](rods.py) · [Transcript](rods.txt)

A wave moves the grid used to measure it. Einstein's mixed equations require a change of the metric too. The material coordinate by itself is gauge dependent. There is still one physical degree of freedom per moving label. The local equation contains a mass term, yet on one exact expanding background its effect cancels. A gravitating clock changes that result again.

There is a way to test the remaining coupling without assuming that an asymptotic massless particle exists. Send two messages through each other. Reverse one of their internal directions while keeping their incoming intensities fixed. The spacetime and clock can remain identical in the two trials. **The speeds of waves in the grid can distinguish them.** The comparison in §4 works even if the receivers move differently. A second version uses curvature at a single event.

## 1 · Restore the missing metric components

Take signature $+---$, $\kappa=8\pi G>0$ and the curvature convention with $R_{\mu\nu}=\partial_\lambda\Gamma^\lambda_{\mu\nu}-\partial_\mu\Gamma^\lambda_{\lambda\nu}+\cdots$. Use the Einstein action $-R_4/(2\kappa)$ and the partial determinant matter action from R241. Write the metric on a unit-coordinate transverse torus as

```math
 ds^2=g_{ab}dy^a dy^b-A\,\delta_{ij}(dx^i+B^i_a dy^a)(dx^j+B^j_b dy^b),\quad
 g=D(dt^2-dz^2),\quad A=R^2,\quad D=e^{2\sigma}.
```

Here $R$ denotes a transverse length, $a,b$ as indices refer to $t,z$, and $i,j$ to the two material labels. Angular labels have unit winding $X^i=x^i+\chi^i(t,z)$. Use $x'^i=x^i+\lambda^i(t,z)$. Then $\chi'=\chi-\lambda$, $B'=B-d\lambda$, so $W=d\chi-B$ is observable in principle. The curvature $dW=-dB$ is a metric twist. Taking $B=0$ throughout before varying the metric drops an equation.

With dots denoting spacetime contractions, put $M_{ij}=-dX^i\cdot dX^j$, $C_{st}=d\psi_s\cdot d\psi_t$, $J_{is}=dX^i\cdot d\psi_s$. Use two signal fields $\psi_s(t,z)$, a canonical scalar clock $Y(t,z)$ and

$$
 \mathcal L=\tfrac12(dY)^2-\tfrac a2{\rm tr}M
 -\sqrt{\det M}\sqrt{\det(TI-C-\eta J^{\mathsf T}M^{-1}J)},
 \qquad a,T>0,\quad 0\le\eta\le1 .
$$

This is a specified action and symmetry class. The isotropic transverse metric describes the background. Its shape perturbations, $A,g,Y$ and the signals are even under simultaneous transverse and label inversion. $W$ is odd. They decouple at linear order about $W=0$. The vector analysis does not truncate the other fields at finite vector amplitude.

### The quadratic action

Using the horizontal coframe gives $M=I/A-W\cdot W^{\mathsf T}$ and $J=W\cdot d\psi^{\mathsf T}$. Let

$$
 V=\sqrt{\det(TI-C)},\qquad \gamma=g-d\psi\cdot d\psi/T
$$

where the last product sums signal components. Work on the connected branch $TI-C>0$. Varying both determinants and using the matrix inverse identity

$$
 \gamma^{ab}=g^{ab}+\nabla^a\psi^{\mathsf T}(TI-C)^{-1}\nabla^b\psi
$$

gives the following quadratic action per label, including gravity,

```math
 S_2=\int dt\,dz\,D\left[-\frac{Z}{4}F_{ab}F^{ab}
 +\frac A2 U^{ab} W_a W_b\right],
 \qquad F=dW,\qquad Z=\frac{A^2}{2\kappa},
```

$$
 U^{ab}=[a+(1-\eta)V]g^{ab}+\eta V\gamma^{ab}.
$$

For the gravitational coefficient one can set the connection values to zero at the point after differentiating the metric. The twist term in $R_4$ is $`A(dB)_{ab}(dB)^{ab}/4`$. The volume element is $DA$. [The script](rods.py) computes all Ricci components retaining arbitrary first and second derivatives of both connections, $A,D$. For example at that point $`R_{ti}=\partial_z[A^2(dB^i)_{tz}/D]/(2A)`$ and $R_{zi}$ has $\partial_t$ in place of $\partial_z$. This also fixes the sign independently of the reduced equations.

The underlying gauge mechanism has a [Stueckelberg precedent](https://arxiv.org/abs/hep-th/0304245). For context on gauge-invariant equations on warped products see [Kodama and Ishibashi](https://arxiv.org/abs/hep-th/0305147). Their vacuum black-hole assumptions are different. The winding source and its coupling here enter directly in the variation.

## 2 · What actually propagates

Write $L^{ab}=DAU^{ab}$, a matrix density. Define the invariant flux $\pi=ZF_{tz}/D$. Variation gives

$$
 L^{ta}W_a=-\pi_z,\qquad L^{za}W_a=\pi_t .
$$

The equation from varying $\chi$ is the divergence of these equations. The two components of $W$ are determined by $\pi$ whenever $\det L\ne0$. Inserting them into $F=dW$ gives

$$
 \boxed{\partial_a\left(\frac{L^{ab}}{-\det L}\partial_b\pi\right)+\frac D Z\pi=0 .}
$$

Conversely a solution reconstructed this way satisfies the vector equations, locally taking $\chi=0$ and $B=-W$. In particular imposing zero twist on an open set would force $W=0$. A freely propagating material translation with all mixed metric responses set to zero is generally inconsistent at finite $\kappa$. Global torus identifications are not needed for this local mode count.

## 3 · A balanced pair and a moving receiver

Take a smooth aligned solution of the signal, clock and Einstein equations. The quadratic action above leaves all such backgrounds unchanged for every $\eta$. In longitudinal coordinates $\alpha,\beta$ null for $\gamma$, the signal equation reduces to

$$
 \psi=F_+(\alpha)+F_-(\beta).
$$

Indeed its reduced action is $-T\sqrt{-\det\gamma}$. Write $u=t-z$, $v=t+z$, so $`g=Ddu\,dv`$. In a crossing with $u_\alpha,v_\beta>0$ define the slopes $\theta=v_\alpha/u_\alpha$ and $\phi=u_\beta/v_\beta$. Choose the regular two-beam region $`0<p=\theta\phi<1`$. The null constraints read

$$
 D\theta u_\alpha^2=|F_+'|^2/T,\qquad D\phi v_\beta^2=|F_-'|^2/T.
$$

A longitudinal boost balances the two slopes at $\sqrt p$. Define

$$
 c=\frac{1-\sqrt p}{1+\sqrt p},\qquad
 K=\frac{1+p}{1-p}=\frac{1/c+c}{2},\qquad
 S=\frac{2\sqrt p}{1-p}=\frac{1/c-c}{2}.
$$

Here $c$ is the signal speed in that frame. Let $b$ denote the calibrated inner product of the **unit** signal directions $F_+'/|F_+'|$ and $F_-'/|F_-'|$. This is an internal calibration, not a flat-space postulate about the metric. The Jacobian is $u_\alpha v_\beta(1-p)$ and

```math
 2\gamma_{\alpha\beta}=D u_\alpha v_\beta(1+p-2\sqrt p\,b).
```

It follows that $V=T\sqrt{\det\gamma/\det g}=T(K-Sb)$. In the orthonormal balanced frame $V\gamma^{ab}=\mathrm{diag}(T/c,-Tc)$. This also follows because the two characteristic directions have speeds $\pm c$ and the determinant of $V\gamma^{ab}$ in that frame is $-T^2$.

Consequently $U^{ab}=\mathrm{diag}(h_t,-h_z)$ with

$$
 h_t=a+(1-\eta)V+\eta T/c,\qquad
 h_z=a+(1-\eta)V+\eta Tc .
$$

Both are positive. The rod speed squared and the frequency relation with **coefficients held fixed** are

$$
 s=h_z/h_t,\qquad
 \omega^2=s k^2 + 2\kappa h_z/A .
$$

The speed is a characteristic statement about a wavefront, also on a changing background. The second term of the frequency relation need not be the physical spectral gap of that background. Section 5 gives an exact example. At $0<\eta\le1$ we have $`c^2<s<1`$ since $a>0$. For $\eta=0$ the rod is luminal and the rapidity comparison below is singular.

A longitudinally moving receiver can measure both signed wavefront velocities $v_+,v_-$ locally. They may even have the same sign. Define

$$
 \mathcal G=\frac{1-v_+v_-}{\sqrt{(1-v_+^2)(1-v_-^2)}}.
$$

This is the hyperbolic cosine of their rapidity difference. A common boost cancels. Substitution of the balanced velocities $\pm\sqrt s$ yields the main comparison,

```math
 \boxed{\mathcal G=\frac{1+s}{1-s}
 =\frac{a/T+K}{\eta S}-\frac{1-\eta}{\eta}\, b .}
```

## 4 · Two ways to test the same coupling

**Two settings, no curvature reconstruction.** Keep the incoming norms, material and geometry fixed across trials. The induced-coordinate constraints depend only on the norms. In fact the longitudinal metric, torus area and clock solve the same equations when $b$ is changed. In the null coordinates the required Ricci tensor is

```math
 \mathrm{Ric}=\kappa\left[
 dY^2+\frac{TD}{A(1-p)}(\theta\,du^2+\phi\,dv^2)
 +(a+TK)\big((dx^1)^2+(dx^2)^2\big)\right].
```

To verify the cancellation, the longitudinal signal source before multiplying by $\kappa$ is $(V/A)[g\gamma^{-1}g-\tfrac12{\rm tr}(\gamma^{-1}g)g]$ and the transverse coefficient is $a+V{\rm tr}(\gamma^{-1}g)/2$. Inverting $\gamma$ in the two null directions gives the displayed components. The mixed Einstein equations vanish on the background. The null constraints remain true after rotating either profile at fixed norm. These are comparisons of neighboring solutions, using infinitesimal probes to avoid changing the common background.

For settings $b_1>b_2$ with equal $p$ and measured $\mathcal G_1,\mathcal G_2$, subtracting cancels the unknown load, stress scale and material normalization,

$$
 \boxed{\eta=\left(1+\frac{\mathcal G_2-\mathcal G_1}{b_1-b_2}\right)^{-1}.}
$$

The receivers may have different longitudinal velocities. One must still match the loads across settings, for instance by matching the relative rapidity of the two signal wavefronts. Linear probes should approach the same event in each solution. The comparison does not require a common absolute time zero. If $b$ changes while the rods have a finite subluminal speed and $\mathcal G$ is constant, the formula would give $\eta=1$, which costs transverse signal stiffness. If the slope has the wrong sign the entire class $0<\eta\le1$ fails these tests.

**One setting with a curvature measurement.** Pick any longitudinal orthonormal time and space pair $e_0,e_z$, and let $l_\pm=e_0\pm e_z$. Subtract the clock source $`P=\mathrm{Ric}-\kappa\,dY\otimes dY`$. Set

$$
 C_{\rm sig}=\frac12\sqrt{P(l_+,l_+)P(l_-,l_-)},\qquad
 C_X=P(e_x,e_x),\qquad \rho=C_X/C_{\rm sig}
$$

for a unit transverse vector $e_x$. The fixed normalization $l_+\cdot l_-=2$ makes the product invariant under longitudinal boosts. The Ricci formula gives $C_{\rm sig}=\kappa TS/A$ and $C_X=\kappa(a+TK)/A$. Thus

$$
 \boxed{\rho=\eta\mathcal G+(1-\eta)b,\qquad
 \eta=\frac{\rho-b}{\mathcal G-b}.}
$$

Here $\rho>1$ and $\mathcal G\ge\rho$. The same coupling predicts $c_\perp^2=1-\eta$ in the blank, as shown below. Therefore a test that contains no fitted coupling is

$$
 \boxed{\rho=(1-c_\perp^2)\mathcal G+c_\perp^2 b .}
$$

This last version needs a calibrated clock subtraction, a transverse blank trial and the same constitutive coefficients throughout. Unknown matter stress could mimic a failure. No arbitrary rescaling of the light cone is permitted. With the coupling independently known and $\eta<1$, the same formula recovers $b$ even when the unperturbed geometry is blind to the directions.

**An example with a sign bit.** Take $a=T$, $\eta=1/2$, $c=1/2$. Set $b_1=1/2$ and reverse one direction to give $b_2=-1/2$. Both pairs are linearly independent. The predicted speed squares in the balanced frame are $9/13$ and $11/15$, giving $\mathcal G_1=11/2$, $\mathcal G_2=13/2$ while $\rho=3$ for both. If both squared speeds were measured within $0.002$ of those central values, and the loads and angles were matched exactly, monotonic endpoint propagation gives $0.47649<\eta<0.52587$. These errors are illustrative. The contrast vanishes for the original orthogonal sign comparison since reversing an orthogonal direction still gives $b=0$. A probe responding to the product of signs can itself become a record. This does not remove the need to store results for later questions.

## 5 · A mass term that expansion cancels exactly

Turn off the signals, keeping the material and the possibility of a clock. Let $H=a+T$ and $\Box_g$ act in the longitudinal metric. Now $U^{ab}=H g^{ab}$. The exact linearized equation is

```math
 \nabla_a(A^{-1}\nabla^a\pi)+2\kappa H\,\pi/A^2=0 .
```

A fixed-coefficient estimate would assign mass squared $2\kappa H/A$. This is already twice the transverse orthonormal Ricci component. Treating the geometry as constant on the inverse mass scale needs justification.

Write $q=\pi/R$, so the kinetic term for $q$ has constant normalization up to a factor $1/H$. The transverse Einstein equation is $\Box_g A=2\kappa H$. The exact equation becomes

$$
 \Box_g q+\left[\frac{2\kappa H}{R^2}
       +\frac{\Box_g R}{R}-\frac{2(\nabla R)^2}{R^2}\right]q=0,
 \qquad
 \boxed{\Box_g q-\frac{3m}{R^3}q=0,\quad
 m=R\big((\nabla R)^2-\kappa H\big).}
$$

Here $m$ is a signed geometric combination. The notation does not imply a positive particle mass. Its evolution follows from the base equation

```math
 \mathrm{Ric}(g)_{ab}-2R^{-1}\nabla_a\nabla_b R
 =\kappa\,\partial_aY\,\partial_bY .
```

In two dimensions $\mathrm{Ric}(g)$ is proportional to $g$. Taking the trace-free part, differentiating $m$ and using $R\Box_g R+(\nabla R)^2=\kappa H$ gives

```math
 \nabla_a m=-\kappa R^2
 \left[\partial_a Y\,\partial_bY-\tfrac12 g_{ab}(\nabla Y)^2\right]\nabla^b R .
```

With no clock, $m$ is constant. In particular

```math
 g=dt^2-dz^2,\qquad R=\sqrt{\kappa H}\,t,\qquad Y=\mathrm{constant},\qquad t>0
```

solves the full blank equations and has $m=0$. The physical canonical rod equation is **exactly massless**, despite the nonzero twist term and transverse curvature. The relation between this wave and local displacement contains derivatives of the changing radius. The solution has a past boundary at $t=0$. It does not supply a complete flat-space scattering experiment.

With a timelike gravitating clock the tensor in square brackets is invertible in the longitudinal plane. Then $m=0$ cannot hold on an open set, since that would require $\nabla R=0$ there, contrary to the transverse equation. A local massless approximation can still be accurate. An exact two-way decomposition $q=f(u)+h(v)$ for arbitrary profiles on an open region is lost. This does not imply that every possible asymptotic state is massive or that a varying potential produces an instability.

**A calculable clock effect.** In an expanding homogeneous solution let $y=R^2 Y_t$ be constant. The initial data and evolution used in [rods.py](rods.py) are

$$
 R(0)=R_t(0)=1,\qquad \sigma(0)=Y(0)=0,\qquad \kappa=H=1,\quad y=0.7 ,
$$

$$
 R_{tt}=\frac{\kappa H e^{2\sigma}-R_t^2}{R},\qquad
 2\sigma_t R_t=R_{tt}+\frac{\kappa y^2}{2R^3},\qquad
 m_t=-\frac{\kappa y^2 R_t}{2 e^{2\sigma} R^2}.
$$

The first two follow from transverse curvature and the null constraints. Differentiating them gives the remaining base equation. The potential starts at zero and becomes positive. At $t=0.75$ it is about $0.055393$ in these units. The script evolves the original and rescaled rod equations independently and checks the geometric expression against integrated $m$ at four resolutions.

## 6 · The cost of a flat, low-energy trial

At zero signal the quadratic signal action separates from both the material and metric perturbations. Expansion of the original action on the torus gives, for each component,

```math
 \tfrac12\int dt\,dz\,d^2x\left[
 \psi_t^2-\psi_z^2-D(1-\eta)|\nabla_x\psi|^2/R^2\right] .
```

This establishes the blank transverse speed $c_\perp=\sqrt{1-\eta}$ in physical units. On the exact $m=0$ expanding solution the first transverse harmonic at zero axial wave number satisfies

```math
 f''+\frac{(2\pi c_\perp)^2}{\kappa H\,t^2}f=0 .
```

If $(2\pi c_\perp)^2/(\kappa H)>1/4$, the two solutions are proportional to $\sqrt{t}\exp(\pm i\nu\log(t/t_0))$ with $\nu^2=(2\pi c_\perp)^2/(\kappa H)-1/4$. At equality they are $\sqrt t$ and $\sqrt t\log(t/t_0)$. Below it the exponents are real. This is another conditional spectral comparison, on a solution without the gravitating clock.

Consider an attempt to justify the short flat-sheet approximation and neglect of transverse modes at once. At the start of a train of $N$ axial oscillations of wave number $k>0$, define the ratio $b_0=kR/(2\pi c_\perp)$ to the instantaneous first transverse frequency scale. Assume $c_\perp>0$. The fractional growth $\delta_R$ of the radius over the train then obeys

```math
 \boxed{b_0\,\delta_R=\frac{N\sqrt{\kappa H}}{c_\perp}.}
```

Indeed $\Delta t=2\pi N/k$ and $R_t=\sqrt{\kappa H}$. Changing the size of the torus alone cannot make both numbers arbitrarily small at fixed parameters. Requiring both below a tolerance $\epsilon$ requires $`N\sqrt{\kappa H}<c_\perp\epsilon^2`$. This tests a particular justification of the reduction. It is not a proof that every transverse mode couples to an incoming axial state, or a scattering threshold for a nonstationary system.

## 7 · Consequences for the quantum test

The material has a measurable twist mode. Its dynamics depend on the geometry and clock. Treating it as an unconditionally available free translation or declaring that gravity removes it entirely would both miss physical possibilities. The two speed tests provide a route to estimating $\eta$ **before** committing to a model of scattering in the curved system. The curvature relation is exposed to falsification by simultaneous readings. A calibrated measurement still has to be built.

The calculation does not establish the quantum matching used by R241, derive a preferred value of $\eta$, or invalidate the conditional real-time bound. To use that bound on an actual gravitating observer one must specify supported preparation and readout of the physical mode, check passive normalization and timing on the same background, and establish the relevant response coefficients. The finite-window test remains available wherever those conditions can be supplied.
