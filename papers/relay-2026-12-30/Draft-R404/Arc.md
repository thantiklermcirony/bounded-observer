# The price of a wrong prediction

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Written theorem for review**

[Exact general test](Ledger.md) · [Checking the tester](Audit.md) · [A physical distinction](Charge.md) · [Numerical examples](arc.py) · [Output](arc.txt)

Keep half of a maximally entangled pair isolated. Let the other half go through a device $N$ times. Measure whether the original pair agrees with the proposed evolution. On separate launches choose a step uniformly. Immediately before that step replace the travelling system with half of a fresh pair. Test just that step against the same law. The hidden memory survives the replacement.

How small can the error in the short test be if the accumulated error is already known? A memory of the past can make the short test **less sensitive precisely because the uninterrupted pair has already changed**. The optimal penalty then depends on where the observer is along the path.

## 1. Result

Use the experiment of [Ledger](Ledger.md) with unit survival on both tests, proposed unitary $U$, visible dimension $d\ge2$ and $m=d^2-1$. These are independent launches with a common device. A fixed hidden-memory size is not supplied. Denote uninterrupted disagreement by $q_t=\sin^2 x_t$ with $0\le x_t\le\pi/2$, and disagreement on a fresh pair by $p_t$. Put $p=N^{-1}\sum_{t=0}^{N-1}p_t$.

**Theorem.** At prescribed final angle $X=\arcsin\sqrt{q_N}$, the smallest possible mean is exactly

```math
 p_N^*(X)=\frac1N \min_{0=x_0\le\cdots\le x_N=X}
 \sum_{j=0}^{N-1} C_m(x_j,x_{j+1}), \tag{1}
```

where for $h=y-x$
$$
 C_m(x,y)=\cos^2 x\sin^2 h+\sin^2 x
 \left[1-\left(\frac{m-1+\cos h}{m}\right)^2\right].
$$
A single finite unitary with a counter attains the minimum. Observations of each intermediate age are optional. If they show backtracking, (1) still holds as a bound from the endpoint. For a specified whole history use [the general criterion](Ledger.md).

For fixed $d$, define

```math
 L_m(X)=\int_0^X\sqrt{\cos^2 x+\frac{\sin^2 x}{m}}\,dx=E(X\mid 1-1/m).
```

Here the elliptic integral uses the parameter convention. Then

```math
 \lim_{N\to\infty}N^2 p_N^*(X)=L_m(X)^2. \tag{2}
```

This is a distance along a family of prediction problems. It says nothing by itself about the metric of physical space.

For a qubit with two turns and final disagreement certain, equal increments $\pi/4$ give $p=1/2-\sqrt2/18\approx0.421433$. Allowing unequal increments brings the minimum to about $0.421294$. If the visible charge is conserved separately, the minimum is $1/2$ even with arbitrary hidden size under the assumptions of [Charge](Charge.md). Total conservation still allows the displayed equal turns.

## 2. Lower bound for one upward step

Use the purified state and agreement projector $G$ from [Ledger](Ledger.md). Write the current state as $A a+B b$ where $A=\cos x$, $B=\sin x$, and $a,b$ are unit vectors in the agreeing and disagreeing sectors. A zero component may be omitted. Write $W$ for the actual isometry including all hidden outputs in the frame of the proposed step. Unit survival on the replacement implies isometry on the visible space times the support of the incoming hidden marginal. This follows by testing the positive loss operator against the full-support state $I/d$ times that marginal. Thus $Wa,Wb$ are orthonormal whenever used.

Let

```math
 s=\|(I-G)Wa\|,\qquad t=\|GWb\|,\qquad
 f(t)=1-\left(\frac{m-1+\sqrt{1-t^2}}{m}\right)^2 .
```

By (3)–(4) of [Ledger](Ledger.md) with $z=B^2$,
$$
 p_j\ge A^2 s^2+B^2 f(t).
$$
Here $B$ is just a scalar. The shared visible trace across all the diagonal Bell blocks gives the coefficient in $f$.

Suppose $y=x+h>x$. Then $s\ge\sin h$. Indeed split the inner product of the outgoing unit state with $Wa$ across the two output sectors. Its magnitude is at most $`\cos y\sqrt{1-s^2}+\sin y\,s`$, whereas its actual value is $\cos x$. Also
$$
 A\sqrt{1-s^2}\le\cos y+B t
$$
by the reverse triangle inequality on the agreeing output. If $t\ge\sin h$, monotonicity of $f$ already proves $p_j\ge C_m(x,y)$. Otherwise
$$
 p_j\ge A^2-(\cos y+B t)^2+B^2 f(t).
$$
For $0\le t\le\sin h$ and $\cos h\ge1/(m+1)$ this last expression is nonincreasing in $t$. In fact $f'(t)\le2t$ because $m-1+\sqrt{1-t^2}\le m^2\sqrt{1-t^2}$. Evaluate at $\sin h$ and use $\cos y+B\sin h=A\cos h$. This proves the desired bound on this range. If $B=0$ the estimate follows from the first term alone.

## 3. From the local bound to the global minimum

One turn starting at zero gives $p_0=q_1$ directly. For $N\ge2$ any upward jump with $\cos h<1/(m+1)\le1/4$ costs at least $A^2\sin^2 h>(15/16)^2$ since $x\le\pi/2-h$. This is more than a complete path of two equal jumps to $\pi/2$, whose total cost is at most $1-\sqrt2/9<0.843$ for $m\ge3$. Stop that path at any smaller target by clipping it there and insert zero increments. Section 4 realizes this path. Thus large upward jumps cannot beat (1).

