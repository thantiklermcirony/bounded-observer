[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Repair/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How many different speeds can a repaired record tolerate?

**R117 · Harmonic test · Daniel John Murray · 24 December 2026**

[Physical model](../Model.md) · [Energy-conserving recovery](../Clock/README.md) · [Two-moment proof in Lean](../../../../papers/records-2026-12-25/Inside-R117/Repair/Repair.lean) · [Report](../../../../papers/records-2026-12-25/Inside-R117/Repair/Repair-log.txt) · [Rational checks](../../../../papers/records-2026-12-25/Inside-R117/Repair/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R117/Repair/check.txt)

A record can be carried by different modes. If one is lost, the observer might use the others to repair it. Does the shared speed still follow? There is a sharp threshold in an ideal finite model. **When the code uses more than half of the available Hilbert-space dimension and reaches every speed, exact repair at a delay and twice that delay forces one speed. At half the dimension two different speeds can survive every delay.** Here dimension counts orthogonal quantum states, not bits or qubits.

## 1. The experiment

Work within one traveling sector of the [frozen band](../Model.md) with $D$ modes, Hamiltonian $H$ in speed units, positive speeds $v$ and a known upper bound $V$. Choose $0<\kappa\le\pi/(2V)$. Encode a $k$-dimensional unknown quantum state once by an isometry $W:\mathbb C^k\to\mathbb C^D$ with $2\le k\le D$. No other copy or side memory is kept. Each distinct speed eigenspace must be used, meaning $\Pi_v W\ne0$ for its spectral projector. Otherwise restrict the statement to occupied speeds. Resolve the two interference ports at a delay chosen **after encoding** from $\kappa,2\kappa,\ldots,m\kappa$. Return the recorded port and the system to the reader, who knows the delay. Require exact recovery of every encoded input. A new reader operation is allowed for each setting. These are independent alternative experiments, not a sequence of interventions on the same copy.

Put $E=\cos^2(\kappa H)$ with spectrum in $[0,1]$. Distinct speeds give distinct eigenvalues $x$ of $E$ in this calibration. The first port at setting $j$ has effect
$$
 F_j=\cos^2(j\kappa H)=[I+T_j(2E-I)]/2
$$
where $T_j$ is the Chebyshev polynomial. A known common free evolution can be undone. Each resolved port has one Kraus operator. There is no unseen environment beyond the lost coherence between ports.

Perfect recovery at setting $j$ is equivalent to $W^\dagger F_j W$ being scalar. Indeed every orthogonal pair must remain distinguishable within each port, so its compressed off-diagonal element vanishes in every basis. Conversely the two branch maps on the input are scaled isometries. Undo them conditional on the recorded port, ignoring a zero-probability branch. This recovers entanglement with any reference. This is an application of quantum error correction and operator compression. [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034) and [Choi, Kribs and Życzkowski](https://arxiv.org/abs/quant-ph/0511101).

Since the polynomials have increasing degrees with nonzero leading coefficients, the whole test is equivalent to
$$
 W^\dagger E^jW=\mu_j I_k,\qquad 0\le j\le m,\qquad \mu_0=1.
$$

## 2. Sharp cutoff for consecutive harmonics

Write $D=rk+w$, $`0\le w<k`$. Define

```math
 m_*=\begin{cases}2r-1& w=0,\\ 2r& w>0.\end{cases}
```

If exact repair succeeds through $`m_*`$, there are at most $r$ occupied speeds. Every occupied eigenspace has dimension at least $k$. The same encoder is correctable at **every delay**. With one fewer consecutive test all these conclusions can fail. This sharp count concerns the stated schedule. It does not exclude improvements with an independently known spectrum, side systems or other controls.

**Proof for $w>0$.** Let $s$ be the number of occupied speeds. Form the block matrix with columns $W,EW,\ldots,E^rW$. Its Gram matrix is $G\otimes I_k$, $G_{ij}=\mu_{i+j}$. Taking normalized traces gives $\mu_j=\sum_x p_x x^j$, $`p_x=\|\Pi_x W\|_F^2/k>0`$ on the occupied nodes. Thus $G$ is a weighted Vandermonde Gram matrix of rank $\min(s,r+1)$. The column space fits in $D$ dimensions. Hence $k\min(s,r+1)\le D<(r+1)k$, so $s\le r$.

**Proof for $w=0$.** If $`s<r`$ the count is done. Otherwise truncate the same construction at $E^{r-1}W$. Now $G$ is positive definite and the columns span the entire space. Orthonormalize by multiplying on the right by $G^{-1/2}\otimes I_k$. In this basis $E$ becomes

```math
 (G^{-1/2}[\mu_{i+j+1}]_{i,j=0}^{r-1}G^{-1/2})\otimes I_k.
```

This uses moments only through $2r-1$ and gives at most $r$ eigenvalues.

**Both cases.** Interpolating on $s$ nodes expresses each spectral projector on the occupied subspace by a polynomial of degree at most $s-1$. Therefore $W^\dagger\Pi_x W=p_x I_k$, forcing multiplicity at least $k$. Every function of $E$ has scalar compression. This proves the all-delay assertion and allows repeated exact repair given fresh apparatus and reset resources.

## 3. Why one fewer test fails

Choose $`N=m_*+1`$ distinct ordered nodes $x_i\in(0,1)$, with coefficients
$$
 a_i=1/\prod_{j\ne i}(x_i-x_j).
$$
By comparing leading coefficients in Lagrange interpolation, $\sum_i a_i x_i^j=0$ for $`0\le j<N-1`$ and is 1 at $j=N-1$. Signs alternate. Normalize the positive and negative parts separately to two probability distributions. Their moments agree through $`m_*-1`$ and first differ at $`m_*`$.

- If $w=0$ there are $r$ nodes in each part. Use one distribution for one logical basis vector and the other for the remaining $k-1$.
- If $w>0$ one part has $r+1$ nodes and the other $r$. Use the larger part for $w$ logical basis vectors and the smaller for $k-w$.

Embed each logical column on **its own physical basis states**, one per assigned node with amplitude the square root of the assigned probability. This uses exactly $D$ states and all of them appear. Equal node values in different columns correspond to degeneracy. Off-diagonal compressions vanish by disjoint supports. The first $`m_*-1`$ tests are perfect, and the last fails. There are $N>r$ speeds, all realizable with $v_i=\arccos\sqrt{x_i}/\kappa$ when $\kappa=\pi/(2V)$. If the chosen $\kappa$ is smaller, take the nodes strictly inside the shortened image interval.

The bound $r$ itself is attainable. Take $r$ eigenspaces of multiplicity at least $k$, distributing $w$ spare dimensions among them. In each choose an isometry $U_x$ from the input. For positive weights summing to one the encoder $W=\sum_x\sqrt{p_x}U_x$ works for all delays. The two-speed example at $D=2k$ stores the entire unknown state in either copy of a $k$-dimensional carrier while the relative weights of the carriers can change. No single-speed selection follows at this redundancy.

## 4. A quantitative test above half dimension

Suppose $2k>D$. At both delays $\kappa,2\kappa$ require that for **every** orthogonal input pair there is a decoder with equal-prior error at most $\epsilon\le1/2$. Write $\delta=\sqrt{\epsilon(1-\epsilon)}$. For either first-port effect $F$ and an orthonormal pair $a,b$,
$$
 |a^\dagger W^\dagger F W b|\le\delta.
$$
To see this, put $h=a^\dagger W^\dagger F W b$. The two unnormalized pure outputs in the first port have overlap $h$ and in the other port $-h$. If their average weights are $q,1-q$, the trace distance is $\sqrt{q^2-|h|^2}+\sqrt{(1-q)^2-|h|^2}\le\sqrt{1-4|h|^2}$ by concavity. A successful decoder requires distance at least $1-2\epsilon$. Applying this to the plus and minus superpositions of the extreme eigenvectors gives spectral diameter at most $2\delta$ for either compression.

Set $A=W^\dagger E W$, $C=W^\dagger(2E-I)^2W$, $B=(I-WW^\dagger)EW$. Then
$$
 B^\dagger B=A-A^2+(C-I)/4 .
$$
It has a zero eigenvalue because the complement has dimension below $k$. The function $a-a^2$ is 1-Lipschitz on $[0,1]$. The diameter bound therefore gives $`\|B\|^2\le(5/2)\delta`$. For $\alpha$ the midpoint of the spectrum of $A$ we have $`\|(E-\alpha I)W\|^2\le\delta^2+(5/2)\delta`$. Assume a calibrated lower bound $`\|\Pi_xW\|_{\rm op}^2\ge\gamma>0`$ for each speed. Projecting gives
$$
 \boxed{|x-\alpha|\le\sqrt{(\delta^2+(5/2)\delta)/\gamma}.}
$$
This controls the port effect. Convert to speed with the monotone inverse on the chosen band. Near the endpoints the inverse is poorly conditioned.

**The fourth-root exponent for effect error is real.** For $D=3,k=2$, take three effect values $b-a,b,b+a$ with $b=1/4$ and $`0<a<1/4`$. Encode one basis vector on the middle state, the other equally on the outside two. The first compression is scalar. At the second delay the diagonal entries become $g=(2b-1)^2$ and $g+4a^2$. Undo the polar isometry in each port. The resulting logical dephasing retains the off-diagonal factor
$$
 z=\sqrt{g(g+4a^2)}+\sqrt{(1-g)(1-g-4a^2)}.
$$
The channel is a phase flip with probability $(1-z)/2=a^4/[g(1-g)]+O(a^6)$. This decoder works to that error for any pair and the two equal superpositions attain it even with optimal port access. The latter follows by taking the trace distance of their two flagged outputs, which is $z$. The effect spread is $2a$ and coverage stays at least one half.

## 5. Interpretation

This is a route from **correctable** quantum information to the [six-direction test](../Model.md) if more than half of the modes in each traveling group are needed as logical dimension, every speed participates, the delay is chosen after encoding, and the chosen controls exist. These requirements are stronger than a finite observer. A sparse memory can defeat the implication exactly. A physical selection argument has to explain both the resource limit and why the observer must use the whole band. No such universal rule has been proved here.

## 6. Verification

The [Lean source](../../../../papers/records-2026-12-25/Inside-R117/Repair/Repair.lean) proves the core high-dimension implication from the first two compressed moments. Use $L=W^\dagger$. If $W^\dagger E W=aI$ and $W^\dagger E^2W=bI$, then $F=EW-aW$ has range in the kernel of $L$. When $2k>D$ some nonzero vector must lie in the kernel of $F$. Yet $`\|F x\|^2=(b-a^2)\|x\|^2`$ for every input. Thus $F=0$. All occupied spectral values are $a$. The Lean file works over the reals. For complex spaces take the real parts of the inner products and restrict scalars, doubling both dimensions and preserving the ratio. The reduction to compressed moments, the spectral readout, the general harmonic count and the finite error estimate are written arguments.

Replay with Python 3.12 and Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e available on LEAN_PATH.

~~~text
python -B check.py
lean -j4 -DwarningAsError=true Repair.lean
~~~

The [calculation](../../../../papers/records-2026-12-25/Inside-R117/Repair/check.txt) checks 276 rational counterexamples, 16 codes at exactly half dimension and the fourth-order small-error limit. No laboratory test, full formalization or priority claim is made.
