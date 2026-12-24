[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Control/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The sharp short-interval cost of generating entanglement through the common constraint

[Autonomous experiment](README.md) · [Clamped-function proof in Lean](../../../../papers/records-2026-12-25/Inside-R123/Control/Control.lean) · [Calculations](../../../../papers/records-2026-12-25/Inside-R123/Control/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R123/Control/check.txt)

R122 found a fifth-power penalty from a fixed set of three redshift laws. Does a fluid with an arbitrary smooth equation of state escape it? Here is a sharp result for a different class which allows even the two local spin axes to vary during the operation.

## 1. The quantity being optimized

Measure the interval by $u=\log(V/V_i)$, $0\le u\le T$. Use the flat homogeneous expanding branch and reduced root generator as in the [model](README.md). During the comparison interval the operator density on two qubits has the form
$$
 R(n)=R_0(n)(I+F(u)),\quad F=\mathbf a(u)\cdot\boldsymbol\sigma_A+\mathbf b(u)\cdot\boldsymbol\sigma_B,\quad
 n=n_i e^{-u}.
$$
Take $R_0>0$ equal to the mean eigenvalue. All scalar backgrounds are included. $F$ is twice continuously differentiable with compact support in the interval, extended by zero, so the function and its slope vanish at both ends. The stress contains no direct two-spin interaction. Assume for **every fixed unit internal state** with density expectation $\rho$,
$$
 0\le P=n\rho_n-\rho\le\rho,\qquad
 0\le n^2\rho_{nn}\le n\rho_n.
$$
These are nonnegative pressure, the dominant energy condition and the frozen-state acoustic bound. Limit cases can be taken by continuity. They are assumptions on a material family, not consequences of finite observation.

Put $X_0=C V\sqrt{2R_0}$, $S=X_0(0)$. The generator is $X_0\sqrt{I+F}$. Subtract its scalar and one-spin terms, and let $\Theta$ be the integral over $u$ of the operator norm of the remaining joint term. For fixed axes as in the construction, this is the accumulated magnitude of the $ZZ$ phase. For moving axes it is an upper bound on the actual distance traversed after undoing local rotations.

**Theorem.** In this class, optimizing over the baseline and additive controls for each $T$,
$$
 \lim_{T\downarrow0}\ \sup \frac{\Theta}{S T^5}=\frac{23}{245760}.
$$
The supremum is over admissible laws, which can depend on $T$. For a fixed baseline $R_0\propto n^{3/2}$ the corresponding coefficient is $69/1310720$. A known initial product can be turned into a maximally entangled pair with this leading budget. Conversely such a conversion requires $\Theta\ge\pi/4$. Thus the required initial root scale grows at least as $T^{-5}$, and the initial ordinary cell energy $S^2/(2C^2 V_i)$ as $T^{-10}$, at fixed $C,V_i$. This is a cost for the joint operation, even before physical duplication or spatial transport.

## 2. From pressure to a uniform bound on second derivatives

Throughout this proof primes on functions of $u$ denote $d/du$. Write
$$
 q=\frac{nR_{0,n}}{R_0},\qquad c=\frac{n R_{0,nn}}{R_{0,n}} .
$$
Taking a trace gives $1\le q\le2$ and $0\le c\le1$. For any fixed state write $f=\langle F\rangle$. There is also a fixed state with expectation $-f$ at **every** $u$. One can reverse both one-spin Bloch vectors, for instance by taking a product of the two reversed reduced density matrices. The operator inequalities hold for these mixed states too. This is an algebraic evaluation of inequalities. No physical operation reversing unknown quantum states is required.

The two acoustic bounds on $R_0(1\pm f)$ imply

```math
 \begin{aligned}
 |qc f+(1-2q)f'+f''|&\le qc,\\
 |q(1-c)f+(2q-2)f'-f''|&\le q(1-c).
 \end{aligned}
```

The smaller right side is at most $q/2\le1$. Consequently $|f''|\le 1+|f|+3|f'|$. Since both initial data vanish, $y=|f|+|f'|$ satisfies $y'\le1+4y$ almost everywhere. Integration gives $y\le(e^{4u}-1)/4$ and $|f''|\le e^{4T}$. In the fixed $3/2$ baseline replace 1 by $3/4$ in the source term, hence $|f''|\le(3/4)e^{4T}$. All bounds are uniform in the chosen vector.

## 3. The optimal envelope

If a scalar function $f$ is clamped at both ends with $|f''|\le M$, then

```math
 |f(u)|\le M T^2 g(u/T),\qquad
 g(x)=\begin{cases}
 x^2/2&0\le x\le1/4,\\
 1/16-(x-1/2)^2/2&1/4\le x\le3/4,\\
 (1-x)^2/2&3/4\le x\le1 .
 \end{cases}
```

On the unit interval, use the zero slopes to integrate the upper acceleration bound from each end. On the middle half $f(x)+Mx^2/2$ is convex and lies below the secant built from the two already bounded quarter points. This gives the middle parabola. Apply the same argument to $-f$. The squared integral of the envelope is

```math
 \int_0^1 g(x)^2\,dx=2\left(\frac{(1/4)^5}{20}+\frac{1/4}{256}
   -\frac{(1/4)^3}{48}+\frac{(1/4)^5}{20}\right)=\frac{23}{15360}.
```

[Lean](../../../../papers/records-2026-12-25/Inside-R123/Control/Control.lean) proves the pointwise bound for twice differentiable functions on the real line with the stated endpoint and acceleration bounds on the unit interval. It also proves the squared-integral inequality by comparing three integrals and evaluating their polynomial antiderivatives. The scaling to length $T$ is a change of variables.

Take the supremum over unit vectors **after** this pointwise estimate. The result holds for $`r(u)=\|F(u)\|=|\mathbf a|+|\mathbf b|`$, even if the maximizing axis depends on $u$. In particular $r\le M T^2/16$ and

```math
 \int_0^T r^2\,du\le 23M^2T^5/15360 .
```

Taking the supremum only after an integrated scalar estimate would miss this step.

## 4. From the envelope to a joint phase

Let $s=||\mathbf a|-|\mathbf b||$ and $L(t)=\sqrt{1+t}+\sqrt{1-t}$. The two local axes commute at each instant. Expanding the root on their four product projectors, the only joint term is along the product of those axes. Its norm divided by $X_0$ is
$$
 [L(s)-L(r)]/4\le [2-L(r)]/4=r^2 D(r),\quad
 D(r)=\frac1{2(1+\sqrt{1-r^2})(2+L(r))}.
$$
$L$ is decreasing on $[0,1]$. The bound is attained when both local amplitudes are equal. This reasoning uses the instantaneous operator and no derivative of rotating bases, since the dynamics is in a fixed physical spin frame.

Since $(\log X_0)'=1-q/2\in[0,1/2]$, we get the explicit bound with $M=e^{4T}$ or $M=(3/4)e^{4T}$ respectively,

```math
 \Theta\le S e^{T/2}D(\min(1,MT^2/16))\,\frac{23M^2 T^5}{15360}.
```

The limits follow as upper bounds from $D(0)=1/16$.

To see why this is an operational cost, take the interaction picture of all scalar and local terms. The remaining generator has unchanged operator norm because the removed evolution is unitary. The normalized state path after removing a parallel phase has instantaneous speed given by the generator standard deviation, at most that norm. Its projective distance, the angle $\arccos|\langle\psi_0,\psi_T\rangle|$, is bounded by the path length. A maximally entangled pair has overlap at most $1/\sqrt2$ with any product by its equal Schmidt coefficients. Removing local rotations preserves both this bound and maximal entanglement. Thus $\Theta\ge\pi/4$ is necessary. For a fixed $ZZ$ phase of magnitude $\pi/4$ on $|++\rangle$ it suffices. Local corrections can account for any known residual local phases.

## 5. Attainability with smooth matter

For the universal coefficient take $q(0)=2-\sqrt T$, $c=1/2$ throughout the short interval. One local expression is
$$
 R_0(u)=R_0(0)\big(1-B+B e^{-3u/2}\big),\qquad B=2q(0)/3 .
$$
It is positive here, although its extension as that same expression to arbitrarily large $u$ would be invalid. On the interval $q'=q(q-3/2)$ and $q=2-\sqrt T+O(T)$ uniformly. A global positive extension can instead be made by choosing a smooth cutoff $\chi$ equal to one on the interval and zero outside $[-T,2T]$, with $0\le\chi\le1$. Solve $q'=\chi q(q-3/2)$ and $R_0'=-qR_0$. For sufficiently small $T$, $`1<q<2`$ everywhere since the variation is $O(T)$. The acoustic ratio $c=\chi/2+(1-\chi)(q-1)$ is in $[0,1]$. The fixed power-law case simply has $q=3/2,c=1/2$ everywhere.

Extend $g$ by zero outside $[0,1]$. It has a continuous first derivative and weak second derivative bounded by one. Compress its support slightly into the interior, multiplying by the square of the compression ratio, then convolve with a unit-mass nonnegative smooth kernel of smaller radius than the remaining margin. This gives nonnegative smooth $g_T$ supported inside the open interval with $|g_T''|\le1$ and uniform limit $g$ as the margins shrink. Set

```math
 F(u)=m_T T^2 g_T(u/T)\,(Z_A+Z_B)/2
```

with $m_T=1-2\sqrt T$ for the general case, or $m_T=3/4-2\sqrt T$ for the fixed power law. The pressure ratio of the baseline is $q-1$ with upper slack of order at least $\sqrt T$ for small $T$. Perturbations of the density are $O(T^2)$ and pressure changes are $O(T)$. Both acoustic right sides are $q/2$. Their left sides are at most $m_T+O(T)$, strictly below $q/2$ for small $T$. Thus all matter inequalities hold. No boundary impulse is needed.

Here $s=0$ and $r=m_T T^2 g_T(u/T)$. The sign of the joint term is fixed, and $X_0/S\to1$ uniformly. The exact phase integral divided by $S T^5$ tends to $m_0^2(23/15360)/16$ for $m_0=1$ or $3/4$. This proves sharpness. The single lobe may also produce large individual spin phases. Their known residues modulo $2\pi$ suffice for compensation. The paired echo in the [finite design](README.md) instead cancels these phases without needing a residue calibration. It is not claimed to saturate this sharp bound.

The overall normalization $R_0(0)$ can be set to reach $\Theta=\pi/4$ exactly because $\Theta$ scales with $S$ at fixed density shape. The leading budget can also include a fixed finite number of local preparation and correction windows adjacent to the pulse. For example give each duration $T^{4/3}$ with smooth shape and bounded rotation angle. With $S$ of order $T^{-5}$, the required local root modulation is $O(T^{11/3})$, with first and second derivatives $O(T^{7/3})$ and $O(T)$, respectively. Use the projector construction with the actual $X_0$-weighted integral to choose its normalization. This fits the slack of the extended baseline near the comparison and adds $o(T)$ to total duration. A controlled record flip after the joint phase can similarly be included when that explicit final gate is allowed. The lower bound on phase generation presupposes that the comparator is kept out of the comparison interval.

## What could evade the theorem?

A direct joint interaction in the **material** density, a nonzero initial or final splitting, an initially entangled pair, an independent time-dependent drive, or a different equation for the reduced generator falls outside the hypotheses. The theorem does not charge for an unknown microscopic implementation of the coherent profiles. A new irremovable matter scale or a bound on higher derivatives could make the required resources larger. The [numerics](../../../../papers/records-2026-12-25/Inside-R123/Control/check.py) sample 500 clamped profiles, the extremal spline and a family approaching the constant. Uniform convergence and the lower energy cost are analytic conclusions.
