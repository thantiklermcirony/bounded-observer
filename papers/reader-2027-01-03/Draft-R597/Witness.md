# Three local optical readings separate the gas from the reader

**R597 · A finite-amplitude launch inverse and a finite-wavelength curvature witness**

[Rational check](witness.py) · [Transcript](witness.txt) · [Reader law](../Draft-R595/Material.md) · [Gas](../Draft-R594/Signal.md) · [Homogeneous Hamiltonian](../Draft-R596/Canonical.md)

The reader can disturb the geometry and mimic part of the signal it is meant to observe. In one calibrated family we can undo this ambiguity at launch. Two numbers describing the tidal forces on light and one rate of change recover the signed gas bias even with unknown, spatially varying reader density and level population. Above the density cutoff they also recover the local mean level. A separate calculation shows when a varying reader pressure first makes the two opposite directions of light respond differently.

These are properties of classical Einstein evolution with the R595 material law. A local curvature measurement and its time derivative are assumed accessible. The calculation supplies neither a finite-resolution device for estimating that derivative nor a quantum decoherence rate.

## 1. A family with exactly satisfied constraints

Use signature $+---$ and the Riemann convention $`R^\alpha{}_{\beta\mu\nu}=\partial_\mu\Gamma^\alpha_{\nu\beta}-\partial_\nu\Gamma^\alpha_{\mu\beta}+\cdots`$. Use the R594 gas and radiation in their original initial states. Write
$$
 H=9/8,\quad s=3/4,\quad k=2,\quad b=45/64,\quad \kappa=1/3,\quad
 m=999/1024,\quad c=3/8 .
$$
Keep the flat initial metric. Take the transverse expansion rates $B_1=H+s,\ B_2=H-s$ in the rotating frame and the axial expansion $C=B_3$. The rest reader has density ratio $D(z)$, mean $a(z)$, energy density $\rho$ and pressure $p$ given by

```math
 \rho=D[m+a(D-c)_+^2],\qquad p=2aD^2(D-c)_+ .
```

Here $\rho,p$ refer **only to the reader**. For concreteness allow $`0<D\le5/4`$, $0\le a\le1/8$ with smooth profiles locally away from the cutoff. Reader number labels must implement the chosen initial density. A redistribution of a fixed population on the original torus requires fixed integrated number. The local identities hold pointwise and do not promise arbitrary global profiles at fixed number.

The initial total energy is $8+b+\rho$. The scalar constraint gives
$$
 H^2-s^2+2HC=\kappa(8+b+\rho),\qquad
 C=H+\frac{\kappa}{2H}(\rho-1).
$$
This is exact. In Cartesian coordinates the transverse block rotates with $z$, its trace is constant and the mixed axial components vanish. The only new derivative in the momentum constraint is $\partial_z C-\partial_z C=0$. The total momentum remains zero. No compensation in the gas is required.

Use freely falling observers launched normally to this preparation surface with proper time $t$. They are defined by the preparation, and need not track an accelerated fluid thereafter. The surface can be recognized locally by the initial value of the invariant number density of the massive gas, whose normal derivative initially equals minus the expansion times that density. Label observers by their initial position. Choose $e_3$ along the axis and $e_1,e_2$ in descending order of transverse expansion, with an oriented orthonormal frame and $n$ the observer velocity. Quantities measured at this fixed preparation and elapsed time are independent of spacetime coordinate choices.

## 2. The inverse

Normalize the axial null directions by $\ell_\pm=(n\pm e_3)/\sqrt2$. For each light pencil let
$$
 Q_\pm=\tfrac12[R(\ell_\pm,e_1,\ell_\pm,e_1)-R(\ell_\pm,e_2,\ell_\pm,e_2)],
 \qquad E=(Q_++Q_-)/2 .
$$
The other measurement is $N=\mathrm{Ric}(\ell_\pm,\ell_\pm)$ at launch, the negative sum of the two axial optical tidal entries in this convention. Both signs give the same $N$ initially. The trace-free difference in $Q_\pm$ cancels the Ricci terms. Its even part $E$ is the transverse half-difference of the electric Weyl tensor by trace freedom. The third number is $\dot E$ at launch, the derivative in the freely falling observer's time with the directions defined anew by the same rule. It is not a derivative along one light ray.

With $d=E+27/32$ and $u=N-799/384$, the result is

```math
 \rho=1-9d,\qquad p=5/64+6u+9d,\qquad
 \boxed{\,\dot E+4017/512+(27/4)d-(8/3)d^2-(3/4)u=(2/3)\beta\,}.
```

