# A clock, two records and a change of area

**Daniel John Murray · The Bounded Observer · R242 · Moving apparatus for the mixture law**

[Guide](README.md) · [Earlier partial determinant](Rods.md) · [Independent calculation](clock.py) · [Transcript](clock.txt)

The signal and the material now respond to expansion differently. In one self-gravitating experiment a receiver can infer the mixture from two finite records of a changing signal. It can check that inference independently using the speed of a wave across the apparatus. At constant strain that first test would be blind.

A separate comparison turns a hidden relative sign into a clock and curvature response. The old action of [Rods](Rods.md) put the contrast in the rod speeds. The new one moves it into the spacetime geometry. Combining those readings too early would make the two models appear to agree.

## 1 · What the new law assumes

Use the metric and units of Rods, with $D=e^{2\sigma}$, longitudinal metric $g=D(dt^2-dz^2)$, transverse area $A=R^2$ per unit label cell, $\kappa=8\pi G$, canonical clock $Y$ and positive $a,T$. For two material gradients and two signals use the matrices $M=-dX\cdot dX^{\mathsf T}$, $C=d\psi\cdot d\psi^{\mathsf T}$, $J=dX\cdot d\psi^{\mathsf T}$. Define

$$
 V(C)=\sqrt{\det(TI-C)},\quad b_M=\sqrt{\det M},\quad H=a+T,\quad
 0<\lambda<1,\quad\mu=1-\lambda.
$$

The matter action density per unit proper volume is

$$
 \mathcal L=\tfrac12(dY)^2-\tfrac a2{\rm tr}M-T b_M
 +\lambda[T-V(C)]+\mu b_M[T-V(C+J^{\mathsf T}M^{-1}J)] .
$$

At aligned data $X^i=x^i$, $J=0$, $b_M=1/A$ the reduced density per unit proper longitudinal area is

$$
 -H+B[T-V(C)]+\tfrac A2(dY)^2,\qquad
 B=\mu+\lambda A,\qquad \beta=\frac{\lambda A}{B}.
$$

The unit cell fixes the reference for $A=1$. Restoring another reference means using area in the corresponding units in the mixing ratio. In particular $\lambda$ and the local reading $\beta$ coincide only at unit area in the interior range.

## 2 · Blank trial with a gravitating clock

Set the background signals to constants. A small signal has longitudinal action $B(\nabla\psi)^2/2$ and transverse gradient term $-D\lambda|\nabla_x\psi|^2/2$ in the coordinate action. The projected term removes the transverse gradient of that branch. Thus the physical transverse speed squared is $\beta$. Measuring it at different strains tests

$$
 \frac{\beta}{1-\beta}=\frac{\lambda A}{\mu},\qquad
 \frac{d\beta}{d\log A}=\beta(1-\beta).
$$

The longitudinal equation is $\nabla_a(B\nabla^a\psi)=0$. For $W=\sqrt B$ the normalized signal $W\psi$ satisfies $(\Box_g+U_s)(W\psi)=0$ with $U_s=-\Box_g W/W$. The physical rod variable is the twist flux divided by $R$ as in Rods §5. Its equation still has $U_r=3[\kappa H-(\nabla R)^2]/A$. With $C_X=\mathrm{Ric}(e_x,e_x)=\kappa H/A$ for a unit transverse vector, and $\Box_g A=2\kappa H$, differentiation gives

$$
 U_s=-\frac{\lambda\kappa H}{B}
       +\frac{\lambda^2 A(\nabla R)^2}{B^2},\qquad
 \boxed{U_s+\frac{\beta^2}3 U_r=-\beta(1-\beta)C_X .}
$$

This holds on any such blank, including the clock stress. Both potentials cannot vanish at the same event in the interior range. In conformal coordinates the coefficient in the ordinary wave equation is $D U_s$ or $D U_r$. A negative potential on a changing background does not by itself establish an unstable mode. Nor is it a constant particle mass. The scalar equation involves the normalization of the signal. Comparing raw amplitudes to normalized rod amplitudes would give the wrong test.

## 3 · The full aligned stress and the moving material

