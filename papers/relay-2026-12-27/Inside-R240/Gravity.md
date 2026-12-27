# How much area does a crossing require?

**Daniel John Murray · The Bounded Observer · R240 · Classical field calculation for review**

[Guide](README.md) · [Symbolic and numerical checks](gravity.py) · [Transcript](gravity.txt)

Two signals pass through one another and each completes a turn. In this model the largest simultaneous signal strength compatible with the stipulated local cone test is also a bound on an observable combination of four areas. The geometry is sourced by the messages, transverse material and a local clock. A deformation that stretches one transverse axis further than the other reveals a parameter hidden from the entire isotropic solution.

## 1 · Covariant model

Use $8\pi G=c=1$, signature $+---$, longitudinal null coordinates $u=t-z$, $v=t+z$ and transverse material coordinates $x,w$. The diagonal transverse form is a symmetry restriction. Take

```math
 ds^2=e^{2\sigma}du\,dv-A(e^P dx^2+e^{-P}dw^2),\qquad A>0 .
```

Here $A$ is the physical area per unit transverse label square and $P$ its logarithmic shape variable. The unit square can be an actual compact torus if the two transverse fields are periodic labels with unit winding, or part of a planar patch. Use $g_{uv}=e^{2\sigma}/2$. Define $M^{IJ}=-\nabla X^I\cdot\nabla X^J$, $b=\sqrt{\det M}$ and $Q=\sum_s f_s^2\nabla\theta_s\cdot\nabla\theta_s$. Use a timelike scalar clock $Y$ and the matter Lagrangian per proper volume

```math
 \mathcal L=\tfrac12(\nabla Y)^2-\tfrac a2\,{\rm tr}\, M-T b\sqrt{1-Q/T},\qquad a,T>0 .
```

The independent rod fields take the values $X^1=x,X^2=w$ on the solution. The two angular fields are $\theta_+(u),\theta_-(v)$. Write $F(u)=(f_+\theta_+')^2$ and $G(v)=(f_-\theta_-')^2$. Each has null gradient, so $Q=0$. The derivatives of the last term with respect to $Q,b$ are then $b/2,-T$. One must retain both derivatives when varying.

The rod eigenvalues $m_1=e^{-P}/A,m_2=e^P/A$ give $b=1/A$. In the reduced signal equations the factor $A$ from volume cancels $b$ and the longitudinal conformal factors cancel too. Both profiles are arbitrary solutions. The rod currents have only transverse components independent of the transverse coordinates, hence vanishing divergence. The clock obeys the ordinary massless scalar equation.

The same clock realizes a stiff material current. In the first-order observer of R239 take $`\phi=\sqrt{2e}\,Y`$ and $J=\nabla Y/\sqrt{2e}$ with $e>0$. The density is $j=\sqrt{-g}J$. Then $2e J^\flat=d\phi$ and the trace-reversed fluid stress equals $dY^2$. This is an alternative description of a single contribution. A copy driven by $Y$ is possible in the invariant real sector of that observer. In brief, two real pairs $v_0,w_0$ represent the internal state $Z=S\otimes v_0-iS'\otimes w_0$ for orthogonal states $S,S'$. The signal generator interchanges $S,S'$ and the copy rotates $w_0$ alone. Both Hamiltonian expectations vanish, as does $Z^\dagger dZ$ at unit norm. Thus the memory adds no source terms there. This uses degenerate internal levels. It does not prove that a general excited apparatus has zero stress.

## 2 · Einstein equations with dynamical area

For any spectral rod energy $\rho(m_1,m_2)$ at zero signal contraction, write $\rho_i=\partial_{m_i}\rho$ and $D=\sum_i m_i\rho_i-\rho$. Its trace-reversed source is $`2\sum_i \rho_i\,dX^i\otimes dX^i+Dg`$ in the aligned eigenbasis. For this model $\rho=a(m_1+m_2)/2+T\sqrt{m_1m_2}$ is homogeneous of degree one, so $D=0$. The desired Ricci tensor is

