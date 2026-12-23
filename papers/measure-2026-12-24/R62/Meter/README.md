# A finite measurement of the recovered curvature

**R62 · Tidal sampler with deterministic error intervals**  
[Inverse problem](../Inverse.md) · [Three-dimensional identity](../Median/README.md) · [Replay](check.py) · [Transcript](results.txt) · [Lean algebra](Meter.lean) · [Log](Lean-log.txt)

At 19 marked events on one spacelike slice, 703 timelike tidal traces suffice to certify opposite signs of a two-dimensional base curvature in the examples below. No observer needs to travel along a spacelike direction. There is no input identifying the fiber or its circumference. A uniform bound on spatial variation matters. Without one, even exact data at arbitrarily many **finite** events can give the same answers for arbitrarily large opposite curvatures.

## 1. What is supplied

Write $Q=\mathrm{Ric}(g)$ in signature $(-+++)$. In the [Einstein–wave map model](../Inverse.md), $`Q=X^*H`$ is positive semidefinite as an ordinary bilinear form. Restrict it to a marked spacelike chart $\Sigma$ of dimension $n=2$ or $3$, giving $q_{ij}=Q(E_i,E_j)$ in coordinate tangents $E_i$. Require positive definiteness of $q$ near the center.

* In two dimensions the output is the Gaussian curvature of **this restricted metric**. A graph inside a larger target can have a different curvature from its base.
* In three dimensions, if the recovered metric has a unit Killing field, the base curvature is the sum of the extreme eigenvalues of the intrinsic Ricci tensor relative to $q$, by the [median identity](../Median/README.md). That structural hypothesis is additional. The sampling procedure alone does not detect a Killing symmetry.

The device supplies marked coordinates, a common clock unit, a future unit timelike normal $u$ at each event and calibrated relative launch directions in the frame $(u,E_i)$. A freely falling test observer with tangent $U$ reports the trace $Q(U,U)$ of its rest-frame tidal tensor. Use a common absolute error budget $\delta$ on each such report. This budget must include trajectory, synchronization, finite aperture and positioning errors. For example a bound $L$ on the variation of the requested reading over the sampled positions and boosts adds at most $Lr$ for mismatch at most $r$ in those calibrated variables. This is an input requirement, not an instrument design. Every trace may itself use three directional gradiometers. The calculation treats the devices as test systems. Their results can be compared later.

## 2. Recovering the metric without spacelike readings

At each site use $n^2$ directions $E$, the $n$ coordinate tangents and both $E_i\pm E_j$ for each $`i<j`$. For each direction choose $z>0$ so $u\pm\sqrt z E$ are timelike. A conservative cone bound or launch calibration suffices. Write $a=Q(u,u)$, $x=Q(E,E)$, and $b=z g(E,E)<1$. Use the normalized observers proportional to $u\pm\sqrt z E$ and $u\pm\sqrt{z/2} E$. The averages of each opposite pair are
$$
 f=\frac{a+zx}{1-b},\qquad h=\frac{a+zx/2}{1-b/2}.
$$
The mixed normal-spatial terms cancel. The boosts need not be symmetric in coordinate time. The specified directions refer to the same normal and chart tangent at that event.

The difference $d=f-h$ satisfies
$$
 b d=f-2h+a,\qquad
 2d=\frac{zx+ab}{(1-b)(1-b/2)}\ge zx\ge0 .
$$
If $d>0$, recover $b$ from the first equation and $x=((1-b)f-a)/z$. If $d=0$, $x=0$. This removes the need to supply the tangent length as a numerical input to the inversion. If it is known already, one opposite pair suffices and $x$ has error at most $2\delta/z$.

For the two-speed version denote reported quantities by hats. Both averages have error at most $\delta$. Always intersect with
$$
 0\le x\le 2(\widehat d+2\delta)/z.
$$
A negative upper bound rejects the model or error budget. If $\widehat d>2\delta$, set

```math
 \widehat b=\mathrm{clip}_{[0,1]}
       [(\widehat f-2\widehat h+\widehat a)/\widehat d],
 \quad\widehat x=((1-\widehat b)\widehat f-\widehat a)/z .
```

Then
$$
 |\widehat b-b|\le6\delta/\widehat d,\qquad
 |\widehat x-x|\le(2+6|\widehat f|/\widehat d)\delta/z .
$$
The numerator changes by at most $4\delta$, the denominator by $2\delta$, and clipping cannot increase distance to the true $b$. Intersect with this second interval when available. Reject empty intersections. Use the difference of the two diagonal-direction readings divided by four to recover $q_{ij}$ for $i\ne j$. One normal reading is shared across the site. All these bounds tolerate correlated errors.

