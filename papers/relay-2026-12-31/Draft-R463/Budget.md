# Exactly how long can a reversible clock hold a stop?

**Daniel John Murray · The Bounded Observer · R463 · Written theorem for review**

[Clock model](First.md) · [Construction](budget.py) · [Checks](budget.txt) · [Formal scope](Formal.md)

## An observable with a sharp optimum

Use the clock of [First](First.md), now allowing any initial density $\rho$ supported in the active space $P$. There are $d$ inactive levels. A probe records whether the unknown unitary has acted **exactly once** when inspected. The first tick is active. For a shift without wraparound the probability at inspection $j\ge2$ is

```math
 p_j=\mathrm{Tr}\big[B^{j-2} X(B^*)^{j-2}\big],\qquad
 B=QVQ\big|_Q,\quad X=QV\rho V^*Q\big|_Q .
```

Indeed after the first use there is only one possible history giving one use. This is a terminal readout. No intermediate clock measurement is needed. The probabilities are nonincreasing as $B$ is a contraction. [A three-level alternative](Probe.md) reads the same numbers by averaging phases.

Fix $p=p_2$. Choose an inspection uniformly from $2,\ldots,N+1$ without informing the clock. Multiply its one-use probability by $N$. The largest possible value is given by
$$
 \boxed{\quad S_N=\sum_{j=2}^{N+1}p_j\ \le\
 k\big[1-(1-p)^{N/k}\big],\qquad k=\min(d,N).\quad}
$$
Equality is attainable for **every** $d,N\ge1$ and $0\le p\le1$. The optimum is over all such controllers with $d$ inactive levels. One active level and a pure launch suffice. When $d=0$ only $p=0$ is possible. The theorem optimizes the average, leaving the detailed survival curve free. It does not assert uniform accuracy for every inspection or a correct law for counts above one.

For example, with $p=1/2$, four inactive levels and twelve possible inspections, the maximum average is $7/24$. No larger active memory, initial mixing, or coherent redistribution can exceed it in this model. A controller attaining it can still fall to $1/8$ at the last inspection.

## Proof of the upper bound

Since $\rho\le P$, unitarity implies $`X+BB^*\le I_Q`$. Define

```math
 Y_0=0,\qquad Y_{m+1}=X+B Y_m B^* .
```

Then $0\le Y_m\le I_Q$ by induction and $`\mathrm{Tr}\,Y_N=S_N`$. The trace alone gives the coarse bound $d$. The missing information is how unevenly the remaining space can be used.

Put $A=I-X$. Consider $p<1$, so $A$ is positive definite. We have $\det A\ge1-p$ by multiplying $1-x_i$ over the nonnegative eigenvalues of $X$ with sum $p$. The bound $`BB^*\le A`$ implies $`B^*A^{-1} B\le I`$ by a Schur complement. With $W=\sqrt{Y_m}$,

```math
 \det(I-Y_{m+1})
 =\det A\,\det(I-W B^*A^{-1}B W)
 \ \ge\ (1-p)\det(I-Y_m).
```

The equality uses $\det(I-CD)=\det(I-DC)$. The inequality uses determinant monotonicity on positive semidefinite matrices. For an invertible lower matrix factor it out and compare the remaining eigenvalues with one. At a singular lower matrix its determinant is already zero.

Consequently $\det(I-Y_N)\ge(1-p)^N$. Arithmetic and geometric means on $I-Y_N$ give
$$
 1-S_N/d\ \ge\ (1-p)^{N/d}.
$$
For $p=1$ this follows from the trace alone. When $d>N$ the sharper bound is simply $Np$, since no later probability can exceed the first.

## A controller attaining the bound

For $d\le N$ take one active level labelled 0. Put $t=(1-p)^{1/(2d)}$, $s=\sqrt{1-t^2}$ and $z_j=t e^{2\pi i j/N}$ for $`0\le j<d`$. In increasing order of $j$, apply the following two-level unitary on coordinates $0,j+1$, leaving all others fixed

```math
 \begin{pmatrix}\bar z_j&s\\-s&z_j\end{pmatrix}.
```

Their product is $V$. Then $|V_{00}|^2=t^{2d}=1-p$ and the inactive block $B$ is lower triangular with diagonal $z_j$. For $t>0$ these are distinct, so $B$ is diagonalizable and $B^N=t^N I$. At $t=0$ strict triangularity gives the same conclusion. One active level gives $`X=I-BB^*`$, so

```math
 I-Y_N=B^N(B^*)^N=(1-p)^{N/d}I .
```

For $d>N$ use only $N$ of the inactive levels and leave the rest idle. This proves attainability in all cases. The design uses knowledge of the inspection range, with the actual inspection hidden.

## What two snapshots cost

At fixed $p>0$, $p_{N+1}=p$ requires $d\ge N$. Indeed $S_N=Np$ by monotonicity. If $`d<N`$, strict convexity of $x\mapsto x^{N/d}$ above its tangent at 1 gives a contradiction. The [shift construction](First.md) realizes equality for the full capped geometric law, including its other counts. The [first overrun problem](Overrun.md) determines how small the endpoint loss alone can be one step beyond this exact horizon.

For $N=999$, require both $p_2$ and $p_{1000}$ within 0.001 of 0.5. Then $S_{999}\ge 999(0.499)$. A clock with at most 986 inactive levels could be padded to 986. Its best possible total at $p\le0.501$ is strictly below this requirement, as witnessed by the integer comparison
$$
 (1000\cdot986-999\cdot499)^{986}1000^{13}<499^{999}986^{986}.
$$
Thus at least 987 inactive levels, or **988 total**, are necessary, even at arbitrary active rank and with mixing. This is a necessary cost for the pair. The construction for the average does not certify sufficiency for the pair. The simple shift gives a sufficient cost of 1,000.

## What makes this an observer question?

A law for the waiting time can be short to write down. If a controller within the same reversible experiment must keep a previous stop effective, its available states constrain observations made much later. In this model the dimension required to keep that decision reliable can grow essentially with the whole observation horizon, even if almost all initial decisions have already been made. The dimension counts distinguishable quantum levels. A thousand levels fit in ten ideal qubits. Timing, energy and the implementation of the step remain separate costs.

See [what a static interaction can do](Static.md), [the proposed test](Probe.md) and [prior work and limits](Context.md).
