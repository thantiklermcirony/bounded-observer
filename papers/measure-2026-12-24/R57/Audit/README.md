# Three rods can agree in pairs and disagree together

**R57 · Independent audit of the charge and averaging arguments**  
[Exact checks](check.py) · [Transcript](results.txt)

## Verdict

I found no contradiction within the stated local, regular, additive class. I found a physical obstruction to inferring that class from a collection of simpler measurements. A generally covariant interaction of the three position fields can preserve all of the following.

* The full lapse bracket and every successful first-rod charge comparison.
* The action and its first three variations at every configuration where the three spacetime gradients span at most two dimensions. These include tests using any one or two rods with the rest absent.
* An expanding solution with all three rods present, equal in length and mutually perpendicular. The whole history, stress and first constitutive derivatives agree with free rods.

The interaction changes the propagation speeds of small waves on the loaded solution. With a small change of angle it changes the relation between the physical clock and the volume rate. Both predictions below use initial data satisfying the gravitational constraints. The counterexample needs no new field, preferred spatial direction, gravitational momentum derivatives, or change of lapse. It does need a **joint** material response. This is a limit on what measurements select, not a competing derivation of gravity.

### Where the older proofs use their inputs

1. **Joint-Geometry, Curvature §§1–6.** Inserting the Ricci variation into the trace-subtracted multiplier gives the polarized cofactor with the stated sign. At scalar curvature alone, $D=-2F_R I$ recovers the trace subtraction. The transverse curvature tests respect the contracted Bianchi condition. I found no missing rank case in the cofactor argument. Its momentum identity uses independent rod stresses and accessible variations of the constrained data. Conservation on a smaller collection of histories alone cannot justify those variations.
2. **Record-Law, Charge §§2–5 and Selection §§2–4.** Substitution of $N=f/r$ in the compensating charge rate gives exactly the density $\mathcal B/r^2$. The ramp subtraction cancels its divergence at matched base states. The inference to a sum of separate scalar laws uses more. In particular, agreement of an entire material differential on an open part of the constraint surface is much stronger than independent calibrations of the component laws. The example below violates that agreement at tilted loads.
3. **Inside-Frame, Selection and Pooling.** The disjoint-support finite difference recovers an additive functional of the stipulated local input. The two-reading proof recovers an affine relation between the two stipulated outputs. Neither argument determines which local variables are sufficient. A joint contribution supported where rods coexist has zero mixed finite difference under spatially disjoint changes on a fixed background. This last statement concerns the local contribution alone. Eliminating constraints can induce other terms.

There is a separate ambiguity of representation. On the common constraint surface, multiplying the scalar constraint by a smooth nonzero scalar rescales the lapse inversely. Also, replacing a weight-one scalar density $\mathscr C$ by $\mathscr C+\alpha h^{ij}D_iD_j/\sqrt{\det h}$ adds derivatives of gravitational momentum through the spatial constraint $D_i$. The value and first variation of the added density vanish when $D_i=0$, so this changes no reduced comparison. It cannot furnish a physically distinct prediction. The angle test below does.

## 1. A material law invisible to the charge

Use signature $-+++$, $8\pi G=1$, zero cosmological constant and Einstein gravity. Add a massless canonical shift clock $T$ with Lagrangian $-\partial T\cdot\partial T/2$. For the three shift fields $\phi_a$ form the spacetime Gram matrix
$$
 C_{ab}=\partial\phi_a\cdot\partial\phi_b,\qquad
 D=C-\tfrac13\mathrm{tr}(C)I,\qquad
 S(C)=\tfrac{\epsilon}{4}(\det C)^2\mathrm{tr}(D^2).
$$
Take the rod Lagrangian per spacetime volume to be

```math
 L=-\tfrac12\mathrm{tr}\, C+S(C).
```

The letter $D$ now denotes a trace-free matrix, distinct from the spatial constraint $D_i$. Use fixed field and energy units, so the displayed gradients and coupling are dimensionless. In dimensional variables the coefficient of the sixteenth power of the gradient carries fourteen inverse powers of the gradient scale relative to the free term. The two cases are $\epsilon=0$ and $1/4$. Both have internal orthogonal symmetry. This polynomial is an illustrative local constitutive law. Only regular branches near the tested data are needed.

Write $R_{ai}$ for spatial gradients in an orthonormal frame and $v_a$ for normal velocities. Then $C=RR^\mathsf T-vv^\mathsf T$. Set $B=-2\partial L/\partial C$ using the trace pairing. Since $B$ is symmetric, the momenta per spatial volume and derivatives of the Legendre transform $E=q\cdot v-L$ satisfy
$$
 q=Bv,\qquad E_q=v,\qquad E_R=BR,\qquad
 \sum_a E_{q_a} E_{R_{ai}}=\sum_a q_aR_{ai}.
