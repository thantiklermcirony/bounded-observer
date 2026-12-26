# When three more readings certify every future linear response

**Daniel John Murray · The Bounded Observer · R218 · Analytical draft for review**

[Guide](README.md) · [First 21 readings](Windows.md) · [Finite precision](Limit.md) · [Numerical examples](moments.py)

A fit can be perfect for one experiment and give the wrong answer to the next question. Here is a setting in which a finite test settles the entire input and output law of a measured field. It also isolates what remains unknowable through that field.

## 1 · What is and is not supplied

Use the time, speed bound, aperture, zero initial data and normalized drive in [Windows §1](Windows.md). Allow **any finite number** $N$ of real fields,

$$
 [(\partial_t+\alpha_i\cdot\nabla)^2-G_i:D_x^2]\phi_i+\sum_j M_{ij}\phi_j=e_i^{\rm in}f(x),
 \quad e^{\rm in}=e=(1,0,\ldots,0)^T.
$$

The mass matrix is real symmetric, $`0<M\le LI`$, and all $G_i$ are positive definite. The principal operators are diagonal in the same field coordinates. The spatial chart can be tilted relative to any of the velocity sets. Only the first field is driven and read. The candidate is a two-field model of [Windows](Windows.md) with nonzero coupling in this class.

Use the 21 integrals there. On the same data add

| Weight | Directions | Intervals | Extra reports |
|---|---|---|---|
| $U_0$ | any | 4 | 1 |
| $U_2$ | three coordinate axes | 3 | 3 |
| $U_4$ | the six directions in $\mathcal D$ | 1 | 6 |

**Theorem.** The following are equivalent.

1. All 31 exact reports match those of the candidate.
2. The subspace $\mathcal S=\mathrm{span}(e,Me)$ has dimension two and is invariant under $M$, every diagonal drift matrix and every diagonal matrix of coefficients of the $G_i$. The equations on this plane in the oriented basis below equal the candidate.
3. For every compact smooth source on the first field the entire retarded first-field response equals that of the candidate.

In particular, within this class no experiment through this one linear input and output can count the invisible fields left over. The equality does not decide which of the equivalent underlying systems exists. The test uses 31 real numbers, each accumulated over a region. We make no claim of minimality for 31. A nonzero residual outside the error allowance can reject a proposal. A finite precision pass alone cannot certify exact equality.

## 2 · Four intervals constrain the mass spectrum

For $\lambda\in(0,L]$ define the five functions

```math
 w_0(\lambda)=1,\qquad
 w_i(\lambda)=\int_{I_i}\frac{1-\cos(t\sqrt\lambda)}{\lambda}\,dt,
 \qquad 1\le i\le4 .
```

At any list of five spectral points, allowing repeated points with successive derivatives, the matrix of their evaluations on the $w_i$ is invertible. Indeed, a null vector combining the evaluation columns gives a signed combination of step responses and their parameter derivatives with zero integral on each of the four intervals. Its second time derivative has at least four positive zeros as in [Windows §2](Windows.md), and one at zero by the $w_0$ equation. If the step combination vanishes identically the same conclusion is immediate. The count and independence for five cosine functions including multiplicities force all coefficients to vanish.

Let the two spectral points of the candidate be $\lambda_-,\lambda_+$. There is a nonzero linear combination $P$ of these five $w_i$ with double zeros at both points. The matrix result forbids any other zero or higher multiplicity, including at endpoints. By analyticity and even multiplicities we choose its sign so $P>0$ elsewhere. Equality of the four integrals and normalization gives

```math
 \int P\,d\nu_{\rm actual}=\int P\,d\nu_{\rm candidate}=0 .
```

The spectral measure at $e$ is positive. It is therefore supported on the same two points, and the weights agree by the independence already proved. This is where positivity is essential.

