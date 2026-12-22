[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Commands/History.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much of a branching past can one qubit reveal?

**Local working paper · 21 December 2026 · [D] Analytic argument with [P] machine-checked identities**

[Stronger average result](Average.md) · [Back to the evidence](README.md) · [Lean](../../../collection/Rescue-Window/Commands/Tree.lean) · [Numerical checks](../../../collection/Rescue-Window/Commands/tree_check.py) · [Results](../../../collection/Rescue-Window/Commands/tree-results.txt) · [Try the geometry](../../../collection/Rescue-Window/Commands/index.html)

The [composition capstone, §8.4](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/capstone/Bounded_Composition_and_Its_Horizons_v2.1.md#L632) leaves open how the hyperbolic space of a bounded record and the hyperbolic embedding of a tree are related. We give a shared realization and a quantitative limitation. The construction uses actual positive two-by-two matrices and an explicitly normalized measurement. We make no claim of historical priority.

## The result

Suppose the $2^n$ leaves of a binary history are encoded by full-rank qubit states, either in the real disk ($d=2$) or the full complex ball ($d=3$). Use half the Hilbert projective distance, of curvature $-1$. Assume different leaves stay at least $s>0$ apart and siblings stay at most $c<\infty$ apart, uniformly over depth. Bounded distortion at a fixed scale suffices.

A reader is given $N$ independently prepared identical copies of the final state. There is no external branch label, environment, timing record, or retained measurement transcript. Even if told which pair of siblings is possible, for some pair the reader needs

```math
N=\Omega\!\left(2^{2n/(d-1)}\right)
```

to obtain a fixed equal-prior error probability below $1/2$. Constants depend on $s,c$ and the error target. Thus the exponents are $4^n$ in a disk and $2^n$ in a ball. Explicit encodings below approach either exponent arbitrarily closely. No uniform constants are claimed as the examples approach their limiting separation.

The number of *mathematical positions* grows exponentially with radius. The number of *reliably readable bits* grows only logarithmically with the number of identical copies available to this reader. A single unknown quantum state cannot generally be copied. Giving the observer a source of independent repetitions is generous. Multiple qubits, accessible prior records, error correction or a question about only the most recent events change this task.

## Proof of the lower bound

For density matrices with Bloch vectors $r,s$ use squared fidelity $`F=\|\sqrt\rho\sqrt\sigma\|_1^2`$. Put $R_r=\mathrm{artanh}|r|$. The two eigenvalues of $\sqrt\rho\sigma\sqrt\rho$ give $F=\mathrm{tr}(\rho\sigma)+2\sqrt{\det\rho\det\sigma}$. Substituting the projective distance from [the filter calculation](Filters.md) gives

$$1-F=\frac{\cosh d_H(r,s)-1}{2\cosh R_r\cosh R_s}.$$

This identity converts a geometrical separation into a statistical one. The hyperbolic formulation of qubit fidelity has precedent in [Chen et al.](https://arxiv.org/abs/quant-ph/0112169). See also the [Hilbert metric in quantum information](https://arxiv.org/abs/1102.5170) and [qubit distances](https://arxiv.org/abs/1109.6564).

Let $R$ be the largest radius of a leaf. Balls of radius $s/2$ around the leaves are disjoint up to boundaries. They all lie within radius $R+s/2$ of the origin. Hyperbolic volume has radial density proportional to $\sinh^{d-1}t$. Integrating and using $\sinh t\le e^t/2$ gives

$$2^n V_d(s/2)\le V_d(R+s/2)\le K_{d,s} e^{(d-1)R}.$$

Use the outermost leaf and its sibling, whose radius is at least $R-c$. The fidelity identity bounds $1-F\le 2(\cosh c-1)e^c e^{-2R}$. For equal priors and error at most $\delta<1/2$, trace distance must be at least $1-2\delta$. By the [Fuchs–van de Graaf inequality](https://arxiv.org/abs/quant-ph/9712042) and fidelity multiplicativity,

$$(1-2\delta)^2\le 1-F^N\le N(1-F).$$

Combining these inequalities proves the result, including collective measurements. For $`0<F<1`$ the stronger finite-number bound is $N\ge \log(4\delta(1-\delta))/\log F$. The packing and quantum-discrimination arguments are written mathematics. TreeRecord.copies checks the final algebra and the product estimate.

## One instrument with a tree inside it

Write $w$ for a real or complex coordinate and $h>0$ for height. Set $D=1+|w|^2+h^2$ and

```math
\rho(w,h)=\frac{1}{D}\begin{pmatrix}|w|^2+h^2&w\\ \bar w&1\end{pmatrix}.
```

Its trace is one and its determinant is $h^2/D^2$. The reference $(0,1)$ gives the maximally mixed qubit. For $b=\pm1$, choose $B>1$, $|q|=1$ and

```math
K_b=\frac1{\sqrt{2(1+B^2)}}\begin{pmatrix}q&b\\0&B\end{pmatrix},\qquad
K_\emptyset=\frac{B}{\sqrt{1+B^2}}\begin{pmatrix}1&0\\0&0\end{pmatrix}.
```

The three adjoint products sum to the identity. On either signed outcome the normalized update is

$$(w,h)\longmapsto ((qw+b)/B,h/B).$$

The third outcome ends this encoding. It is counted as a failure. The signed transformations preserve

$$\cosh d_H-1=\frac{|w-z|^2+(h-k)^2}{2hk}.$$

This is the upper-half-space expression of the same projective distance. Each signed update is an isometry on the interior when conditioned on that outcome. The overall instrument includes information loss. The history labels are random outcomes. A sender wishing to write a chosen word would need extra preparation or conditioning.

After $n$ signs the height is $B^{-n}$. The probability of one particular signed word is
$[B^2/(2(1+B^2))]^nD/2$. Summing over signs cancels the cross terms. The total probability of reaching depth $n$ is

$$\left(\frac{B^2}{1+B^2}\right)^n
\frac{1+B^{-2n}+(1-B^{-2n})/(B^2-1)}2.$$

The cost of producing copies conditional on a particular record is additional to the readout lower bound. If the observer keeps the classical signs, there is no need to decode them from the final qubit.

### Which history is represented?

The latest sign is the largest coordinate digit. Tree length here counts a **common recent suffix** of chronological histories. Equivalently the root-to-leaf address lists events from newest to oldest. A normal shared-prefix tree of a preselected word can be encoded by writing its signs in reverse order. The online map alone does not preserve chronological prefixes.

Choose $q=1, B>2$ for the real disk, or $q=i, B>\sqrt2$ for the full ball. With no common newest sign the leading digits differ by $2/B$. The largest possible opposing tail along their differing axis is $2/[B(B-1)]$ in the real case or $2/[B(B^2-1)]$ in the complex case. Thus the leading digit is separated by a fixed positive gap. The imaginary rotation simply alternates the two real coordinate axes.

Remove the $k$ common newest signs using the same inverse isometry. If both residual words are nonempty, their horizontal separation is now bounded above and below by positive constants independent of their lengths. Their heights are $B^{-(n-k)}$ and $B^{-(m-k)}$. Substitution into the distance formula gives

$$d_H=(n+m-2k)\log B+O_B(1).$$

If just one residual word is empty the height difference gives the same estimate. For unequal depths the distance is at least the absolute log-height difference. For equal depths the digit gap gives a uniform positive minimum. Together with the additive estimate this gives bounded multiplicative distortion at fixed $B$.

### Why the scaling is nearly attainable

With exact knowledge of depth, any two distinct horizontal coordinates differ by at least a constant times $B^{-n}$. Also $|w|\le1/(B-1)$ and $h\le1$, so the lower right density-matrix entry is bounded away from zero. Estimate the matrix entries by sample means of two or three Pauli observables and form $w=\rho_{01}/\rho_{11}$. The ratio is Lipschitz in a sufficiently small neighbourhood with constants independent of depth. Standard bounded-variable concentration and nearest-coordinate decoding suffice with $O_B(B^{2n}\log(1/\delta))$ independent copies. There are only a fixed number of measured coordinates. No union bound over all leaves is necessary. Letting $B$ approach 2 or $\sqrt2$ from above gives the stated infimum of achievable exponential rates under the separation assumptions.

### A number a reader can try to disprove

In the real example $B=3$, compare two words differing only in the oldest sign, with every subsequent sign positive. Their horizontal difference is $2h$, so their hyperbolic distance is **always** $`\mathrm{arcosh}\,3=1.762747\ldots`$. Yet the fidelity approaches one. With the symmetric prior and a 5% error target, the necessary number of copies is at least 5 at depth one, 435 at depth three, 37,933 at depth five and about 2.26 billion at depth ten. These are lower bounds for this particular code.

The sample cost grows steeply before the geometry moves even slightly. This is a specific, operational reason to distinguish maps of a history from the history an observer can actually read.

**Limits.** The result relates two branches by construction and gives an obstruction for all codes under the stated metric and access conditions. It does not force every memory to be a qubit or a hyperbolic tree. The circuit identity, fidelity algebra and a finite discrimination inequality are checked for the real $B=3$ example. The general geometry and upper bound remain analytic work for independent review.
