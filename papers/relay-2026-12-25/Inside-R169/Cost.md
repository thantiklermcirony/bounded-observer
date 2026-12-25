# Does the energy needed to disturb a field determine its signal cone?

**R169 · A static test for coupled scalar fields · Local principal part**

[Overview](README.md) · [Formal algebra](Tangent.lean) · [Numerical tests](cost.py) · [Results](cost.txt) · [Related return test](Envelope.md)

A faster wave can hide behind a slower one in every test of whether a moving observer sees positive excitation energies. Here a second measurement can close the gap. It is a measurement of stiffness and inertia, performed at a fixed background. No common propagation speed is imposed on the fields.

The result replaces a premise in the programme's earlier *Common Cone* scalar calculation. That calculation took all characteristic speeds on every background as given. Here one pooled static equality, together with inequalities on admissible moving preparations, determines the whole principal operator at a background. Extending it across backgrounds is an additional physical demand.

## 1. The supplied measurements

Let $L(\phi,v,k)$ be a smooth local Lagrangian for $m$ real scalar fields with time derivatives $v$ and spatial gradients $k$. Freeze one background. Coordinates for additive spatial directions are supplied, without an inner product. At a nonzero wave covector $n$, let $y$ denote a vector in field space and consider a gradient increment $k_i=n_i y$. The derivative-only quadratic Lagrangian at this setting is

$$
L_2=\tfrac12 v^TKv+v^TC(n)y-\tfrac12 y^TS(n)y .
$$

Use the time Hessian $K>0$, the mixed Hessian $C(n)$ linear in $n$ and the negative spatial Hessian $S(n)$ quadratic in $n$. Set $W(n)=(C(n)+C(n)^T)/2$. Assume $S(n)>0$ for nonzero $n$. These are regular, positive kinetic and static responses. We use the momentum density convention $P_i=-n_i\pi^Ty$, with conjugate variable $\pi=Kv+C(n)y$.

**Moving cost.** Supply a bounded closed family $V$ of velocities in the dual space, with zero in its interior. We may take its convex hull since the tested costs are affine in velocity. Assume that the leading quadratic cost $H_2-u(P)$ cannot be negative for any $u\in V$ and any of the tested local increments. Explicitly, if $t=u(n)$, that cost is

$$
\tfrac12(\pi-C(n)y)^T K^{-1}(\pi-C(n)y)+\tfrac12 y^TS(n)y+t\pi^Ty.
$$

This condition concerns variations in all polarizations, including both signs of the momentum. It is stronger than a positive rest energy or stability of an individual body. It could follow from a nonnegative second variation of the respective constrained energy on the chosen variations, with actual access to those preparations. Identifying a moving energy with a thermal log cost is a hypothesis as in R167. An isolated list of measured temperatures does not imply this condition.

Minimize over $\pi$ at $\pi=C(n)y-tKy$. Equivalently,

$$
F_u(n)=S(n)+2u(n)W(n)-u(n)^2K\succeq0 .
\tag{1}
$$

For the result below, (1) must hold at the axis extrema and in a neighborhood of each axis with the maximizing velocity **held fixed**. We use the version for all $n$.

**Static measurement.** In a basis $e_i$ of wave settings, obtain $a_i=\max_{u\in V}u(e_i)>0$ and $b_i=-\min_{u\in V}u(e_i)>0$. Choose any maximizing velocity $u_i$ and measure its components on all the basis settings. Measure the following excess in the relaxed stiffness, where relaxation means minimizing over the conjugate variable at zero velocity.

$$
\Delta=\sum_i\big(\mathrm{Tr}(K^{-1} S(e_i))-m a_i b_i\big).
\tag{2}
$$

The trace counts every coupled field. This test does not need an assignment of individual wave modes. It does require the kinetic calibration and a complete trace. A basis change in field space leaves each trace unchanged.

## 2. Lower bound and equality

At each axis, multiply the inequality at $a_i$ by $b_i$ and that at $-b_i$ by $a_i$. Adding gives

$$
S(e_i)\succeq a_i b_i K.
$$

Thus $\Delta\ge0$. Equality implies each whitened positive difference is zero since its trace vanishes. Both endpoint inequalities must then be equalities. In particular,

$$
S(e_i)=a_i b_i K,\qquad W(e_i)=w_i K,\quad w_i=(a_i-b_i)/2 .
$$

By linearity $W(n)=w(n)K$ in every direction. Write $S(n,q)$ for polarization of the quadratic matrix $S(n)$. For fixed $u_i$ the scalar $y^TF_{u_i}(e_i+s e_j)y$ is nonnegative on both sides of zero and vanishes at zero. Its derivative vanishes there. Since this holds for every $y$,

$$
\boxed{S(e_i,e_j)=\big[(a_i+b_i)u_i(e_j)/2-a_i w_j\big]K.}
\tag{3}
$$

There is no assumption of unique maximizing velocity. Equation (3) forces uniqueness at the tested axes. It also forces the displayed coefficients to be symmetric in $i,j$, giving data checks even before the wave equation is solved.

Let $R$ be that symmetric form on the basis. Since $S(n)>0$, $R>0$. Write $G=R+w\otimes w$. A plane wave in the convention $\exp(i(n(x)-\lambda t))$ obeys

$$
\big(\lambda^2 K-2\lambda W(n)-S(n)\big)y
= \big((\lambda-w(n))^2-G(n,n)\big)Ky=0 .
$$

**All polarizations have the same two signed characteristic frequencies** $w(n)\pm\sqrt{G(n,n)}$. Every polarization remains available at each root. This is a matrix identity, stronger than a repeated root of a determinant. The shift and Gram matrix are reconstructed from the supporting velocities. A nonsymmetric admissible family is allowed.

