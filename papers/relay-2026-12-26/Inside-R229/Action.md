# Which local gravitational action can reproduce a material record?

**Daniel John Murray · The Bounded Observer · R229 · Analytical draft for independent review**

[Overview](README.md) · [Exact construction](Event.md) · [Action check](action.py) · [Formal scope](Checks.md)

## Result

Consider a four-dimensional metric action whose scalar Lagrangian is a smooth function $F(R,P)$ of the Ricci scalar and gravitational Pontryagin pseudoscalar. A material recorder is driven by waves that source the same metric. Can ideal records of those waves distinguish all the nonlinear terms in this two-variable family, even if the recorder's equation of state is unknown?

**Yes, locally, under explicit rank and matter conditions.** We construct an analytic solution of the coupled Einstein, scalar and fluid equations. An open patch of its ideal internal records forces any admissible alternative action to have

$$
 F(R,P)=aR+bP+c,\qquad a>0
$$

on a two-dimensional open set of sampled curvature values. The $bP$ term has zero bulk variation for constant $b$. The remaining metric equation is Einstein's with a possible cosmological constant and a rescaled coupling. The alternative may use additional gravitational initial data. It has to reproduce the record.

A single event suffices to certify that the two local inversions are nonsingular. The conclusion about functions requires a **neighbourhood of histories**. It does not follow from one reading or from the count of components in a symmetric matrix.

The action family is established. For field equations and earlier perturbation work see [Motohashi and Suyama, section II](https://arxiv.org/pdf/1107.3705). Here the task is the inverse determination of the action from a specified coupled recording experiment. We make no priority claim for the action, the topological identity or the use of wave ratios.

## 1 · Information supplied

Use signature $+---$, $\varepsilon^{0123}=1/\sqrt{|\det g|}$ in an oriented chart and $`R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}+\Gamma^a_{ce}\Gamma^e_{db}-\Gamma^a_{de}\Gamma^e_{cb}`$. Write

$$
 P=\tfrac12\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef}.
$$

All admissible models have a smooth metric, its Levi-Civita connection, a congruence of identifiable material lines and the following local properties.

* Fourteen real components satisfy $(\Box_g+\mathcal V)\Phi_i=0$ with a common scalar potential. The inverse need not know the potential. No channel mixing or additional vector drift is allowed.
* A counter advances by $U(t)=\lambda\Phi_0^2$ for the unit material velocity $U$. Equatorial pointers store phase with proper rates $\lambda\Phi_i^2$. The same positive constant $\lambda$ applies to the channels. Exact local phase histories, or the limit of arbitrarily fine gated ensemble records with the phase branch known, supply the ratios squared. Labels of material lines give coordinates, with no prescribed distance or angle. Work in a small patch before any component vanishes.
* Apart from $\sum_i d\Phi_i\otimes d\Phi_i$ with a common positive constant normalization, all stress lies in the span of $g$ and $U^\flat\otimes U^\flat$. This permits unknown isotropic pressures, potentials and densities. It excludes additional energy flux or anisotropic stress in this frame. Gravity couples with a constant positive coefficient.
* The metric action is local, depends only on $R,P$ and has no explicit derivatives of curvature. The measured neighbourhood is regular enough to take the derivatives below. The alternative need not have the spatial symmetries, equation of state, density calibration or extra gravitational initial values of the generator.

The apparatus is an effective classical continuum with quantum expectation values in its source. These assumptions are substantial. A bounded memory by itself does not supply them.

## 2 · Recover geometry before selecting its equation of motion

Write $r_i=\Phi_i/\Phi_0$ using consistent local signs. The data give $r_i^2=\partial_t\theta_i$ and $r_0=1$. In comoving coordinates $(t,y^1,y^2,y^3)$, $\sqrt{g_{tt}}=1/(\lambda\Phi_0^2)$. Subtract the reference equation times $\Phi_i$ from the $`i`$th equation times $\Phi_0$. The potential drops out and

