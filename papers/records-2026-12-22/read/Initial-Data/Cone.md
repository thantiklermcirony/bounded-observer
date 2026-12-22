[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Cone.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How far beyond pressureless matter can the test reach?

[Guide](README.md) · [Four-stream preparation](Reach.md) · [Previous plane family](../Inside-Experiment/Selection.md)

**A local realization result.** In four-dimensional analytic Einstein gravity, take four freely falling massive streams, two canonical scalar fields and one electromagnetic field. With no couplings between species other than gravity, these suffice to realize every curvature tensor whose required matter stress is in the interior of the dominant energy cone. All six stress-rate changes of [Reach §2](Reach.md) remain possible at fixed initial total stress. The extra fields carry part of the gravitational load and are held fixed in the initial comparison. They are physical assumptions about available matter.

## 1. The cone

Use signature $(-,+,+,+)$. Write $\mathcal D$ for the open cone of symmetric stresses for which $`-T^\mu{}_\nu w^\nu`$ is future timelike for every nonzero future causal $w$. Its closure allows future causal or zero output. To see openness, normalize the inputs to $w^0=1$ in any orthonormal frame and use compactness. Convexity follows by addition of future timelike currents. Adding an arbitrarily small positive dust stress makes every allowed non-strict output strict, which proves the assertion about the closure.

A stress in $\mathcal D$ has a rest frame. On the normalized compact input set $T(w,w)$ has positive minimum. On the future unit hyperboloid this gives a lower bound proportional to $(w^0)^2$, so $T(w,w)$ attains a minimum there. Its first variation forces $T(w,X)=0$ for every $X$ orthogonal to the minimizing vector. Diagonalize the remaining spatial matrix and order the entries. The result has energy density $\rho$ and principal pressures
$$
 \rho>p_1\ge p_2\ge p_3>-\rho .
$$
The two strict endpoint inequalities follow by testing null inputs aligned with each axis. Conversely these inequalities imply the required strict current property.

## 2. Two scalars, one electromagnetic field and a small reserve of streams

Start with an arbitrary target in $\mathcal D$. Subtract a sufficiently small positive multiple of a four-stream stress satisfying (1) of [Reach](Reach.md). Openness keeps the remainder in $\mathcal D$. Use $\rho,p_i$ **for this remainder** in its own rest frame. Define
$$
 a=(\rho+p_3)/2,\qquad b=(p_2-p_3)/2,\qquad
 c=(p_1-p_2)/2,\qquad d=(\rho-p_1)/2 .
$$
All are nonnegative. The following preparations are at a point. Components of the principal pressures in the right column are in the indicated orthonormal frame.

| Energy | Source | Pressures |
|---:|---|---|
| $a$ | Massless scalar $\phi$ with time derivative $\sqrt{2a}$ and zero spatial gradient | $(a,a,a)$ |
| $b$ | Pure electric field of magnitude $\sqrt{2b}$ along axis 3 | $(b,b,-b)$ |
| $c$ | Spatial gradient $\sqrt{2c}$ along axis 1 of a scalar $\chi$ with zero time derivative | $(c,-c,-c)$ |
| $d$ | Potential of that same scalar, $V(\chi)=m^2\chi^2/2$ at $\chi=\sqrt{2d}/m$ for fixed $m>0$ | $(-d,-d,-d)$ |

All four entries have zero net spatial momentum in this frame. Direct addition gives $\rho=a+b+c+d$, $p_1=\rho-2d$, $p_2=p_1-2c$ and $p_3=p_2-2b$. The potential term is a local field value, so no change of cosmological constant or action is involved. For the canonical scalar and Maxwell stress formulas see [Maeda and Martínez, §§4.3–4.4](https://arxiv.org/pdf/1810.02487#page=29). The argument assumes units with the Maxwell Lagrangian $-F_{\mu\nu}F^{\mu\nu}/4$.

## 3. Why these point values have actual developments

First work on a local analytic initial patch with fixed $h,K$ in Gaussian coordinates. The metric normal at the event can be any timelike direction, independent of the rest frame just used. Transform the chosen scalar values and covectors and the electromagnetic two-form into the initial frame. Prescribe analytic scalar fields and normal derivatives on the patch with those point values and gradients. For the electromagnetic field impose source-free [electric and magnetic constraints](https://arxiv.org/pdf/gr-qc/0703035#page=64). Take both vector densities $`\sqrt{\det h}\,\mathcal E^i`$ and $`\sqrt{\det h}\,\mathcal B^i`$ constant in local spatial coordinates, matching the event. Both divergences vanish.

Given any analytic field of target stresses on the slice agreeing at the event, subtract the analytic contributions of these fixed additional sources. At the event the residual is precisely the reserved four-stream stress. Its strict inequalities persist nearby. Factor the residual analytically by [Reach §1](Reach.md). Thus the total stress matches **everywhere on a smaller patch**. Principal axes, possible degeneracies and the diagonal representation in §2 were needed only at the selected event.

For the Einstein existence claim take the auxiliary metric and target stress in [Reach §4](Reach.md). In addition to its evolution variables, use the scalars and their first derivatives. Their wave equations $\Box\phi=0$, $\Box\chi=m^2\chi$ solve for the second time derivatives, and differentiating the defining spatial gradients supplies their time derivatives. Advance the two electromagnetic densities by the curl equations obtained from $`dF=d{*F}=0`$. In Gaussian coordinates these are first-order equations solved for both time derivatives, with analytic constitutive conversion using $h$. The divergence of a curl vanishes, so the density constraints persist. The local analytic Cauchy argument still applies. Each field's stress is conserved by its equation, so the same gravitational constraint propagation proof applies as well.

During the stream substitutions the other fields have unchanged initial data. Their stress rates at the event depend on those initial fields, their spatial derivatives and the metric through first derivatives. Thus they cancel in the difference of rates. This realizes (3) of [Reach](Reach.md) for each allowed curvature. Conversely these sources always satisfy the strict current condition where the four positive streams are independent. The scalars with nonnegative potential and the Maxwell field obey the non-strict condition and the streams supply strictness.

## 4. Precisely when continuation reaches the plane model

Let $F(R)$ now denote a continuous candidate gravity map from the full vector space of algebraic curvatures at fixed metric to stress. Suppose on **one whole nonempty connected component** $U$ of $F^{-1}(\mathcal D)$ the selection hypotheses hold, giving
$$
 F(R)=L(R)=\alpha G(R)+\beta g,\qquad \alpha\ne0 \quad (R\in U)
$$
with indices placed consistently. Then $U=L^{-1}(\mathcal D)$. Indeed the latter set is convex, and $U$ is relatively open in it. If a sequence from $U$ converges to a point in $L^{-1}(\mathcal D)$, continuity gives $F=L$ there. The point therefore lies in $F^{-1}(\mathcal D)$ and belongs to the same component as its sequence. This gives relative closedness and proves equality. By continuity the equality of responses extends to every $R$ with $L(R)$ in the closed dominant cone. To see this, join such $R$ to an interior point by a segment and use strictness along the open segment.

Consequently all local Einstein solutions with these constants and ordinary positive dust plus counterpropagating radiation obey the candidate **point equation**. If it supplies the complete gravitational equations for those sources and the [plane family](../Inside-Experiment/Selection.md) is its unique reduced response, that family must agree with Einstein wherever those solutions are available. Indeed choose sectional curvature $x$ in plane 23 and vary $Q$ at fixed $x$ in the local data of [Sideways §2](../Inside-Experiment/Sideways.md). Equality of the transverse accelerations gives
$$
 -f(x)-h(x)Q=-(x-\Lambda)/2-\kappa Q/2,\qquad
 \kappa=1/\alpha,\qquad \Lambda=\beta/\alpha .
$$
Matching two intensities fixes $h(x)=\kappa/2$ and $f(x)=(x-\Lambda)/2$. The earlier attractive branch requires $\alpha>0$.

The continuation hypothesis matters. A small verified region inside a component does not supply it. The matter preparations give kinematic freedom, and the existence proof above validates the required developments for Einstein gravity. For a competing law, dynamical permission to make the substitutions throughout the component requires separate justification. The argument does not cover arbitrary quantum stresses, extra gravitational fields, nonlocal equations or laws defined only on part of curvature space.

