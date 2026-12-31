# What has to change to remove the penalty?

**Daniel John Murray · Bounded Observer R456 · 30 December 2026 · Written proof for review**

[Main theorem](Main.md) · [Two-colour case](Edges.md) · [Constructions](Build.md) · [Graph checks](colour.py) · [Output](colour.txt)

The bipartite graph theorem leaves an obvious question. Could adding a few odd cycles restore the simultaneous minima? There is a restriction that can be stated without distances, directions or coordinates.

## 1 · Any bounded number of colours leaves a gap

Suppose the one-site and two-site storage terms admit a proper colouring of the site graph with at most $r$ colours. Pad with empty colours so $r\ge2$ is even. Let all site dimensions be at most $q$. Put
$$
 x>0,\qquad (r-1)x(1+x)=(x+1/(q+1))^2,\qquad
 c_r=x/(1+x).
$$
The equation reduces to a quadratic with nonnegative quadratic coefficient, strictly positive linear coefficient and negative constant. It has exactly one positive solution. At $r=2$ this is $x=1/(q^2-1)$. Increasing $r$ decreases the root. For fixed $q$ we have $c_r$ of order $1/r$.

Assign a random number $t$ to each colour. Use a uniform random permutation of $r/2$ copies each of $-x+v$ and $-x-v$, where $v=x+1/(q+1)$. Both numbers belong to $[-1/(q-1),1/(q+1)]$ by the root bound. Each has expectation $-x$ under assignment. Two different colours have expected product $x^2-v^2/(r-1)=-x$ since the centred signs sum to zero.

Apply the global transpose to a chosen state. At every site apply the map
$$
 X\mapsto tX^{\mathsf T}+(1-t)\mathrm{tr}(X)I/d_i
$$
with the assigned colour parameter. The two endpoints are precisely the completely positive maps in [Edges](Edges.md). Every intermediate channel is a convex combination. Average over the colour assignments. Decompose any single or pair observable into its scalar, one-site traceless and two-site traceless components. The transposes cancel on the state and all nonscalar terms in the allowed supports acquire the same factor $-x$. Thus for every allowed $H_B$ the new expectation is $(1+x)\mu-x\langle H_B\rangle$.

Starting with the maximizing state and using the minimum possible energy gives $\mu-\lambda_{\min}\ge c_r w$. Negate $H_B$ for the other end. Section 5 of Main and the [finite probability test](Reject.md) apply with $c=c_r$. This estimate is sharp for $r=2$. No best constant is asserted for more colours.

## 2 · Robustness to a small exceptional region

Suppose one can remove sites $S$ of total contact $\sum_{i\in S} b_i=o(N)$ and colour the remaining induced graph with boundedly many colours. Replace $H_B$ by its normalized partial trace over those sites with identities restored. At most $2\sum_{i\in S}b_i$ of operator norm is lost, by the telescoping estimate in Main. The mean is unchanged and each spectral endpoint moves by at most this norm. Terms crossing the removed region become one-site or scalar terms. The same positive bound on the endpoint fractions survives up to $o(N)$ in energy for extensive width. An analogous argument works if an operator of norm $o(N)$ can be subtracted to give a bounded-colour Hamiltonian.

Hence at bounded site size and bounded contact, **meeting both the minimum memory and the unrestricted width rate for a nonzero gain rules out every such decomposition**. With bounded maximum degree greedy colouring already suffices. A few unusual links or one small densely connected patch cannot cure the shortfall. The conclusion is conditional on the pair-support and resource assumptions. It gives no inference of spatial dimensionality.

## 3 · The number of colours matters at the correct order

On $r$ qubits with all pairs available and $r$ even, use $H=(\sum_i Z_i)^2$. Its minimum, normalized trace and maximum are $0,r,r^2$. Thus the smaller endpoint distance divided by width is $1/r$. No general lower bound for all $r$-colourable graphs can decay more slowly in order. [Build](Build.md) uses the same collective energy to store records with bounded site contacts when the block size grows.

## 4 · Higher-body interactions

For a fixed bound on the number of neighbours of each site, even terms supported on many sites can be handled if their support graph is colourable with boundedly many colours. Join every two sites appearing in any one term. Given a proper $r$-colouring of that graph, toss an independent coin for each colour with probability $q^{-2}$ of identity. On a failure apply to every site of that colour the depolarizing map with traceless multiplier $-1/(q^2-1)$. This map is completely positive for dimensions at most $q$ since its Choi matrix is positive on the maximally entangled ray and its orthogonal complement. On success apply identity. The colour average on any one site is complete depolarization. Every support has distinct colours, so its averaged marginal is uniform.

The all-identity assignment occurs with probability $q^{-2r}$. Applying the mixture to a maximizing state gives $\mu\ge q^{-2r}\lambda_{\max}+(1-q^{-2r})\lambda_{\min}$ and similarly at the other end. This bound is weak but strictly positive at fixed $q,r$. It applies to bounded-range patterns on a line without assuming a particular arrangement of interaction strengths.
