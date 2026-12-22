[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# From one rod charge to the gravitational and material laws

**[D] Conditional result for review · 21 December 2026**  
[Guide](README.md) · [Charge identity](Charge.md) · [Full curvature classification](../Joint-Geometry/Curvature.md) · [Physical limits](Tolerance.md)

## 1. What is assumed

Use the pointwise conclusion $\mathcal B=0$ of the charge comparison at the initial preparations specified below. This replaces the running-lapse hypothesis of the earlier calculation. Keep its canonical metric, spatial dimension three, smooth local gravity through second derivatives of the metric, no spatial derivatives of gravitational momenta, ordinary spatial generator and a regular clock branch. Initially take

```math
C=\sqrt{\det h}\,[F(X,Y)+h_0(q_0,W_0)+\sum_{a=1}^3 h_r(q_a,W_a)].
```

Here $X=\pi/\sqrt{\det h}$ in the orthonormal frame, $Y$ is the spatial Einstein tensor, $q_a=P_a/\sqrt{\det h}$, $k_a=d\phi^a$, $W_a=|k_a|^2/2$ and the clock is index 0. Set $g_a=h_{a,q} h_{a,W}$ and $\beta=\partial_q g_r(0,0)>0$. Assume $h_r(0,0)=h_{r,q}(0,0)=0$. The [material ruler](../Joint-Geometry/Ruler.md) supplies the interpretation of a metric conditional on a minimal configuration count. Its weak units set $\beta=1$.

The data lie in an open connected region of $(X,Y)$ where a regular spatially constant clock can fill the energy in the weak-rod limit. The charge identity is applied in material coordinates first. Vanishing of a vector density is coordinate invariant, so the remaining calculation uses an orthonormal frame at one point without assuming spatial flatness.

## 2. A short way to obtain both tensor identities

In the notation of [the curvature calculation, sections 1–2](../Joint-Geometry/Curvature.md) let $A=F_X$, $D=F_Y$ and $C(U)V$ denote the polarized matrix cofactor, distinguished from the constraint by its arguments. Put
$$G_X(U)=C(D)A_XU-C(A)D_XU,\qquad
G_Y(W)=C(D)A_YW-C(A)D_YW.$$
At a spatially constant clock the bracket current divided by volume is

```math
\mathcal L^j=\sum_i [G_X(\nabla_i X)+G_Y(\nabla_i Y)]^{ij}
+\sum_a g_r(q_a,W_a)k_a^j,\qquad 2\mathrm{div}\,X=\sum_a q_a k_a^\sharp.
```

Set $k_a=\epsilon e_a$ with orthonormal covectors $e_a$ and a positive small $\epsilon$. Initially take zero divergence of $X$, hence zero rod momenta. Give the metric and $X$ smoothly, choose the independent rod gradients as coordinate differentials times $\epsilon$, solve the three spatial equations for the three rod momenta and the remaining equation for the clock momentum. Small changes of the data preserve that solution on a sufficiently small patch.

* Change the first derivative of $X$ by $n\otimes U$ at fixed $X,Y$ and fixed metric derivatives. The spatial constraint changes each $\epsilon q_a$ to first order by the corresponding component of $2Un$. The clock momentum adjusts but the clock field remains spatially constant. Differentiating $\mathcal L=0$ gives $[G_X(U)+2g_{r,q}(0,\epsilon^2/2)U]n=0$. Vary $n$. The weak limit identifies the coefficient with $\beta$. At a single fixed nonzero load the gravitational shape already follows with the effective positive coefficient at that load on the tested open domain.
* Change the metric cubically about the marked point. The second-order Ricci symbol gives $\delta\nabla Y=n\otimes W$ for any symmetric $W$ with $Wn=0$. Neither $X,\nabla X$ nor the solved rod momenta at the point change. Thus $G_Y(W)n=0$. No assumption that all derivatives of curvature are independent has been used.

This gives
$$\boxed{G_X(U)=-2\beta U,\qquad G_Y(W)n=0\quad(Wn=0).}$$
The second conclusion is stronger than the scalar contraction used in the previous classification. This route requires no preparation engineered to have a known current zero beforehand and no direct measurement of metric momentum.

## 3. Gravity and matter on the same branch

Apply [sections 3–6 of the classification](../Joint-Geometry/Curvature.md). The cofactor identity excludes intermediate ranks of the kinetic Hessian. The transverse test excludes the branch linear in momentum. Integrability and spatial covariance then give, up to canonical translations by the spatial Einstein tensor and by volume,
$$F=\frac{\beta}{\gamma}\left(\mathrm{tr}(X^2)-\tfrac12\mathrm{tr}(X)^2\right)-\gamma R+c_0,\qquad \gamma\ne0.$$
The positive sign for trace-free kinetic modes is a choice $\gamma>0$. No value of this coupling or of $c_0$ is fixed. This is the canonical gravitational form of general relativity in the stated convention. Its bracket current is exactly $`-2\beta\mathrm{div}\,X`$ before imposing the spatial constraint. The translations preserve that constraint.

At every tested load with spatially constant clock the total current after imposing the spatial constraint now reads

```math
0=\sum_{a=1}^3 [g_r(q_a,W_a)-\beta q_a]\, k_a^\sharp.
```

Independence makes each coefficient zero. One can set nonzero rod momenta by changing $`\mathrm{div}\,X`$ at the point and filling the remaining energy with the clock. This inference concerns only accessible loads. The rod rule at zero gradient follows by continuity.

To test a different clock keep the charge $P_1$. Use a base clock field $`T_*=\alpha\phi^2+\text{constant}`$. The first spatial derivative in rod labels vanishes, as required in [Charge](Charge.md). Choose any accessible clock momentum and gradient norm with $\alpha\ne0$, and already tested rods with $q_a=0$. At weak rod loads $h_{r,W}>0$ and the rod law gives $h_{r,q}=0$, so the regular clock rate is $r=h_{0,q}$. Set $`2\mathrm{div}\,X=q_0 k_0^\sharp`$, and choose the gravitational energy accordingly within the tested region. Then the only residual is $[g_0(q_0,W_0)-\beta q_0] k_0^\sharp$. The charge comparison sets this to zero. Isotropy of the scalar dependence extends the clock law to all directions at those load values.

Thus, on the ranges covered, the identity before imposing constraints is

```math
\{C[M],C[N]\}=D[\beta(M\nabla N-N\nabla M)].
```

Together with the spatial brackets this gives the ordinary classical constraint algebra. The reverse implication at the level of [the specific test](Charge.md) also holds. If the full algebra closes, $R_N=0$ on the shared constraints, and solving for the reference momenta requires no compensation. This does not supply global solutions, quantum anomaly freedom or enough energy to build the test.

## 4. What is hiding in the assumption of additivity?

There is a local formulation that makes the coupling assumption independently inspectable. Let $y$ collect gravitational point arguments, and $u$ the matter momenta per volume and spatial gradients, holding the metric fixed. Suppose a more general scalar constraint $c(y,u)$ is regular in $u$ and on its zero surface the **entire** matter differential satisfies

```math
d_u c=\lambda(y,u)\,d_u E,\qquad E=\sum_a h_a(q_a,W_a),\qquad \lambda\ne0.
```

This requires the responses to changes in every material momentum and spatial gradient to agree up to a single common normalization. A match of just one clock speed or one phase curve is insufficient.

Use $E$ and the remaining coordinates $s$ as a local chart for $u$ since $d_u E\ne0$. The implicit function theorem writes $E=e(y,s)$ on the zero set. At fixed $y$ its derivatives $e_s=-c_s/c_E$ vanish by the matching condition. Hence locally $E=e(y)$ and

```math
c(y,u)=m(y,u)[E-e(y)],\quad
m=\int_0^1 c_E(y,e(y)+t(E-e(y)),s)\,dt.
```

The factor is nonzero near the point. In particular the solved charge comparison uses the same momenta and reduced generator. A spatially scalar choice of $E$ makes $e$ invariant on the chosen regular branch, giving the additive representative with $F=-e$. A common rescaling of the constraint changes $\mathcal B$ and $r^2$ by the same factor on the constraint surface.

This reformulation is equivalent to assuming local separability of the zero set in the stated regular class. It does not derive separability from record survival. Independent tests of the material responses, the actual preparation map and the absence of hidden dynamical variables remain crucial.
