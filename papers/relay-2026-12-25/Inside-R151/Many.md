# A second route from many lines to one energy law

**R151 · Written proof [D] · Any momentum dimension at least two**

[Main proof](README.md) · [Shorter design in three dimensions](Four.md) · [Polynomial checks](geometry.py)

Can the endpoint slopes change from one parallel line to another and still produce the same reflection test? They can be allowed to do so initially. With enough directions the comparison forces them to be independent of the base point. This proof uses more directions and five derivatives. It offers a separate check on the mechanism in the [four-direction result](Four.md).

## Premises and conclusion

Let $E$ be $C^5$ on a connected open subset of affine momentum space of dimension $d\ge2$, with positive definite Hessian $H$. For each tested direction, on every sufficiently small line interval through every point require a pair of constant slopes straddling the directional body derivatives and giving the reflection comparisons in the main paper. The pair may at first depend on the line. Use fixed linear coordinates to label the scales of the directions.

Choose directions determining all homogeneous polynomials of degree nine. This means a form of that degree which vanishes at all the directions must be zero everywhere. For example, use $(1,i_2,\ldots,i_d)$ where the indices are nonnegative integers with sum at most nine. The count is $\binom{d+8}{9}$, hence 55 in three dimensions. Indeed dehomogenize with first coordinate one. The products of falling factorials in the remaining coordinates, indexed by the same list, give a triangular evaluation matrix with nonzero diagonal in increasing total degree. The argument needs all translated line comparisons, not 55 reflection measurements.

**Then** the energy is affine plus the square root of a strictly positive quadratic with positive definite leading part. If in addition a common smooth positive clock rate fits all tested lines through the phase rule in the main study, degree three suffices in place of nine. That gives ten directions in three dimensions. Neither count claims optimality.

## 1. Force the cubic derivative

At one point write $h=D_n^2E$, $c=D_n^3E$, $q=D_n^4E$, $f=D_n^5E$, as homogeneous polynomials of the direction $n$. On each tested line the main proof gives an affine part plus a square root $U=\sqrt{K+(\gamma t+\delta)^2}$ with $K,\gamma>0$. Therefore $h=\gamma^2 K/U^3$. On that line $h^{-2/3}$ is quadratic. Its third derivative vanishes, which after clearing factors gives

$$
9h^2 f-45hcq+40c^3=0 .
$$

This is the classical planar conic differential equation, discussed for example by [Landsberg](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-44/issue-1/Differential-geometric-characterizations-of-complete-intersections/10.4310/jdg/1214458739.pdf#page=20). Here all terms have directional degree nine. Thus the identity holds as a polynomial in every direction, point by point. Over the real numbers a positive definite quadratic in at least two variables is irreducible, since a real linear factor would give a nonzero zero. Unique factorization shows $h\mid c^3$ and then $h\mid c$. There is a single covector $b$ at this point with $c=3b(n)h$.

For the clock alternative, insist on one positive smooth $r$ satisfying the phase rule on each comparison interval. The main study gives $r$ proportional to $1/U$ there, with an interval-dependent constant. Consequently $c=3(D_n\log r) h$ on the tested directions. Both sides have degree three. Degree-three determination supplies the same identity with $b=d\log r$.

## 2. Integrate the tensor condition

Indices denote derivatives in an arbitrary affine basis. Repeated upper and lower indices are contracted. Polarizing the cubic gives

$$
H_{ij,k}=b_iH_{jk}+b_jH_{ik}+b_kH_{ij}.
$$

Contract with the inverse Hessian. The derivative of the log determinant gives $(d+2)b_k=\partial_k\log\det H$. In particular $b$ is a gradient. A change of basis multiplies the determinant by a positive constant and has no effect on this derivative. Put $W=(\det H)^{-1/(d+2)}$, so $b_i=-W_i/W$.

Differentiate the displayed tensor equation with respect to the coordinate indexed by $l$ and subtract the equation with $k,l$ exchanged. Terms involving third derivatives symmetric in $k,l$ cancel. Substituting the tensor equation again and putting $T_{il}=\partial_l b_i-b_i b_l$ yields

$$
T_{il}H_{jk}-T_{ik}H_{jl}+T_{jl}H_{ik}-T_{jk}H_{il}=0.
$$

Contraction with $H^{jk}$ gives $d T_{il}=(H^{jk}T_{jk})H_{il}$. Since $W_{il}=-W T_{il}$, one has $D^2W=a H$ for a scalar function $a$. Commuting another pair of derivatives gives $a_k H_{ij}=a_j H_{ik}$. Contract with $H^{ij}$ to obtain $(d-1)a_k=0$. Thus $a$ is constant.

On any tested line the cubic identity gives $h W^3$ constant. Since $h=\gamma^2 K/U^3$, $W$ is a positive constant times $U$ there. Therefore $W''>0$ and $a>0$. This sign excludes the parabolic solution of the general conic equation. The difference $W-aE$ is affine. Finally,

$$
\partial_{ijk}(W^2)=2a(W E_{ijk}+W_i H_{jk}+W_j H_{ik}+W_k H_{ij})=0 .
$$

So $(W/a)^2$ is a single quadratic polynomial on the connected domain. Writing $U=W/a$, its quadratic part is $G=U H+dU\otimes dU>0$. For any displacement $s$ from any fixed base point the polynomial has value $(U+dU(s))^2+U H(s,s)$, with quantities on the right evaluated at the base point. This is strictly positive everywhere in the full affine space, including at its minimum. Completing the square gives

```math
E(P)=e_0+w(P)+\sqrt{m^2+G(P-P_*,P-P_*)}.
```

By uniqueness of the affine plus root decomposition along any tested segment, its slopes must equal $w(n)\pm\sqrt{G(n,n)}$. In particular there is no residual dependence on the line's transverse location. With the clock, $r$ is a global constant times $1/W$. The proof predicts a compatible pair on each untested direction of this graph. Physical signals on those directions require separate evidence.