$$
The last equality is the entire matter coefficient of the antisymmetrized lapse derivative, with the usual density factor restored in coordinates. It follows directly by varying the gradient term and integrating by parts. The clock obeys the same identity separately. There are no derivatives of the metric in the material action, so its cross terms with the gravitational momentum derivative are symmetric in the two lapse factors. Thus the usual spatial generator occurs in the full bracket for **both** laws. In the notation of Record-Law, $\mathcal B=0$ on the constraints. Measuring this current at more settings, even overlapping ones, cannot distinguish them.

Why does pair calibration miss it? The Gram determinant is the signed squared norm of the exterior product of the three spacetime gradients. Whenever they have rank at most two this exterior product vanishes, so $\det C$ starts at order at least two in any smooth perturbation. Its square then starts at least at fourth order. This also holds under simultaneous metric variation. It makes the action jets through degree three identical and the same holds for regular Legendre duals. The argument includes homogeneous purely temporal gradients. It does not say that three linearly independent null or nearly null gradients have the same property.

## 2. Exact expanding background and a wave discriminator

On a spatially flat expanding patch use $ds^2=-dt^2+b(t)^2d\mathbf x^2$, $\phi_a=k x^a$ and $\dot T=Q/b^3$ with $Q>0$. Write $K=k/b$ and $H=\dot b/b$. Here $v=0$ and $C=K^2 I$. Therefore $S$ and all its first derivatives vanish. In both models the rod currents have zero temporal component and spatially constant flux. The clock current is conserved. The common solution satisfies
$$
 3H^2=\rho=\tfrac12(3K^2+Q^2 b^{-6}),\qquad
 p=\tfrac12(-K^2+Q^2 b^{-6}),\qquad
 \dot\rho=-3H(\rho+p).
$$
These are the full isotropic Einstein equations on the positive branch, since differentiating the first gives $2\dot H=-(\rho+p)$. This common family can be followed through $`0<K\le1`$. It is unnecessary to evolve the polynomial law to arbitrarily high loads.

Freeze the coefficients for a characteristic calculation. A spatial gradient perturbation $z n^\mathsf T$ with unit polarization $z$ in rod space and unit wave direction $n$ gives

```math
 \delta C=K(zn^\mathsf T+nz^\mathsf T),\qquad
 \|(\delta C)_{\rm tf}\|^2=2K^2(1+(z\cdot n)^2/3).
```

Here the background identifies the two frames. At $v=0$ there is no first-order velocity contribution to $C$, so the time Hessian is the identity. The interaction subtracts $\epsilon K^{14}(1+(z\cdot n)^2/3)$ from the free gradient coefficient. Hence
$$
 c_T^2=1-\epsilon K^{14},\qquad c_L^2=1-\tfrac43\epsilon K^{14}.
$$
At $K=1$ the interacting values are **$3/4$ and $2/3$**, versus $1$ and $1$. All are positive. These are local principal speeds, not finite-path arrival times. In harmonic coordinates the Einstein equations have no second derivatives of the rods in their source, while the rod equations involve at most first derivatives of the metric. Thus there is no mixed second-order metric block that removes these characteristics. Comparing the two speeds or comparing to the canonical clock cone eliminates a common lapse factor. Independent additive scalar laws satisfying the separate flux law of Joint-Geometry, Rods §2 give unit transverse speed at zero rod momentum on a regular branch. The transverse departure alone would reject that inference here.

## 3. An angle test on constrained initial data

A second test uses only homogeneous initial readings. Work on a flat spatial patch and take zero rod velocities and momenta. The three constant gradient rows are
$$
 R_1=(\sqrt{1-s^2},s,0),\qquad R_2=(0,1,0),\qquad R_3=(0,0,1).
$$
They are gradients of linear fields. Their lengths remain one, and $s$ is the cosine of the angle between rods 1 and 2. The reference chart is invertible. Each independent, rotationally invariant rod law assigns unchanged energy to this variation at fixed momenta. But here $\det C=1-s^2$, $\mathrm{tr}(D^2)=2s^2$ and
$$
 E_{\rm rods}=\tfrac32-\tfrac12\delta,\qquad
 \delta=\epsilon s^2(1-s^2)^2.
$$
This dependence at fixed lengths also proves failure of the full material differential matching condition on the nearby open branch. The free energy differential annihilates an angle change. The interacting one does not for small nonzero $s$.

Take a spatially uniform clock with momentum per volume $q_0>0$. Use a constant gravitational momentum per volume $X=-H I$. In the convention $`F=2[\mathrm{tr}(X^2)-(\mathrm{tr}\,X)^2/2]-\mathcal R/2`$, one has $F=-3H^2$. All spatial constraints hold everywhere since the divergence of $X$ and every material momentum flux density $\sum q_a R_{ai}+q_0\partial_iT$ vanish. The scalar equation is precisely
$$
 3H^2=(3+q_0^2-\delta)/2 .
$$
The clock derivative is $q_0\ne0$. The following are two separate comparisons with the free baseline at $H^2=2/3,\ q_0=1$.

| Held fixed in the comparison | Free rods | Joint rods |
|---|---:|---:|
| Geometry and initial expansion | $q_0^2=1$ | $q_0^2=1+\delta$ |
| Geometry and initial clock momentum | $H^2=2/3$ | $H^2=2/3-\delta/6$ |

