# Which comparisons does the observer have?

[Guide](README.md) · [Exact calibration](Test.md) · [Precision](Precision.md)

Two calculations separate choosing a basis from having the physical means to compare it. The proofs and implementations are together in the opening notes of [depth.py](depth.py) and [length.py](length.py). Both count exact values. Estimating those values by repeated experiments is a separate cost.

## If different lengths can be compared

Let $p$ here count the controls, $m$ count all their marked outcomes and $d$ be the reachable dimension. The source norm is known. Query a real or imaginary part of an unnormalized history inner product, or a real squared norm. The dimension need not be supplied.

Keep a queue of independent histories. Project each tuple of next outputs onto the current span. Earlier tuples of the same control have the input Gram matrix, so their known inner products supply linear equations for some of these projections. The sum of the remaining squared lengths is known by completeness. If zero, the entire tuple already belongs to the span. Otherwise test output norms, appending a new independent history when found. Termination gives all matrices on the reachable span. The longest arm has at most $d$ steps and the total length of a pair is at most $2d-1$. A norm query needed for an unresolved tuple occurs before the basis is full. In infinite rank the search can continue indefinitely.

The worst-case number of real replies lies between

```math
 (2m-p-1)d^2+2d \quad\text{and}\quad
 (2m-p-1)d^2+(p+1)d+(d-1)\mathbf{1}_{m>p}.
```

For the upper bound start from $md^2$ complex projection slots. Earlier tuples save $pd(d-1)/2$ and newly admitted columns save another $d(d-1)/2$. A norm test on a dependent column before full rank saves at least one complex slot. An added column may cost one norm test if there is branching.

For the lower bound the cyclic rank-$`r`$ stratum is a product of complex isometry frames modulo simultaneous unitaries fixing the source. Its real dimension is $(2m-p)r^2-(r-1)^2$. The group acts freely by cyclicity. The full union through $d$ is compact by padding unused coordinates. Local coordinates follow by orthonormalizing independent word vectors. The proof in [the calculation](depth.py) uses regular values on these strata and a final circle to require one more real reply than the top dimension. This permits adaptive selection of fixed queries that are continuous across ranks and smooth on each stratum. Arbitrary discontinuous encodings are excluded. These dimension and regular-value arguments are paper results.

Both length limits are sharp in general. A path that advances to its last site and then emits a signed stay mark hides the sign until a pair of lengths $d-1,d$. For $d>1$ even all source returns and all separate norms miss that sign. With only isometries and no branching, source returns alone suffice in finite rank, with at most $pd^2$ complex returns by forward and backward span saturation. With a single isometry the first $d$ complex positive moments suffice and total length $d$ is sharp. See [examples and costs](depth.txt).

## If only equal lengths can be compared

Now take fixed dimension $d$, unitary letters $A_i$, $A=A_0$ and an initial unit vector. Assume some common length $\ell$ has a full frame of $d$ independent outputs. Define

```math
 P_{j,i}=A^{-j}(A^\dagger A_i)A^j,\qquad
 C_s=\{Q:[Q,P_{j,i}]=0\ \text{for all }0\le j<s,i\}.
```

The chain stops by $s=d^2-1$, since $C_{s+1}=C_1\cap A^\dagger C_s A$ and the first plateau persists. Equal-length data identify the model up to a common unitary coordinate change and common letter phase **if and only if** the limiting commutant contains only scalars.

For the positive direction compare words extending the frame by $s+1$ reference letters or by replacing one reference letter. Their cross blocks give the $P_{j,i}$ through $j=s$ in common coordinates. The shift equations $P_{j,i}A=AP_{j+1,i}$ then determine $A$ up to phase. For the converse choose a nonscalar unitary $Q$ in the limiting commutant. The alternative $QA_i$ rotates every output at time $n$ by the same $(QA)^n A^{-n}$. No equal-length experiment sees it. Two successive full layers exclude a single global gauge.

The [cycle example](length.txt) agrees on entire two-step matrices and has one-step return moduli 0.8 and 0. Even an irreducible letter algebra can have this ambiguity. With the frame and the relative letters known, two coprime cross-length lags give two powers of $A$ in the same coordinates. Bézout’s identity then fixes $A$. The inverse powers are algebraic operations on the reconstructed matrices. For any nontrivial common divisor the cycle example extends to hide a clock. Without a dimension restriction, tensoring on a common extra clock already defeats equal-length testing. [The source file](length.py) gives a perturbation bound and a positive example using eight histories at one length.

These results explain why [the pooled test](Test.md) explicitly asks for phase-aligned comparisons of paths of unequal length. A clock that makes that comparison possible is itself part of the physical question.
