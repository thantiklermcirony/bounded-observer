# What must the apparatus actually do?

[Overview](README.md) · [Joint scores](Energy.md) · [Separate laboratories](Range.md) · [Reproduction](Checks.md)

The previous study optimizes a later score after an earlier choice. A score by itself does not certify that the choice was implemented. There are at least three ways of changing the apparatus while leaving selected readings unchanged.

## 1 · A genuine label versus its unread effect

For a complete Bell basis, averaging four suitably rotated correlated Pauli operations gives exactly the same channel on the signal as measuring the basis and discarding the result. The equality holds even with a spectator. The random Pauli index is statistically independent of the input. It does not answer which Bell state was present. A scalar fit to the later score cannot distinguish these devices.

To check the earlier instrument on separate calibration trials, use known Bell inputs to check each reported label and test the conditional state too. At perfect agreement for all four orthogonal inputs, positivity and completeness force the four effects to be the rank-one Bell projectors. Each corresponding Kraus operator then has support on just that input vector. If its conditional output is also the right pure state, this fixes the whole classical instrument by linearity. With errors, a tomographically complete test including a spectator can bound the deviation. Coherent recording requires an additional interference test on the pointer. Reading a classical record cannot check its off-diagonal elements.

## 2 · Equal qubit energy order and a finite coherence supply

Here both qubits have levels $0,1$. Fix the ordinary Bell basis. A reference can be prepared on charges $0,\ldots,L$. Use neutral labels, charge-conserving controls and no extra coherence. Write $N=\lfloor L/2\rfloor+1$ and $m=\lfloor L/4\rfloor$. These bounds optimize the initial reference separately for each task and test every input. They apply under different requirements from [the restricted record probabilities](Energy.md).

### Deterministic response with error

Let $e(t)=(1-\cos(\pi/(t+1)))/2$. The optimal label-only error is $e(N)$, using half the diamond norm of the channel difference. Asking also for the corresponding state $P_j\rho P_j$ on each classical branch raises that error to $D$ with

```math
 e(N)<D\le e(N-1),\qquad D\sim\pi^2/(4N^2).
```

For $N=1$ this gives an exact $D=(1+\sqrt8)/6$, compared with label error $1/2$. The apparatus may use stationary helpers with fixed initial excitation to absorb a charge offset. This is a bound on coherence, with no separate time or work constraint.

[Derivation and solver](luders.py) reduce to the two even states and a sign measurement with energy gap two. Label saturation forces sine weights along charge chains and equal superpositions at every interior readout. The required undisturbed output would force a vanishing cross term between correct and incorrect sign branches. Strict decrease of the adjacent sine ratios makes the same cross term positive. The source gives a finite variational characterization of the resulting optimum, a constructive upper bound and a tangent lower bound. [Numerical checks](luders.txt) compare them for ten chain sizes. The exact general reduction is a paper argument awaiting independent review.

### An announced success with zero error

A success flag now certifies that the map on success is exactly the target channel times a constant probability, including on input entangled with a spectator. All failure branches are counted. A protocol that accepts only certain easy input states would violate this requirement.

| Requested on success | Maximum probability | Example at $L=4$ |
|---|---:|---:|
| Four classical Bell labels | $(N-1)/N$ | 2/3 |
| Coherent label with both qubits reset to 00 | $\max(0,L-1)/(L+1)$ | 3/5 |
| Classical label and corresponding projected pair | $2m/(2m+1)$ | 2/3 |
| Coherent label and projected pair | $(N-2)/(N-1)$ for $N>2$, else zero | 1/2 |

The last task permits an optional coherent skip. No extra work ladder enters these constructions. For $k$ full coherent readings, releasing each output and certifying each success before proceeding, joint success is $(N-2k)/(N-k)$ when $N>2k$, zero otherwise. A single flag at the end of a batch can do better. At $L=8$ two online successes have probability $1/3$, compared with $2/5$ in a batch.