```math
 {\rm Ric}=dY^2+(F\,du^2+G\,dv^2)/A+
               (a+T e^P)dx^2+(a+T e^{-P})dw^2 .
```

In particular, prescribing $A=t$ as in a source-free transverse block would contradict the transverse equations.

Set $\Omega=\sigma+\log(A)/4$ and

```math
 K=\tfrac12 e^{2\Omega}\sqrt A\,\rho
   =\tfrac12 e^{2\sigma}(a\cosh P+T).
```

Subscripts $A,P$ on $K$ mean partial derivatives at fixed other arguments including $\Omega$. The evolution system is

```math
 \begin{aligned}
 A_{uv}&=K,\\
 P_{uv}&=-\frac{A_uP_v+A_vP_u}{2A}-\frac{K_P}{A},\\
 Y_{uv}&=-\frac{A_uY_v+A_vY_u}{2A},\\
 \Omega_{uv}&=\frac{K_A}{2}-\frac{P_uP_v}{4}-\frac{Y_uY_v}{2}.
 \end{aligned}
```

In the displayed square-root model $K_A=-K/(2A)$. The two null constraints are

$$
 C_u=A_{uu}-2\Omega_u A_u+A(P_u^2/2+Y_u^2)+F=0,\qquad
 C_v=A_{vv}-2\Omega_v A_v+A(P_v^2/2+Y_v^2)+G=0 .
$$

For example the two transverse Ricci components divided by $2e^{\pm P-2\sigma}$ are $A_{uv}\pm[A P_{uv}+(A_uP_v+A_vP_u)/2]$. The $uv$ component is $-2\sigma_{uv}-A_{uv}/A+A_uA_v/(2A^2)-P_uP_v/2$. They give the displayed equations. Differentiating the constraints and using $K_\Omega=2K$ gives $\partial_v C_u=\partial_u C_v=0$. The initial constraints propagate. [The check](gravity.py) constructs the connection and verifies all sixteen Ricci components directly.

## 3 · A nonlinear diamond containing the entire experiment

Here is an explicit finite existence region, including arbitrary independent signs and arbitrary profiles under the stated energy budget. Set $a=1,T=1/2$ and $0\le u,v\le1/4$. On either incoming axis use the coordinate $s$ along it. Set $\Omega=0$, $P=p s$, $Y=c s$, $A(0)=1$, $A'(0)=0.15$ and

$$
 A''+(p^2/2+c^2)A=-F(s)
$$

on the $u$ axis, replacing $F$ by $G$ on the other. Use $|p|\le0.08$, $0.20\le c\le0.22$ and nonnegative smooth inputs each of integral at most $0.01$. The same bounds work for piecewise smooth inputs with continuous first derivatives. The area on each axis increases, with $1\le A\le1.0375$ and $`0.126<A'\le0.15`$. Indeed up to a first loss of increase the decrease of $A'$ is at most $0.0516(1.0375)/4+0.01<0.024$.

For clarity, write $U=(A,P,Y,\Omega)$ and $U_{uv}=H(U,U_u,U_v)$. On a small rectangle from the corner use the axis sum minus corner value plus the double integral of $H$. Evolve both first derivatives by the corresponding single integrals. The map on continuous triples is a contraction on a bounded ball for sufficiently short sides since $H$ is locally Lipschitz at $A>0$. Its fixed point has the specified derivatives. Smoothness to the needed order follows by differentiating the integral equations. The pure second derivatives obey linear transport equations once the mixed derivative is known. A bounded solution with $A$ bounded away from zero extends by the same construction on adjoining small rectangles.

To see the whole diamond, test the bounds

```math
 1\le A\le1.2,\quad 0<A_i\le0.38,\quad
 |P|\le0.06,\quad |P_i|\le0.12,\quad
 |\Omega|\le0.025,\quad 0<Y_i\le0.25,\quad i=u,v.
```

