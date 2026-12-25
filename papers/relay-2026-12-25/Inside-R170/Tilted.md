# A clock made partly from the probe

**The Bounded Observer · R170 · Conditional result for canonical models**

[Study guide](README.md) · [Checks](Checks.md) · [Exact finite example](tilted.py) · [Output](tilted.txt)

A clock reads $T$ and a second scalar reads $\chi$. Advance two parts of the clock in one order, then repeat in the opposite order from the same preparation. Record any difference in $\chi$. Repeat with a clock that reads $T+\epsilon\chi$.

**What can be inferred?** A residual term in the law of local time advances can be completely invisible in the first experiment. If the probe's rate responds to its own momentum, the second experiment makes that term testable. In the canonical class below, order independence of the same probe in both experiments forces the scalar constraints to have zero bracket on their joint surface. A single nonzero tilt suffices. The conclusion needs neither conserved reference charges nor a measurement of every field.

This is a conditional implication. Changing the clock changes what the controller holds fixed. The two experiments require a physical reason to expect order independence in each, or a separate comparison postulate. Merely changing coordinates supplies neither.

## 1. Trial law and sign convention

Take a smooth spatial patch, compactly supported controls, canonical pairs $(T,P)$, $(R^a,P_a)$, $(\chi,\pi)$ and remaining pairs $z$. The rods $R^a$ have independent gradients. The spatial generator and one scalar density are

```math
 D_i=P\,\partial_iT+P_a\,\partial_iR^a+\pi\,\partial_i\chi+D_i^z,
 \qquad C.
```

Require the usual spatial transformation law for $C$ and the spatial generators. Assume no further constraints. Require $C$ to be local and algebraic in $P,P_a,\pi$, with $D_i^z$ independent of those momenta. Other arguments may include spatial derivatives. Work on smooth solutions of $C=D_i=0$ throughout the patch, denoted $\Sigma$. These are **initial data**. No assumption about the scalar flow preserving $\Sigma$ has been made.

In rod coordinates $R^a=x^a$ solve $D_a=0$ for

```math
 P_a=-P\,T_a-\pi\,\chi_a-D_a^z,\qquad T_a=\partial_a T,\quad \chi_a=\partial_a\chi .
```

Call the substituted scalar $c$. On a regular branch take

$$
 r=c_P=C_P-T_a C_{P_a}\ne0,\qquad
 c=0\ \Longleftrightarrow\ P=-H(T,\chi,\pi,z),\qquad \Lambda=P+H .
$$

Spatial arguments of $H$ are understood. In particular $H$ has no derivatives of $\pi$. The partials $H_\pi,H_{\pi\pi}$ are taken **after** eliminating the rod momenta, at fixed configurations and $z$. Write $F[f]=\int f F$ for a density $F$. Set $`\{q,p\}=+1`$ and $`X_F O=\{O,F\}`$.

Prescribe the local clock rate $f$ in rod coordinates, evolve the remaining pairs with $H[f]$, then reconstruct $P,P_a$ algebraically. This trial evolution follows by restricting the canonical one-form to the solved surface, where the clock term is $`-H\,dT`$. It defines comparisons even when different schedules give different answers. It does not require that every schedule be a solution of the original unrestricted Hamilton equations.

## 2. Why the rescaling works on the surface

After fixing the rods and solving $D=0$, the remaining pairs are canonical since the pulled-back one-form loses $`P_a\,dR^a`$. For the bracket of two scalars, reducing by these conditions also gives its original value on $\Sigma$. Indeed, the bracket matrix of $D_i$ and $R^a-x^a$ there has vanishing diagonal blocks and invertible mixed blocks. Each correction in the Dirac bracket therefore contains a scalar bracket with a spatial generator, zero on $\Sigma$ by covariance. These statements apply to smeared functionals. Derivatives of vanishing constraints vanish on the whole patch.

At a fixed solution factor

```math
 c=b\Lambda,\qquad
 b=\int_0^1 c_P(-H+s(P+H),\ldots)\,ds,\qquad b|_\Sigma=r .
```

The dots stand for the unchanged arguments. For **any** variation at this solution, even one pointing off the surface, $`\delta c=r\,\delta\Lambda`$. Hence the differentials of $\Lambda[f]$ and $c[f/r]$ agree there, with $1/r$ frozen at the preparation. Terms from varying a field-dependent multiplier multiply $\Lambda$ or $c$. If the multiplier uses spatial derivatives, integrating by parts also differentiates the zero constraint, still giving zero. Spatial derivatives of the frozen multiplier itself must be retained.