$$
 \partial_a(M^{ab}\partial_b r_i)=0,\qquad
 M^{ab}=\frac{\sqrt{|\det g|}}{\sqrt{g_{tt}}}g^{ab}.
$$

Take rows of the ten symmetric second derivatives and four first derivatives of the thirteen ratios, doubling mixed second derivatives. Assume rank thirteen. The matrix $M$ and its four column divergences are determined jointly up to a multiplier. Two candidates have $\widetilde M=fM$. The multiplier is locally smooth by taking a ratio of nonzero entries. Their divergences must be related by the same factor, so $M^{ab}\partial_a f=0$. Invertibility forces $f$ constant on the connected patch.

Writing $D=M^{-1}$ gives $g=D_{tt}D/|\det D|$ by direct substitution in four dimensions. The signature selects the sign and one positive global unit remains. This is the wave inverse used in R227. [Event §1](Event.md) proves its rank assumption in the same example as the action test.

Choose a representative metric and form $\psi_i=r_i g_{tt}^{-1/4}$ and $K=\sum_i d\psi_i\otimes d\psi_i$. The tensor $K$ is independent of the constant sign choices. In detail if the true metric is $s^2g$, then $\Phi_i=\psi_i/\sqrt{\lambda s}$ up to sign. Its metric action expressed in our variables is proportional to $s^4 F(s^{-2}R,\pm s^{-4}P)$. The sign permits a reversed orientation. The coefficient of $K$ after pulling back the metric equation is a positive constant. Absorb this coefficient in the definition of the fitted action. This operation preserves affinity. It does not determine an absolute mass or length.

## 3 · Build the ten columns

For any scalar $z$ set $`A(z)_{ij}=g_{ij}\Box z-\nabla_i\nabla_j z`$. Define $C(z)$ by lowering the two free indices in

```math
 C(z)^{ij}=2\,\mathrm{Sym}_{ij}
 \left[
 \varepsilon^{aicd}\left(
 (\nabla_a\nabla_f z)R^{fj}{}_{cd}
       +(\partial_a z)\nabla_f R^{fj}{}_{cd}
 \right)\right],
```

where the symmetrization includes division by two. Both maps kill constant arguments. Varying the action with respect to the inverse metric gives

```math
 \mathcal E(F)=F_R\,\mathrm{Ric}
       -\tfrac12(F-PF_P)g+A(F_R)+C(F_P). \tag{1}
```

**Check of the parity term.** The density $\sqrt{|g|}P$ equals $`-[abcd]R^e{}_{fab}R^f{}_{ecd}/2`$ with the alternating symbol. Its variation with a fixed weight $z$, integrated once by parts and using the curvature Bianchi identity, gives $`2\sqrt{|g|}(\partial_a z)\varepsilon^{abcd}\delta\Gamma^e_{bf}R^f{}_{ecd}`$. For a covariant metric variation $h$ the connection term contracts to $`R^{fj}{}_{cd}\nabla_f h_{bj}`$. Integrate again and pass to inverse metric variation to obtain $C(z)$. A constant weight contributes only a boundary term. Use $`\nabla_f R^f{}_{jcd}=\nabla_c\mathrm{Ric}_{jd}-\nabla_d\mathrm{Ric}_{jc}`$. [An independent action calculation](Event.md) verifies every component without this substitution.

At the event under study freeze $`R_*,P_*`$ to their values there and put $`r=R-R_*`$ and $`p=P-P_*`$. Define a ten-column map into symmetric covariant tensors. Here $\xi=U^\flat$ in the chosen unit.

| Slot | Column | Coefficient |
| ---: | --- | --- |
| 0 | $g$ | Free isotropic term |
| 1 | $\mathrm{Ric}$ | $F_R$ |
| 2 | $A(r)$ | $F_{RR}$ |
| 3 | $A(p)+C(r)$ | $F_{RP}$ |
| 4 | $C(p)$ | $F_{PP}$ |
| 5 | $A(r^2/2)$ | $F_{RRR}$ |
| 6 | $A(rp)+C(r^2/2)$ | $F_{RRP}$ |
| 7 | $A(p^2/2)+C(rp)$ | $F_{RPP}$ |
| 8 | $C(p^2/2)$ | $F_{PPP}$ |
| 9 | $\xi\otimes\xi$ | Free flow term |

