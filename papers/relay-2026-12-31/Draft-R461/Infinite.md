# What changes if the supply can always be extended?

**Daniel John Murray · The Bounded Observer · R461 · Written corollary**

[Finite assumptions](Main.md) · [Costs](Width.md) · [Exact errors](Rare.md)

Keep the bounded vocabulary and a consistent permutation-invariant law on every finite width. This is an additional premise. The supply can always be enlarged without changing any of the earlier tables. For any integer $d\ge1$ the following are equivalent.

1. The alternating projection on $d+1$ tracks vanishes after all product histories.
2. One probability mixture of independent identical matrix preparations of dimension at most $d$ represents the entire law.
3. Every randomized comparison up to width $d$ per block has signal at least $1/d$ whenever defined.

For 1 to 2, take any finite list of tests involving at most $k$ slots. Apply [Rare](Rare.md) at width $N$ tending to infinity. For fixed $k,d$ the distance to mixtures of product powers tends to zero. This limit also follows from the older [Christandl, König, Mitchison and Renner finite bound](https://arxiv.org/abs/quant-ph/0602130) in the retained components. Every candidate product-power mixture is defined at all widths. The compactness argument of Main, now with just a one-carrier density per component, gives one exact mixture for all tests. The implication 2 to 3 is the purity calculation. The proof in [Width](Width.md) gives 3 to 1 directly.

If $d$ is the last successful signed size, the same comparison family has **minimum** $1/d$. Take a successful product history followed by alternation on $d$ slots. In each component with success the output is on the one-dimensional top exterior power in exactly $d$ levels. Its single-port reduction is maximally mixed. Positive mean success implies positive mean squared success. Two independent launches in each component therefore attain the floor even if the preparer has common hidden information. This argument would fail if that component were present only once in a finite box.

## A finite exact independence check given extendibility and the ceiling

Assume finitely many generating histories and their adjoints. One can distinguish a single response table from a mixture of different response tables using finitely many disjoint covariances. No physical choice of basis or minimal model is required. This statement concerns equality of all observable responses. Observationally identical preparations cannot be separated by this test.

Form a list of one-cycle diagrams of lengths 1 through $L=2d^2$, with a local word of length at most $L-1$ in each position, including the empty word. A one-cycle diagram is the product of the local words followed by a cyclic permutation of their tracks. For every listed diagram $X$, compare it with its adjoint on a disjoint translate, and calculate

```math
 F(X^*X')-|F(X)|^2 .
```

Here $X'$ is the translated copy of $X$. This is exactly the expectation of $|F_\theta(X)-F(X)|^2$ over the components $\theta$. If every value is zero the entire table factors across disjoint blocks. Conversely factorization gives these zeros.

To prove sufficiency, all listed values are common on one set of full measure. Take any two components in that set, of dimensions $g,h\le d$. Their paired matrices live in $M_g\oplus M_h$ of vector dimension at most $L$. First the span of paired local words is already reached by length $L-1$. The span starts with the identity, and if it ever stops growing it is invariant under appending any generator. Hence agreement on the list allows arbitrary word lengths on the listed cycles by multilinearity.

Now a cycle evaluates to the trace of a product of matrices $\rho A$ in cyclic order, where $A$ is the local word matrix and $\rho$ the component density. Consider paired products of these factors of **positive** length. Their spans stabilize by length $L$, since equality of consecutive spans persists under right multiplication and the first span has dimension at least one. The trace difference is linear on the direct sum, so agreement through $L$ proves agreement at all lengths. Every permutation is a product of disjoint cycles and product preparations factor over them. The diagrams span the dense history algebra. Thus both components agree on every test, proving factorization of the mixture.

This certificate can be enormous. Approximate agreement on its entries gives concentration on those entries by the variance identity. Extending a numerical tolerance to arbitrarily long unseen words would require control of the conditioning of the paired spans. No such guarantee is claimed.