[Proof and optimization](herald.py) compare Gram matrices sector by sector. A rank-one successful channel has a common residual state independent of input. Each sector requires enough input norm for those output columns. Conversely a contractive column map can be completed using a failure branch in the same sector. The resulting programs give the table and the distinction between a batch and a series of commitments. [Numerical checks](herald.txt) include the endpoint failures.

## 3 · One fermion in two modes per qubit

Now use two equal-energy modes per logical qubit. An arbitrary logical one-qubit rotation is free under passive mode mixing. The free model also permits independent Slater determinant ancillas, classical feedback and single-mode occupation measurements. In particular no measurement of parity that leaves the individual modes unresolved is supplied for free.

For four uniformly likely Bell labels, let $a$ be the acceptance probability and $s$ the unconditional probability of a correct answer. The exact passive destructive frontier is

$$
 s\le\min(a,a/2+1/4).
$$

Refined detector effects are weighted Slater projectors on the six-dimensional two-particle input sector. A Slater determinant has squared overlap at most one half with a rail Bell state. At acceptance $a$ the accepted effects have total trace at most $4a+2$ by the two dimensions outside the logical sector. These facts give the bound. A balanced mixer attains it by distinguishing two labels and guessing or abstaining on the other two. No exact branch that also keeps the Bell state can succeed with positive probability on all inputs as an instrument branch. It would have to produce that state from some product input.

Count an added interaction $\exp(i\theta n_f n_g)$ on two orthogonal modes as one pair phase. With the above resources the following worst-case counts apply.

| Required operation | Pair phases |
|---|---:|
| Unread channel via classical randomness | 0 |
| Complete deterministic destructive identification | 1 |
| Complete classical record and projected signal | 2 |
| Coherent two-qubit record and projected signal, modular gates | 4 |
| Same coherent task allowing several phases before returning to the code | 3 to 4, unresolved |

[Rail proof](rails.py) bounds the increase of $\mathrm{tr}(G(I-G))$ for the one-particle density $G$ and uses the conditions for saturation. [Gate proof](extra.py) adds the requirement that each elementary gate use at most one pair phase and return the entire rail code unitarily. Such a gate mixes at most two logical factors up to local operations and permutations. Feeding a Bell pair into each input with its partner protected yields a six-qubit state. Every split taking two or three qubits has Schmidt rank at least four. Three two-qubit interactions leave a one-wire cut with rank at most two. Four suffice by undoing the Bell preparation, copying two bits and restoring the preparation. The intermediate full-code requirement is essential to this lower bound.

These ideal gates, degeneracies and controls need their own physical justification. No free propagation model has been shown to supply them. [Detector checks](rails.txt) and [circuit checks](extra.txt) verify example constructions and constraints.

## Context

Local superselection and reference states are established topics. The separate sign experiment uses sector decompositions and shifted coherences in that tradition. [Schuch, Verstraete and Cirac](https://arxiv.org/abs/quant-ph/0404079) · [Paterek and colleagues](https://arxiv.org/abs/1004.5184)

For finite measurement references, the single-gap optimum and conservation obstruction precede this work. They explain why matching invariant scores is a weaker demand than implementing a sharp observable universally. [Navascués and Popescu](https://arxiv.org/pdf/1211.2101#page=15) · [Kuramochi and Tajima](https://arxiv.org/abs/2208.13494)

The sector construction and the distinction between reusing and supplying a work resource also have precedents. [Åberg](https://arxiv.org/abs/1304.1060) · [Chiribella, Yang and Renner](https://arxiv.org/abs/1908.10884)

The preservation of Slater structure by passive operations and the monotonicity of one-body entanglement are established results. [DiVincenzo and Terhal](https://arxiv.org/abs/quant-ph/0403031) · [Gigena and colleagues](https://arxiv.org/abs/2001.03570)

For the prior ordered-search theorem see [the separate-laboratory derivation](Range.md). No priority claim is made for these results. The apparatus proofs in the linked source notes and the physical interpretation have not had independent expert review.
