# When do return readings imply a network?

**Daniel John Murray · Bounded Observer · R351 companion · 29 December 2026 · Research draft**

[Paper](Recognize.pdf) · [Reconstruction](Map.pdf) · [Exact examples](recognize.py) · [Checks](Checks.md)

## 1. A representation test without supplied endpoints

The earlier reconstruction assumes that each controllable bond joins two sites. Can the data decide whether such a description is possible in the first place?

Take $m\ge1$ named, mutually orthogonal launch addresses coupled to an unobserved finite sector. Allow an arbitrary complex matrix $D$ with $m$ nonzero rows. The Hamiltonian is

```math
H=\begin{pmatrix}0&D\\D^\ast&0\end{pmatrix}.
```

Launch at any address and read its return probability. Each control scales its own row $f$ by $\sqrt{1+h_f}$, with unknown repeatable $h_f>0$. Allow single controls, including at launch, and pairs acting independently. Use calibrated probabilities and a common linear time scale.

**Theorem.** Exact Taylor coefficients at zero through order $2m$ decide whether the apparatus admits an ordinary weighted simple graph description. Here that means a Gram matrix of oriented incidence rows scaled by positive weights, up to phases of the named rows. If it exists, the data determine the graph without isolated vertices, up to renaming, and the weights in the chosen units.

The order is sharp in the worst case for $m\ge4$, even allowing arbitrary static row scalings. The conclusion concerns a representation of all these observations. It does not identify a unique hidden basis or derive the block law itself.

## 2. From a probability to three tests

Set $G=DD^\ast$. Odd powers of $H$ have zero diagonal. The amplitude at any named address is real and begins at one. Its power series is the unique square root of the measured probability with constant coefficient one. Thus order $2j$ supplies the moment $`M_j(e)=(G^j)_{ee}`$ by multiplying the amplitude coefficient by $(-1)^j(2j)!$. Apply this separately at every setting.

Define $w_e=G_{ee}/2$. Loading the launch itself multiplies its first moment by $1+h_e$, so this factor is known. Denote a difference between loaded and unloaded readings at $f$ by $\Delta_f$. For distinct marks,

```math
\begin{aligned}
\Delta_f M_2(e)&=h_f |G_{ef}|^2,\\
\Delta_f\Delta_g M_3(e)&=2h_f h_g\,\mathrm{Re}(G_{ef}G_{fg}G_{ge}).
\end{aligned}
```

These follow by expanding the closed products. The mixed difference keeps just the two orders of visiting both marks. For $m<3$ no triple is needed.

Normalize $A_{ef}=G_{ef}/\sqrt{w_e w_f}$. The diagonal is two. The measured quantities give all off-diagonal magnitudes and real parts of all normalized triangle products. They also give the rank of $G$. Indeed summing the unloaded moments over $e$ gives the first $m$ power sums of its eigenvalues. Newton identities recover the characteristic polynomial and its zero multiplicity.

The three tests are therefore available from return probabilities. No external comparison of two wave phases is required. The analytic extraction is exact. Estimation from a finite noisy sample is a separate inverse problem.

## 3. Test the candidate before trusting it

**Test one.** Every off-diagonal magnitude $|A_{ef}|$ must be zero or one. Declare two names neighbours if the magnitude is one. A simple incidence row refers to two distinct endpoints, and different rows meet at most once. These are necessary restrictions.

**Test two.** At each name $e$, group its neighbours by their common end with $e$. If there is a neighbour $f$, assign every other neighbour $g$ to its side exactly when the measured real triple product is $+1$. Put the rest on the other side. Add $e$ to each side. If there are no neighbours make two separate singleton lists.

Merge equal lists with two or more entries. Keep singleton occurrences distinct. Regard the resulting lists as proposed vertices. Verify that each name now occurs at exactly two different vertices and no two names have the same two ends. Verify every contact and every real triple product against the resulting graph. The required values are $+1$ for a star, $-1$ for a triangle and zero if any pair is disjoint. Reject any discrepancy.

