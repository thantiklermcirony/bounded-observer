# Can waves do the work of the matter source?

[Three carriers](EnergyTransport.md) · [Finite source box](SourceBox.md) · [Gravity test](WorkAccess.md) · [Nonlinear local construction](CoupledPatch.md) · [Exact calculation](WaveSources.py) · [Transcript](WaveSources.txt) · [Lean identities](WaveSources.lean)

**21 December 2026.** The [finite box](SourceBox.md) sends particles at assigned speeds. Here the energy, momentum, velocity, stress and electric current come from the same free wave equation. A single pair of waves per direction gives the 25 independent source gradients needed for the inverse gravity calculation. Four pairs can also match the original dust gradients and remove an electromagnetic difference at the reference event to first order. This is a statement about field configurations. Identifying an internal device that prepares and reads all these states under a fully coupled law is still open.

## 1. Premises and normalization

Suppose the positive cone of [the free motion argument](EnergyTransport.md) exists and three spatial dimensions have been selected. In units with common limiting speed and rest energy one, choose coordinates reducing the positive spatial quadratic form to the identity. Use signature $(+---)$, $pX=p_aX^a$, and raise an index with $\eta^{-1}$. This uses the inferred cone **conditionally**. Three dimensions, complex scalar degrees of freedom, minimal coupling, available modes, and the freedom to set their phases are inputs. No spin or species selection follows.

Use independent complex Klein–Gordon fields, or incoherently summed copies for mean free sources. For one field the equations and sources in the free case are

```math
 (\Box+1)\phi=0,\qquad
 j^a=-q\,\mathrm{Im}(\phi^*\partial^a\phi),\qquad
 T^{ab}=\mathrm{Re}(\partial^a\phi^*\partial^b\phi)
 -\tfrac12\eta^{ab}(\partial_c\phi^*\partial^c\phi-|\phi|^2).
```

They follow with kinetic and mass terms normalized by one half. Direct differentiation gives zero divergence for both sources. A unit plane wave $e^{-ipX}$ with $p^2=1$ has $T=pp^t$ and $j=qp$. A positive-frequency mode has energy density $(p^0)^2$ and energy flux $p^0\mathbf p$, so the ratio is the group velocity $\mathbf p/p^0$. The second-order local equation supplies the positive dispersion and permits other solutions. Equivalence to a theory containing only positive frequencies is not assumed.

## 2. A phase command changes the slope

Take the menu in [section 1 of the box](SourceBox.md). For one timelike unit vector $U$ and spacelike covector $w$ with $w(U)=0$, put $v=w^\sharp$, $W=-v^2>0$. Choose $k>0$ and

$$
 p_\pm=\lambda U\pm k v/2,\qquad \lambda^2=1+Wk^2/4,\qquad \lambda>0.
$$

Both momenta are future unit timelike, as is immediate in the rest frame of $U$. Let

$$
 \phi_\sigma(X)=A(e^{-ip_-X}+i\sigma e^{-ip_+X}),\qquad \sigma=\pm1 .
$$

Multiplication shows the only phase-dependent terms in $T,j$ are

```math
 2\sigma A^2\sin(k wX)\,(B,q\lambda U),\qquad
 B=\lambda^2 UU^t-\tfrac14 k^2(vv^t+W\eta^{-1}).
```

In particular $w_aB^{ab}=0$. The central values of $T,j,|\phi|^2$ agree in both settings. The half-difference of their stress and charge-current derivatives, in that order, is $`2 A^2 k\,w\otimes(B,q\lambda U)`$. A signed coefficient is obtained by interchanging the two settings. Incoherent mixing of the two settings also allows continuous scaling of their mean difference. It does not certify individual-run tunability.

For the **single-pair menu**, the following rational choices suffice. The columns give $W,\lambda,k$.

| $W$ | $\lambda$ | $k$ |
| ---: | ---: | ---: |
| 2 | 3 | 4 |
| 5 | 3/2 | 1 |
| 8 | 3 | 2 |
| 9 | 5/4 | 1/2 |
| 11 | 6/5 | 2/5 |
| 14 | 9/5 | 4/5 |
| 17 | 13/4 | 3/2 |
| 18 | 3 | 4/3 |
| 26 | 21/5 | 8/5 |
| 27 | 2 | 2/3 |

**[P]** Use the 25 directions and charges exactly as in the box. All momenta have components in units of $1/40$. The free modes fit a spatial torus of period $80\pi$. Opposite phases have identical integrated free energy, momentum and charge because the two spatial modes in each pair are different and orthogonal. The modes are global and the torus has continuous position. A finite mode list is not a finite-dimensional local field regulator.

