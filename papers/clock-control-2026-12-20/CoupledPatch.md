# An exact local test with matter and geometry coupled

[Wave calculations](WaveSources.md) · [Gravity probes](WorkAccess.md) · [Light probes](JointLaw.md) · [Symbol checks](CoupledPatch.py) · [Transcript](CoupledPatch.txt)

**21 December 2026 · Local analytic construction.** The earlier calculations left a specific concern. A change of matter possible on a prescribed geometry might stop being possible once the geometry responds. We can answer this for one choice of dynamics. This is a consistency test of those dynamics. Using it to derive the same equations from bounded observation would be circular.

## 1. Claim and scope

**[P]** Use the classical Einstein, Maxwell and minimally coupled massive complex scalar equations in 3+1 dimensions, locally with real analytic data. Use 25 independent scalar lanes of unit rest energy with the indicated signed charges. Equivalently take a multiplet with no direct couplings between components. Choose signature $(+---)$, normalizations $G+\Lambda g=\kappa(T+S)$ with fixed nonzero $\kappa$, $S$ the electromagnetic stress of [JointLaw](JointLaw.md), $\nabla_a F^{ab}=j^b$, $F=dA$ and $(D_aD^a+1)\phi_i=0$, with $D_a=\nabla_a+iq_i A_a$. Use the sources in [WaveSources](WaveSources.md) with covariant derivatives.

There is a nonempty open set of local curvature, field and first field derivative values $(R,F,H=\nabla F)$ in the space with the algebraic and cyclic identities, in a normalized frame. Near **each** such point, analytic solution comparisons can realize

* the 25 independent matter gradient changes of the single-pair wave menu, up to nonzero scalings, at fixed $g,R,F,H,T,j$,
* the ten metric polarizations of the five-direction test, changing $\nabla R$ at unchanged material gradient and the same lower data,
* the fourteen optical variations of the seven-direction test, changing $H$ at fixed $g,R,F,T,j$.

Each comparison uses its own pair of local solutions. The statement concerns values and derivatives at one event, sometimes called jets. It does not assert that one finite laboratory can switch between globally completed initial states, or that there is an actual discontinuity in an analytic field. For the optical comparison the amplitude can vary continuously, so differentiation gives the required directional identity.

## 2. A local way to solve the constraints

Use Gaussian time $ds^2=dt^2-\gamma_{ij}dx^i dx^j$, $A_0=0$ and origin $o$ with $\gamma_{ij}=\delta_{ij}$ and all metric first derivatives zero there. Write $P_{ij}=\partial_t\gamma_{ij}$, $e_i=\partial_t A_i$. We will fit a finite Taylor list at $o$ using analytic initial data on $t=0$. The constraint equations are the four time rows of the gravitational equation and Maxwell's time row. For the usual decomposition see [Gourgoulhon, chapter 4](https://arxiv.org/pdf/gr-qc/0703035). The following argument needs the leading coefficients and differential identities only.

Solve the constraints on the initial slice in direction $x^1$. Take as unknown derivatives

$$
 \partial_1^2\gamma_{22},\quad
 \partial_1P_{22},\quad\partial_1P_{12},\quad\partial_1P_{13},\quad
 \partial_1e_1 .
$$

The time-time Einstein equation contains spatial second derivatives of $\gamma$ and no differentiated $P$. The time-space rows contain first derivatives of $P$. The Gauss equation contains first derivatives of $e$. Their other metric dependence requires at most first spatial derivatives of $\gamma$. The sources contain at most first derivatives of matter and potential. At the normalized point the corresponding four gravitational columns are diagonal up to sign with magnitude $1/2$ and the electric coefficient has magnitude one. The [calculation](CoupledPatch.txt) gives the columns for second derivatives of the spacetime metric with the Einstein rows multiplied by four. Invertibility persists in a neighbourhood.

