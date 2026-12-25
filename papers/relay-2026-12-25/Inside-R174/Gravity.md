# When do local clock settings force matter and geometry to separate?

**R174 · A gravity theorem** · [Guide](README.md) · [Algebra in Lean](Slice.lean) · [Exact checks](slice.py) · [Output](slice.txt)

A rate that varies across a room describes how quickly to advance the time slice near each point. Consider the same initial data under four settings for this rate, called a lapse. Each must preserve the equations that make the data admissible. What joint law can do that?

**One can start with a single function mixing gravitational momentum, curvature, scalar fields, their momenta and gradients. In the class below the comparison forces a split.** On the branch selected by a positive wave test we recover the Einstein canonical constraint plus a matter Hamiltonian. Its energy-current identity is exactly the one reached from [the independent rest experiment](Assembly.md). The coupling strength, relative sign, vacuum term and a large family of matter laws remain free.

## 1. Where the argument starts

Use a three-dimensional slice with a dynamical positive metric $h$, volume density $s=\sqrt{\det h}$, symmetric momentum density $\pi$ and finitely many scalar pairs $(\phi^A,p_A)$ with canonical brackets. Set $u^{ij}=\pi^{ij}/s$, $q_A=p_A/s$ and $k_i^A=\partial_i\phi^A$. We use the positive gradient convention. Raise and lower with $h$ and take traces with it. This assumes a metric variable. Neither records nor an affine comparison alone supplies one.

Take the usual generator of spatial coordinate changes and a spatially covariant analytic scalar constraint locally solvable for the intrinsic scalar curvature $R$ with nonzero derivative. Allow all joint dependence on the displayed variables through the metric and optionally orientation. Exclude other fields, background tensors, extra derivatives, traceless Ricci arguments and explicit position dependence. The local equations become

```math
 2\nabla_i u^{ij}=\sum_A q_A k^{Aj},\qquad C=s\,[R+f(u,\phi,q,k;h)]=0. \tag{1}
```

Original nonlinear dependence on $R$ is allowed. A nonvanishing multiplier of the constraint rescales the lapse on the constraint surface. It adds the same gradient of its log absolute value to all the readings. The conclusion concerns the surface and its flow up to this freedom.

**Comparison.** At each local analytic preparation used below require pointwise preservation of the scalar constraint to first order under four smooth nonzero lapses $N_0,\ldots,N_3$, with the three covectors $d\log |N_i/N_0|$ independent at the point. Arbitrary compact test smearings near that point suffice. Four integrated bracket values alone would be inadequate. Spatial transport preserves a vanishing constraint. These are evolution settings. A physical clock realization would also have to count its controls and stress.

[Four material settings](Readings.md) give a sufficient alternative on one open set, using fixed functions of the scalar fields already present.

## 2. What a change of clock measures

Use the trace pairing for symmetric matrices. In a local orthonormal frame put

```math
 A=f_u-I\,\mathrm{tr}(f_u),\qquad J^j=\nabla_i A^{ij}+\sum_A f_{q_A}f_{k^A_j}.
```

Use the contravariant version of $A$ outside the frame. Writing $C[N]=\int NC$ gives

```math
 \{C[N],C[M]\}=\int s\,(N\,dM-M\,dN)_j J^j.                     \tag{2}
```

Terms without lapse derivatives cancel. Curvature variation with respect to the lower metric contributes $s(\nabla^i\nabla^j N-h^{ij}\Delta N)$. Pair with $M f_u$, antisymmetrize and integrate once to obtain the divergence above. The scalar variation contains $-\partial_j(s N f_{k^A_j})$, paired with $M f_{q_A}$. This gives (2) without separating the arguments of $f$.

Integrate the test derivative off $M$. Preservation requires $`2\,d\log |N|(J)+\nabla_jJ^j=0`$. Subtract the reading with $N_0$. Independence gives $J=0$ at this point, as in [Slice.rates](Slice.lean). One reading could trade a nonzero current against its divergence.

## 3. Which derivatives can actually vary?

Fix the point values in (1) with $R$ determined there. Independently prescribe the first derivatives of $q$, the symmetric Hessians of the scalar fields and the first derivatives of $u$ subject only to its divergence.

