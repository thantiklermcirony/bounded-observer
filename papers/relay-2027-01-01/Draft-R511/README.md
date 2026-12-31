# Can a comparison create a distinction that separate probes miss?

**Daniel John Murray · Bounded Observer R511 · 31 December 2026 · Research note**

[Exact example](witness.py) · [Eight sign histories](witness.txt) · [Lean proof](Inside.lean) · [Axiom report](Inside-log.txt)

R510 uses an assumption about two copies. Independently prepared records must span the joint space. Here is a way to decide that particular question **within a specified family of measurements**, without supposing in advance that the joint space has the expected dimension.

## The experiment in words

Prepare two paired records independently. Compare them and keep the sign and one returned pair. Repeat the same procedure with fresh inputs. Compare the two survivors. Multiply all three signs. Average over many trials, using both signs at every stage.

Use separate trials to predict the result from a complete list of the probes you already have. A strictly positive excess in the ideal mean certifies that the comparison can reach beyond their span. There is no need to understand the physical construction of the missing direction to detect it.

## Precise scope

Let $B$ be a finite list of available joint records, usually independent products of local basis preparations. Set $`S=\mathrm{span}\, B`$. Assume the joint system has a symmetric positive definite comparison pairing $G$ and a specified collection of stationary bilinear returns $A_i$. All preparation labels must enter through their physical records. The following tests use independent copies and exclude uncontrolled device memory.

For the comparison model, use either branch as $A_i$ by counting unselected histories as zero. Alternatively use $J=F_+-F_-$ by weighting the result by a sign, and $N=F_++F_-$ by ignoring that sign. Testing both is equivalent to testing both branches. If $N$ is the arithmetic return, it preserves $S$ automatically and only $J$ needs testing. No physical operation subtracts states.

For every ordered pair $x,y$ in the list and each return $A_i$, write $q=A_i(x,y)$. Measure
$$
H_{ab}=G(a,b),\qquad c_a=G(q,a),\qquad d=G(q,q).
$$
Use a basis from $B$ for $H,c$. The three quantities use two, three and four input records per trial respectively. The final measurement supplies the outer sign. For $J$, the four-input statistic is the mean of the product of the three signs. Define
$$
\delta=d-c^{\mathsf T}H^{-1}c .
$$
Use fresh repetitions to estimate each expectation. The subtraction here concerns exact probabilities. A finite-sample estimate can have either sign.

**Theorem.** Every $\delta$ is nonnegative. They are all zero exactly when every finite tree generated from $B$ by the specified bilinear returns stays in $S$.

**Proof.** The projection $z$ of $q$ on $S$ has coefficients $H^{-1}c$. Its squared norm is $c^{\mathsf T}H^{-1}c$. By orthogonality $\delta=G(q-z,q-z)$. Thus zero means $q=z$. Closure on basis pairs extends by bilinearity to all of $S$. Induct on the tree. The reverse implication uses just the one-step trees. In particular a positive residual implies a strict increase in dimension. If a signed return is outside $S$, at least one positive branch is outside $S$ too.

**What Lean checks.** The main declaration is **Inside511.fourInputs**. It uses the equivalent condition that a vector in the span matches all the probe pairings and the squared norm. The auxiliary statements testSpan, residual, exactFit and spanProduct check the span, norm and bilinear steps. The theorem allows an arbitrary input set and operation family. Finiteness is needed for the finite experimental list. The matrix inverse formula, the interpretation as sign means and the numerical example are separate written or computed steps.

The theorem covers the operation family actually specified. It extends to classical mixtures and positive-probability normalizations by linearity of the span. Its finite-dimensional span is closed in the comparison norm. If these operations generate the entire joint record system in closure, this settles the spanning assumption there. If an independent interaction, source or detector can open a different sector, no conclusion about that sector follows. The unresolved question has moved to physical access to additional operations.

## The smallest real matrix example

On each side take the three real projectors onto $0,1,+$ with $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Their nine pairwise tensor products are the probe basis. Use the usual trace pairing and the ideal sign return

```math
J(X,Y)=(XY+YX)/2,\qquad
F_\pm(X,Y)=\big(X\mathrm{Tr}\,Y+Y\mathrm{Tr}\,X\pm(XY+YX)\big)/4 .
```

Put $P=|0\rangle\langle0|$, $Q=|+\rangle\langle+|$. Each first comparison takes $P\otimes P$ and $Q\otimes Q$. Write $`R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}`$. Expanding the two products gives
$$
J(P\otimes P,Q\otimes Q)=J(P,Q)\otimes J(P,Q)+R\otimes R/16.
$$
The second term is orthogonal to every separate real symmetric probe because the trace of a symmetric matrix times a skew matrix is zero. Its squared norm is $4/256$.

| Reading | Exact value |
|---|---:|
| Mean product of all three signs | $5/32$ |
| Part accounted for by the nine probes | $9/64$ |
| Squared length outside their span | **$1/64$** |
| First minus probability | $3/8$ |
| Squared length outside the span for the normalized minus survivor | $1/36$ |

The tenth direction can be obtained as an actual retained state, without a supplied entangled preparation. The coherent joint comparison is an extra physical resource. The direction is not free. This connects R503's invisible real correlation with R509's measurement return.

Both the restricted example and the complete complex example below give a neutral joint self-mean $1/4$, exactly the square of the local value. So the neutral product check from R510 can succeed while the four-input check detects a missing direction.

## The control that changes the interpretation

Repeat the calculation in complex quantum theory but still use only the original nine probes. The same $1/64$ appears. Add the local projector onto $(|0\rangle+i|1\rangle)/\sqrt2$ on each side and form all sixteen products. The predicted part rises to $5/32$ and the residual becomes **zero**. The three-sign data themselves did not change.

This is why observing the excess cannot establish real quantum theory or disprove complex quantum theory. It locates an incomplete description relative to the probes. Determining whether the probes exhaust each local system is a separate task. Related background on locally tomographic composition can be found in [Niestegge](https://arxiv.org/abs/2001.11421).

## A precision check

Even if the predicted $9/64$ were supplied without uncertainty, a midpoint decision between that value and $10/64$ would have a small margin. For independent three-sign products in $[-1,1]$, the one-sided Hoeffding bound at gap $1/128$ is $\exp(-N/32768)$. At 100,000 trials this is below 0.048 under either exact simple alternative. In practice the Gram matrix and triple expectations also carry error. A lab study would have to allow for those errors, device drift, selection and multiple tests. This is a proposed check with synthetic data.

## Reproduction

With assertions enabled, run `python -B verify.py --numeric` here. The standard-library script enumerates eight histories with exact rational arithmetic on complex matrix entries. For the full check use `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare` in a trusted copy. The environment uses Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. The [comparison targets](Questions.in) are separate from the solution. The altered-target control changes equality of squared lengths to inequality. This is AI-assisted research awaiting external review.
