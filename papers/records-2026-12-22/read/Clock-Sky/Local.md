[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Local.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What four material references force on a local gravitational law

**Bounded Observer · 21 December 2026 · [D] Written derivation for independent review**  
[Overview](README.md) · [Light and matter](Light.md) · [Selected algebra](../../collection/Clock-Sky/Shell.lean) · [Numerics](../../collection/Clock-Sky/shell.txt) · [Earlier literature](Sources.md)

## 1. Question and conditional result

A single expanding clock permits many laws. Now give different parts of an initial slice the freedom to advance by different amounts. Require each such evolution to leave the constraints satisfied. Can two laws agree on the clock but differ on how the local metric momentum enters the gravitational constraint?

In the class below, **the momentum dependence is forced to be quadratic**, even if it is allowed initially to be a smooth nonpolynomial function mixed with curvature and a matter probe. The relative coefficient of the squared trace is fixed. Only the scalar curvature enters and its coefficient must be constant. We assume a canonical local description with independent material references. We do not assume a gravitational kinetic polynomial, a value for the bracket away from solutions, a covariant spacetime action for gravity or an entropy-area balance.

This is a restricted reconstruction in the tradition of [Hojman, Kuchař and Teitelboim](https://inspirehep.net/literature/113155) and [Farkas and Martinec](https://arxiv.org/abs/1002.4449). We make no priority claim. The point for this programme is to give an explicit supply of constraint-satisfying test data, and to identify which physical access makes the homogeneous ambiguity fail.

## 2. What is granted

On a three-dimensional spatial patch give a positive metric $h_{ij}$ with its standard canonical momentum density $\pi^{ij}$. Put $P^{ij}=\pi^{ij}/\sqrt h$, $h=\det h_{ij}$ in densities, $p=h_{ij}P^{ij}$, and let $R$ be spatial scalar curvature. Indices are moved with the supplied metric. A positive spatial metric need not be spatially flat. Dimension, differentiability, metric, canonical brackets, a manifold, and an orientation for the electromagnetic variant are all premises. Use compactly supported smooth smearing functions.

The local scalar constraint, in one regular normalization, is

```math
C[N]=\int N\sqrt h\,[F(P,R,w)+h_0(q_0,Y_0)+\sum_{a=1}^3 h_r(q_a,Y_a)]\,d^3x.
```

* $F$ is a smooth coordinate scalar through the displayed arguments, allowing arbitrary invariant momentum dependence. No momentum derivatives, full Ricci tensor dependence, nonlocal terms, frame fields or derivative couplings beyond those listed. There is no preferred tensor supplied at a point. $w$ may be empty or one of the probe sets below. A field-independent constant is allowed.
* For each real reference field $\phi_a$, $q_a=\pi_a/\sqrt h$ and $Y_a=|\nabla\phi_a|^2/2$. Reference energies are shift invariant. The three rod fields have the same regular small-load law with $h_r(0,0)=0$, $`(h_r)_q(0,0)=0`$ and $`\beta=(h_r)_{qq}(0,0)(h_r)_Y(0,0)>0`$. The fourth field has a range in which $h_0(q_0,0)$ varies with nonzero derivative. It can fill the remaining energy locally. We use only the open set where this is possible.
* One probe choice is a further shift-invariant scalar $w=(q,Y)$, with flux $j_i=q\partial_i\phi$. Another is a source-free Abelian field with $w=(|D|^2/2,|B|^2/2,D\cdot B)$ and $j=D\times B$. In the latter case $D$ is canonical electric displacement per volume, $B$ the magnetic curl per volume, and their divergences vanish. Dependence on directional contractions between momentum and matter is excluded. The cases are proved separately.
* Use the ordinary spatial momentum constraint $-2\nabla_iP^{ij}+j^j+\sum_{a=0}^3 q_a\nabla^j\phi_a=0$ including the standard electromagnetic term modulo Gauss law. Require $`\{C[N],C[M]\}=0`$ **on the joint constraint surface** for every pair $N,M$ and all local initial data of the indicated kind. This is necessary for arbitrary lapse to preserve the constraints in a regular first-class formulation. It is stronger than existence of working clocks. A preferred lapse or additional constraints can evade the test.

A regular scalar constraint with arbitrary dependence on the aggregate reference energy can sometimes be solved for that energy and written in the displayed form. Multiplication by a regular nowhere-zero local factor rescales lapses on the constraint surface. Bracket terms differentiating that factor vanish there. This gives a statement about a representative of a constraint, not a uniquely chosen normalization. Separate couplings to individual rods need not reduce in this way.

## 3. Deriving the bracket instead of specifying it

Use $`\{C[N],C[M]\}=\int (\delta_h C[N]\,\delta_\pi C[M]-\delta_\pi C[N]\,\delta_h C[M])`$ plus the field terms. Define

```math
T=F_R,\qquad A_{ij}=\partial F/\partial P^{ij},\qquad B^{ij}_g=A^{ij}-h^{ij}A^k{}_k,
```

where $`dF=A_{ij}\,dP^{ij}+\cdots`$ uses a symmetric tensor with both off-diagonal entries in the contraction. Write $B_g$ to distinguish it from the magnetic field.

Only differentiated variations can survive antisymmetrization. The differentiated metric variation with lower-index metric as variable is
$$\sqrt h(\nabla^i\nabla^j-h^{ij}\nabla^2)(NT).$$
The momentum variation is $M A_{ij}$. After one integration by parts the cross term with $\partial_i N\partial_j M$ cancels by symmetry. The remaining coefficient of $V_j=N\partial_j M-M\partial_j N$ in the bracket divided by $\sqrt h$ is

```math
L^j=T\nabla_i B_g^{ij}-B_g^{ij}\nabla_i T+J^j+
\sum_{a=0}^3(h_a)_q(h_a)_Y\nabla^j\phi_a.
```

Here $h_a=h_r$ for the three rods. The probe contribution is zero, $J=F_qF_Y\nabla\phi$, or $J=F_D\times F_B$. For the scalar the two variations are $-\partial_i(N\sqrt h F_Y\nabla^i\phi)$ and $MF_q$. For the vector, integrate the curl in the potential variation by parts. Algebraic variations of the metric in the volume factors and matter norms cancel. If the integral vanishes for every pair of smears then $L=0$ pointwise. Indeed integrating the $M$ derivative by parts gives $2L\cdot\nabla N+N\nabla\cdot L=0$ for all $N$. Choose $N$ zero at a point with arbitrary derivative.

## 4. The decisive step. Produce actual local initial data

Work at the origin in normal coordinates. The metric $h=e^{2u}\delta$ with $u=du=0$ there realizes arbitrary specified $R$ and $\nabla R$ independently using the quadratic and cubic coefficients of $u$. Indeed $R=e^{-2u}(-4\Delta u-2|\nabla u|^2)$ and one can assign the Laplacian and its first derivative with sums of pure squares and cubes. A smooth symmetric $P$ can have arbitrary value and first derivatives there. Set $r^j=2\nabla_iP^{ij}-j^j$.

Fix the point values, including the probe and its spatial direction. Choose first derivatives with $r=0$, which is possible by the free divergence of $P$. On a neighbourhood set

$$\phi_a=\epsilon x^a,\qquad q_a=h_{aj}r^j/\epsilon\quad(a=1,2,3),\qquad \nabla\phi_0=0.$$

Here $h_{aj}$ is the metric component with $a$ identified with a coordinate index. These choices solve all three momentum constraints exactly. Solve $h_0(q_0,0)=-F-\sum_a h_r(q_a,Y_a)$ on the regular clock branch. At the origin the rod momenta vanish, so this is possible for small fixed $\epsilon>0$ on the stated open set. Smoothness gives a possibly smaller neighbourhood. Every sufficiently small change of the first derivatives can be treated by exactly the same construction, shrinking that neighbourhood if needed. These are fields satisfying the constraints on an open patch. No global extension or long-time existence is assumed.

Scalar probe derivatives of $q$ and $Y$ can be varied independently for $\nabla\phi\ne0$, since a symmetric Hessian acting on that nonzero vector can give any vector. For the electromagnetic probe take nonparallel $D,B$. At each spatial derivative the three derivatives of the Gram entries can be arbitrarily specified by changing their in-plane components. The two remaining divergence constraints can be repaired with derivatives in the direction normal to both fields, without changing any Gram entries. Explicitly add a multiple of $n_i n^j$ to each derivative matrix with unit normal $n$. Affine divergence-free **densities** in normal coordinates realize those derivatives and obey Gauss on the patch after division by $\sqrt h$. A local vector potential exists by the Poincaré lemma. Degenerate orientations follow by continuity on the regular closure.

Vary first derivatives at the point, holding the field values, metric and probe directions fixed. The term $J$ is fixed and the energy-filling clock has no gradient. Differentiating the rod fluxes at $q_a=0$ gives exactly

```math
\delta \sum_a (h_a)_q(h_a)_Y\nabla^j\phi_a
= \left.\partial_q[(h_r)_q(h_r)_Y]\right|_{(0,\epsilon^2/2)}
\,2\,\delta(\nabla_iP^{ij}).
```

The factor $\epsilon$ cancels before taking $\epsilon\to0$. The coefficient tends to $\beta$. This argument needs arbitrarily weak rod gradients and adjustable momenta, with no uniform bound on the size of the patch. It is a **local** test. The differentiated identity does not use a finite rod as a zero-energy object.

All derivatives $\partial_i(P,R,w)$ are independently variable in this calculation. Switch on one direction at a time. With $d$ now denoting differentiation in the space of point values at fixed metric, the necessary identity for each slot is

```math
\boxed{T\,dB_g^{ij}-B_g^{ij}\,dT=-2\beta\,dP^{ij}.}
```

## 5. Why curvature and momentum cannot hide in one another

Take the exterior derivative. It gives $dT\wedge dB_g^{ij}=0$. Wedge the boxed identity with $dT$. Then $dT\wedge dP^{ij}=0$ for every slot. Two independent momentum slots already imply $dT=0$. No division by $T$ has been used. The original identity now forbids $T=0$ because $\beta>0$. The [Lean calculation](../../collection/Clock-Sky/Shell.lean) checks the crossed scalar identity for a matching and a different coordinate.

On a connected regular region $T$ is constant and

```math
B_g^{ij}=-2\beta P^{ij}/T+b\,h^{ij}.
```

There is no extra tensor independent of $P,R,w$ apart from a multiple of the metric by spatial covariance. In three dimensions inversion of the trace subtraction gives $A^{ij}=B_g^{ij}-h^{ij}\mathrm{tr}(B_g)/2$. Integrating in momentum and curvature gives

$$\boxed{F=T R-\frac{\beta}{T}\left(\mathrm{tr}(P^2)-\tfrac12p^2\right)+\ell p+U(w)+c.}$$

Here $U$ is absent for no probe. This also follows locally on each product neighbourhood, which suffices if the allowed domain has disconnected fibres. A constant shift $P\mapsto P+sI$ in mixed indices is canonical because it adds a constant multiple of the variation of $\int\sqrt h$ to $\pi$. The quadratic combination changes by $-s p-3s^2/2$. This absorbs the linear term with a constant adjustment.

## 6. Does it close back on the expanding clock?

For positive kinetic coefficient on traceless momentum take $T=-\gamma<0$. This is a sign choice. In the common speed convention $\beta=1$, the gravitational constraint is the Einstein ADM form with an undetermined coupling and constant term. More generally its bracket contribution is exactly $-2\beta\nabla_i P^{ij}$. The remaining scalar and vector flux laws are needed for sufficiency. See [the matter calculation](Light.md).

On a homogeneous isotropic spatially flat branch in the shifted variables, $p_\alpha/V=2p/3$ from the canonical pairing. The quadratic combination becomes $-3(p_\alpha/V)^2/8$. Thus

$$\rho+c=\frac{3\beta}{8\gamma}(-p_\alpha/V)^2.$$

Taking the expanding branch gives the [square root used in the two-clock calculation](Sky.md) for $\gamma=1/2,\ \beta=1$. A constant momentum shift adds an offset to the reduced generator and cancels in phase differences. The reference energy must be included in $\rho$ if the references are present. The homogeneous specialization can turn off the spatial rods after identifying the local law on a continuation of that domain.

**Important boundary.** This forces the displayed gravitational part within the specified canonical class. It does not derive arbitrary lapse freedom from survival or from finite observation, exclude all hidden fields, select dimension three, establish the global constraint surface, guarantee quantum closure, or determine the matter spectrum. In particular a new degree of freedom with its own momentum constraint or gradient coupling may change the argument. The [competing homogeneous models](Sky.md) cannot be dismissed without specifying their local completion. What is excluded is arbitrary dependence of the coefficient of $R$ or of the gravitational momentum term on the admitted scalar probe arguments in this normalization.