Local realization is possible even with $h=e^{2w}\delta$ and $w=dw=0$ at the origin. We use a subset of admissible data. The metric need not be flat. Prescribe analytic $\phi,q$ with these derivatives and the three components of $u$ tangent to $x^1=0$ as analytic functions of all coordinates. Solve the momentum equations for $\partial_1 u^{1j}$. Their values and tangential derivatives on the plane are free. The missing first derivatives are exactly those fixed by the divergence.

The formula $R=e^{-2w}(-4\Delta w-2|dw|^2)$ solves the scalar equation for $\partial_1^2 w$. Introduce $z_i=\partial_i w$. Use $\partial_1 w=z_1$, $\partial_1 z_i=\partial_i z_1$ for $i>1$, and solve for $\partial_1 z_1$ as above. On the plane prescribe $w,z_1$ and the consistent tangential derivatives. This is a first-order system in normal form with analytic coefficients, only tangential derivatives on the right, and no hidden normal derivatives in $f$. The [Cauchy–Kowalevski theorem](https://math.jhu.edu/~dodson/Math632_HyperbolicPDE-LectureNotes.pdf#page=11) gives a local solution. The definitions of the tangential derivatives propagate by commutation. This constructs initial data. It gives no guarantee of global completion or physical access.

## 4. Why the mixed terms disappear

Work on open product neighborhoods in these variables. The only derivatives of momenta in $J$ come from $\nabla A$.

1. Vary $\partial_i q_A$. This gives $A_{q_A}=0$.
2. Vary the Hessian of one field. The coefficient $C^{ij\ell}=\partial A^{ij}/\partial k_\ell^A$ is symmetric in $i,j$ and must be antisymmetric in $i,\ell$. Alternating these two interchanges takes it back to itself with the opposite sign. Thus $A_k=0$. See [Slice.hessian](Slice.lean).
3. For $T=A_u$ the map $(U_i)\mapsto\sum_i(TU_i)^{ij}$ vanishes whenever $\sum_i U_i^{ij}=0$. The latter map is onto by varying diagonal entries, so the former factors through it by a linear map $B$. Taking a single nonzero slice $U_i$ gives row $i$ of $TU$ equal to $B$ applied to row $i$ of $U$. This holds for every $i$ with the same $B$. Symmetry on $U=xx^T$ makes $Bx$ parallel to every $x$ in the sense $`x_i(Bx)_j=x_j(Bx)_i`$. Hence $B=aI$ and $`T=a\,\mathrm{Id}`$. [Slice.factor and Slice.scalar](Slice.lean) prove the linear steps.
4. In six independent components $\partial A_r/\partial u_s=a\delta_{rs}$. For $s\ne r$ equality of mixed derivatives gives $\partial_s a=0$. Covariance leaves only $A=a(\phi)u+b(\phi)I$. Invert trace reversal in three dimensions and integrate to get

$$
 f=\tfrac a2 Q(u)-\tfrac b2\mathrm{tr}u + m(\phi,q,k;h),\quad
 Q(u)=\mathrm{tr}(u^2)-\tfrac12(\mathrm{tr}u)^2.
$$

In $J$ the only remaining dependence on the point value of $u$ is $u^{ij}\sum_A a_{,A} k_i^A$. Independent variation of $u$ and an open set of gradients gives $da=0$. This constant extends on a connected branch. The rest of the equation is

$$
 \sum_A m_{q_A}m_{k^A_j}
    =-\sum_A(\tfrac a2 q_A + b_{,A}) k^{Aj}.                     \tag{3}
$$

This calculation permits arbitrary initial mixing, even without time reversal. It uses derivatives available **on actual local constraint solutions**.

## 5. The sign, the shift and the Einstein branch

Set $\gamma=-a/2$. Vary $q_A$ at fixed fields and gradients. The derivative of the left side of (3) is $\gamma k^{Aj}$. A single positive ratio to a nonzero component selects $\gamma>0$. For one scalar at a stationary state $q=k=0$, $m_q=0$, positive kinetic and gradient stiffness also select this sign. Indeed the coefficient of $q k$ then gives their product. Without stationarity a term involving $m_q m_{qkk}$ can also enter.

For $a\ne0$ define

```math
 u'=u+(b/a)I,\qquad q'_A=q_A+2b_{,A}/a.
```

This translation adds the functional derivative of $`\int 2s\,b/a`$ to the momenta. It preserves the symplectic form and spatial generator. Completing the square gives $f=-\gamma Q(u')+\widetilde m$ with $\widetilde m=m(\phi,q'-2db/a,k;h)+3b^2/(4a)$. Equation (3) becomes $`\sum_A\widetilde m_{q'_A}\widetilde m_{k^A_j}=\gamma\sum_Aq'_A k^{Aj}`$.

On the selected branch choose $\kappa=\sqrt{\gamma}$, multiply (1)'s scalar constraint by $-1/\kappa$ and let $H=-\widetilde m/\kappa$. Thus

```math
 \boxed{\frac{C_{\rm norm}}{s}=\kappa Q(u')-\frac{R}{\kappa}
      +H(\phi,q',k;h),\qquad
      \sum_A H_{q'_A}H_{k^A_j}=\sum_A q'_A k^{Aj}.}                 \tag{4}
```

With the usual spatial generator this is the canonical Einstein gravitational term. A constant in $H$ includes a cosmological term. Its value is free. Choosing the overall sign of the constraint still leaves the relative sign of gravity and material kinetic energy to be checked.

**Converse.** Before the final rescaling the current is $`-\gamma(2\,\mathrm{div}\,u'-\sum_A q'_A k^A)`$ with raised spatial index. The rescaling divides the bracket by $\gamma$. Thus (2) gives exactly the spatial generator with shift $`h^{-1}(N\,dM-M\,dN)`$. This checks the normalization and sufficiency of (4) for these comparisons. Spatial covariance supplies the brackets involving the spatial generator. Local preservation does not establish global well-posedness.

## 6. What still fits

* For $a=0$ take $`f=-\phi\,\mathrm{tr}(u)/2+q-|k|_h^2/2`$. Then $A=\phi I$ and $J=0$ even away from (1). There is no quadratic gravitational kinetic term.
* For $a>0$ take $b=0$ and $`m=q^2/2-a|k|_h^2/4`$. Equation (3) holds with the opposite gradient sign from a stable wave.
* With $\gamma>0$, $`\widetilde m=\pm\sqrt{(1+q'^2)(1+\gamma|k|_h^2)}`$ passes (3) in shifted variables. At $k=0,q'=q_0$ its scalar squared speed in the original lapse is $\gamma/(1+q_0^2)$ by the product of its momentum and gradient Hessians. In (4)'s units this becomes $1/(1+q_0^2)$. An exact gravitational law allows a material background to slow small signals. Compare [the electromagnetic control](Gauge.md).

The [exact computation](slice.txt) leaves one of 36 directions in $A_u$. Restricting to second derivatives of a scalar leaves one of 21. Per scalar it rules out all 18 entries of $A_k$ and all six of $A_q$. A deliberately added gradient term fails on all 96 test cases. [Slice.lean](Slice.lean) covers the linear steps and one component of (3)'s shift. The field variation, existence, integration and interpretation remain written proofs.

## 7. How this relates to the programme

R57 allowed arbitrary dependence on both metric momentum and spatial Ricci tensor but started with separately added scalar matter. It tested one running lapse per preparation with more specialized second derivative variations. Here curvature enters through the scalar, four settings are available, multiple fields are allowed and the initial split is eliminated. Neither set of hypotheses contains the other. Compare [Hojman, Kuchař and Teitelboim](https://doi.org/10.1016/0003-4916(76)90112-3), [rigidity with quadratic momentum dependence](https://arxiv.org/abs/1608.08236) and [alternatives with modified time evolution](https://arxiv.org/abs/1905.02000). No priority claim is made.

Equation (4) and [the flat experiment](Assembly.md) meet if the material Hamiltonian and spatial calibration belong to the same local apparatus. Agreement in different models cannot supply that identification.
