# When one bit of time saves a full alphabet

**R562 · Exact finite graph result · Written proof for review**  
[Integer and rational checks](route.py) · [Transcript](route.txt)

A traveler receives a letter after a journey through a network. The receiver sees the arrival site but has forgotten the path. Does the clock have to remember the entire duration? **If exact duration suffices for a full alphabet on every journey, knowing only whether the number of steps was odd or even suffices too.** On some networks even this one bit can be dispensed with. On others removing it can erase every distinction between two letters.

## 1. What the rule assumes

Take a finite connected undirected graph with $n$ vertices, at least one edge, and a fixed source $r$. A multigraph may have parallel edges and loops. Each oriented edge $e:v\to w$ carries a fixed unitary $U_e$ between $q$ dimensional spaces, with $U_{\bar e}=U_e^\dagger$ on reversal. Multiply in travel order, the last matrix on the left. Every walk is allowed, including immediate backtracking. Path alternatives are classical, with no measurement or recovery along the way. The path carries no independent information about the message. Arbitrary positive path probabilities give the same zero-error criterion.

The sender uses one common encoding for $q$ letters. The receiver knows the endpoint and, in the **timed** version, the step count. In the **untimed** version even the length is forgotten. All allowed inputs and measurements are unassisted, without a separate message store. No metric, regular degree, lattice embedding or law of path probabilities is required.

Let $H$ be the group of matrices obtained on all closed walks from $r$, and $H_+$ the subgroup from even closed walks. These are groups by reversal and concatenation. They can overlap completely, even on a graph with odd cycles. Commutation below means ordinary matrix commutation. Commuting only up to a phase is insufficient.

## 2. The two criteria

| Information supplied to receiver | Necessary and sufficient for a full alphabet |
|---|---|
| Endpoint alone | All matrices in $H$ commute |
| Endpoint and exact length | All matrices in $H_+$ commute |
| Endpoint and length modulo any positive even integer | All matrices in $H_+$ commute |
| Endpoint and length modulo any positive odd integer | All matrices in $H$ commute |

**Proof.** Perfect discrimination of $q$ states in dimension $q$ forces their supports to be orthogonal lines. Each effect is the identity on the support it accepts with certainty and vanishes on the others. One path already forces the inputs to be an orthonormal basis, up to phases. For the same receiver data each path must take each input into the same output line. Thus all relative matrices $U_Q^\dagger U_P$ of such paths must fix the input lines. Conversely commuting relative unitaries have a common orthonormal eigenbasis, and its output lines give the decoding measurement at each datum.

Every untimed relative matrix is a closed walk, and every closed walk compares with the empty path. With equal lengths the relative walk is even. Conversely split any even closed walk into equal halves and traverse the second half backwards from the root. The two resulting paths have equal length and a common endpoint. Their relative matrix is precisely the given walk. This proves the first two rows and implies the third. For odd modulus $k$ a closed walk of any length can be padded by backtracks to length zero modulo $k$ since 2 is invertible modulo $k$. Its matrix does not change. This proves the last row.

On a bipartite graph the endpoint already identifies the parity, so the first two tests coincide. The proof uses reversible positive-length backtracks. Directed transitions without resets, missing paths and interfering superpositions are different problems.

## 3. A single finite decision test

**Timed.** Lift each site to $(v,0),(v,1)$ and toggle the bit on every edge. Keep the component of $(r,0)$. Let $R$ be the largest distance in edges from that lifted root, at most $2n-1$ and at most $n-1$ on a bipartite graph. The following are equivalent.

1. A full timed alphabet works at all lengths.
2. A common encoder works at **just length $R$** for all endpoints reached at that length.
3. A mixture of all rooted returns of **exactly $2R$ steps** with positive weights carries a full alphabet, with no length or route measurement.
4. The fundamental return matrices of a breadth-first spanning tree of the lift commute.

To prove this, choose tree transports $T_x$ from the root, and for each directed edge $x\to y$ form $B_e=T_y^\dagger U_e T_x$. Tree edges give identity. All lifted returns are products of these matrices by telescoping, and every even rooted walk lifts to a return. Adjacent depths in the lift differ by one. Each generator is therefore a return of even length at most $2R$. Split it in half as above and append the same walk to both paths to reach length $R$. A common suffix exists since there is no isolated vertex and it cancels from the relative matrix. This proves 2 implies 4. The return mixture in 3 contains identity and every generator by padding with immediate reversals, so 3 implies 4. Conversely 4 gives 1 and 3 by simultaneous diagonalization, and 1 gives 2.

**Untimed.** Use the original breadth-first tree, with depths $d_v$ and radius from the chosen root $\rho=\max_v d_v$. Set

$$
h=\left\lceil\frac{\max_{e:v\to w}(d_v+1+d_w)}2\right\rceil.
$$

This is $\rho+1$ if two deepest vertices are joined, including a self-loop there, and $\rho$ otherwise. Testing a common encoder and one decoder per site on all lengths from zero to $h$ suffices forever. Each generator splits into two paths of lengths at most $h$. Equivalently mix all rooted returns of lengths $2h$ and $2h-1$, omitting the odd length if absent. Backtracking includes each generator and identity in the support. Commutativity of these generators is again necessary and sufficient.

**How to connect this test to the six-step cost.** In either version one may replace the large mixture with identity and one traversal of each non-tree fundamental return. Give all selected unitaries $V_i$ any positive weights $p_i$ summing to one. For $A_i=\sqrt{p_i}V_i$ the R561 defect is

