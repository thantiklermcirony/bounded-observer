[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Root/Inverse.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Which part of the law does the meter see?

[Count meter](Echo.md) · [Gravitational reduction](Matter.md) · [Two-level calculation](../../../../papers/records-2026-12-25/Inside-R125/Root/probe.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R125/Root/probe.txt)

The count meter works because an additive change in density produces a mixed phase. How much of the response function could an observer inside this cell infer?

## 1. When can the clock give no information at all?

Take a smooth reduced generator $F(u+x+y)$ in fixed scale time. The background $u$ can be tuned in an interval and $x,y$ are independently varied additive loads. With commuting controls the observable mixed phase per duration is
$$
 D=F(u+x+y)-F(u+x)-F(u+y)+F(u).
$$
It is unchanged by arbitrary extra terms depending solely on either load at the given background. If $D=0$ for all sufficiently small loads at every background, then $F''(u)=0$ and the response is affine. Conversely an affine generator gives no mixed phase. A single pulse duration could hide multiples of $2\pi$. This statement uses a near-zero response or a continuous phase scan.

If $F''(u)\ne0$, two opposite pulses of the form in [the meter calculation](Echo.md) produce a leading interaction $F''(u)xyJ_2$. A bounded fourth derivative controls the relative error at order $(|x|+|y|)^2$ for a fixed nonzero curvature. Thus the ability to count through a shared generator is a generic consequence of curvature given sufficient duration or gain. It does not identify the square root.

## 2. A response test independent of fixed linear gains

For this separate calibration choose **one** pulse of a known nonnegative shape $f(a)$, with $I_m=\int f^m da>0$. Include three independently tunable additive loads with constant unknown nonzero gains $g_1,g_2,g_3$ and expose a measurable phase relative to a common reference. The measured phase is assumed to be

```math
 \phi(x)=\int F(u+f(a)\sum_i g_i x_i)\,da+\text{constant}.
```

Denote by $D_i,D_{ij},D_{123}$ its derivatives in distinct controls at zero. With $F'F''\ne0$,
$$
 \boxed{\frac{I_2^2}{I_1 I_3}\frac{D_1 D_{123}}{D_{12}D_{13}}
 =\frac{F'F'''}{(F'')^2}.}
$$
Differentiating under the integral proves the identity. Unknown linear gains and a common phase multiplier cancel. In contrast to the mixed difference in section 1, the first derivative is sensitive to additive single-control phases. They need independent removal. A reference branch that experiences the same input-dependent phase cannot reveal it. The opposite pulse pair has zero odd moments and cannot itself perform this calibration.

For the expanding square root the right-hand side equals **3** at every admissible background. For a logarithm it equals 2 and for an exponential it equals 1. More strongly, assume a three-times continuously differentiable generator on a connected interval with $F'F''\ne0$. If this ratio equals 3 everywhere, then
$$
 [(F')^{-2}]''=2[3(F'')^2-F'F''']/(F')^4=0 .
$$
So $(F')^{-2}=a u+b>0$ with $a\ne0$. The sign of $F'$ is constant. Integration gives $F(u)=c\pm(2/a)\sqrt{au+b}$. Conversely every square root of an affine argument, up to scale and additive constant with nonzero curvature, gives 3. This is a conditional identification theorem for an entire response curve. The expansion branch, origin and units still need to be specified.

**Failure controls.** For a finite list of backgrounds $u_l$, adding a small multiple of $\prod_l(u-u_l)^4$ to a square root preserves the first three derivatives there. It changes the law between those points. A nonlinear redefinition of the physical additive load can also change the ratio. The experiment requires a common load calibration and a phase reference. A value of 3 in a finite laboratory cannot establish uniqueness of cosmological dynamics.

### A calibration using only two controls and only mixed phases

There is a way around arbitrary local phase backgrounds. With two additive controls $x,y$ use a **single** known pulse and measure the mixed difference in section 1. For $F$ four times continuously differentiable, every derivative involving both controls cancels the local terms, even if the local terms are nonlinear. With $F'' F'''\ne0$,
$$
 \boxed{\frac{I_3^2}{I_2 I_4}
 \frac{D_{xy}D_{xxyy}}{D_{xxy}D_{xyy}}
 =\frac{F''F''''}{(F''')^2}.}
$$
Each derivative supplies its order's shape integral, the derivative of the law and the product of the corresponding gains. The gains cancel. For the square root this invariant is **$5/3$**. A logarithm gives $3/2$ and an exponential gives 1.

If the exact value $5/3$ holds on a connected interval, then $Y=|F''|^{-2/3}$ has $Y''=0$ by differentiation. Thus $Y=au+b>0$ with $a\ne0$, $F''=\pm(au+b)^{-3/2}$ and
$$
 F(u)=A+B u+C\sqrt{a u+b},\qquad C\ne0.
$$
Conversely this family passes. The ambiguity in the affine term is intrinsic to a mixed-phase measurement. A separate test of the preceding ratio fixes whether $B=0$. Adding a multiple of $\prod_l(u-u_l)^5$ spoofs both derivative tests on a finite list.

For a load calibration with known dimensionless $u$, a uniform ratio error at most $\eta$ implies

```math
 |Y''|\le (2/3)\eta\,Y(F'''/F'')^2 .
```

If $Y\le K$ and $|F'''/F''|\le L$ are independently bounded, the deviation from the line through the endpoints of an interval of length $w$ is at most $\eta K L^2 w^2/12$ by the elementary linear interpolation remainder. This is a stability bound for the transformed curvature under **uniform** error. Finite sampled points alone give no such guarantee.

This procedure assumes a coherent way to vary and read both arms within fixed tensor factors. A direct cross-coupling, load-dependent gains or a different physical time can invalidate the inference. It is a criterion for a response function within those assumptions.

## 3. Why the first difference appears at order five or six

Take the two 16-reader preparations A and C of [the intervention theorem](Correlations.md). For the positive sign let $h$ count zero pointers, $M=(h-8)/8$. For an undisclosed fair sign use the same law symmetrized by $h\mapsto16-h$. Direct subtraction gives the following first nonzero differences of moments, A minus C.

| Access | Matching powers | First difference |
|---|---|---:|
| Positive sign known | 0 through 4 | $\Delta\mathbb E M^5=-135/131072$ |
| Sign fair and hidden | 0 through 5 | $\Delta\mathbb E M^6=-2169/1048576$ |

Let $Q(z)=\sum_h(P_h^A-P_h^C)z^h$. For a known positive sign, repeated exact polynomial division gives $Q(z)=-(z-1)^5R(z)$ with all coefficients of $R$ positive. For a hidden sign the power is six and the new coefficients are again positive. The [rational script](../../../../papers/records-2026-12-25/Inside-R125/Root/probe.py) verifies the signs and sums $9/32$ and $241/320$, respectively.

Thus the mean density of the additive law with load $\eta M$ is identical. Even the first four or five moments of density agree. But the difference of mean positive generators $\mathbb E\sqrt{1+\eta M}$ is a **negative** weighted sum of forward differences of order five or six. For $0<\eta<1$ the fifth derivative of the square root is positive, the sixth negative. Repeated integration over unit increments in $h$ gives a strictly negative difference for a positive known sign, and a strictly positive one for a hidden sign. At weak coupling the first powers are $\eta^5$ and $\eta^6$. Inferring the root of a mean would erase precisely this effect.

## 4. A two-level example

Instead of the 17-level protocol, use the additive law
$$
 G=2[I+f(a)(v M+\lambda Z)],\qquad f(a)=(1-4/a)^3
$$
on $4\le a\le64$, zero profile before 4, and observe the meter at scale 64. The profile can continue for larger scale. It does not shut off at 64. Here $0\le v\le0.45$, $Z$ is the meter Pauli operator and $\lambda=g/(64\sqrt2 P_0)$ with $1\le g\le1000$. In log scale the first and second profile derivatives have absolute values at most $4/9$ and $3/2$. Substitution in the pressure and derivative inequalities in the count paper gives positivity and the stated subluminal derivative test even at the largest parameters.

Start with positive $X$ on the meter. The conditional rotation angle is
$$
 \theta(M)=2\sqrt2 P_0\int_4^{64}
 \left[\sqrt{1+f(vM+\lambda)}-\sqrt{1+f(vM-\lambda)}\right]da.
$$
The $X$ and $Y$ plus probabilities are the averages of $(1+\cos\theta)/2$ and $(1+\sin\theta)/2$. This time access to a calibrated transverse phase at nonzero splitting is assumed. At $v=0.10$ for an unknown fair sign the difference in $X$ probabilities at gain one is about $4.00\times10^{-11}$. A gain scan using the model identified $g=656$, giving **0.294266 versus 0.506015**. Both estimates are predictions, with the gain chosen after exploring the formula. The large effect relies on accurate phase control. The 17-level echo is a different, systematic construction.

For reproducibility the script rewrites the square-root difference using the average of the inverse square root on a symmetric interval. Replacing that average by the midpoint costs at most $\lambda^2$ in the inverse-root factor because the second derivative is below 6 on the interval. It integrates the binomial expansion through order 64 with a geometric tail bound, using rational bounds on $\log16$. Trigonometric series with a remainder bound and ten doublings for the larger gain give absolute probability error below $10^{-16}$ before display. The exact moment tests use no floating-point comparison.

The clock law, available scale slice and transverse measurement are assumed. A classical metric that responds differently to each actual count could generate a count-dependent clock phase. The [coherent probe](Echo.md) is needed to test whether quantum correlations survive, and direct interactions would still be a competing explanation.
