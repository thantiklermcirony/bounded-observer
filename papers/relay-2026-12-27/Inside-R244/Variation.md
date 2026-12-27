# The rods record a phase derivative

**Daniel John Murray · The Bounded Observer · R244 · Connecting the two experiments**

[Guide](README.md) · [Rods](Rods.md) · [One drive](Common.md) · [Clock cost](Gravity.md) · [Ordered operations](Dynamics.md) · [Numerics](variation.py) · [Output](variation.txt)

The main result here links a property of a closed displacement in the linear quantum model to the gravitational response of a classical instrument. The link concerns a derivative at a fixed drive. It also has a fully coupled classical version with indispensable boundary terms.

## 1 · The common integral

Use [Rods](Rods.md), a period per labelled cell, and the quadratic signal $F=(hK-gL)/2$. Fix the initial blank, the interval of the physical clock and the entire source profile. For an experiment with a weak drive $\epsilon f$ denote the linear solution by $q_g$ in this section. Use $Y$ for time. It solves

$$
 (Bq_g')'+gWq_g=J,\quad
 B=Vhc,\quad W=Vk^2r_x/c,\quad J=V f/c
$$

on the undisturbed background from zero initial data. All three coefficients are independent of $g$. The generator in the prepared weak field theory has a drive phase

```math
 \Phi(g)=\frac12\int J q_g\,dY .
```

This is the retarded phase convention of [Dynamics §3](Dynamics.md). The sine interaction is linear at first order in a classical signal around zero. Here the **linear** model is quantized separately. Replacing a sine of a quantum operator by that operator does not follow from weak classical driving alone.

Let $v=\partial_g q_g$ with the source fixed. Then $(Bv')'+gWv=-Wq_g$. The Wronskian gives

```math
 2\Phi'(g)=-\int W q_g^2\,dY+
 [v B q_g'-q_g B v']_{\rm in}^{\rm out}.
```

The terminal term vanishes at a closed setting. It vanishes there even when adjacent parameter values would leave a residual displacement.

On the actual classical solution define a geometric reading

```math
 {\cal B}=[V\dot\sigma]_{\rm in}^{\rm out}
 +2\kappa a\int V b\sinh\sigma\,ds .
```

It uses the two physical ends and a history of the restoring force. It differs from the single terminal rate in [Rods §3](Rods.md). The exact shear equation implies $`\mathcal B=\kappa g\int V L\,ds`$. Since $L$ begins at second order,

```math
 \boxed{\lim_{\epsilon\to0}\frac{\mathcal B}{\epsilon^2}
 =\kappa g\int W q_g^2\,dY=-2\kappa g\Phi'(g)}
 \qquad\text{at a return.}
```

In particular the open-loop phase slope is strictly negative at any nontrivial closed setting. The derivative is evaluated at a single return using the fixed input, without refitting its coefficients for each nearby value of $g$. Exactness of the leading term says nothing about the complete quantum dynamics of the source.

## 2 · Four slots with no candidate-specific switch

Choose any first two disjoint earlier drives, giving free displacement vectors $X_i$ then $Y_i$ for each proposed $g_i$. These are Cauchy data transported to the same comparison time. In a later third interval prescribe $-X_i$ simultaneously for every $i$. In a fourth prescribe $-Y_i$. The endpoint map in [Common §2](Common.md) is onto on **each** open interval. Free transport to the comparison time is invertible. Such common third and fourth drives therefore exist for any finite list of distinct constant stiffnesses. This is a statement about a single spatial mode. The spatially compact travelling field in [Dynamics](Dynamics.md) has separate support constraints.

Let $A$ denote the sum of slots one and three, and $D$ slots two and four. Each pair returns on its own. Compare drives $A+D$ and $A-D$. In the prescribed linear theory the phases of individual slots are even under sign change. At each design point the displacement vanishes and the mixed phase

$$
 M=\frac{\Phi_{A+D}-\Phi_{A-D}}2
$$

equals $\omega(X_i,Y_i)$ from the four ordered cross terms. Its derivative **as a fixed four-slot protocol** can be inferred from the difference of the two weak rod records,

$$
 M'(g_i)=-\lim_{\epsilon\to0}
 \frac{\mathcal B_+-\mathcal B_-}{4\kappa g_i\epsilon^2}.
$$

This is not generally the derivative of the first two slots' symplectic product. The later controls may cease to implement inverses away from the design value. A fringe also requires a calibrated coherent reference and phase unwrapping.

The [calculation](variation.py) uses four successive quarters of $0\le Y\le0.32$ with the blank of [Rods §4](Rods.md). On each slot use local $u\in[0,1]$ and the envelope $[4u(1-u)]^4$. The first two drives use that envelope alone. The second two multiply it by cubics in $2u-1$ fitted by the two endpoint conditions for each candidate. There is no choice between waveforms at runtime.

| Stiffness | Mixed phase | Derivative by sensitivity equation | Derivative from stress assuming closure |
|---|---:|---:|---:|
| 0.375 | 0.00017778284 | −0.00006924745 | −0.00006924745 |
| 0.500 | 0.00017195833 | −0.00002456322 | −0.00002456322 |
| 0.440, off design | 0.00017406231 | −0.00004556427 | −0.00004557419 |

At the off-design value the plus branch leaves a residual of about $1.86\times10^{-4}$. The discrepancy is accounted for by the boundary expression in §1. The stress estimate here uses the computed linear integral, independently of the sensitivity equation. These are simulated quantities. The experiment can be designed to return at selected points, so return itself cannot count as evidence for the true law.

## 3 · Include gravity, the clock and finite signal strength

There is an exact classical counterpart. Keep a regular family of solutions of the quadratic model with the same fixed source and initial data. Vary $g$ at two fixed values of the clock, with $c>0$ throughout. Use the first-order gravitational action of [Gravity §1](Gravity.md), including the source. Write $Q=V(H_x+H_y)$. In proper time the integrand is

```math
 V[-\kappa^{-1}\sum_{i<j}H_iH_j+\mathcal L].
```

Canonical momenta conjugate to $\log R_i,q,Y$ are $-V(\vartheta-H_i)/\kappa,Vp,Vc$ respectively. The time endpoints can move in proper time. The corresponding Hamiltonian term is zero by the constraint. Equivalently vary the action in the clock coordinate, retaining the lapse equation. The variation of $Y$ at a fixed clock reading vanishes. The initial endpoint is fixed.

Let $\partial$ denote the total derivative along this family. Define $Z=\sum_i V_f(\vartheta_f-H_{i,f})\partial\log R_{i,f}$ and $`h_f=V_f p_f\,\partial q_f`$. The field equations remove all interior variations except the explicit term $-VL/2$. Consequently

```math
 \partial S_{\rm total}=-\frac{\partial Q_f}{\kappa}
 =-\tfrac12\int V L\,ds-\frac{Z}{\kappa}+h_f .
```

Combining this with the shear equation gives

$$
 \boxed{\mathcal B=2g(\partial Q_f-Z+\kappa h_f).}
$$

At exact return $h_f=0$, but the length term generally remains. In the [numerical check](variation.txt), for the scale-20 quadratic schedule at $g=0.375$, the raw derivative of the full action is about $-0.000187219$. After subtracting endpoint work it is $-0.00000872012$. A deliberately open drive even gives the wrong sign before the correction. The test uses a fourth-order centered difference along nearby solutions, direct action quadrature, direct shape evolution and integration of the spatial gradient term.

The relation also works for other regular signal functions under a precisely specified variation. Replace $F(b,K,L)$ on the ansatz by $F(b,K,e^\eta L)$. At $\eta=0$ the explicit derivative is $L F_L=-g_{\rm eff}L/2$. With $\partial=\partial_\eta$ the same identity holds with the prefactor $2g$ replaced by $2$. The varied family must preserve the reduction and all other action terms. This names a direction of variation. It provides no evidence that a physical knob for that variation exists.

In particular, on the quadratic branch with $g>0$, if the final lengths and the terminal signal are unchanged to first order in stiffness and the signal returns, a nonzero excursion forces $\partial Q_f>0$. If $Q_f$ also cannot change, the only possible profile has zero signal. A device cannot in general demand silence in the field, insensitivity of all its supporting geometry and a nonzero internal response at once.

[Formal algebra](Record.lean) · [Where the clock cost enters](Gravity.md)
