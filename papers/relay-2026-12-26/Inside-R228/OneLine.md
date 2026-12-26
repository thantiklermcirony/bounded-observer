# One material line and the gravitational law

**Daniel John Murray · The Bounded Observer · R228 · Conditional theorem**

[Guide](README.md) · [Recover the shape](Labels.md) · [Select the law](Gravity.md) · [Lean proof of the last implication](Record.lean) · [Finite comparison](Experiment.md)

Take the ideal record of the R227 Einstein solution along **one** line of the recording fluid. Give the reader the channel pairing, the material counter and the stored rate histories. Withhold all neighbouring records, the spatial positions, the wave directions, the masses, the coupling constants and the background metric.

**Claim.** In the class below every exact fit has $f(R)=aR+b$ with $a>0$ on an open interval of curvatures actually visited by the fit. In that interval it gives Einstein gravity with a possible cosmological constant and a rescaled gravitational coupling. The observation need not determine the relative angles of the waves.

This is an inverse theorem for a constructed set of ideal histories. An arbitrary observer need not see these histories. The conclusion depends on the restrictions on what may fit them.

## Admissible fits

1. Use metric $f(R)$ gravity with a smooth $f$ and positive derivative, the flat homogeneous spatial slices and material flow of [Gravity §1](Gravity.md). Supply the reciprocal pressure-bearing recorder, common constant scalar mass, conserved number current, constant positive recording coefficient and no additional anisotropic sources.
2. Identify two homogeneous and six paired modes with unknown constant spatial covectors. Require their six dyads to span symmetric spatial matrices in each fit. A reader seeing just the time histories cannot establish this requirement independently.
3. Take the exact squared amplitude ratios on a regular interval starting at preparation, with the same dimensionless counter, correct channels and sufficient differentiability. Work before zeros of the reference and of the nonvanishing modes used in the inverse. The homogeneous comparison has nonzero Wronskian.

No assumption of an Einstein equation enters the first two steps of the inverse below. The datum itself was generated with that equation.

## 1 · Recover only what the projection uses

From [Labels §§1–3](Labels.md), the histories recover $L/L_0$ and the determinant polynomial $1-3v^2+2v^3$. This step includes the integer interval exclusion of a spurious root. Thus in a time-independent basis and units of $L_0$, the spatial metric has eigenvalues $H_+,H_-,H_-$ with a constant distinguished axis. The unknown constant spatial basis can differ between fits. The volume $V=\sqrt{H_+}H_-$ is normalized at preparation, the lapse is $\ell=L/L_0$, and the proper-time parameter in these units satisfies $`d\tau=\ell\,dt`$.

The time dependence of each mode's inferred squared frequency fixes its squared projection $p_j$ on the axis and total transverse squared projection $d_j$, even when individual transverse angles remain unknown. These follow by resolving the coefficients of $1$ and $v$ as in [Labels §4](Labels.md). Set

```math
 D=\tfrac12\log(H_+/H_-),\qquad
 U=V\,\partial_\tau D,\qquad
 Y=V\sum_{j=2}^7 f_j^2
       \left(\frac{p_j}{H_+}-\frac{d_j}{2H_-}\right),
```

where $f_j$ is the mode amplitude divided by the reference amplitude. All three functions are fixed by the one-line data. In particular no azimuth is needed to project the transverse average. The metric determines $L_0^2 R(t)$ by the scalar curvature formula. The remaining physical curvature scale can differ by a positive constant.

## 2 · Project the alternative equation

Subtract the average transverse equation from the axial one in the shear equation of [Gravity (2)](Gravity.md). Since $A_0^2=1/(\lambda L_0\ell)$, the candidate must obey

```math
 \frac{d}{dt}\left[\frac{\lambda L_0}{\kappa}\,
       f_R(R(t))\,U(t)\right]=Y(t).
```

For the generating experiment the coefficient in brackets multiplying $U$ is one. Hence $U'=Y$ is a property of the data. The functions share $U(0)=0$ and $Y(0)=12/25$. Subtraction and continuity at zero give

$$
 \left(\frac{\lambda L_0}{\kappa}f_R(R(t))-1\right)U(t)=0 .
$$

The shear signal is nonzero immediately after preparation. The generating trace has $\dot\tau_{\rm matter}(0)=4.785-4.8306H_0<0$ by [Gravity §3](Gravity.md). Thus curvature is changing, and the reconstructed metric has the same property in every allowed constant normalization. On an open interval of visited curvatures the derivative of $f$ is constant, which proves the claim. This is local even for smooth functions. Global extension would need more, such as analyticity on a connected domain.

