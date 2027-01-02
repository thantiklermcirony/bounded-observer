# Which gravitational equations leave room for two local probes?

**R591 · A conditional on-shell route to the Einstein form**

[Source span](Probe.md) · [Coordinate count](Local.md) · [Lean checks](Freedom.lean) · [Exact tensor classification](../Draft-R590/Source.md) · [Alternative scaling route](../Draft-R590/Reach.md)

The question is whether one can send an ordinary weak signal without first solving for its gravitational field. Suppose a candidate theory admits small local scalar waves of arbitrary profile. What can the theory consistently say about gravity? The argument below uses only responses on solutions. It avoids a bound on the size of the curvature response and avoids assuming that a whole open set of twenty curvature values is physically reachable.

**Result.** Within the class specified below, one available scalar forces a differential compatibility test at the actual background. A second independently available scalar forces the derivative of that test to vanish there as well. Together these give the Einstein form on each connected tested background, with a possible zero response and unfixed constants. Two free real components of one complex scalar suffice if they have the specified preparation freedom. The argument does not derive those components or their preparation from boundedness.

## 1. Explicit hypotheses

1. The local stage is a smooth four-dimensional Lorentzian manifold with Levi-Civita connection. Total stress includes apparatus and is conserved. On the solutions in question its trace-free part obeys a common smooth law
$$
 T^\circ=\Phi_g(R)
$$
in common units, with $R$ the full algebraic curvature tensor. In a local orthonormal frame $\Phi$ is equivariant under frame changes. There are no extra state variables, preferred directions, derivatives of curvature or memory in this response. It is defined smoothly on a frame-invariant neighbourhood of the curvature values used. This last requirement permits mathematical differentiation in unused directions and makes **no** demand that other metrics solve the theory. A regular implicit local relation uniquely solving for these nine stress components in terms of $R$ would suffice.
2. Start about a solution where the probe is zero on a neighbourhood. It is possible to prepare a family with probe $s u+o(s)$, where $u$ is a chosen local solution in [Probe](Probe.md), and in matched normal coordinates the metric and previously present matter have expansions $g+s^2h+o(s^2)$ and $\psi+s^2 v+o(s^2)$. The probe's explicit order-$`s^2`$ contribution to stress is $T(u)$. There is no uncounted direct forcing of the companion fields from the preparation during the comparison. We require the expansions through the finite derivatives used. Smooth expansions suffice. Arbitrary profiles can be replaced by the finite Cauchy menu for the specified order. Use a minimally coupled probe, or any coupling covered by the large dimension in Probe.
3. Conditional on the metric response through order $n+2$, any additional independent data required to recover the probe stress through order $n$ from the equations are bounded in dimension by $b(n)$. More precisely the extraction is a fixed linear map of these metric coefficients and the extra data. We give sufficient field equations and exact budgets below. Any $b(n)=O(n^3)$ works with smoothness and admissible tests through a sufficiently high finite order. Induced stresses need not be small compared with the signal. Independent controls that can prescribe an arbitrary second stress distribution with the same four-dimensional freedom could cancel it and are excluded.
4. For the two-probe conclusion, after each preparation of the first component a spare component is still zero locally and the preceding test can be run about that solution throughout an open spacetime neighbourhood, including at the original solution. The first component is now counted among the companions. This nested availability is important. We do not postulate that every stress distribution can be prepared on every metric.

These are local existence and regularity assumptions on a candidate coupled dynamics. They are not theorems about our universe. In particular the Cauchy theorem for a scalar on a prescribed metric by itself does not imply hypothesis 2. The argument permits nonunique responses and does not assume an action, a Green function or an off-shell divergence identity.

## 2. The companions can react

For a concrete sufficient class take $m$ scalar components, or $m$ independent components in a fixed formulation, satisfying a closed second-order system solvable for the pure second time derivatives in the chosen chart. Assume its linearization is forced by $h$ through at most two derivatives. There is no independent forcing by the new scalar besides its metric effect. To know $v$ through order $n+r$ requires the two Cauchy data through orders $n+r$ and $n+r-1$, and $h$ through at most $n+r$. This follows recursively by solving for terms with two or more time indices. Constraints or fixed preparation can only reduce this allowance.

If the companion stress uses derivatives of its own fields through $r=1$ or $2$ and at most second metric derivatives, the extra cost is at most
$$
 b_r(n)=m\left[\binom{n+r+3}3+\binom{n+r+2}3\right].
