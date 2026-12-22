[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which minimal apparatus gives the return law?

[Equivalence in Lean](../../collection/Inside-Returns/MemoryLaw.lean) · [Two-time test](TwoTimes.md) · [Collision implementation](Device.md) · [Calibration limits](Challenge.md)

An observer sees the same first return from two devices. Each uses the fewest active dimensions compatible with that reading. Each has a Hermitian second return. Yet one can give a perfect revival after two steps while the other gives a very different signal.

**What separates them is how they carry stationary states.** Project a fixed state of the full step onto the space of preparations. If that component is always itself fixed, the minimal device with Hermitian first and second returns must give the Chebyshev return law. All three requirements do independent work.

## 1. Exact criterion

Let $J$ embed a $d$-dimensional input space isometrically in a finite apparatus, $d\ge1$. Its range is the clean port. Take a fixed unitary step $W$, and suppose

$$
F_n=J^\dagger W^nJ,\qquad A=F_1=A^\dagger.
$$

Here $A$ is the matrix called $B$ in [TwoTimes](TwoTimes.md). Define the **unnormalized** excess

```math
\Delta=\|(W+W^\dagger)J-2JA\|_F^2
      =2d+2\Re\mathrm{tr}\, F_2-4\mathrm{tr}\, A^2 .
```

The second equality follows by expansion. The normalized excess in the earlier test is $\Delta/d$. Its zero condition is equivalent to $F_n=T_n(A)$ for all $n\ge0$, where $T_n(\cos\theta)=\cos(n\theta)$.

**Theorem.** $\Delta=0$ if and only if all three statements hold.

1. **Minimum active memory.** There are $d\times d$ matrices $S,T$ with $W^\dagger J=JS+WJT$. Thus going one step backward needs only the space spanned by clean inputs and their first images.
2. **Two-step reciprocity.** $F_2=F_2^\dagger$. Exchanging input and output conjugates the two-step return amplitude.
3. **Stationary records survive projection.** Whenever $Wz=z$, one has $AJ^\dagger z=J^\dagger z$.

For the third condition, $Ax=x$ holds exactly when $WJx=Jx$, since $`\|WJx-Jx\|^2=2\langle x,(I-A)x\rangle`$. Thus projecting $z$ back onto the port leaves a fixed component, including the possibility of zero. This is the meaning of *reset* in [MemoryLaw.lean](../../collection/Inside-Returns/MemoryLaw.lean). It is a statement about a coherent eigenvector with eigenvalue $+1$ in a fixed phase convention. A stationary probability distribution or just one known fixed vector does not guarantee it.

### Proof

If $\Delta=0$, use $S=2A,T=-I$. Multiplication by $J^\dagger W$ gives $F_2=2A^2-I$. Taking the adjoint of $(W+W^\dagger)J=2JA$ and applying it to a fixed $z$ gives the third condition.

Conversely multiply the first condition by $J^\dagger W^\dagger$ and by $J^\dagger W$. The two Hermiticity assumptions give

$$
F_2=AS+T,\qquad I=AS+F_2T.
$$

Consequently $F_2Y=Y$ for $Y=I+T$. For each column $y$ of $Y$,

```math
\|W^2Jy-Jy\|^2=2\|y\|^2-2\Re\langle y,F_2 y\rangle=0.
```

The columns of $(I+W)JY$ are fixed. The third condition gives $A(I+A)Y=(I+A)Y$, hence $(I-A^2)Y=0$. Since $(WJ-JA)^\dagger(WJ-JA)=I-A^2$, we have $WJY=JAY$. Finally $A=S+AT$ by applying $J^\dagger$ to the first condition. Thus

$$
(W+W^\dagger)J=JS+WJY=J(S+AY)=2JA .
$$

This proves the equivalence. Multiplying by $J^\dagger W^n$ yields $F_{n+1}=2F_n A-F_{n-1}$.

## 2. What is minimized?

Let $\mathcal L$ be the span of the columns of $J,WJ$, and let $\mathcal K$ be the span of all $W^n J$ for integer $n$. Write $D=(I-A^2)^{1/2}$ and $`\mathcal D=\mathrm{ran}\,D`$. The part of $WJ$ outside the port has Gram matrix $D^2$. Therefore

$$
\dim\mathcal K\ \ge\ \dim\mathcal L
=d+\mathrm{rank}(I-A^2).
$$

Condition 1 says $W^\dagger\mathcal L\subseteq\mathcal L$ since $W^\dagger WJ=J$. In finite dimension this inclusion is equality and $W$ also preserves $\mathcal L$. Thus condition 1 is exactly attainment of the lower bound. Every Hermitian contraction admits such a realization, as shown next.

These dimensions count independent complex directions reached from the port. Hardware, local routing, preparation and readout can cost much more. For the [heat-bath model](Modes.md) with full support and positive site weights, the first discriminant is a convex mixture of orthogonal projections and the identity. Its eigenvalues lie in $[0,1]$. A fixed function must equal each conditional projection because the weighted sum of the squared projection errors vanishes. Such a function omits every sign, so is constant. For $N$ unconstrained signs the minimum active dimension is then $2^{N+1}-1$. On the [four-sign example](../../collection/Inside-Returns/driver.txt) this is 31 inside a workspace of dimension 8,192. The memory count here concerns the full configuration port, distinct from the predictive rank of [one specified sign](Krylov.md).

## 3. Every remaining choice and its cost

The next calculation explains which freedom conditions 2 and 3 remove. It uses the standard [Julia operator and Halmos dilation](https://arxiv.org/abs/1803.09329) construction. These block and rank arguments are paper proofs.

Assume condition 1. Identify the active space with the input space plus $\mathcal D$. Choose the second coordinates by the isometry $Dx\mapsto(WJ-JA)x$, well defined because both sides have the same Gram matrix. In these coordinates $Jx=(x,0)$ and every allowed completion has the form

```math
W_{\rm active}=
\begin{pmatrix} A&D\\ D&-A\end{pmatrix}
\begin{pmatrix}I&0\\0&\Omega\end{pmatrix}
=\begin{pmatrix}A&D\Omega\\D&-A\Omega\end{pmatrix},
```

with $\Omega$ unitary on $\mathcal D$ and the blocks restricted to their indicated spaces. Indeed the first factor squares to identity because $A$ commutes with $D$. It has the required first column. Its adjoint times any other completion fixes the input subspace pointwise, leaving exactly the unitary $\Omega$.

Now $F_2=A^2+D\Omega D$. Since $D$ is invertible on $\mathcal D$, condition 2 is exactly $\Omega=\Omega^\dagger$. Thus only signs remain in its eigenbasis. That eigenbasis may still mix different modes of $A$.

A vector $(x,y)$ is fixed exactly when

$$
(I-A)x=Dy,\qquad Dx-Ay=\Omega y.
$$

The first equation forces $x=x_++D^{-1}(I+A)y$ for some $Ax_+=x_+$, with the inverse only on $\mathcal D$. The second then says $\Omega y=y$. Each nonzero such $y$ gives a fixed state whose projection fails condition 3. The converse is immediate. So condition 3 excludes precisely the $+1$ eigenspace of $\Omega$. With condition 2, the unique remaining choice is $\Omega=-I$. Up to changes of coordinates fixing the input port, the active step is therefore

```math
\begin{pmatrix}A&-D\\D&A\end{pmatrix}.
```

This is a rotation on each mode with $`-1<a<1`$ and cosine $a$. It acts by the corresponding sign on the one-dimensional modes with $a=\pm1$. It leaves the dynamics on inaccessible orthogonal spaces unspecified.

In particular let $R=2JJ^\dagger-I$. On the active space $RW$ is now a Hermitian involution, as follows by reversing the sign of the lower block row. Thus $W=R(RW)$ recovers the reflection construction there. This argument does not determine how to realize that involution with local interactions or establish the [population calibration](Challenge.md) of any given detector. For a specified calibrated collision, the theorem [MemoryLaw.choose](../../collection/Inside-Returns/MemoryLaw.lean) says that among unitary rivals with the same first return the three conditions are exactly equivalent to matching all of its reflected returns.

### A finite separation under the first two conditions

Write $P_+=(I+\Omega)/2$ on $\mathcal D$. Every extra active stationary direction contributes to a positive discrepancy,

$$
F_2-(2A^2-I)=2DP_+D,\qquad
\Delta=4\mathrm{tr}(D^2P_+).
$$

The following three counts agree,

```math
\begin{aligned}
\dim\ker(I-W_{\rm active})-\dim\ker(I-A)
&=\mathrm{rank}\,P_+\\
&=\mathrm{rank}\big(F_2-(2A^2-I)\big)\\
&=\dim\ker(I-F_2)-\dim\ker(I-A^2).
\end{aligned}
```

The first equality follows from the fixed vectors above. The second uses invertibility of $D$ on $\mathcal D$. For the last, $I-F_2=2D(I-P_+)D$, extended by zero outside $\mathcal D$.

If $\dim\mathcal D>0$, let $\gamma$ be the smallest positive eigenvalue of $I-A^2$. Every failure of condition 3 under conditions 1 and 2 has

```math
\Delta\ \ge\ 4\gamma\mathrm{rank}\,P_+\ \ge\ 4\gamma.
```

The last bound is attained by taking $P_+$ of rank one on a minimum-eigenvalue direction in $\mathcal D$. If $D=0$ the clean port already evolves unitarily and the excess is zero. In general $\gamma$ can approach zero. This separation assumes **exact** minimality and reciprocity. It supplies no uniform experimental resolution guarantee when those assumptions are approximate.

## 4. Independent failures with exactly the same first reading

Use one input column $J$, equal weights on the eigenvalues shown, and $A=0$ in every case. The required minimum active dimension is two. The forecast at step two is $-1$.

| Eigenvalues of $W$ seen by the input | $F_2$ | $\Delta$ | Condition failing |
|---|---:|---:|---|
| $i,-i$ | $-1$ | $0$ | None |
| $e^{\pm i\pi/3},e^{\pm 2i\pi/3}$ | $-1/2$ | $1$ | 1 only |
| $e^{i\pi/4},-e^{i\pi/4}$ | $i$ | $2$ | 2 only |
| $1,-1$ | $1$ | $4$ | 3 only |

In the second row the four distinct eigenvalues with nonzero weights give four independent orbit vectors by a Vandermonde determinant. The third row has two distinct eigenvalues and no fixed state. In the final row a fixed eigenvector has a nonzero projection even though $A=0$. To give all examples a shared nonzero stationary record, append a one-dimensional identity step and include it in the port. The same independent failures persist with first matrix $\mathrm{diag}(0,1)$.

**A collision example.** Take the [unreflected collision](Device.md) itself as the repeated step, $W=U=U^\dagger=U^{-1}$. The reflected step $(2JJ^\dagger-I)U$ has the same $A$. Reusing $U$ alone obeys conditions 1 and 2 since $U^\dagger J=UJ$ and $F_2=I$. For any $Ax=ax$ with $|a|<1$, the fixed vector $(I+U)Jx$ projects to $(1+a)x$ and violates condition 3. Both devices can preserve the same coherent equilibrium. Checking that state alone misses the distinction.

## 5. What can the observer check?

With the complete first and second complex matrices, minimum active dimension is visible in the rank of the Gram matrix of $J,WJ,W^2J$,

```math
\mathrm{rank}\,\begin{pmatrix}
 I&A&F_2\\ A&I&A\\ F_2^\dagger&A&I
\end{pmatrix}
=d+\mathrm{rank}(I-A^2).
```

Equality says $W^2J$ adds no direction. This is exactly condition 1 by invariance of $\mathcal L$. Condition 2 can be read directly. Under both, condition 3 is equivalent to the absence of extra perfect two-step returns in the count above. These are exact matrix tests. Numerical ranks and perfect returns need uncertainty bounds in data.

If only the forecast matters, [TwoTimes](TwoTimes.md) needs less. The whole first matrix and one real trace at step two already test the conjunction, with an error bound for later returns. The structural criterion here explains what would make that lower bound automatic. It gives no reason for a physical apparatus to minimize active dimension, obey reciprocity or preserve every stationary record. Those hypotheses can each be broken without changing the first reading.


## 6. A common first action and one measurement setting

[Calculation](../../collection/Inside-Returns/selection.py) · [Results](../../collection/Inside-Returns/selection.txt) · [Joint Lean theorem](../../collection/Inside-Returns/SignalLaw.lean#L111)

The [examples above](#4-independent-failures-with-exactly-the-same-first-reading) can be strengthened. Take two input states with

```math
A=\tfrac14\begin{pmatrix}3&1\\1&3\end{pmatrix},\qquad
s=(1,1)^\top/\sqrt2,\quad d_-=(1,-1)^\top/\sqrt2 .
```

Every device fixes $Js$. For the contrast input $Jd_-$, a spectral phase $z$ with weight $w$ contributes $wz^n$ to the step-$`n`$ return. Use the following spectra on that input. Every first mean is $1/2$.

| Only condition removed | Contrast phases and weights | Second amplitude | Plus probability |
|---|---|---:|---:|
| None | $e^{\pm i\pi/3}$, each $1/2$ | $-1/2$ | $1/4$ |
| Minimum active memory | $\pm i$ each $1/8$, $(2\pm i\sqrt5)/3$ each $3/8$ | $-1/3$ | $1/3$ |
| Reciprocity | $i$ with $3/8$, $(4-3i)/5$ with $5/8$ | $(-1-3i)/5$ | $2/5$ |
| Stationary projection | $+1,-1$ with $3/4,1/4$ | $+1$ | $1$ |

In every case $WJd_-=\tfrac12 Jd_-+\tfrac{\sqrt3}{2}u$ for a unit vector $u$ orthogonal to the port. Identify these $u$ directions across the examples and extend with unused dimensions. All four can then have the same $J$ and **exactly the same $WJ$**. The code checks this alignment in five dimensions. It uses the conjugated involution $RUR$ for the last row and includes $U$ itself as a separate control. The first action, the preparations and even a known stationary vector can all be held fixed while the future changes.

**One interference setting.** Prepare $Jd_-$ with a control in the plus state. On one arm apply the step twice. Keep the other arm idle at the same calibrated phase. Read the control in the plus/minus basis. The plus probability is $(1+\Re(d_-^\dagger F_2d_-))/2$. No state measurement interrupts the two steps.

Preassign 1,200 fresh independent, identically distributed trials. Count plus results. Choose row one for 0–349, row two for 350–439, row three for 440–839 and row four for 840–1,200. Under the four simple ideal alternatives, exact binomial sums put the largest error probability below **0.902%**. With an independently justified absolute bias of at most 0.005 in each candidate's plus probability, preassign 1,800 trials instead and start the last three intervals at 525, 660 and 1,260. The worst error bound is then below **0.655%**. For an acceptance interval $[l,h)$ and true probability in $[p_-,p_+]$, add the lower tail below $l$ at $p_-$ and the upper tail from $h$ at $p_+$. Monotonicity follows by using the same uniform random numbers for both probabilities. Both sets of bounds are checked with exact rational arithmetic.

These decision rules compare four specified alternatives. A different apparatus can imitate the real part of a single overlap. This setting by itself cannot certify all three structural conditions on arbitrary equipment. Data outside the calibration, phase or independence assumptions have no stated error guarantee. No trials have been run on hardware.
