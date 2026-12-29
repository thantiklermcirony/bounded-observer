# The first distance that can be hidden

**Daniel John Murray · R366 · 29 December 2026 · Local mathematical note**

[Models and the internal intervention](Access.md) · [Numerical checks](horizon.py) · [Output](horizon.txt)

Two observers can recognize a direct link. Can they tell whether they share an unseen neighbour? In a pairwise quantum network the answer depends on how the hidden system starts. There is a precise boundary even with perfect information about every allowed experiment.

## Statement

Take a finite network of labelled qubits with a fixed Hermitian generator consisting of local terms and arbitrary pairwise couplings. An edge is a nonzero pair coupling in the Pauli expansion. Two distinct endpoint qubits are accessible. Assume the following.

- Every sequence begins with the same hidden density matrix $\rho$, independent of the endpoint preparations and probe choices. It has full rank, so every nonzero hidden subspace has positive weight. Its entries need not be known.
- Within a sequence the endpoints can be prepared, measured and reset, leaving the conditional hidden state in place. Arbitrarily short waits and ideal local operations of negligible duration are allowed. We reason about exact probabilities for all such records.

**Conclusion.** Those probabilities determine $\min(d,3)$, where $d$ is the shortest number of edges between the endpoints and infinity is permitted. The value 3 here means *at least three*. Even connected systems with the same number of qubits and the same full-rank hidden input can have identical records for $d=3$ and $d=4$. In this model class the truncation cannot be increased uniformly.

The result concerns information recoverable from endpoint records. It does not put a limit of two links on how far a signal can travel.

## 1. Detect a direct edge

Write the endpoint Pauli interaction as $\sigma_L^T J \sigma_R$. Change the left input between opposite Cartesian directions $u,-u$, hold the right input and hidden state fixed, and measure the initial derivative of a right Pauli expectation. By $i[H,O_R]$, only the direct pair term can depend on $u$ at first order. Choosing perpendicular Cartesian right state and measurement axes extracts any desired component of $J^T u$, up to sign and a factor of two in the half-difference. All components vanish precisely when the direct bond is absent.

## 2. Reconstruct the widths of hidden operators

In the absence of that bond expand

$$
H=I_{LR}\otimes H_0+\sum_\alpha \sigma_L^\alpha\otimes A_\alpha+
\sum_\beta \sigma_R^\beta\otimes B_\beta ,
$$

with unstated identity factors understood. For any chosen pair of axes put $A=A_\alpha$ and $B=B_\beta$. Pairwise coupling means each has a scalar part and a sum of single-site terms on the hidden qubits.

For the $Z$ coefficient at the left, prepare its endpoint along $+X$ or $-X$ with equal probability, the other maximally mixed, wait $t$, read $Y$ with outcomes $\pm1$ and discard both endpoints. Multiply the read sign by the preparation sign and average the unnormalized hidden outputs with these weights. This is a linear combination of recorded branches. It need not itself be a physical channel. For any input matrix $s$ this signed map is

$$
M_A(t)s=t(As+sA)+O(t^2).
$$

Indeed the initial $Y$ average vanishes. In the first derivative the $Z$ coefficient has traces $\mathrm{tr}(YZ(I+X)/2)=i$ and $\mathrm{tr}(Y(I+X)Z/2)=-i$. The $X$ term has zero trace in this expression and the $Y$ term gives equal traces on both sides, leaving a commutator with the hidden $Y$ coefficient. Taking the difference of the maps prepared with $+X$ and $-X$, divided by two, cancels this unwanted commutator while retaining the $Z$ term. Cyclic relabelling gives the other probes.

For each $T=A,B,A+B,A-B$, take the corresponding linear combination of these **differenced** maps. Compose it $n$ times, using endpoint resets and no hidden reset within each sequence. This combination is obtained from ordinary experiments by summing signed products over probe choices and readouts. Since each map has zero constant term, the coefficient at order $n$ in the trace is

```math
\lim_{t\to0} t^{-n}\mathrm{tr}\, M_T(t)^n(\rho)
= \mathrm{tr}\big[(T\,\cdot+\cdot\,T)^n(\rho)\big]
=2^n\mathrm{tr}(\rho T^n).
```