$$
Indeed expand the stress equation at order $s^2$. The trace-free projection of the probe stress is evaluated in the original metric, since its zero-order value is zero. All variations of the other trace projections and frame conversions are linear in the metric and companion responses. Thus the equation expresses the prescribed $T^\circ(u)$ as the linearized geometric response minus these induced terms. This establishes the extraction map in hypothesis 3. The argument covers finite collections of ordinary minimally coupled scalar companions. It also accommodates the curvature and Hessian terms of the improved scalar when $r=2$. Extra independent sources, nonlocal state dependence and gauges with unsolved component freedoms would require a new count.

## 3. Why one probe forces the symbol condition

At a background point let $L=d\Phi_R$. Conservation implies on every solution

```math
 d(\mathrm{div}\,\Phi)=0.
```

This removes the unknown trace without prescribing it. The highest derivative in the metric variation is fourth order with symbol, up to a nonzero factor,
$$
 P_R(\xi)H=\xi\wedge[L(B(\xi,H))g^{-1}\xi],
$$
where $B$ is the linearized curvature symbol of [Local, section 1](Local.md).

Let $A(n)=10\binom{n+4}4-4\binom{n+3}4-1$. The span of the available input stresses has dimension $A(n)$ by [Probe](Probe.md). If $P_R$ were nonzero even in one component, the radial gauge count and the independent derivatives of that one equation in [Local](Local.md) give
$$
 A(n)\le H(n)-\binom{n+2}4+b(n),\qquad
 H(n)=10\binom{n+6}4-4\binom{n+7}4+10 .
$$
The gauge count subtracts only coordinate freedom. The principal constraint is independent of this subtraction because it annihilates symmetric gradients. The left side and $H(n)$ both start with $6n^4/24$. The extra negative term on the right starts with $-n^4/24$. Hence the inequality fails for some finite $n$.

There is a useful explicit version. The following entries are the left side minus the allowed upper bound under the hypothesized obstruction.

| Companion stress | Sufficient order | Excess dimension |
|---|---:|---:|
| First derivatives | $8m+23$ | $449+569m+236m^2+32m^3$ |
| Through second derivatives | $8m+26$ | $3590+2355m+492m^2+32m^3$ |

Both are positive. With no responding companions, the first comparison is **115,699 against 115,250**. [Lean](Freedom.lean) checks the two general binomial identities, inequalities and an abstract finite-dimensional range and kernel comparison. It does not formalize the Cauchy or geometric arguments. Dimension counts refer to the span across preparations. No individual prediction requires observing 115,699 separate numbers in one trial.

We have proved $P_R=0$ at this background point. This is a necessary condition on the derivative of the response. It is not yet the field equation.

### A weaker preparation requirement

It is enough that the admissible Cauchy profiles for the new wave occupy a set of positive ordinary measure in the finite-dimensional data space. Indeed the map from Cauchy coefficients to the input stress derivatives is homogeneous quadratic. Any linear functional annihilating the admissible outputs would give a polynomial vanishing on a set of positive measure, hence vanishing identically. The same holds for positive surface measure on a sphere, by taking the cone over that set. The span is unchanged. Apply this argument to each required probe with the relevant fixed background and order.

A discrete variant gives a sharp distinction from unrestricted fitting. Fix the background, response maps and test order **before** choosing profiles. If the obstruction is present, the linear space that can accommodate the source misses at least one linear functional on its full span. Thus a nonzero quadratic polynomial must vanish on every admissible input. For independently chosen coordinates in a common set of $q$ distinct real numbers, the admissible fraction is at most $2/q$. This follows by induction on the number of variables, conditioning on the leading coefficient in the last variable and using the degree bound on its zeros. For example a nine-level grid gives at most $2/9$. Binary signs alone can fail completely because squares are then constant. This bound concerns exact admissibility of local solution families, not a probability that a theory is correct. It gives no experimental error margin for an arbitrarily small obstruction.

## 4. Why a spare probe suffices without an open set of attainable curvatures

Let $\mathcal C$ be the fixed linear map taking a derivative $L$ to the polynomial coefficients of $P$. The first test says $F(R)=\mathcal C(d\Phi_R)=0$. By hypothesis 4 this identity holds as a spacetime field on every once-perturbed solution in the first experiment. It is legitimate to differentiate it along that family and with respect to spacetime coordinates. It need not hold at unphysical curvatures.