```math
\Delta=\tfrac12\sum_{i,j,k}\|A_i A_j^\dagger A_k-A_k A_j^\dagger A_i\|_F^2 .
```

The terms with identity in the middle force commutation at zero defect. Conversely commuting unitaries diagonalize together, giving zero. No statistical finite sample can certify exact zero. Under independent repeats of the same mixture the R561 three-copy observable can estimate this scalar. The graph itself is a physical input here.

## 4. A single permutation on every edge

Suppose the timed test passes on an odd graph. Split the root space into joint eigenspaces of $H_+$, grouping vectors with identical eigenvalues for every member. Let $A$ be any odd rooted return. Then $A H_+ A^\dagger=H_+$ and $A^2\in H_+$. All odd returns belong to $A H_+$. Consequently $A$ permutes the joint eigenspaces by an involution.

On a fixed eigenspace diagonalize $A$. For two exchanged eigenspaces transport a basis of one to the other by $A$. On returning, $A^2$ is scalar on the first. This yields $q$ orthogonal rays $P_a$ fixed separately by every even return and permuted by a common involution $\sigma$ under every odd return. On a bipartite graph simply take $\sigma$ to be identity. Using the original tree, label the rays at site $v$ by

$$
P_{v,a}=T_v P_{\sigma^{d_v}(a)} T_v^\dagger.
$$

The edge generator has parity $d_v+1+d_w$. Substitution gives $U_e P_{v,a}U_e^\dagger=P_{w,\sigma(a)}$ on **every** edge. Thus the alphabet works from every starting site with the same bit convention. An untimed full alphabet exists precisely when none of the joint eigenspaces are exchanged.

**How much is lost without the bit?** Let $s$ be the sum of the dimensions on one side of each exchanged pair. There are $s$ two-cycles among the rays just constructed. The exact maximum untimed alphabet size is $q-s$. Encoding the orbits of $\sigma$ achieves it. For the upper bound, span all the rooted return images of the support of each prepared state. These nonzero mutually orthogonal subspaces are $H$-invariant. Each decomposes over the joint eigenspaces because its orthogonal projector commutes with every even return. Its intersections with exchanged spaces have equal dimensions by $A$. Counting all fixed dimensions plus only one side of each exchanged pair therefore gives at least one dimension per message, and only $q-s$ in total. This bound permits mixed inputs. It counts error-free messages, not mutual information for a particular route distribution.

## 5. Examples and sharpness

- **Four sites and two letters.** Use identity on the tree $0$–$`1`$–$`2`$ and $0$–$`3`$. Put Pauli $X$ on $2\to0$ and $XZ$ on $3\to1$, with adjoints on reversal. Both chords close odd triangles. All even returns are diagonal and both odd generators exchange the coordinate letters, yet they anticommute. With parity both letters survive all paths. Without parity only one message is guaranteed. The equal mixture of the four return classes $I,X,Z,XZ$ is completely depolarizing. Its qubit defect is $3/2$.
- **Sharp radius even on simple bipartite graphs.** Begin with a stem of $d$ edges from the root, then three disjoint two-edge routes to a common tip. Put $I,X,Z$ on the three final edges and identity elsewhere. Radius is $d+2$. Every earlier walk sees only identities, and at the tip the three routes have no common alphabet. This gives failure exactly at $R$.
- **The extra untimed step can be necessary.** Give the end of a length-$`d`$ stem three children connected by identity edges and join consecutive children by edges carrying $X,Z$. Up through depth $\rho=d+1$ only tree edges are reached. At $\rho+1$ the two added edges give noncommuting comparisons with the original paths.
- **The worst timed bound $2n-1$ is attained for multigraphs.** Take a path from $0$ to $n-1$ with identity links, add a parallel $Z$ at the first link and a self-loop at the last vertex with Hadamard matrix $J$. The lifted radius is $2n-1$ since returning to the other parity at $0$ requires a visit to the far loop. Closed even walks have an even number of $J$ factors. To put a $Z$ between visits to $J$ costs at least $2(n-1)$ intervening steps, plus two loop steps and $2(n-1)$ steps to and from the far end. Before length $4n-2$ all $J$ factors thus cancel in pairs and only powers of $Z$ occur. At $4n-2$ a loop realizes $JZJ=X$. Together with the short $Z$ return this first breaks the timed test at $2n-1$.

The [script](route.py) checks relative matrices directly at every endpoint, tree generators, and return mixtures by exact arithmetic. It merges scalar-equivalent transports but checks ordinary commutators before discarding any scalar. The examples are mathematical countermodels, with no experimental claim.

## 6. What finite precision buys

In one fixed proposed basis suppose every fundamental return has probability at least $1-\eta$ of reading the original letter, separately for every letter. Every inverse has the same property. A word containing $m$ non-tree factors then has error at most $\min(1,m^2\eta)$ in the corresponding transported basis. Indeed for a letter projector $P$ the length $`\|B_e P B_e^\dagger-P\|_F`$ is at most $\sqrt{2\eta}$. Telescope, use unitary invariance, then square and divide by two. The same calculation applies on the parity lift with the receiver reading the appropriate lifted site. It requires a worst-letter bound on each chosen generator. A tiny average defect need not expose a rare bad path. Fixed positive error never implies a uniform infinite-time guarantee by this argument.
