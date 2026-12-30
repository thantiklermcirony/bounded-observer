# Why a universal comparison has to touch both whole copies

**Daniel John Murray · Bounded Observer R434 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [Main theorem](Gate.md) · [Local test](Local.md) · [Calculation](cost.py) · [Transcript](cost.txt)

Two registers follow identical proposed laws. Swapping the whole registers preserves their combined energy. Swapping just one pair of corresponding spins can break a coupling to a neighbour. Could a suitable sum of local interactions repair this for every proposed law?

There is an exact obstruction when the **same static interaction** must preserve the energy of **every matched pair** of laws. The obstruction applies even if a clock or extra systems assist the comparison. Section 4 gives a bound for small violations of this requirement.

## 1. The precise requirement

Take two copies of $n\ge1$ identified qubits. Write $i,i'$ for corresponding sites, $S_i$ for their swap, $W=\prod_i S_i$ for the full swap and
$$
 A(K)=K\otimes I+I\otimes K .
$$
Allow an arbitrary additional finite space $\mathcal F$ for helpers, with identity implicit. Let $B$ be a fixed matrix on registers and helpers, independent of $K$. The matrix can be a Hermitian interaction. Suppose
$$
 [B,A(K)]=0
 \tag{1}
$$
for every $K$ consisting of independently variable fields and arbitrary Hermitian pair terms on a connected graph. In fact it suffices to impose (1) separately for every singleton Pauli and for one $Z_i Z_j$ on each edge of a spanning tree.

**Theorem.** The entire set of solutions is
$$
 B=I\otimes D+W\otimes C,
 \tag{2}
$$
where $C,D$ act only on $\mathcal F$. For Hermitian $B$ they are Hermitian. If $B$ is a sum of terms each missing at least one of the $2n$ register qubits, then $C=0$. Thus such an interaction cannot couple a helper to the registers under this universal conservation requirement.

The result also applies if only the **sum** of all interaction terms conserves the matched bare Hamiltonian $A(K)+F$ for a fixed helper generator $F$. Subtract the commutation equation at $K=0$ to obtain (1). One also needs $[C,F]=[D,F]=0$. A spectator with an independently variable spectator-only drift can be included among the helpers. Requiring conservation for every such drift further restricts $C,D$ to act trivially on that spectator.

If the family contains arbitrary two-site Pauli products alone, the same conclusion holds for a connected graph with $n\ge2$. Commutation with $A(X_i Z_j)$ and $A(Y_i Z_j)$ implies commutation with their bracket $2i A(Z_i)$. The other axes follow by cyclic permutation. Each vertex has a neighbour.

## 2. A proof using two states per site pair

First impose the field equations. At site $i$ they imply invariance under simultaneous rotation $U\otimes U$ of $i,i'$ for any one-qubit unitary $U$. Indeed a one-qubit unitary is a scalar phase times $\exp(i\theta v\cdot\sigma)$ for a real unit vector $v$, by diagonalizing its two eigenvalues. The generator on the copies is a linear combination of the three field sums.

