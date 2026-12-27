# A shared reference before the question is known

[Overview](README.md) · [Experiment](index.html) · [Certificate from counts](Test.md) · [Code](gaps.py)

**Question.** Two laboratories can exchange classical messages. Each controls a conserved quantity locally. They must agree on the relative sign in a signal, but learn the size of the required transfer only after preparing their shared reference. How much visibility can they guarantee?

The ratio of the largest tested gap to the number of reference levels determines the sharp guarantee. A reference with 8 levels facing gaps 1 through 7 does just as well as 800 levels facing gaps 1 through 700. Testing all the way through 799 changes the answer. This is an exact statement about the specified experiment. It does not require a background spatial distance between laboratories.

## 1 · Operational assumptions and reduction

Fix total reference charge $L=n-1$, with $n\ge2$. Its local split is $|i,L-i\rangle$, $`0\le i<n`$. The reference may be consumed. In each run draw a gap $g$ from $1,\ldots,k$ with $`k<n`$, announce it, and supply one of the equiprobable states

$$
 (|0,g\rangle\pm |g,0\rangle)/\sqrt2.
$$

The reference is independently prepared before that draw. Local operations preserve each laboratory's total charge, including all helpers. Allow calibrated arbitrary transformations within a fixed local total, classical communication and a mandatory binary answer. No quantum transmission, auxiliary local charge coherence, hidden shared copy of the reference, or information about the source's choice of sign is allowed. This is a sign-reading task, without a requirement to return the signal. Randomizing an uncontrolled relative phase between signal and reference can destroy the signal being tested.

Write $V_g=2P_{\rm correct}-1$ for the optimal visibility. With one reference state per split and density matrix $\rho$,

$$
 V_g=\sum_{i=0}^{n-1-g}|\rho_{i,i+g}|.
$$

Indeed local total charges can be read first since every allowed effect is block diagonal in them. At left total $i+g$ the two alternatives have reference indices $i+g,i$. The difference of the two subnormalized sign states has zero diagonal and off-diagonal element $\rho_{i+g,i}$ and its conjugate. Half its trace norm is the displayed summand. The bound is attainable with local operations. Correct the known phase in that block, read both local doublets in the sum and difference basis and multiply the signs. At a singleton guess fairly. No joint operation on the distant doublets is needed.

With arbitrary degeneracies the off-diagonal block has trace norm at most $\sqrt{p_i p_{i+g}}$, where $p_i$ is the population of split $i$. To see this, factor the joint density as $TT^\dagger$ and use the Hilbert–Schmidt product bound on $T_iT_{i+g}^\dagger$. A pure reference on one chosen vector per local charge with amplitudes $x_i=\sqrt{p_i}$ simultaneously attains these upper bounds for every announced gap. The question is answered on a fresh copy for each trial.

Thus, with $c_0(x)=1$ and entries outside the range set to zero, define

$$
 c_g(x)=\sum_i x_i x_{i+g},\qquad
 V(n,k)=\max_{x\ge0,\ \sum x_i^2=1}\ \min_{1\le g\le k}c_g(x).
$$

This use of amplitudes and inner products assumes the quantum model. No inference from charge bookkeeping alone to the Born rule is involved.

## 2 · A scale identity

For each positive integer $d$,

$$
 V(dn,dk)=V(n,k).
$$

Replace each amplitude by $d$ copies divided by $\sqrt d$. At gap $dg+r$, $`0\le r<d`$, the resulting overlap is $(1-r/d)c_g+(r/d)c_{g+1}$, by counting where the block boundary falls. This proves one inequality. Conversely group any longer vector into successive blocks of $d$ entries. Take their norms as the shorter vector. Its gap-$`g`$ overlap dominates the original gap-$`dg`$ overlap by Cauchy–Schwarz. This proves the reverse inequality.

Consequently the answer is a nonincreasing function of the rational number $k/n$. Compare two fractions at a common denominator. The same value holds on a continuous interval for any rational end of the tested range. For nonnegative unit $L^2[0,1]$ functions extended by zero, take the infimum of translation overlaps at all shifts from zero to $k/n$. Step functions $`\sqrt n\,x_j`$ attain the discrete lower bound by interpolation. Cell norms on the $n$ equal intervals give the upper bound at the grid shifts. The continuum is an optional representation of this optimization.

For numerical work let $J_g$ have entries $1/2$ at distance $g$, zero elsewhere. Then

$$
 V(n,k)=\min_{w\ge0,\ \sum w_g=1}\lambda_{\max}\Big(\sum_{g=1}^k w_g J_g\Big).
$$

Replace $xx^T$ by any positive matrix of trace one. The square roots of its diagonal form a unit vector with all overlaps at least as large, so this changes no optimum. The bilinear minimax theorem on two compact convex sets then gives the spectral formula. [Independent calculations](gaps.txt) use pairwise geometric-mean constraints on probabilities and check the eigenvalue bound on the other side.

