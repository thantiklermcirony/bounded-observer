# Can a reader remove the route from the final signal?

**R560 · Endpoint readout theorem · Hand proof for review**

[The earlier result](Observer.md) tests one distance. Here the reader can choose how to decode the signal. It can even calibrate its decoder to the actual matrices in each configuration. There is still a limit.

## Precisely what is allowed

The reader receives only the final product of return operators, up to an overall phase. It can apply any map defined on the entire projective unitary group $PU(q)$ to a fixed compact metric output, with a common bound on sensitivity to small changes of the input. For example, a family of maps with a common Lipschitz bound suffices. More generally assume equicontinuity in operator norm across all calibrations. The map is fixed for all words on a given configuration and does not receive the route, tally, timing or an auxiliary travel log. Assume measurable choices. These limits on the readout matter.

Work in the [fixed-record microscopic limit](Microscopic.md), $q\ge3$, with a fixed finite stack or the small growing heights allowed there. For a deterministic radius $R(\beta)$ define

* $E_\beta$ as the largest output distance between words of length at most $R$ with equal signed tallies.
* $D_\beta$ as the largest output distance of any such word from idle.

**Claim.** If $E_\beta$ goes to zero in probability, so does $D_\beta$. No uniformly stable phase-insensitive decoder of the final operator alone can preserve even one distinction with nonvanishing probability while erasing all order effects on the same range. This applies even if the operator contains more information than a single physical measurement would reveal.

## 1. Which motions can the four matrices generate?

Write $\epsilon=\beta^{-1/4}$. After choosing door 5 as reference and dropping scalar phases, each link is $\exp(\epsilon A_i)$ with traceless anti-Hermitian $A_i=iY_i$ and $A_5=0$. The joint limit of the four rescaled matrices has density positive on the entire traceless space.

Almost surely $A_1,A_2$ generate the real Lie algebra $\mathfrak{su}(q)$. To see this, diagonalize $Y_1$. Except on a zero-measure set it has distinct eigenvalues and distinct squared gaps between unordered pairs. In that basis every off-diagonal entry of $Y_2$ is nonzero almost surely by absolute continuity. On each real two-dimensional off-diagonal plane, the square of the commutator map with $A_1$ acts by the negative squared gap. It vanishes on the diagonal. Polynomial interpolation isolates a nonzero vector in each plane from $A_2$. One more commutator gives an independent vector there. Brackets within each plane give the diagonal differences. These span all traceless directions.

Append the tally as a separate **mathematical coordinate** in $SU(q)\times\mathbb R^4$. It is for analysis only. The reader is not given this coordinate. Use generators $X_i=(A_i,e_i)$, $X_5=0$. Their Lie algebra projects onto $\mathfrak{su}(q)$. All brackets have zero tally, and their span contains $`\mathfrak{su}(q)\times\{0\}`$ since the commutator algebra of $\mathfrak{su}(q)$ is itself. Subtracting the first coordinates of the generators leaves all four tally directions. Thus the full product Lie algebra is generated.

## 2. Small changes at zero tally

Continuous moves have generators $X_i-X_j$ with time $t$ and cost $|t|$. The reversed move implements negative time. For every $\eta>0$ their finite products of total cost less than $\eta$ fill a neighborhood of the identity of the product group.

Here is a direct proof of the local assertion. For arbitrarily small $\delta>0$, span all $`\mathrm{Ad}_g X_i`$ with $g$ a product of cost less than $\delta$. This finite-dimensional linear subspace is closed. Differentiating the conjugations at zero, including repeated mixed derivatives of products, gives all nested commutators of the $X_i$. The span is therefore the full algebra. Choose a basis of $p=q^2-1+4$ such conjugates with $\delta<\eta/(4p)$. The product of $g_a\exp(t_a X_{i_a})g_a^{-1}$ for these basis elements has an invertible derivative at all $t_a=0$. The inverse function theorem gives an open neighborhood with total cost below $\eta$. In particular one can move to any sufficiently close operator **without changing the tally**.

## 3. Why the discrete words inherit the obstruction

Take a deterministic sequence of configurations whose rescaled matrices converge to a generating quadruple. Take a subsequence on which $\epsilon R\to T\in[0,\infty]$, and the decoders converge uniformly to $f$ by compactness and equicontinuity. Suppose the equal-tally errors go to zero.

If $T=0$, the telescoping estimate in [Observer](Observer.md) and equicontinuity finish the proof. Otherwise consider any two finite continuous words of costs strictly below $T$ and with equal tally. Approximate each segment of duration $t$ by $\lfloor|t|/\epsilon\rfloor$ returns of the appropriate orientation. One discrete return through $i$ and back through $j$ is $\exp(\epsilon A_i)\exp(-\epsilon A_j)$ up to phase. The product formula gives the required continuous limit. The two rounded integer tallies differ by only a bounded number of steps because the original words have finitely many segments. Use returns through the reference door to correct the difference exactly. The extra scaled cost and change in the phase-stripped endpoint vanish. The strict slack allows the correction. It follows that $f$ agrees on the two continuous operator endpoints.

Take any continuous word of cost $`C<T`$. Traverse it by prefixes. From each prefix one can append a sufficiently small zero-tally adjustment with cost below the remaining slack. Section 2 lets this adjustment reach all nearby operator endpoints, with the prefix tally unchanged. Consequently $f$ is locally constant along the prefix path and agrees with its idle value along the whole path. When $T=\infty$ all of $SU(q)$ is reached, since the attainable subgroup contains a neighborhood and the group is connected.

For $`0<T<\infty`$, this also controls words that change with $\beta$ and have unboundedly many segments. Truncate each to scaled length at most $T-\eta$ for $`0<\eta<T`$. Removing the suffix changes its operator by at most $O(\eta+|\epsilon R-T|+\epsilon)$ after choosing phases. Replace each retained return by the continuous flow of the limiting generator difference for time $\epsilon$. The total error is $`O(T(\epsilon+\max_i\|A_i^{(\beta)}-A_i\|))`$ by telescoping and the second-order error per step. Every resulting finite product has cost strictly below $T$. Uniform convergence and equicontinuity, followed by $\eta\downarrow0$, now bound the maximum output displacement by a quantity tending to zero.

## 4. Back to probability and to the physical question

If the probabilistic conclusion failed, some positive fraction of configurations along a subsequence would have output displacement above a fixed positive level while the equal-tally errors tend to zero. Generation is an open full-measure condition, witnessed by finitely many independent brackets at each generating tuple. Choose a bounded open subset of arbitrarily high limiting probability with compact closure inside the generating set. Weak convergence makes the excluded fraction smaller than the positive fraction of counterexamples eventually. Select one such configuration per index with vanishing equal-tally error and take converging subsequences of the matrices, scaled radii and decoders. Section 3 gives a contradiction.

This closes one possible escape from the short-score failure. Merely processing the last matrix more cleverly, at fixed resolution, cannot recover a nonconstant route-independent position. An extra persistent register, access to intermediate events, a coherent external reference, nonuniform sensitivity, different dynamics or growth in $q$ changes the problem. A proposed rescue should identify the carrier, how it is updated, how it is read, and its resource cost. A coordinate appended in a proof does not pay for a physical memory.
