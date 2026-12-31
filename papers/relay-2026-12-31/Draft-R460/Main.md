# Recovering the trace and the source from exchange records

**Daniel John Murray · The Bounded Observer · R460 · Written theorem for review**

[Guide](README.md) · [Formal scope](Formal.md) · [Earlier work](Context.md) · [Tests of the assumptions](Failures.md)

A source can greatly favour one route over another. Why should an observer ever have access to the unbiased trace used in the programme's starting law? Here an exchange experiment removes those weights. It also lets the observer put them back, distinguishing the structure reached from the state that launched the experiment.

The argument begins with complex interference data for finite arrangements of tracks. It assumes no matrix size, trace rule, density matrix, temperature, space or distance. It does assume a specific algebra of experiments, independence, positivity and a form of boundedness. The resulting matrices describe that experimental vocabulary. A derivation of those inputs from an even smaller premise remains a separate question.

## 1. What the observer can compare

A track carries a history $a$ in a unital involutive monoid $M$. Products concatenate histories, right first. The star operation is the adjoint in an interference comparison. It need not be an executable inverse. Coherent finite complex combinations, including off-diagonal comparisons, are part of the data.

On $n$ tracks write $D(a)$ for parallel words and $U_\sigma$ for a routing permutation. Use the convention $U_\sigma$ pulls back a list to $`(x_{\sigma(i)})_i`$. The complex algebra is spanned by $D(a)U_\sigma$ with the following rules.

```math
 D(a)D(b)=D(ab),\quad D(a)^*=D(a^*),\quad
 U_\sigma U_\tau=U_{\tau\sigma},\quad U_\sigma^*=U_{\sigma^{-1}},\quad
 U_\sigma D(a)=D(a\circ\sigma)U_\sigma .
```

An idle track is the identity. Different tracks commute until routed. A swap denotes the permutation itself, including its relative phase in interference with the identity. Randomly deciding whether to swap would supply less information.

The raw tables are linear functionals $F_n$ on these algebras for every finite $n$.

1. They are normalized and positive, $F_n(1)=1$ and $`F_n(X^*X)\ge0`$ for each finite combination $X$. Thus $`F_n(X^*Y)`$ gives the observed comparison. No tracial property is assumed.
2. Consistent embedding and relabelling leave their values unchanged.
3. Experiments on disjoint track sets factor, $F(XY)=F(X)F(Y)$, including when the two experiments contain their own internal permutations.

For $`F(X^*X)>0`$, a filtered preparation has expectation $`F_X(T)=F(X^*TX)/F(X^*X)`$. This can be a ratio computed from raw comparisons. An actual nondestructive filter is an additional laboratory requirement. Distinguish a single output track of $X$. Prepare two copies of the entire history on disjoint sets, swap only the distinguished outputs and record the conditional expectation $q(X)$ of the swap. The untouched tracks are retained in the comparison. The signal is real since the swap is self-adjoint. All track choices are allowed.

**Boundedness hypothesis.** There exists $b>0$ with $q(X)\ge b$ for every successful finite filter and distinguished output. The bound must hold even for rare preparations. A bound on the swap of two unmodified launches alone is insufficient. No value of $b$ is supplied to the reconstruction.

## 2. Statement

Write $P_n=(1/n!)\sum_\sigma\mathrm{sgn}(\sigma)U_\sigma$ for the alternating projection. Let $d$ be the largest $n$ for which some product history $B=D(a)$ has $`F_n(B^*P_n B)>0`$.

**Exchange theorem.** Under 1–3 the following statements are equivalent.

* The self-exchange signals have a common strictly positive lower bound.
* There is a finite last successful alternating size $d$.
* There is a finite-dimensional realization of the entire raw table by a unital star representation $Q$ of the histories and a positive semidefinite matrix $R$ of trace one, with independent copies of $R$ on the tracks. In the pullback convention,

```math
 F_n(D(a)U_\sigma)
 =\mathrm{Tr}\!\left[(\bigotimes_i Q(a_i))\, U_\sigma R^{\otimes n}\right].
```

The least dimension is $d$. The minimum signal is **attained** and equals $1/d$. The representation on the reachable part, including $R$, is unique up to one common unitary change of basis. The source may be singular. The reachable part is the span of $`Q(a)\mathrm{ran}\, R`$ over histories. No count of inaccessible extra dimensions is possible.

A stronger economy follows from the proof. For the direction from boundedness to finite dimension it suffices to lower-bound the self-exchange signal of **one selected output after each successful alternating filter on product histories**. The converse supplies the same optimal bound for all filters.

## 3. From a swap bound to a last successful block

The signed average $P_n$ is a self-adjoint idempotent. On an extra track $z$, coset expansion of the alternating sum gives

```math
 (n+1)P_{n+1}
 =P_n\Big(1-\sum_{i=1}^n S_{iz}\Big)P_n ,
 \qquad S_{iz}=U_{(i\,z)} .
```

