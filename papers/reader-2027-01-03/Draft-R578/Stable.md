# How accurately two coherent observations determine the walk

**R578 supplement** · [Numerical checks](stable.py) · [Results](stable.txt)

The first launch excites the hidden branch very weakly near the crossings of the three coordinate axes. A mismatch there is correspondingly hard to detect. The resulting loss of precision can be calculated exactly in the small-error limit.

## 1. The measurement and the result

Use the same two branch states, two spin states, unchanged two-state reference, translation invariance and cover convention as in the completion calculation. In the plus and minus branch basis let $P,Q$ be the two column inclusions. Suppress the reference identity. The target has symbol

```math
 U=\begin{pmatrix}A&B\\-B&-A\end{pmatrix},\qquad
 A=(W_++W_-)/2,\quad B=(W_--W_+)/2 ,
```

where $W_+=e^{ixX}e^{iyY}e^{izZ}$ and $W_-=e^{izZ}e^{iyY}e^{ixX}$ with the Pauli matrices. Write $A=aI+i u\cdot\sigma$, $B=cI+i v\cdot\sigma$, $a=\cos x\cos y\cos z$, $c=-\sin x\sin y\sin z$. For $p=\sin^2 x,q=\sin^2 y,r=\sin^2 z$,

$$
 BB^\dagger=h I,\quad A^\dagger A=(1-h)I,\quad
 h=c^2+|v|^2=pq+qr+rp-2pqr .
$$

Use normalized Haar measure on the three-torus. A competing unitary symbol $V$ has measured root mean square amplitude errors bounded by $\varepsilon_1,\varepsilon_2$ if

```math
 \int\delta_j^2\le\varepsilon_j^2,\qquad
 \delta_j=\|(V^j-U^j)P\|_F/\sqrt2,\quad j=1,2 .
```

These are precisely coherent mismatches on a single plus launch with spin maximally entangled with the reference. Each squared error is two minus twice the real overlap with the corresponding target output. This needs only the target's finite displacement support at that tick, a phase reference and the specified internal projections. In particular the second test uses more information than the real scalar recurrence test. Cover coefficients require no aliasing.

Set $`E^2=\int\|V-U\|_F^2/4`$, $\eta=2\varepsilon_1+\varepsilon_2$. The following estimates are independent of spatial range.

* **All error sizes.** $E^2\le \varepsilon_1^2/2+8(7\eta^2/48)^{3/7}$, with the trivial cap $E\le2$.
* **Sharp small-error limit.** For $\eta\to0$ with $\varepsilon_2>0$, the supremum over finite Laurent unitary competitors satisfies

$$
 \sup E^2\ \sim\ 2C\left(\frac{7\eta^2}{12C}\right)^{3/7},
 \qquad C=\frac{\Gamma(1/4)^3}{2\pi^3\Gamma(7/4)} .
$$

The same equivalent holds over analytic or measurable unitary symbols. The upper bound includes $\varepsilon_2=0$. Sharpness for the finite Laurent class with an exactly zero second error and nonzero first tolerance is left open. The exponent for amplitude is $3/7$. This controls the mean squared matrix mismatch. It gives neither a uniform pointwise bound nor a speed bound.

## 2. Seeing the hidden columns

Put $L=V-U$ and $`b=\|LQ\|_F/\sqrt2\le2`$. Since $UP=PA-QB$,

```math
 LQB=VLP+LPA-(V^2-U^2)P,\qquad
 \sqrt h\, b\le(1+\sqrt{1-h})\delta_1+\delta_2.
```

Thus $\int h b^2\le\eta^2$ by the triangle inequality in $L^2$, and $2E^2=\int(\delta_1^2+b^2)$. Write $F(t)=\Pr(h\le t)$. For any $t>0$,

```math
 \int b^2\le\frac{\eta^2}{t}+4\int(1-h/t)_+
 =\frac{\eta^2}{t}+\frac4t\int_0^t F(s)\,ds .
```

The worst errors concentrate where the first step sends the least weight into the hidden branch. The same bound holds at zero errors by taking $t$ down to zero.

## 3. Volume at a crossing of three axes

