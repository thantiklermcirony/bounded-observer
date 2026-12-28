# How much memory does a coherent clock need?

**Daniel John Murray · Bounded Observer · R315 · Proof on paper with supporting Lean bounds**

[Guide](README.md) · [Calculation](gate.py) · [Results](gate.txt) · [Formal arithmetic](Gate.lean) · [Three-setting test](Test.md)

**Result.** On the continuous two-cell inputs of R313, programming one unit of coherent clock evolution to worst-case half-diamond error $10^{-7}$ requires exactly **146 classical labels or 146 complex quantum dimensions**. The input is stored before the clock is joined to its neighbour. One use is allowed. The proof does not assume that the programmed dynamics are themselves rotations.

## 1. The task

Two original cells have clock rates one and lengths $1-x,1+x$, $0\le x\le1/4$. Their mean inverse-cube weight $w=[(1-x)^{-3}+(1+x)^{-3}]/2$ fills $[1,R]$ with $R=4864/3375$. An encoder sees $w$ and transmits just one state $\rho_w$ on $d$ complex dimensions. Classical labels are allowed as diagonal states. Only later does the reader learn the neighbour's positive weight $q$ in the same units. The neighbour's clock reads two. Put

$$
 p=\frac q{q+w},\quad \mu=1+p,\quad U_{w,q}=\exp(-i\mu G).
$$

The supplied spin generator $G$ is a Hermitian involution with both signs. One can use the four-state generator of R310, or any two-dimensional subspace spanned by opposite eigenstates. We measure rates in a common unit and fix the duration to one in those units. The factor of two between the rotation parameter and the relative phase is important.

A deterministic quantum channel acting on the program and an arbitrary spin must approximate conjugation by $U_{w,q}$. It can depend on $q$ but has no other access to the original cells. No shared seed, correlated auxiliary system, entanglement with the sender, query feedback to the sender or postselection is allowed. Fixed circuitry, local independent randomness, scratch space and exact knowledge of the task are free. The program can be consumed. Require half the diamond norm of the difference between the implemented and ideal channels at most $\epsilon=10^{-7}$ for every $w,q$. This tests preservation of a spin entangled with a reference. The spin is not required to start in any particular state.