They imply $`0<K<0.79`$, $|K_P/A|<0.032$, $|P_{uv}|<0.078$, $-0.095\le Y_{uv}\le0$ and $|\Omega_{uv}|<0.233$. Integration improves the bounds to

```math
 1\le A<1.125,\quad 0.126<A_i<0.348,\quad
 |P_i|\le0.0995,\quad |P|<0.045,\quad
 |\Omega|<0.015,\quad 0.176<Y_i\le0.22 .
```

The lower bound on $A$ follows from the positive derivatives. Continuation proves these inequalities throughout. In particular the clock is everywhere future timelike. The largest signal slopes are limited separately below. The energy budget alone gives no pointwise slope bound.

**Complete pulses and an actual station.** Use $F=G$ and matching axis slopes, with equal absolute shapes and arbitrary signs. By uniqueness the metric and clock are reflection symmetric. The material station at $u=v=s$ therefore stays there and is geodesic. Use the spacelike initial arc $uv=(1/32)^2$ inside the rectangle. The two pulses, supported in their own null arguments from $1/16$ to $3/16$, are disjoint on this arc and lie on opposite sides of the station. This arc includes the initial data of both complete pulses. Prepare the memory there. The incoming axis construction supplies the gravitational and clock data on the arc.

The clock satisfies $2cs-0.095s^2\le Y(s,s)\le2cs$. Thus it reads at most $0.0825$ at the latest signal exit and exceeds $0.094$ at the final corner. A copy rising smoothly through angle $\pi/2$ between clock readings $0.084$ and $0.092$ works for all these initial rates and shears. The signal rotation angle at the station is $(\Delta\theta_++\Delta\theta_-)/8$. For turns of signs $m_s=\pm1$ the stored population is $\sin^2(\pi(m_++m_-)/4)=(1+m_+m_-)/2$. Geometry and clock are identical for all four choices. A prepared local mechanism can distinguish them.

For a numerical example take $f_s=0.00025$ and a signed full turn with fractional profile $10r^3-15r^4+6r^5$ for $r=8(s-1/16)$ clipped to $[0,1]$. Its largest angular slope is $30\pi$ and $`\int F=(2\pi f_s)^2(10/7)\,8<0.000029`$. The bounds above give $e^{-\sigma}|f_s\theta_s'|<0.025$. Both streams together lie far inside the threshold in section 4. This example pays for the large margin by choosing small kinetic radii.

## 4 · From the local signal threshold to an area inequality

For each pulse set $X_\pm^{\rm sig}=f_\pm\theta_\pm$. These are lifted signal distances, distinct from the rod labels $X^1,X^2$. In the orthonormal longitudinal frame the absolute null amplitudes are $e^{-\sigma}\sqrt F,e^{-\sigma}\sqrt G$. A longitudinal boost rescales them reciprocally. When both are positive their squared sum in the equal-amplitude frame is

$$
 S=2e^{-2\sigma}\sqrt{FG}.
$$

The result below assumes the strict local condition $`S<T`$ from the characteristic test of the square-root model. On singly occupied portions the product is zero and no equal-amplitude frame is required. A condition on the principal part alone cannot exclude all longer-time disturbances.

For any null rectangle $[u_0,u_1]\times[v_0,v_1]$ define its longitudinal spacetime area $\mathcal E=\int d\mu$ with $`d\mu=e^{2\sigma}du\,dv/2`$, and define the four-corner difference

$$
 \mathcal D=A(u_1,v_1)-A(u_1,v_0)-A(u_0,v_1)+A(u_0,v_0).
$$

Let $`L_+=\int\sqrt F\,du`$, $`L_-=\int\sqrt G\,dv`$ be the total variations of the lifted marks. Separability and the area Einstein equation give exact identities

```math
 \begin{aligned}
 T\mathcal E-L_+L_- &=\int(T-S)\,d\mu ,\\
 \mathcal D-(1+a/T)L_+L_- &=
 (1+a/T)\int(T-S)\,d\mu + a\int(\cosh P-1)\,d\mu .
 \end{aligned}
```

