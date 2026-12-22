[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Ruler.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The spatial ruler in the weak response of a material mark

**21 December 2026 · [D] Conditional reconstruction for review**  
[Guide](README.md) · [Gravity with directional curvature](Curvature.md) · [Rod speeds under load](Rods.md)

Suppose we have coordinates that name nearby places and no supplied rule saying how far apart they are. What can a small signal tell us? This note uses its propagation law to construct a ruler. It specifies when that ruler accounts for all local configuration variables. No flat spatial geometry is imposed.

## 1. Inputs and what is inferred

Give a smooth three-dimensional slice with general spatial coordinate changes, a scalar lapse and a spatial shift. A lapse specifies the amount of normal evolution per evolution parameter. A canonical configuration $Q$ has $m$ independent real components at a point, with conjugate momentum densities. Its point values transform by the local frame change alone. No background metric, direction, fixed volume form or preferred chart is supplied. Count the components before reduction by spatial diffeomorphisms. Assume the spatial momentum constraint generates their ordinary coordinate action.

Give a shift-invariant canonical scalar mark $\phi$, momentum density $\pi$ and gradient $k_i=\partial_i\phi$. Take a smooth energy density $\mathcal E(Q;\pi,k)$ additively separable from other sectors, independent of gravitational momenta and local in $Q$ without its derivatives. At $\pi=k=0$ assume zero first derivatives with respect to the mark, with
$$a=\mathcal E_{\pi\pi}>0,\quad b^{ij}=\mathcal E_{k_i k_j}>0,\quad c^i=\mathcal E_{\pi k_i}.$$
The second inequality means positive as a quadratic form on nonzero covectors. Blank-mark rest energy can be included in gravity. Stability of the kinetic and gradient blocks is a physical premise. Other media can have degenerate or unstable modes. A full tensor of positive responses does not follow from finiteness.

Freeze the background at a point, use unit lapse and zero shift, and linearize. The principal equations are $\dot\phi=a\pi+c^i\partial_i\phi$ and $\dot\pi=\partial_i(c^i\pi+b^{ij}\partial_j\phi)$. Plane waves with covector $\xi$ satisfy

```math
(\omega+c\cdot\xi)^2=a\,b^{ij}\xi_i\xi_j.
```

The mark decouples at this order because its first derivatives vanish in the empty state for every $Q$. The squared half-gap between signed frequency roots is $s(\xi)=a b^{ij}\xi_i\xi_j$. A common drift cancels. Without calibrated lapse the scale is ambiguous.

**The ruler** is $h^{ij}=a b^{ij}$. The density weights cancel since $a$ has weight minus one and $b$ weight plus one. Its inverse is a positive spatial metric. In any coframe $e_i$, three values $s(e_i)$ give the diagonal and

```math
h^{ij}=\tfrac12[s(e_i+e_j)-s(e_i)-s(e_j)],\qquad i<j
```

give the other three components. Six measurements suffice and are necessary for unconstrained linear recovery of a symmetric three-by-three matrix. Five leave a perturbation invisible and small perturbations of a positive matrix stay positive.

For squared half-gap errors at most $\eta$, diagonal errors are at most $\eta$ and the other errors at most $3\eta/2$. The operator norm error is at most $4\eta$ in the reporting coordinates by the row-sum bound. A minimum measured eigenvalue greater than $4\eta$ certifies positivity given the error premise. One extra reading tests the residual

```math
s(e_1+e_2+e_3)-\sum_{i<j}s(e_i+e_j)+\sum_i s(e_i).
```

Magnitude above $7\eta$ rules out the quadratic model at that tolerance. Passing a finite set of directions cannot prove the model globally.

## 2. Why six configuration components are a special case

At a point the map from $Q$ to $G=(h^{ij})$ is equivariant under invertible frame changes. Its differential maps onto the symmetric matrices. A frame change with infinitesimal matrix $K$ gives $KG+GK^T$. To produce any symmetric variation $S$ take $K=SG^{-1}/2$. This change factors through the variation of $Q$ and has six independent directions.

Consequently $m\ge6$. **If the number of independent configuration components attains this lower bound**, the inverse function theorem makes the inferred metric itself a local set of configuration variables. A point change of configuration has a canonical lift via $\pi_Q\cdot\delta Q=\pi^{ij}\delta h_{ij}$. No conjugate pair is lost. The determinant supplies a volume density. Locally the connected rotation group fixing the metric fixes the chosen branch of $Q$, so no invariant vector $c$ survives. Any shift-invariant scalar of this dependence has energy density $`\sqrt h\,h_r(q,Y)`$ with $q=\pi/\sqrt h$ and $Y=h^{ij}k_i k_j/2$. For the mark defining the metric, $`(h_r)_{qq}(0,0)(h_r)_Y(0,0)=1`$ by construction.

The extra premise is **saturation**. With $Q$ consisting of a metric and a scalar $\sigma$, take $a=e^\sigma/\sqrt h$ and $`b^{ij}=e^{-\sigma}\sqrt h\,h^{ij}`$. Every gap gives exactly the same metric at arbitrary $\sigma$. Measuring the momentum response separately can reveal $\sigma$. Survival of an observer has not eliminated the seventh field. Gravitational momentum or derivative dependence in the response would also change the argument.

## 3. What feeds into the gravitational calculation

Assume a spatially covariant scalar constraint density depending on $Q$ through at most two spatial derivatives and on the conjugate momenta without their derivatives. Work on a regular minimal branch. In Riemann normal coordinates the metric at the point is the identity and its first derivatives vanish. Its quadratic term is $-R_{ikjl}x^k x^l/3$ in the standard curvature convention. Thus the only independent geometric second derivatives available to a coordinate scalar are carried by the Riemann tensor. In dimension three this tensor is determined by Ricci. Dividing the density by $\sqrt h$ gives a general scalar function of the momentum per volume and the spatial Einstein tensor, invariant under simultaneous rotations. There is no requirement of a polynomial in either argument. A density invariant only after integration up to a boundary term needs separate treatment.

Use three copies of the mark and a regular energy-filling clock as in [the local calculation](../Clock-Sky/Local.md). This yields the starting class of [the directional proof](Curvature.md). No derivation of the differentiable manifold, dimensionality, finite-to-continuum limit, restriction to two spatial derivatives or absence of extra matter couplings is claimed.

The [numerical check](../../collection/Joint-Geometry/ruler.py) tests shear changes of coordinates, a nonquadratic response that passes six directions and fails the seventh, and the unobserved extra scalar. [Output](../../collection/Joint-Geometry/ruler.txt).
