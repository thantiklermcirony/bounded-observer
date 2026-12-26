# A twisted homogeneous space tests a two-variable gravity law

**Daniel John Murray · The Bounded Observer · R229 · Analytical draft for independent review**

[Guide](README.md) · [Exact calculation and enclosures](twist.py) · [Results](twist.txt)

A spatially flat homogeneous room was blind to the curvature pseudoscalar $P$. Spatial homogeneity alone does not cause the blindness. A compact space with a twist supports an exact nonlinear test even when the material, waves and clocks are homogeneous in their total stress.

* **One prepared room.** For $R+P^2/4$ two solutions share the ordinary initial spatial metric, expansion tensor, matter and blank tags. A further gravitational datum changes an actual tag. A fixed finite window separates Einstein's prediction from every initial value in a specified interval of that additional datum. The guaranteed gap is tiny.
* **A family of prepared rooms.** Within smooth metric actions $F(R,P)$, fitting the ideal records of an open family of Einstein histories forces $F=aR+bP+c$ on the sampled open set. One material line per run suffices with the stated channel and material calibrations. This test allows additional initial data in the competing law.
* **A different conditional theorem.** If ordinary initial geometry and matter must themselves suffice to predict one kind of tag for **every** admitted regular preparation, then the same affine conclusion holds without first supplying Einstein records. This is a physical sufficiency assumption. It may fail if additional gravitational degrees of freedom exist.

These results use a restricted family of actions and particular material dynamics. No data from nature are used. The action family itself and the specific quadratic example have prior literature. See [Motohashi and Suyama](https://arxiv.org/abs/1107.3705) and [Nascimento et al.](https://arxiv.org/abs/2407.01453), especially the latter's trace equation (8) with allowance for conventions. The tests below use a different sector of the field equations. Local homogeneous solutions alone do not prove stability or a well-posed unrestricted initial value problem.

## 1 · Geometry and the two independent accelerations

Use signature $+---$, $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$, upper oriented volume tensor $\varepsilon^{0123}=1$ in the oriented orthonormal frame, and

$$
 P=\tfrac12\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef}.
$$

Take the Bianchi II metric with equal transverse scales

```math
 ds^2=N^2 ds_0^2-a^2(dx^2+dy^2)-c^2(dz-\epsilon x\,dy)^2,\qquad \epsilon=\pm1 .
```

Identify $(x,y,z)$ with $(x+m,y+n,z+p+\epsilon m y)$ for integers $m,n,p$. The coframe descends to the compact quotient. Keep the lapse $N$ in the variation and put $D=N^{-1}\partial_{s_0}$, proper differentiation. Define

$$
 V=a^2c,\quad \alpha=\tfrac13\log V,\quad b=\log(c/a),\quad
 H=D\alpha,\quad d=Db,\quad k=\epsilon c/a^2,\quad
 A=H-d/3,\quad C=H+2d/3 .
$$

Here $A,C$ are the two directional expansion rates, $\Theta=3H$, $Dk=(-H+4d/3)k$. The unit frame has $[e_1,e_2]=k e_3$ and $[e_0,e_i]=-H_i e_i$ with $`H_i=(A,A,C)_i`$. In the oriented bivector pairs $(01,23),(02,31),(03,12)$ the all-lowered curvature has three two-by-two blocks. The first two are identical. Their diagonal entries are $DA+A^2,-AC-k^2/4$, their off-diagonal $kd/2$. The third has diagonal $DC+C^2,-A^2+3k^2/4$ and off-diagonal $-kd$. For example $\nabla_2 e_1=-k e_3/2$ and $\nabla_3 e_1=-k e_2/2$ give $R_{0123}=k(C-A)/2$. Contraction yields

```math
 \begin{aligned}
 R&=-6DH-12H^2-\tfrac23 d^2+\tfrac12 k^2,\\
 P&=8 k d\left(Dd+C d-k^2\right)
   =V^{-1}D\left[V(4kd^2-2k^3)\right]. \tag{1}
 \end{aligned}
```

The total derivative follows also from $D\log|Vk|=2C$ and $D\log|Vk^3|=4d$. Thus when $kd\ne0$ the two invariants probe two independent metric accelerations. The frame calculation in [twist.py](twist.py) starts from the brackets and the Koszul formula.

## 2 · An actual recording medium and the exact reduction