Consequently $\mathcal S$ is the span of the two nonzero spectral projections of $e$. It is invariant under $M$. Take the second unit vector $w=(\mu_1 e-Me)/g$, with $g>0$ fixed by the measured variance. In the basis $(e,w)$ the restriction of $M$ is the candidate matrix. The orthogonal complement, denoted $\mathcal P$, is also invariant.

## 3 · Testing a hidden mixture of drifts

For each direction $n$ write $A=\mathrm{diag}(n\cdot\alpha_i)$ and $B=\mathrm{diag}(n^TG_i n-(n\cdot\alpha_i)^2)$. Denote orthogonal projection onto $\mathcal P$ by $\Pi$. The restrictions by projection to $\mathcal S$ are diagonal since $e$ is an eigenvector of each of $A,B$. Write their diagonal entries as $(a_1,\bar a)$ and $(b_1,\bar b)$. Define $v=\Pi A w$. For the resolvent $R=(p^2I+M)^{-1}$ one has $Re=r e+d w$ with the same scalar functions $r,d$ as in [Windows §3](Windows.md). Set $`R_\perp=(p^2I+M|_{\mathcal P})^{-1}`$.

The first-order equation (1) there is unchanged for the projected drifts. Thus their values equal the candidate's for the three axes, hence for all directions. The order-two term through the complement is exactly $4p d^2 v^T R_\perp v$, since the two $A$ factors must leave the plane and return. Diagonalize the complementary mass matrix, with eigenvalues $\eta_j$ and components $v_j$. Subtracting the candidate gives

```math
 \delta\widehat U_2
 =\delta b_1\,r^2/p+(\delta\bar b+4\|v\|^2)d^2/p
 -4\,\frac{d^2}{p}\sum_j\frac{\eta_j v_j^2}{p^2+\eta_j}.
```

Here $\delta$ takes actual minus candidate. The identity uses $p^2/(p^2+\eta)=1-\eta/(p^2+\eta)$. In time the terms have the shapes

```math
 F,\qquad J,\qquad Z_\eta=J*S_\eta .
```

Crucially the coefficients in the last sum have **the same sign**. We show that the determinant of the three interval columns of $F,J,Z_\eta$ on $I_1,I_2,I_3$ is strictly positive for every $0<\eta\le L$.

### A uniform sign test

By [Windows §3](Windows.md) each function has form $y=Ct^m f(t)$ for $C>0$, powers $4,8,10$ respectively and the stated cosine averages $f$. With $`D=t\,d/dt`$ let $x=Dy/y$, $z=D^2y/y$. The bounds there give

$$
 |x-m|\le 2/7,\qquad |z-x^2|\le4/7+4/49=32/49 .
$$

For the three functions at the same positive time, $x_2-x_1\ge24/7$, $x_3-x_2\ge10/7$. The slope from the second point $(x_2,z_2)$ to the third exceeds the slope from the first to the second. Their difference is at least

$$
 38/7-\tfrac{64}{49}(7/24+7/10)>0.
$$

Thus the determinant with rows $y,Dy,D^2y$ is positive by factoring the three positive values out of the columns. Equivalently $Z_\eta/F$ is a strictly convex function of the strictly increasing $J/F$. Indeed after dividing by $F$ the determinant sign is that of $D(J/F)D^2(Z_\eta/F)-D(Z_\eta/F)D^2(J/F)$. This gives a positive evaluation determinant at any three strictly ordered times, by the increasing secant slopes. Integrating one time in each consecutive interval proves the assertion by multilinearity.

Take the determinant with interval columns $F,J,\delta U_2$. Matching all three reports for an axis forces it to vanish. The common negative sign just established forces all $v_j=0$. Thus $\mathcal S$ is invariant under every drift matrix, by checking the three axes. The first two intervals now recover $b_1,\bar b$ on all six directions, since the extra terms vanish. These projected coefficients coincide with the candidate.

## 4 · Testing a hidden mixture of spatial geometries

Let $z=\Pi B w$. In order four the only path out of $\mathcal S$ and back is through two $B$ factors. All drift matrices already preserve both subspaces. Every path confined to the plane agrees with the candidate. The exact difference is therefore

