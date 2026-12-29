# How to check a candidate without assuming its graph

**R373 · Additional proof and limits on inference**

[Paper](Witness.pdf) · [Sign measurements](pairs.py) · [Exact rank code](exact.py) · [Exact report](exact.txt)

## A check on all possible pair terms

The paper's first test measures which matter operators are preserved. Its second check asks what other matter operators could commute with a candidate $H$. For a general fitted $H$ this is a small finite linear system. At count one and count two compute columns $[H,V_i]$ in the full basis of site, hopping and pair energies. Stack the real and imaginary parts. No basis column is removed because the corresponding hopping looks weak or absent in the proposed $H$.

For an illustration, here is an analytic sufficient condition for a connected chain. Take

$$
H=V+\sum_{i=1}^{n-1}\left(t_{i,i+1} L_{i,i+1}
+\overline{t_{i,i+1}}L_{i+1,i}\right),\qquad
V=\sum_i f_i n_i+\sum_{i=1}^{n-1}v_{i,i+1} n_in_{i+1}.
$$

Assume $n\ge5$, all displayed hopping amplitudes nonzero and $v_{ij}^2\ne4|t_{ij}|^2$ on those links. For the candidate this ordering can be discovered from the nonzero hopping entries. It constrains only $H$. Let $Y$ be any Hermitian member of the **all-pairs** space in the paper, with hops $s_{ij}$ and diagonal $D$. The result is

```math
\mathcal C(H)=\mathrm{span}_{\mathbb R}\{I,Q,Q^2,H\}.
```

Suppose the commutator vanishes on counts one and two. Page 5 of the paper extends it to all counts. For $i\ne j$, $t_{ij}=\overline{t_{ji}}$, with absent terms zero. Choose a nonadjacent pair $x,y$. There exists a site $i$ adjacent to one, say $x$, and nonadjacent to the other. For distance greater than two any neighbour of $x$ works. At distance two one may move away from the midpoint on at least one end of the pair.

For the hop $y\to i$ examine the coefficient of $n_x$ in $[H,Y]$. The density interaction contributes $v_{ix}s_{iy}$, and the two-hop contribution through $x$ is $-2 t_{ix}s_{xy}$. There is no contribution from $D$ since $t_{iy}=0$. Similarly consider $y\to x$ with spectator $i$. The two equations are

$$
v_{ix}s_{iy}=2t_{ix}s_{xy},\qquad
v_{ix}s_{xy}=2\overline{t_{ix}}s_{iy}.
$$

The detuning condition forces both to vanish. This excludes every extra hopping term. For two consecutive links, read the coefficient of the intervening occupation in the commutator for a two-step motion. It gives $s_{i,i+1}/t_{i,i+1}=s_{i+1,i+2}/t_{i+1,i+2}$. The common ratio is real by the diagonal entry at the first site on count one. Thus subtracting $\gamma H$ leaves a diagonal operator. Commuting with the live hops forces equal diagonal values at each fixed count, since adjacent exchanges connect the strings. Count one makes all site coefficients equal. Count two then makes all pair energies equal. This is exactly the span of $I,Q,Q^2$. The converse is immediate.

The chain in [the simulation](pairs.txt) meets these hypotheses. Its unrestricted five-site rival has 36 real coefficients. Sixteen directions commute on count one, eight on count two and four on the combined data. Three of those are central. The remaining direction is the original matter law up to scale and those three offsets. A second independent coupling to a site removes that fourth direction. The [integer calculations](exact.txt) repeat these comparisons through seven sites and verify the contrast with the permutation model. The density and field coefficients in the integer code equal 100 times the simulated chain, up to a constant.

## How close is the full coupling to a single rate?

A numerical solution of a homogeneous system always has small directions. To use one as evidence, fix the real probe basis on page 4 and a candidate $X$ of coefficient norm one, orthogonal to $\mathcal Z$. Suppose the calculated commutant has dimension four. Let $s>0$ be the smallest nonzero singular value of

```math
v\longmapsto
\left([X,\sum_i v_i A_i]|_{k=1},[X,\sum_i v_i A_i]|_{k=2}\right),
```

using the sum of squared Hilbert–Schmidt norms in the range. This number is calculated from $X$. Expand $G$ in any Hilbert–Schmidt orthonormal Hermitian basis of apparatus matrices. Define distance using the coefficient norm on matter and Hilbert–Schmidt norm on the apparatus. Projection of each matter coefficient onto the calculated kernel gives a generator of the form (1) with $H=X$. The discarded norm is at most

```math
\frac1s\left(\sum_{k=1,2}\|[G_k,X\otimes I]\|_{\rm HS}^2\right)^{1/2}.
```

Suppose the common positive wait is $t$ and each spectral width times $t$ is at most $\pi$. Assume the prepared state in each tested sector, including the apparatus, has minimum eigenvalue at least $p>0$. The phase estimate of page 14 and the measured quadratic form of page 4 then give

$$
\mathrm{dist}(G,\text{common with }X)
\le \frac{\pi}{2ts}\sqrt{\frac{c^TMc}{p}},
\qquad X=\sum_i c_i A_i.
$$

Here $M$ includes both sectors. The apparent norm uses a specified coordinate choice in a space of possible laws. There is no Euclidean metric on the physical sites. If the apparatus dimension is unknown there may be no justified lower bound on $p$.

For example, with $d$ probes and $N$ independent sign-product samples per setting and schedule on each count, all $6d^2$ means are within $\epsilon=\sqrt{2\log(12d^2/\delta)/N}$ of their expectations except with probability at most $\delta$ by the bounded-variable tail inequality. Symmetrize the estimate. The matrix error is at most $8d\epsilon$ in operator norm. Thus one may use $c^T\widehat M c+8d\epsilon$ as the numerator inside the square root, even for a data-selected unit vector. Add any systematic error separately. This conservative bound can be very large.

## What if the initial state is uninformative?

An experimenter may have no full-rank state of the hidden apparatus. Consider a fixed set of available waits and ideal binary instruments as on page 4. Each unrecorded binary reading is an equal mixture of doing nothing and conjugating by its involution. Assume repeatable copies of the same initial joint state, access to random independent prefixes and no conditioning on their outcomes.

Mix the state obtained after every finite prefix with a distribution giving every prefix positive probability. A geometric length law and independent letters with positive probabilities suffice, with finite mean length. The support of the mixture is exactly the span of all images of the initial support by words of the waits and probe involutions. Indeed a vector has zero quadratic form against the mixture exactly when it is orthogonal to every such image. This span is invariant under each letter. Since every letter is unitary in finite dimension, its restriction is onto the span and its adjoint preserves it as well. If a dimension bound $D$ is known and the starting rank is positive, words through length $D-1$ suffice by stabilization of the nested spans.

Thus the test becomes faithful on the accessible part. At fixed count that part has the form “whole matter sector times a controller subspace”. To see this, commuting with all $Z_i$ makes its projection diagonal in the matter strings. Commuting with the swaps makes the remaining apparatus block identical at every string of that count. For an unaliased wait the support also reduces the generator by spectral calculus.

The accessible apparatus subspaces may differ at counts one and two. For the joint conclusion on page 5 one needs the same apparatus domain and the same generator coefficients there. Independent preparations on different invisible branches cannot certify that. The prefix method cannot reveal an orthogonal inaccessible branch and gives no useful eigenvalue lower bound by itself. For an experiment with only one unrestarted history see the separate [R370 obstruction](../Draft-R370/Histories.md).
