# What locality buys in a finite noise model

**Bounded Observer R454 · Related results and scope**

## Speed at the contact

For the port algebra $\mathcal A=\mathcal B(P)\otimes I_L$, its commutant is $I_P\otimes\mathcal B(L)$. [Speed](Speed.md) uses the finite matrix case of [Arveson's distance formula](https://www.sciencedirect.com/science/article/pii/0022123675900415), given in precisely this form by [Christensen, Sinclair, Smith and White, equation (2.1)](https://arxiv.org/pdf/0910.1368#page=4).

```math
2\,\mathrm{dist}(C,\mathcal A')=\|\mathrm{ad}(C)|_{\mathcal A}\|_{\mathrm{cb}}.
```

Taking Hermitian parts of approximants cannot increase their distance from Hermitian $C$. The completely bounded norm allows a reference. [Smith's lemma](https://doi.org/10.1112/jlms/s2-27.1.157), also stated [here on page 3](https://arxiv.org/pdf/1010.1432#page=3), bounds the required reference dimension by the output matrix size $n=\dim(P)\dim(L)$.

The same $n$ suffices even for a Hermitian test in Speed. Purify the two witness states in **disjoint** reference subspaces. Their ranks sum to at most $n$ because they come from the positive and negative parts of one Hermitian matrix. In a common eigenbasis for their equal memory marginals, the corresponding port-reference Schmidt vectors form two mutually orthogonal frames. Swap corresponding vectors and act as the identity on the complement. This Hermitian unitary exchanges the purifications.

There is a close precedent for eliminating the total laboratory width. [Trivedi, Proposition 1](https://arxiv.org/pdf/2204.06936#page=8) bounds the mode count and bandwidth of a bosonic chain approximation using, among other parameters, $`\sup_{\alpha,s}\|[H_S(s),L_\alpha]\|`$ under assumptions on the kernels and initial environment. For jumps on the port, $`\|[C,J_a]\|\le 2b_P(C)\|J_a\|`$. The contact bound controls all port operators at once. The R453–R454 comparison concerns laboratory outcomes and the specified source report. Trivedi bounds the joint state vector for the stated reservoir model.

## From a record to a chain

[Attal and Pautrat, Theorem 22](https://arxiv.org/pdf/math-ph/0311002#page=43) obtain a Lindblad limit from successive interactions with fresh units. [Kiukas et al., equation (7)](https://arxiv.org/pdf/1503.05716#page=4) encode fixed-time jump histories in a continuous matrix product state. These constructions explain how a record can have an ordered coordinate. Identifying that coordinate with position in a physical chain requires a separate argument.

[Chin et al., Theorem 3.1](https://arxiv.org/pdf/1006.4507#page=10) transform linearly coupled reservoirs into nearest-neighbour chains by orthogonal polynomials. [Vinet and Zhedanov, equations (1)–(3)](https://arxiv.org/pdf/1110.6474#page=1) give the finite XX chain's one-excitation Jacobi matrix. The label-vacancy exchange in [SiteSource](SiteSource.md) is the plus bond of [Maassarani and Mathieu, equation (4.1)](https://arxiv.org/pdf/cond-mat/9709163#page=9), with level $N$ designated vacant and bond-dependent strengths here. The depth register enforces at most one excitation per occupied chain on the launch sector. Depth is readable at the origin. Recovering a time bin generally requires decoding.

## Propagation and physical costs

[Ramos et al., §II](https://arxiv.org/pdf/1602.00926#page=3) study emission into XX spin waveguides and identify weak coupling, distance from band edges and short propagation delays as conditions for their Markov approximation. R454 uses engineered finite chains. Its reduction to the finite stack is exact on a conserved sector. The approximation to Lindblad dynamics enters through [R453](../Draft-R453/Cap.md).

The [lower-bound detector](Line.md) has a different task. Many arrivals enter **one** line at its end. [Karbach and Stolze](https://arxiv.org/pdf/quant-ph/0501007) use the free-fermion representation of XX spin chains to transport several excitations. Here the free exterior product serves as a comparison because the boundary cell can carry only one letter. The proof bounds errors from return and double occupation at that cell, averaged over ordered times. It needs only the highest reachable number sector for each jump count.

[Lieb and Robinson](https://www-thphys.physics.ox.ac.uk/talks/CMTjournalclub/sources/LR.pdf) bound the spread of commutators. [Barthel and Kliesch, Theorems 1–2](https://arxiv.org/pdf/1111.4210#page=3) give propagation and truncation bounds for local Markovian generators. These control influence across distance. The instantaneous contact norm instead bounds how rapidly a port observable can change. Memory-only motion can still return information later. The chain couplings here grow with resolution, so fixed site dimension alone supplies no uniform propagation speed. A lower bound on the dimension needed to distinguish records also leaves open the optimal number of physical sites.