Replace each angle by its distance to the nearest multiple of $\pi$, independently uniform on $[0,\pi/2]$. Scale them by $2/\pi$ to three independent uniform coordinates on $[0,1]$. Each original sine magnitude dominates its scaled coordinate. Also $h\ge\max(pq,qr,rp)$ since $p+q-2pq\ge0$ and cyclically. Ordering the scaled coordinates with largest $l$ and second largest $m$, the condition implies $lm\le\sqrt t$. Consequently for $`0<t\le1`$,

```math
 F(t)\le 6\int_0^1\int_0^{\min(l,\sqrt t/l)} m\,dm\,dl
 =4t^{3/4}-3t .
```

In particular $F(t)\le4t^{3/4}$ for all positive $t$. Section 2 now gives $\int b^2\le\eta^2/t+(64/7)t^{3/4}$. Taking $t=(7\eta^2/48)^{4/7}$ proves the all-error estimate.

For the exact leading term, scale the original nonnegative angles to $t^{1/4}(X,Y,Z)$. Then $h/t\to H=X^2Y^2+Y^2Z^2+Z^2X^2$. The rescaled sublevel indicators are dominated by $\max(XY,YZ,ZX)\le(\pi/2)^2$, a set of finite volume by the same ordering integral extended to infinity. The boundary $H=1$ has zero volume. Dominated convergence gives

```math
 F(t)\sim C t^{3/4},\qquad C=(2/\pi)^3\mathrm{vol}\{X,Y,Z\ge0,\ H\le1\}.
```

To evaluate this integral first set $(l,m,n)=(XY,YZ,ZX)$ and then $(L,M,N)=(l^2,m^2,n^2)$. The volume element becomes $`(LMN)^{-3/4}dL\,dM\,dN/16`$ on $L+M+N\le1$. The Dirichlet integral gives the stated $C$. Also

```math
 J(t)=\int_{h\le t} h=tF(t)-\int_0^t F(s)\,ds\sim(3C/7)t^{7/4}.
```

Choosing $t=(7\eta^2/(12C))^{4/7}$ in section 2 gives the sharp asymptotic upper bound since $\varepsilon_1^2=O(\eta^2)$.

## 4. Exact first launch and a sharp threshold

If $\varepsilon_1=0$ then $`V=U\mathrm{diag}(I,D_*)`$ for a unitary $`D_*`$. The second test becomes exactly $\int hb^2$, where $`b^2=\|D_*-I\|_F^2/2`$. For $0<\varepsilon_2^2<4\int h$ choose $t$ with $4J(t)=\varepsilon_2^2$. The distribution is continuous with strictly positive mass in every subinterval of $(0,1)$ by the formula for $h$ and continuity. The choice $`D_*=-I`$ on $h\le t$ and $I$ elsewhere saturates section 2. Therefore the supremum of $E^2$ equals $2F(t)$. When the budget exceeds or equals $4\int h$ it is $2$. With zero budget it is zero.

These suprema persist for finite Laurent unitaries. Take a slightly smaller threshold for slack. Approximate the step by $`D_*=\exp(i\pi Z/(1+(h/t)^n))`$ with $n\to\infty$, then apply the finite-product approximation of section 6 in the minus spin space alone. This keeps the first test exactly zero.

## 5. Why both coefficients in the combined error are necessary

Write $T=\mathrm{diag}(I,-I)$, $`K=\mathrm{Re}\,U=(U+U^\dagger)/2`$ and $s=2\varepsilon_1/\eta$. On $`\Omega_t=\{h\le t,\ |a|\ge1/2\}`$ set

$$
 \rho_s=\sqrt{a^2+s^2|v|^2},\quad
 G_s=\frac{\mathrm{sign}(a)}{\rho_s}\big((1-s)aT+sK\big),
 \qquad V=U G_s .
$$

Use $V=U$ elsewhere. The off-diagonal blocks of $K$ are $i v\cdot\sigma$ and its adjoint, and its diagonal is $aT$. Thus $G_s$ is a Hermitian involution of trace zero, so locally $`\|V-U\|_F^2/4=2`$. Directly,

```math
 \delta_1^2=2(1-|a|/\rho_s),\qquad
 \delta_2^2=4(1-s)^2h\,a^2/\rho_s^2 .
```

