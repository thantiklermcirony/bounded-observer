# One qubit about the pair

**Daniel John Murray · The Bounded Observer · R419 · Written proof for review · 30 December 2026**

[Guide](README.md) · [The game](Game.md) · [One classical bit](Bit.md) · [Exact calculation](qubit.py) · [Output](qubit.txt)

The three possible messages need never be perfectly distinguishable. **A device that processes one qubit jointly with the path wins with probability $(4+\sqrt3)/6\approx0.955342$.** This is the optimum. If the device measures that qubit separately and keeps only a classical answer before processing the path, its optimum drops to the one-bit value, even with arbitrarily many measurement outcomes.

## 1. The upper bound

The pair $e=ij$ is uniform over the three unordered pairs. Given $e$, each endpoint is chosen with probability $1/6$ and each real sign state $(|i\rangle\pm|j\rangle)/\sqrt2$ with probability $1/3$. Endpoints win on nonreturn, signs on return. The qubit state $\rho_e$ depends only on the pair. Conditional on the labels it is supplied in product with the path. The processor is a fixed quantum channel, with no prior shared entanglement. As in [the game](Game.md), extra output dimensions count as orthogonal to the paths. Condition first on any independent shared random seed.

Write the processor as an isometry. Let $V_{ji}$ map the program to the environment component for output $j$ on path input $i$. Define the qubit effects
$$
 D_i=V_{ii}^\dagger V_{ii},\qquad B_{ij}=V_{ji}^\dagger V_{ji}\quad(i\ne j),\qquad
 L_i=I-D_i-\sum_{j\ne i}B_{ij}\succeq0 .
$$
The last effect records leakage. For each edge use any purification $q_e$ of its program and let $V$ act trivially on the purifying register, which is inaccessible to the processor. Put
$$
 a=V_{ii}q_e,\quad b=V_{jj}q_e,\quad c=V_{ji}q_e,\quad d=V_{ij}q_e .
$$
The edge score is

```math
 s_e=\tfrac13+\tfrac16(2\mathrm{Re}\,\langle a,b\rangle+\|c+d\|^2).
```

Indeed the sign return amplitudes in the environment are $(a+b\pm(c+d))/2$. Squaring and adding cancels the mixed term. The two endpoint losses cancel the diagonal squares that remain.

At each vertex $i$ define a binary decision between its incident pairs $ij,ik$. Declare the observed transfer destination when possible, guessing fairly on staying or leakage. The decision effects are $M_{ij}=B_{ij}+(D_i+L_i)/2$ and $M_{ik}=I-M_{ij}$. Let $`T_i=\|\rho_{ij}-\rho_{ik}\|_1/2`$ and put
$$
 \eta_i=1+T_i-\mathrm{Tr}(\rho_{ij} M_{ij})-\mathrm{Tr}(\rho_{ik}M_{ik}) .
$$
This is nonnegative since the sum of the two correct probabilities equals one plus the expectation of the state difference against a binary effect. Its maximum is one plus the sum of the positive eigenvalues of the difference.

Writing $s=\sum_e s_e/3$, direct substitution gives

```math
 s=\tfrac23+\tfrac19\sum_i T_i-\tfrac19\sum_i\eta_i
  -\tfrac1{18}\sum_{e=ij}\big[
   \|a-b\|^2+\|c-d\|^2+\mathrm{Tr}(\rho_e(L_i+L_j))\big]. \tag{1}
```

This separates errors in identifying the other endpoint from loss of interference. The vertex decision is a proof device. Performing a path measurement first can destroy the interference.

For the three Bloch vectors $r_e$ of the message qubits, their three pairwise distances divided by two are the $T_i$. This follows by diagonalizing a traceless two-by-two Hermitian matrix. Consequently
$$
 4\sum_i T_i^2=3\sum_e |r_e|^2-\left|\sum_e r_e\right|^2\le9 .
$$
Cauchy–Schwarz gives $\sum_i T_i\le3\sqrt3/2$. Equation (1) proves the upper bound. It also implies that for a fixed strategy within $\epsilon$ of optimal, the sum of the three square-bracket defects is at most $18\epsilon$.

## 2. The channel that attains the bound

Assign the three pairs the real program vectors
$$
 q_{12}=(1,0),\qquad q_{13}=(-1/2,\sqrt3/2),\qquad
 q_{23}=(-1/2,-\sqrt3/2).
$$
Their pairwise inner products are $-1/2$. At vertex $i$, for its two incident edges $e=ij$ and $f=ik$, define
$$
 v=2-\sqrt3,\qquad
 w_{i\to j}=\frac{q_e+v q_f}{\sqrt{1-v+v^2}} .
