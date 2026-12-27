# Can agreement force both the clock and its comparison rule?

**R270 · Conditional rigidity on narrow rays · Daniel John Murray**

[Guide](README.md) · [Constant gain calibration](Gains.md) · [Exact calculation](rates.py) · [Results](rates.txt)

Hold two emission events fixed. Change which rays meet. A candidate interval between the emissions should stay the same even though both journeys change. This demand has considerable force once the contact law and the allowed class of interval rules are specified. Nine settings can test a rule whose mixed coefficient has not been supplied.

## 1 · Assumptions that give the test content

Let the second emission be displaced from the first by $E=(T,X)\ne0$ in a common tick and translation chart. The reader need not know either number. Straight rays have directed velocities $`-1<v<u<1`$. Put $D(w)=X-Tw$, positive at both settings so the meeting is later than both emissions. Solving the two linear paths gives the readings

$$
a=f(u)\frac{D(v)}{u-v},\qquad b=g(v)\frac{D(u)}{u-v}.
$$

The unknown positive rates depend only on the selected ray of their own carrier. They are stable across placements, with no additive offsets. Each reading represents a narrow-ray ensemble recovered by scans. Use the independent, loss-corrected contact law

```math
K=1-e^{-2h},\qquad h=\mathrm{atanh}\,u-\mathrm{atanh}\,v .
```

This relation between the observable and the velocity chart is a substantive input. The candidate signed squared interval is

$$
S=a^2+b^2-2ab H(h).
$$

One motivation for this class is degree-two homogeneity in the readings, a second-order Taylor expansion at their common zero and the calibrations $S(a,0)=a^2$, $S(0,b)=b^2$ for each $K$. Apply the Taylor expansion at $(ta,tb)$, divide by $t^2$ and let $t$ decrease to zero. Only the quadratic part remains. The axis calibrations fix its diagonal. These regularity and calibration conditions are assumptions, including where a ray experiment cannot realize the axes. The function $H$ is initially unknown.

## 2 · Nine settings without assuming the kernel

Select four ordered ray labels of increasing velocity. Use the three adjacent pairs, faster ray first, each with the same nonzero $K$. Repeat these three comparisons for **three placements** whose vectors $(T,X)$ are pairwise nonproportional. Different ratios $a/b$ for one fixed ray pair certify this condition directly, since $D(v)/D(u)$ is an invertible fractional linear function of the placement direction.

Require the same $S$ on the three rows of each placement, allowing the value to change between placements. Suppose the common fitted $H$ satisfies $H^2\ne1$. Then at every tested ray, for one constant $C>0$,

$$
f(u)=C\sqrt{1-u^2},\qquad g(v)=C\sqrt{1-v^2},\qquad
H(h)=\cosh h=\frac{2-K}{2\sqrt{1-K}},\qquad S=C^2(T^2-X^2).
$$

No regularity of either rate or the kernel is needed. This concerns only the arguments actually tested. Every additional pair tested at the same three placements with the same placement intervals must follow the same rule at its own rates and contact value.

**Proof.** Write $e_w=(1,w)$. For each pair define a symmetric bilinear form $Q_{uv}$ by

$$
Q_{uv}(e_u,e_u)=f(u)^2,\quad Q_{uv}(e_v,e_v)=g(v)^2,\quad
Q_{uv}(e_u,e_v)=f(u)g(v)H(h).
$$

The two vectors form a basis. Since $E=[D(v)e_u-D(u)e_v]/(u-v)$, the score is $Q_{uv}(E,E)$. Any two forms agree on three projectively distinct directions, so their difference is zero. A nonzero homogeneous binary quadratic has at most two projective zeros. Write the common form as $Q$. It is nonsingular by $H^2\ne1$ and positive rates.

Put $n(x)=(\cosh x,\sinh x)$ and $A(x)=Q(n(x),n(x))$. The four rapidities are $x_j=x_0+jh$. The two-vector determinant identity gives

```math
1-H(h)^2=\frac{\det Q\,\sinh^2 h}{A(x_j)A(x_{j-1})}.
```

The three successive products agree, so $A(x_2)=A(x_0)$ and $A(x_3)=A(x_1)$. But $A(x)=a_0+a_+e^{2x}+a_-e^{-2x}$. The difference $A(x+2h)-A(x)$ cannot have two distinct zeros unless $a_+=a_-=0$. Thus $`Q=C^2\,\mathrm{diag}(1,-1)`$, the sign fixed by positivity. The mixed coefficient, including its sign, follows by substitution. A singular alternative is $f(w)=g(w)=1+\lambda w>0$, $H=1$, giving $S=(T+\lambda X)^2$. It passes invariance and loses one dimension.