```math
 \delta\widehat U_4=\frac{d^2}{p}\,z^T R_\perp z,\qquad
 \delta U_4(t)=\sum_j z_j^2 Z_{\eta_j}(t).
```

All $Z_{\eta_j}$ are strictly positive for $`0<t\le T`$ since each sine factor is positive there. Matching even one interval implies $z=0$. Checking the six directions and using polarization proves invariance for all $B$. The drift matrices and their squares preserve the plane, hence the matrices of coefficients of the individual spatial forms preserve it too. We have proved 1 implies 2.

The full differential equation now splits into two independent blocks. All sources applied to $e$ and all measurements along $e$ are confined to the first block for zero initial data. This proves 2 implies 3. Equality of all responses implies equality of these particular integrals by approximating the step by smooth drives in the time-integrated spatial $L^2$ norm. This proves 3 implies 1.

For example three fields can have identical hidden dynamics along one combination and arbitrary extra mass on the orthogonal combination. If both hidden propagation laws agree, the extra mass can be completely invisible. If their drifts agree and their two shape matrices average to the candidate on $w$ while differing on its support, even the first 25 reports agree. A fourth spatial moment then reveals the discrepancy. The [script](moments.py) constructs both cases.

## 5 · From 31 to 24 fixed reports

The ten extra readings above are useful for diagnosis. **Three extra scalar integrals suffice** for the theorem. Keep the 21 original reports and the last mass interval. Replace the three third-interval axial readings by their sum and the six first-interval fourth-order readings by their sum. These are fixed polynomial weights applied to the field once per interval. They need no knowledge of the fitted parameters.

Indeed the first two time integrals of the second-order differences already vanish on every axis. Thus the three-interval determinant for the sum of the differences vanishes. By linearity it is a sum of nonpositive determinants, each strictly negative whenever the corresponding drift leaves the plane. All must vanish. The argument in §3 now applies without change. The fourth-order differences in §4 are individually nonnegative, so their sum being zero forces each to vanish. The converse follows by summing. This proves the same equivalence using 24 reports, without a known lower spectral bound.

With fixed positive lower spectral bound, [stability](Accuracy.md) gives quantitative estimates for the 24 reports. For candidates on a bounded, nondegenerate range [one further compression](Single.md) suffices.

## 6 · Interpreting a finite tolerance

The exact test gives useful intermediate inequalities. They do not justify replacing approximate equality throughout by exact model reduction.

- Normalize $P$ from §2 in any fixed way. If each mass report differs by at most $\epsilon$, the spectral weight on a closed interval away from both candidate masses is at most $\epsilon\sum_{i=1}^4|P_i|/\min P$ there, with $P_i$ its coefficients in the displayed basis. The same inequality holds for a closed set bounded away from zero and the two roots.
- Given the **exact** previous spectral and projected drift matches, let $C(\eta)$ be the determinant in §3. Then the determinant with third column $\delta U_2$ is $-4\sum_j\eta_j v_j^2 C(\eta_j)$. If a positive lower spectral bound is available, the factors multiplying $v_j^2$ have a positive minimum by continuity. A nearly zero determinant then bounds drift leakage.
- Given exact agreement of the first 25 separate reports, the last test bounds $`\|\Pi B w\|^2`$ by the time-integrated fourth residual for that direction divided by $\min_{0\le\eta\le L}\int_{I_1} Z_\eta$. The endpoint at zero uses $S_0(t)=t$. This minimum is positive for the fixed coupled candidate and fixed trial. In an actual noisy fit one must propagate errors in the earlier matches before applying this implication.

Nothing here requires matter in nature to have two fields, finite dimension, constant principal parts or a positive symmetric mass matrix. Those assumptions delimit the test. In particular nonlinear interactions, different initial states, inaccessible parts of the aperture and spatially varying couplings can invalidate the conclusions. The result separates identifying a response law from identifying every object in a world producing it.
