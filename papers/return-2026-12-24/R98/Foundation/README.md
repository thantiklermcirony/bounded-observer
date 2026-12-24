# From the return law to an experimental table

[Map](../README.md) · [Original law](../../R96/Origin/InsideKernel/Law.lean) · [Original composition theorem](../../R96/Origin/InsideKernel/Tensor.lean) · [Lean](Foundation.lean) · [Log](Lean-log.txt) · [Checks](check.py) · [Output](results.txt)

## 1 · A measured difference, before introducing coordinates

The starting point here is the programme's original **Law**. Trips compose, have identities and reversals, and have complex loop values $W$. At every finite number of travellers a particular quadratic form over permutations of the returning travellers is positive semidefinite. [The exact quantifiers and proof](../../R96/Origin/InsideKernel/Law.lean) matter. Bounded storage by itself does not imply this postulate.

The previously proved equivalence **one_law_iff_quantum** supplies matrices $Q(x)$ respecting composition and the adjoint, with $`W(x)=\mathrm{tr}\,Q(x)`$ and $d=W(1)$ the representation dimension. Compare two trips using just four returns,

```math
D(x,y)=W(x^*x)-W(y^*x)-W(x^*y)+W(y^*y).
```

Expanding gives $`D(x,y)=\|Q(x)-Q(y)\|_{\rm HS}^2`$. This is a squared Euclidean distance on the real and imaginary matrix entries. It is inherited from the positive comparison rule. It says nothing by itself about the metric of physical space. Distinct descriptions at zero distance act identically in this representation.

In particular $D(ab,ba)=0$ exactly when the two represented operations commute. This includes nonunitary trips. The new [Lean proof](Foundation.lean) imports the original theorem and composes it with the zero test. If $`a^*a=1`$, the action is unitary. For reversible $a,b$, the comparison reduces to $`2d-2\mathrm{Re}\,W(b^*a^*ba)`$.

## 2 · Two systems and a trap in testing independence

Consider two copies with local trip matrices spanning the full complex matrix algebra. Assume a joint return law of dimension $d^2$ and embeddings respecting composition and reversal. Require that each local return in the joint system is $d$ times its solo value, including all pairwise echoes. These finite-dimensional statements can also be imposed on a spanning list with the needed products. Assume also that local actions on opposite sides pass the zero order-defect tests on generating controls.

**Then the two local actions in the joint representation are, up to one change of basis, $Q(a)\otimes I$ and $I\otimes Q(b)$.** To see this, the local echo identities multiply every squared norm of a linear combination by $d$. This defines faithful linear embeddings of both full matrix algebras that preserve products and adjoints. For the first copy, its diagonal matrix units split the joint space into $d$ orthogonal subspaces of equal dimension $d$, with the off-diagonal units identifying the bases. The first copy has the displayed form. Commuting with its diagonal units makes the second block diagonal. Commuting with the off-diagonal units makes all blocks identical. The second copy now acts faithfully on the remaining $d$ dimensions and its matrix units determine a basis there too.

A simpler sounding rule, that two-step traces factor, can fail to certify the order test. In two qubits take $A(a)=a\otimes I$ and $B(b)=U(I\otimes b)U^\dagger$ with $U=\mathrm{diag}(1,1,1,-1)$. For all matrices $a,b$ the trace of $A(a)B(b)$ equals the product of their traces. Only diagonal elements contribute. Yet $A(X)=X\otimes I$ anticommutes with $B(X)=Z\otimes X$ for the standard Pauli matrices. Their order defect is 16. Fitting all two-step data misses this conflict.

The original [tensor argument](../../R96/Origin/InsideKernel/Tensor.lean) treats shared algebra and overlap assumptions. The present calculation isolates a concrete return comparison for the commuting requirement. Knowing the representation of the two registers also leaves open whether their **preparations** are independent.

## 3 · From a weight to a probability

Specify the operational rule. For a preparation $s$, a reversible trip $g$ and one outcome branch $m$, use the fraction of total return weight $`W((mgs)^*(mgs))/W(s^*s)`$, with $`W(s^*s)>0`$. A complete instrument conserves the squared weights summed over outcomes for every input amplitude in the linear span. Under full span this is equivalent to $\sum_j Q(m_j)^\dagger Q(m_j)=I$. Indeed the associated Hermitian difference has zero quadratic form on every vector by choosing a matrix with one nonzero column, hence vanishes.

With $S=Q(s)$, $G=Q(g)$ and $M=Q(m)$, cyclicity yields
$$
p(m\mid s,g)=\mathrm{tr}(E G\rho G^\dagger),\qquad
\rho=SS^\dagger/\mathrm{tr}(S^\dagger S),\qquad E=M^\dagger M.
$$
Lean verifies the numerator identity. Coarse graining sums the corresponding effects. The bridge from weights to repeatable frequencies, completeness and the identification of the actual instrument are physical inputs. A mathematical representation of trips alone does not establish them.

These probabilities have a [factorization through at most $`d^2`$ coordinates](../../R96/Origin/InsideKernel/Islands.lean) because Hermitian matrices have that real dimension. Fixing the trace leaves an affine space of dimension $d^2-1$. If a changing environment influences the future tests, a table may need additional information. [One measured counterexample to the qubit-only assumption](../Certificate/README.md) uses exactly this distinction. [Scale](../Scale/README.md) addresses what can be recovered when the tables pass the stated assumptions.