On a crossing put $\gamma=g-d\psi^{\mathsf T}d\psi/T$ in longitudinal indices and write $V=V(C)$. The reduced signal currents are $`\sqrt{-g}\,B(V/T)\gamma^{ab}\partial_b\psi`$. They are divergence free on a solution. The determinant identity $V/T=\sqrt{-\det\gamma}/\sqrt{-\det g}$ shows that both signal polarizations have the same axial characteristic cone. Equivalently the principal symbol for a graph displacement along a longitudinal covector $k$ is the positive internal form $BV(TI-C)^{-1}$ times $\gamma^{ab}k_a k_b$. Derivatives of $B$ contribute at lower order. A changing $B$ generally prevents an arbitrary sum of independent profiles in the two induced null coordinates.

Subtract the canonical clock stress when forming the trace-reversed source, writing $`P=\mathrm{Ric}-\kappa\,dY\otimes dY`$. Direct variation gives

```math
 P_{ab}=\kappa\left\{\frac{BV}A
 \left[g\gamma^{-1}g-\tfrac12{\rm tr}(\gamma^{-1}g)g\right]_{ab}
 +\lambda(T-V)g_{ab}\right\},
```

```math
 P_{xx}=P_{ww}=\kappa[H+ B(V\,{\rm tr}(\gamma^{-1}g)/2-T)] .
```

In particular the longitudinal trace comes from varying the transverse area in $B$. One derivation first uses the matter stress with the clock removed. It has longitudinal entries $[(H-BT)g+B V g\gamma^{-1}g]/A$ and transverse coordinate entries $A\lambda(T-V)$. Trace reversal gives the displayed result. [The script](clock.py) checks it by varying four inverse metric entries before imposing isotropy in the balanced frame.

Restore the transverse metric connection and perturb each material translation as in [Rods §1](Rods.md). The quadratic vector action uses the same metric twist coefficient $A^2/(2\kappa)$. Its matter matrix is now

$$
 U^{ab}=(a+\lambda T)g^{ab}+\mu V\gamma^{ab}.
$$

Indeed the $\lambda$ signal term is independent of a transverse shift on longitudinal signals. The $\mu$ term is fully projected, with its $b_M$ variation included. The blank gives $U^{ab}=Hg^{ab}$.

### An independent reading of the same coupling

In a locally balanced orthonormal frame let $E,Z$ be the squared time and axial signal derivatives, orthogonal in the calibrated internal metric. Then $V=\sqrt{(T-E)(T+Z)}$ and the signal speed is $v=\sqrt{(T-E)/(T+Z)}$. For $`0<v<1`$ write

$$
 K=\frac{1/v+v}{2},\qquad S=\frac{1/v-v}{2},\qquad
 d=\frac{K-1}{S}=\frac{1-v}{1+v},\qquad b=\frac{K-V/T}{S}.
$$

The number $b$ is the internal directional cosine of the two signal derivatives along the induced null directions. Indeed those directions are proportional to $(1,\pm v)$, giving $b=(E-v^2 Z)/(E+v^2 Z)$. These are **local** directions even when the launches have evolved. Collinear data are allowed by continuity on the positive branch.

For the physical rod mode in this frame the characteristic speed squared is

$$
 s=\frac{a+\lambda T+\mu T v}{a+\lambda T+\mu T/v},\qquad
 \mathcal G=\frac{1+s}{1-s}=\frac{H}{\mu T S}+d .
$$

Here $V\gamma^{ab}=\mathrm{diag}(T/v,-Tv)$. The twist constraint and dual equation of Rods §2 apply with the new $U$. As in that paper, $\mathcal G$ equals the hyperbolic cosine of the difference between the two rod wavefront rapidities. The same procedure recovers the balanced signal speed $v$ from the two signal directions. This removes an unknown common longitudinal boost.

For longitudinal null vectors $l_\pm=e_0\pm e_z$ from any orthonormal frame, define the invariant readings

$$
 C_s=\tfrac12\sqrt{P(l_+,l_+)P(l_-,l_-)}=\kappa B T S/A,\quad
 C_X=P(e_x,e_x),\quad \Lambda=\tfrac12 g^{ab}P_{ab}.
$$

The aligned stress gives the two independent relations

