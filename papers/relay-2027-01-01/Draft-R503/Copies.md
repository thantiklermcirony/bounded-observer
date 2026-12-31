# How far can two observers get by exchanging records alone?

[R503 guide](README.md) · [Single-pair theorem](Shared.md) · [Synthetic checks](copies.py) · [Results](copies.txt) · [Optimal allocation](Reference.md)

The filtered theorem grants access to a joint sign. Is that access already contained in the ability to repeat observations locally, store many copies, and exchange the results? This note answers the question in the full real matrix example. It is a written argument.

## The answer in one example

A source sends the two laboratories the state

```math
\rho_s=(I+sR\otimes R)/4,\quad -1\le s\le1,\qquad
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

One laboratory receives each half. Local real symmetric readings on a single pair give the same table for every $s$. With two independent copies, each laboratory can read the symmetric sign $R\otimes R$ on its own two halves. Comparing their two answers gives mean $s^2$. They can learn the size of the missing correlation.

**No number of identical copies lets them tell $+s$ from $-s$ by local real operations and classical messages alone.** But give them an independent second source with known signed correlation $t$. The same comparison now gives $st$. If $t\ne0$ this fixes $s$. If $|s|=|t|=1$ a single ideal comparison suffices. A written label is useful only to the extent that the reference it names is actually calibrated relative to the local apparatus. The reference introduces a physical resource. A copied opinion about the original source supplies none.

For a noisy estimate $\hat m$ of $st$ with error at most $\eta$ and a calibration $\hat t$ with error at most $\delta$, the estimate $\hat m/\hat t$ has error at most $(\eta+\delta)/|\hat t|$ when $\hat t\ne0$. This follows from $|s|\le1$. Tiny reference correlations can be very expensive to use.

## Exact classification for two real laboratories

Take full real matrix systems of sizes $m,n$. Permit arbitrary real operations within each laboratory across its copies, local ancillas, shared classical randomness and classical communication. Copies are independent and identical in fixed local frames. No extra shared quantum state, quantum transmission or interaction between laboratories is free. We compare exact outcome distributions of finite protocols.

**Two states are indistinguishable under all such tests on every finite number of copies exactly when they are equal or one is the partial transpose of the other. Single-copy and two-copy tests already determine this entire equivalence class.** If the second candidate fails positivity, only the first is a state.

**Necessity.** A symmetric matrix on the pair has the orthogonal decomposition

```math
(\mathrm{Sym}_A\otimes\mathrm{Sym}_B)\ \oplus\
(\mathrm{Skew}_A\otimes\mathrm{Skew}_B).
```

In the second term choose real skew bases $X_i,Y_j$ and record the missing coefficient vector $h_{ij}=\mathrm{Tr}(\rho(X_i\otimes Y_j))$. The first term is fixed by the single-copy table. On two copies, the first laboratory measures $X_i\otimes X_k$ and the second $Y_j\otimes Y_l$. Both are symmetric. Their joint expectation is $h_{ij}h_{kl}$ by independence. Thus the entire real rank-at-most-one matrix $hh^\mathsf T$ is known. A positive diagonal entry fixes a nonzero component up to sign and its column then fixes all others with the same sign. A zero matrix gives $h=0$. Flipping every component is precisely transposing the first side alone, denoted $\Gamma_A$.

**Sufficiency.** Group all first halves together. For any $k$,
$$
(\rho^{\Gamma_A})^{\otimes k}=(\rho^{\otimes k})^{\Gamma_{A^k}}.
$$
Each branch of any finite local real protocol has an effect which is a product of positive real symmetric operators, or a sum of such products when a branch is coarse-grained. Indeed, fix a complete transcript including Kraus indices. Operators on opposite sides commute, leaving a product of two local histories whose squared effects are symmetric. Each effect is unchanged by transposing the first side. The transpose can be moved across the trace pairing. Every branch therefore has the same probability. This includes adaptive exchanges and collective processing within either laboratory. It excludes bringing the two sides together.

**Two checks on scope.** For the real Bell vector $(|00\rangle+|11\rangle)/\sqrt2$, the density's partial transpose has eigenvalues $-1/2,1/2,1/2,1/2$. Positivity eliminates the second candidate. For $\rho_s$ the partial transpose is $\rho_{-s}$. Both candidates are physical throughout the indicated interval. A test that always declares an irreducible sign ambiguity would fail the Bell example.

## Multiple sources and the meaning of calibration

Give the laboratories independent labelled sources in fixed frames. Assume the single-source tests above, and allow cross-source two-copy comparisons along the edges of a graph. Each edge gives $h_i h_j^\mathsf T$ for the two vectors. Discard zero vectors, which carry no sign. On each remaining connected component choose a spanning tree. One nonzero entry of the outer product per tree edge fixes the relative signs after the individual vectors are known up to sign. Every other edge checks consistency. Under those menus the only remaining choice is a simultaneous flip per component, unless positivity or a calibrated nonzero vector anchors it. This follows by dividing the signs in two candidate solutions along each tree edge.

If all sources can be jointly processed locally, only one global choice can remain. The same partial-transpose argument protects the simultaneous flip whenever all flipped states are positive. A known nonzero reference vector $g$ gives the cross matrix $M=hg^\mathsf T$ and $h=Mg/(g^\mathsf T g)$. Independence is essential. A common drifting sign on two correlated emissions could give a perfect product even if the marginal mean were zero.

The useful question for this programme is now precise. Can a reliable signed reference be established within the allowed world, or do all observable tasks require only relationships invariant under a simultaneous flip? The latter possibility would make the remaining sign a convention for those tasks.

## Context and limits

The underlying single-pair obstruction has direct precedents in [Wu et al., Operational Resource Theory of Imaginarity](https://arxiv.org/pdf/2007.14847#page=4) and [Hardy and Wootters on bilocal tomography](https://arxiv.org/abs/1005.4870). The latter allows different groupings of the subsystems. Here the split between two laboratories is fixed throughout. Related resource and partial-transpose arguments appear in [Douglas, especially sections 3 and 5](https://finite.works/papers/complexness/complexness-v1.0.4.pdf#page=4). No claim of priority is made. The result concerns state identification with trusted real matrices and controlled copies. It makes no claim about human experience or the impossibility of alternative hardware.
