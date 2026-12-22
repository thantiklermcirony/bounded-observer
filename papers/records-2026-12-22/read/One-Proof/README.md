[All studies](../../ORDER.md) · [Original source](../../collection/One-Proof/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can an observer reconstruct from inside?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Research in progress**  
[Try two clocks](../../collection/00-OPEN.html) · [The main Lean theorem](../../collection/One-Proof/WholeLaw.lean#L667) · [Reproduction](Checks.md) · [Earlier results](../../collection/00-EXPLORE.html) · [Prior work](Related.md)

Two clocks run at different rates. An observer can tick them forwards or backwards, swap their levels and measure which level is occupied. No sequence of those operations ever reveals which clock it has. Give the observer a measurement in a second direction and **four operations suffice for perfect discrimination** in the ideal model. The [exact example](Counterexample.md) makes this failure concrete even when the products of the available operations span every two-by-two matrix.

What, then, would allow the observer to reconstruct the dynamics from within? There is now [one formal equivalence](../../collection/One-Proof/WholeLaw.lean#L667) with a precise answer for a class of finite quantum records. It starts with the programme’s published exchange law. It removes a choice of matrix size as an independent postulate, an externally fixed orientation of complex phase and an absolute calibration of return weights. It keeps the ability to make controlled comparisons between paths as an explicit physical premise.

**Scope.** The theorem compares candidate descriptions. It determines when the required data leave exactly a common change of basis, one possible global complex conjugation and a repetition of indistinguishable copies. It does not determine which description nature uses. The proof of this distinction now sits next to the proof of reconstruction.

## 1. Starting data

Take composable trips with an identity and an involution $`g\mapsto g^*`$ that reverses the order of composition. The reverse need not be an inverse. Two candidate complex return functions $W,V$ live on the same labelled trips. Each is nonzero on the identity and satisfies [the exchange law](../../collection/One-Proof/InsideKernel/Law.lean#L107). In that law every finite complex mixture of paths for any number of identical travellers, including endpoint permutations, has nonnegative return against its own reverse. This is a substantial assumption about composition, complex weighting and positivity. Boundedness alone does not give it.

The [published reconstruction](../../collection/One-Proof/InsideKernel/Law.lean#L257) supplies finite matrices $Q(g)$ preserving products, identity and reversal, with

```math
W(g)=\mathrm{tr}\,Q(g),\qquad W(1)=n,\qquad Q(g^*)=Q(g)^\dagger.
```

The same holds for $V$ with dimension $m$. These integers are positive. They are determined by each candidate's full return function. A reader with normalized observations alone need not know them.

A branch label consists of an instrument choice $i$ and an outcome $y$. The finite set of outcomes is common, allowing impossible branches padded by a zero operation. A word $w$ of labels makes a trip $g_w$, latest step multiplying on the left. The strong access assumption is **generation**. Every trip, including adjoints, can be written as such a word. This selects the domain on which reconstruction is claimed. An unknown inaccessible part of the universe is outside that conclusion.

The operational prescription is

```math
p_W(w)=\frac{W(g_w g_w^*)}{W(1)},\qquad
\tau_W(g)=\frac{W(g)}{W(1)},\qquad
G_W(g,h)=\mathrm{Re}\big(\tau_W(g)\overline{\tau_W(h)}\big).
```

The first expression is the branch weight for the maximally mixed input. The last is an additional comparison between two paths. The prescription specifies how to use the return function. Deriving this readout and the ability to implement the comparison in a real physical world are separate problems.

## 2. The single theorem

For nonzero exchange laws and a generating menu as above, the following tests together are **necessary and sufficient** for the conclusions below.

1. For every action $i$ and word of length less than $n^2$, check
   $\sum_y p_W((i,y)::w)=p_W(w)$.
2. Compare $G_W(g_u,g_v)$ and $G_V(g_u,g_v)$ for every pair of words, **each** of length less than $n^2+m^2$. Require equality.

The first check uses one candidate only. Its extended words have length at most $n^2$. For a finite menu both are finite tests given the two model dimensions. With an infinite menu the theorem bounds length only. Exact equality is mathematical. Empirical tolerances do not automatically propagate through an arbitrarily ill-conditioned reconstruction.

**Conclusions of [bounded_observer](../../collection/One-Proof/WholeLaw.lean#L667)**

* Both sets of records start at probability one, have nonnegative real probabilities and split consistently at every history. They agree at every finite length. Adaptive classical choices preserve this agreement because each leaf follows one such word.
* For every action in either realization, $\sum_y K_{iy}^\dagger K_{iy}=I$. Consequently every input density matrix gives total probability one, including preparations outside the original test. The trace identity proving this last consequence is $`\sum_y\mathrm{tr}(K_{iy}\rho K_{iy}^\dagger)=\mathrm{tr}\,\rho`$.
* Repeat the first representation $m$ times and the second $n$ times. The resulting $nm$-dimensional representations are unitarily equivalent on all trips, allowing one common complex conjugation. The Lean statement uses existence of matching realizations of the scaled traces. The explicit tensor-copy construction and uniqueness of the trace representation justify this concrete interpretation.

Conversely these conclusions imply the two bounded checks. Thus the result identifies the exact equivalence tested by this information. The use of copies is an algebraic comparison of descriptions, not cloning unknown quantum states.

## 3. How the proof works

### Finite reach

A history gives a matrix $R_w=Q(g_w)Q(g_w)^\dagger$ starting from $I$, with update $R\mapsto K R K^\dagger$. This update is linear in $R$. The matrices span a space of complex dimension at most $n^2$. Consider the nested spans generated by words through lengths zero, one, two and so on. The initial span contains a nonzero vector. If any step stops increasing the span, every letter preserves that span and it never increases again. Thus every linear test vanishing through length $n^2-1$ vanishes forever.

Apply this to a probability splitting residual. To compare two candidates, apply it to their joint state in the direct sum of the two matrix spaces. The same dimension argument applies to path amplitudes, with update $Q\mapsto KQ$. The length bound has [prior quantum-machine analogues](Related.md). The formal derivation here connects it to dimensions obtained from the programme's exchange law.

### What the ordinary records miss

[one_record_theorem](../../collection/One-Proof/WholeLaw.lean#L186) already certifies agreement of all ordinary records from their bounded agreement and one bounded splitting test. It does not require generating all trips. Ordinary agreement can coexist with different dynamics, as [the two clocks](Counterexample.md) demonstrate. In particular, having operations whose products span the matrix algebra does not let a controller implement arbitrary coherent sums of those products.

### Getting a relative phase without importing its orientation

Compare two alternatives on two copies, $A=Q(g)\otimes I$ and $B=I\otimes Q(h)$. If coherent routing, the two copies and the normalized trace preparation are available, measure the two branch operators $(A\pm B)/2$. In dimension $n^2$ their probability difference is

```math
\frac{\|A+B\|_F^2-\|A-B\|_F^2}{4n^2}
=\mathrm{Re}(\tau_W(g)\overline{\tau_W(h)}).
```

Indeed the off-diagonal supports of the two alternatives do not overlap, so the cross term comes entirely from diagonal entries. [pair_intensity](../../collection/One-Proof/WholeLaw.lean#L374) proves the scalar double sum. [Exact checks](../../collection/One-Proof/tests.txt) also form both full tensor matrices. For contractions the two effects sum to at most the identity, allowing a failure outcome. In the actual experiment the difference must use unconditional probabilities including failures. The theorem assumes access to these comparisons. It does not build this router from arbitrary irreversible measurements or pay for a controlled environment.

Comparing each path with the identity gives every real part. Subtracting products of real parts from $G$ gives all products of imaginary parts. If one imaginary part is nonzero, its magnitude is fixed by its square and all the others follow once its sign is chosen. Otherwise all are zero. Only **one global sign** is undecided. Conjugating each path independently would generally change a measured comparison.

By finite reach the resulting equality of normalized traces, or equality after conjugation, extends to all products. Cross-multiplication gives equality of $mW$ and $nV$, up to conjugation. Tensoring each matrix with an identity realizes that multiplication. The [existing uniqueness proof](../../collection/One-Proof/InsideKernel/Reconstruction.lean) now gives a single unitary change of basis. The reverse implication follows because normalized real comparisons survive all of these operations.

### Why probability accounting extends to unseen preparations

For one instrument put $D=\sum_y K_y^\dagger K_y-I$. Splitting at every history says $\mathrm{tr}(D R_w)=0$ for every reachable $R_w$. This includes $I$. By generation it also includes every $K_y^\dagger K_y$, because the adjoint of each branch can itself be written as a word. Subtract and sum these equalities. They give $\mathrm{tr}(D^\dagger D)=0$, forcing $D=0$. This is [all_states](../../collection/One-Proof/WholeLaw.lean#L628). For this step alone it suffices to reach the adjoint effects in the linear span. Full generation is stronger than necessary.

**Remove the access condition.** Start from $I/2$ and allow just one branch with matrix $`K=\left(\begin{smallmatrix}1&1\\0&0\end{smallmatrix}\right)`$. It is idempotent. Every nonempty word has weight $\mathrm{tr}(KK^\dagger)/2=1$. Yet the plus and minus input states yield masses two and zero. This is an invalid physical instrument that passes every repeated test from that one starting state. The full matrix monoid still has a trace satisfying the exchange law. Its accessible submonoid fails to generate the adjoint. [Exact arithmetic](../../collection/One-Proof/tests.py) checks the example. This disproves the unrestricted inference. It does not say that every smaller menu must fail.

## 4. What did we actually remove?

| Access supplied | Strongest reconstruction here |
|---|---|
| Ordinary record probabilities | [All future probabilities on that menu](../../collection/One-Proof/WholeLaw.lean#L186), with possible hidden phase differences. |
| Absolute calibrated quadratures and generating words | [One representation up to a unitary](../../collection/One-Proof/WholeLaw.lean#L309). |
| Absolute pair comparisons with no external complex orientation | [The unitary result up to one common conjugation](../../collection/One-Proof/WholeLaw.lean#L453). |
| Normalized pair comparisons with no external complex orientation | [One stable equivalence class](../../collection/One-Proof/WholeLaw.lean#L667), allowing repetitions of identical copies. |

A simple check is to replace every $Q(g)$ by $Q(g)\otimes I_k$. This is a different total dimension for $k>1$. Every normalized return, ordinary record and normalized pair comparison stays exactly fixed. No improvement in precision can reveal the multiplicity through that menu. The full unnormalized exchange function still determines a size. This is the difference between what the candidate description contains and what a particular observer can infer.

The theorem gives a bound relative to the candidate models, not a universal experimental stopping time for unknown dimensions. It assumes a common trip algebra, faithful implementation of the specified comparisons and exact data. The finite words may be exponentially numerous. It makes no promise of a practically affordable reconstruction.

## 5. From this result to the whole framework

The main lesson is that the object to determine can be an **equivalence class of laws**. A property assigned to nature on the strength of these comparisons must either survive all the remaining freedoms or be tied to a further physically accessible distinction.

* [The record and its energy](../Selection-Clock/Work.md) depend on observable distributions under specified operations. If a fixed menu gives identical histories, every statistic of those histories agrees, including finite-block entropy. Their inferred energy value agrees only under the same resource model, bath and controls.
* [The matter argument](../Reference/Classification.md) depends on which phases the reader can distinguish. The ability to perform two-path comparisons has to be realized by the proposed matter, with the cost of references included. [A rival spectrum](../Collective/Rival.md) remains a test of that premise.
* [The cosmology counterexample](../Forest/Domain.md) concerns the region from which a record can reach one observer. No finite-word argument makes a causally inaccessible comparison available. This is why generation cannot simply be postulated for the observable universe.
* [The physical clock and geometry](../Whole/Argument.md) require a dynamical action and a controlled approximation. The exchange law alone supplies neither. Recovering a physically distinguished time evolution and a law for matter and gravity requires an additional derivation.

**Next decisive test.** Give the observer its phase reference as a finite part of its own world. Account for its memory, preparation, clock, energy and back reaction. Work out which comparisons can actually be implemented before that reference degrades. Replace generation by the reachable experiments and determine the surviving equivalence class. If two admissible laws still agree on every permitted measurement while predicting different required physical quantities, either the claimed derivation fails or those quantities require a further observation. This is the point at which the physical branches have to enter the same proof.

There is no derivation here of a unique Hamiltonian, particles and couplings, the cosmological state, the emergence of living observers or subjective experience. Those claims would need conclusions and proofs of their own in the same dependency chain. The present theorem closes a finite reconstruction problem. It leaves the choice of the world open.