Use an action with density $-F(R,P)/(2\kappa)+\mathcal L_m$, $\kappa>0$. In particular $F=R+\gamma P^2$ means additive action coefficient $-\gamma/(2\kappa)$ on $P^2$. Two homogeneous scalar fields $X,Y$ obey

$$
 D^2 X+3H DX+(\mu^2+\lambda n)X=0
$$

and likewise for $Y$. A fluid with $nV$ conserved has density and pressure

$$
 \rho_f=m n+B_f+\tfrac12\lambda n W,\qquad p_f=B_f/3,\qquad
 B_f=b_f n^{4/3},\quad W=X^2+Y^2 .
$$

All material constants are positive. The canonical wave terms give

$$
 \rho=\rho_f+\tfrac12(J+\mu^2 W),\quad p=p_f+\tfrac12(J-\mu^2 W),\quad
 \tau=\rho-3p,\qquad J=(DX)^2+(DY)^2 .
$$

Use a canonical counter $(t,p_t)$ of energy per particle $\lambda X^2(p_t^2+1/4)$ and a tag and spare with energy $\lambda Y^2[w(t)Q_1+(1-w(t))Q_2]$, where $Q_j$ is an excitation projector. Equatorial preparations have conserved means $1/2$, so the mean counter force vanishes. At $p_t=1/2$ we have $Dt=\lambda X^2$. These energies already occur in $\rho_f$. At the end of a gate the tag has stored phase $\theta=\int w(t)(Y/X)^2dt$. For an initially equal superposition with zero relative phase its negative Pauli $y$ mean is $\sin\theta$. Means source the classical equations. This does not include branch-dependent quantum feedback.

On this prepared sector the reduced matter Lagrangian is $\mathcal L_m=J/2-\mu^2 W/2-\rho_f$, varying at fixed number per coordinate volume. The internal canonical kinetic terms are independent of the lapse and scales after multiplication by $NV$ since $nV$ is fixed. The medium has geodesic flow and no spatial force. Its energy exchange $`\lambda n\,DW/2`$ is opposite the wave exchange.

Locally write $F=qR+\chi P-U$, using independent or linked auxiliaries with algebraic stationarity as appropriate. Here $q=F_R$, $\chi=F_P$. Multiplying the entire action by $-2\kappa$ and integrating by parts gives the exact reduced Lagrangian $`NV\,\mathcal B`$ with

$$
 \mathcal B=qG+6H Dq-(4kd^2-2k^3)D\chi-U-2\kappa\mathcal L_m,
 \qquad G=6H^2-\tfrac23 d^2+\tfrac12 k^2 .
$$

The lapse equation and trace are, with $E=G-k^2$,

```math
 \begin{aligned}
 qE+6H Dq-8kd^2D\chi+U&=2\kappa\rho,\\
 -qR+3(D^2q+3H Dq)+2U&=\kappa\tau . \tag{2}
 \end{aligned}
```

The first equation is the zero-energy constraint $\sum v_i\mathcal B_{v_i}-\mathcal B=0$ with all proper velocities $v_i$. The second follows by combining it with the $\alpha$ equation. For the two homogeneous scalars the $b$ equation is

$$
 (D+3H)\left[-\tfrac43 qd-8kdD\chi\right]
  =\tfrac43 k\left[qk-(4d^2-6k^2)D\chi\right]. \tag{3}
$$

