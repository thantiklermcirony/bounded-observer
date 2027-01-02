# When does the pilot speed fix the hidden transport?

**R578 · A uniform estimate without a displacement cutoff**  
[Measured gains](Locality.md) · [Numerical tests](locality.py) · [Output](locality.txt)

Use the [two-branch completion](Locality.md) with $D(k)$ continuously differentiable. Here a gain is the change in **state vector** per unit change of a dimensionless phase setting. It can include phase evolution measurable by comparison with another branch. Identifying it with a velocity in a physical space requires a supplied translation model.

The reference walk has $`\|\partial_j U(k)f\|=\|f\|`$ on every input. The competing walk already has this property on the plus branch. Suppose no input anywhere responds faster than the plus branch when varying **one coordinate at a time**. Then the hidden matrix is constant. One measured return fixes the remaining constant. The proof gives a pointwise bound when the premise is approximate.

## 1. A sharp local inequality

Suppose $`\|\partial_j V(k)\|_{\rm op}\le c`$ for each twist and each of its three coordinates, with $c\ge1$. Use the definitions $H_j,B_j,b_j$ of the [gain identity](Locality.md). In the plus/minus decomposition, write

```math
 H_j=\begin{pmatrix}A_j&B_j\\ B_j^\dagger&A_j\end{pmatrix},\quad
 a_j=\|A_j\|_{\rm op}=\sqrt{1-b_j^2}.
```

The two diagonal blocks agree because $H_j$ is diagonal in the computational branches before the basis change. The half-sum $A_j$ and half-difference $B_j$ are traceless Hermitian two-by-two matrices, and $H_j^2=I$. Put $Q_j=-i(\partial_j D)D^\dagger$, a Hermitian matrix. Left multiplication of $\partial_j V$ by $-iU^\dagger$ and right multiplication by the adjoint of $EE^\dagger+FD F^\dagger$ give

```math
 T=H_j+FQ_j F^\dagger,\qquad \|T\|_{\rm op}\le c .
```

Thus $c^2 I-T^2$ is positive semidefinite. With $t=c^2-1$, its two diagonal blocks are $tI$ and $`tI-\{A_j,Q_j\}-Q_j^2`$, and its upper off-diagonal block is $-B_jQ_j$.

At $c=1$, a zero first diagonal block forces the off-diagonal block to vanish, as is seen by varying the relative scale and phase of inputs in the two blocks. Since $B_j^\dagger B_j=b_j^2 I$ and $b_j>0$ on a dense set, $Q_j$ vanishes everywhere by continuity. Applying this in all three coordinates proves constancy. The norm premise can equivalently use every finite one-coordinate chord bound $`\|V(k+\delta e_j)-V(k)\|\le2|\sin(\delta/2)|`$ in the exact case. The bound is necessary when $D$ is constant. Sufficiency follows from the difference identity of [Locality](Locality.md), even for continuous nondifferentiable $V$, since the plus inputs attain equality and the mixed block must vanish.

For $c>1$, the Schur complement gives

```math
 (1+b_j^2/t)Q_j^2+\{A_j,Q_j\}\le tI.
```

Take an eigenvector of $Q_j$ with largest absolute eigenvalue $q$. Then $(1+b_j^2/t)q^2-2a_j|q|\le t$. The positive root is

```math
 \boxed{\quad\|\partial_jD(k)\|_{\rm op}\le \frac{c^2-1}{c-a_j(k)}.\quad}
```

Where $a_j>0$, choosing the tangent $Q_j=-t A_j/[(c-a_j)a_j]$ gives equality, by the same Schur complement and $A_j^2=a_j^2I$. At $a_j=0$ any Hermitian involution times $t/c$ works. These are pointwise examples. They need not be the three derivatives of a common saturating field.

## 2. From one anchor to all twists

Put $Q=(\pi/2,\pi/2,0)$. We have

```math
 \sup_k\|D(k)-D(Q)\|_{\rm op}
 \le 2\pi\sqrt{t}
 +\pi t\left(\frac{2}{c-1/\sqrt2}+\frac1c\right)=:\Lambda(c).
```

For the first leg move both $x$ and $y$ toward their nearest midpoint between successive multiples of $\pi/2$, at unit speed until each reaches its own midpoint, then hold. During $0\le s\le\pi/4$ their distances from the nearest multiples of $\pi/2$ are at least $s$. Hence $|\cos 2x|,|\cos 2y|\le\cos 2s$. This implies $a_x,a_y\le\cos s$, since $a_x^2=(1+\cos 2y\cos 2z)/2$ and similarly for $a_y$. The change is at most

```math
 2\int_0^{\pi/4}\frac{t}{c-\cos s}\,ds
 \le 2\int_0^\pi \frac{t}{c-\cos s}\,ds=2\pi\sqrt t .
```

The final identity follows by $u=\tan(s/2)$. Next move $z$ to zero and $x$ to $\pi/2$, in that order, keeping $y$ at its midpoint. Each leg has length at most $\pi$ and $a_j=1/\sqrt2$. Finally move $y$ to $\pi/2$. Then $a_y=0$. Adding the costs proves the result. The bound can always be capped by two. The exact case $c=1$ follows from section 1 with $\Lambda(1)=0$.

The two-call anchor uses only the programme and a plus launch. From [Locality](Locality.md), $`\|D(Q)-I\|_{\rm op}\le\sqrt{8p(Q)}`$. Consequently

```math
 \sup_k\|V(k)-U(k)\|_{\rm op}\le
 \min(2,\Lambda(c)+\sqrt{8p(Q)}).
```

For $c=1.0001$ the drift term is less than $0.094$. Such a tight **uniform** response bound needs independent justification. Finite samples of a derivative cannot certify it for arbitrary smooth functions. The coordinate condition is also different from a gain calibration for every mixed direction of a slow cone. For example the microscopic $H_x,H_z$ of the reference need not anticommute at nonzero twist. This paper makes no all-directions claim about those microscopic operators.

## 3. A second bound for a loose speed limit

For larger $c$ the preceding estimate can be trivial. Instead suppose the uniform mean of the directly observable parity error $p(k)$ is at most $\epsilon$. Then

```math
 \sup_k\|V(k)-U(k)\|_{\rm op}
 \le \min\left(2,[480\pi^3(c+1)^3\epsilon]^{1/5}\right).
```

Indeed $`\|\partial_j D\|\le c+1`$ by the triangle inequality applied to $T-H_j$. If the maximum deviation from $I$ is $M$, then at coordinate path distance $r$ from its maximizer the operator deviation is at least $M-(c+1)r$. Up to $r=M/(c+1)\le1$ the ball has ordinary volume $4r^3/3$ because this is the sum of absolute coordinate changes, not a Euclidean distance. Divide its shell volume by the torus volume $(2\pi)^3$ and integrate $(M-(c+1)r)^2/8$. This yields $\epsilon\ge M^5/[480\pi^3(c+1)^3]$. There is no sharpness claim for the constant.

A directional response bound is genuinely different from a known range. For example $D(k)=\exp(i\eta\sin(Nx) Z/N)$ has derivative bounded by $\eta$ in the first coordinate and zero in the others. Thus $c=1+\eta$ suffices even for arbitrary positive integer $N$. Nonzero $\eta$ gives infinitely many Fourier components, since the scalar exponential has an essential singularity as a function of $e^{ix}$ at zero. The example also illustrates why a measured gain bound close to one cannot imply **exactly** finite range. Conversely requiring only eight marks bounds frequency but does not by itself constrain a general undisclosed walk to reproduce the initial complex launch. The supplied calibration is essential.