The last line works for the entire continuous range $-1\le\beta\le1$ of the calibrated family. No choice among the six labels is used to obtain the inverse.

The material law then gives
$$
 D=\frac{2\rho-p+\sqrt{(2\rho-p)^2+8mpc}}{4m},\qquad
 a=\frac{p}{2D^2(D-c)}\quad(D>c).
$$
Indeed $2mD^2+(p-2\rho)D-pc=0$ has exactly one positive root. At or below $c$ the energy and pressure lose dependence on $a$ and this inverse for $a$ fails. Near that boundary a small pressure error can dominate the answer for $a$. Even away from it the recovered mean cannot identify an entire internal quantum state.

For the six choices of R595 the minimum spacing on the right side of the boxed equation is $1/9$. The stated material range gives $|d|<1/8$. If each of $E,N,\dot E$ has absolute error at most $1/200$ in its respective model units, the left side changes by at most
$$
 \frac1{200}\left(1+\frac{27}4+\frac83\left(\frac14+\frac1{200}\right)+\frac34\right)
 =\frac{459}{10000}<\frac1{18}.
$$
Nearest-label decoding therefore succeeds. This includes any derivative-estimation error in the budget. It does not establish how to meet the budget with short light paths.

## 3. Why the inverse works

In synchronous coordinates let the spatial metric be $`G_{AB}(t,z)\,dx^A dx^B+B(t,z)^2\,dz^2`$ with two translational directions. Write
$$
 e=B^{-1}\partial_z,\quad K=\tfrac12 G^{-1}\dot G,\quad
 L=\tfrac12 G^{-1} eG,\quad b_T=\mathrm{tr}K,\quad U=\mathrm{tr}L,\quad C=\dot B/B.
$$
Here $b_T$ is an expansion, distinct from the beam energy $b$. Let $S,T$ be the traceless parts of $K,L$, respectively. Put $\sigma=(\mathrm{tr}S^2/2)^{1/2}$, equal to $s$ at launch, and $\theta=b_T+C$. The subscript $+$ on a spatial tensor below means its half-difference in the instantaneous transverse shear eigenframe. Let $\Pi_+$ be that difference for the total pressure. The spatial Ricci endomorphism on the plane is $r_T=-eL-U L$. This follows from the spatial connection $`\Gamma^A_{zB}=B L^A{}_B`$, $`\Gamma^z_{AB}=-(GL)_{AB}/B`$, $\Gamma^z_{zz}=\partial_z\log B$.

Project the expansion equation and the normal curvature identity $`R_{0i0j}=(\dot K+K^2)_{ij}`$ in an instantaneous orthonormal basis on the transverse plane. The identity uses the derivative of the mixed matrix in the coordinate basis before projection. With $`r_+=(r_T)_+`$ these give
$$
 \dot\sigma=-\theta\sigma-r_++\kappa\Pi_+,\qquad
 E=\dot\sigma+b_T\sigma-\kappa\Pi_+/2=-C\sigma-r_++\kappa\Pi_+/2.
$$
The Weyl subtraction uses $`\mathrm{Ric}_+=\kappa\Pi_+`$. At launch $r_T=0$ and $\Pi_+=0$, so $E=-Cs$. The null trace gives $N=\kappa(10+2b+\rho+p)/2$. This proves the first two relations.

At launch the transverse expansion matrix is $H I$ plus a traceless matrix of amplitude $s$ rotating at angle $2kz$. Since $L=0$ and $\dot L=eK$ initially, $\dot r_+=4k^2s$. The reader remains isotropic on the transverse plane under axial acceleration and the axial rays have zero transverse pressure. For the massive gas each initial momentum has squared components one, energy two and common energy derivative $-\theta/2$. The difference of squared transverse momenta has derivative $`2k\,p_1p_2p_3`$, and the inverse metric contributes $-4s$. Common changes in the density factor multiply a vanishing difference. Summing with the eight weights gives $\dot\Pi_+=2k\beta-4s$, also obtained in [R595](../Draft-R595/Reach.md). The collapse to this formula uses the specified gas pattern.

Finally $\dot C=-\theta C+\kappa[3+b+(\rho-p)/2]$ at launch. Differentiation yields

```math
 \dot E=s\{2(2H+C)C-4k^2-\kappa[5+b+(\rho-p)/2]\}+\kappa k\beta.
```

Substitution gives the boxed equation. If the twist is removed, the coefficient of $\beta$ vanishes. Changing the initial transverse geometry, the matter composition, or the calibration can also invalidate the inverse.