For the broader class $`-a\,{\rm tr}\,M/2-bV(Q)`$ in [Selection](Selection.md), these identities on the null solutions are unchanged. The axial test in the equal-amplitude frame requires $`S<T_*=-1/(4V''(0))`$ for two nonzero streams. The null-cone condition implies $`T_*\le T`$. Thus the bounds below apply throughout that class whenever the two tests hold. For a stricter axial ceiling one can strengthen the integrated bounds to $`\mathcal E>L_+L_-/T_*`$ and $`\mathcal D>(a+T)L_+L_-/T_*`$ by integrating $`S<T_*`$ directly.

The two nonnegative contributions are unused local signal capacity and transverse deformation. For two complete one-turn marks,

$$
 \boxed{T\mathcal E>4\pi^2 f_+f_-,\qquad
 \mathcal D>(1+a/T)4\pi^2 f_+f_-.}
$$

Both inequalities are invariant under independent increasing reparametrizations of $u,v$. The four transverse areas refer to fixed material units. They are distinct from the spacetime area $\mathcal E$. In particular making the two messages traverse their turns at different coordinate times at one station cannot eliminate the bound on the rectangle where the pulses cross. An observer confined to a single line would need other stations or other information to reconstruct the four areas.

### Sharpness in the unrestricted preparation class

Fix $a,T,f_\pm>0$. Take $P=0$ and a square of side $L$ with $L^2/2$ slightly larger than $4\pi^2 f_+f_-/T$. Choose smooth monotone full turns with speeds nearly constant except on short end ramps. By making the ramps sufficiently short one gets $2\sqrt{FG}<(1-\delta)T$ uniformly for some $\delta>0$. The following limit keeps this strict margin before taking it to zero.

At the corner set $A=N$ large. Set $\Omega=(\log N)/4$ on both axes, $Y(s)=s/N$ there and use an initial area slope on each exceeding the respective total signal energy by one. The two axis constraints give $A=N+O(1)$, $A_i=O(1)$ for fixed $L$ and fixed profiles. These bounds persist on the square. To verify this, first allow $N/2\le A\le 2N$, $|\Omega-(\log N)/4|\le1$, $|Y_i|\le2/N$. Then $P=0$ identically, $K=O(1)$ and hence $A_i=O(1)$, $A=N+O(1)$. The mixed equations give $Y_i=1/N+O(N^{-2})$ and $\Omega=(\log N)/4+O(N^{-1})$ by integration. They improve the trial bounds for sufficiently large $N$. Thus the clock remains timelike, $\sigma=O(N^{-1})$, and the threshold still holds. The two geometric quantities approach $L^2/2$ and $(a+T)L^2/2$ respectively. Finally let $L^2/2$ decrease to the stated infimum. The bound is sharp for the local threshold and field equations when arbitrarily large initial areas and arbitrarily small clock rates are allowed. This is not a uniform engineering claim with fixed clock precision or a lower bound on rod gradients.

### A separate focusing test

Fix $v$ and let $\lambda$ be an affine parameter along its null geodesic at fixed transverse labels. Write dots for affine derivatives and $r=\sqrt A$. The $u$ constraint is equivalent to

$$
 -2\ddot r = r(\dot P^2/2+\dot Y^2)+
                   \frac{1}{r}\left(\frac{dX_+^{\rm sig}}{d\lambda}\right)^2.
$$

Indeed $du/d\lambda$ is proportional to $e^{-2\sigma}$ and the $A_u^2$ terms cancel. Cauchy–Schwarz gives the additional inequality

```math
 \left(\int r\,d\lambda\right)
 \left[2(\dot r_0-\dot r_1)-\int r(\dot P^2/2+\dot Y^2)\,d\lambda\right]
 \ge L_+^2 .
```

The other direction is identical. The product is unchanged by affine rescaling. This test applies even to a single signal. It separates focusing caused by the two measured background rates from that needed to carry the mark.

## 5 · Can the observer see the capacity without seeing the mark?