For genuine incidence this reproduces the endpoints since two distinct bonds cannot share both ends. Thus choosing a reference neighbour cannot cause rejection of any valid graph. Rechecking all relationships prevents a local grouping from silently imposing a global answer.

**Test three.** Let $v$ be the number of reconstructed sites and $c$ the number of connected components. Require $`\mathrm{rank}\,G=v-c`$. A genuine incidence operator kills exactly the site vectors constant on each component. Weighting rows by nonzero scalars preserves that rank.

These tests are necessary. The next step explains why together they suffice even for complex couplings.

## 4. From local phases to a single incidence matrix

At a proposed vertex $s$ choose one incident edge $r$. Give each incident edge $e$ a complex number $z_{es}$ of modulus one by setting $z_{rs}=1$ and $z_{es}=A_{er}$ for $e\ne r$. For two incident edges $e,f$ other than the reference, the triangle of overlaps on $e,r,f$ has modulus one and real part one. It equals one. Consequently

$$
z_{es}\overline{z_{fs}}=A_{ef}\quad(e\ne f).
$$

Make a matrix $Z$ from these endpoint numbers with zeros elsewhere. Two different edges meet at most once. Each row has two unit entries, so $ZZ^\ast=A$ exactly.

In each connected component a vector in the kernel of $Z$ obeys $z_{es}x_s=-z_{et}x_t$ along every edge $e=st$. One site's value determines every other value. Each component contributes at most one kernel dimension. Since $`\mathrm{rank}\,Z=\mathrm{rank}\,G=v-c`$, all components must contribute one. Choose a vector nonzero on each component and rescale there so all entries have unit modulus.

Multiplying columns by these phases makes each row's two entries opposite. A phase per row now makes them $+1,-1$. Restoring the factors $\sqrt{w_e}$ gives the claimed graph representation. These operations do not change any named return probability under the stated controls.

Equality of row Gram matrices gives an isometry of their row spans by sending corresponding rows to one another. All relations are preserved because the squared norm of each combination agrees. Unused hidden dimensions may be added or removed. The representation thus predicts the same responses for every subsequent static scaling, far beyond the fitted Taylor orders.

## 5. A loop that hides its last piece of evidence

Take an ordinary cycle of $m\ge4$ bonds with rows $e_i-e_{i+1}$ in a site basis, indices taken cyclically. In the last row replace the term $-e_1$ by $-e^{i\varphi}e_1$ for a nontrivial phase. All pair magnitudes and all real triple products on distinct names are unchanged. The reconstruction in Section 3 proposes exactly the same cycle.

The original rows have rank $m-1$. In the altered cycle the kernel equations force all entries equal and the last equation forces that common value to vanish. The rank is $m$. An ordinary graph representation is impossible.

**Why all earlier coefficients agree.** A diagonal entry of $G^j$ is a sum over closed walks on the cycle of bond names with stays allowed. For $`j<m`$ no walk can wind around the cycle. Traversals of the altered contact cancel with reverse traversals. Multiplying rows by arbitrary fixed positive factors changes the scalar weights of the walks equally in both systems.

At length $m$ just two walks wind from any given starting name. For unit weights the changed moment minus the original is $2(-1)^m(\cos\varphi-1)$. Squaring the real amplitude therefore gives

```math
p_{\rm altered}(t)-p_{\rm ordinary}(t)
=\frac{4(\cos\varphi-1)}{(2m)!}\,t^{2m}+O(t^{2m+2}).
```

For general positive row factors the leading coefficient gains the product of their squares. This proves the worst-case lower bound for Taylor order. It is not a bound on the number of samples or a waiting time. A difference of high order can still be nonzero at every sufficiently small positive time.

## 6. The first loop that carries a phase

A sharper statement explains why some graphs require much less evidence. Suppose the two local tests pass. Use Section 4 to write each endpoint coefficient as an ordinary incidence sign times a unit phase, with a common factor $\sqrt{w_e}$ for row $e$. The phase of traversal on an edge is the ratio of its two endpoint phases. Traversing backwards inverts it. Write $e^{i\varphi_C}$ for the product around a simple cycle $C$.

