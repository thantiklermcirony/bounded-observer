[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Main/Identity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# When a matter record is also a record of geometry

[Main](README.md) · [Loaded clock](../Through/README.md) · [Symbolic and detector checks](../../../../papers/observation-2026-12-24/Inside-R110/Main/spin.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R110/Main/spin.txt)

Suppose a field is intended to record a change in the expansion of its own environment. What kind of kinetic coupling would make that statement exact? In the family below the target response fixes the functional dependence on one of the fields. The remaining choice of material is substantial.

## 1. Work backwards from the desired reading

In the central homogeneous reduction write $\bar B=B-N(u)$ to remove the known null carrier contribution. Let the transverse area be $T$. The squared time velocity of $(\phi,X,w)$ in the kinetic metric is $K=p^2+e^{-\phi}v^2+b^2$. With $Z=x$ the total squared derivative sum is $E=K+H$. For **any** smooth $H$ of the three fields,
$$
E'=-2K/T,\qquad (T^2 E)'=2T H,\qquad P'= -T H_w/2,\qquad P=T w_T.
$$
To see the first identity, differentiate $K$ and substitute the three equations of motion. All material forces contribute $-H'$ and the remaining damping is $-2K/T$. The second is the product rule. The third is the $w$ equation.

Try to obtain a pointwise identity between a meter charge and a change in energy:
$$
T^2(E-H_0)+cP=\text{constant}.
$$
Differentiating gives $2T(H-H_0)-cT H_w/2$. For a nonzero constant $c$, conservation for all local states of this ansatz therefore requires and suffices that
$$
H_w=\frac4c(H-H_0),\qquad H=H_0+e^{4w/c}D(\phi,X).
$$
Sufficiency is direct. For necessity allow arbitrary local field values in the region and set the initial derivative to zero in the displayed balance law at each value. This is a functional selection result **conditional on demanding this particular exact meter**, a constant $H_0$, a linear charge and the stated kinetic ansatz. It does not derive the measurement objective. A change of meter units affects $c$.

We use $c=4$ in the unsaturated region. At activation $T^2(E-H_0)=1$ and $P=0$. Thus
$$
T^2(E-H_0)+4P=1.
$$
By the Einstein constraint,
$$
\boxed{\bar B_T=\frac1{2T}+\frac{3H_0 T}{4}-\frac{3P}{T}.}
$$
The pointer measures how much the longitudinal rate changes in this area coordinate, relative to the clock and gradient background. It is inferable from the geometric data in the chosen material frame. With the common initial constant fixed at 4,
$$
\bar B(T)-\bar B(4)=\tfrac12\log(T/4)+\tfrac{3H_0}{8}(T^2-16)-3w(T).
$$
The pointer **value** records integrated change. Its **momentum** records instantaneous rate. After the coupler turns off the latter stays fixed while the former changes logarithmically. In particular $T=5$ yields $\bar B_+-\bar B_-=3(w_--w_+)$, approximately $0.000906$.

The [first design](../../../../papers/observation-2026-12-24/Inside-R110/Main/first.py) used $1+w$ instead of $e^w$. The [control](../../../../papers/observation-2026-12-24/Inside-R110/Main/first.txt) still distinguishes the signs. Its conserved expression has a different derivative, $2T f g w$ for the proposed left side with $c=4$. A working detector alone does not imply the exact identity.

## 2. Why the cubic appears

Demand equal off-centre baselines $g(1)=g(-1)=0$, equal nonzero first gradients $g'(1)=g'(-1)=2$, and a differing response once motion begins. Every polynomial satisfying the first condition contains $(X^2-1)$. A quadratic cannot have the indicated first gradients. For degree at most three the remaining factor is $aX+b$. The gradients give $a+b=1$ and $a-b=1$, leaving $X^3-X$. The second derivatives then have opposite signs. Allowing higher powers, another sign convention or arbitrary smooth functions destroys uniqueness. These conditions make the first drive common to the two records. The detector has no input channel for the sign except the evolving local fields.

## 3. The correction for a massive receiver

For the [stationary medium](../Through/README.md), write $A$ for transverse area and $R=A'>0$ in conformal time. The equations give
$$
(A^2 E)'=2AR H,\qquad P=A w_T,\qquad P'=-A(H-H_0)/2 .
$$
Set $Y=A^2(E-H_0)-1$. Then $Y'=-4RP'$. At area 4 the initial $Y$ and $P$ vanish. The exact reconstruction is

```math
P(T)=-\frac{Y(T)}{4R(T)}-\frac14\int_4^T\frac{Y R'}{R^2}\,ds.
```

All functions inside the integral are evaluated at $s$. Geometry and the calibrated reader determine the necessary energy by
$$
E=\frac{4}{3A}
\left[R\left(B'+\frac{R}{4A}\right)-\lambda(1-s(A)+s(A)\ell)\right],
$$
where $s(A)$ denotes the pressure switch and $\ell=e^{B-B_0}$. The extra integral is forced by the reader's own effect on area. Omitting it would silently impose a linear area clock. This is a history-based reconstruction. The local field itself already obeys its differential equation.

## 4. The boundary of the exact local law

In the inhomogeneous Main system, write $\mathcal D f=\partial_T(T f_T)-\partial_x(T f_x)$. The Einstein constraints give $\mathcal D\bar B=\kappa T|S|^2$ after subtraction of the carrier. The $w$ equation gives $\mathcal D w=T H_w(Z_T^2-Z_x^2)/2$. Thus wherever the exponential law is active without saturation,
$$
\mathcal D(\bar B+2\kappa w)=\kappa T
\left[\phi_x^2+e^{-\phi}X_x^2+w_x^2+H_0 Z_x^2+(H-H_0)Z_T^2\right].
$$
The right side exhibits the exact terms that a spatial generalization must control. In particular the central formula cannot simply be applied to a second front passing through the receiver. None of the formulas identifies one preferred microscopic action for nature.