For all remaining paths replace each angle by its running maximum capped at $X$. A step which still rises then starts no lower and ends no higher than the original step. Its cost can only decrease. Indeed both terms increase with the increment at fixed start, and for a fixed increment the cost decreases with the starting angle since $f(\sin h)\le\sin^2 h$. All flattened steps have zero assigned cost. This proves the lower bound even for histories that return to earlier angles. The minimum exists by compactness.

## 4. Constructing the worst case

Use the scalar and vector labels and isometry $\Omega$ in [Ledger](Ledger.md). On visible system times this $d^2$-dimensional memory, rotate the scalar copy and the $\Omega$ copy by $h$ and fix their orthogonal complement. In block form

```math
 W_h=\begin{pmatrix}
 c I&-s\Omega^\dagger\\
 s\Omega&I+(c-1)\Omega\Omega^\dagger
 \end{pmatrix},\quad c=\cos h,\quad s=\sin h .
```

This unitary adds $h$ to the angle of the canonical vector. Its visible trace divided by $d$ is diagonal with entries $c$ and $1-(1-c)/m$ on the respective sectors. Since the hidden marginal has weights $\cos^2 x,\sin^2 x$, the replacement cost is exactly $C_m(x,x+h)$.

Store the chosen $N$ increments on a cyclic counter by using one fixed unitary that applies the indicated block and advances the counter. Restore the target $U$ between frames. For equal increments even the counter is unnecessary. The conjugation $F_i\mapsto U F_i U^\dagger$ has a real orthogonal matrix $R$ in the Hermitian basis. Hence $(U\otimes R)\Omega=\Omega U$. Extend $R$ by identity on the scalar and follow each $W_h$ by this product rotation. The comparison frame uses $U^t$ and its memory counterpart after $t$ turns. The target comparison on a fresh pair is still $U$. This proves attainability. Both arbitrary control programs and a conserved-charge example must specify the physical cost of realizing these operations separately.

## 5. Two turns and the long path

For $X=\pi/2,N=2$ substitute $z=\sin x_1$. Twice the cost is
$$
 1+z^4-z^2(m-1+z)^2/m^2.
$$
For $z>0$ the derivative has the sign of $2(m+1)z^2-3z-(m-1)$. Its unique positive root is below one. For $d=2$ the optimum occurs at $z=(3+\sqrt{73})/16$. This establishes the number quoted above without numerical minimization.

For (2), write $g(x)=\cos^2 x+\sin^2 x/m$. Uniformly,
$$
 C_m(x,x+h)=g(x)h^2+O(h^4),\qquad
 C_m(x,x+h)\ge\sin^2 h/m .
$$
The inequality follows by expanding the vector term as $\sin^2 h/m+(m-1)(1-\cos h)^2/m^2$. A uniform partition gives total cost at most $X^2/N$. Consequently the largest increment on any optimal partition is $O(N^{-1/2})$ for fixed $m$. Since $g\ge1/m$, the ratio of the cost to the squared increment of $L_m$ tends uniformly to one on the nonzero optimal steps. The sum of squared increments of $L_m$ is at least $L_m(X)^2/N$ by Cauchy–Schwarz, and equally spaced values of $L_m$ give the matching upper asymptote. The zero endpoint is immediate.

There is a useful check in the other direction. If the visible dimension is allowed to grow, $L_m(X)$ approaches $\sin X$. In particular a dimension-independent square-law bound cannot be improved uniformly in both horizon and dimension. For fixed dimension two the limiting coefficient at full disagreement is about $1.59059$. A fixed qubit phase error with no exchange has limiting coefficient $\pi^2/4\approx2.46740$ in the comparison of [Charge](Charge.md).

## 6. A bound with arbitrary losses

Even when the step is a contraction,
$$
 \sqrt{q_{j+1}}\le\sqrt{q_j}+\sqrt{p_j}.
$$
The pre-existing disagreeing component has norm $\sqrt{q_j}$ and cannot grow by contraction. The agreeing component's outgoing disagreement has squared norm $Q_{00}$, which is bounded by the full replacement discrepancy $p_j$ in (3) of [Ledger](Ledger.md). Thus $q_N\le N^2p$. It is sharp as a coefficient even for $d=2$ by choosing equal arbitrarily small rotation increments. For geometric ages $(1-r)r^j$, the analogous weighted mean errors obey $\bar q\le r\bar p/(1-\sqrt r)^2$ by the same weighted shift as in [Port](Port.md). With losses these concern joint probabilities of reaching a specified boundary and disagreeing there.

## 7. Relation to earlier work

The comparison is an entanglement fidelity experiment. The use of a retained reference has a long history. [Nielsen](https://arxiv.org/abs/quant-ph/9606012) discusses the role of entanglement fidelity in error correction. [Carignan-Dugas, Wallman and Emerson, Corollary 2](https://arxiv.org/pdf/1610.05296#page=4) give an angle bound for a composition of channels from their component fidelities. An intervention replacing a subsystem while preserving its environment is closely related to a causal break in [Pollock and colleagues](https://arxiv.org/abs/1801.09811). The process after replacement here continues from the actual hidden marginal, which can depend on the full preceding history. Its measured fidelity does not generally describe a channel that can be concatenated independently on the visible system. Equation (1) optimizes this particular pair of experiments. No claim of historical priority is made.

[Arc.lean](Arc.lean) checks supporting scalar arguments. The operator proof and continuum limit remain written mathematics. All reported examples use synthetic calculations. The assumption of a calibrated comparison is substantial. The theorem selects no particular value of $U$.
