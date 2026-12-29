# One saved qubit cannot borrow an arbitrarily long thermal stream

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Conditional upper bound and constructions**

[Operational model](Marker.md) · [Checks](marker.py) · [Log](marker.txt)

Consider the phase recovery problem in [Marker](Marker.md). Let the useful later tape have $n\ge1$ qubits with Hamiltonian $\Delta$ times their total excitation number, $\Delta>0$. Its full marginal is exactly $\tau^{\otimes n}$ for $\tau=\mathrm{diag}(1-p,p)$, $0\le p\le1/2$. All intervening odd inputs are independent and unmarked. The unknown signal, the device memory and the tape with its record start independently of one another. The receiver can perform an arbitrary joint decoding on the entire outgoing stream and the record.

Suppose the receiver has only **one retained qubit**, with the same gap $\Delta$. Allow any initial state $\Omega$ jointly across that qubit and the entire useful tape, subject to the tape marginal and stationarity under the sum of their bare Hamiltonians. No other purification or preparation label is accessible.

Then
$$
 \boxed{\sup_\Omega F_{\rm opt}=\tfrac12+\sqrt{p(1-p)}} .
$$
This is independent of the tape length. One partner in the fixed-energy state of Marker on one useful call attains it. The other useful calls may be independent. A registry of $n$ such partners instead attains $(1+\sqrt{1-(1-2p)^{2n}})/2$. For $`0<p<1/2`$ and $n>1$ this is strictly greater. An observer who could compress these preparations into one stationary resonant qubit while preserving the whole phase decision problem would contradict the bound.

## 1. Reduction to paths

Write $q=p/(1-p)$, $w_j=p^j(1-p)^{n-j}$ and $g_j=\binom nj$. The weight-$`j`$ tape subspace has dimension $g_j$. In this subspace the diagonal blocks for the record being excited or in its ground state are positive matrices $A_j,B_j$ with $A_j+B_j=w_j I$. Diagonalize them simultaneously, with eigenvalues $a_{j,i},b_{j,i}$.

By stationarity the only off-diagonal couplings relevant to tape parity are between weight $j$ with excited record and weight $j+1$ with ground record. Let this block be $C_j$. The full parity cross norm in Marker is the sum of $`\|C_j\|_1`$ since these blocks, or their adjoints, lie in different total energies. Positivity implies $C_j=A_j^{1/2}L_j B_{j+1}^{1/2}$ for a contraction $L_j$. This follows by rescaling the positive two-by-two block on the supports of its diagonal blocks and applying the Schur complement there. Null directions have zero cross terms.

For positive $A,B$ and a contraction $L$, the following matching bound suffices,

```math
 \|\sqrt A L\sqrt B\|_1\le\sum_{i=1}^{\min(\dim A,\dim B)}\sqrt{a_i^\downarrow b_i^\downarrow}.
```

To see this, pair the product with a contraction attaining its trace norm. In the two eigenbases each summand in absolute value is bounded by $\sqrt{a_i b_j}$ times the average of the squared magnitudes of the two corresponding contraction entries. That average matrix has row sums and column sums at most one. For nonnegative decreasing sequences $x_i,y_j$ the weighted sum against such a matrix is at most $\sum_i x_i y_i$. Decompose each sequence as a positive sum of indicators of initial segments and observe that a rectangle of size $r$ by $s$ has weight at most $\min(r,s)$.

Apply this inequality between each two successive levels. Match the largest $a$ with the largest next $b$ and so on. Each vertex $(j,i)$ can have at most one predecessor and one successor. The indices of the two eigenvalue lists at a given level refer to the **same** common eigenvectors, even though the two lists generally have opposite order. Thus all selected edges decompose into paths, including singletons. Each vertex has available weight $a+b=w_j$, and each step up multiplies available weight by $q$.

## 2. The maximum along a path

On one path number vertices from zero at its lower end. Let $u$ sum the available weights at even positions, and $v$ sum the weights at odd positions. For each edge its contribution is the square root of the product of one allocation from either end. Cauchy–Schwarz, grouping by even and odd endpoint, bounds their sum by $\sqrt{uv}$. The distinct incoming and outgoing allocations at an internal vertex add to exactly its available weight.

For a path with an even number of vertices, $v=q u$. For an odd number, $v\le q u$ because the last even vertex has no successor. Since $0\le q\le1$,
$$
 \sqrt{uv}\le\frac{\sqrt q}{1+q}(u+v).
$$
Square both sides and use $(qu-v)(u-qv)\ge0$. Summing over paths uses total available weight one. This proves the bound since $\sqrt q/(1+q)=\sqrt{p(1-p)}$. Zero temperature follows directly from the pure tape marginal. For equal energies within the record instead of a resonant splitting, stationarity forces the tape parity cross block to vanish entirely.

## 3. What about a classical bit?

Allow preparation with an external phase reference, dropping stationarity, but limit the register to a **classical** binary flag. If $\rho_0,\rho_1$ are the unnormalized conditional tape states, $\rho_0+\rho_1=\tau^{\otimes n}=\Lambda$. The two parity cross blocks sum to zero. Thus their trace norms add to exactly the trace norm of the corresponding block of $\rho_0-\rho_1$. On the occupied support write $\rho_0-\rho_1=\sqrt\Lambda L\sqrt\Lambda$ with $-I\le L\le I$.

Apply the same matching bound to the even and odd eigenvalue lists of $\Lambda$. Pair the even and odd completions of each length $n-1$ prefix. Order prefixes by increasing weight. The even completions are then in nondecreasing excitation order, as are the odd ones, so this pairing realizes the ordered sum. Each pair contributes its prefix probability times $\sqrt{p(1-p)}$. The sum is again $\sqrt{p(1-p)}$.

Equality is possible by sending one useful carrier in $\sqrt{1-p}|0\rangle\pm\sqrt p|1\rangle$ with a fair recorded sign. Leave the rest independent. Under joint stationarity with a flag diagonal in its energy basis that construction is unavailable and any classical flag of this type, of any size, gives just $1/2$. The stationary quantum partner works because it supports coherence at **fixed total energy**. A larger register, a gap changed from the stipulated one, arbitrary quantum nonstationary preparations, or correlations with the intervening odd inputs can define different optimization problems.

## 4. Scope

The result is about one particular phase channel and a specified cut between what is prepared, kept and ignored. The dimension refers to the side record at the start. Joint access to an arbitrarily large outgoing tape and an ideal decoder is deliberately granted. The upper bound persists if those resources are reduced. The equality construction does require the corresponding measurement. No assertion about qubits being the only possible observers or about a fundamental unit of time follows.