Two adjacent comparisons alone can miss a wrong rate even with arbitrarily many placements. On rapidities $-h,0,h$, use $Q=\mathrm{diag}(1,-1/4)$. The rate is $\sqrt{1-w^2/4}$ and both edges give $H=1/\sqrt{1-\tanh^2(h)/4}$. This exceeds one but differs from $\cosh h$.

### Fitting and checking the common value

For readings $(a,b),(a',b')$ at the same placement form

$$
P=a^2+b^2-a'^2-b'^2,\qquad R=2(ab-a'b').
$$

Fit $H=P/R$ on a contrast with largest $|R|$ and check $P=HR$ on all others. Some $R$ is nonzero. Otherwise the two products would be identical quadratics in the placement by the three-direction argument, impossible since their linear factors vanish at different ray directions. The equal-$`K`$ premise must be checked separately.

If observed readings are bounded by $B$ and their simultaneous errors by $\epsilon$, the errors in $P,R$ are each at most $d=4(2B\epsilon+\epsilon^2)$. For observed $|\widehat R|>d$ any consistent exact kernel obeys

$$
|H-\widehat H|\le\frac{d(1+|\widehat H|)}{|\widehat R|-d}.
$$

This bounds the fitted value under exact equality of the contact settings. Approximate matching of $K$ requires separate regularity of $H$. Almost proportional placements can also make reconstruction of the form ill-conditioned.

The [exact example](rates.py) takes $e^{x_j}=(3/4,1,4/3,16/9)$. The common $K=7/16$ gives a fitted $H=25/24$ using durations alone. With entry tolerance $10^{-4}$ the kernel error bound is below $0.000167$. Raising the clock rate at the second velocity by one percent leaves incompatible equations. These are synthetic controls.

## 3 · One placement when the kernel is known

Now fix a single placement. Supply $H(h)=\cosh h$ and compare three distinct first velocities with three distinct second velocities, all nine pairs inward. A common **nonzero** score forces the same rates and interval as §2 on this rectangle.

Use the bilinear product $y\cdot z=y_0z_0-y_1z_1$ as an algebraic representation of the supplied kernel. Define

$$
z(w)=\frac{T+Xw}{(T^2+X^2)D(w)},\qquad
\frac{e_w}{D(w)}=P+z(w)E,\qquad P=\frac{(X,-T)}{T^2+X^2}.
$$

The difference $z(u)-z(v)$ equals $(u-v)/(D(u)D(v))$. Set $U_u=f(u)e_u/[D(u)\sqrt{1-u^2}]$ and likewise $V_v$ with $g$. The score condition becomes

$$
(U_u-V_v)^2=S[z(u)-z(v)]^2 ,
$$

where the left square uses the stated product. Subtract in both indices to get $(U_u-U_{u'})\cdot(V_v-V_{v'})=S[z(u)-z(u')][z(v)-z(v')]$. This matrix of pairings has rank one. If both sets of differences spanned the plane it would have rank two. Hence one triple, say $U$, lies on a line. Pairing its differences with a fixed nonorthogonal difference of $V$ shows $U_u=B+z(u)A$.

For fixed $v$ the squared equation is a polynomial identity in $z(u)$ since it holds at three arguments. Thus $A^2=S$ and $V_v-B-z(v)A$ is both null and orthogonal to $A$. In two dimensions this forces it to vanish because $S\ne0$. Finally $B+zA$ is parallel to $P+zE$ at three arguments. The determinant is quadratic, hence identically zero. Since $P,E$ are independent, $B=CP$ and $A=CE$ for one positive $C$. This proves the claim.

Zero score alone cannot certify null separation. Take $`f(w)=g(w)=D(w)e^{\mathrm{atanh}\,w}`$ for this one placement. Then $a/b=e^h$ and $S=0$ for any source separation. More generally the exponent can be multiplied by $\lambda$ if the comparison rule is $\cosh(\lambda h)$.

## 4 · One placement and an unknown kernel

A continuum of rays can replace the extra placements. Take $N=X^2-T^2\ne0$ and $S\ne0$. Assume all ordered pairs from a common open rapidity interval are available, with $D>0$ there. Let both rates be positive and continuous, $H(0+)=1$, and $H$ differ from one at some realized gap. Then the conclusion of §2 holds throughout that interval. The proof below does not require differentiability as an input.

