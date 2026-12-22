[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Waves.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A wave version of the matter comparison

[Guide](README.md) · [Main theorem](Dynamics.md) · [Stream comparison](Reach.md) · [Calculation](../../collection/Initial-Data/matter.py)

The key variation can be made with waves, even though the spatial gradients of scalar fields have to be derivatives of actual functions. The argument concerns four classical, real, free, massless scalar fields. No particle content or quantum theory is derived. The internal positive metric in this example is the kinetic energy form of the four fields. It does not impose a spatial metric on the universe.

## 1. Initial data invisible to total stress

With signature $(-,+,+,+)$ collect the fields as a vector $\Phi$ and set

```math
 P_\mu=\partial_\mu\Phi,\quad S_{\mu\nu}=P_\mu\cdot P_\nu,\quad
 T_{\mu\nu}=S_{\mu\nu}-\tfrac12 g_{\mu\nu}\mathrm{tr}_g S,\quad \Box_g\Phi=0 .
```

The dot denotes the internal positive inner product. Stress is conserved by the wave equation. For background on the coupled initial value problem see [Choquet-Bruhat, Isenberg and Pollack](https://arxiv.org/abs/gr-qc/0611009).

Use a Gaussian time coordinate and an orthonormal spatial basis at the event. Put the initial field map in a fixed internal three-plane, with differential of rank three. Choose the normal derivative $P_0$ so its component $a$ along the fourth unit direction $\nu$ is nonzero. Then all four gradients are independent as spacetime covectors and the four field values can serve as local coordinate readings. We give no stability guarantee for using them as real instruments.

Choose any unit direction $e$ in the internal three-plane. Write the initial field map as $\Phi_\perp+e z$, with $z=0$ at the event by a constant shift. For any nonzero bending parameter $b$, change the map to
$$
 \Phi_\perp+e\frac{\sin(bz)}b+\nu\frac{1-\cos(bz)}b .
$$
The spatial gradients are precisely the originals rotated by angle $bz$ in the $e,\nu$ plane, taking $e$ toward $\nu$. Rotate $P_0$ by the same position-dependent angle on the initial slice. These data are legitimate field values and velocities. All pairwise products $S_{\mu\nu}$ and hence the entire stress field agree identically on the slice at fixed initial metric. At the chosen event the fields and all first derivatives coincide.

## 2. What the next instant reveals

Write $l_i=\partial_i z=e\cdot P_i$ at the event. Assume the geometry and its first derivatives agree there. Since the connections multiply unchanged first derivatives of the fields, the differences in second derivatives are
$$
 \Delta\partial_i P_j=b l_i l_j \nu,\qquad
 \Delta\partial_i P_0=\Delta\partial_0 P_i=b l_i[(e\cdot P_0)\nu-a e],
 \qquad\Delta\partial_0 P_0=b|l|^2\nu .
$$
The last equality is the wave equation. Thus $\Delta\dot S_{00}=2ab|l|^2$, $\Delta\dot S_{0i}=0$, $\Delta\dot S_{ij}=-2ab l_i l_j$. Trace reversal gives
$$
 \boxed{\Delta\dot T_{0\mu}=0,\qquad
 \Delta\dot T_{ij}=2ab(|l|^2\delta_{ij}-l_i l_j).}
$$
Since the spatial differential has rank three, the vectors $l$ fill all spatial directions up to rescaling. Use three axes and their three pair sums. The dyads span symmetric matrices. The map $`M\mapsto I\mathrm{tr}\,M-M`$ is invertible in three dimensions with inverse $`N\mapsto I\mathrm{tr}\,N/2-N`$. Six separate comparisons suffice. Simultaneous arbitrary bends are unnecessary. The same formulas for differences hold with both indices raised at the event because the metric and its derivative agree.

## 3. Realization in the analytic Einstein example

At fixed metric the accessible open cone of full-rank scalar-field stresses consists precisely of $T$ with positive definite trace reversal $`S=T-g\,\mathrm{tr}_gT/2`$. Necessity follows from the Gram matrix formula. For sufficiency at a point factor the desired $S$ as the Gram matrix of four independent vectors. Rotate them so the three spatial vectors lie in the internal three-plane. The nonzero fourth component $a$ of the remaining vector is then guaranteed. At the event the fourth field has a timelike gradient. A sufficiently small patch preserves this.

Given any algebraic curvature $`R_*`$ whose Einstein stress lies in this cone, use the auxiliary metric construction of [Reach §4](Reach.md) to obtain analytic $h,K$ matching the prescribed spatial and mixed curvature. Fix three linear initial fields with the required spatial gradients at the event, and the fourth initially constant. On the initial slice set
$$
 H_{ij}=P_i\cdot P_j,\quad \rho=(G_{00}-\Lambda)/\kappa,\quad j_i=G_{0i}/\kappa .
$$
These last two are determined by the initial geometry. The required $P_0$ is
$$
 P_0=\sum_{i,j}P_i(H^{-1})^{ij} j_j+a\nu,\qquad
 a^2=2\rho-h^{ij}H_{ij}-j_i(H^{-1})^{ij}j_j .
$$
This solves the four constraints as identities on a patch. The radicand is positive at the event by the chosen Gram factor and remains so nearby. Choose the matching sign of the analytic square root. All ten stress entries at the event are now correct. The spatial Einstein equation determines the initial electric block uniquely, giving exactly $`R_*`$. Away from the event that block can differ from the auxiliary metric. It agrees across the preparations, since they have the same stress and the same $h,K$ fields.

The spatial Einstein and wave equations with spatial first derivatives as additional variables are an analytic system solved for time derivatives. The [local existence and constraint argument](Reach.md) applies using $\nabla^\mu T_{\mu\nu}=\Box_g\Phi\cdot P_\nu=0$. This verifies the comparison for analytic Einstein solutions at each curvature in the open cone. All estimates concern a neighborhood that can shrink with the chosen data. For other laws one must justify the same freedom of initial preparations, as required in [Dynamics §2](Dynamics.md). The scalar and stream constructions are independent ways to supply the comparisons.
