# The price of transferring momentum and the wave cone

**R170 · Main theorem** · [Overview](README.md) · [Comparison](Exchange.md) · [Finite reach](Reach.md) · [Formal scope](Checks.md)

Suppose a pair of cells can share a load slightly differently. There may be a price for absorbing the momentum that moves elsewhere. Can a bound on that price determine the propagation speed of an entire family of waves?

## 1. One implication, with its inputs visible

In a calibrated direction the momentum is $j(x)=Q(x)/2$ with $Q(x)=\langle x,Kx\rangle$ for a symmetric involution $K$. Take real active coordinates $x$ and energy $F$. Other variables are fixed. The physical map into these coordinates is in [Fields](Fields.md). We use a real finite-dimensional inner product space for this application. The four Lean files use a real inner product space with continuous linear maps.

Assume the following on the **whole active space**.

* The energy is twice continuously differentiable. Define $G=K\nabla F$, $A=DG=KF''$. The normalized energy-flow identity is $Q(G)=Q(x)$. This is a substantial input.
* There is a fixed price $0\le c<1$ such that each pair $x,v$ admits a constant $C$ for which, for all sufficiently small positive $h$,

$$
 2F(x)\le F(x+hv)+F(x-hv)+c h^2|Q(v)|+Ch^4. \tag{1}
$$

One can let the price depend on the frozen variables and direction. Uniformity in the active loads on that slice matters. The number one is set by the relative units in the flux identity. No characteristic speed is supplied. Equation (1) is a condition on energy differences. [Exchange](Exchange.md) explains how much physics is implicit in it.

**Conclusion** ([Ray.closure](Ray.lean)). At every load,

$$
 \boxed{ A(x)^2=I,\qquad G(x)=A(0)x,\qquad F(x)=F(0)+\tfrac12\langle x,KA(0)x\rangle .}
$$

Thus the active energy is *exactly* quadratic plus a constant. For the canonical wave equations with principal matrix $A$, every physical characteristic has absolute speed one. In particular there are no extra slow modes hiding behind a fastest mode. These conclusions include linearity in the active variables only.

## 2. How a static energy comparison determines a wave speed

The symmetric difference in (1) gives

$$
 \langle v,KA(x)v\rangle\ge -c|Q(v)|. \tag{2}
$$

[Work.lean](Work.lean) proves this using a right-hand minimum and the mean value theorem. In the written argument any additional cost $o(h^2)$ works. The formal comparison uses the displayed fourth-order bound.

The symmetry $A^TK=KA$ follows from symmetry of the Hessian. Differentiate the flux identity and use this symmetry to obtain $A(x)G(x)=x$. For fixed $x$ set

$$
 X(t)=x\cosh t+G(x)\sinh t.
$$

The residual $R=G(X)-X'$ satisfies $R'=-A(X)R$ with $R(0)=0$. Its coefficient is continuous and bounded on any compact time interval. Hence $G(X)=X'$. Differentiation in the initial load gives

$$
 A(X)(I\cosh t+A(x)\sinh t)=I\sinh t+A(x)\cosh t. \tag{3}
$$

[Orbit.lean](Orbit.lean) proves this transport by a Grönwall estimate on a rescaled interval. The hyperbolic functions arise from the differential equation in **load space**. There is no assumption that an observer can perform a spacetime boost.

Fix $v$. Write $A=A(x)$, $u=v+Av$, $w=v-Av$, $p=Q(u)$, $q=Q(w)$ and $d=\langle u,Kw\rangle$. Apply (2) at $X(t)$ to $(e^t u+e^{-t}w)/2$. By (3) its image under $A(X)$ is $(e^t u-e^{-t}w)/2$. After multiplying by four we get

```math
 e^{2t}p-e^{-2t}q\ \ge -c\,|e^{2t}p+2d+e^{-2t}q|.
```

Divide by the growing exponential at each end. The two limiting inequalities $p\ge-c|p|$ and $-q\ge-c|q|$ force $p\ge0$ and $q\le0$. This is exactly where the strict price margin is used.

The form $Q$ is therefore nonnegative on the range of $I+A$ and nonpositive on the range of $I-A$. For any $z$, the vector $y=(I-A^2)z$ belongs to both ranges and is null. In either range, apply the sign restriction to $Q(y+s u')$ for every real $s$ and each vector $u'$ in that range. Its linear coefficient must vanish. Thus $y$ is $K$-orthogonal to both ranges, whose sum is the entire space. Since $K$ is invertible, $y=0$. [Edge.lean](Edge.lean) proves the two limits and the argument with the overlapping ranges. No prior diagonalization or hyperbolicity is needed.

Now $A$ splits every vector into its two eigenparts via $(I\pm A)/2$. Those parts are $K$-orthogonal by symmetry. Hence $KA$ is positive semidefinite by the two signs and positive definite by invertibility. In finite dimensions the multiplicities of the signs of $A$ agree with the signature of $K$. In particular the paid comparison ends up implying nonnegative second variation with **zero** payment.

## 3. Why even the higher powers disappear on a slice

From $AG=x$ and $A^2=I$ obtain $A(x)x=G(x)$. Therefore $e^{-t}G(e^t x)$ has zero derivative. For $r>0$, $G(rx)/r=G(x)$. At the origin $G(0)=0$, so differentiation there gives $G(x)=A(0)x$. Integrate along the line from zero to $x$ to get the energy formula. [Ray.lean](Ray.lean) proves these steps, including the value at the origin.

Conversely, for any positive definite symmetric $P$ with $PKP=K$, the energy $F(0)+x^TPx/2$ has exact flux and satisfies (1) with $c=C=0$. Thus within this domain the result characterizes the whole class. The positive-definiteness and converse arguments are written deductions.

## 4. Exactly which extrapolation is being made?

With a finite reach, even two complete endpoint comparisons give only an interval. [Reach](Reach.md) proves a sharp one and gives an alternative uniqueness theorem from data on the zero-momentum surface. A price below one at every load with no uniform margin can fail. At one there is a smooth global counterexample even for finite differences. At limited reach the positive-energy examples can differ in either direction. These limitations are part of the result.
