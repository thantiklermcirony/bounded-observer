# When a mark can be read again

**R525 · A short test in the return weights of the One Law**  
[Guide](README.md) · [Formal proof](Mark.lean) · [Errors and hidden resets](Stability.md)

A number that can be copied is useful. To use it as the result of a complete measurement, a reader needs to know whether the alternatives overlap, omit something, or hide a reset. Here we give one criterion for a finite family of proposed marks. It requires no ambient space, preferred basis or probability assignment to individual marks.

## 1. Three totals

Use the [founding One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) for paths with associative composition, identity, reversal and complex return weights. Positivity for mixtures of exchanged journeys implies a finite representation $Q$ with $`Q(b^*)=Q(b)^\dagger`$ and $`W(b)=\mathrm{tr}\,Q(b)`$. Take $n=W(1)$, the derived size. Write $`m(b)=W(bb^*)`$ and choose a finite family $b_i$. Measure or specify these weights on short paths.

```math
L=\sum_i m(b_i),\qquad R=\sum_i m(b_i b_i),\qquad
H=\sum_{i,j}m(b_i b_j^*).
```

$L$ counts single marks, $R$ repeats the same mark and $H$ includes every pair with the earlier mark reversed. The order of signs in $H$ matters. Define the discrepancy

$$
\Gamma=2H+n-2L-R.
$$

**Theorem.** It is always nonnegative. It vanishes precisely when these marks in the finite representation are unitary operations within mutually orthogonal sectors covering the space, each zero elsewhere. Zero sectors are allowed. Without extra constraints a rotation inside a sector is invisible to the repeat check.

## 2. No cancellation of the three possible faults

Let $X_i=Q(b_i)$, $E_i=X_i^\dagger X_i$, $F_i=X_i X_i^\dagger$ and $S=\sum_i E_i$. Using the squared Frobenius norm,

```math
\boxed{
\Gamma=\|S-I\|_F^2+
\frac12\sum_i\|E_i-F_i\|_F^2+
\sum_{i\ne j}\|X_i X_j^\dagger\|_F^2 .}
```

Cyclicity gives $`H=\mathrm{tr}\,S^2`$ and $`L=\mathrm{tr}\,S`$. Hence $H-2L+n$ gives the first square. The diagonal part of $H$ differs from $R$ by the middle sum since $`\mathrm{tr}\,E_i^2=\mathrm{tr}\,F_i^2`$ and $`\mathrm{tr}\,E_i F_i=\|X_i^2\|_F^2`$. All remaining terms are the displayed cross terms.

At zero discrepancy we have $S=I$, $E_i=F_i$ and $X_i X_j^\dagger=0$ for distinct labels. Thus $E_i E_j=0$ for distinct labels and $E_i^2=E_i S=E_i$. A matrix with both products equal to the same projector acts unitarily on that sector and vanishes off it. Conversely these sectors give $L=R=H=n$. In particular **one scalar equality certifies exact normalization in either direction**, provided the finite representation and access to the specified weights are warranted.

## 3. From the founding statement to any number of replies

If the reader follows mark $b_i$ after a chosen reversible step $u_i$ with $`u_i u_i^*=1`$, define $k_i=b_i u_i$. Then $\sum_i Q(k_i)Q(k_i)^\dagger=I$. Supply another pair of marks for a launch decision that passes the same test. Use its positive branch $r$. For every length $T$, writing $K_w=k_{w_T}\ldots k_{w_1}$,

```math
\sum_{|w|=T}W(K_w r r^* K_w^*)\le W(1).
```

[Mark.bound](Mark.lean) connects the founding statement, the short test, and the earlier R524 [return inequality](Returns.lean). The proof obtains the two sums of products from the test and applies the existing recursion. [Echo](Echo.lean) and [Balance](Balance.lean) prove the matrix identities it needs. The sector interpretation above is a written deduction. One family of successful actions at the leaves should not be confused with a single complete incoming measurement. The bound uses the outgoing sum.

When physical probabilities have been related to weights for a calibrated preparation this constrains response rates. [Feedback](Feedback.md) shows how the causal position of the observer then matters.

## 4. How forward agreement can be misleading

Consider the two-dimensional matrix

```math
X=\begin{pmatrix}1&1\\0&0\end{pmatrix}.
```

It repeats exactly since $X^2=X$. The trace weights of all forward records measured by $m(X^k)$ equal two, just like the identity. But $H=4$ for this single mark, while $n=L=R=2$. The discrepancy is four. This mark cannot be a normalized single-outcome operation, which is precisely what the reversed check reveals. Replicate the example on disjoint blocks to give multiple repeatable labels with the same forward masses as honest projections. A measurement of every **bare** trace, including $W(X)$, would be more informative than the forward masses in this counterexample.

For a family already known to satisfy $S=I$, the discrepancy simplifies to $n-R$, the total weight of mismatches on two readings. The operational meaning of that weight with a uniform reference and the sharp finite-error consequences are in [Stability](Stability.md). Multiple hidden operators under the same displayed label invalidate a one-matrix description of that label.

## 5. What is still assumed?

The reversed mark is an algebraic adjoint. Whether an apparatus can implement it or determine the required scalar by interference is an independent physical question. Familiar input completeness can itself be tested algebraically using $H-2L+n=0$. This weaker test allows general filters with no repeatability. For filters implemented by a larger reversible device, it is the **output flags** that repeat. Identifying filters with already sharp projectors would make the later probability construction circular.

The finite pure-instrument result has precedents in [Buscemi, D’Ariano and Perinotti](https://arxiv.org/abs/quant-ph/0310041). This note casts the criterion in the original return weights before assuming instrument completeness, connects it to the all-length bound, and keeps the physical interpretation of the weights separate. The One Law constrains permitted mathematics. It does not promise that every needed operation is available.