$$
Exchanging $e,f$ gives $w_{i\to k}$. These vectors are orthonormal since $4v=1+v^2$. Each has positive overlap $\sqrt p$ with its intended program, where $p=(2+\sqrt3)/4$. This attains the binary decision bound at that vertex.

Use one Kraus operator per unordered pair,
$$
 K_{ij}=|j\rangle\langle i|\otimes\langle w_{i\to j}|
       +|i\rangle\langle j|\otimes\langle w_{j\to i}| .
$$
The two output paths are orthogonal. Thus $`\sum_{i<j}K_{ij}^\dagger K_{ij}=I`$ by the vertex bases. On a single path the output always leaves that path. On the true sign input the correct pair's operator swaps the paths with amplitude $\sqrt p$, preserving the sign ray. Other operators send any surviving amplitude to the third path. Each sign returns with probability $p$. Therefore
$$
 \boxed{s=\tfrac13+\tfrac23 p=\frac{4+\sqrt3}{6}.}
$$

**Why the implementation matters.** Giving each transfer direction its own Kraus label makes the alternatives distinguishable to the environment. Both sign return probabilities then fall to $p/2$, giving $(6+\sqrt3)/12\approx0.644338$. Negating one transfer arm on each edge instead gives a score of $1/3$. Both controls preserve the individual routing probabilities.

**Equality constrains the processor.** For a strategy attaining the bound, the Bloch vectors must have norm one and sum to zero. They are a trine, unique up to a common qubit rotation for the given labels. The state differences have no zero eigenvalue. Thus the two optimal vertex effects are uniquely the complementary positive and negative spectral projectors. Since $(D_i+L_i)/2$ lies below both projectors it vanishes. Each transfer map has rank-one effect and hence the form $V_{ji}=|\xi_{ij}\rangle\langle w_{i\to j}|$ for a unit environment vector. Choose the bra phases as above. The equality $c=d$ identifies the two environment vectors of each edge. Isometry on inputs $i,j$ requires their contributions at the only common output, the third site $k$, to have zero cross operator. This forces $\xi_{ik}$ orthogonal to $\xi_{jk}$. Hence the three edge vectors are orthonormal. Up to program coordinates and the environment embedding, the channel has the displayed form. With shared randomness this conclusion applies almost surely conditional on its value.

## 3. Measuring the program first

Here the device measures the program independently of the path and retains only its classical result $y$, then chooses a path channel indexed by $y$. The reduction to one classical bit is an instance of the [Frenkel–Weiner communication theorem](https://arxiv.org/abs/1304.5723). A short two-dimensional argument follows.

For a finite program measurement with effects $E_y$, expand

```math
 \det\!\left(\sum_y z_y E_y\right).
```

Its coefficients are a probability distribution on unordered pairs of outcome labels, repetitions allowed. The coefficient at $z_y^2$ is $\det E_y$. For $y\ne z$ the mixed coefficient is $`\mathrm{Tr}\,E_y\mathrm{Tr}\,E_z-\mathrm{Tr}(E_yE_z)\ge0`$, by $`E_y\preceq(\mathrm{Tr}\,E_y)I`$. Their sum is $\det I=1$.

Draw such a pair of labels by shared randomness. For an outcome set $A$, write $E_A=\sum_{y\in A}E_y$. The chance the drawn pair contains at least one label in $A$ equals
$$
 1-\det(I-E_A)\ \ge\ \lambda_{\max}(E_A)\ \ge\ \mathrm{Tr}(\rho_e E_A).
$$
The first inequality follows from the two eigenvalues in $[0,1]$. For each true edge $e$, take $A$ to consist of labels whose path channel has conditional mean payoff at least $t$. The sender knows the edge and can use one classical bit to choose the better of the two labels for that edge. Integrating the displayed inequality over $0\le t\le1$ shows its expected score is at least that of the separate program measurement. Continuous outcomes follow by grouping the three conditional payoffs into arbitrarily fine bins. Conversely, orthogonal qubit messages implement a classical bit. Thus the optimum here is exactly [the classical-bit score](Bit.md), $(13+2\sqrt2)/18$.

This argument concerns measurement of the program alone before any interaction with the path. The winning channel can use the path coherently to select which of three different binary decisions to implement. A high score only tests the stated interface and trusted preparations.

## Checks

The [script](qubit.py) uses rational arithmetic with $\sqrt3$ for all completeness and score assertions. It evaluates the four tests on each pair directly and checks the pair identity separately. It retains the [earlier weighting error](Game.md) as a negative control. The noisy symmetric route scores $5/7$ with the discarded weights and $2/3$ in this game. The script also checks a three-outcome program measurement against every subset of its outcomes. Decimal displays are rounded. No laboratory trial was performed.