**Why the reduction is sufficient.** Locally the geometry admits horizontal orthogonal transformations, acting on the central direction by their determinant. In coordinates $z'=z-\epsilon xy/2$ the connection form is $`dz'+\epsilon(y\,dx-x\,dy)/2`$. These transformations preserve the full orientation. Their invariance forbids a spatial vector residual and leaves only the lapse and two diagonal spatial residuals. The total stress has the same symmetry. The transformations need only be local on the cover, as the field equations are local. Variations of the three scale functions on the compact quotient with compact temporal support test all three components. Thus these equations solve the full metric equations in this sector. The homogeneous matter equations are independently satisfied. In proper time the reduced action has no explicit time dependence, so the energy constraint propagates under all its evolution equations.

## 3 · A pair of solutions and one finite gate

Set $F=R+\gamma P^2$ with $\gamma\ne0$. Then $q=1$, $U=\chi^2/(4\gamma)$ and $P=\chi/(2\gamma)$. The velocity Hessian of $\mathcal B$ in $(H,d,D\chi)$ has determinant $-12(8kd)^2$. At fixed ordinary data the lapse equation determines $D\chi$ for **any** initial $\chi$. The regular evolution has a local solution for each choice. More explicitly (1) fixes $Dd$, the trace fixes $DH$ and the constraint fixes $D\chi$. With $d\ne0$ these imply (3) by differentiating the energy along the evolution. The scalar equation and the $\alpha$ and matter equations have already been imposed, leaving $d$ times the sole remaining Euler residual.

Take $\gamma=1/4$ and $\kappa=m=\lambda=\mu^2=1$, $b_f=7/24$. Use

$$
 a=c=k=n=H=1,\quad d=1/2,\quad (X,Y)=(1,1/2),\quad (DX,DY)=(0,1/2).
$$

One gets $\rho=8/3$, $\tau=31/8$, and $E=2\rho$. These same data therefore work in Einstein gravity. Denote the additional initial value of $\chi$ by $z$.

| Initial quantity | Einstein | Quadratic law |
| --- | ---: | ---: |
| $R$ | $-31/8$ | $-31/8+2z^2$ |
| $P$ | $-34/3$ | $2z$ |
| $DH$ | $-187/144$ | $-187/144-z^2/3$ |
| $Dd$ | $-5/2$ | $1/3+z/2$ |
| $D\chi$ | absent | $z^2/2$ |

The ordinary fields and their first derivatives include the same counter, tag and fluid data. In particular $z=0$ and $z=1$ are a pair of exact local solutions **of the same law**. Their scalar curvatures differ.

Write $L=1/(\lambda X^2)$, $f=Y/X$, with primes for counter derivatives. Conservation of $V(X DY-Y DX)$ gives

$$
 f''=-Z f',\qquad Z=L(3H+4DX/X).
$$

For two solutions sharing ordinary data $f,f',f''$ agree at the start. From (1),

$$
 \Delta f'''(0)=\tfrac12 f'(0)L(0)^2\Delta R(0). \tag{4}
$$

This converts a scalar curvature difference into a difference of stored phase at fourth order in the window length when $f(0) f'(0)\ne0$.

There is still a test when the initial scalar curvature agrees. Relative to Einstein, here $\Delta Z'=-z^2$, $\Delta Z''=-z^3+4z^2-z/6-17/18$ at the start. Indeed $D\tau$ agrees, $DU=z^3$, and differentiating the trace and (1) gives the displayed second difference since $DX(0)=0$. Using $f(0)=f'(0)=1/2$ and $f''''=f'(-Z^3+3ZZ'-Z'')$ gives

```math
 \Delta(f^2)=\frac{z^2}{12}t^3+
  \frac{z^3-9z^2+z/6+17/18}{48}\,t^4+O(t^5).