## 3. Nine or nineteen sites

Use the center, the two axial offsets $\pm l e_i$ and the four corners $(\pm l,\pm l)$ in each coordinate plane. This gives $1+2n^2$ sites and $1+4n^2$ traces per site, hence 153 or 703 traces. Known tangent lengths reduce the totals to 81 or 361.

Require bounds $M_3,M_4$ on the absolute values of all coordinate derivatives of those orders of each component of $q$ over the stencil box. Apply each difference to the **entry intervals** and expand each resulting interval by the stated amount.

| Derivative | Difference | Additional radius |
|---|---|---:|
| $i$ | $(q_+-q_-)/(2l)$ | $M_3l^2/6$ |
| $ii$ | $(q_+-2q_0+q_-)/l^2$ | $M_4l^2/12$ |
| $ij$ | $`\sum_{a,b=\pm1}ab\,q(al e_i+bl e_j)/(4l^2)`$ | $M_4l^2/3$ |

Taylor expansion gives the first two. The last difference is the square average of $\partial_{ij}q$. Centered averaging in each coordinate contributes at most $M_4l^2/6$ by the one-dimensional Taylor remainder. With pointwise component error $e$, the data add radii at most $e/l,4e/l^2,e/l^2$ respectively. Shrinking the box at fixed precision can destroy a certificate. In the two-dimensional linear second-derivative term below the combined error bound is $5e/l^2+5M_4 l^2/12$, minimized at $l=(12e/M_4)^{1/4}$ when both are positive and the stencil fits.

Evaluate with outward intervals, using the first-kind Christoffel columns and the convention of positive sphere curvature,
$$
 A_{ij,m}=\tfrac12(q_{im,j}+q_{jm,i}-q_{ij,m}),\quad
 R_{ijkl}=\tfrac12(q_{il,jk}+q_{jk,il}-q_{ik,jl}-q_{jl,ik})
       +A_{il}^\top q^{-1}A_{jk}-A_{ik}^\top q^{-1}A_{jl}.
$$
Use the center metric. Verify positive definiteness and enclose $q^{-1}$ by cofactors with positive determinant interval. Otherwise refine or abstain. In two dimensions return $R_{1212}/\det q$. In three form $P_{jl}=\sum_{i,k}q^{ik}R_{ijkl}$. This $P$ is the Ricci tensor of $q$, distinct from the spacetime Ricci tensor that supplied $q$.

### A certificate without eigenvalue gaps

Choose symmetric numerical references $`q_*,P_*`$ and let $e_q,e_P$ bound entrywise distances from each using the calculated intervals. Require $`\alpha=\lambda_{\min}(q_*)-n e_q>0`$ or any positive certified lower bound for that expression. Let $T$ bound the absolute generalized eigenvalues of $`(P_*,q_*)`$. For every coordinate unit vector $v$,

```math
 \left|\frac{v^\top P v}{v^\top q v}
       -\frac{v^\top P_* v}{v^\top q_* v}\right|
 \le D=\frac{n e_P+T n e_q}{\alpha}.
```

Subtract the fractions by multiplying the difference by the actual denominator. Entrywise errors change each quadratic form by at most $n$ times the entry error. Taking the minimum and maximum separately changes each by at most $D$. Hence the base curvature lies in

```math
 [\lambda_{\min}(P_*,q_*)+\lambda_{\max}(P_*,q_*)]\ \pm 2D .
```

Any certified enclosure errors in the reference eigenvalues must also be added. They can be bracketed by testing definiteness of $`P_*-tq_*`$ and $`tq_*-P_*`$ at rational trial values via principal minors. Repeated eigenvalues are harmless. The references need not be point estimators. They are convenient centers for enclosures that cover every admissible input.

A constant positive rescaling $q\mapsto c q$ scales both curvature outputs by $1/c$. An unknown common scale thus preserves the sign. It changes the numerical value and must be reflected in error and derivative budgets. Unknown *spatially varying* calibration is a different problem. Unmodeled gravitating sources can also invalidate the interpretation of $Q$.

## 4. Signed examples satisfying both Einstein constraints

Use a flat unit spatial three-torus with expansion tensor $\delta_{ij}/\sqrt2$, so $\theta=3/\sqrt2$. Launch the identity map to a target three-torus at zero normal velocity. Each target below has pointwise coordinate trace three. Consequently $2\rho=3=2\theta^2/3$ and the momentum constraint has both sides zero. This is smooth Einstein–wave map initial data. A time-independent identity map is not required during evolution. These are observations at launch.

