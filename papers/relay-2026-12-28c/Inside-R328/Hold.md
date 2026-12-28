# What does it cost to keep a timed answer visible?

**R328 · Finite linear model · [Lean proof](Hold.lean) · [Axiom report](Hold-log.txt)**

An autonomous clock starts blank. Five ticks later its indicator must turn on and stay on for three consecutive readings. If the launch can carry an arbitrary state in a two-dimensional space, the device needs **at least 16 dimensions** in the sector containing this run. A reversible cycle of eight positions carrying the two-dimensional state attains the bound.

## Count the positions, including the launch

Let $S$ be the launch subspace of dimension $r$ in a finite vector space $V$. Apply the same linear map $A$ at every tick. A fixed subspace $C$ contains all the images $A^j S$ under discussion. It can be the whole space or the sector in which an earlier record must remain intact. The indicator $P$ is a separate linear endomorphism. For the usual quantum interpretation take a unitary tick and an orthogonal projector.

| Position | Required indicator on the entire image |
|---|---|
| $j=0,\ldots,m-1$ | Blank, $P A^j x=0$ for every $x\in S$ |
| $j=m,\ldots,m+\ell-1$ | Written, $P A^j x=A^j x$ for every $x\in S$ |

The launch is position zero. The first written reading takes $m$ ticks. Holding it for $\ell$ sampled positions requires $\ell-1$ further ticks. In the example the required readings are at ticks 5, 6 and 7. There are eight positions through tick 7.

**Holding theorem.** For $m,\ell\ge1$ and injective $A$,

$$
\dim C\ \ge\ (m+\ell)r.
$$

The bound concerns the full evolving space available to this run. A separate clock, reservoir or controller supplying the timing must be counted if it helps implement $A$. The readings specify what a test would find at each time. There is no intervention, scheduled change of law, reset or fresh input between ticks.

## Why the dimensions add

**First write.** More generally let a linear detector $E$ vanish on the first $m$ images and let $EA^m$ be injective on $S$. For $0\le k\le m$, apply $EA^{m-k}$ to the first $k+1$ images. It kills the first $k$ and is injective on the last. Thus each image adds all $r$ dimensions to their span. This step needs no reversibility. With $n=m+1$ images it gives $nr\le\dim C$. More precisely, writing $b=\dim(C\cap\ker E)$,

$$
b\ge mr,\qquad \dim E(C)\ge r,\qquad \dim C\ge b+r.
$$

For the indicator above, $PA^m$ is injective on $S$ because $P$ fixes that image and $A$ is injective.

**Holding.** Let $Y=A^{m-1}S$ be the final blank image and let $D_j$ span the first $j$ written images, with $D_0=0$. The indicator kills $Y$ and fixes $D_j$, so their intersection is zero. For $j<\ell$,

$$
D_{j+1}=A(Y+D_j),\qquad \dim D_{j+1}=r+\dim D_j.
$$

The second equality uses injectivity. The full blank span has dimension $mr$ and meets $D_\ell$ only at zero. Both fit in $C$. Consequently a new, exact written indication cannot persist forever for every launch in a nonzero $S$ under these assumptions.

## Equality and limits

Take $m+\ell$ copies of $S$ on a ring. Move every state to the next copy at each tick, wrapping the last back to the first. Launch in copy zero. Project onto copies $m$ through $m+\ell-1$. This single cyclic permutation is unitary with the usual orthogonal copies. The indicator is written for exactly the requested window and returns to blank at tick $m+\ell$. The launch phase is supplied. A phase chosen uniformly around the ring would not give this schedule.

R327 counted new directions available to a hidden device before a delayed disagreement. Here the same run must also keep a definite indication visible. Copying it elsewhere, surviving noise or paying for the initial preparation would require further modelling. The bound does not assign energy per dimension or imply a lifetime for an approximate record.

The 18 statements in [Hold.lean](Hold.lean) include the first-write bounds, the holding theorem and impossibility of an exact permanent write. The cyclic example and physical interpretation are on paper. To check the file in the pinned Lean project, run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Hold.lean`.
