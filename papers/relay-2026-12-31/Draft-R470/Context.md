# Context, assumptions and review questions

**R470 · [Start here](README.md)**

## Where the mathematical ingredients come from

* The two-state coefficients are drawn from [Wang, Deng, Moore, Sun and Duan](https://arxiv.org/pdf/1408.5244#page=1) as specified in [R468](../Draft-R468/Pair.md). The present question is whether return data or a worst-case criterion select them from a larger specified class.
* A spinor with a normalized Bloch direction has close precedents in the [Hopf model of Moore, Ran and Wen](https://arxiv.org/pdf/0804.4527#page=3). [Yuan et al.](https://arxiv.org/abs/1705.00781) report a simulation of related links. For laboratory three-way mixing see [Lu et al.](https://arxiv.org/abs/1712.03992). These studies did not test the decision tables in this package.
* [D'Ariano, Erba and Perinotti](https://arxiv.org/abs/1708.00826) classify isotropic quantum walks on lattices in low dimensions. [Higashikawa, Nakagawa and Ueda](https://arxiv.org/abs/1806.06868) study a driven band with nontrivial winding. [Kitagawa et al.](https://arxiv.org/abs/1010.6126) develop unitary topology in periodic evolution. The distinction between a selected sector and the full propagator is important here.
* The Clifford relations and spinor dimension bounds are established mathematics. For a related but operationally different certification of anticommuting observables through Bell tests see [Sasmal et al.](https://arxiv.org/abs/2603.15018). Here the instrument is assumed to use reciprocal paths and the indicated single layer. Our comparison is not device independent.
* [Read](https://arxiv.org/abs/1608.04696) treats topological restrictions from compact support. [Gomi and Tauber](https://arxiv.org/abs/1906.10358) relate eigenvalue crossings to three-winding. [Balance](Balance.md) uses an elementary Laurent deformation and a block identity, with a separate caveat for spectral degeneracies.
* [Grover](https://arxiv.org/abs/quant-ph/0503205) and [Yoder, Low and Chuang](https://arxiv.org/abs/1409.3305) supply the background for the matched Chebyshev sequences. The [random-length comparison](Witness.md) uses the amplitude-amplification idea of [Boyer et al.](https://arxiv.org/abs/quant-ph/9605034). [Procopio et al.](https://arxiv.org/abs/1412.4006) experimentally compared gate orders. The present order comparison assumes switchable settings.

## The boundary of the result

This work combines a device classification, finite comparison tests and an explicit period of evolution. Each implication has independent premises.

| Question | What the study supplies | What must still be warranted |
|---|---|---|
| Why a sum of squares? | Zero mixed sign contrast forces anticommuting response operators. | The common reciprocal layer, equal baseline identities and measured contrasts. |
| Why three? | A one-in-25 baseline fixes three active directions in that class. | The baseline or an independent way to select the branch, and common access to the directions. |
| Why the coefficients? | The worst-return extremum at relative degree one fixes weights and internal angles. | The objective, the degree and the permitted architecture. |
| What can move? | A fully unitary finite implementation with two robust local Weyl crossings and a long-wave error bound. | A choice of phase frame, rail weights, matched gates, closed clock protocol and relation to physical matter. |
| Can the observer check it? | Finite tests under explicit support, error, reset and coherence assumptions. | Calibrated access, preparations, noise and evidence from a device independent of this derivation. |

Neither a general principle of self-preservation nor the bare fact of boundedness has been shown to impose the comparisons or the optimization objective. The calculations concern a specified family of experiments. They do not show that space has this microscopic wiring, that ordinary matter implements the circuit or that the universe contains just this spectrum. The common physical dynamics, masses, interactions, gravity, initial conditions and emergence of observers remain outside this proof.

The manuscript and its checks were developed with AI assistance and internally cross-checked. No priority claim or external peer review is implied. A useful review would start by challenging the positivity of the rail model, the condition on shared sectors, the coherent phase conventions and the separation between winding of a block and motion in the full system.
