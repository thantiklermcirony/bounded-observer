[R362 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R362/Rank.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Can the readers tell how many ways their devices interact?

**R362 · Written proof in finite quantum mechanics · No laboratory data**

[Simultaneous questions](../Draft-R361/Many.md) · [Preparation with memory](../Draft-R361/Cost.md) · [Calculation](../../../papers/relay-2026-12-29/Draft-R362/rank.py) · [Results](../../../papers/relay-2026-12-29/Draft-R362/rank.txt)

Two observers know which registers belong to whom. They can visit every joint configuration. They can compare entire histories, including their phases. Can they tell whether their interaction is a single product of two operators?

**The answer depends on which local changes they can make.** Two fixed devices of local dimension 16 give identical answers to every experiment in one menu. Their interaction ranks are **1 and 240**. One new local preparation separates them with a probability gap above 0.90. There is also an exact criterion for when a richer menu determines this rank for every Hamiltonian.

## 1. What is fixed

Use a specified finite product basis $|i,j\rangle$ of laboratories $L,R$ and a time-independent Hermitian Hamiltonian $H$, with $\hbar=1$. To avoid counting arbitrary local terms in the interaction, let $\Pi_d(X)=X-\mathrm{tr}(X)I/d$ and define

$$
J=(\Pi_{d_L}\otimes\Pi_{d_R})H.
$$

This convention gives zero partial traces. The operator Schmidt rank of $J$ is the least number of products $A_\alpha\otimes B_\alpha$ summing to it. It equals the ordinary matrix rank after rearranging entries as $M_{(i,k),(j,l)}=J_{ij,kl}$, since each product rearranges to an outer product and every outer product can be put back. Local Hamiltonian shifts cannot lower the number below this rank, as projecting out the local terms preserves or reduces the number of products. The norm of the centered part need not minimize the norm over such shifts.

At launch allow any joint basis state. During a run allow diagonal local interventions including phase masks, basis measurements with diagonal Kraus operators, any real waiting times $t\ge0$ and adaptation to earlier outcomes. This excludes resetting a single subsystem while keeping the other coherent. Even grant the complex traces of all words in the labelled projectors, interventions, propagators and their adjoints. This last comparison is stronger than ordinary counting. It is useful for specifying precisely how much information can fail to determine the rank.

Any diagonal joint phase $D$ commutes with all those controls. The propagators for $H$ and $DHD^\dagger$ are related by conjugation. Every controlled word therefore changes by that same conjugation. All trace comparisons agree. On any fixed basis launch each branch of the experiment differs only by a final diagonal phase and the initial scalar phase, so all record probabilities agree, including for adaptive experiments. The argument also allows local meters coupled by controls diagonal in the system basis, by extending $D$ by identity on the meters. Access to calibrated phases **between** basis states by a new mixing operation changes this premise.

## 2. An unbounded rank discrepancy on an entirely reachable space

Take $d_L=d_R=d=4^k$ with $k\ge2$. Write $E$ for the all-ones matrix. Let

```math
S=\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}^{\otimes k},
\qquad W=S-2I,\qquad D|i,j\rangle=W_{ij}|i,j\rangle .
```

Thus $S^2=dI$, the diagonal of $S$ is one, and $W$ is a matrix of signs. Set

$$
J=(E-I)\otimes(S-I),\qquad H=\Lambda+J,\qquad H'=\Lambda+DJD,
$$

where $\Lambda$ is any common known sum of diagonal local Hamiltonians. Both interactions connect exactly the pairs of sites that differ in **both** indices. Both partial traces vanish. The spectra of the two Hamiltonians agree, as do the two integrated crossing norms over any given duration.

The first interaction has rank one. After rearrangement the second has zero rows for $i=k$ and zero columns for $j=l$. On the remaining pairs its matrix is the corresponding principal submatrix of $W\otimes W$ multiplied by the column signs $S_{jl}$. This submatrix is invertible. In fact $W^{-1}=(S+2I)/(d-4)$, so the complementary principal block of the inverse, on pairs $(i,i)$, has entries $`(W^{-1}_{ij})^2`$. That block is

$$
\frac{8I+E}{(d-4)^2},
$$

which is positive definite. To see why this suffices, a kernel vector of the original principal block, extended by zeros, would be sent into the complementary space. Its inverse image has zero component there, contradicting invertibility of the complementary inverse block unless the vector vanished. Thus the second rank is $d^2-d$, maximal with these zero rows and columns.

**The difference survives approximation.** The least singular value of $W\otimes W$ is at least $(\sqrt d-2)^2$. Inside the off-diagonal input space of dimension $d^2-d$, requiring the output to vanish on the $d$ diagonal pairs removes at most $d$ further dimensions. Consequently the restricted rearrangement has at least $d^2-2d$ singular values of size at least $(\sqrt d-2)^2$. For any operator $K$ of Schmidt rank $r\le d^2-2d$,

```math
\|DJD-K\|_F \ \ge\ \sqrt{d^2-2d-r}\,(\sqrt d-2)^2 .
```

Indeed at least $d^2-2d-r$ dimensions in that well-conditioned input space are killed by the rearrangement of $K$. Sum the squared norms on an orthonormal basis there. Rearrangement preserves the Frobenius norm. This statement concerns operator approximation in that norm. The two exact experiments still give identical data in the original menu.

**There is no unused sector.** The support graph is connected. Two sites sharing an index can be joined through a site differing from both in both indices. The labelled projectors and the generator yield every matrix unit by isolating edges and multiplying along paths. In particular their generated algebra is the full matrix algebra, even though the individual controls alone do not fix the relative phases of the two tensor factors.

Even the single launch $|0,0\rangle$ can be cyclic for free evolution. Here is a proof permitting arbitrarily small local terms. First take generic diagonal energies $x_i+y_j$ with distinct sums and give $J$ a small coefficient $\lambda$. The eigenvector near $|i,j\rangle$ has nonzero first-order overlap with $|0,0\rangle$ if both indices differ from zero. For a different vertex sharing one index with the root, the second-order coefficient is

$$
\frac{1}{e_{ij}-e_{00}}
\sum_{k,l}\frac{J_{00,kl}J_{kl,ij}}{e_{ij}-e_{kl}},\qquad e_{ij}=x_i+y_j ,
$$

where the sum runs over common neighbours. This follows by solving the eigenvector equation twice in powers of $\lambda$ with its $ij$ entry fixed at one. The rational sum is not identically zero. Each intermediate neighbour gives a distinct linear denominator, with a nonzero numerator and a pole that no other term shares. A generic choice thus makes all the finitely many coefficients nonzero. For small positive $\lambda$ the spectrum is simple and every overlap is nonzero, so the powers on the launch span by the Vandermonde determinant. Rescale by $1/\lambda$ to restore coefficient one on $J$. The determinant of the columns $H^m|0,0\rangle$ for $`0\le m<d^2`$ is now a nonzero polynomial in the local energies. It cannot vanish on any open ball about zero. The same cyclicity holds for $H'$ by conjugation.

For the concrete $d=16$ example take $x_i=16i/4096$, $y_j=j/4096$, with indices starting at zero. [The script](../../../papers/relay-2026-12-29/Draft-R362/rank.py) clears denominators and proves independence of all 256 columns by integer reduction modulo 65521. This test certifies the rank over the reals because a nonzero determinant modulo the prime cannot be zero as an integer.

## 3. One new local preparation separates the pair

Allow the left laboratory to prepare $|s\rangle=d^{-1/2}\sum_i|i\rangle$ with calibrated equal phases. Start the right in $|1\rangle$ and ask only whether it has left that basis site at time

```math
t_*=\frac{\pi}{2\sqrt d(d-1)}.
```

First set $\Lambda=0$. For a left eigenstate of $E-I$ of eigenvalue $a$, the right departure probability is $`(1-1/d)\sin^2(a\sqrt d\,t)`$ by $S^2=dI$ and $S_{11}=1$. In the first world $a=d-1$. In the second world the final $D$ is invisible to the right measurement. The initial $D$ places column 1 of $W$, normalized, on the left. The sum of that column is $-2$ since column zero of $S$ is constant. Its weight on $|s\rangle$ is $4/d^2$, with the rest in the eigenvalue $-1$ space. The probabilities at $`t_*`$ are therefore

$$
p_0=1-1/d,\qquad
p_1=(1-1/d)\left[\frac4{d^2}+
\left(1-\frac4{d^2}\right)\sin^2\frac{\pi}{2(d-1)}\right].
$$

Reintroduce any common diagonal local terms satisfying $`t_*\|\Lambda\|\le1/400`$. This includes the concrete cyclic example. Integrating the difference of unitary evolutions bounds the state-vector error by $`t_*\|\Lambda\|`$, which also bounds the change in any event probability by the pure-state trace distance inequality. Hence the perturbed probabilities obey $p_0\ge0.935$ and $p_1<0.030$. In dimension 16 the calculated probabilities are about 0.93751 and 0.02473.

For a preselected comparison of just these two candidates, repeat eleven times and use majority departure to select the first. If those same bounds hold conditional on every earlier history, the chance of choosing incorrectly is at most $\binom{11}{6}(0.065)^6<35/10^6$ by a union bound over six errors. No run may be discarded. This separates the pair with one new type of preparation. It is not a general rank estimator from eleven shots.

## 4. Exactly when do trusted controls determine the rank?

Return to the full complex trace menu of Section 1. Add labelled, known local mixing unitaries and their adjoints. In either lab draw an edge between distinct basis labels if some local gate has a nonzero matrix entry connecting them in either direction.

**Criterion.** For $d_L,d_R\ge3$, these ideal data determine the centered crossing rank for every Hamiltonian if and only if at least one laboratory's control graph is connected. The controls must be specified in the same product basis in both candidate models.

To prove sufficiency, insert joint basis projectors between letters in trace words. Derivatives at zero of independently variable waiting times insert $-iH$. We therefore know each diagonal entry, all edge magnitudes and each complex product of entries around a labelled closed walk on the union of the Hamiltonian and gate graphs. Two-step walks with adjoints also compare parallel edges. Equal data for two candidate Hamiltonians imply that the ratios of corresponding nonzero entries have modulus one and product one around every loop. Choose an arbitrary root phase in each connected component and propagate the edge ratios along a spanning tree. The loop condition gives those same ratios on all other edges. The two Hamiltonians are related by a single diagonal joint unitary $D$, and the known gates commute with it.

If the left control graph is connected, each right label $j$ has $D_{ij}$ constant in $i$. Thus $D=I\otimes D_R$ and the centered interactions are related by a local unitary, preserving rank. The right-connected case is identical with the roles reversed. A single trusted gate with a connected support graph on one side suffices.

For necessity, suppose both graphs are disconnected. Take a proper component on each side. Put a minus sign on their Cartesian product, plus signs elsewhere. This $D$ commutes with every trusted gate. Start with the rank-one zero-partial-trace interaction $(E_L-I)\otimes(E_R-I)$, where the two $E$ matrices are all ones of the appropriate sizes. Select two left indices on opposite sides of the chosen component and a third index $k$ distinct from both. Similarly select two right indices and a third $l$. In the rearranged conjugated interaction the corresponding rows $(i,k)$ and columns $(j,l)$ give the two-by-two rectangle of signs multiplied by the common sign $D_{kl}$. Its determinant has magnitude two. Thus the rank changes despite identical data.

## 5. Consequence for the programme

[R348](../../../papers/relay-2026-12-29/Inside-R348/Returns.md) asks what subsystems the available operations identify. [R356](../../../papers/relay-2026-12-29/Inside-R356/Signs.md) recovers a motion up to phases at individual addresses under its own sign controls. Here a phase at a **joint** address can be entangling across a physically declared split. It is harmless to predictions using only the original controls but consequential for the rank that enters [interaction bounds](../Draft-R361/Many.md). Knowing the entire accessible dynamics need not settle which physical resource was used.

The obstruction concerns exact observational equivalence with a specified interface. The positive criterion uses exact complex trace data and arbitrarily fine timing. It does not supply the calibrated controls or derive a space, a Hamiltonian, or a privileged split from boundedness. The finite uncertainty estimate above applies to the explicit pair alone.
