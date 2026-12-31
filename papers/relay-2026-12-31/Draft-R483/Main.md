# Can separated observers establish a common reading?

**Daniel John Murray · Bounded Observer · R483 · 31 December 2026 · Local research draft**

[Plain language](../Where-we-stand-R483.md) · [What Langlands changes](Langlands.md) · [Try a long repetition](Echo.html) · [Formal checks](Kernels.md) · [Index](README.md)

## Abstract

A reference is another physical system. What if the observer has to send it through the world under investigation? In a finite model of reversible paths we give an exact resource threshold for two separated stations. When the carriers move through ideal wires and the laboratories have only real exchange controls, three transmissions across every separating cut are necessary and sufficient to recover the full comparison from one visit per draw. For three moving links the response is the very same order difference that the reader is trying to measure, divided by its identity value. We show how a reader can calibrate this response and why even unlimited local memory can leave its sign ambiguous. A separate classification for repeatable, independently framed devices reduces every surviving ambiguity between physical tables to a choice of transpose at each station.

## 1. What is missing from a telephone conversation?

Three starts each send a pair of $D$-level carriers to two ends, A and B. Take $D\ge2$. Each visit uses a fresh draw of six unitary motions $A_i,B_i$ in tensor product. The three relative motions are $U_i=A_iB_i^\dagger$. Define
$$
 x=U_1^\dagger U_2,\qquad y=U_2^\dagger U_3,\qquad z=U_3^\dagger U_1 .
$$
The three squared trace magnitudes of $x,y,z$ sum to $S$. Two more numbers are

```math
 T=\mathrm{Re}(\mathrm{Tr}\,x\mathrm{Tr}\,y\mathrm{Tr}\,z),\qquad
 K=\mathrm{Re}\,\mathrm{Tr}(xzy).
```

Write $\Delta=T-K$ and $\ell=D^3-D$. The aim is to recover the five ensemble means. They determine a commutator cost $1-K/D$ and the memory score $6\ell F=D^3-5D+DS+2T-K$ from [R481](../Draft-R481/Six.md). The [starting exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) supplies the matrix representation. Reversibility of the chosen motions, the product implementation, pair preparations, storage, communication and repeatability are further physical assumptions.

A laboratory may add independent maximally mixed carriers, permute slots, measure each swap $S_{ij}$ by its two projections $(I\pm S_{ij})/2$ with the Lüders update, discard and exchange classical messages. The starts prepare the pairs with swap signs. No other quantum reference leaks from the starts. Read [R482](../Draft-R482/Moving.md) for the full six-carrier measurement and [its classification](../Draft-R482/Five.md) for conditions under which the list exhausts all records. The three pair means and $\mathbb E(T+K)$ can be measured separately at the two destinations and combined by telephone.

The remaining term is different. For a three-cycle $R$ put $Q=R-R^\dagger$, $L=Q/(2i)$ and $U=\bigotimes_i U_i$. Then
$$
 \mathrm{Tr}(Q U Q U^\dagger)=-2\Delta,\qquad
 \mathrm{Tr}(Q^2)=-2\ell .
$$
The antisymmetric $Q$ cannot itself be a real symmetric local effect. Its product with another $Q$ is real symmetric. This is the algebraic origin of the missing comparison.

## 2. A physical reference with an exact weight

At one station take two triples and a seventh independent carrier in $I/D$. Use one of the following swap measurement words. Each two-digit label names a swap. Independently relabel the first three and second three slots by uniform permutations, leaving slot 7 alone. Multiply the product of measured signs by the signs of both permutations. For the effect $Y_j$ on the six slots, **perform the row from right to left**. For preparation, start with all seven mixed and **perform it from left to right**, then discard the last slot.

| Row | Backward effect order | Weight |
|---|---|---:|
| 1 | 16 23 45 36 25 | $8/D$ |
| 2 | 57 46 12 67 24 27 | $16$ |
| 3 | 45 36 12 26 57 46 14 47 | $64$ |

The signed effects obey
$$
                (8/D)Y_1+16Y_2+64Y_3=Q\otimes Q .
$$
Thus randomizing the row in proportion to its weight and multiplying by $80+8/D$ gives that observable in expectation. The reversed implementation gives the signed preparation $(Q\otimes Q)/D^6$ since each signed update $M\mapsto(S_{ij}M+MS_{ij})/2$ is self-adjoint for the trace pairing. The physical branches have ordinary nonnegative probabilities. Negative signs belong to the subsequent calculation.