Define $`B(f,g)=\{C[f],C[g]\}|_\Sigma`$. Combining the reductions gives

```math
 K(f,g)=\{\Lambda[f],\Lambda[g]\}= B(f/r,g/r)
 \quad\text{at the corresponding preparation}.
 \tag{1}
```

If $B$ has the first-order form of the earlier *Common Cone* calculation, write

```math
 W_i(f,g)=f\,\partial_i g-g\,\partial_i f,\qquad
 B(f,g)=\int W_i(f,g)\mathcal B^i,\qquad
 K(f,g)=\int W_i(f,g)J^i,\quad J^i=\mathcal B^i/r^2 .
 \tag{2}
```

Indeed $W_i(f/r,g/r)=W_i(f,g)/r^2$ since both derivatives of $r$ cancel. A further smooth nowhere-zero rescaling of $C$ multiplies $\mathcal B$ by the square of its factor and $r$ by that factor on the surface. If a rescaled constraint contains derivatives of the solved momenta, use the original algebraic representative to solve it.

There is a subtlety in differentiating (1). With $\partial_f$ denoting variation of the clock profile by $f$ at fixed remaining data,

```math
 K(f,g)=\partial_g H[f]-\partial_f H[g]+\{H[f],H[g]\}_{\chi,\pi,z}.
 \tag{3}
```

This expression is independent of $P$ even off the scalar surface. One can therefore calculate a $\pi$ derivative of $K$ by moving **along** the surface, recomputing all solved momenta. When using the right side of (1) along this family, $r$ changes with the family. Freezing it in that derivative would give a wrong result.

## 3. Which order difference is read?

For a fixed profile $f$ the operator on reduced observables is

```math
 Y_f O=\partial_f O+\{O,H[f]\}_{\chi,\pi,z}.
```

The Jacobi identity gives $`[Y_f,Y_g]O=-\{O,K(f,g)\}_{\chi,\pi,z}`$. Compare a step $t g$ then a step $s f$ **minus** a step $s f$ then a step $t g$. Both end at the same prescribed clock profile. The mixed coefficient of $st$ in the difference of the two readings of $`\chi[\rho]=\int \rho\,\chi`$ is

```math
 D(f,g;\rho)=\{\chi[\rho],K(f,g)\}
            =\delta_{\pi,\rho}K(f,g).
 \tag{4}
```

Here $\rho$ is a fixed readout density and $\delta_{\pi,\rho}$ varies $\pi$ by $\rho$ with $T,\chi,z$ held fixed. This derivative is a mathematical representation of the reading. It does not require an experimental kick of size $\rho$. Reversing the subtraction reverses all order signals below.

## 4. The tilted clock

Choose a constant nonzero $\epsilon$ with the units of $T/\chi$. The canonical change

$$
 \widetilde T=T+\epsilon\chi,\quad
 \widetilde\chi=\chi,\quad
 \widetilde P=P,\quad
 \widetilde\pi=\pi-\epsilon P
$$

preserves $`P\,dT+\pi\,d\chi`$ and the spatial generator. On the surface $\widetilde\pi=\pi+\epsilon H$. Work where $a=1+\epsilon H_\pi>0$, so the new clock runs forward for a forward first-clock rate and is also regular. The chain rule at fixed $\widetilde\pi$ gives

$$
 \widetilde r=c_P+\epsilon c_\pi=r(1+\epsilon H_\pi)=ar,\qquad
 \widetilde K(u,v)=K(u/a,v/a).
 \tag{5}
$$

Here $c_\pi=rH_\pi$ follows from the factorization. At the same initial state the same raw scalar lapse is $f/r=(af)/\widetilde r$. Also $\widetilde H_{\widetilde\pi}=H_\pi/a$, so the initial probe rate agrees. At fixed configurations a tangent variation $\delta\pi=\rho$ maps to $\delta\widetilde\pi=a\rho$. This accounts for both the schedule and readout factors.

Evaluate $a_0=a$ at the preparation and **hold the external profiles** $u=a_0 f$, $v=a_0 g$ and the weight $a_0\rho$ fixed in the tilted experiment. In differentiating (5), $a$ in the denominator varies. With

$$
 m=\delta_{\pi,\rho}\log a=\epsilon H_{\pi\pi}\rho/a,
$$

bilinearity gives the exact identity

$$
 \widetilde D(a_0 f,a_0 g;a_0\rho)-D(f,g;\rho)
 =-K(mf,g)-K(f,mg).
 \tag{6}
$$

The derivative of $K$ itself cancels. No locality assumption on the bracket kernel is needed for (6). When (2) holds,