Conversely, if this common symbol holds, the maximal velocity set for (1) alone is the ellipsoid $(u-w)^T G^{-1}(u-w)\le1$. For this full set (2) is zero. An externally restricted observer family can be smaller even with the same axial contacts. No conclusion about its untested boundary follows without maximality. If the same measured supports and same equality hold across different fields or backgrounds in one coframe, equation (3) gives the same geometry for all of them.

## 3. Volume, finite error and failure controls

The same equality test works with the sum of the nonnegative numbers

$$
\log\frac{\det S(e_i)}{(a_i b_i)^m\det K}.
$$

Every generalized eigenvalue is at least its axial floor. The product is at the floor exactly when all are. This has a volume interpretation. With a Gaussian weight on the increments proportional to $\exp[-H_2/\theta]$, integrating over $\pi$ gives a factor proportional to $(\det K)^{1/2}$. Integrating over $y$ then gives $(\det S)^{-1/2}$. The ratio to the upper volume at the bound is the exponential of minus half the displayed log. This calculation uses a specified quadratic preparation and reference measure. It does not show that a real material varies its stiffness to maximize that volume. Maximizing entropy over states of one Hamiltonian holds its coefficients fixed.

The result has a continuous version. Whiten $K$ to identity. If $0\le\Delta\le\delta$, then in every unit polarization the excess $e_i'=S_{ii}-a_i b_i$ (now scalar) lies in $[0,\delta]$. Write $W_i=w_i+\eta_i$. Equation (1) gives

$$
-e_i'/(2a_i)\le\eta_i\le e_i'/(2b_i).
$$

For the positive maximizing velocity put $u=u_i(e_j)$ and $f_\ell= S_{\ell\ell}+2u_i(e_\ell)W_\ell-u_i(e_\ell)^2$ in that polarization. The mixed coefficient of its positive quadratic form is bounded by $\sqrt{f_i f_j}$. Thus

$$
|S_{ij}-((a_i+b_i)u/2-a_i w_j)|
\le \sqrt{f_i f_j}+a_i|\eta_j|+|u||\eta_i| .
$$

Here $f_i\le\delta(1+a_i/b_i)$ and $f_j$ is bounded by the measured quantities and the errors above. A mixed coefficient can therefore be less well constrained than a diagonal coefficient. When $d$ is large or the settings are poorly conditioned, transform the bounds before interpreting them in an arbitrary direction.

[The numerical examples](cost.txt) use four coupled fields and a tilted ellipsoid in three coordinates. Omitting one basis direction admits a positive extra stiffness along that direction. Checking (1) **only at the axes** admits a shear that immediately fails nearby. A hidden polarization invalidates a trace over the visible ones. A generic medium with two wave speeds can have strictly positive excess. The [glass example](Evidence.md) illustrates the split under an acoustic model.

[Tangent.lean](Tangent.lean) proves the scalar lower bound, equality and derivative steps, a pooled theorem for a finite family of scalar polarizations and the mixed error inequality. For the finite family one may use a whitened field basis and its normalized pair sums. Passing from (2) to zero excess for all those directions uses positivity and the trace argument in Section 2. Recovering matrix equality from their quadratic readings is polarization. These steps and the field calculation are written proofs.

## 4. What nonlinear interactions survive the test?

Suppose the same reconstructed form holds for all first derivatives in a connected open region at each value of the fields. Allow an external spacetime dependence of the form, held fixed when differentiating the fields. At each point use a common linear change of spacetime coordinates to normalize the quadratic form to $m=\mathrm{diag}(1,-1,-1,-1)$ in three space dimensions. For $X^A_\mu=\partial_\mu\phi^A$, the result implies

$$
\tfrac12(L_{A\mu,B\nu}+L_{A\nu,B\mu})=K_{AB}m^{\mu\nu}.
$$

Here the subscripts on $L$ mean derivatives with respect to $X$. The remainder of the integration is included to locate exactly what the static test leaves free. For $\mu\ne\rho$ differentiate the same-index identity in $X^C_\rho$. Commuting derivatives and using the mixed-index identity shows $\partial_{C\rho}K_{AB}=-\partial_{B\rho}K_{AC}$. This tensor is also symmetric in $A,B$. Alternating the two exchanges gives its own negative, so it vanishes. Hence $K$ has no derivative dependence.

Subtract the quadratic term $\tfrac12 K_{AB}m^{\mu\nu}X^A_\mu X^B_\nu$. The remaining Hessian is alternating in spacetime slots and in field slots separately. Commuting further derivatives extends that alternation to each pair. In four spacetime dimensions the fifth derivative vanishes. Taylor expansion on each open ball gives a potential and a linear combination of minors of the derivative matrix of degrees one to four. Neighboring balls agree on their coefficients. For related first-gradient algebra see [Ball, Currie and Olver](https://people.maths.ox.ac.uk/ball/Papers/Ball%2C%20Currie%20%26%20Olver%201981.pdf). A coefficient varying with the fields can produce forces.

This identifies a limit of the bridge. A term like $\phi^1\partial_t\phi^2$ leaves the entire principal test unchanged and adds a preferred-time coupling to the dynamics. If the action for true scalars is also invariant under the connected Lorentz transformations of the reconstructed form, the only invariant alternating spacetime forms have degree zero or four. Requiring space reflection as well eliminates the oriented volume term. Those are **extra conditions**. The earlier *Common Cone* argument used a matter flux identity for this purpose. The present test constrains the principal geometry without that identity. It has not derived the remaining couplings or the equation governing the geometry.