The [exact calculation](WaveSources.py) forms $B$ from the two momenta themselves. The $B$ span ten symmetric components. The 25 tensors $w\otimes B$ are independent. With unknown linear map $N$ on symmetric tensors, the 100 equations

$$
 w_a[N(B)]^{a\nu}=0
$$

have rank 99 by elimination modulo 1009 with invertible denominators and by the nonzero solution $N=I$. Thus the [inverse argument](WorkAccess.md) can use these changes in place of the dust ones if derivatives of the geometry and matter satisfy its hypotheses. Under separate amplitude variation the central stress and current templates span 14 dimensions. With all three directional alternatives per stream, the stress-gradient span is 36 and the simultaneous gradient span 51, saturating the conservation bounds. The value calculation uses the phase-independent central stress proportional to $\lambda^2UU^t+k^2vv^t/4$. In general it is not dust.

## 3. Matching the dust directions exactly

Choose distinct positive $k_i$. Let $b_i$ be signed coefficients of derivative half-differences, with $A_i^2=|b_i|/(2k_i)$. Require

$$
 \sum b_i=1,\qquad \sum b_i\lambda_i=1,\qquad \sum b_i\lambda_i^2=1.
$$

The first and third imply $\sum b_i k_i^2=0$. The resulting derivative changes are exactly $w\otimes(UU^t,qU)$. A common improvement of the free stress proportional to $(\partial^a\partial^b-\eta^{ab}\Box)|\phi|^2$ also cancels in the changes since its derivative brings the same extra $k_i^2$. The central values stay fixed in each comparison.

**[P]** Three pairs suffice and are minimal for this moment prescription at fixed $U,w$. Quadratic interpolation at 1 on three distinct $\lambda_i>1$ gives the weights. With just two nodes the polynomial $(x-\lambda_1)(x-\lambda_2)$ vanishes on them and has nonzero value at 1. This minimality concerns a particular template, not the gravity rank test above.

## 4. Fixed metric and electromagnetic background

**[P] Test fields.** In a prescribed smooth globally hyperbolic patch, use the charged equation with $D=\nabla+iqA$ and replace derivatives in the sources by $D$. Choose normal coordinates and a gauge with $A(0)=0$ and $\partial_aA_b(0)=F_{ab}(0)/2$. The free values of the field and all first and second partial derivatives at zero obey the curved equation at that event. In fact the connection coefficients vanish there and the gauge derivative has zero trace.