Specify the other components and scalar Cauchy functions freely and analytically. Specify the traces of the unknowns on $x^1=0$ including the value and first normal derivative of $\gamma_{22}$. Introduce its first spatial derivatives as variables and evolve its tangential derivatives by commuting them with $\partial_1$. The equations are now in analytic first-order normal form. The derivative constraints hold on the trace and propagate by construction. The [Cauchy–Kovalevskaya theorem](https://www.math.mcgill.ca/gantumur/math580f11/downloads/notes2.pdf) gives a local analytic slice. The proof uses this sideways solve only for analytic local existence. It supplies no stability under measurement noise.

For time evolution use the six spatial Einstein rows, three spatial Maxwell rows and all scalar equations, splitting complex fields into real and imaginary parts. Their acceleration matrices are invertible. On symmetric spatial accelerations the Einstein part is a nonzero multiple of trace reversal $`B\mapsto B-I\,\mathrm{tr}B`$. The electromagnetic and scalar parts are invertible wave coefficients. Again introduce spatial derivatives to reduce to first order and apply the same theorem.

The remaining equations propagate. The scalar equations imply charge conservation and $`\nabla_aT^{ab}=F^b{}_c j^c`$ by differentiating the sources and using $[D_a,D_b]\phi=iqF_{ab}\phi$. The divergence of Maxwell's residual vanishes identically on those scalar solutions, by antisymmetry and symmetry of Ricci. Its time component therefore stays zero. With all Maxwell rows solved, the field stress divergence cancels the material one. The contracted Bianchi identity then gives a homogeneous first-order normal system for the four remaining Einstein rows. Their zero initial values imply zero by analytic uniqueness.

**Fitting finite derivatives.** If a target list of derivatives satisfies the constraints to the required order, prescribe its free derivatives and trace derivatives using Taylor polynomials. Differentiation of the normal system fixes the remaining derivatives recursively in the normal direction. The same argument applies in time. Thus the solved derivatives agree with the target through each specified order. For the second-order comparisons the constraints are imposed at the event. For changes of the third metric derivatives we also match their first derivatives. For this last use one may start with the full derivative list of an existing solution and add just the homogeneous change of section 4. Trace data can agree for some comparisons even though the complete constrained initial slices differ.

## 3. An open set and the matter test

Set $A_i(o)=0$, $\partial_i A_j(o)=F_{ij}/2$, $\partial_t A_i(o)=F_{0i}$. These are temporal-gauge data with zero potential derivative trace at the event. For the scalar components choose the spatial Taylor data and first time data of the 25 single pairs of [section 2](WaveSources.md). Their second time derivatives also agree with the free values because the metric is normal, the potential vanishes and its derivative trace vanishes there. The changes in the differentiated sources from differentiating the potential cancel between opposite settings. They multiply the unchanged central current or scalar norm. The covariant matter gradient differences are therefore exactly the ones verified in the wave calculation, with one independent nonzero normalization per pair. No approximation in the gravitational coupling has been used.

Here are details ensuring that lower data are attainable.

1. Start with every intensity strictly positive. The 25 central $(T,j)$ templates have real rank 14 by the rational test in [WaveSources.py](WaveSources.py). Vary 14 independent intensities in a sufficiently small neighbourhood. This fills an open set of all ten stress and four current components while retaining positive intensities. Flipping any phase sign never changes those central values.
2. Choose a central $F$, then choose algebraic curvature and $H$ to realize the resulting Einstein and Maxwell values. The contractions onto symmetric tensors and currents are surjective. For example, the spatial metric and potential time accelerations supply the spatial evolution rows. The remaining constraint rows are independently supplied by the five columns above. Thus a base point exists. Nearby arbitrary $(R,F,H)$ require nearby material values by continuity. Step 1 supplies them with the same 25 directions.
3. Realize the prescribed curvature in the second derivatives of the spatial metric in Gaussian time. With zero first metric derivatives the Riemann formula is linear. On these 60 coefficients it has rank 20, the whole algebraic curvature space. Likewise the derivatives of $F$ from the 30 second derivatives of the spatial potential have rank 20, the whole space with the cyclic identity. The [exact script](CoupledPatch.py) forms both matrices from derivatives with commuting indices. The first derivatives of the potential already realize the six components of $F$.
4. These data satisfy the constraint and evolution rows at the event by construction. Apply section 2. Keeping the free metric and potential data and their required traces fixed while changing a phase leaves the determined second derivatives at $o$ fixed, since their determining sources there agree. The changes at the next order are allowed to differ.

## 4. Metric and optical tests in the same model

At any of the resulting backgrounds, keep the lower data and the scalar data through second derivatives fixed. For a gravitational test add to the third metric derivatives

```math
 \delta g_{ij,abc}=s\,h_{ij}k_a k_b k_c .
```

Here $k,h$ are the specified null covector and spatial transverse traceless polarization of [WorkAccess](WorkAccess.md). This respects the time gauge. Only the principal terms vary in the differentiated Einstein equations. Their contraction on this change is zero by nullness, trace and transversality. The material and field stress derivatives are unchanged. The differentiated scalar equation involves at most the second metric derivatives, and the differentiated Maxwell equation likewise. Thus the change preserves the first differentiated equations, including the differentiated constraints. The finite derivative argument realizes it in actual solutions. The curvature derivative changes by a nonzero conventional factor times $`s\,k\otimes Q(k,h)`$. All ten directions pass the contraction and independence checks.

For light, change the second derivatives of the potential by $`s\,a_i k_b k_c`$ with $a_0=0$, $k^2=k\cdot a=0$. This changes $H$ by $`s\,k\otimes(k\wedge a)`$ and leaves the Maxwell contraction fixed. The stress and current values do not see those derivatives. No third derivatives need to be held fixed. Reapply section 2 at this order. The fourteen stated choices pass the symbol check.

## 5. What is left

This establishes simultaneous availability in the sense of local solution families for the **assumed** classical theory. The calculation uses neither a linearization of the field equations nor an independently derived reason to select them. The inverse argument of [JointLaw](JointLaw.md) asks what a competing response law could be if it had to reproduce such access. It still restricts the allowed derivative orders and field content.

There is a physical distinction between choosing analytic data and preparing them. A finite observer would need a means to create the phase differences, balance the controls globally and infer the relevant derivatives from noisy readings. The [finite-frequency guarantee](WaveSources.md) does not automatically extend to these nonlinear solutions. Proving that bound in a common interacting model, or finding an explicit inaccessible variation, is the next test. External mathematical review of this construction remains open.

**Follow-up.** [A compact slice](ClosedRoom.md) supplies matching exterior initial data and realises the variations with shared material markers. [A receiver](MaterialRead.md) replaces a direct reading of geometry by local wave data and gives a conditional noise estimate. This still requires the chosen preparations and a terminal measurement.