Apply the chain rule in (1) at $r=p=0$. Since both operators use at most two derivatives, the table is exact without a Taylor remainder. The values of $F$ and $F_P$ in the algebraic metric term enter slot zero, along with the unknown isotropic matter. The last column accounts for the unknown coefficient of the flow stress. In the normalization of section 2 the equation reads

$$
 \boxed{\quad \mathcal M z=K.\quad} \tag{2}
$$

The matrix consists entirely of geometrical data and the flow. The right side comes from the wave histories. This gives an inverse test that can be applied without inserting the Einstein coefficients first.

## 4 · What is forced

Suppose (2) has full rank at an event where $dR\wedge dP\ne0$. These conditions persist in a neighbourhood. Their meanings are independent of the chart, since the columns transform together as symmetric tensors and the second condition tests the rank of two scalar differentials. Constant unit changes rescale columns by nonzero factors.

For **any data**, slots 1 through 8 are now unique candidate derivatives in the common normalization. Test that they depend only on $R,P$, that the derivatives of slot 1 are slots 2 and 3, that the derivatives of slots 2, 3, 4 are respectively the pairs (5,6), (6,7), (7,8), and that corresponding values agree on all fibres of the curvature map. Violations exclude this model class under the recording and stress hypotheses. On a rectangle passing the tests, integrate the closed one-form $`z_3\,dR+z_4\,dP`$ to obtain $F_P$ up to a constant. Now integrate $`z_1\,dR+F_P\,dP`$ to obtain $F$ up to an additive constant. The remaining ambiguities are precisely $bP+c$ at this stage. The matter and its evolution require their own consistency tests. A successful derivative fit does not guarantee a realizable medium.

For the **Einstein data** the generating law has $F_R=1$ and all higher derivatives zero in the chosen units. It supplies a solution of (2). Every fit has those same derivatives wherever the matrix stays nonsingular. By the submersion theorem the curvature image contains an open rectangle. There $F_R=1$ integrates to $F=R+B(P)$, and $F_{PP}=0$ gives $B(P)=bP+c$. Restoring the positive normalization gives the announced result. In particular even a mixed term or a smooth correction that is flat at one point cannot change the action nonlinearly inside this rectangle. Smoothness alone says nothing about its values outside the observed domain.

[The construction](Event.md) has $R=-3/8$, $P=48$, a spatial curvature minor of 1536, wave determinant $3/4096$ and

$$
 \det\mathcal M=-206387368315475783544245800960/3 .
$$

[Lean](Record.lean) checks that this particular matrix has zero kernel and, separately, that the stated coverage and response hypotheses imply an affine law on an open rectangle. The derivation of the equations, the existence and curvature calculation, continuity and the passage to an open image are mathematical arguments outside those proofs.

## 5 · Physical meaning and boundary

The old homogeneous data never sampled a nonzero $P$. They contained no evidence against a $P^2$ correction. Here spatial differences in expansion introduce a second independent curvature reading. The gravitational response can then be separated from both the isotropic and comoving parts of the material stress.

A change in the wave kinetic normalization that varies across spacetime, a second unmeasured streaming fluid, nonminimal curvature couplings, geometric torsion or actions depending on additional invariants or derivatives can invalidate this inverse. The result concerns classical metric histories inferred from ideal ensemble data. Fourth derivatives of a reconstructed metric are especially demanding. No claim about the viability of an arbitrary higher-derivative theory, the empirical truth of Einstein gravity or the uniqueness of the physical laws of our universe follows from this test.

[Twist](Twist.md) gives a different family of experiments and a separate sufficient-data premise. [Ripple](Ripple.md) and [Curvature](Curvature.md) exhibit the mechanism of response for a specific correction. Those finite-window calculations do not furnish the derivatives needed in (2).