Suppose $dF_R$ is nonzero. Choose a component giving a nonzero functional on curvature. Its linearized equation on $h$ has second-order symbol proportional to $dF_R(B(\xi,H))$ in that component. Frame changes supply no top derivatives if a local algebraic orthonormal frame is used. The tensors $B(\xi,H)$ span the space of algebraic curvature tensors. Indeed they include the squares of simple bivectors by taking $H=u\otimes u$, and sectional values determine an algebraic curvature by polarization. Hence this symbol is nonzero and kills symmetric gradients. By the same proof as in [Local, section 3](Local.md) it costs **at least** $\binom{n+4}4$ coefficients, replacing the earlier loss $\binom{n+2}4$. Either positive margin above gives a contradiction. We use this loss alone and do not add dependent constraints. Thus

```math
 \mathcal C(d\Phi_R)=0,\qquad
 \mathcal C(d^2\Phi_R[X,\,\cdot\,])=0\quad\text{for every algebraic curvature }X.
```

This is the point at which the second experiment replaces a physical open-set assumption. Variation of the first probe was not assumed to cover all curvature values or even to be injective at a point.

## 5. The remaining algebra

[The full integer calculation](../Draft-R590/Source.md) gives a ten-dimensional kernel of $\mathcal C$. Its elements are the trace-free double-dual contractions $P_W$ with symmetric $W$. The second identity above puts every slice of the symmetric Hessian in this same kernel. The independent 1,710 by 200 calculation there has rank 200. Equivalently use the complementary-plane proof in [Reach, section 4](../Draft-R590/Reach.md). Therefore **the whole Hessian is zero at the tested curvature**. This is a pointwise assertion. No interpolation through untested curvatures has occurred.

For a one-parameter change of orthonormal frame $a_t$ in the connected Lorentz group, equivariance gives
$$
 d\Phi_{a_t R}=a_t\cdot d\Phi_R
$$
with the induced action on linear maps. The left derivative at zero vanishes by the Hessian result. Thus every infinitesimal frame generator fixes $L$. The injective equivariant parameterization by $W$ implies that $W$ is fixed by all rotations and boosts and so is proportional to the metric. Nonzero trace-free Ricci belongs to this one-dimensional space by contracted Bianchi. Therefore $`L=k\,\mathrm{Ric}^\circ`$ as a linear map. Differentiating equivariance of $\Phi$ itself on the same orbit shows that $\Phi(R)-L(R)$ is invariant. An invariant trace-free symmetric two-tensor vanishes, so

```math
 \Phi(R)=k\,\mathrm{Ric}(R)^\circ .
```

The coefficient is constant on a connected tested spacetime region, since the covariant derivative of $d\Phi$ there is zero by the Hessian result in parallel frames. The same holds along smooth paths of backgrounds satisfying the full test. The argument does not identify constants between disconnected families.

If $k\ne0$, conservation now gives on the region

```math
 G+\Lambda g=k^{-1}T,\qquad
 \Lambda=\tfrac14(\mathrm{Scal}+\mathrm{tr}_g(T)/k),\qquad d\Lambda=0 .
```

This selects the Einstein form within the stated class. Neither the sign nor the magnitude of $k$ nor the value of $\Lambda$ has been determined.

## 6. Excluding a zero response

An actually observed nonzero $T^\circ$ suffices. Even a vacuum background admits another test. Assume a minimal probe and that the other matter has nonnegative null stress in the perturbed trials. If $k=0$, both $\Phi$ and its derivative vanish at the base. Since the frame curvature changes by $O(s^2)$, $\Phi(R_s)=o(s^2)$ there. Choose a null vector with nonzero derivative of the probe profile in its direction and extend it to nearby null vectors in the trial frames. The probe's null stress alone is $s^2(\partial_{\ell}u)^2+o(s^2)$ and the trace term contributes nothing. This contradicts the total stress law. The extra positivity hypothesis is explicit. It is not automatic for improved scalars or quantum stress.

## 7. Limits and comparisons

[The trace-zero counterexample](Local.md) shows exactly why conservation and traceless test radiation alone can miss a nonlinear law. Failure of the probe assumptions does not falsify general relativity. In a universe where only restricted preparations are possible, different laws might agree on every accessible experiment. A fixed finite cut-off also need not supply the required local Taylor data. No finite simulation below certifies the continuum hypothesis.

For related work, [Kurylev, Lassas and Uhlmann](https://arxiv.org/abs/1405.3384) study admissible disturbances for an Einstein-scalar system. [Düll and collaborators](https://arxiv.org/abs/1611.08878) study joint evolution of geometry and matter using canonical closure. [Navarro](https://arxiv.org/abs/1306.4354) classifies divergence-free second-order natural tensors. Here the starting point is a local trace-free relation, a number of independent probe preparations and conservation along actual solutions. The classification and the source model are different inputs. No priority claim is made.