$$
 \boxed{\rho=\frac{C_X}{C_s}=(1-\beta)\mathcal G+\beta d,\qquad
 \tau=\frac{\Lambda}{C_s}=\beta(b-d).}
$$

Thus $\beta=(\mathcal G-\rho)/(\mathcal G-d)$ can be inferred locally on a biased crossing and compared with a transverse blank wave at the same strain. For the old partial determinant, at equal local transverse speed squared, $\rho=(1-\beta)\mathcal G+\beta b$ and $\tau=0$. Both laws give the **same** rule for $\rho+\tau$. Measuring the two contributions separately is essential. A preparation with $b=d$ misses this difference.

These formulas use curvature and clock stress. The next two experiments use area histories instead.

## 4 · A nonlinear solution with an actual clock

In longitudinal conformal time $t$ use homogeneous $A,D,Y$ and signals $\psi_1=f(t)$, $\psi_2=kz$. This is a local lifted solution for angular signals. No quantization of $k$ along a compact longitudinal direction is assumed. Stress is homogeneous. The rod currents have no longitudinal part on the background. The scalar currents give constants $y=A Y'>0$, $p_0=B f'/v>0$ and

$$
 L=p_0^2/B^2,\quad v^2=\frac{TD}{TD+L+k^2},\quad
 f'=\frac{p_0 v}{B},\qquad b=\frac{L-k^2}{L+k^2}.
$$

Use $Q=A'>0$, $\Omega=\tfrac12\log D+\tfrac14\log A$. The transverse Einstein equation and the two equal null constraints give

$$
 Q'=2\kappa D[H+BT(K-1)],\qquad
 2Q\Omega'=Q'+\frac{\kappa y^2}{A}+2\kappa D B T S .
$$

These equations determine a smooth local solution at any positive initial $A,D,Q$. They include the feedback of both signal gradients on area and lapse. To verify the remaining Einstein equation differentiate the constraint. Use $L'=-2\lambda Q L/B$ and $V=v(T+k^2/D)$ to obtain

$$
 \Omega''=-Q'/(4A)-\kappa(Y')^2/2-D\Lambda .
$$

The off-diagonal equation vanishes by the orthogonality of the time and spatial signal derivatives. The calculation checks the differentiated identity symbolically.

## 5 · A finite experiment with no curvature fit

Use the clock $Y$ as the time parameter. A receiver comoving at fixed $z$ records the lift of $f$, the local axial wave speed $v$ and the area $A$. The exact current equations imply

```math
 \frac{df}{v}=\frac{p_0}{y}\frac{A}{1+\lambda(A-1)}\,dY .
```

Take two clock intervals $I,J$ with every area in $J$ higher than every area in $I$ apart from a possible shared endpoint. Divide the increase of $\int df/v$ on each interval by its clock duration. The ratio of later to earlier readings is

$$
 \boxed{\mathcal R=
 \frac{\langle A/[1+\lambda(A-1)]\rangle_J}
 {\langle A/[1+\lambda(A-1)]\rangle_I}.}
$$

Brackets mean averages in the physical scalar clock. Invert for $\lambda$ using the measured area history. The unknown constant $p_0/y$ cancels. The area history is itself produced by the trial, so a rival claiming the same readings must reproduce that history too.

For fixed positive areas the logarithmic derivative of each integrand with respect to $\lambda$ is $(1-A)/[1+\lambda(A-1)]$. Its derivative in $A$ is strictly negative. Each logarithmic derivative of an integral is a positive weighted average of those values. The later interval therefore has the smaller derivative. The ratio decreases strictly from $\langle A\rangle_J/\langle A\rangle_I$ to one. Every interior reading selects exactly one coupling within this model and these controls. Values outside the closed interval contradict the joint assumptions. At fixed strain all values give ratio one. Absolute calibration of the reference area is required for the numerical $\lambda$.

The test needs no division by tiny time steps. It does need calibrated signal directions, controlled spatial homogeneity, a stable area reference and comparable velocity and phase readings. One independent check uses the inferred $\lambda$ in the transverse speed at a chosen strain. A second uses the split curvature readings of §3. Fitting a ratio alone cannot establish that the model is correct.