Yes, conditionally. Let the time axis of an orthonormal frame be the clock flow and the transverse directions be the calibrated rod axes. Denote the measured transverse Ricci components by $R_x,R_w$. The field equations give

$$
 R_x=(T+a e^{-P})/A,\qquad R_w=(T+a e^P)/A.
$$

In the clock frame the clock contributes only to the time-time component. The two null intensities in that frame are reciprocal boost rescalings of $e^{-2\sigma}F/A,e^{-2\sigma}G/A$. Their sum is $R_{\hat z\hat z}$ and their signed difference is $R_{\hat 0\hat z}$. Eliminating both and then eliminating $a$ yields, for $P\ne0$,

$$
 \boxed{\frac S A=\sqrt{R_{\hat z\hat z}^2-R_{\hat 0\hat z}^2},\qquad
        \frac T A=\frac{e^P R_x-e^{-P}R_w}{2\sinh P}.}
$$

Thus a comoving observer with tidal data sufficient for these Ricci components and a transverse shape calibration can compare the two sides in local units. No pulse sign, clock speed or absolute transverse area appears in the comparison. If the two transverse Ricci readings each have error at most $\epsilon$ and $P$ is exact, the second estimate has worst error $\epsilon|\coth P|$. The first estimate is also ill-conditioned near a single occupied direction. Extra matter, a different constitutive function, an uncalibrated shape or unknown observer velocity can spoil this inference.

The two directions of inference can be combined. The clock frame and the frame equalizing the two signal amplitudes need not agree. In the latter, the slower axial signal mode of [Selection](Selection.md) has $`c_\parallel^2=(T_*-S)/(T_*+S)`$. Define $C=\sqrt{R_{\hat z\hat z}^2-R_{\hat 0\hat z}^2}$ in the clock frame and $H=(e^P R_x-e^{-P}R_w)/(2\sinh P)$. On the overlapping pulses the broader causal class therefore predicts

```math
 \frac{1-c_\parallel^2}{1+c_\parallel^2}=\frac S{T_*}\ \ge\ \frac{C}{H}.
```

The square root saturates this test. Other laws can saturate it at $Q=0$ too. The slower mode and transverse curvature contribute independent information. At zero shape a speed measurement would supply $`T_*/A`$ from $S/A$ if $S>0$, while curvature alone does not generally fix it.

**A parameter can be hidden for the entire experiment.** At $P=0$ with zero initial shape slopes, $K$ depends on $a+T$ alone and the shape stays zero. For example $(a,T)=(1,1/2)$ and $(5/4,1/4)$ yield identical on-solution geometry, signals, clock and flag for the small experiment, although their thresholds differ by a factor of two. The anisotropic test resolves the two coefficients. Even that cannot recover a general function of $Q$ from histories on $Q=0$. Different laws agreeing in value and first derivative there can have different second derivatives and different propagation of perturbations.

## 6 · Reproduction and scope

Run **python -B gravity.py** with SymPy and NumPy. [The saved output](gravity.txt) checks the symbolic equations, affine focusing and curvature inference, then solves the characteristic integral equations on four grids. The calculation uses iterated trapezoidal integrals with explicit axis data and an independently differenced residual for both constraints. The peak residual falls from about $1.74\times10^{-5}$ to $2.78\times10^{-7}$. The sign-independent geometric identities are checked by separate quadratures. A separate run takes the canonical rod geometry at $T=0$ with the same null signal source, without taking the square-root theory to that singular parameter. The final sequence narrows the end ramps and increases the initial area. The four-corner difference decreases from 1.562 to 1.063 times its lower bound while the peak load rises from 83.6% to 97.0% of capacity.

The finite diamond and area inequalities are analytical results. This analysis uses an exact symmetry sector with a specified Lagrangian, Einstein gravity, independent signal fields and special detector preparation. It does not establish a quantum spacetime theory, full nonlinear stability against arbitrary transverse perturbations or an empirical value for any of these parameters.