The last equality follows by cyclicity for each of the binomial terms. Hidden dynamics independent of the probed endpoint do not enter this leading coefficient.

Full rank guarantees that these moments see every distinct eigenvalue of $T$. Explicitly the spectral measure has positive weight $\mathrm{tr}(\rho P_\lambda)$ at each eigenvalue. Two measures with at most $D$ atoms and equal moments of orders 0 through $2D-1$ are equal by polynomial interpolation on their combined support. Thus a known hidden dimension bound $D$ suffices for a finite list of exact limits. With no bound, equality of all records still implies equality of the spectral supports.

## 3. A triangle test

Let $r(T)=(\lambda_{\max}(T)-\lambda_{\min}(T))/2$. Write
$A=a_0 I+\sum_j a_j\cdot\sigma_j$ and $B=b_0 I+\sum_j b_j\cdot\sigma_j$.
The single-site terms at distinct sites commute and their extreme eigenvalues can be taken together. Therefore

```math
r(A\pm B)=\sum_j\|a_j\pm b_j\|.
```

Both triangle equalities $r(A+B)=r(A)+r(B)$ and $r(A-B)=r(A)+r(B)$ hold precisely when $A$ and $B$ touch disjoint hidden sites. Every summand of each triangle deficit is nonnegative. For two nonzero vectors, equality for the plus sign requires parallel directions and equality for the minus sign requires opposite directions. The two cannot both hold.

Run this comparison on the nine Cartesian axis pairs. A shared neighbour exists exactly when at least one pair fails an equality. With Section 1 this proves the identification claim. The directions here are internal Pauli coordinates. They say nothing about how the physical sites are arranged in space.

## 4. The boundary and its assumptions

The [five-qubit example](Access.md) has distances four and three. With hidden input $\rho=(1-\epsilon)|000\rangle\langle000|+\epsilon I/8$, $0<\epsilon<1$, both terms are invariant under the hidden controlled NOT. All endpoint transcripts agree, including the probes just used. The eighth derivative of the writer contrast in Section 1 of that example is $1024(1-\epsilon)$ for the full difference. Communication persists. The 13-trial numbers in that paper apply to its original pure preparation.

**Dropping full rank can hide a shared neighbour.** Start with any three-edge communicating chain between $L$ and $R$ with no shorter route. Add one extra hidden qubit $q$ prepared in $|0\rangle$ with only the terms below involving it. Compare

$$
Z_q Z_L + Z_q Z_R \qquad \text{and} \qquad Z_q Z_L + Z_R .
$$

In the first case there is a two-edge shortcut. In the second the extra site is a leaf and the distance remains three. The occupied sector has $Z_q=1$ forever, so every endpoint intervention sees identical dynamics. This shows why a guarantee for arbitrary hidden preparations fails. Some rank-deficient preparations can still distinguish the cases.

**A shorter test when the hidden input is maximally mixed.** Let $\tau$ denote normalized trace. For scalar parameter variables $x,y$, the generating function $\tau e^{xA+yB}$ can be obtained through degree four from the same probe sequences using linear combinations. The coefficient of $x^2y^2$ in its logarithm is

```math
-\frac16\sum_j\left(\|a_j\|^2\|b_j\|^2+2(a_j\cdot b_j)^2\right).
```

To see this, the trace factorizes over hidden qubits. Up to linear terms the log is $`\sum_j\log\cosh\|xa_j+yb_j\|`$. The fourth term in $\log\cosh u$ is $-u^4/12$. Hence the coefficient is strictly negative exactly when the two probes touch a common hidden site. Four probe steps suffice for this ideal test regardless of hidden dimension. This particular formula requires normalized trace.

**Limit of the result.** These are exact identifiability claims. Tiny weights, weak bonds and unmodelled evolution during resets can make a real determination unreliable. Obtaining derivatives from noisy samples is an additional inference problem. The [finite comparison](Access.md) with an extra local setting has a different operational premise. No direct test of a universal spacetime or of consciousness follows.

**Status.** Written proof with numerical checks. The new claims await independent review and have no Lean certification.
