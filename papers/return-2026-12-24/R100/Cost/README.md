# The price of waiting under a conservation law

[Research map](../README.md) · [Prediction problem](../Delay/README.md) · [Lean](Cost.lean) · [Matrices](check.py) · [Results](results.txt) · [Reuse](../Reference/README.md)

The delayed measurement uses both the $Z$ and $X$ axes. What supplies the relative phase? Here we count the occupied charge levels of a finite reference, once per attempt. The answer depends on what the early observer can do.

**Question.** Can a delayed reader restricted by charge conservation outperform even an unrestricted reader who had to write a classical result before the clue arrived? For the 60% contrast example the smallest reference has **three occupied charge values**. Against an equally restricted early reader this threshold need not hold.

### Assumptions

* The first qubit has charge 0 or 1 in the $Z$ basis. All read operations commute with total charge, with an arbitrary analyzer within each total-charge space and a neutral pointer. The clue is a classical sign. All ancillary phase resources count together. The external source, its controls and the other meters are inaccessible.
* In a shared phase convention, the reference starts independent of the three meters and is aligned to the specified states. A joint average over an unknown common phase gives the same invariant statistics. Independent uniform random phases destroy the effect. Supplying this alignment and preparing the signals are physical inputs. We allow consuming the reference, retaining A coherently and choosing a block measurement after receiving the clue.
* These conditions are about the readout. They do not derive the preparation, a universal conservation law or the dynamics of any laboratory apparatus.

### Proof

Use the biases $h=b=45/125,\ k=36/125$ from [the delay calculation](../Delay/README.md). The two weighted difference matrices are

```math
H_s=\tfrac12\begin{pmatrix}h+s h&s k\\s k&-h+s h\end{pmatrix}.
```

For a pure reference take one normalized vector per occupied charge, with coefficients $\sqrt{p_j}$ after rephasing. Additional degeneracy within a charge adds no directions on the occupied input. Invariant effects see only the total-charge diagonal blocks of $H_s\otimes |r\rangle\langle r|$. At total charge $j$ these are $T_j H_s T_j$ with $T_j=\mathrm{diag}(\sqrt{p_j},\sqrt{p_{j-1}})$. Missing charges have zero weight. Maximizing the signed prediction in each block means reading the sign of that block. This is attainable by a controlled unitary on a neutral pointer within each sector. Taking the two eigenvalues gives optimal bias

$$
D(p)=\tfrac12\sum_j\left[\sqrt{p_j(h^2p_j+k^2p_{j-1})}+
\sqrt{p_{j-1}(h^2p_{j-1}+k^2p_j)}\right].
$$

A mixed reference cannot beat the best pure one on the same charge support by convexity of the optimal score. Invariant ancillary states can be conditioned on their initial charge for an upper bound. Any invariant preprocessing followed by an invariant readout gives an invariant input effect. An uncounted external phase supplied during storage or via the clue invalidates this analysis.

**Necessity.** An isolated charge gives $D=h$. Two adjacent charges of weights $p,q$ have two endpoints contributing $h/2$ in total. Their interior contributes at most $\sqrt{h^2+k^2}/2$ by Cauchy–Schwarz on $(\sqrt p,\sqrt q)$ and $(\sqrt{h^2p+k^2q},\sqrt{h^2q+k^2p})$. Equality holds at $p=q$. Separated charges lose even this term. Hence the best two-level success is 70.525624% against 71.2% for the unrestricted early reader.

**Sufficiency.** For a uniform reference on $L$ consecutive levels the interior fraction is $(L-1)/L$. Use the rational axes from Delay there and read the available charge at either endpoint. The success is

```math
\frac{(L-1)\,0.7304+0.68}{L}.
```

At three levels this is 71.36%, an excess of $1/625$. [Lean](Lean-log.txt) checks the two-charge inequality and the three-charge arithmetic after block reduction. The matrix reduction is a written proof.

### How much is left to gain at three levels?

Each term in $D(p)$ is a geometric mean of nonnegative linear forms and therefore concave. Reflection preserves $D$. Averaging with the reverse leaves a symmetric optimum $(x,1-2x,x)$. At any positive trial $p$, homogeneity and concavity give $D(p)\le\max_q D(q)\le\max_i\partial_i D(p)$. A numerical tangent check at $x\simeq0.219194888$ gives optimal success **71.657167%** to displayed precision. The calculation uses floating point. The strict threshold above uses rational numbers and a separate inequality.

The [replay](results.txt) compares the formula with explicit sector traces on 700 random ladders. Making every reference diagonal recovers 68%. The more demanding [reuse problem](../Reference/README.md) asks what happens when the same phase resource has to survive the reading. For these exact signals the [return theorem](../Reuse/README.md) gives a sharp 68% ceiling under conditional return of any finite standard.
