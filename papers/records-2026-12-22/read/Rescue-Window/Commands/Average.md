[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Commands/Average.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The cost survives averaging

**Extension to [branching memory](History.md) · local research note**  
[Lean checks](../../../collection/Rescue-Window/Commands/ReadBudget.lean) · [Computational controls](../../../collection/Rescue-Window/Commands/read_check.py) · [Results](../../../collection/Rescue-Window/Commands/read-results.txt)

The first argument locates a hard pair of histories. Could most of the others be easy? Here is a stronger result. It removes the tree assumption entirely. One needs only an experimentally defined minimum separation, a finite two-level record and a specified way to read it.

## Statement

Choose uniformly among $M$ full-rank qubit states. In a plane through the centre of the Bloch ball put $d=2$, in the full ball put $d=3$. Suppose every pair is separated by at least $s>0$ in half the Hilbert projective metric, using all effects. A reader gets $N\ge1$ independent copies of the same unknown state and no other record. Allow an arbitrary joint measurement. Write $p$ for the average probability of naming the correct state. Abstentions count as misses.

For $k=d-1$ and a constant $C_d(s)$ independent of $M,N$,

$$p^{k+1}M\ \le\ 2^{k+1}C_d(s) N^{k/2}.$$

Thus success goes to zero whenever $N=o(M^{2/k})$. **At fixed nonzero accuracy the optimum cost scales as $M^2$ in the real disk and $M$ in the full ball**, up to constants, with matching separated examples below. A particular code can be harder. For a binary word of length $n$, doubling the alternatives costs a factor four or two in the optimal scaling. No claim is made about storing a word in many different qubits or reading a saved transcript.

## Proof

For a Bloch vector $r$ let $`q=\sqrt{1-|r|^2}=\mathrm{sech}\,R`$. Take $`0<t<1`$ and assign a proxy state to every possible input.

1. Keep each input with $q\ge t$ as its own proxy. Its radius is at most $`R_*=\mathrm{arcosh}(1/t)\le\log(2/t)`$. Disjoint hyperbolic balls of radius $a=s/2$ therefore give at most $A_dt^{-k}$ inputs here. Use $V_2(R)=2\pi(\cosh R-1)$ and $V_3(R)=\pi(\sinh(2R)-2R)$. One choice is $A_2=2\pi e^a/V_2(a)$ and $A_3=2\pi e^{2a}/V_3(a)$.
2. For $`q<t`$, replace $r$ by a pure direction $e$ at chord distance at most $t$ from $r/|r|$. On a circle, $\lceil\pi/t\rceil$ equally spaced points suffice. On a sphere take a maximal $t$-separated set. The disjoint chord caps of radius $t/2$ have area $\pi t^2/4$ each. So at most $B_dt^{-k}$ further proxies are needed, with $B_2=\pi+1$ and $B_3=16$.
3. For a pure proxy the squared fidelity is $F=(1+|r|\cos\theta)/2$. The two deficits $1-|r|\le q^2$ and $1-\cos\theta\le t^2/2$ give $1-F\le3t^2/4$. This holds for the unchanged states as well. By the trace-distance inequality in [the first proof](History.md), each guessed label's probability changes by at most $`\sqrt{1-F^N}\le\sqrt N\,t`$.
4. For all labels assigned to one proxy, their probabilities under that proxy sum to at most one. Summing and writing $C_d=A_d+B_d$ gives $`Mp\le C_dt^{-k}+M\sqrt N\,t`$. If $p>0$ take $t=p/(2\sqrt N)$. Rearrangement gives the bound. For zero success it is automatic.

The [six formal checks](../../../collection/Rescue-Window/Commands/ReadBudget-log.txt) cover probability summation over proxies, the two fidelity estimates and the final algebra in both dimensions. The geometric coverings, quantum trace-distance bound, code construction and its interpretation are written mathematics.

## Tight examples and a counterexample to a broader claim

Use the instrument in [the first proof](History.md), at the endpoints $B=2,q_{\rm phase}=1$ or $B=\sqrt2,q_{\rm phase}=i$. These endpoint choices require a separate argument. At each depth multiply the horizontal coordinates by $B^n$. The real case gives signed sums of consecutive powers of two, spaced by two. In the complex case alternating terms give two independent signed binary grids, one multiplied by $i\sqrt2$. The minus signs from $i^2$ merely relabel the digits. Thus every pair at that depth is separated horizontally by at least twice the height. The hyperbolic distance is at least $`\mathrm{arcosh}\,3`$.

Tomography with the ratio estimator from the first proof suffices with $O(B^{2n})$ copies for fixed error. For arbitrary $M$ take a subset at depth $\lceil\log_2 M\rceil$. Larger fixed separation can be obtained by keeping every $`L`$th grid point on each axis for a fixed $L$ and increasing depth by a constant. Uniformly chosen labels refer to an ensemble prepared for the reader. Natural signed outcomes have a different prior. At the endpoints even distant cousins can become close. These examples attain the optimal rate for the separated set problem. The full tree argument with bounded distortion still uses strict inequalities on $B$.

**Delete only fixed separation.** Place $M$ states on a regular $d$-dimensional grid in a small cube strictly inside the same ball. Coordinate tomography now suffices with $O(M^{2/d})$ copies. The complementary lower bound follows by lifting to $(r,q)$ on the unit $d$-sphere, where $1-F$ is one quarter of the squared chord distance. A maximal $t$-separated subset of that hemisphere has $O(t^{-d})$ points by disjoint caps, each of area at least a constant times $t^d$ on the full sphere. Repeat steps 3 and 4 with those proxies. The two costs therefore differ even with the same instrument dimension and the same kind of reader.

| Uniformly chosen alternatives | Fixed likelihood separation | Spacing free to shrink |
|---|---:|---:|
| $M$ in a two-dimensional disk | $\Theta(M^2)$ | $\Theta(M)$ |
| $M$ in a three-dimensional ball | $\Theta(M)$ | $\Theta(M^{2/3})$ |

Being bounded alone does not tell us which column to use. Holding a minimum likelihood contrast fixed forces a large fraction of the records toward the boundary. There is then one less dimension in which a reader can separate them efficiently. This is the experimentally meaningful difference.