“Geometry” here means the intrinsic metric. With $s=1/16$ and $\epsilon=1/4$, $\delta=65025/67108864$. For the first row, the relational rate $d\log V/dT=3H/q_0$ changes by a factor $1/\sqrt{1+\delta}$. This is not an arbitrary lapse rescaling. For the second row, the decrease in $H^2$ is $21675/134217728$. Holding both $H$ and $q_0$ fixed instead would compare one valid preparation with an invalid one.

All these data can be taken spatially constant on the gradient and metric level on $\mathbb R^3$. Only a local patch is claimed. With tilted gradients the stress need not remain isotropic. A spatially homogeneous metric with a general positive definite spatial matrix permits continuation for a short time. The spatial fluxes remain homogeneous, the rod velocities can stay zero, and the clock momentum density stays constant. Einstein evolution reduces to smooth ordinary differential equations near the positive initial metric, with the spatially homogeneous Hamiltonian constraint preserved by stress conservation. No tilted isotropic history is assumed.

## 4. Local stability at the angle test

One could hide a mismatch in an unstable mode. The following bounds exclude that explanation at the tested preparations. Take $\epsilon=1/4$, $|s|\le d=1/16$, and $v=0$. Use the Frobenius norm on matrices. Define
$$
 U=C^{-1},\quad a=\mathrm{tr}(D^2)=2s^2,\qquad
 A=I-\epsilon(\det C)^2(aU+D).
$$
The eigenvalues of $C$ are $1,1-s,1+s$. Since $A=I-2S_C$ is the kinetic Hessian, we have
$$
 A\succeq [1-\epsilon(d+2d^2/(1-d))]I=(943/960)I.
$$
The time-space mixed Hessian vanishes by velocity reflection. For a gradient variation $P$ set $L_1=PR^\mathsf T+RP^\mathsf T$ and define

```math
 c=\|(L_1)_{\rm tf}\|^2,\quad
 b_1=\mathrm{tr}(D L_1),\quad
 t_1=\mathrm{tr}(U L_1),\quad
 r_1=\mathrm{tr}(U L_1 U L_1).
```

Two derivatives of the squared determinant and the trace-free norm give

```math
 S_{CC}[L_1,L_1]=\tfrac{\epsilon}4(\det C)^2
 \underbrace{[2c+8 t_1 b_1+(4t_1^2-2r_1)a]}_{J}.
```

The negative spatial Hessian of the Lagrangian evaluated at $P$ is $\mathrm{tr}(P^\mathsf T A P)-S_{CC}[L_1,L_1]$. The term from $2PP^\mathsf T$ in the second derivative of $C$ is included in $A$.

For rank one $P=zn^\mathsf T$ with both vectors unit, put $p=Rn$. Then
$$
 c=2|p|^2+\tfrac23(p\cdot z)^2,\qquad
 |b_1|\le2d\sqrt{1+d},\quad |t_1|\le2/\sqrt{1-d},\quad
 0\le r_1\le4/(1-d).
$$
Indeed $1-d\le|p|^2\le1+d$, $U^{1/2}R$ is orthogonal and $`r_1=\|U^{1/2}L_1U^{1/2}\|^2`$. Using $\sqrt{(1+d)/(1-d)}<16/15$ gives
$$
 31/20\le J\le119/15.
$$
Thus every directional stiffness is positive and strictly smaller than the kinetic form. The frozen characteristic speeds have squared values in $(0,1)$ in every direction.

Even for arbitrary $`\|P\|=1`$, $c\le4(1+d)$, $|b_1|\le2\sqrt{2}d\sqrt{1+d}$, $|t_1|\le2\sqrt{3}/\sqrt{1-d}$. These follow by Frobenius Cauchy–Schwarz applied to $L_1$ and $U^{1/2}L_1U^{1/2}$. Thus $J\le427/30<15$. The full gradient energy Hessian is bounded below by $943/960-15/16>0$. These are local principal and quadratic energy statements. They give no global stability claim, and they need not hold for arbitrary large gradients.

## 5. Reproduction and decision

Run **python -B check.py** with the standard library and assertions enabled. The replay checks the rational bounds and both scalar constraints, then obtains direct Lagrangian derivatives by exact polynomial interpolation on rational probes. A rank-one change of the spacetime gradients varies their exterior product at most linearly, so the Gram determinant varies at most quadratically. The action along these tests has degree at most eight. Nine evaluation points give the exact first and second derivatives. The script verifies the interpolation weights on every monomial through degree eight. The finite examples check the formulas rather than replacing the all-angle proof.

**Decision for a new experiment.** Charge conservation tests constraint consistency. To check independence of the rods, also measure a transverse speed under simultaneous load or change an angle while holding individual lengths fixed and filling the clock constraint. Agreement in a true one-material-field model remains compatible with this result. What fails is the extrapolation from isolated calibrations to unconditional independence when several fields coexist.