## 4. A curvature signature that needs a spatial gradient

The odd part $M=(Q_+-Q_-)/2$ is the $12$ magnetic Weyl component in the observer's frame with the sign specified by this definition. Spatial Codazzi gives

```math
 M=\tfrac12[(\nabla_3 K^{(3)})_{11}-(\nabla_1 K^{(3)})_{31}
             -(\nabla_3 K^{(3)})_{22}+(\nabla_2 K^{(3)})_{32}]
 =e\sigma+\tfrac{U}{2}\sigma+
   (b_T/2-C)\frac{\mathrm{tr}(S T)}{2\sigma},
```

where $K^{(3)}$ denotes the full spatial expansion. In the eigenframe $`(\nabla_i K^{(3)})_{3i}=(C-B_i)L_{ii}`$ for $i=1,2$. The homogeneous twisted background has $e\sigma=U=\mathrm{tr}(ST)=0$ because $K$ is diagonal and $L$ is off-diagonal in the rotating basis. The first variation of $M$ is therefore immune to a coordinate relabeling of that background. Changing the physical observer congruence would be a different experiment.

At any of the launches of section 1, $M(0)=0$ and

```math
 \dot M(0)=-s\,\partial_z C .
```

Indeed $\dot U=e b_T=0$ and $\mathrm{tr}(S\dot T)=\mathrm{tr}(S eS)=0$ at launch. A change $\delta a=A(z)$ at fixed $D=1$ gives $\delta C=25 A/432$ about the R595 launch. Consequently

```math
 \delta M(t,z)=-\frac{25}{576}\,\partial_z A\,t+O(t^2).
```

To isolate pressure, instead keep $\rho=1$ exactly at launch and change $D$ together with $a$. All metric and expansion data now agree with the central experiment. Let $\Delta p=p-5/64$ and $q=-\kappa\Delta p/2$. The changed initial expansion derivatives in **all three** directions equal $q$. Thus the change in $\dot\theta$ is $3q$, the change in $\dot\sigma$ vanishes and the change in $\ddot\sigma$ is $-3s q$. Neither $\dot r_+$ nor $\dot\Pi_+$ changes. From $\partial_t U=e b_T-CU$, the change in $\ddot U$ is $2\partial_z q$. The last product in the expression for $M$ has both factors and the derivative of its second factor zero at launch. Hence

```math
 \Delta E=-s q\,t+O(t^2),\qquad
 \Delta M=-s\,\partial_z q\,t^2+O(t^3).
```

These are finite-amplitude launch coefficients as long as the compensated data are smooth. For the first variation $\delta a=A(z)$, fixed initial energy requires $\delta D=-25A/69$, so $\delta p=845 A/736$ and

```math
 \delta M(t,z)=\frac{845}{5888}\,\partial_z A\, t^2+O(t^3).
```

A sinusoidal perturbation therefore has its largest early odd signal where its own value vanishes. A constant perturbation has no such gradient. This is a fixed-wavelength expansion, with no uniform truncation bound as frequency grows.

## 5. What propagates?

For the trace-free transverse stress matrix $\Pi$, the shape equations are
$$
 \dot S=eT-\theta S+UT+\kappa\Pi,\qquad
 \dot T=eS-CT+2[T,S].
$$
The second follows by differentiating $G^{-1}eG/2$. The principal parts of the equations for $S\pm T$ are $\partial_t\mp e$, the two null characteristics. The scalar material pressure has zero direct transverse traceless source. It first changes the trace expansion, which couples to the already present transverse shear. The compensated change in $S$ starts at $-3q S(0)t^2/2$, whereas the change in $T$ starts at order $t^3$. The transverse field is dynamically affected even with no change of the initial shear.

The material responds separately by axial acceleration $-\partial_z p/(\rho+p)$ at launch. Its fixed-composition sound speed squared above cutoff is $(\partial_D p)/(\partial_D\rho)$, equal to $6/23$ at the R595 launch. The sound cone and the gravitational null characteristics are distinct. The odd null tidal response measures a component of local curvature. It does not by itself prove freely outgoing radiation, a quantized graviton carrying a level record, or a lower bound on irreversible information loss.

The [independent check](witness.txt) uses rational arithmetic, enumerates the eight massive streams, forms both normal and spatial sectional curvatures and their time derivatives, reconstructs the launch data for 324 parameter triples and tests the two magnetic coefficients. It checks the algebra of these initial identities. It does not integrate the subsequent Einstein evolution.
