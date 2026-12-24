[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Action/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Can the measuring material obey the same wave law as the source?

**R119 · Conditional scalar-field results and simulated histories**

[Four-record gravity test](Shear.md) · [Independent checks](../../../../papers/records-2026-12-25/Inside-R119/Action/check.py) · [Saved output](../../../../papers/records-2026-12-25/Inside-R119/Action/check.txt)

Three questions have different answers.

* **Can an observer pay for the motion of its own clock and infer a coupling?** Yes, in an explicit expanding model. Ratios of field readings remove the clock rate and the unknown stretches of three axes. An exact rescaling leaves an absolute ambiguity unless one physical scale is supplied.
* **Can an interacting clock and its probes share a propagation cone with what they measure?** Yes. Four scalar fields suffice in a classical example. At the clock crossing the sign is readable with a guaranteed error margin while the source has already changed.
* **Can all differences between the local pulse responses remain unchanged under loading?** This stronger requirement can exclude the very interaction needed to write a record. We give an inverse formula for couplings visible through changing relative responses.

## 1. A clock inside a gravitating experiment

### What is assumed

Extend the R112 wave model. Use Einstein gravity with constant $\kappa>0$ and the homogeneous diagonal metric
$$
 ds^2=-dt^2+a^2dx^2+b^2dy^2+c^2dz^2,\quad
 V=abc,\quad F=e^{-\phi},\quad P=\dot\phi,\quad \theta=\dot V/V.
$$
Take comoving dust of density $\mu/V$, and scalar Lagrangian per invariant volume

```math
 \begin{aligned}
 {\cal L}={}&-\tfrac12\left[(\partial\phi)^2+C(\partial Z)^2
 +\sum_A(\partial w^A)^2
 +F\{(\partial U)^2+(\partial Y)^2+\sum_I(\partial X^I)^2\}\right]\\
 &-\frac{\eta}{2\cdot 3!}\sum_I(d\phi\wedge dZ\wedge dX^I)_{\alpha\beta\gamma}
                   (d\phi\wedge dZ\wedge dX^I)^{\alpha\beta\gamma}.
 \end{aligned}
```

Use $Z=x,\ U=qx$ with allowed windings, and spatially constant $\phi,Y$. Use one pair of $X$ fields with profile $u(t)(\cos ky,\sin ky)$. The free $w$ multiplet contains an increasing homogeneous clock $r(t)$ and matched pairs with amplitudes $w_i(t)$ and profiles $(\cos\ell_i x_i,\sin\ell_i x_i)$ along axes $i=a,b,c$. The first inference only needs the $b,c$ pairs. This introduces additional physical fields compared with the single free component of R112. All have finite energy on the torus for regular finite data. Each pair has constant squared spatial gradient on each slice. Its spatial derivative and time derivative are orthogonal in the two-component plane, so the momentum constraint receives no flux. Keep a regular interval with $C>0$, $\eta\ge0$ and $1-\alpha>0$ below.

The field equations give

```math
 \begin{gathered}
 V\dot r=\Lambda>0,\qquad VF\dot Y=J\ne0,\qquad
 \ddot w_i+\theta\dot w_i+(\ell_i/a_i)^2 w_i=0,\\
 \ddot u+(\theta-P)\dot u+(1-\alpha)(k/b)^2u=0,\quad
 (a_a,a_b,a_c)=(a,b,c),\quad \alpha=\eta P^2/(Fa^2).
 \end{gathered}
```

The last change of spatial stiffness follows because the wedge already contains $dt$ and $dx$ and therefore acts on the transverse gradient of $X$. The paired gradients keep the other currents consistent with the ansatz. With $W=(ku/b)^2$ and $D=\eta W/a^2$, the dilaton equation is
$$
 \frac{d}{dt}[V(1+D)P]=-\tfrac12 VF(\dot Y^2+\dot u^2-W-q^2/a^2).
$$

### First inference using only the fields

Use $r$ as time, let primes denote its derivatives and put $N=dt/dr=V/\Lambda$. The measured quantities
$$
 Q_i=-\frac{w_i''}{\ell_i^2 w_i},\qquad
 p=\frac{Y''}{Y'},\qquad
 \widehat\alpha=1+\frac{u''-p u'}{k^2 Q_b u}
$$
satisfy $Q_i=N^2/a_i^2,\ p=\phi',\ \widehat\alpha=\alpha$. Indeed $\ddot r+\theta\dot r=0$ cancels the common expansion term and $Y'=J/(\Lambda F)$. Evaluate away from zeros of denominators. Since $Q_b Q_c=N^4/(b^2 c^2)$ and $abc=\Lambda N$,
$$
 \boxed{\displaystyle \frac{\eta}{F\Lambda^2}
               =\frac{\widehat\alpha Q_b Q_c}{p^2}.} \tag{1}
$$
For a constant across the history, multiply the right side by $Y'(r_0)/Y'(r)=F/F_0$. This predicts $\eta/(F_0\Lambda^2)$. The metric history, clock rate, dust law and pressure did not enter the cancellation. An additional source that changes the geometry while preserving the stipulated scalar equations and symmetry leaves (1) intact. A change in the reference equations can defeat it.

### Second inference using the Einstein equations

Add the $a$ reference pair. Now $N^2=\Lambda\sqrt{Q_aQ_bQ_c}$ and $a_i^2=N^2/Q_i$. Thus stretches and lapse are known up to one common factor. Write

```math
 L_i=(\log a_i)'=\tfrac14\sum_j(\log Q_j)'-\tfrac12(\log Q_i)',\qquad
 B_i=L_i'/\kappa-\ell_i^2 Q_i w_i^2-\mathbf{1}_{i=a} C Q_a .
```

The Einstein equations imply
$$
 \boxed{(B_a,B_b,B_c)= F(q^2 Q_a,\ k^2Q_bu^2,\ \alpha k^2Q_bu^2)
                      +\delta(1,1,1),\quad
 \delta=\frac{\mu(Q_aQ_bQ_c)^{1/4}}{2\sqrt{\Lambda}}.} \tag{2}
$$
To check this, the trace-reversed curvature along axis $i$ is $\dot H_i+\theta H_i=L_i'/N^2$ with $H_i=\dot a_i/a_i$. Ordinary kinetic terms contribute their directional squared gradients. Each matched reference pair therefore contributes $\ell_i^2 Q_i w_i^2$ after multiplication by $N^2$. The three-form has energy density $DP^2/2$ and directional pressures $(-1,-1,1)DP^2/2$ by variation of its two spatial metric factors. Its only trace-reversed spatial contribution is $DP^2$ along $c$. Dust contributes $\mu/(2V)$ on each axis. These give (2). The initial expansion rates obey $`\sum_{i<j} H_i H_j=\kappa\rho`$, with
$$
 2\rho=2\mu/V+(1+D)P^2+F(\dot Y^2+\dot u^2+W+q^2/a^2)
 +C/a^2+\dot r^2+\sum_i\big(\dot w_i^2+\ell_i^2 w_i^2/a_i^2\big).
$$
In particular the clock and all reference pairs gravitate.

Thus $F=(B_b-B_c)/[(1-\alpha) k^2 Q_bu^2]$ and $\delta=B_c-F\alpha k^2Q_bu^2$. The unused $a$ equation checks the result. An extra isotropic source cancels in the difference for $F$ but changes the interpretation of $\delta$. In the stated model a known $\mu>0$ determines $\Lambda$ from (2), and (1) gives $\eta$ in the chosen units. Up to fourth derivatives of the reference amplitudes are required.

**Exact ambiguity without the scale.** Under $`g\mapsto\gamma g,\ \eta\mapsto\gamma^2\eta,\ \mu\mapsto\sqrt\gamma\,\mu`$ for constant $\gamma>0$, keep every scalar field unchanged as a function of the same coordinates. Proper time and all three lengths scale by $\sqrt\gamma$. Then $\Lambda$ scales by $\gamma$, all proper energy densities by $1/\gamma$, and the entire Einstein and scalar system remains satisfied. All amplitude histories in $r$ coincide.

### Numerical challenge

The [script](../../../../papers/records-2026-12-25/Inside-R119/Action/check.py) integrates the coupled system with $\kappa=3/2,\ C=1/5,\ q=1/10,\ \mu=0.07$. It fixes the initial $a$ expansion from the constraint, including the finite reference fields. The inverse receives five amplitudes $Y,u,w_a,w_b,w_c$ at five neighboring clock readings, calibrated constants and mode labels. It gets no metric or dilaton trajectory.

| Input $\eta$ | Recovered $\eta$ | Recovered $F$ at the center | Unused $a$ residual |
|---|---|---|---|
| 0 | −0.00000050 | 0.400000270 | −7.94 × 10⁻⁷ |
| 2 | 2.00002062 | 0.400000279 | −7.30 × 10⁻⁷ |
| 6 | 6.00007151 | 0.400000299 | −5.88 × 10⁻⁷ |
| 10 | 10.00013603 | 0.400000322 | −4.24 × 10⁻⁷ |

The three clock spacings were 0.00008, 0.00004 and 0.00002. The table uses the smallest. Halving the spacing reduced the maximum reconstruction error by a factor between 3.9 and 4.1. The negative estimate at zero was retained. Four rescaled histories with twice the lengths and sixteen times the coupling reproduced the same records. These are simulated histories without sampling noise. Readout assumes access to field amplitudes, available for example from the cosine components at the spatial origin. Digital retention and further measurement disturbance remain additional physics.

### A finite-pulse contrast on the earlier background

Use the **original** R112 launch without the new reference loads. Take the blank $w$ and an extra blank $X$ component as infinitesimal transverse probes at the same wave number $k$. Both backgrounds are constant zero, so their linear perturbations are invariant under infinitesimal coordinate changes and add no linear stress. Set $`y=\sqrt F\,\delta X`$. Its equation has damping $\theta$ like $\delta w$ and an excess coefficient
$$
 -\alpha k^2/b^2+(\dot P+\theta P)/2-P^2/4.
$$
At that launch $F=1/3,\ a=2,\ b^2=3,\ P^2=217/9000$, the sum $\sum\dot u_n^2=1/100$, all $u_n=0$ and $\dot Y=q/2$. Hence $D=\dot D=0$, $\dot P+\theta P=-F/200$ and the excess is
$$
                   -\frac{247+217\eta k^2}{36000}.
$$
At $\eta=0$ the characteristic speeds agree and a finite-pulse difference still survives.

## 2. A single cone allows an interacting clock

Use four real scalar fields with ordinary positive kinetic energy on flat spacetime. Take a finite torus with homogeneous initial data. The source is $s$, two labeled probes are $d_1,d_2$, and the clock is $z$. In dimensionless units let $R^2=d_1^2+d_2^2$ and choose the potential
$$
 U=\tfrac12(s^2+R^2+z^2)+\tfrac12 s(d_1^2-d_2^2)+\tfrac14R^4+\tfrac12 z^2 R^2.
$$
It is nonnegative by completing the square in $s$. All fields have the same characteristic cone on **every** load, since this potential adds no derivative terms. The exact homogeneous equations are $\ddot f=-\partial_f U$ for each field.

Start $s=\sigma=\pm1$, $d_1=d_2=1$, $z=0$ with only $\dot z=1$ moving. Both preparations have energy density 3. The clock and source affect the probes and the probes affect both in return. There is no time-dependent control. At the first crossing $z=1/32$, read the sign of $d_2-d_1$. It equals the sign of the initial source. The two preparations are exchanged by flipping $s$ and swapping the probes. Access to the labels matters.

**Margin proof.** Until $t=1/30$ each field can move by at most $\sqrt6/30<1/12$ by energy conservation. Thus $1+R^2+z^2<4$. Since $\ddot z=-(1+R^2)z$, the clock speed stays at least $1-4/(12\cdot30)$, hence positive and at most one. The crossing occurs for $1/32\le t<1/30$. For $D=d_1-d_2$,
$$
 -\sigma\ddot D=(1+R^2+z^2)\sigma D+\sigma s(d_1+d_2).
$$
The right hand side is between $2(11/12)^2-4/6>1$ and $2(13/12)^2+4/6<4$. Therefore $-\sigma D>t^2/2\ge1/2048$ at the crossing. Absolute errors at most $1/5000$ on each probe leave the sign intact. The source obeys

```math
 \sigma(s(t)-\sigma\cos t)=\tfrac12\int_0^t\sin(t-u)[-\sigma D(u)]\,(d_1(u)+d_2(u))\,du>0 .
```

The change relative to free motion starts at $t^4/12$ on the signed side. In the [time integration](../../../../papers/records-2026-12-25/Inside-R119/Action/check.txt) both crossings give a probe contrast of about 0.000977 and a signed source shift of about $7.96\times10^{-8}$ at the first sampled time beyond the threshold.

This is a transient classical record. It supplies neither long-term storage nor a quantum nondemolition measurement. Changing the masses or replacing the coupling by another small nonzero value leaves the common cone intact, and the strictly separated threshold outcomes persist locally by continuous dependence. Thus cone equality, readable finite records and inclusion of backreaction do not fix even the constants of this scalar family.

## 3. What extra agreement would eliminate the interactions?

### The local model and an observable

Here we return to the Lorentz-symmetric sector classified in R116. Use signature $(+,-,-,-)$ in this section. Take $n\ge2$ unconstrained scalar fields with smooth positive field metric $G(\phi)$, potential $U(\phi)$, determinant coefficient $c(\phi)$ and optional alternating four-form $A(\phi)$ on field space. The base metric $m$ is fixed or prescribed. We do not include perturbations of the base metric in this classification. In a field basis orthonormal at the point, $X_{a\mu}=\partial_\mu\phi^a$, $S=Xm^{-1}X^T$. The Lagrangian per invariant volume, apart from the pullback of $A$, is
$$
 -U+\frac{1-\sqrt{\det(I-cS)}}{c}.
$$
Use $`\tfrac12\mathrm{tr}\, S`$ for the kinetic term at $c=0$. Use the regular branch through zero gradients. The common effective metric is $h_{\mu\nu}=m_{\mu\nu}-cG(X_\mu,X_\nu)$. The hypotheses exclude the more general spacetime and field mixing allowed in the local extension of R116, higher derivatives, gauge constraints and dissipative terms.

Normalize the linearized equations on an actual smooth solution to
$$
 {\cal D}=h^{\mu\nu}\partial_\mu\partial_\nu+C^\nu\partial_\nu+Z.
$$
Here coefficients are matrices on perturbations and the leading scalar multiplies the identity. For the specified metric representative there is one decomposition
$$
 {\cal D}=h^{\mu\nu}(\nabla_\mu\nabla_\nu-\Gamma^\lambda_{\mu\nu}(h)\nabla_\lambda)+E,\quad
 \nabla_\mu=\partial_\mu+\omega_\mu,\qquad
 2\omega_\mu=h_{\mu\nu}(C^\nu+h^{\alpha\beta}\Gamma^\nu_{\alpha\beta}(h) I).
$$
The two derivatives act on field components before subtracting the spacetime connection. Comparing first-order coefficients proves the formula, and the constant term then fixes $E$. Under a field frame change $E$ is conjugated. This is the usual connection construction for a normally hyperbolic operator. [Bär, Ginoux and Pfäffle](https://arxiv.org/abs/0806.1036).

In normal coordinates for $h$, choose a field frame transported radially by this connection out from the event. At the center $\omega_\mu=0$ and $\partial_{(\mu}\omega_{\nu)}=0$, by expanding $x^\mu\omega_\mu(x)=0$. Prepare a perturbation locally constant in space in that frame with its first time derivative zero. Its initial second time derivative is $-E$ applied to its initial amplitude. One can use a smooth cutoff outside the patch. A basis of input polarizations thus determines $E$ at ideal accuracy. This protocol requires an independently calibrated frame or enough local response data to reconstruct the connection. Identical coordinate pulses in unrelated frames can give different answers.

In the cases below $E$ is symmetric in an orthonormal frame. Subtract its mean by $E^\circ=E-I\mathrm{tr}(E)/n$ and retain only
$$
                        S_E=\mathrm{tr}[(E^\circ)^2]/n .
$$
This is a relative spread in the local acceleration responses. Its scale requires a calibrated common unit at the compared launches. At all test points the effective metric equals $m$ in the order used below. The test makes no assumption that a material observer must keep this spread constant.

### Three strengths, one difference

For $E(t)^\circ=(E_0+tK)^\circ$ and $t=0,1,2$ labeling three preparations, a scalar shift of $E$ is invisible and
$$
 S_{E(2)}-2S_{E(1)}+S_{E(0)}=2\mathrm{tr}[(K^\circ)^2]/n . \tag{3}
$$
Thus equality of the two increments suffices to force a symmetric $K$ to be scalar. A nonzero kernel then forces $K=0$. This eliminates the unknown baseline mass splitting. If the measured increments agree and each spread has absolute error at most $\epsilon$, then $`\|K^\circ\|_F/\sqrt n\le\sqrt{2\epsilon}`$. Here $F$ in the norm denotes the Frobenius norm.

**Conditional rigidity statement.** Suppose the following launches are accessible at every field value in a connected open patch, with small fixed strengths chosen within the regular domain. If both increments in (3) are equal in each family, then $c=0$, $G$ is flat and $dA=0$ there. The potential can still be arbitrary. The tests at one field value do not constrain arbitrary coefficient functions elsewhere.

### First family. Bend a background with zero gradient

At the event take base and field normal coordinates, $X=0$ and $H^a_{\mu\nu}=\partial_\mu\partial_\nu\phi^a$. The equations prescribe $m^{\mu\nu}H^a_{\mu\nu}=-U_{,a}$. Write $H^a:H^b$ for contraction of both spacetime indices by $m^{-1}$. Then

```math
              E^\circ=\big[(\mathrm{Hess}_G U)_{ab}-c\,H^a:H^b\big]^\circ . \tag{4}
```

To verify, let $`A^{\mu\nu}_{ab}`$ here denote the full gradient Hessian of the scalar Lagrangian. Its symmetric spacetime part is $P_{ab}h^{\mu\nu}$, with

```math
   P=\sqrt{\det(I-cS)}(I-cS)^{-1}
     =I+cS-\tfrac c2\mathrm{tr}\, S\,I+O(|X|^4)
```

in a pointwise orthonormal field frame. This factorization follows by differentiating the square root twice on a rank-one variation of $X$. A minor is affine on such variations. In normal coordinates at this launch the first derivatives of $P$ and $h$ vanish. Second derivatives of $G(\phi(x))$ vanish at the point since $X=0$ and $G_{,a}=0$. The mixed field-gradient terms in the linearized Euler equation and their first spacetime derivatives also vanish there. The four-form force starts at four gradients.

After left multiplication by $P^{-1}$, $C=0$ and $`Z=\mathrm{Hess}_G U`$ at the point. From the divergence of $A^{\mu\nu}$, the nonscalar part of $\partial_\nu C^\nu$ equals that of $\partial_\nu\partial_\mu A^{\mu\nu}$. The antisymmetric spacetime part cancels and derivatives of the base volume give only scalar terms. Hence this nonscalar part is $`(2c\,H^a:H^b)^\circ`$. Subtracting the derivative of $\omega$ gives (4). The curvature of a bent surface entering its linearized dynamics has precedent in [Capovilla and Guven](https://arxiv.org/abs/gr-qc/9411060).

Choose $`H^a=-mU_{,a}/4+\sqrt t\,v^a B`$ with nonzero $v$, a symmetric trace-free spatial shear $B$ such as $B_{12}=B_{21}\ne0$ alone, and $t=0,1,2$. The trace condition is unchanged. Such a shear varies spatial second derivatives of the initial field profile. Then $K=-c(B:B)vv^T$ is rank at most one and $B:B>0$. Equation (3) forces $c=0$ since $n\ge2$. Apply the test throughout the patch before proceeding, so derivatives of $c$ vanish too.

### Second family. Move in one field direction

With $c=0$ the kinetic equations are the wave map equations with a potential and the force of the four-form. In a pullback field connection the linearized wave map equation contributes the endomorphism

```math
 y\longmapsto R(y,X_\mu)X^\mu+\nabla_y\mathrm{grad}\, U .
```

Indeed commute the perturbation derivative past the spacetime derivative of $X^\mu$ and use symmetry of the target connection. We use the curvature sign convention given by this commutator. The geometric contribution in related cosmological models is discussed by [Renaux-Petel and Turzyński](https://arxiv.org/abs/1510.01281).

For clarity absorb the orientation sign in $\mathcal H=\pm dA$. The extra force has components $`\mathcal H^a{}_{bcde}\epsilon^{\mu\nu\rho\sigma}X_\mu^b X_\nu^c X_\rho^d X_\sigma^e/4!`$ by varying the pullback and integrating the boundary derivative away. Its linearization adds a derivative of $\mathcal H$ in direction $y$ times the same four gradients and a first-order coefficient

```math
 (D^\mu)^a{}_b=\mathcal H^a{}_{bcde}\epsilon^{\mu\nu\rho\sigma}X_\nu^c X_\rho^d X_\sigma^e/3!.
```

Completing the connection adds $-\nabla_\mu D^\mu/2-D_\mu D^\mu/4$ to the remaining endomorphism. The divergence uses the base and field connections. Terms differentiating a gradient vanish by symmetry of its covariant derivatives. The rest has four alternating gradients, so the divergence and the undifferentiated force variation vanish for ranks below four.

Choose $`X=\sqrt t\,u\,dt`$ in a unit time direction. All four-form contributions vanish. Now $K:y\mapsto R(y,u)u$ is symmetric and kills $u$, so (3) implies it vanishes. Test a field basis and all its pairwise sums. By polarization this suffices for every $u$. The identity $R(y,u)v=-R(y,v)u$, skewness in the first two slots and the first Bianchi identity then give $3R(y,u)v=0$. The field metric is flat.

### Third family. Load three independent spatial directions

For $n\ge5$, take $`X=t^{1/6}(u\,dx+v\,dy+w\,dz)`$ with three independent field vectors and an orthonormal spatial coframe. Only $D^0$ can survive, with $`D^0=\sqrt t\,D_*`$ and $`D_*`$ skew. Hence $`K=D_*^T D_*/4`$. It kills the three loaded vectors. Equation (3) implies $`D_*=0`$. Testing each triple of basis vectors makes every contraction of $\mathcal H$ zero. For fewer than five fields it vanishes identically. Thus $dA=0$. Locally the form contributes only a boundary variation.

These ideal designs need at most $1+2[1+n(n+1)/2+\binom n3]$ settings at each field value, counting the zero-load baseline once. For the last two families at $t=0$ use the same baseline since the equations by then have no determinant term. Repeated measurements to estimate a spread are separate. Requiring the tests on an open set of field values remains a continuum assumption.

## 4. The cubic force information in a relative comparison

After Section 3 use local Cartesian coordinates for the flat field metric. Now $E=U''$. The following test needs no absolute common shift of the acceleration and no measurement of its trace. It does require aligning polarizations between neighboring field values, for instance by the locally flat field connection. Define

```math
 C_{ijk}=\partial_i(E^\circ)_{jk},\qquad
 T_{ijk}=\partial_i\partial_j\partial_k U,\qquad b_i=\sum_j T_{ijj}.
```

Since $T$ is fully symmetric, the apparently missing trace is recoverable.
$$
 \boxed{\displaystyle b_i=\frac{n}{n-1}\sum_j C_{jij},\qquad
 T_{ijk}=C_{ijk}+\delta_{jk} b_i/n.} \tag{5}
$$
Indeed $\sum_j C_{jij}=b_i-b_i/n$. The equality of mixed derivatives couples the apparent common shift in one direction to the visible changes in other directions. In particular, all third derivatives can be reconstructed from differences measured by the observer. These coefficients govern the first nonlinear variation of the local force. Uniform $E^\circ$ under aligned comparison would force the entire potential to be quadratic plus affine terms locally. Even in that limit the constant mass matrix is arbitrary unless further data are supplied. A common mass-squared offset cannot be read from these differences.

There is a sharp conditioning bound with the ordinary component norms in the calibrated field frame,

```math
                \|T\|^2\le \frac{3n}{2(n-1)}\|C\|^2 .
```

Subtract $(b_i\delta_{jk}+b_j\delta_{ik}+b_k\delta_{ij})/(n+2)$ from $T$ to get an orthogonal fully traceless remainder. The squared norm of the subtracted term is $`3\|b\|^2/(n+2)`$. Hence $`\|b\|^2\le(n+2)\|T\|^2/3`$. Use $`\|C\|^2=\|T\|^2-\|b\|^2/n`$ and note equality for pure trace tensors. This bound relates derivatives. Estimating derivatives from inaccurate observations is a separate inverse problem.

**Where unlabeled spectra fail.** On a patch excluding the origin take $U=\beta |f|^2\log|f|$ in flat field coordinates $f$ with fixed reference length one. Then
$$
 E=\beta[(2\log|f|+1)I+2ff^T/|f|^2].
$$
For $\beta\ne0$ all eigenvalue differences are constant, yet the relative matrix changes with the direction of $f$. This nonlinear force would evade any criterion using only the unordered relative spectrum. Conversely, constancy of both the trace and squared spread on the patch suffices. Each entry of the Hessian is then harmonic because $\Delta U$ is constant, and applying $\Delta$ to the constant squared Hessian norm gives $`2\|U'''\|^2=0`$.

**A finite readout of relative response.** In the four-field experiment of Section 2, the difference of the two probe entries $U_{d_1d_1}-U_{d_2d_2}$ at the launch is $2s$. The load from the initially equal probes contributes a common offset. Changing the source sign reverses the difference. This is exactly the sort of dependence that universal agreement of the aligned relative responses would forbid.

For ideal pulses with zero initial velocity, a known third time derivative bound $M$ and a total displacement reading error $\delta$ in the transported frame, the two-time estimate $2[y(0)-y(T)]/T^2$ has error at most $MT/3+2\delta/T^2$ for $E y(0)$ by Taylor's formula. Taking very small times can make the inference less reliable. Neither the complete frame calibration nor exact access to an open set of launches follows from bounded memory.

## 5. Scope and replay

The first calculation uses Einstein evolution as an input. The rigidity result keeps the base geometry prescribed during linearization. A theory in which metric and matter perturbations mix requires additional work. The transient record involves classical preparations and a coarse read, with no derivation of quantum probabilities. None of the tests establishes that every observer requires complete polarization access or load-independent relative response. What these results allow is a constructive alternative to demanding perfect sameness. Measure how a response changes when another field, including an observing device, is loaded. Those changes can identify the coupling.

Run **python -B check.py** with Python 3.12 and assertions enabled. No third-party packages or external data are required. The script uses 55-digit arithmetic for the expanding model and second differences of its recorded amplitudes. It checks the exact rescaling against a separate integration. The fourth-order polynomial test polarizes $`2\mathrm{tr}(S^2)-(\mathrm{tr}\, S)^2`$ directly to check the traceless part of (4). Additional tests include the clock crossing, the earlier spectator contrast, examples of (3) and exact tensor reconstructions in dimensions two through eight. The force and geometry theorems are written arguments. The numerical histories are illustrative calculations. No priority claim or laboratory confirmation is implied.