## 6 · A separate prediction for a sign reversal

Match $A,Q,D,y$ and $L+k^2$ at a reference event. Change $L-k^2$ between trials to reverse the internal relative direction, so $\Delta b=b_1-b_2>0$. The coordinate currents $p_0,k$ are adjusted between trials. They are conserved in each trial. The metric values, first derivatives, $Q'$, $v$, clock rate, rod speeds and $C_s,C_X$ agree at the reference event. But $\Delta\Lambda=C_s\beta\Delta b$. This is the new feedback into geometry.

In particular $\Delta\Omega''=-D\Delta\Lambda$. From $v^{-2}=1+(L+k^2)/(DT)$,

```math
 \Delta K'=-\tfrac12(1-v^2)\frac{\lambda Q}B S\,\Delta b,
 \qquad \Delta A'''=-D Q(1-v^2)\Delta\Lambda .
```

The first three derivatives of $Y$ agree initially. Write subscripts $Y$ for derivatives taken with respect to that clock. The common area readings satisfy $`(\log A)_{YY}=A Q'/y^2=2C_X/(Y'^2/D)`$. Hence there is a dimensionless check with no arbitrary time origin or clock scale,

```math
 \boxed{\mathcal I=
 -\frac{2\Delta A_{YYY}}{(1-v^2)\Delta b\, A_Y(\log A)_{YY}}
 =\frac{\beta}{\rho},\qquad
 \beta=\frac{\mathcal I\,\mathcal G}{1+\mathcal I(\mathcal G-d)} .}
```

The local coefficients in this equation are evaluated before the histories diverge. With exactly matched inputs, positive $A_Y$ and nonzero $\Delta b$, the sign of the cubic difference is forced. Reversing one of two **orthogonal** internal signal derivatives along the induced null directions $(1,\pm v)$ leaves $b=0$, so that choice gives no such contrast. In the old model synchronized changes of orientation at fixed norms leave the entire geometry unchanged.

The derivative test is less forgiving of error than the two-window test. For the centered third derivative stencil on clock steps $h$ with weights $(-1,2,-2,1)/(2h^3)$ at offsets $(-2,-1,1,2)$, a worst-case error $\epsilon$ per area sample in each trial contributes at most $6\epsilon/h^3$ to the contrast. A bound $M_5$ on the absolute fifth derivative of the contrast contributes at most $17M_5 h^2/60$ by Taylor expansion. Preparation mismatch is a separate error source. Refining the time step need not improve a physical measurement.

## 7 · A synthetic example and its negative controls

Use $\kappa=a=T=1$, $\lambda=1/2$, $A=D=1$, $Q=2$, $y=0.4$ and $Y=0$ at the matched event. Take $L+k^2=3$ and $b=\pm1/2$, i.e. interchange $L=9/4$ and $k^2=3/4$. Then $v=1/2$, $d=1/3$, $C_s=3/4$, $\rho=3$, the rod speed squared is $7/10$ and $\mathcal G=17/3$. The two predicted longitudinal trace readings $\Lambda$ are $1/16$ and $-5/16$. For comparison the old law with the same local transverse speed gives zero in both, changing the rod speed squares to $9/13$ and $11/15$ for these directions.

The exact area contrast is $\Delta A_{YYY}=-8.7890625$. At clock step $1/32$ the stencil reports about $-15.095$, giving an inferred transverse speed squared around $0.6324$. That coarse test would be misleading. At $1/2048$ it gives about $-8.7903$ and $0.500035$.

For the positive setting alone the two halves of $0\le Y\le1/16$ give a finite signal ratio near $1.09008$ while the area ratio is about $1.20931$. At eight time steps the fitted coupling is $0.49992$. At 256 steps it is $0.49999992$. For that discretization with exact area samples, perturbing only the observed ratio by $\pm0.001$ gives approximately $[0.49513,0.50489]$. This interval omits model, integration and area errors. No experimental precision is claimed.

[Run the independent checks](clock.py) · [Numerical output](clock.txt)

The measurement identifies a parameter conditionally. The family of coupled solutions exists for every interior value. These arguments do not force a universal numerical coupling, assume an available quantum scattering state, or derive the gravitational law used in the test.