This is an instance of programmable quantum operations. For background see [Nielsen and Chuang on programmable gate arrays](https://arxiv.org/abs/quant-ph/9703032) and [Yang, Renner and Chiribella on approximate universal programming](https://arxiv.org/abs/2007.10363). The proof below concerns a restricted family, a prescribed duration and a delayed query. It makes no priority claim.

## 2. An encoding using 146 classical labels

Put 146 points at equal spacing $s=(\log R)/145$ in $y=\log w$. At an intermediate $y$ send one of its two adjacent labels with probabilities making the mean sent coordinate equal to $y$. Given $q$, the processor implements the exact unitary for the selected label. All coherences within each eigenspace of $G$ are recovered exactly. The multiplier on the block from positive to negative spin is the linear interpolation of $f(y)=\exp(2i\mu)$.

With $u=p(1-p)$, one has $p'=-u$ and $p''=u(1-2p)$. Thus

$$
 |f''|=2u\sqrt{(1-2p)^2+4u^2}=2u(1-2u)\le1/4 .
$$

Taylor expansion about the original coordinate with the mean first-order term zero bounds the multiplier error by half the derivative bound times the variance of the sent coordinate, at most $s^2/32$. For a multiplier difference $b$, the channel difference extracts the off-diagonal blocks, scales them by $|b|$ and applies a relative phase rotation. Extraction is $(X-GXG)/2$ and has diamond norm at most one by the triangle inequality. A balanced superposition of opposite signs attains one. Thus the half-diamond error is at most

$$
 \frac{(\log R)^2}{64\cdot145^2}<10^{-7}.
$$

No spin measurement is needed for this implementation. The cost is the input label, which can be supplied as an orthogonal quantum state.

## 3. Why any processor gives a contraction

Fix $q=\sqrt R$ and retain one positive and one negative eigenvector of $G$. Realize the processor by an isometry with an unobserved output, which one can form by stacking its Kraus operators. Let $V_+$ be its block from the positive spin input to the same positive spin output, and $V_-$ the corresponding negative block. Both maps from the program to the discarded output have norm at most one. For a program $\rho$ the selected output matrix element of the input operator $|-\rangle\langle+|$ is $\mathrm{tr}(V_+^\dagger V_-\rho)$.

The ideal value is $\exp(2i\mu)$. Multiply by $\exp(-3i)$ to center the phases and write $C=\exp(-3i)V_+^\dagger V_-$. This is a contraction. Since the input operator has trace norm one, the diamond norm requirement implies

$$
 |z_w-e^{it}|\le\eta=2\epsilon,\qquad
 z_w=\mathrm{tr}(C\rho_w),\qquad
 t=2p-1\in[-r,r],\qquad r=\frac{\sqrt R-1}{\sqrt R+1}.
$$

Every angle here occurs. The inverse rule is $w=\sqrt R(1-t)/(1+t)$. Any leakage to other spin states or the environment was already allowed.

## 4. A polygon with one extra vertex

**Lemma.** For any contraction $C$ on $d$ dimensions, all the numbers $\mathrm{tr}(C\rho)$ lie inside a polygon with at most $d$ unit-circle vertices plus the fixed point $-1$.

If $C$ has an eigenvector at $-1$, equality of norms implies $C^\dagger C v=v$ and hence $C^\dagger v=-v$. Split off this reducing eigenspace. On the remaining space, again called $C$, the operator $I+C$ is invertible. Let its dimension be $b$. The case $b=0$ is immediate.

Extend the isometry with first column blocks $C,\sqrt{I-C^\dagger C}$ to a unitary on $2b$ dimensions,

```math
 U=\begin{pmatrix}C&A\\B&E\end{pmatrix}.
```

For any $y$, set $x=-(I+C)^{-1}Ay$. The unitary takes $(x,y)$ to $(-x,Sy)$ with $S=E-B(I+C)^{-1}A$. Preservation of norm makes $S$ unitary. Multiplying the output by $I\oplus(-S^\dagger)$ leaves the first block $C$ unchanged and puts every such $(x,y)$ at eigenvalue $-1$. This accounts for at least $b$ eigenvectors. There are at most $b$ remaining eigenvalues. Embed the initial density operator by zero padding. Its expectation of the unitary is a convex combination of the eigenvalues by the spectral decomposition. The previously split subspace adds only the point $-1$. This proves the lemma.

A contraction may be highly nonnormal. Using just its own eigenvalues as polygon vertices would not be justified.

## 5. Counting the necessary vertices

Write $\alpha=\arccos(1-\eta)$ and choose $\beta=0.00000025$. Safe bounds are

```math
 0.091113<r<0.092,\quad
 \alpha<0.00063246,\quad
 2\cos(r/2)\sin(\beta/2)>\eta .
```

The bounds on $r$ follow by squaring positive numbers. For $\alpha$, first use $1-\cos x\ge x^2/2-x^4/24$ for $0\le x\le1$, where $\alpha$ lies. This gives $\alpha^2<6\epsilon$, then $\alpha^2\le4\epsilon/(1-\epsilon/2)\le4\epsilon(1+\epsilon)$. The last trigonometric inequality follows from $\cos x\ge1-x^2/2$ and $\sin x\ge x-x^3/6$ at these arguments.

**Radial tests.** If the polygon contains a point within $\eta$ of $e^{it}$, some vertex has projection at least $1-\eta$ on that radius. It lies within angular distance $\alpha$ of $t$. The extra vertex $-1$ cannot do this for our arc.

**Endpoint tests.** Put $a=-r+\beta$. For a point $z$ consider the signed distance from the line through $-1$ and $e^{ia}$,

```math
 d_a(z)=\mathrm{Im}\,[e^{-ia/2}(1+z)] .
```

On the circle at angle $\theta\in[-\pi,\pi]$ this is $2\cos(\theta/2)\sin((\theta-a)/2)$. It is nonnegative for $\theta\ge a$ and zero at $-1$. At the left target it is less than $-\eta$. Since the distance functional is 1-Lipschitz, the polygon needs a vertex with angle strictly below $-r+\beta$. Reflection needs another one strictly above $r-\beta$.

For the whole arc one can count gaps. If at most 144 vertices are within angular distance $\alpha$ of the arc, their intervals cannot cover its length since $`144\alpha<r`$. Otherwise, assuming at most 145 nonfixed vertices, all 145 must be in that neighbourhood. Consecutive gaps cannot exceed $2\alpha$ since their coverage intervals all touch the arc and must cover it. The endpoint tests give $r\le144\alpha+\beta$, contradicting the bounds. The [Lean arithmetic](Gate.lean) checks this obstruction and the sufficient log spacing.

**A finite replacement for the arc.** Even the following 146 distinct inputs suffice. Use the two endpoints and 144 interior angles

$$
 t_i=(2i-143)\cdot0.0006326,\qquad i=0,\ldots,143 .
$$

The intervals of radius $\alpha$ around the interior angles are disjoint. They all lie strictly between $-r+\beta$ and $r-\beta$, by $143\cdot0.0006326+0.00063246+\beta<0.091113$. Their radial tests require 144 different vertices. The endpoints require two more. The polygon lemma therefore forces $d\ge146$ even for this finite list at one fixed query.

## 6. How the cost changes with accuracy

At fixed nonzero arc length the radial argument alone gives $d\ge r/\arccos(1-2\epsilon)$ for small positive error. Interpolation needs at most $1+\lceil\log R/(8\sqrt\epsilon)\rceil$ labels. Thus both message dimensions grow on the order of $1/\sqrt\epsilon$. Exact programming on a continuum needs unbounded dimension. These claims concern one use. If the local weights remain present in an apparatus and the signal can keep interacting with them, that is a different supply of information. [The passive implementation](Passive.md) accounts for this alternative explicitly.

The [numerical replay](gate.py) checks finite completions of contractions, the separation of the 146 tests and a grid of interpolated channels. The construction, dilation and inference from an arbitrary channel to a contraction are paper arguments. No gate hardware is presumed.
