# A local receiver with no external sequence of switches

**Daniel John Murray · Bounded Observer · R249 · 27 December 2026 UTC · Draft for independent review**

[Guide](README.md) · [Clock proof](Clock.md) · [Sharp deadline](Deadline.md) · [Finite checks](Finite.md) · [Proof scope](Checks.md)

The earlier travelling message had two hidden advantages. Someone supplied the transverse wave at the start. Someone else had access to an entire receiving interval at the correct tick. Here a message begins at one site. A fixed Hamiltonian spreads the carrier, transports it, collects it and writes its unknown qubit into one fixed register. A single inspection anywhere in a specified long time interval has a provable probability of success.

The question is whether keeping time and collecting the answer destroy the speed advantage of a broad wave. They impose a calculable cost. In this family they preserve the leading speed. The rule, the array and the initial excitation are engineered.

## 1 · What the clock actually is

Use one set of positions divided into finite layers $0,\ldots,M$. At each position there is an empty state and three possible labels for an occupied site, a blank and the two states of a qubit. There is also one stationary memory with the same three labels, initially blank. Only one site is occupied. The message may be entangled with a reference which the device never touches.

A map $U_j$ from layer $j$ to $j+1$ is an isometry. Include the moving label and stationary memory in the map. It is the identity on those labels except at the one write port. Let $g_j\in[0,1]$ be position-dependent strengths. In units with the largest allowed hopping and $\hbar$ equal to one, set

$$
 H=2I-\sum_{j=0}^{M-1}g_j(U_j+U_j^\dagger).
$$

Here a map is extended by zero outside its input layer. All edges are present all the time. No clock advances by an imposed step. A quantum amplitude can move in either direction and the backward hop applies the adjoint. The layer is encoded by the carrier's position. A separate device acting at a distance on the whole array is unnecessary.

Let $e_0$ be the input, $e_{j+1}=U_j e_j$. These states are orthonormal by position. On their span the Hamiltonian reduces exactly to the tridiagonal path with diagonal 2 and adjacent entries $-g_j$, since $U_j^\dagger e_{j+1}=e_j$. The result applies linearly to the entire input qubit and its reference. [Lean](Record.lean) checks the passage from basis actions to the linear evolution of powers. The exponential follows by convergence in finite dimensions.

**Energy.** The path has spectrum in $[0,4]$, initial mean 2 and initial standard deviation $g_0$. The same positivity holds on the full spin array if the diagonal term is $2N$, where $N$ counts occupied sites. For a many-site state take the column of annihilation operators at layer $j$ acting on it, one component per position and label. An annihilation here is just the matrix unit that replaces its label by the empty state. The squared column norm is the expected occupancy of that layer. The off-diagonal contribution of the edge block is bounded in magnitude by twice the product of successive column norms by the isometry, including the memory as a spectator or a local swap. This is bounded by the sum of their squares. Summation gives $0\le H\le4N$. Vacuum states have zero energy. The blank memory and all other degenerate labels are supplied resources. The empty sites, the fixed couplings and the cost of constructing the device cannot be inferred from the occupied energy.

## 2 · The fast and slow routes

Use an even number $n$ of flight layers. During flight the fast positions advance two in the longitudinal index $x$ and the slow ones advance one. Let $S$ shift the transverse index $y$ by one. With $d_j=(-1)^j$ and flight index $j=0,\ldots,n-1$, the fast input is split into

$$
 K_j=(I+S^{d_j})/2,\qquad B_j=(I-S^{d_j})/2 .
$$

The first output stays fast. The second escapes into the slower channel. They obey $`K_j^*K_j+B_j^*B_j=I`$. Already escaped components move on disjoint rails. No slow amplitude enters from outside. We retain all branches including the unsuccessful ones. This is the centered version of the binomial flight from R248. The clock explores the layers in continuous time. Counting only forward routes is justified here by the invariant span, including all backward hops.

The initial fast support is $-r,\ldots,r$. At each flight step include the union of this support and its shifted copy, adding one site to its width. Put an equally wide new slow branch there. The alternating signs recenter the fast interval after two steps. After $n$ steps the forward amplitude on the fast route is

$$
 C_n=P^{n/2},\qquad P=(2I+S+S^{-1})/4,\qquad
 C_n(i,j)=2^{-n}\binom{n}{n/2+i-j}.
$$

Outside the binomial range the entries vanish. No wraparound or incoming field is needed.

**Preparation and collection.** Use $r$ layers before flight to prepare any normalized positive profile on the $2r+1$ sites. The first split divides the initial amplitude into the central value and the two remaining norms. Each outward edge then parks the desired component and passes the remaining norm to the next site. These splitters have orthogonal columns since the stored positions and the two outward paths are disjoint. Local phase factors implement complex profiles. For $r=0$ use the input itself.