```

Take $w=16s^2(1-s)^2$ for $s=t/\ell\in[0,1]$, zero otherwise. Its moments on the unit interval are $32/[(j+3)(j+4)(j+5)]$ at order $j$. The phase gap begins with $z^2\ell^4/126$ for $z\ne0$. If $z=0$ it begins with $17\ell^5/13608$. So even the hidden datum that matches the Einstein scalar curvature fails at the next order.

**Uniform finite interval check.** For $\ell=1/16$, [integer enclosures](twist.py) give, simultaneously for every initial $z\in[-1,1]$,

$$
 0.0009 < \frac{\theta_{\rm quadratic}-\theta_{\rm Einstein}}{\ell^5} < 0.121.
$$

The program splits the initial interval into 32 closed subintervals. It evolves $H,d,k,n,B_f,X,Y,DX,DY,\chi$ in counter time, with the Einstein case using (3) at $q=1,\chi=0$. For each initial box $I$ it verifies $`I+[0,\ell]\,\mathrm{rhs}(B)\subset\mathrm{int}\, B`$, excluding a first exit from $B$ and keeping all divisors positive. Ordinary Taylor coefficients follow recursively by dividing the order-$`j`$ right side by $j+1$. Apply this through order nine at $I$, then at the entire tube $B$ for the tenth-order Lagrange remainder. Use the exact cubic and quartic differences above for the low orders and integrate the interval bounds with the gate moments. Integer endpoints in $2^{-140}$ units round outward. Frame and auxiliary checks use rational numbers.

The phase gap exceeds $8.5\times10^{-10}$ radian. Both phases are below $1/16$ because $`0<Y/X<1`$ throughout the tubes. The click distributions therefore differ. This is a small **distributional** separation. A single tag outcome cannot reliably discriminate the laws, and the test has not been established uniformly for all $\gamma$ or unbounded $z$.

## 4 · An inverse theorem using ideal records instead of a ban on extra data

Consider smooth metric $F(R,P)$ with constant coupling $\kappa$. Suppose it can reproduce a family of ideal, calibrated, one-line records generated by Einstein gravity with $\kappa_0>0$ and zero cosmological constant. Require the same matter sector, fixed preparation calibrations below and the same homogeneous geometry class. **The competing solutions may refit any extra gravitational initial data.** A family rather than one history will make the curvature sample two-dimensional.

### Give the line a horizontal probe

Add four real components $Z_0(\cos 2\pi x,\sin 2\pi x,\cos 2\pi y,\sin 2\pi y)$, with common amplitude $Z_0$. These are single-valued on the quotient, independent of the central coordinate. The scalar Laplacian reduces on them to the ordinary horizontal coordinate Laplacian divided by $a^2$. They obey the same wave equation as $X,Y$ with added frequency squared $\omega=(2\pi/a)^2$. Use the same coupling and equatorial tags per component, with the reference $X$ driving the counter. Their stress is transversely isotropic and their net momentum vanishes. Add $2 Z_0^2$ to $W$, $2(DZ_0)^2$ to $J$, and $g=\omega Z_0^2$ to $\rho$ as the spatial gradient energy. The trace gains $2g$ in addition to the changes already in $W,J$. The right side of (3) gains $4\kappa g/3$, since $\partial_b g=2g/3$ at fixed $\alpha,Z_0$.

Suppose the ideal tag rates give $f^2$ and $j^2=(Z_0/X)^2$, the latter by adding the two phases per counter increment in a horizontal pair. Assume nonzero amplitudes near the start with prepared signs and $f'\ne0$. Supply the winding and coordinate periods, handedness, material constants, $X(0),DX(0),n(0)$ and initial volume $V(0)$, or equivalently its conserved number at that density. The projection argument below does not treat the clock derivative as measured in external proper time.

First reconstruct $X,DX$ locally using
$$
 \frac{V}{V(0)}=\frac{f'(0)}{f'}\left(\frac{X(0)}X\right)^4,\qquad
 3H=-\frac{f''}{L f'}-4DX/X,\qquad n=n(0)V(0)/V .
$$

Indeed $X'=L DX$ and $(DX)'=-L[3H DX+(\mu^2+\lambda n)X]$ now form a regular first-order system with given initial values. Next the ratio equation gives

$$
 \omega=-\frac{j''-f''j'/f'}{L^2 j},\qquad
 a=\frac{2\pi}{\sqrt\omega},\qquad c=V/a^2 .
$$

Thus the record fixes the metric, proper derivatives and stresses in this experiment. For the initial $R,P,DR,DP$ used below it suffices to know the ratio functions through order five at preparation. Recovering such derivatives assumes ideal access to phase histories. The earlier finite gate does not deliver these inputs.

### Hold curvature fixed while changing the stress derivative

In the generating Einstein family,
$$
 E=2\kappa_0\rho,\qquad R=-\kappa_0\tau,\qquad
 Dd=-3Hd-k^2-\kappa_0 g,
$$
$$
 P=-8 k d\left[(2H-2d/3)d+2k^2+\kappa_0 g\right]. \tag{5}
$$

For the competing law put $q=F_R,\ \chi=F_P,\ U=qR+\chi P-F$. Equations (2) hold including the added gradients and remain valid at singular Hessians. This follows by first variation with $q,\chi$ fixed in the curvature terms and $U$ held fixed in the volume term at their local values. Their derivatives enter when integrating by parts.

Keep initial geometry, $n,Z_0,DZ_0$, $X^2+Y^2$ and $(DX)^2+(DY)^2$ fixed. Vary the angle of the two homogeneous velocities relative to $(X,Y)$, keeping their Wronskian nonzero. All initial stresses, $R,P$, and $DP$ stay fixed. In particular $DP$ follows from (5), the fixed $DH,Dd,Dk$ and the fixed $Dg$. But $DR$ changes, since the coefficient of $X DX+Y DY$ in $D\tau$ is $3\lambda n+6\mu^2>0$. The different velocities are part of the respective prepared runs, not fitted changes within a run.

Subtract the candidate lapse constraints. This forces
$$
 6H F_{RR}-8 k d^2 F_{RP}=0 . \tag{6}
$$

There are two independent comparisons at the same $R,P$. At fixed $d,a,Z_0$, vary $H,k$ by changing the expansion and central size. The map to $P$ and $s=4kd^2/(3H)$ has Jacobian
$$
 \frac{4d^2}{3H^2}(H P_H+kP_k),\qquad
 H P_H+kP_k=-8kd\left[(4H-2d/3)d+6k^2+\kappa_0 g\right],
$$
nonzero on $`H>0,\ 0<d<3H,\ k\ne0`$. The horizontal gradient energy stays fixed. In an open preparation range the two squared homogeneous norms can adjust $\rho,\tau$ independently to keep the lapse constraint and $R$ at their required values. Their Jacobian in $(\rho,\tau)$ is
$$
 -\tfrac32\mu^2-\tfrac34\lambda n\ne0 .
$$
This permits a continuum of $s$ at fixed $R,P$. Equation (6) implies $F_{RR}=F_{RP}=0$ there.

On an open sampled patch $F=a_1R+B(P)$. The trace equation (2) now gives
$$
 (\kappa/\kappa_0-a_1)R+2(PB'-B)=0 .
$$
Independent variation of $R,P$ yields $a_1=\kappa/\kappa_0$ and $B=b_1P$. This is Einstein's local equation, since the linear Pontryagin term contributes a boundary variation. In differential-form language $`\delta\,\mathrm{tr}(\Omega\wedge\Omega)=2\,d\mathrm{tr}(\delta\Gamma\wedge\Omega)`$ by the curvature Bianchi identity. If the generating equation is $G+\Lambda_0 g=\kappa_0 T$, the same argument uses $R=4\Lambda_0-\kappa_0\tau$ and gives the extra constant $-2a_1\Lambda_0$.

**Extent of the claim.** One such open family determines the law on the sampled patch only. If all regular preparations of the specified type are allowed, arbitrary finite target $R,P$ with $P\ne0$ can be reached in this mathematical model. Choose $d=H$ large and $a,Z_0,n$ fixed. Equation (5) is a strictly monotone cubic in signed $k$ with a nonzero root for the specified nonzero $P$ after subtracting its target. The resulting $k$ is of order $H^{-3}$. Required $\rho$ grows like $H^2$ while the target $\tau$ is fixed, so both squared homogeneous norms solving the two linear equations are strictly positive. Handedness supplies either sign. Smoothness extends the affine conclusion across $P=0$ on covered connected domains. This extension uses unbounded choices of initial conditions and continuum number accounting. A physical cutoff might restrict the tested patch severely.

## 5 · Another theorem from sufficiency of ordinary initial data

Return to the two homogeneous waves of sections 1–3. The following premise has different content from matching the family of Einstein records.

> For every admitted regular preparation, specifying $a,c,H,d$, handedness, the matter and its required first data and all initial tag and counter data fixes the distribution of the comparison tag for every sufficiently short gate. Admit all regular local homogeneous solutions of the specified law.

For smooth $F$ with $F_R>0$ on a connected open curvature domain, this premise forces $F=a_1 R+b_1P+c_1$ if the full preparations used below are admitted. The proof needs only the initial $R$ to be determined, since by (4) two values give different distributions. We assume $H>0,\ kd\ne0$ and take the homogeneous comparison with nonzero initial ratio and Wronskian.

**Rank two.** If the Hessian of $F$ is invertible at any point, take local independent auxiliaries $q,\chi$ by the Legendre transform. Variation imposes $R=U_q,\ P=U_\chi$. The velocity Hessian of the reduced action splits into $(H,Dq)$ and $(d,D\chi)$ blocks with determinants $-36$ and $-(8kd)^2$. Thus evolution is regular. At fixed ordinary data the energy constraint can always be solved for $Dq$ after choosing $D\chi$. Varying initial $q,\chi$ accesses an open set of $R,P$ and contradicts (4). The Hessian determinant must therefore vanish throughout.

**Rank one with $F_{RR}\ne0$.** Work in a chart with $q$ and $P$ as independent variables. The partial Legendre transform $qR-F$ has second $P$ derivative $F_{RP}^2/F_{RR}-F_{PP}=0$. Thus $F=qR+\chi(q)P-U(q)$ on its stationary branch with
$$
 R=U'(q)-hP,\qquad h=\chi'(q).
$$
Here primes on functions of $q$ are ordinary derivatives of those functions. Set $v=Dq$. The constraint fixes
$$
 v=(2\kappa\rho-qE-U)/C_0,\qquad C_0=6H-8 k d^2 h.
$$
The velocity Hessian for $(H,d,v)$ and its determinant are

```math
 \begin{pmatrix}12q&0&6\\0&-4q/3-8khv&-8kdh\\6&-8kdh&0\end{pmatrix},
 \qquad 48 J_0,\qquad J_0=q+6khv-16k^2d^2 qh^2 .