Let $r$ be the shortest length of a simple cycle with product different from one. Every diagonal moment below $r$ agrees with its ordinary counterpart under every static positive load. Indeed a cyclic word of adjacent bond names induces a closed site walk. At each bond take the route between the vertices used by its preceding and following contacts. A repeated name contributes a diagonal factor and can be collapsed. A contact using the same vertex twice contributes no phase. The walk has length at most the word length.

Split that walk at repeated vertices and remove backtracks. A nontrivial phase requires at least $r$ steps. At length exactly $r$ each contributing walk must therefore be one simple cycle. Write $G_0$ for the ordinary graph Gram. Summing over starting names and both directions gives

```math
(-1)^r\big(\mathrm{tr}\,G^r-\mathrm{tr}\,G_0^r\big)
=2r\sum_{|C|=r}(\cos\varphi_C-1)\prod_{e\in C}w_e<0 .
```

Each undirected cycle appears once in the sum. The sign $(-1)^r$ comes from crossing the two opposite incidence entries of each edge. All nonzero contributions have the same sign. Thus the first discrepancy cannot cancel, even when several cycles have the same length.

## 7. A stopping rule for a given network

Once the candidate is known, choose a spanning tree in each connected component. Fix a vertex phase at a root and propagate it along tree edges to make the endpoints opposite after row rephasing. Each remaining edge then tests exactly one cycle formed by that edge and the unique tree path between its endpoints.

If all these fundamental cycles have trivial phase, the construction extends to all edges. If any phase fails, the shortest nontrivial cycle is no longer than the longest fundamental cycle. By Section 6 the unloaded trace moments up through that length must expose a failure. Compare those traces to the ones computed from the ordinary candidate. The test need never read the hidden phases themselves.

**When to stop.** In a forest there is no further global check after local consistency. More generally one may use any family generating every cycle by integer sums of oriented cycles. When triangles generate all cycles, the verified triple products already fix every cycle phase. A graph consisting of a single long loop reaches the worst-case order.

**An instructive exception.** Put a minus sign around a three-cycle. The sign changes its normalized real triple product from $-1$ to $+1$. The data then represent a star, which has three independent rows. This case must be accepted as a star. It demonstrates why reconstructing a graph description and discovering a unique microscopic construction are different aims.

The power needed by this test measures how deeply into the short-time response one must look. It is determined by the cycles available to carry a difference, subject to the assumed access. It gives no uniform noise tolerance.

## 8. What this test can establish

The test goes one step earlier than assuming an incidence matrix. It starts with a finite set of independent controls on a complex coupling matrix and tests for a graph representation. A device can pass all the local conditions and still violate the global one.

**Scope.** All named rows must be accessible for the global rank argument. Controls act by independent row scalings. The Hamiltonian is restricted to the displayed block form. Exact rank and exact equality cannot in general be certified with bounded noise. A nonzero twist can approach zero continuously while the rank changes discontinuously. An operational test must specify a resolution or a separation promise.

**Context.** Local grouping is related to [Whitney's line-graph question](https://doi.org/10.2307/2371086). The phase argument uses the mathematics of complex unit gain graphs studied by [Reff](https://arxiv.org/abs/1110.4554) and [Reff on oriented gain graphs](https://arxiv.org/abs/1506.05059). We make no priority claim. The combination evaluated here is a return-only test and its sharp order under static controls.

**Verification.** The exact program checks small weighted graphs after a hidden basis change and row rephasings, a wrong overlap and two twists on cycles of sizes three through nine. The general proof is on paper. The separate Lean files certify narrower measurement results. No experiment with a physical graph is claimed.

**Open question.** Can the observer certify the independent action of its controls using the same evidence? A device allowed to implement an arbitrary different operation for every question can write down the expected answer without containing the proposed mechanism. A successful derivation of the mechanism must address that possibility.