Let $k=-1,0,1$. Use centered local coordinates $x,y,z'$ and a smooth radial cutoff in $(x,y)$ equal to one up to radius $1/8$ and zero from radius $1/3$. Multiply each deviation from the identity matrix by the cutoff and extend periodically. The matrices are positive by the indicated support. On the stencil the two families are

```math
 q_{\rm sheet}=\mathrm{diag}(1-kx^2,1+kx^2,1),\qquad
 q_{\rm bulk}=\begin{pmatrix}
 1-(1+k)x^2&0&-y\\0&1+(1+k)x^2&0\\-y&0&1
 \end{pmatrix}.
```

On the first take the marked sheet $z'=0$. Its curvature at the center is $-k$. In the second $\partial_{z'}$ is a unit Killing field. Completing the square gives vertical term $`(dz'-y\,dx)^2`$ and base metric $\mathrm{diag}(1-(1+k)x^2-y^2,1+(1+k)x^2)$, again with curvature $-k$. Direct calculation gives the center Ricci diagonal $(-k-1/2,-k-1/2,1/2)$, including a triple eigenvalue for $k=-1$. The estimator only uses these diagonals as comparison centers and verifies the full error from the data intervals.

Take $z=1/8$, $l=1/16$, $\delta=10^{-8}$ and allow $M_3=M_4=1$ even though the actual components are quadratic on the box. The true normal trace vanishes and the length squares are one or two, used to generate the traces, then withheld from the inversion. The [rational replay](results.txt) checks exact reports and a systematic bias of $+\delta$ on the normal and slower reports and $-\delta$ on the faster ones. Each interval accounts for **all** possible true values within the corresponding report tolerances.

| Restricted dimension | Positive example | Zero example | Negative example |
|---|---|---|---|
| 2 | $[0.997,1.003]$ | $[-0.003,0.003]$ | $[-1.003,-0.997]$ |
| 3 | $[0.953,1.047]$ | $[-0.047,0.047]$ | $[-1.047,-0.953]$ |

These rounded-out intervals include both report patterns. An interval containing zero cannot certify exact flatness.

**All error patterns.** The replay also validates the same procedure against arbitrary simultaneous perturbations of the ideal readings by at most $\delta$. In these tests $d>4\delta$. The reported radius in §2 is bounded by

```math
 e_*=(2+6(|f|+\delta)/(d-2\delta))\delta/z .
```

The true directional value belongs to the reported interval, so the entire interval lies within $`2e_*`$ of that value. Propagate these larger boxes once, using the known examples solely for validation. All later interval operations preserve containment. The calculation takes $`q_*=I`$ and obtains the reference Ricci diagonal by rounding diagonal interval midpoints to the nearest half-integer, charging the entire distance to the interval. The enlarged three-dimensional Ricci entry errors are below $1/4$, so every narrower box produces the same rounding. The envelope rows in the transcript give **worst-case radii below 0.0041 in two dimensions and 0.061 in three** around the actual curvatures. In particular the positive and negative examples stay distinguishable without a statistical noise law.

## 5. Why finite samples alone cannot do this

Keep the same flat spatial data and zero velocities. Modify the unit target metric by $F(x,y)(dx^2-dy^2)$ where $F=Lx^2$ near the center and vanishes smoothly outside a small disk. Its trace stays three. Choose the radius small enough for $|F|<1/2$ and to miss every noncentral projection of a finite set of sample points. At the central projection $F=0$. Both the spacetime metric and the entire spacetime Ricci tensor therefore coincide at every sampled point for every $L$. The base curvature at the center is $L$ by the second-derivative formula. Even the full spacetime curvature agrees at the sampled events, since the common spatial geometry and expansion fix tangential and mixed components by Gauss and Codazzi, and the remaining components follow from Ricci.

One can use a single target with two disjoint such patches of opposite signs. Choose their separation on the base torus outside the finite set of projected sampling offsets and their negatives. Translate the initial identity map to place either patch center at the marked origin. Shrink both supports to avoid all unintended samples. The same target then permits either central sign with identical sampled data. For an adaptive finite sampler follow the flat responses first and choose the patches after fixing that finite list. This is a worst-case obstruction for unrestricted smooth laws, not a claim about a known target with explicit regularity bounds. It concerns pointwise reports on the one marked slice.

[Seven Lean statements](Meter.lean) check opposite boosts, calibration, small-gap fallback, numerator error, polarization, the scalar quotient bound and the extreme sum. The geometry and finite-difference estimates are written proofs. Run `python check.py` with the standard Python library for the rational examples.
