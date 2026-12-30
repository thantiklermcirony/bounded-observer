# Two directional coefficients cover every rank

**Daniel John Murray · Bounded Observer R431 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [One-reading result](Directions.md) · [Test](axes.py) · [Output](axes.txt)

The preceding result uses invertible target edges. Many important pair terms have rank one, including a single $ZZ$ interaction. A different choice of the second direction removes all rank and graph restrictions for a proposed pair Hamiltonian. The true generator can again have arbitrary higher terms and an arbitrary finite spectator.

## 1. A universal prescription

Use the same first and second derivatives between singletons as in [Directions](Directions.md), with the same preparations and clock. Fix any vertex removal order. Orient each edge from the earlier vertex $i$ to the later one $j$. Write $J=J^{ij}$ and $M=M_{ij}$ for the proposed and measured visible pair at this step. Omit zero target edges. At each vertex choose a common unit vector $x$ with $J^\top x\ne0$ on every outgoing edge. This is possible because finitely many proper linear subspaces do not cover $\mathbb R^3$. An explicit search can try normalized $(1,t,t^2)$ for $2d+1$ distinct real values of $t$ at outdegree $d$, since each nonzero edge excludes at most two.

On each such edge form

```math
 m=J^\top x,\quad a=\|m\|>0,\quad y=m/a,\quad p=Jy-a x .
```

Then $x^\top p=0$. Test

```math
 x^\top M y=a,\qquad
 (p/\|p\|)^\top M y=\|p\|\quad\text{if } p\ne0 .
```

They are individual first derivatives up to the factor $-2$ as in [Directions](Directions.md). The input directions at $i$ may differ. They share the output direction at $j$. When $p=0$ the first test suffices.

**Theorem.** With this prescription, agreement of all tests is equivalent to $H=H_0\otimes I+I\otimes L$. In particular the number of extra directional coefficients is at most twice the number of nonzero edges. For an empty graph the one-site measurements already suffice. No bound on the actual number of active sites per interaction is needed. The observed qubit algebras must be trusted.

## 2. Proof

At the current vertex, the first readings alone account for the entire squared norm of the $x$ row, just as in [Directions, Section 4](Directions.md). Thus $M^\top x=m$, with every other coefficient along that row zero. For any real vector $v$ the cofactor comparison gives
$$
 m\times (M-J)^\top v=0 .
$$
It follows by linearity that $M=J+u y^\top$ for some vector $u$ with $x^\top u=0$. The second reading, when needed, says $p^\top u=0$. Hence

```math
 \langle J,M-J\rangle_F=u^\top Jy=u^\top(p+a x)=0,\qquad
 \|M\|_F^2=\|J\|_F^2+\|u\|^2.
```

The sum of actual visible outgoing squared norms cannot exceed the trace of the local budget. That trace equals the sum of the proposed squared norms. It follows that every $u=0$, with no room left for any other interaction at this vertex. Subtract the verified interactions, and repeat as in [Directions](Directions.md). This proof never divides by a determinant.

There are two useful shortcuts. The lower bound of one extra entry per link within this measurement contract still follows by an individual sign reversal. If all the incident output ellipsoids $JJ^\top$ share a positive eigenvector at each step, the test achieves that bound since $p=0$ on all those edges. Separately, if **every** link is rank one, measure each coefficient along its left and right singular directions. Each such coefficient already accounts for the whole proposed Frobenius norm of its link. The sum of the singleton budgets then excludes all additional terms without any common $x$.

## 3. Physical meaning

The two readings are selected using the proposed coefficients. They test a specified generator. They do not identify an arbitrary unknown high-order Hamiltonian from a small data table. The input data involve exact time derivatives, potentially many preparations, and a trace state on every unused degree of freedom. A small value of $a$ can make a direct numerical use of the proof unstable. The error analysis must keep the uncertainty of the first row and its correlations with the remaining rows.