Indeed the cosets are represented by the identity and the $n$ transpositions with $z$, and multiplying the signed sum by $P_n$ fixes it. All $P_n S_{iz}P_n$ coincide, by conjugation with a within-block permutation whose two signs cancel.

Take two independently prepared successful blocks with filter $P_nB$. Use the selected track of the second block as $z$ in the identity for the first. The conditional expectation of the left side is nonnegative. On the right it is $1-nq(P_nB)$. Hence $n b\le1$. A one-track success always exists. This proves existence of the finite last size without having assumed matrix dimension.

## 4. A saturated block becomes a reference

Suppose the last size is $d$, and let $P=P_d$. In any larger set of tracks $P_{d+1}$ on any chosen subset vanishes **inside arbitrary comparisons**. For a product history, its projected squared weight is zero by exclusion on that subset and factorization on the rest. Adding a permutation to the history just relabels the subset and product under the expectation. Thus $`F(Y^*P_{d+1}Y)=0`$ for every basis history $Y$. By positivity and Cauchy–Schwarz against any other history, $`F(X^*P_{d+1}Y)=0`$. Extend by linearity. This step would fail if the only exclusion tested were on unmodified launches.

Consequently in every such comparison
$$
 P S_{iz}P=P/d
$$
by the same coset identity, for any outside track $z$. This is the main algebraic step. It also proves that the pair of saturated blocks achieves $q=1/d$.

Fix a successful product $B$ at size $d$, put $`s=F(B^*P B)`$, and use one track of $PB$ as a port. Write $\psi_k$ for the normalized expectation on $k$ such ports, each with its own full independent block. Explicitly, for an experiment $T$ on the selected tracks use

```math
 \psi_k(T)=s^{-k}F\!\left[((PB)^{\otimes k})^* T (PB)^{\otimes k}\right].
```

Here tensor notation denotes disjoint placement. The conditional expectation has positivity, relabelling and disjoint factorization. Ordinary additional tracks may also be present.

Define $w(x)=\psi_1(x)$ and $`W(x)=d\,w(x)`$. To recover the source as well as the journeys we will need one further label.

## 5. A word for an ordinary launch

Freely adjoin a self-adjoint symbol $r$ to $M$. In any single comparison, interpret **each occurrence** of $r$ as a swap of its track with a different fresh, ordinary track. Close all the extra tracks in the original expectation. This is a definition by raw experiments. No physically available gate named after the unknown state is assumed.

There is a positivity issue. Two occurrences, one from the bra and one from the ket, use different external tracks. To justify the rule, replace each symbol on port $i$ by $N^{-1}\sum_{u=1}^N S_{iu}$, using one common external pool disjoint from the blocks. Represent each basis history in a fixed order and take a full positive Gram comparison of any finite list. For a term containing $\ell$ occurrences, the fraction of index assignments with a collision is at most $\ell(\ell-1)/(2N)$. For any fixed pattern of coincidences the expectation is independent of $N$ by consistency and relabelling. There are finitely many patterns, so their values are bounded for this term. Their total collision contribution vanishes.

With distinct external tracks, symbols on different ports commute and the adjoint and permutation rules hold in the expansion, after harmless renaming of the fresh tracks. The Gram limit therefore gives exactly the fresh-occurrence convention on the enlarged monoid. It is positive. Disjoint factorization follows directly using disjoint fresh tracks. We never assume that two finite averages on different ports commute. Evaluating a fixed word by the distinct-track rule uses only finitely many auxiliaries. The limit proves positivity for the family of these values.

## 6. Deriving the programme's trace law

For $k$ selected ports let $p_k(\sigma,a)=\psi_k(D(a)U_\sigma)$, also allowing the enlarged words. If $\sigma$ fixes a port, remove that port and multiply the remaining comparison by $w$ of its word. Otherwise remove port 0 from its cycle. Let $j$ be its predecessor, $\sigma(j)=0$. Then

```math
 d\,p_k(\sigma,a)=p_{k-1}(\sigma',a'),\qquad
 a'_j=a_j a_0 .
```

Here $\sigma'$ skips 0 in the cycle and all other surviving words are retained. To see this, write $U_\sigma=S_{0j}U_{\sigma'}$ with $\sigma'$ extended to fix 0. Move the whole word on 0 through the swap onto $j$ on its right, keeping the auxiliary labels. No remaining factor apart from the swap touches block 0. Its sandwich between the two signed projections can be replaced by $P/d$. The unused block cancels against its normalization. This also explains why mere invariance under renaming would be too weak.

Induction on $k$ now gives
$$
 d^k p_k(\sigma,a)=\mathrm{side}(W,\sigma,a).
$$
The right side multiplies one $W$ per cycle, with the words joined in cycle order starting at the largest index as in [Patterns.lean](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Patterns.lean). This derivation supplies the product-of-loops rule. It was not assumed for the original table.