Choose Cauchy data on a local spacelike coordinate slice through the point. Match the free field and its first time derivative near the centre, converting the latter to the covariant normal derivative with the given background. Cut off smoothly away from the centre. Existence and uniqueness for a normally hyperbolic equation give the solution, see [Bär, theorem 5.1](https://arxiv.org/pdf/1006.2354#page=9). The Cauchy data fix all second derivatives except the pure time derivative, and the equation fixes the last one. This extension may mix frequencies.

The terms from differentiating the potential in $j$ are proportional to $|\phi|^2\partial A$ and those in $T$ to $j\partial A$ with metric contractions. They cancel between settings at the centre. Hence the derivative differences and ranks persist for these test fields in every such prescribed background. The field geometry has been held externally fixed. This is not a solution of the coupled constraints.

## 5. First response of the fields

There is a separate check including **linear** backreaction. Use the linearized equations and gauges in [section 5 of SourceBox](SourceBox.md). Scale every scalar amplitude by $\sqrt{\epsilon}$ and retain order $\epsilon$ in the stress, charge current and response fields. On a bounded flat patch the scalar wave is free at leading order. The corrections to its stress from the response fields start at the next order. Assume the Einstein and Maxwell equations here solely to check compatibility.

For a sine source with wave covector $kw$ use the particular solution obtained by dividing by $k^2W$ in the wave equation. Multiply the trace-reversed metric solution by $-2\kappa$ for the stated coupling convention. Transversality gives both divergence gauges. At zero, the oscillatory parts and their second derivatives vanish. Their first derivatives can differ. In particular the potential gradient changes by a multiple of $w\otimes qU$ with coefficient $\sum b_i\lambda_i/(W k_i^2)$. Vanishing of that coefficient keeps the electromagnetic field fixed, as required for the comparison.

**[P]** Add the condition $\sum b_i\lambda_i/k_i^2=0$. For the 25 directions and their axis alternatives, take

```math
 k_i=4n_i/(n_i^2-W),\qquad
 \lambda_i=(n_i^2+W)/(n_i^2-W),\qquad n_i\in\{6,8,12,24\}.
```

Here $`0<W\le27`$. The [rational replay](WaveSources.txt) checks invertibility and solves all four conditions for each direction. For comparison the first three nodes alone leave a nonzero electromagnetic difference. Only the indicated particular solutions were used for that comparison. The metric first derivative can be removed by subtracting the corresponding linear homogeneous term from the trace-reversed field. That term is divergence-free and has zero linearized curvature.

The constant sources common to both runs also have local particular solutions. On each diagonal plane-wave contribution multiply the constant right-hand side by $[X^2-(pX)^2]/6$, which has wave operator one and zero derivative along $p$. This gives the divergence gauges. At the event the two settings therefore agree through first order in the weak-source parameter on the metric, curvature, electromagnetic field and its first derivative, stress and charge current, yet have the target differences in the derivatives of the last two. These particular solutions need no spatial periodicity and make no global isolation claim.

**Boundary of the result.** The first-order calculation checks the selected equations for consistency. It cannot select them by assuming them. The single-pair free calculation, the prescribed-background construction and the response calculation are three separate statements. A finite observer has to produce and resolve such changes in one interacting system with a common scale of error. The [hidden-slope example](SourceBox.md) explains why this last step is substantive.

## 6. How many finite readings and how much error?

**[P] With a known frequency list.** In the free flat experiment choose a spatial displacement $e$ with $w(e)=1$ in each separately resolved channel. Write $z=wX$. For any measured source component let $y_j=[f(je)-f(-je)]/2$. The unknown constant and cosine terms drop out. If the only possible frequencies are $k_1,\ldots,k_n$, solve

$$
 S c=k,\qquad S_{ij}=\sin(j k_i),\qquad 1\le i,j\le n .
$$

Then $\sum c_jy_j$ equals the exact derivative in $z$. Multiply by the known $w$ to get all four components, using the wave model to supply the time dependence. With each reading uncertain by at most $\delta$ the scalar derivative error is at most $\delta\sum|c_j|$. Taking a half-difference between opposite commands keeps that bound. This requires separate channel readout or a comparison in which only that channel changed.

For the one-pair table **two samples** suffice and the gain is below 5.29. For four pairs **eight samples** suffice and the gain is below 4.21. These are per component and command. The [script](WaveSources.py) replaces sine by its degree-80 Taylor polynomial. The entry error is at most $11^{81}/81!$ on this list. For the rational matrix $S_0$ it bounds $`r=\|S_0^{-1}\|_\infty n\,11^{81}/81!`$ below $10^{-20}$. The correction to $c_0=S_0^{-1}k$ is bounded in maximum norm by $`r\|c_0\|_\infty/(1-r)`$ by rearranging the linear equation. A frequency outside the menu may be invisible to these samples. This qualification is essential in view of the [hidden profiles](SourceBox.md).

**[P] Error in the gravity test.** Use unit normalized slope commands in the script's 25 channels. Vectorize $N$ with the ordered symmetric entries of the box. Subtract its first diagonal entry times the identity, and call the remaining 99 entries $z$. The exact constraints on the difference are $Az$, where $A$ drops the first column of the 100 by 100 system. The calculations certify

```math
 \|z\|_\infty\le C\|Az\|_\infty,\qquad
 C=15\ \text{for one pair},\qquad C=48\ \text{for the dust gradients}.
```

The numerical solver only proposes a matrix $Z$. After rounding it to a rational grid all checks use integers. Specifically $`\|Z\|_\infty < C(1-\|I-ZA\|_\infty)`$ in the induced maximum norm. Applying $I-ZA$ to $z$ proves the inequality. Neither model has an extra exact undetectable direction.

For example suppose the inferred constraint matrix has errors at most $\gamma$ per potentially nonzero entry and gives a residual at most $\rho$ when applied to the full candidate $N$. There are at most 40 entries per row, so the right side is bounded by $C(\rho+40\gamma\max_{ij}|N_{ij}|)$. For point readings in the exact menu one may take $\gamma$ equal to the sample error times the gain times the largest absolute component of $w$ after normalization. Divide by the command strength if using weaker fields. The estimate applies to these particular units and panels. It does not bound the error in inferring the gravity response from raw apparatus data.

The finite readout uses the predicted mode content and a calibrated chart. A source with unknown high frequencies still defeats it. Neither the curved test-field result nor the linear response calculation justifies applying this frequency restriction in an arbitrary coupled experiment.