```

On $C_0J_0\ne0$ the evolution and constraint define an open regular family as long as the resulting $R,P$ lie in the chart. A construction ensuring this is given below.

At fixed $q$ and fixed geometry and $\rho$, vary $\tau$ by changing the homogeneous norms as in section 4. In the three evolution equations the only changed right side is the $\alpha$ equation, by $`2\kappa\,\delta\tau`$. Indeed its matter term is $-6\kappa p$ and $3p=\rho-\tau$. Neither the other two right sides nor the velocity Hessian changes. Taking the first cofactor and using (1) gives

```math
 \left.\partial_\tau R\right|_{\rho,\mathrm{geometry},q}=
 \frac{16\kappa k^2 d^2 h^2}{J_0}. \tag{7}
```

Sufficiency requires $R$ independent of the hidden initial $q$ for fixed ordinary data on that open family. Thus (7) must also be independent of $q$. If $h$ vanishes throughout the chart then $R=U'(q)$ with $U''=1/F_{RR}\ne0$, a contradiction. Otherwise restrict to $h\ne0$. Then $J_0/h^2$ is independent of $q$. Its coefficient of $\rho$ is $12\kappa k/(h C_0)$. Differentiating that coefficient gives
$$
 h'(q)(6H-16kd^2h)=0 .
$$
Variation of $H$ forces $h'=0$. With $h$ a nonzero constant, independence of $J_0/h^2$ is impossible. At fixed $q,H,d,\rho$ its $q$ derivative is a rational function of $k$ vanishing on an open interval, but its value at $k=0$ is $1/h^2$. This last substitution is in a rational identity only. No physical solution at $k=0$ is required.

**Access to the chart.** Choose an interior $(q_0,P_0)$ with $P_0\ne0$. Use large finite $H$, $d=H$, $k=-3P_0/(32 H^3)$ and choose $2\kappa\rho=q_0 E+U(q_0)$, so $v=0$. These densities are accessible by the homogeneous field velocities, with both norms positive and $\tau=O(H^2)$. Then $C_0\sim 6H$ and $J_0\to q_0>0$. At $v=0$, (3) gives

```math
 Dd=-3Hd-k^2-6kd h\,Dv/q_0 .