A positive Gram comparison of histories $D(a_i)U_{\sigma_i}$ on these ports, scaled by $d^k$, is exactly the [One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) for $W$. Indeed the relative permutation is $\sigma_j\sigma_i^{-1}$ and the new labels are $`(a_i^*a_j)\circ\sigma_i^{-1}`$. Apply the programme's checked representation theorem. There is a unital star representation $Q$ with $`W(x)=\mathrm{Tr}\,Q(x)`$. Its size is $W(1)=d$. In particular $W$ is tracial. Up to this invocation no finite matrix model for the raw table was used.

## 7. Returning to the original experiment

Let $R=Q(r)$, which is Hermitian. Use $k$ ordinary tracks outside the $k$ blocks, and let $S$ swap each ordinary track with its corresponding port. For any original $k$-track history $T$,
$$
 \psi_k(T_{\rm port} S)
 =\psi_k(S T_{\rm ordinary})
 =d^{-k}F_k(T).
$$
Each of the $k$ block sandwiches gives $1/d$, independently. For $T=D(a)U_\sigma$ on the left, the product of swaps is one $r$ on every port, with auxiliary tracks renamed when moved through the permutation. By section 6,

```math
 F_k(T)=\mathrm{side}(\mathrm{Tr},\sigma,(Q(a_i)R)_i).
```

Expanding by indices gives the trace formula in section 2. Trace normalization gives $`\mathrm{Tr}\,R=1`$. For every $k$ the elementary symmetric coefficient of the eigenvalues of $R$ satisfies
$$
 [t^k]\det(I+tR)= F_k(P_k)\ge0 .
$$
Indeed the signed sum of products of cycle traces divided by $k!$ is this coefficient, as proved for matrices in [OneLoop.lean](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/OneLoop.lean). The constant coefficient is one. A negative eigenvalue would give a positive real root of the determinant polynomial. Thus $R\ge0$, even though a swap can have negative outcomes. This recovers the unknown source from the same observations as the journeys.

## 8. Converse, minimality and uniqueness

Start with any finite realization as in section 2. Every filtered experiment gives an ordinary reduced density $L$ on the selected output. Two independently filtered blocks have self-exchange $\mathrm{Tr}(L^2)$ by contracting the swap. In dimension $D$, Cauchy–Schwarz gives $\mathrm{Tr}(L^2)\ge1/D$. Thus the first condition follows.

Let $`\mathcal K=\mathrm{span}\{Q(a)v:a\in M,\ v\in\mathrm{ran}\,R\}`$. This space reduces the histories because their adjoints are included. It carries the whole experiment. For product histories, the alternating weight is a positive weighted sum of squared norms of alternating products of vectors $Q(a_i)v_i$, with $v_i$ in a spectral basis for the nonzero eigenvalues of $R$. Such an alternating product is nonzero exactly when the chosen vectors are linearly independent, by its Gram determinant. The largest successful size is therefore exactly $\dim\mathcal K$. Restricting to $\mathcal K$ proves the sharp lower bound $1/d$ for every signal. Section 4 attains it.

On that smallest space a successful signed preparation at size $d$ has the one-dimensional alternating range. Its selected slot is maximally mixed, since the range is preserved by applying any common unitary and the marginal therefore commutes with every unitary. Closing a fresh ordinary track against a swap inserts $R$ on the port by direct index contraction. Consequently every minimal realization gives the same ordinary traces $W$ on **all** enlarged words, including $r$. The kernel's [uniqueness theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean) intertwines the representations by a single unitary, also intertwining the sources. This completes the equivalence.

## 9. What the observer can and cannot infer

For a finite generator alphabet and exact comparison oracle, the dimension can be found without an externally known cutoff. Form a mixture of the launches transformed by every word of length at most $j$, including the empty word and adjoint letters. Use their unnormalized positive weights and divide by the total mass. Compute its rank by signed comparisons of independent copies, expanding the mixture linearly. For a positive matrix these values are strictly positive through its rank and zero at the next size. The support at step $j+1$ is the span of the old support and all one-letter images. The **first equality** of successive ranks therefore certifies closure. This finite stopping rule uses the preceding theorem and exact zeros. It does not test the boundedness hypothesis itself in a finite experiment.

In a realized model, representative matrices can also be obtained from $W$ by the Gram matrix of words on the enlarged alphabet with entries $`W(u^*v)`$. A span plateau under multiplication closes that algebra in at most $d^2$ independent directions. Its regular representation is generally larger than the physical one. Decompose the algebra into matrix summands and give each simple representation the multiplicity $W(e)$ of a minimal projection $e$ in that summand. The marked word supplies $R$. No orthogonal coordinate system in ambient space is used here.

An operational cost remains. Full comparison data are stronger than counts from a fixed probe. The [passive comparison](Multiport.md) and [closed clock construction](Clock.md) give restricted physical routes. The [negative examples](Failures.md) show exactly where a finite observer can still be fooled. Nothing here fixes particle species, the Hamiltonian of nature or the reason a particular observer has access to these exchanges.