Here is an explicit averaging map $E_i$. Conjugate the two qubits by the same uniformly chosen member of $`\{I,X,Y,Z\}`$ and average. Then average over the three cyclic permutations of the axes applied simultaneously. The cycle is implemented by a rotation through $2\pi/3$ about $(1,1,1)/\sqrt3$. In the Pauli expansion the first average keeps only $I\otimes I$ and the three same-axis products. The second makes their three coefficients equal. The identity
$$
 S_i=(I+X_i X_{i'}+Y_i Y_{i'}+Z_i Z_{i'})/2
$$
shows that the resulting two-qubit span is exactly that of $I,S_i$, with arbitrary coefficients on the other systems. Each $E_i$ is a contraction in operator norm since it averages unitary conjugations.

An invariant $B$ is unchanged by every $E_i$. Write $P_{i,s}=(I+sS_i)/2$ for the symmetric and antisymmetric projections, $s=\pm1$. Their nonzero orthogonal products give the unique expansion

```math
 B=\sum_{s\in\{\pm1\}^n}\left(\prod_i P_{i,s_i}\right)\otimes B_s .
 \tag{3}
```

Each block acts as identity on the corresponding register subspace.

At one site pair use the two vectors
$$
 u_s=(|01\rangle+s|10\rangle)/\sqrt2 .
$$
Then $S_i u_s=s u_s$, $Z_i u_s=u_{-s}$ and $Z_{i'}u_s=-u_{-s}$. For $u(s)=\bigotimes_i u_{s_i}$ and $s^{ij}$ obtained by flipping signs $i,j$,
$$
 A(Z_i Z_j)u(s)=2u(s^{ij}).
$$
The matrix element of $[B,A(Z_i Z_j)]$ between these register vectors is therefore $2(B_{s^{ij}}-B_s)$ as an operator on the helpers. It must vanish.

Along a spanning tree all configurations of fixed parity $\prod_i s_i$ are connected by at most $n-1$ edge flips. Match a desired sign at a leaf by flipping its incident edge if necessary, remove the leaf and repeat. The final root sign follows from parity. Thus $B_s$ takes only two values $B_+,B_-$ according to parity. On the same blocks $W$ has eigenvalue $\prod_i s_i$. Taking $D=(B_++B_-)/2,\ C=(B_+-B_-)/2$ proves (2). Conversely the full swap interchanges the two summands of $A(K)$, proving sufficiency even for arbitrary many-body $K$.

For a disconnected graph with $c$ components and independent fields, each component parity remains available. Products of whole-component swaps span the solution space on the registers, of dimension $2^c$. In particular with fields alone every individual pair swap works.

## 3. How much of the interaction can local terms approximate?

Let $\mathcal L_k$ be the linear space of sums of operators each supported on at most $k$ of the $2n$ register qubits. Their helper support is unrestricted. For $0\le k<2n$,

```math
 \inf_{L\in\mathcal L_k}\|I\otimes D+W\otimes C-L\|_{\rm op}
 =\|C\|_{\rm op}.
 \tag{4}
```

Take the register matrix element from $|0^n\rangle|1^n\rangle$ to $|1^n\rangle|0^n\rangle$. Every term missing a qubit has zero matrix element because the two strings differ at every position. The full swap has matrix element one. The resulting compression has norm $`\|C\|_{\rm op}`$, giving the lower bound. Choosing $L=I\otimes D$ attains it.

With normalized Hilbert–Schmidt norm the squared distance is exactly

```math
 \|C\|_2^2\,4^{-n}\sum_{j>\lfloor k/2\rfloor}^n {n\choose j}3^j .
 \tag{5}
```

Indeed $W=2^{-n}\sum_P P\otimes P$ over Pauli strings including identity. A string of support $j$ contributes a term on $2j$ qubits and distinct strings are trace orthogonal. Orthogonal projection drops exactly the terms counted by (5).

**Example.** For $n=2$ and $K=Z_1 Z_2$, $|00\rangle|11\rangle$ has $A(K)$ eigenvalue $2$. Each single swap sends it to a different basis vector with eigenvalue $-2$. Thus $[S_1+S_2,A(K)]$ sends it to a vector of norm $4\sqrt2$. Cancellation fails even with equal coefficients.

The same argument behind (4) applies to a clock coupling made of terms $|j+1\rangle\langle j|\otimes S_i$ and their adjoints for $n>1$. Those are local in the registers. If the entire interaction is fixed and satisfies (1), its register action has to vanish after subtraction of its helper-only part. A sequence of local swaps can implement $W$ if the intermediate steps are free to violate this conservation condition. Equation (4) bounds a **static generator or operator**. It gives no lower bound on the time to synthesize a unitary with unconstrained intermediate generators.

## 4. If the field and edge equations are approximate

Use the operator norm throughout this section. Suppose the three commutators with field sums at each site have norms at most $\epsilon_f$, and those with the matched $ZZ$ sums on a fixed spanning tree have norms at most $\epsilon_e$. Put
$$
 a=\pi\sqrt3/2,\qquad
 b=(n-1)(\epsilon_e+8a\epsilon_f)/2 .
$$
There exist $C,D$ with

```math
 \|B-I\otimes D-W\otimes C\|_{\rm op}\le n a\epsilon_f+b .
 \tag{6}
```

For a sum of terms each missing at least one register qubit one can take

```math
 \|B-I\otimes D\|_{\rm op}\le n a\epsilon_f+2b .
 \tag{7}
```

These estimates concern commutators of the interaction itself. A small error at a single readout time does not supply these input bounds.

**Proof.** Up to phase take $|\theta|\le\pi/2$ in the one-qubit unitary representation by choosing the shorter eigenphase separation. The commutator bound for the joint rotation generator along $v$ is at most $`\sum_\alpha |v_\alpha|\epsilon_f\le\sqrt3\,\epsilon_f`$. Integrate the derivative of unitary conjugation over the angle. Each simultaneous rotation in the finite average of Section 2 changes $B$ by at most $a\epsilon_f$, counting the composed rotations as single unitaries. Hence $`\|E_i B-B\|_{\rm op}\le a\epsilon_f`$.

The maps commute and are contractions. For $B_0=(\prod_i E_i)B$ the total change is at most $na\epsilon_f$ by telescoping. For edge $ij$ first average only the other sites. These operations preserve the edge commutator bound since they act on disjoint factors. The remaining two averages change that matrix by at most $2a\epsilon_f$. Since $`\|A(Z_iZ_j)\|_{\rm op}=2`$, they increase the edge commutator norm by at most $8a\epsilon_f$.

Apply (3) to $B_0$ and take the same register matrix elements as before. Adjacent blocks differ by at most $(\epsilon_e+8a\epsilon_f)/2$. Choose one representative block for each parity. The tree argument bounds the difference from the corresponding representative by $b$ on every block. The norm of this block-diagonal error is the maximum block norm, proving (6). The maps $E_i$ are mixtures of product conjugations, so they preserve $\mathcal L_k$. In the restricted case $B_0\in\mathcal L_{2n-1}$ and its distance from the chosen $I\otimes D+W\otimes C$ is at most $b$. Equation (4) gives $`\|C\|_{\rm op}\le b`$, proving (7).

## 5. What the restriction leaves open

The [calculation](cost.py) builds the commutator equations directly for two qubits in each register. With all local fields the complex kernel dimension is four. Adding one matched $ZZ$ edge reduces it to two. With just the single fixed $ZZ$ proposal it is 96, from the three energy multiplicities $4,8,4$. This is why the order of the quantifiers in (1) matters.

The [local test](Local.md) allows the apparatus to depend on the proposed pair terms. The [main theorem](Gate.md) specifies the separate requirements of the comparison experiment. The present obstruction also leaves room for encoded subspaces, time-dependent controls and interactions that preserve only the final comparison. It concerns conservation on the full two-copy register space. It assigns no physical metric to the site labels.
