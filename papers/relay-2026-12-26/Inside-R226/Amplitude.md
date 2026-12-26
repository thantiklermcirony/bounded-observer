# When an interaction supplies the missing ruler

**R226 · A test using a field that can change its internal state**

[Guide](README.md) · [Linear ambiguity](Scale.md) · [Worked examples](amplitude.py)

If a wave has twice the amplitude, does its local force become twice as large, four times as large or something else? Compare this experiment at nearby events. The change with amplitude has a precise bearing on whether the response can supply the scale of a conformal metric.

We allow arbitrary position-dependent detector gain and even mixing of the field components. The internal connection may have curvature. The substantive premise is that the nonlinear force is the same physical law under parallel transport of the internal state. That condition will have an observable necessary and sufficient test.

## 1 · Local data before a scale is chosen

In dimension $n\ge3$ let $h$ represent a recovered Lorentz conformal class, $w=(n-2)/2$. Work with a real finite-rank vector bundle of field readings, locally just columns $u$. Define $Y_h^B=\Box_h^B-c_n R_h$ with $c_n=(n-2)/(4(n-1))$. A connection matrix $B_a$ acts by $\nabla^B_a u=\partial_a u+B_a u$, and the second derivative includes the base Levi-Civita connection. In a measured frame write the normalized equation as

$$
 Y_h^B u+U(x)u+H_x(u)=0,\qquad H_x(0)=0,\quad D H_x(0)=0. \tag{1}
$$

The nonlinear term has no derivatives of $u$. The linear potential $U$ is unrestricted here. The principal part must be the same scalar wave operator on each component. Equation (1) is a model to test, not an inference from cones alone.

Given local solution data as in [Scale](Scale.md), vary the first derivatives while holding $u$ fixed. The linear dependence on those derivatives must give $2h^{ab}B_a$. Subtract the connection terms and take a derivative in the field argument at zero to find $U$. The remainder gives $H_x$. This needs independent local preparations and known linear combinations of readings. A nonlinear change in the instrument's response to amplitude could corrupt this identification.

A change of internal frame $u'=M(x)u$ sends

```math
 B'_a=M B_a M^{-1}-(\partial_a M)M^{-1},
 \qquad H'_x(u')=M H_x(M^{-1}u').
```

All of the following operations are covariant under this change. No external calibration of $M$ is needed. Define the derivative of a force under transport by

```math
 (\mathcal D^B_a H)_x(u)=
 \partial_a H_x(u)+B_a H_x(u)-D H_x(u)[B_a u].
```

This compares output and input in the same transported frame.

## 2 · A local test for a constant physical law

Seek a metric $g=e^{2\sigma}h$ and a physical equation of the same kind with internal connection $A$, arbitrary linear potential and a nonlinearity $N$ satisfying $\mathcal D^A N=0$. Work in the same measured frame, so any invertible position-dependent linear gain has already been absorbed into $A,N$. The signed trace of the base connection difference gives

```math
 e^{2\sigma}Y_g^A u=Y_h^{A+w\,d\sigma\, I}u .
```

Indeed the kinetic operator contributes $(n-2)d\sigma\cdot\nabla^A u$, while the curvature term contributes $`w\Box_h\sigma+w^2|d\sigma|_h^2`$ multiplying $u$. These are exactly the added connection terms on the right. Therefore $`B=A+w\,d\sigma\,I`$ and $H=e^{2\sigma}N$. Differentiating gives

```math
 \boxed{\mathcal D^B_a H=\beta_a\,J,\qquad
 J_x(u)=(w+2)H_x(u)-w\,D H_x(u)[u],\qquad
 \beta=d\sigma.} \tag{2}
```

The same one-form must work for **every amplitude, every component and every experiment** in this law. Conversely, if (2) holds for a common exact real one-form, choose a primitive $\sigma$ and put

$$
 g=e^{2\sigma}h,\qquad A=B-w\beta I,\qquad
 N=e^{-2\sigma}H,\qquad U_{\rm phys}=e^{-2\sigma}U .
$$

Substitution gives $\mathcal D^A N=0$ and exactly (1) after normalization. This is a necessary and sufficient test within the model. If a positive internal metric preserved by $A$ is also required, its existence must be checked separately. For example all parallel transports around closed paths must preserve the same positive form at a base point. Conversely such a form transports consistently to define the metric.

