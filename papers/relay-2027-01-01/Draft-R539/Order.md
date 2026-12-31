# The order of questions can change the answer a finite reader can reach

**Daniel John Murray · Bounded Observer R539 · Conditional theorem**  
[The physical source](Device.md) · [Covariant channels](order.py) · [Transcript](order.txt)

Take the three records A, B and C from the closed device. Supply them once each. A reader with memory levels $0,1,3$ can get the full distinction by starting with B. Starting with A costs almost thirty percent of the available distinction even if every allowed gate is perfect. All pairs of records have identical states in the two preparations. The first decision is therefore about how to preserve future evidence.

## 1. Model and exact answer

Use the two input states $\rho_0,\rho_1$ of [Device](Device.md) at the comparison stage. They have identical diagonal populations. Write $J=|0\rangle\langle1|+|1\rangle\langle2|$ and $B_2=|2\rangle\langle0|$. Then

$$
 \rho_1-\rho_0=(J\otimes B_2\otimes J+\mathrm{adjoint})/32 .
$$

All three arrivals are in a specified order. At each step allow every channel covariant under common time translation. Across steps count all retained degrees of freedom, with energy levels from a fixed finite set $\Gamma$, arbitrary degeneracy and neutral classical controls. Fresh auxiliaries are independent, stationary and may supply work in energy eigenstates. Spent systems cannot be consulted again. The final effect conserves total energy on the last record and memory. There is no phase reference carried outside this accounting.

Measure the greatest difference in yes probabilities, $\Delta$. The optimal success for identifying the source with equal priors is $(1+\Delta)/2$. Let $G_j$ mean that two memory levels are separated by $j$, and $T_j$ that three levels $r,r+j,r+2j$ occur. Interchanging A and C leaves the problem unchanged.

| Order | Memory property | Exact $32\Delta$ |
|---|---|---:|
| ABC | No $G_1$ | 0 |
| ABC | $G_1$, no $T_1$ | $2\sqrt2$ |
| ABC | $T_1$ | 4 |
| BAC | Both $G_1$ and $G_2$ | 4 |
| BAC | Missing either gap | 0 |
| ACB | Missing either gap | 0 |
| ACB | Both gaps, no $T_1$ | $2\sqrt2$ |
| ACB | $T_1$, no $T_2$ | $2+\sqrt2$ |
| ACB | $T_1$ and $T_2$ | 4 |

## 2. Proof of the obstruction

A charge-covariant channel has a Kraus decomposition in which each individual matrix shifts the input energy by a fixed amount. To see this, form the positive Choi matrix with entries indexed by output and input. Covariance makes entries between different values of output energy minus input energy vanish. Spectrally decompose each remaining positive block and reshape the vectors into matrices. Completeness gives $\sum_l K_l^\dagger K_l=I$. Conversely such matrices implement a covariant channel by releasing a distinct environment label of compensating energy for each Kraus index. One can add a common initial energy to keep these labels nonnegative.

Covariance preserves each energy difference of a matrix entry. If the persistent system lacks that gap, the entry disappears. The ordered prefix differences for the directed term above are $(-1,+1)$ in ABC, $(+2,+1)$ in BAC and $(-1,-2)$ in ACB. This explains all zero cases.

**The overlapping pair constraint.** A channel receiving a directed chain $J_j=|0\rangle\langle1|+|1\rangle\langle2|$ at levels $r,r+j,r+2j$ cannot preserve its full trace norm of two if $T_j$ fails. No fixed-shift matrix can then support all three inputs. Group the Kraus matrices that support the first edge and those that support the second. These sets are disjoint. Put $p,q$ equal to the total squared norms of the images of the middle input in the two groups. Then $p+q\le1$. The triangle inequality for the output trace norm and Cauchy–Schwarz in each group give

```math
 \|\Phi(J_j)\|_1\le\sqrt p+\sqrt q\le\sqrt2.
```

The endpoint factors are at most one by completeness. [Gap.lean](Gap.lean) formalizes the elementary exclusion and the scalar split bound. When a gap $j$ exists this value is attainable. Use two matrices mapping the two edges to the same low and high output levels, with amplitudes $(1,1/\sqrt2)$ and $(1/\sqrt2,1)$. With a full triple a single isometry preserves the chain.

For a directed term $Z$ added to its adjoint, the probability gap is at most $`\|Z\|_1/32`$ in our normalization. This follows from half the trace norm of the Hermitian difference of the states. Later channels cannot increase the best effect difference because a pulled-back effect is again an effect. Thus the first A channel without $T_1$ caps the score at $2\sqrt2/32$, since the final $J$ contributes a factor of two.

For ACB also inspect the composite channel after A and C. In $J\otimes J$ there is a chain $00\to11\to22$ of spacing two, plus two isolated directed edges $01\to12$ and $10\to21$. With no $T_2$ the chain contributes at most $\sqrt2$, and the isolated edges at most one each. This explains the extra obstruction even for memory $`\{0,1,2\}`$.

## 3. Attaining every bound

Here an arrow refers to a matrix entry $|x\rangle\langle y|$. Two inputs forming an edge can be mapped to an edge of the same directed energy difference by one fixed-shift matrix. Several disjoint edges can each be mapped onto the same edge by separate matrices. Their amplitudes then add. Unused basis directions are sent to a fixed level by separate matrices. This completes a channel without introducing an additional phase resource.

* **ABC.** Keep A on a consecutive triple or compress it to a single edge by the split above. Tensor each surviving edge with $B_2$. Its two endpoints now have energy difference $+1$. Edges are disjoint because they carry different B labels where A would have overlapped. Merge them onto one downward edge. Tensoring with the last $J$ gives two disjoint equal-energy comparisons. Collect the two positive eigenvectors.
* **BAC.** Store B's two relevant levels on an edge of spacing two. Tensor with $J$ from A and merge the two disjoint contributions onto one downward edge of spacing one. Compare with C as before.
* **ACB.** If A was compressed to a single edge, tensoring it with C gives two disjoint edges of spacing two. Merge them. If A was preserved, keep the full chain where possible or use the two-matrix split on the middle of the chain. Align both isolated edges with the first surviving edge. The directed matrix has trace norm equal to the sum of its nonnegative edge coefficients, since its nonzero entries have separate rows and columns. Tensoring with $B_2$ puts that matrix and its adjoint in opposite off-diagonal blocks. Its positive spectral weight is precisely the trace norm of the directed matrix.

The last measurements all preserve total energy. The [replay](order.py) constructs each fixed-shift channel and checks completeness, final invariance and achieved distinguishability on all six orders for 64 spectra. The enumeration checks the constructions. The upper bound is the paper proof.

## 4. Observable consequence

On the same spectrum $`\{0,1,3\}`$ the optimum changes from $1/(8\sqrt2)$ in ABC to $1/8$ in BAC. Enlarging the diameter of a two-level memory while losing its unit gap can make it completely blind. A list of gaps alone also misses the chains needed to handle overlapping alternatives.

A decision above the ABC ceiling, with errors controlled, would falsify the stated contract. It might expose another persistent register, a correlated auxiliary, a revisit or a failure of the stipulated input states. A disappointing decision below the ceiling does not rule out a better allowed reader. This is a prediction about specified preparations and controls in ordinary finite quantum mechanics.