**Coefficient proof.** Start with the identity. At each step insert the swap on either side, preserving multiplicities. This gives 32, 64 and 256 terms respectively before factors of two. Closing the seventh slot replaces it in its cycle by its successor. A fixed seventh slot contributes an extra $D$ from its loop and the mixed normalization contributes $1/D$ in every term. Average the two relabellings with sign. After clearing $144D^2$, only the four choices of the two cycle directions survive, with coefficients $144D^2$ times the product of the direction signs. The [exact enumeration](reference.py) uses integers for each power of $D$. [Relay.lean](Relay.lean) checks the reduced list identity using multiplicity eight for each distinct row term and the alternating evaluations of [Wire.lean](../Draft-R482/Wire.lean). In that calculation the alternating average of $R\otimes R$ is $Q\otimes Q/4$. A [direct projector calculation](checks.py) checks every entry for qubits. This construction gives a small explicit resource, with no claim of minimal local size or variance.

## 3. The measured quantity also governs transmission

At A prepare the signed reference, keep its first triple and send the second through three links $V=\bigotimes_i V_i$ to B. At each station read $Q\otimes Q$ on its science arrivals and its reference triple. Put
$$
 \lambda(V)=\frac{\mathrm{Tr}(L V L V^\dagger)}{\mathrm{Tr}(L^2)}
           =\frac{\Delta(V)}{D^3-D}.
$$
Here $\Delta(V)$ uses the three link motions themselves. The two reference contractions give
$$
 D^{-6}\mathrm{Tr}(Q^2)\mathrm{Tr}(Q V Q V^\dagger)
         =4\ell^2\lambda(V)/D^6 .
$$
Multiplying by the three original pair signs inserts the exchange of the two science triples divided by $D^6$. This makes the remaining contraction $-2\Delta(U)/D^6$ by [the paired-path identity](../Draft-R482/Moving.md). The complete score $Z$ consequently satisfies

```math
          D^{12}\mathbb E Z=-8\ell\,\mathbb E[\Delta(V)\Delta(U)] .
```

For independent apparatus and science this yields the desired mean as soon as the mean link response is known and nonzero. The [Lean return calculation](Order.lean) proves the three-trace product from the original law, with the relative histories supplied as inputs. The measurement implementation and independence step above are written arguments. Correlated draws can instead give a mixed moment. Dividing by a marginal response is then generally unjustified.

Even a completely unknown common rotation on all three wires has response one. Conversely, in the three-wire model independent of the science, a zero mean response makes the full problem impossible in general. In the [cut proof](Network.md), the difference of two possible science channels has only one odd factor at each end. On up to two wires no such factor can survive the real local controls. On three there is exactly one direction, $L$. That explains why every branch of an adaptive protocol faces the same obstruction.

## 4. What changes the conclusion?

| Experiment | Result and assumptions |
|---|---|
| Finite graph of ideal transmissions | [Three edges across every separating cut](Network.md) are necessary and sufficient. Classical records survive between visits. Even reverse links can contribute to a joint statistic, with a price in signal strength. |
| Parallel moving wires with known joint law | [Skew permutation test](Bundle.md) for any number of wires. Four three-level carriers or five qubits can carry a comparison erased on every proper subset. |
| Untrusted response with repeatable links | [Calibration](Calibration.md) by two calls and local storage determines the magnitude. The pair sum alone forces a positive sign above $D^2+2$, with a second region for qubits. |
| Three noisy forward wires and labelled draws | [Trial counts](Noise.md) depend on the mean square of the conditional response. A reliable record of joint survival changes a $p^{-2}$ penalty to $p^{-1}$. |
| Arbitrary repeatable devices with independent collective frame averages per port | [Full sign classification](Class.md). Squares and a basis of balanced products suffice. [Triangle reports](Triangles.md) can correct wrong or missing comparisons. |
| Fixed reversible paths of unlimited coherence | [One two-level model](Langlands.md) has every pair score in $[0,4]$. Arbitrarily close arithmetic approximations can separate after many repetitions. |

Unknown motion is doing two jobs. It is the object studied and a possible carrier of the evidence for that study. This calculation constrains how those jobs fit together. The physical law selecting the motions remains open. The three-link threshold does not count spatial dimensions, and the station signs give no inferred new force. The calculations are consequences of the specified finite model.

## Context

Reference frames as physical resources are developed in [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). The role of paired measurements in a theory with a real structure is discussed in [Hardy and Wootters](https://arxiv.org/abs/1005.4870). Here the matrices are complex and the controls restricted. The graph switching statement has a classical [signed-graph precedent](https://people.math.binghamton.edu/zaslav/Tpapers/petersen.pdf#page=8). No claim of priority for those principles is made. The anonymous mathematics project motivated a separate question about local agreement and an additional [proof audit](Kernels.md). None of its proposed theorems are premises here.