```math
 \widetilde D(a_0 f,a_0 g;a_0\rho)-D(f,g;\rho)
 =-2\epsilon\int W_i(f,g)\,J^i\,H_{\pi\pi}\rho/a .
 \tag{7}
```

In fact $W_i(mf,g)+W_i(f,mg)=2m W_i(f,g)$, including when $m$ is spatially variable. Thus (7) still holds if $J$ contains derivatives of $\pi$.

## 5. Inference and its scope

**Two-clock test.** Suppose the mixed order difference vanishes in each clock separately for every pair of compact profiles and every local readout of the probe, at each preparation on an open branch. It is sufficient, as a different hypothesis, that the two signals in (6) agree with the specified matching.

* On any patch where $H_{\pi\pi}\ne0$, choose a smooth compact $m$ equal to one on the supports of $f,g$. This is realized by $\rho=ma/(\epsilon H_{\pi\pi})$ there, extended by zero. Equation (6) becomes $0=-2K(f,g)$. Since $r$ is invertible, (1) gives $B=0$ for all controls in the patch. This argument even applies to a finite set of responsive sites.
* With the local form (2), one fixed nonvanishing weight $\rho$ and its matched tilted weight suffice. For $L^i=J^i H_{\pi\pi}\rho/a$, integrate $\int W_i L^i=0$ by parts against arbitrary $f$. This gives $2L^i\partial_i g+g\partial_i L^i=0$. Set $g$ to zero at the point with arbitrary gradient there, giving $L=0$. Thus the exact condition measured by (7) is $H_{\pi\pi}J=0$. Continuity extends $J=0$ to the closure of the responsive set in position and preparation space. An open region where the response vanishes needs another probe or premise.

Only infinitesimal mixed coefficients enter. If every forward nonnegative compact profile is implementable, differences of those profiles span the signed tests by bilinearity. A single uniform lapse, disjoint supports alone, or just a finite list of unresolved averages generally gives less information.

Conversely, if $B=0$ for every preparation on an open reduced branch, (1) and (5) vanish identically there, so both readings vanish. A bracket accidentally zero at one state can still have a nonzero derivative there. The open-branch qualification matters.

**Connection to the physics claim.** This supplies a sufficient comparison for the on-surface premise in *Common Cone*, *Data* §§1–3, without the reference shift symmetries of its charge test. It costs an extra scalar or an existing available probe, two controllable clocks, regular rods and sufficient response. To use the subsequent classification one must separately check its three-dimensional metric and curvature ansatz, original regular clock branch, coverage of its open family of preparations and nonzero gravitational divergence coefficient. This result by itself selects no metric signature, particle content, single propagation speed or universal dynamics.

## 6. What matching means physically

The strongest clean interpretation is to test **zero within each protocol**. Start with copies of the same allowed data. Under $T$ control, prescribe increments of $T$ and compare the two final probe readings. Under $\widetilde T$ control, prescribe increments of $\widetilde T$ and compare those two final probe readings. The endpoint clock is fixed within each pair. The argument never requires the finite trajectories of the two protocols to coincide. If all local orders are tested separately in each protocol, the matched profiles in (6) are just particular choices among them.

An alternative interpretation asks for equality of possibly nonzero signals across protocols. A small probe separation $\Delta\chi$ at equal $T$ induces a clock mismatch $\epsilon\Delta\chi$ in $\widetilde T$. At the common initial rate $d\chi/dT=H_\pi$, moving to equal $\widetilde T$ changes the separation to $\Delta\chi/a$ to first order. This motivates the weight $a_0\rho$ for comparing a mixed-order gap. It does **not** prove the equality. The change in which increments are prescribed may alter the evolution itself.

In particular, replaying an original trajectory with the tilted label gives a rate $a(\text{current state})f$. This is generally feedback. Its derivatives enter the commutator. Equations (4)–(7) use frozen external profiles, including during the second leg. If one differentiates the identity $\widetilde K(af,ag)=K(f,g)$ while updating both numerator profiles with the state, the two terms on the right of (6) are cancelled by control derivatives. That exercise yields no test. Likewise, assuming arbitrary unreduced scalar flows already preserve all constraints would assume $B=0$ at the outset.

**A diagnostic for inequivalent protocols.** A difference is even possible at first order in the momentum. Define $E_f$ by $\int g E_f=K(g,f)$. In the local case,

$$
 E_f=2J^i\partial_i f+f\partial_iJ^i,\qquad
 \widetilde E_{a_0 f}=E_f/a_0 .
$$