Use $s$ layers after flight for the inverse construction on $2s+1$ sites around the origin, completing the splitters to adjacent rotations and the last three-way map to a three-by-three unitary. Unused outputs continue on their own rails. If a receiving interval extends beyond the fast support, add zero-input positions or restrict its effective support. At each endpoint the launch or accepted row reaches at most one extra transverse site on each side per layer. The other two rows of the last unitary can connect the two outer sites, a range of two. This does not enlarge the support of the accepted row.

For normalized input $f$ and collecting vector $v$ the probability assigned to the central port in the history state is

$$
 p_{\rm port}=|\langle v,C_n f\rangle|^2 .
$$

The singular vectors achieving the norm exist and can be taken nonnegative in the phase-free model. In the equal-width case put $W=2r+1=2s+1$. The normalized first sine profile on the interval gives

```math
 p_{\rm port}\ge\cos^{2n}\!\frac{\pi}{2(W+1)}
 \ge 1-\frac{n\pi^2}{4(W+1)^2}.
```

Indeed the mean of $P$ on this vector is $\cos^2(\pi/(2(W+1)))$ by the three-term recurrence with zero boundaries. The spectral theorem and convexity of the power give the first inequality after squaring the overlap. Paths are free to leave the width and return during flight.

**Using a common reference.** Multiply every edge amplitude from $y$ to $y'$ by $D_{y'}\overline{D_y}$ for arbitrary unit complex numbers $D_y$, including the preparation and collection edges. This is one diagonal change of basis on the whole apparatus. It changes no position or memory probability. A physical implementation could use the same transverse link factors along each column, with conjugates on reversed links. Independent errors in one part of the apparatus need not cancel. The [deadline proof](Deadline.md) quantifies an example.

## 3 · One local record

Write on the transition to layer

$$
 L=r+n+s+1 .
$$

Only the central fast position's outgoing edge swaps the moving label with the stationary memory. Every other edge on this layer acts as identity on the labels. All subsequent edges preserve the memory. The carrier continues with a blank label after a successful write. Reversing through the same edge restores the label to the carrier. Nothing has been cloned.

Let $p_j(t)$ be the scalar path probabilities starting at zero. At any single inspection time the reduced memory channel is an erasure channel with intact probability

$$
 \boxed{\quad p_{\rm read}(t)=p_{\rm port}\sum_{j=L}^{M}p_j(t).\quad}
$$

Indeed layers are orthogonal. At or beyond the write layer the accepted and missed ports have distinct carrier states. Before writing the memory is blank. Tracing out the carrier removes coherences between these alternatives. This also proves entanglement preservation on success. A mark is not interpreted as a successful qubit unless the label and its correlations are intact.

For a fully local layout take coordinates $(x,y,z)$. The launch layers $j=0,\ldots,r$ have $x=0,z=j-r$. At flight depth $d=0,\ldots,n$ the fast sheet has $x=2d,z=0$. A branch emitted at step $i=1,\ldots,d$ has age $z=d-i+1$ and $x=2d-z$. Continue those branches for $d>n$ with the same formula. The fast positions after flight have $x=2n,z=n-d$ for $d>n$. Thus preparation and collection consume time without advancing the measured baseline. The receiving memory sits beside the central write edge at $x=2n$. The construction has no extra clock coordinate. The total coordinate change across any edge is at most three in the sum of absolute index changes. Degrees are bounded by eight. A site carries four states, with a single additional three-state register at the receiver. The coupling on the write edge can be a three-body term. No claim of pairwise-only interactions is needed.

## 4 · What the result costs

For $W=2r+1$ the literal construction with $2s+1\le W+n$ has

$$
 (r+1)^2+\sum_{i=1}^n(W+i)+(M-r-n)(W+n)
 +\sum_{i=1}^n(W+i)(M-r-i+1)
$$

possible occupied positions. The last term counts every slow rail retained to the final layer. For the [certified example](Finite.md) this is 232,337,573 positions. A single moving carrier does not make the array inexpensive. This is an upper construction, with no claim that its volume is necessary.

The [fast clock](Clock.md) gives a long inspection interval. A distinct design in the same paper returns the uninspected initial state exactly at a later time. Reading out or exporting a message changes that request. The memory cannot both keep an unknown qubit and restore an independent copy at the source.

## 5 · Relation to the programme

[R221](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R221/Hold.md) already gives a local history-based copier. [R168](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-25/Inside-R168/Carrier.md) includes a reversible quantum receiver in discrete time. The local R237 study of lattice sensors considers local collection time. The present question combines formation, two-speed transit, single-site readout and time overhead within one finite autonomous construction.

The array and local rules are supplied. They do not derive a background geometry. This is a counterexample to requiring a permanently intact fast body for this communication task. It does not answer how an observer could build the needed array from a specified microscopic law. Reliable propagation and a stable material reference for all energy measurements remain different physical requirements.