Where $J$ is nonzero for some accessible amplitude, divide any nonzero component in (2) to obtain $\beta$. Other choices must give the same value. If such points are dense, smooth extension is unique if it exists. If the law is parallel and defined for all amplitudes on a connected patch, a nonzero $J$ somewhere transports to a nonzero one everywhere. Restricting the accessible amplitude range can hide it. Local closedness $d\beta=0$ and vanishing periods on all loops are needed for a global single-valued scale. On a connected region only one overall constant remains.

Under a new representative $\tilde h=e^{2\tau}h$, $`\tilde B=B-w\,d\tau\,I`$, $\tilde H=e^{-2\tau}H$ and $\tilde\beta=\beta-d\tau$. The reconstructed metric and $A$ are unchanged. The internal curvature $dB+B\wedge B=dA+A\wedge A$ is already determined up to frame by the first-order coefficients. This is a connection in the kinetic term. It does not supply a field equation for that connection.

## 3 · Which forces are blind?

For a homogeneous term of degree $k$, the multiplier in (2) is

$$
 \lambda_{n,k}=2-w(k-1).
$$

In a scalar frame with nonzero coefficient $H_k(x)$ the inferred one-form is

$$
 \beta=\frac{d\log|H_k|+(1-k)B}{\lambda_{n,k}} .
$$

Multiple noncritical powers give independent versions of the same reading. Opposite signs of a nowhere-zero scalar coefficient on one connected chart are themselves inconsistent with the parallel law.

The blind case is $k=(n+2)/(n-2)$. If $J$ vanishes identically, integrate the radial equation along every field ray to obtain precisely that homogeneity. Smoothness at zero forces any such nonzero law to be a homogeneous polynomial of integer degree, by a Taylor expansion on each ray. A term flat to all orders cannot have nonzero finite homogeneity. In integer spacetime dimensions at least three the only nonlinear possibilities are

| Spacetime dimension | Blind force degree | Corresponding potential degree if a gradient |
| --- | ---: | ---: |
| 3 | 5 | 6 |
| 4 | 3 | 4 |
| 6 | 2 | 3 |

This is the familiar critical power of the conformal wave equation. If only such terms occur, (2) requires $\mathcal D^B H=0$. When that holds, every scale works at the level of **this** test. Additional constraints on $U$ or $A$ can select among them. In particular the constant mass and curvature ansatz of [Scale](Scale.md) still gives its restrictions. For its four indistinguishable metrics a scalar cubic force with constant physical coefficient remains indistinguishable after gain adjustment. Add a nonzero constant physical quintic, keeping the same measured frame, and only the true relative scale survives.

Allowing freely varying coupling functions removes the inference. Indeed for every chosen $\sigma$ the displayed converse formulas reproduce (1) with a generally nonparallel force. The rule here tests whether there is a scale in which the interaction is constant in the stated sense. There is no proof that all fundamental interactions meet that requirement.

## 4 · Reading curvature and testing disagreement

Once $\beta$ is known, put

```math
 C^a{}_{bc}=\delta^a_b\beta_c+\delta^a_c\beta_b-h_{bc}\beta^a .
```

Then $\Gamma(g)=\Gamma(h)+C$ and

```math
 R^a{}_{bcd}(g)=R^a{}_{bcd}(h)+
 \nabla_c C^a{}_{db}-\nabla_d C^a{}_{cb}
 +C^a{}_{ce}C^e{}_{db}-C^a{}_{de}C^e{}_{cb}.
```

This obtains the connection and the mixed-index curvature before setting an overall length unit. Scalar curvature has inverse-length-squared units. Even locally it requires another derivative of the measured one-form. A near-zero $J$ makes the estimate unstable. For a scalar entry $L=\beta J$, uncertain by $\delta_L,\delta_J$ around measured $\widehat L,\widehat J$, the quotient has error at most

$$
 \frac{\delta_L+|\widehat L/\widehat J|\delta_J}
 {|\widehat J|-\delta_J},\qquad |\widehat J|>\delta_J .
$$

Two disjoint intervals from different amplitudes reject a common $\beta$ at that event, given the bounds. Agreement at finitely many amplitudes alone does not verify the entire force law.

[The replay](amplitude.py) uses two internal components, a curved rotation connection, an unknown anisotropic gain and a varying choice of internal axes. It checks a cubic, a quintic and a smooth mixed law with a trigonometric radial dependence. Then it inserts a nonconstant fifth-order coupling and checks the disagreement between the fifth and seventh orders. These are differential model tests on synthetic data, not a demonstration of experimental access.