[Record228.affine_on_observed](Record.lean) proves the final implication from the projected differential identities on a connected open time interval, continuity of their difference at a boundary zero and coverage of an open connected curvature interval by nonzero readings. It permits an arbitrary common constant for the comparison coefficient. The inverse of the mode histories, the curvature calculation and the physical field equation used as hypotheses are outside that Lean theorem.

## 3 · Why this is a useful limit

The rotations in [Labels §4](Labels.md) are an exact example in which the underlying wave angles differ while this test gives the same law and clock history. The record identifies a gravitational response without furnishing a complete spatial arrangement.

Three stronger claims fail or remain unproved. A finite sample does not establish the exact history. An additional source of directional stress could supply part of $Y$. Outside metric $f(R)$ the squared curvature pseudoscalar in [Gravity §7](Gravity.md) even gives an exactly invisible change of law on these backgrounds. The next physical question is how a recorder could distinguish such an interaction on a less symmetric solution.
## 4 · A stronger version where the record establishes the spatial rank

The [ten-direction example](Modes.md) changes the prepared state. It removes the unverified spanning premise in item 2. In this version even a common unknown time-dependent scalar potential is allowed in the ratio cancellation. Keep the common constant clock coupling and identify the channels and the sources of anisotropic stress. The six independent temporal histories and rank-55 cubic test are now properties of the observations themselves.

**Recover the entire arrangement up to one change of basis.** Here is a short proof that no alternative spatial shape was missed by the squared-angle test. Let $P_j=k_j k_j^T$. Since the six time histories are independent, their corresponding six dyads must be independent in every realization. Thus two fits define a single invertible linear map $T$ between their symmetric matrix spaces carrying every $P_j$ to its counterpart. The coordinates of the remaining dyads in the six-element basis are fixed by the histories. By the cubic test the two determinant polynomials are proportional. Therefore

```math
 \det T(X)=c\,\det X\quad(c\ne0)
```

for every symmetric matrix $X$. The differential of the determinant vanishes precisely at rank at most one, by its matrix of cofactors. The change of basis preserves that locus. In particular it sends nonzero rank-one matrices to nonzero rank-one matrices. It sends every positive rank-one matrix to a positive one, since the positive rank-one locus is connected, its image contains a positive dyad, and the sign cannot change continuously within the nonzero rank-one locus.

The images of the three diagonal basis projections are dyads of independent vectors because their sum has nonzero determinant. By a congruence arrange that these projections are fixed. Write $E_{ij}$ for a matrix unit. Apply the normalized map to $(e_i+t e_j)(e_i+t e_j)^T$ for every real $t$. Nonnegative diagonal entries for all $t$ force every diagonal entry in the image of $E_{ij}+E_{ji}$ to vanish. Positivity then forces the other rows and columns outside the $i,j$ block to vanish. The zero determinant of the two-by-two block forces its off-diagonal factor to be $\epsilon_{ij}=\pm1$. Finally the all-ones matrix must have rank-one image, so $\epsilon_{ij}=s_i s_j$ for three signs $s_i$. Undoing the normalization, $T$ is congruence by a single invertible matrix.

It follows by duality that $Q(t)$ transforms by the inverse congruence throughout. The reconstructed metric histories therefore differ only by a constant spatial chart transformation and a global unit. Each covector is determined up to sign in that chart. This argument identifies local spatial geometry. It does not recover unobserved global torus identifications, the signs or the spatial origins of phases.

**Test the gravitational law again.** The initial shear vanishes. In the basis of [Modes §1](Modes.md) the gradient stress $S$ has diagonal $(7,7,6)/100$, with $S_{12}=S_{21}=-1/100$ and the other off-diagonal entries zero. Use the 12 component of the mixed shear equation instead of the axis projection. It immediately has nonzero slope. The generated trace is $163/40$ and its proper-time derivative is $-3/2$ at the start. Indeed with $J=\sum\dot A_j^2$, $G=\sum\omega_j A_j^2$, $W=\sum A_j^2$, the derivative is

$$
 -3(1+W/2)+6J-2G+9\sum A_j\dot A_j
             +4\sum\omega_j A_j\dot A_j=-3/2 ,
$$

using $J=1/2$, $G=1/5$, $W=27/20$ and the last two sums $1/8$ and $-1/20$. This guarantees an open interval of scalar curvatures. The projected identity of section 2 and the same Lean implication force $f$ affine there.

The additional modes make the ideal data more informative. With the computed condition number exceeding nine hundred million in the raw Taylor coordinates, they supply no finite-precision guarantee. The [binary comparison](Experiment.md) concerns the original six-direction preparation and does not use this reconstruction.