```

Consequently (1) gives $P=P_0+O(H^{-2})+O(H^{-4})Dv$. The trace equation with $R=U'-hP$ yields $Dv=O(H^2)$ after absorbing the small multiple of $Dv$. Thus $P\to P_0$. At sufficiently large finite $H$ the computed point lies strictly inside the invertible chart, and all the required nearby variations stay there for short times. This construction justifies the open family even if the chart does not meet $P=0$.

**Remaining ranks.** Now $F_{RR}=0$ everywhere, and the vanishing Hessian determinant forces $F_{RP}=0$. Hence locally $F=a_1R+B(P)$ with constant positive $a_1$. If $B''\ne0$ somewhere, Legendre transform in $P$ alone. As in section 3 the velocity determinant is $-12 a_1(8kd)^2$, the constraint fixes $D\chi$, and the trace gives $a_1R=2U-\kappa\tau$. Since $U'(\chi)=P$, two nearby values have unequal $U$ on an interval with $P\ne0$. This again contradicts (4). Therefore the entire Hessian vanishes and $F$ is affine. Conversely an affine action has the usual locally unique homogeneous Einstein evolution on consistent ordinary data.

## 6 · What this selects

The two routes constrain the same two-variable action family. One route supplies a rich family of ideal records, with specified minimal wave propagation, recorder interaction and initial calibrations. The other rules out additional observable gravitational initial data by premise. Neither premise follows from finite memory. A theory with extra degrees of freedom, branch restrictions, different material coupling or additional curvature invariants can evade the corresponding conclusion. For instance admitting only a perturbatively order-reduced branch changes the admissible initial data in section 5.

The finite interval calculation is for one normalized, exact nonlinear model and one specified range of the missing datum. It is independent of the ideal-law conclusions. The broader proofs are analytical, including the open-set arguments. They have not been formalized in Lean. No empirical discrimination, perturbative stability or universal gravity selection is claimed.