For the second equality use $V^2-U^2=U[G_s,U]G_s$, $[K,U]=0$ and $[T,U]^\dagger[T,U]=4hI$.

Under the scaling of section 3 the cutoff $|a|\ge1/2$ converges to one as an indicator, $a^2\to1$ and $|v|^2/t\to H$ because $c^2=pqr$. Hence $\Pr(\Omega_t)\sim F(t)$, and

$$
 \int \delta_1^2\sim s^2 J(t),\qquad
 \int \delta_2^2\sim4(1-s)^2 J(t) .
$$

These estimates are uniform in $s$ after removing the displayed factors, with exactly zero error when the corresponding factor vanishes. Indeed $\delta_1^2/s^2=2|v|^2/(\rho_s(\rho_s+|a|))\le4h$ on the cutoff set, and the second quotient is bounded by $h$ after removing $4(1-s)^2$. The same dominating volume bound applies.

Take $t$ a fixed fraction below $(7\eta^2/(12C))^{4/7}$. All positive error tolerances have slack for sufficiently small $\eta$. Approximate as in section 6. When the first tolerance is zero use section 4. Sending the fraction to one proves the sharp equivalent. In particular, treating the first observation as exact when it has an error can materially understate uncertainty.

## 6. Approximation by genuine finite-range unitaries

Here is an explicit density argument for the competitors above. On $\Omega_t$, $R=(I-G_s)/2$ projects onto the two-dimensional negative eigenspace. Since $Q^\dagger RQ=(1+|a|/\rho_s)I/2$, the matrix $Y=RQ/\sqrt{(1+|a|/\rho_s)/2}$ is an orthonormal frame for that space. Therefore $\exp(i\pi YZY^\dagger)=G_s$. Set the exponent generator to zero off $\Omega_t$. It is bounded, Hermitian and traceless everywhere.

Approximate its real coefficients in a fixed traceless Hermitian basis in $L^2$ by trigonometric polynomials. The exponential of $i$ times a Hermitian matrix is Lipschitz in Frobenius norm by integrating the difference of the exponentials along the segment. The resulting functions are analytic unitary approximants. Their generators can be expanded in embedded two-state Pauli matrices since these span the traceless Hermitian matrices. For each real cosine mode times a Pauli matrix $S$, choose an anticommuting Pauli matrix $R'$ on the same pair. The mode is the average of

$$
 S\cos(m\cdot k)+R'\sin(m\cdot k),\qquad
 S\cos(m\cdot k)-R'\sin(m\cdot k).
$$

A phase shift gives the sine modes. Each displayed matrix squares to the fixed pair projector. Its exponential times an imaginary constant is exactly a finite Laurent unitary, using cosine and sine of the constant on the pair and the identity elsewhere. Splitting the finite sum by the product formula gives uniform approximation, since each step of size $1/n$ has error $O(1/n^2)$ uniformly on the torus and the factors are unitary. Products with $U$ are finite Laurent. Finally $L^2$ convergence of unitary matrices implies $L^2$ convergence of their squares by the two-term telescoping identity.

This also explains a difficulty with noisy **scalar** recurrence tests. In the completion calculation there are nonidentity analytic $`D_*`$ with exact first launch and zero scalar defect. For the displayed analytic family write $`D_*=(1-r)I+i d\cdot\sigma`$. There $`0\le r\le 2F_* f^2/(1+F_* f^2)<2`$ because $`4c^2G\le F_*=|u|^2 h^2`$. Thus a continuous traceless Hermitian logarithm generator exists, explicitly $\arccos(1-r)d\cdot\sigma/\sqrt{2r-r^2}$ with its continuous value at zero. Apply the same approximation on the minus sector alone. Finite Laurent walks can have exactly calibrated first launch and scalar defect tending to zero while their full matrix mismatch stays bounded away from zero. Strict finite range without a common range ceiling gives exact rigidity there and no such uniform stability. The richer coherent test is what restores quantitative control.

All statements concern the specified homogeneous unitary architecture. The calculations are written proofs with numerical checks. They do not establish instrument accuracy, propagation limits in other sectors or physical realization.