Write $w=\tanh x$ and define

$$
z(x)=\frac{Xw-T}{D(w)},\qquad F(x)=\frac{f(w)}{D(w)},\qquad \gamma=S/N^2 .
$$

For this section $z$ is a different projective coordinate, with $z'=1-z^2\ne0$. Divide the interval equation by $[D(u)D(v)/(u-v)]^2$ and let the two rapidities approach each other. Continuity and $H(0+)=1$ force the two rates equal at the same speed. Since $z(x)-z(y)=N(u-v)/(D(u)D(v))$, the equation becomes

$$
F(x)^2+F(y)^2-2F(x)F(y)H(x-y)=\gamma[z(x)-z(y)]^2,\qquad x>y.
$$

**A stationary Gram matrix.** Introduce

$$
p(x)=\frac1{F(x)}
\left(1,z(x),\frac{F(x)^2-\gamma z(x)^2}{2}\right),\qquad
[p,q]=p_1q_3+p_3q_1+\gamma p_2q_2 .
$$

Then $[p(x),p(y)]=H(|x-y|)$ with value one on the diagonal. The span is nondegenerate. Indeed continuity and nonconstancy give a pair with $H^2\ne1$, spanning a nondegenerate plane, and the full three-space is also nondegenerate.

For small $t$, simultaneous translation $p(x)\mapsto p(x+t)$ is a linear isometry on the span. Choose a basis from the curve. Its translated Gram matrix is unchanged and pairings with that basis uniquely identify every other translated point in the overlap. The isometries $R(t)$ are continuous and form a local group by testing on that same basis. They are differentiable since

```math
R(t)\int_0^\epsilon R(s)\,ds=\int_t^{t+\epsilon}R(s)\,ds
```

and the integral on the left is invertible for sufficiently small positive $\epsilon$. Hence $p'=Lp$ for a constant generator skew for the given product.

**The curve must lie in a plane.** Suppose it spans three dimensions. Skewness gives

```math
L=\begin{pmatrix}
a&b&0\\ d&0&-b/\gamma\\0&-\gamma d&-a
\end{pmatrix},\qquad
\frac{F'}F=-a-bz,\qquad
1-z^2=d-az-\frac b2(z^2+F^2/\gamma).
```

Thus $b\ne0$ and $F^2=q_0+q_1z+q_2z^2$ with $q_2=\gamma(2/b-1)$. Differentiating gives

$$
(q_1+2q_2z)(1-z^2)=-2(a+bz)(q_0+q_1z+q_2z^2).
$$

If $q_2=0$ then $b=2$ and the quadratic coefficient forces $q_1=0$, contradicting the logarithmic derivative. Otherwise the cubic coefficient gives $b=1$ and $q_2=\gamma$. The third coordinate of $p$ is then a linear combination of the first two, a contradiction.

In the resulting plane the first two coordinates are independent, so $F^2=\gamma z^2+2lz+n$ for constants $l,n$. Substitution yields

$$
\frac{H(x-y)^2-1}{\sinh^2(x-y)}
=(l^2-\gamma n)\frac{1-z(x)^2}{F(x)^2}
\frac{1-z(y)^2}{F(y)^2}.
$$

Here $(z(x)-z(y))^2=(1-z(x)^2)(1-z(y)^2)\sinh^2(x-y)$. The constant prefactor is nonzero. Let $y$ approach $x$ from below. The left side depends only on the gap. Thus $(1-z^2)/F^2$ has constant magnitude and constant sign. Since $1-z^2=N(1-w^2)/D(w)^2$, the common rate is $C\sqrt{1-w^2}$. Comparing the leading coefficient of $F^2$ gives $\gamma=-C^2/N$ and hence $S=C^2(T^2-X^2)$. The original equation now gives $H(h)=\cosh h$ on every realized gap.

## 5 · Scope

The finite tests trade additional placements or a supplied comparison rule for weaker assumptions about the rates. The continuum test uses overlapping velocity ranges and a zero-gap normalization. None establishes the contact law itself. If only the ordering of abstract ray labels and additive gap labels were known, rescaling a rapidity coordinate could replace $\cosh h$ by $\cosh(\lambda h)$. The link to the independently specified contact law fixes that scale. Curved paths, clock history, correlated calibration errors or an interval rule without the assumed scaling and smoothness can require other tests.