The second equality follows directly from (5), or by retaining the derivatives of $a$ in the first expression. In the rod-reduced phase space the unrestricted vector $X_{\Lambda[f]}$ moves $\Lambda$ at rate $E_f$. The reconstructed evolution therefore subtracts $E_f$ from its $P$ rate to maintain $P=-H$, leaving the other components unchanged. At the base state $X_{\widetilde\Lambda[a_0 f]}=X_{\Lambda[f]}$ by equality of their differentials there. But correcting the $\widetilde P$ rate at fixed $\widetilde\pi$ changes the original $\pi$ too, since $\pi=\widetilde\pi+\epsilon\widetilde P$. Consequently

$$
 \dot\pi_{\text{tilted protocol}}-\dot\pi_{\text{original protocol}}
 =-\epsilon E_f/a_0 .
 \tag{8}
$$

This exposes exactly what could go wrong in claiming that the experiments are physically identical. If the raw momentum rate can itself be read and is independently required to agree for every matched advance, (8) already forces $K=0$, even for an affine probe. That is a separate, strong condition. No such agreement was used in (6).

## 7. Counterexamples and practical limits

In rod coordinates take

```math
 H=\tfrac12\pi^2+b\,\partial_1 T,\qquad b\ne0\text{ constant}.
```

A spatially covariant version before gauge fixing has $C=P+\pi^2/(2w_R)+b w_R e_1^i\partial_iT$ where $w_R=\det(\partial_iR^a)>0$ and $e_1^i\partial_i R^a=\delta_1^a$. Direction 1 comes from a material rod label. This is a trial scalar model outside the nonzero gravitational response classification. Here $J^i=b\delta^i_1$ and $K$ is independent of the dynamical data. Every ordinary first-clock order difference on the remaining canonical fields vanishes. The tilted difference in (7) detects this current because $H_{\pi\pi}=1$.

Replace $\pi^2/2$ by $v\pi$ with constant $v$ and $1+\epsilon v>0$. Both probe order tests now vanish for the same nonzero current. Thus the response condition cannot simply be dropped. If $a=0$, even local inversion fails. If momenta enter through spatial derivatives, the pointwise multiplier $a$ can become an operator and the proof needs revision.

**Feasibility.** An implementation would need a material array resolving at least two overlapping nonuniform advances, repeatable preparations, local readout of $\chi$ at each rod and an independently controlled combination of $T$ and $\chi$. The controller and its energy or disturbance must be represented consistently in the trial law. Merely computing $T+\epsilon\chi$ from a stored trace cannot perform the second intervention. An experimental estimate would compare reversed sequences as both step sizes shrink, checking that the difference scales as their product. In the local case, for a known constant $m\ne0$ on the tested supports, a calibrated bound $\eta$ on the absolute difference of the mixed coefficients implies $|K(f,g)|\le\eta/(2|m|)$ for that pair. Weak probe response makes the inference ill-conditioned. Finite resolution constrains the tested profiles only. No physical apparatus or observation is asserted here.

## 8. Exact check independent of the continuum product rule

The [script](tilted.py) uses a periodic five-site ring, a centered difference $D_x$ and rational arithmetic. It forms the gradients of each smeared constraint in the canonical variables and contracts them with the symplectic form. For $H=H(\pi,D_x T,D_x\chi)$ let $v,h,w$ denote its three partials. Implicit differentiation of

```math
 \widetilde H=H(\widetilde\pi-\epsilon\widetilde H,\,
 D_x\widetilde T-\epsilon D_x\chi,\,D_x\chi)
```

gives $(\widetilde v,\widetilde h,\widetilde w)=(v,h,w-\epsilon h)/a$. The code differentiates these gradients under the matched momentum variation, evaluates both readings and separately checks the right side of (6). It also computes (8) by reconstructing the two clock momentum rates. It never replaces a discrete derivative of a product by a continuum product rule.

For controls on sites 0 and 1 and readout on site 0 the [recorded values](tilted.txt) are

| Model | $K$ | First reading | Tilted reading | Difference from (6) |
| --- | ---: | ---: | ---: | ---: |
| Constant current, quadratic probe | 1 | 0 | $-1/5$ | $-1/5$ |
| Constant current, affine probe | 1 | 0 | 0 | 0 |
| Variable current and gradient couplings | $3/4$ | $1/4$ | $-1/20$ | $-3/10$ |
| Zero bracket | 0 | 0 | 0 | 0 |

There are ten distinct basis pairs and six readout profiles per model. This finite calculation checks the signs, the matching factors and the failure cases. The continuum argument is the derivation above.
