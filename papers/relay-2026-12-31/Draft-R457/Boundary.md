# What can enter one interval?

[Statement and use](Main.md) · [Finite checks](Challenge.md) · [Earlier estimates](Context.md)

Take $A$ to be a union of $k$ disjoint intervals, containing $b$ ports in total and private dimension $m_A$. For any set $E$ of port words in $A$,

```math
 {\Pr}_{\rm device}(E)\le |E|\,m_A d^{-b}\exp(k B_N).
```

All private sites may be entangled. The port input state here and in the [main theorem](Main.md) is exactly $I/d^N$, independent of storage. Uniform probabilities in one basis alone would be insufficient.

## Discrete layers

Pull the event projector backwards. It has support inside $A$ enlarged by at most $t_N$ sites per end. Its normalized rank there stays $|E|d^{-b}$, since the full trace is invariant and the outside factor is identity. If the enlarged set has $b'$ ports, its input operator norm is at most $d^{-b'}$. Multiplying by rank cancels those port dimensions. The private dimension there is at most $m_A q^{2kt_N}$ even when enlarged intervals overlap. This proves the circuit bound.

## Continuous time

Let $`\lambda=\|\rho_A\|_\infty>0`$. On a smooth time segment the top eigenvalue is locally Lipschitz. Its upper right derivative is the largest expectation of $\dot\rho_A$ on its top eigenspace. This follows by the variational principle, taking limits of maximizing vectors as the step tends to zero. Equivalently one can use the bound at almost every time and integrate. Terms wholly inside $A$ have zero diagonal commutator on this eigenspace. Outside terms vanish under the trace.

For one crossing interaction $h$, let $a$ be the inside site, $b_0$ the outside site of dimension $l\le q$ and $v$ a unit top eigenvector on $A$. Write
$$
 R=\rho_{A b_0}/\lambda,\qquad P=|v\rangle\langle v|\otimes I_{b_0}.
$$
Then $`\mathrm{Tr}_{b_0}R\le I`$, $`\mathrm{tr}\,PR=1`$ and $R\le lI$. For the last bound pinch in the outside basis. Each diagonal block is at most $I$ and the full positive matrix is at most $l$ times its pinching, by Cauchy–Schwarz on its square root.

The crossing contribution to the logarithmic derivative is $`2\mathrm{Im}\,\mathrm{tr}(PhR)`$. Its absolute value is at most

```math
 2\|Ph(I-P)\|_2\|(I-P)RP\|_2
 \le 2\|h\|\sqrt{l^2-1}.
```

Here the norm with subscript 2 is Hilbert–Schmidt. The first squared factor is at most $`l\|h\|^2`$. The second is $\mathrm{tr}(PR^2P)-\mathrm{tr}((PRP)^2)$. This difference is at most $l-1/l$ since $R^2\le lR$ and $PRP$ has trace one and rank at most $l$. The diagonal part in $P$ contributes only a real trace.

Sum over at most $2k$ cuts and integrate from $\lambda(0)\le d^{-b}$. The event projector on $A$ has rank $|E|m_A$. This gives the lemma with $B_N=4\sqrt{q^2-1}JT_N$, hence also with the simpler bound in the main text. Variable coupling bounds may be integrated for each cut separately.

## Sharp instantaneous constant for qubit bonds

If both boundary sites are qubits, the factor per bond improves to $`3\|h\|`$. This statement is uniform over all states, including those with a degenerate top eigenspace.

Write the real functional $`2\mathrm{Im}\,\mathrm{tr}(PhR)=\mathrm{tr}(hG)`$ for the Hermitian two-qubit matrix $`G=i\mathrm{Tr}_{A\setminus a}[P,R]`$. Both one-site traces of $G$ vanish. Indeed the functional vanishes for either one-site Hamiltonian. Thus its Pauli expansion has only a real $3\times3$ interaction matrix. Two proper rotations diagonalize that matrix with signed singular values. The corresponding local basis changes exist since a spin rotation about a unit axis implements the corresponding Pauli rotation. In these bases $G$ is a combination of $XX,YY,ZZ$, hence diagonal in the Bell basis.

For $`\|h\|\le1`$ a maximizing Hamiltonian assigns a sign to each Bell eigenvector. Equal signs give zero. Two positive and two negative signs give a signed Pauli product $A_0\otimes B_0$ since the three Pauli products realize the three partitions in pairs. For such a product $`K=\mathrm{Tr}_{b_0}[(I\otimes B_0)R]`$ lies between $-I$ and $I$ by positivity and the partial trace bound, so $`2|\mathrm{Im}\,\langle v|A_0 K|v\rangle|\le2`$.

The remaining sign pattern is, up to sign, $I-2Q$ for a Bell projector $Q$ on the pair, extended by identity. Compress $Q$ to $P$. Its $2\times2$ compression $C$ has trace $1/2$ by the Bell marginal. Therefore

```math
 \|P Q(I-P)\|_2^2=\mathrm{tr}(C-C^2)\le 1/2-1/8=3/8.
```

With the previous estimate on $R$ the answer is bounded by $4\sqrt{(3/8)(3/2)}=3$. This proves the claim and allows $B_N=6JT_N$.

## A state attaining the slope

Let the inside consist of two sites $c,a$, each of dimension $q$, and the outside one site $b_0$ of the same dimension. Put $v=q^{-1/2}\sum_j|j,j\rangle_{ca}$, $P=|v\rangle\langle v|\otimes I$, $`S=\mathrm{SWAP}_{a b_0}`$ and
$$
 W=(1-i)I/q+iS,\quad R=q WPW^\dagger,\quad \rho=R/q^2.
$$
The identities $PSP=P/q$, $`\mathrm{Tr}_{b_0}P=q|v\rangle\langle v|`$, $`\mathrm{Tr}_{b_0} SP=|v\rangle\langle v|`$ and $`\mathrm{Tr}_{b_0} SPS=I_{ca}/q`$ follow by expanding $v$. Thus $`\mathrm{Tr}_{b_0}R=I_{ca}`$ and $\mathrm{tr}(PSR)=1/q+i(q-1/q)$. The operator $W$ is isometric on the range of $P$ only, which suffices for this state definition.

Under $h=JS$ the right derivative of $\log\lambda$ is at least $2J(q-1/q)$ by testing $v$. For qubits this attains $3J$. For larger $q$ there is a gap to our general upper bound. This example concerns one instant with arbitrary correlations. It does not claim to saturate the entire run or to be the product launch of the main theorem. See [the calculation](boundary.py) and [its transcript](boundary.txt).