For a single known $g$, the distance graph separates into paths. The longest has $\lfloor(n-1)/g\rfloor+1$ nodes. A path of $h$ nodes has top eigenvalue $\cos(\pi/(h+1))$, by substituting the positive sine vector. In particular $V(mk,k)=\cos(\pi/(m+1))$ by the scale identity applied to $V(m,1)$. This special case approaches perfect performance for growing $m$.

## 3 · Testing the entire available range

Let $L=n-1$, $m=\lfloor L/2\rfloor$, and

$$
 b_i=4^{-i}\binom{2i}{i},\qquad A_i=b_{\min(i,L-i)},\qquad
 S_n=\sum_{i=0}^L A_i^2.
$$

**All gaps.** The best worst-case visibility is $1/S_n$, attained by $A/\sqrt{S_n}$. The nonnegative profile is unique. Just the gaps from $\lceil L/2\rceil$ through $L$ force the same value.

**Credit.** This extremum is precisely the reciprocal of the nonnegative adversary value for symmetrized ordered search calculated by Childs and Lee. They already give this symmetric vector, the autocorrelation constraints and an optimal Toeplitz certificate. Rescale the trace-minimizing positive matrix with every required superdiagonal sum at least one to trace one to see the reciprocal. We use their mathematics to specify the two-laboratory game and its calibration, and give a direct proof for this notation. Their value bounds query complexity. It does not specify the number of queries used by an optimal search algorithm. [Childs and Lee, Theorem 1, §§5.2–5.3 and Corollary 5](https://arxiv.org/pdf/0708.3396#page=7)

First $\sum_{i=0}^r b_i b_{r-i}=1$ since the generating series squares to $(1-z)^{-1}$. [Lean](Record.lean) proves the identity by recurrence. For gap $L-r$, the unnormalized overlap is $\sum_{i=0}^r A_i A_{r-i}$. Each term dominates the corresponding binomial term because $b_i$ decreases. Equality holds for $r\le m$. Larger $r$ gives strict inequality already at one end.

For the upper bound use $d_i=b_i$ for $0\le i\le m$, halving just $d_m$ when $L=2m$. Solve backwards

$$
 \sum_{r=i}^{m}\lambda_r b_{r-i}=d_i .
$$

All weights are positive. The tail at row $i$ is at most the full row $i+1$ by monotonicity, hence smaller than $d_i$. Put $M_{ij}=\lambda_{L-|i-j|}$ for $L-|i-j|\le m$ and zero otherwise. Then $MA=A$ by the defining rows and reflection. The halved row is the only one receiving contributions from both ends. Evaluating $A^TMA$ gives $2\sum_r\lambda_r=S_n$.

For every real unit vector $x$ the exact loss is

```math
 1-x^T M x=\sum_{i<j}M_{ij}A_iA_j\left(x_i/A_i-x_j/A_j\right)^2.
```

The left quadratic form equals $2\sum_r\lambda_r c_{L-r}(x)$ before subtraction from one. The weighted average of the active overlaps is therefore at most $1/S_n$. Equality forces a single common ratio on the connected graph, since each index is joined to at least one endpoint and the endpoints are joined. This proves the assertions. [A mixed-state extension](Test.md) gives an error bound on that equality statement.

## 4 · What grows more difficult

At 64 levels the optimal worst hit rate is 61.5368%. A uniform reference gives 50.78125%. At 10,001 levels those figures fall to 56.6183% and 50.0050%. If a *fixed* range of gaps matters, a uniform reference alone gives visibility $1-k/n\to1$. If all possible gaps matter, even the optimum tends to zero visibility. Childs and Lee obtain $S_n=(2/\pi)(\log n+\gamma+\log 8)+O(1/n)$ with the natural logarithm. [Asymptotic calculation](https://arxiv.org/pdf/0708.3396#page=10)

There is an intermediate law. Put $q=\lfloor n/(n-k)\rfloor$ and use $S_1=1$. Monotonicity and the scale identity give

$$
 1/S_{q+1}\ \le V(n,k)\ \le 1/S_q.
$$

The upper endpoint for $q=1$ is the trivial unit bound. These inequalities follow by bracketing $k/n$ between $1-1/q$ and $1-1/(q+1)$. In particular if the unused fraction of the ladder tends to zero, $V(n,k)\sim\pi/(2\log(n/(n-k)))$. This states precisely when refining the apparatus leaves its guarantee unchanged and when enlarging the demand defeats it.

The laboratories, charge quantization, allowed interactions and preparation are premises. Nothing in this calculation singles out a space dimension or a gravitational dynamics. For the relation to earlier work on shared references and conservation see [context and controls](Devices.md).
