# The result in context

[Guide](README.md) · [Exact test](Mask.md) · [Finite counts](Counts.md) · [Limits of a chain fit](Chain.md)

## What changed since R272

R272 assumed a real free path Hamiltonian and an accessible sequence of coherent pulses. It could recover the path within that class under explicit timing, size and bandwidth assumptions. R273 asks how much of that class can be checked. A repeated passive coupling and final occupation measurements can decide an invariant free port factor in exact data. Four measurement settings can also refute any such free fit for a preselected contrast in finite data. Neither result requires the hidden sites to lie on a path.

The apparatus and the inferred free factor use the same number-preserving class of linear transformations. Local rotations implement preparation from occupied blanks, conveyance and basis changes. A unitary single-particle matrix can likewise be decomposed into pairwise eliminations and phases, using swaps for adjacency. This is a common gate set. It need not have bounded depth independent of size. The [real return construction](Chain.md) achieves two layers per tick for the selected scalar observable. Replacing a whole hidden experiment by that short chain is an extra step that can fail.

## Precedents and division of credit

* [Jørgensen and Werner, equation 21 and Proposition 14](https://arxiv.org/pdf/funct-an/9303002#page=15) address scalar mixed anticommutators and central anomalous terms. [Proskurin, Savchuk and Turowska, section 3](https://arxiv.org/pdf/math/0409222#page=8) give the two-generator case. The centrality step has direct precedent. Finite charge rules out the nonzero anomalous alternative here.
* [Bravyi](https://arxiv.org/pdf/quant-ph/0404180#page=2) treats fermionic linear optics. [Lyu and Bu, Theorem F.4](https://arxiv.org/pdf/2409.08180#page=27) study a Gaussian-unitary criterion with access to a Choi state. The access model here is one port and an unknown interior. Even a successful test need not identify global Gaussianity in the original operators.
* [Oehri and collaborators](https://arxiv.org/pdf/1502.02938#page=4) use memories with deferred readout. [Pollock and collaborators, Theorem 4](https://arxiv.org/pdf/1512.00589#page=7) encode multitime processes as states. [Bishop, Bagrets and Wilhelm](https://arxiv.org/pdf/2310.10412#page=9) use auxiliary modes for fermionic correlations. [Granet and collaborators](https://arxiv.org/pdf/2605.01440#page=2) couple a system to an auxiliary environment for spectral measurements. Storing temporal information in a probe has substantial prior art.
* [Simon](https://arxiv.org/pdf/math-ph/0510045#page=3) develops CMV representations. [Yeh and Mitra](https://arxiv.org/abs/2311.15116) map Floquet autocorrelations to a one-dimensional free model. The existence of a chain description for a return record is an established phenomenon.

The proposed contribution to examine is the combination of one fixed passive tap, a measured orbit relation reused in a second interference test, a quotient construction for unknown filters and a four-setting finite-data rejection inequality. Priority has not been established. These are AI-assisted research notes with in-project checks. Independent review is outstanding.

## How to break an overstatement

**Parity alone.** On two modes let $U=(c_1+c_1^\dagger)(c_2+c_2^\dagger)$. It is even and unitary. Conjugation sends $c_1$ to $-c_1^\dagger$. Every mixed time anticommutator is scalar, but $`\{a_1,a_0\}=-I`$. Ordinary charge conservation really was used.

**Hidden coordinates.** Conjugate a free three-mode step by the phase that changes sign when both remote modes are occupied. This phase commutes with the port. The transformed system still passes [the test](tape.txt) although the fixed remote coordinates can have nonlinear equations. A successful result selects an algebra of modes, with a freedom to change hidden coordinates.

**A spectator can affect survival.** Let a spectator have two states of the same charge. Take $\rho=(I+rZ_A Z_B)/4$ and $G=(I+g Z_A Z_B)/2$, with $`0<r,g<1`$. One step acting trivially on the port and as identity or a flip on the spectator gives the same port orbit. In the blank experiment survival is $(1+rg)/2$ or $(1-rg)/2$. Port equivalence does not imply identical absolute yields.

**A future question.** A calibrated exchange gate, ordered pure records and a common tick are still physical inputs. An observer who can only send and compare records may lack even the ability to distinguish coherent exchange from parity-preserving mixing. Which additional observations of the apparatus itself can certify these assumptions without using a second trusted copy of that apparatus? Any answer must account for the freedom to transform all hidden operators and the preparation together.
