# Can an unknown input supply the reference?

**R363 · Calibration companion · Local working argument**

[Boundary test](../Draft-R363/Boundaries.md) · [Sample cost](Sampling.md) · [Exact checks](reference.py) · [Results](reference.txt)

The counting test assumes a uniform reference on the full space. Can one replace it by a procedure that works for every input? There is a trap. A tempting one-step calibration can already presuppose the conclusion the observer wants to test.

## 1. What the permitted operations can guarantee

Let $P_a$ be the nonzero joint central label projections, summing to identity on a complex space of known dimension $d$, and put $p_a=\mathrm{Tr}(P_a)/d$. Omitted impossible outcomes have probability zero throughout. Suppose the observer can apply any member of a specified compact group $G$ of unitaries, selected by a classical random variable independent of the input, with the same distribution for all input states. The group can include joint waiting dynamics used in calibration. Mean probabilities over the classical choices are the quantities of interest. Only positive mixtures are allowed.

For an operator $T$ write $E(T)$ for the orthogonal projection in the trace inner product onto the commutant of $G$. The best possible worst error for one common distribution over operations is exactly

```math
\inf_{\mu}\max_a\sup_\rho
\left|\mathbb E_{U\sim\mu}\mathrm{Tr}(\rho U^\dagger P_a U)-p_a\right|
=\max_a\|E(P_a)-p_a I\|_{\rm op}.
```

**Proof.** Form the tuple $`(U^\dagger P_a U)_a`$. Its orbit is compact. In the real space of tuples of Hermitian matrices its convex hull is compact as well. To see this, any convex combination of more than one plus the ambient dimension many points has an affine dependence. Subtract a suitable multiple of the dependence from the weights until one vanishes, preserving their sum, nonnegativity and the tuple. Repeat. The reduced set of combinations is a continuous image of a compact product. In fact the tuple sums to identity, so $1+(s-1)d^2$ choices suffice for $s$ labels.

The point of least squared trace norm in this convex hull is unique by strict convexity. Conjugation leaves both the hull and norm invariant. Hence every component of that point commutes with $G$. Its inner products with all commuting matrices match those of the original projections. It is exactly $`(E(P_a))_a`$. This proves simultaneous attainment by one finite distribution. Every Hermitian error matrix has worst absolute expectation equal to its operator norm. Each component of any other mixture has the same orthogonal projection onto the commutant. Projection is operator-norm contractive on Hermitian matrices by the same least-norm argument applied to the orbit of that single matrix. This gives the lower bound.

Equivalently, perfect calibration is possible exactly when every nonzero invariant subspace $W$ sees the same proportions,

$$
\mathrm{Tr}(\Pi_W P_a)/\dim W=p_a
$$

for all labels. The projection onto an invariant subspace commutes with a unitary group. Conversely every Hermitian member of the commutant decomposes spectrally into such projections. The right side of the minimax formula is the largest absolute deviation of these proportions, attained on an eigenspace of a projected error. A full depolarizing operation on all observables would be stronger than necessary.

If the observers have only their original control algebras, every $P_a$ commutes with the group they generate. No randomization of those operations changes any central-label probability. For a nontrivial label the error is at least $\max(p_a,1-p_a)$. In contrast, an extra motion that cycles equally through all basis directions can calibrate **the counts** even when it preserves phase information about the state. In a basis refining the labels, uniformly average the $d$ powers of one cyclic shift. Each basis coordinate then receives exactly $`\mathrm{rank}\, P_a`$ marks in $d$ uses. The two eight-dimensional tables in the sampling paper both admit this calibration, so it leaves the answer open.

If only a dense subgroup is implementable, the same infimum follows by continuity, while exact finite attainment can fail. No claim is made for a fixed duration, a limited gate set with no inverses, imperfect knowledge of $G$, or choices correlated with the incoming source.

## 2. Why one unrecorded reading and one wait can be circular

Consider the cheaper proposal of erasing coherence between the label sectors by a nonselective reading, then waiting for one fixed unitary $U$ and reading the label again. To give probabilities $p_b$ for every input one needs and suffices to have

$$
P_a U^\dagger P_b U P_a=p_b P_a
$$

for all $a,b$. Indeed pinching eliminates the off-diagonal blocks of the final effect, and equality of all expectations is equality of effects. The left side has rank at most that of $P_b$. The right side has rank equal to that of $P_a$. Swapping the labels forces all nonzero sectors to have equal rank. Conversely when ranks agree, the finite Fourier matrix on sector labels tensored with identity on an equal-sized internal space realizes the rule. This is an existence result given full freedom to choose the waiting operation.

If every label pair is present, equal ranks imply the joint probability table is uniform and therefore compatible. In that setting one cannot assume this calibration while claiming a fair contest between the all-twos and the one-three tables. Its availability already excludes the second. With missing joint labels, equal ranks over the nonempty sectors alone need not imply compatibility.

The obstruction has a finite-error form. If one sector is larger than another, the map from the larger to the smaller has a kernel. An input supported on that kernel makes the target smaller-sector probability zero. The maximum error is at least its target proportion. In the eight-dimensional example the single wait therefore misses by at least $1/8$ on some input.

## 3. What this buys the observer

The group test separates reference preparation from preparation of the entire state. It identifies an exact promise needed to measure the boundary for unknown inputs. A known deterministic schedule on independent identical inputs can implement rational mixtures exactly in batch averages, with the same variance upper bound as in the sampling argument. The variance bound follows by summing independent categorical variances even for unequal trial probabilities. If the source changes with the schedule, the guarantee disappears. A protected random choice, controlled dynamics, an initial apparatus and a way to certify them are still physical resources. This is where the next test belongs.
