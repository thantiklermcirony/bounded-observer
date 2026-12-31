# Energy, entropy and the ends of a local spectrum

**Bounded Observer R456 · Primary references for review**

[Stream costs](Main.md) · [Bipartite spectral bound](Edges.md)

## Where the output entropy goes

[Strasberg, Schaller, Brandes and Esposito](https://arxiv.org/abs/1610.01829) study thermodynamics with a stream of independently prepared units. Treating all inputs as one system, [Reeb and Wolf, Lemma 2](https://arxiv.org/pdf/1306.4352#page=8) give the exact accounting for a product launch under a joint unitary. The source entropy increase equals the stream entropy decrease **plus** the final mutual information. This identity holds for an active launch. Their further relation to heat uses an initially thermal reservoir.

[Allahverdyan, Balian and Nieuwenhuizen](https://arxiv.org/abs/cond-mat/0401574) compute ergotropy by minimizing energy on a unitary orbit. [Julià-Farré and coauthors, Observation 1](https://arxiv.org/pdf/1811.04005#page=4) bound battery capacity at fixed entropy. Here the source itself absorbs entropy. With bounded site dimensions and a positive entropy loss per input, approaching the minimum memory rate forces the final source close to maximal entropy **per site**. Its final mean energy then matters as well as the lowest energy on its initial orbit.

## The contact cost already appears in quantum transport

For $n$ qudits let $b_i(H)$ be the operator norm distance to observables omitting site $i$, the contact quantity used in R454. [De Palma, Marvian, Trevisan and Lloyd, Proposition 8 and Theorem 2](https://arxiv.org/pdf/2009.04469) identify the quantum Lipschitz constant as $2\max_i b_i(H)$ and prove a transportation inequality for a product reference. With $m$ the total dimension and $\mu=\mathrm{tr}(H)/m$, their result directly gives

```math
|\mathrm{tr}(\rho H)-\mu|
\le \max_i b_i(H)\sqrt{2n\,D(\rho\Vert I/m)},
\qquad D(\rho\Vert I/m)=\log m-S(\rho).
```

Their telescoping proof also gives the weighted version with $n\max_i b_i^2$ replaced by $\sum_i b_i^2$, allowing unequal dimensions. Replace uniform factors successively by the corresponding joint prefix of $\rho$. Each difference vanishes on tracing out the added site, so it costs at most $b_i$ times its trace norm. Apply Pinsker and Cauchy–Schwarz. The successive relative entropies sum to the displayed deficit. This controls an energy density even when global trace distance remains large.

[Abrahamsen](https://arxiv.org/abs/2009.04993) bounds spectral tails for local Hamiltonians under normalized trace. Such bounds control the fraction of eigenvalues far from the mean. A separate argument is needed to locate the mean relative to **both endpoints**.

## The two endpoints

[Werner and Holevo, equations 6–7](https://arxiv.org/pdf/quant-ph/0203003#page=2) give the negative endpoint of the transpose-depolarizing channel. [Fannes, Haegeman, Mosonyi and Vanpeteghem, page 4](https://arxiv.org/pdf/quant-ph/0410195#page=4) give the full channel interval $-1/(d-1)\le t\le1/(d+1)$ for $d\ge2$. The $q^2$ bound in [Edges](Edges.md) uses opposite signs on adjacent sites to compare a state with another whose one-site and edge expectations are jointly reflected and scaled about normalized trace. The full transpose is a mathematical construction of a state.

For qubits the comparison has a short independent check. Center $H$ at $\mu$. Pick one colour class uniformly and conjugate every qubit in it by the same uniformly chosen Pauli $X,Y,Z$. Then apply global spin reversal $(iY)^{\otimes n}K$ with $K$ complex conjugation. Each edge Pauli product averages to $-1/3$ times itself. Each single Pauli averages to $-(1-1/3)/2=-1/3$ times itself. All images have the original spectrum. Their average is $-(H-\mu I)/3$, giving the quarter-width bound by the variational principle.

[Gharibian and Parekh](https://arxiv.org/abs/1909.08846) study product-state approximations for quantum Max-Cut. [Parekh and Thompson, Definition 41](https://arxiv.org/pdf/2012.12347#page=57) consider a bipartite graph of Pauli components for their strictly quadratic case. R456 compares unrestricted spectral endpoints on a bipartite graph of **sites**, allows local fields and asks for no efficient optimizing state. This selective comparison establishes no priority.
