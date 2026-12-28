# Reading a network without timing its switches

**Daniel John Murray · Bounded Observer · R351 · 29 December 2026 · Research draft**

[PDF](Read.pdf) · [Guide](README.md) · [Check the assumptions](Checks.md) · [Experiment](index.html)

## 1. Where does the clock come from?

Mark three links between four fully connected sites. Do the marks meet in a star, make a triangle or form a path? An observer who can address the marks may have no direct view of their endpoints. Can a physical signal discover the answer and carry it to a detector?

R350 supplied a device that mixed a link with a site and a clock that told it when to do so. We give two replacements under the same type of wave equation.

**A clocked detector.** One launch, two sign controls, a three-state memory and precisely sixteen quarter periods suffice. A finite search and a reversal argument prove optimality under explicit restrictions on the detector.

**A fixed network.** Ordinary unweighted links can encode the whole schedule. Launch on one bond. Whenever a signal appears at the final sites, its position gives the right answer. The chance of seeing it depends strongly on time. With specified repeated checks, success has probability one in the limit.

The second construction pays for timing with structure. The network is designed and its wiring incorporates the input. It neither assembles itself nor examines an independently supplied four-site object through a single cable. That distinction is central to the question of what an internal observer can learn.

## 2. Turning a hidden sign into motion

Use the six oriented incidence rows of the four-site complete graph as a matrix $B$. A row has one $+1$ and one $-1$. Work in bond then site order and set

```math
H=\begin{pmatrix}0&B\\B^\top&0\end{pmatrix},\quad U(t)=e^{-itH},\quad Q=U(\pi/4),\quad J=Q^2.
```

The squared singular values on nonconstant site modes are all four. Thus $J=I-H^2/2$, $J^2=I$ and $Q+Q^3=I+J$. These identities require the stated spectrum. A fourth power equal to the identity alone would allow a spurious eigenvalue $-1$ of $Q$.

Launch on mark $e$. Let $P$ project onto the other marks $f,g$, let $F=I-2P$, and put $L=FJ$, $v=Le$. Write $a,b,d$ for the incidence row products on pairs $ef,eg,fg$. The diagonal of $J$ on bonds is zero. Since $Pe=0$, expanding the two sign changes gives

$$
c=\langle v,Jv\rangle=4\langle e,JPJPJe\rangle
=8J_{ef}J_{fg}J_{ge}=-abd .
$$

The sign is independent of row orientations. A star gives $-1$, a triangle $+1$, and a path zero because one pair is disjoint.

**Where the sign goes.** The bond vector $v$ has squared projection $(1+c)/2$ in the cycle space $\ker B^\top$ and $(1-c)/2$ in the moving subspace $`\mathrm{im}\, B`$. The first part is stationary and the second oscillates. Therefore

$$
\langle e,L^\ast U(t)L e\rangle=(1+c)/2+(1-c)\cos(2t)/2 .
$$

At half a period both extreme cases return with certainty. At a quarter period one has stayed and the other has left. The wave itself supplies the comparison.

## 3. A three-state memory and its speed limit

Let $W=L^\ast QL=JFQFJ$. Then $W^2=JFJFJ$ and $W^4=I$. Start the memory at zero. All memory exchanges below act only at the launch address $e$.

**At step 6,** after $W^2$, swap memory labels zero and one. The return amplitude is $c$. The path has no signal there, while the star and triangle both return with certainty. The path retains zero. The others carry one.

**At step 11,** after a further $W$, swap one and two. The amplitude for $W^3$ is $(1+c)/2$. The star is absent and the triangle present. A path has a quarter chance of returning, but the exchange fixes its memory label zero. No signal is disturbed by either contact.

**At step 16,** a final $W$ restores the signal. Flip $f,g$ together after quarters $2,4,8,9,13,14$. The memory now distinguishes all three cases, so three perfectly distinguishable states are also necessary.

**Why sixteen?** Allow predetermined signs at all three marks, memory unitaries and return-controlled contacts that each preserve the signal ray. At the first memory difference all three representative layouts must return with probabilities zero or one. A partial return would force both conditional memory outputs to agree.

The exact search in Short considers a star, triangle and middle-launched path. Through seven steps the only separating deterministic pattern is $(1,1,0)$ at six. Reversal gives the same restriction from the restored end. Below sixteen, the first split is within seven of an end. It occurs at step six or six before the end, with star and triangle both home. They need at least five more steps to separate and five to return. This requires at least sixteen in total. Feedback or disturbing contacts require a separate analysis.

## 4. What a record predicts before a change

Let $z$ be the recorded trit. Increase all three marked conductances from one to $1+\delta>0$. Weight each spanning tree by the product of its conductances. The same record predicts both the sum of these weights and every nonzero squared frequency after the change.

On the three-dimensional subspace perpendicular to constants the new Laplacian is $4I+\delta B_M^\top B_M$, with $B_M$ the marked rows. The shifts are $\delta$ times the eigenvalues of $B_M B_M^\top$, with zeros included. Expanding its characteristic polynomial uses $a^2+b^2+d^2=2+c^2$. The matrix-tree identity divides the product of the three new squared frequencies by four. This gives

```math
\begin{array}{ccll}
z & \text{marks} & \text{shift factors} & \text{tree sum}\\
0 & \text{path} & 2-\sqrt2,2,2+\sqrt2 & 16+24\delta+10\delta^2+\delta^3\\
1 & \text{star} & 1,1,4 &16+24\delta+9\delta^2+\delta^3\\
2 & \text{triangle} & 0,3,3 &16+24\delta+9\delta^2
\end{array}
```

Doubling gives $51-z$. The first derivative at zero is the same in every case. Even curvature there misses the difference between star and triangle. Only the cubic term separates them. The missing fact is whether the three marks could themselves be a spanning tree.

**Where prediction ends.** Double just $e$ and $f$. Paths $(01,02,13)$ and $(01,23,02)$ have the same trit. The first two bonds meet in one case and are disjoint in the other. The tree sums are 35 and 36. The three-state memory is sufficient for the common intervention, yet it has discarded information another question requires.

## 5. Putting sixteen operations into ordinary links

Use the real coordinates $(x,y)$ for physical amplitudes $(x,-iy)$. Let $V_j$ be the operation at quarter $j$ on ten signal and three memory states, including that step's signs and exchanges. Before those signed permutations the integer matrix on the signal is

```math
4Q=\begin{pmatrix}4I-BB^\top&-2B\\2B^\top&4I-B^\top B\end{pmatrix}.
```

Each row and column has absolute sum ten. Nonzero entries are $\pm1,\pm2$. Make seventeen layers. Each of the thirty addresses in a layer has two signs and two copies. Across a step connect the source and target of each entry of $4V_j$. Positive entries preserve sign and negative entries exchange it. Magnitude one matches copies in pairs. Magnitude two connects both copies to both. Section 6 fixes the matchings.

At layers zero and sixteen, join the four sites of each address in a square by flipping either sign or copy. Also join every site to all eight sites at the same signal with the two other memory labels. Every site now has degree twenty.

Encode a unit amplitude as $(1,1,-1,-1)/2$ in sign then copy order. Call $u_j$ the encoded state after step $j$ in layer $j$. On this encoding the square's two contributions cancel, as do the extra links between labels. Forward adjacency applies $4V_{j+1}$ and backward adjacency applies $4V_j^\top$. The graph Laplacian obeys

$$
\mathcal L u_j=20u_j-4u_{j-1}-4u_{j+1},
$$

omitting missing neighbours. The entire computation now occupies an invariant seventeen-dimensional space. At its last layer only the correct trit and the original logical signal occur. Physical time can move amplitude back and forth along this space.

## 6. Why a single bond is enough

Writing the initial four-site pattern by hand would import a phase reference. Instead launch on the square edge at address $(e,0)$ that flips sign at copy zero. Its oriented endpoint difference is $u_0+w_0$, where $w_0$ has entries $(1,-1,-1,1)/2$. It is odd in both sign and copy. The extra term must never reach the answer.

**Blocking the extra term.** On this second encoding, magnitude-two blocks sum opposite copies and vanish. For magnitude one, reversing the matching negates its action without affecting $u_j$. Choose matchings so the first link acts with all positive entries on its magnitude-one support. On the second link choose opposite signs for the two input bonds of each disjoint pair, and two plus and two minus for input sites. This includes compensation for the prescribed sign changes.

In the bond block the support connects each disjoint pair to both other pairs. The site block has full support. There is no cross block left. The first link maps into vectors constant on each pair and constant on the four sites, separately for each memory. The second annihilates all these vectors. The square acts as $-2I$ on the extra encoding. Thus the unwanted component remains confined to layers zero and one even with backtracking.

Let $K$ denote the path matrix of Section 5. Put the same incidence wave equation on the large graph. For a unit launch on the chosen edge the amplitude vector on final sites is, up to a common phase,

```math
u_{16}\left[\frac{\sin(t\sqrt K)}{\sqrt K}\right]_{16,0}.
```

Indeed the edge-to-site block is the sine series in $\mathcal L$ times the transposed incidence matrix. The first nonzero scalar term is $4^{16}t^{33}/33!$. A nonzero chance of detection exists arbitrarily early, however small. Sixteen counts logical steps in the earlier clock model.

## 7. Certainty on arrival and chance of arrival

Let $\theta_k=k\pi/18$, $\lambda_k=20-8\cos\theta_k$, $k=1,\ldots,17$. Diagonalizing the path by its orthonormal sine modes gives the first-trial success probability

$$
p(t)=\left[\sum_{k=1}^{17}\frac{(-1)^{k+1}\sin^2\theta_k}{9\sqrt{\lambda_k}}
\sin(t\sqrt{\lambda_k})\right]^2 .
$$

The time mean is $\sum_k\sin^4\theta_k/(162\lambda_k)$, about $0.2143$ percent. At $t=21.5$ the chance is about $3.402$ percent. The shape sets the output address. It has no effect on this probability. A miss is inconclusive.

**Can the same probe be tried again?** Use independent positive waits with a common density positive on an interval. After each wait distinguish the terminal sites, the launch bond and the entire remainder. Preserve coherence within a miss. Let $x$ denote the launch and $w=u_{16}$. On the subspace spanned by the Hamiltonian powers of $x$ and $w$, the terminal projection is exactly the line of $w$. This follows from Sections 5 and 6. Both motion and all three projections preserve the subspace.

The averaged probability of either monitored event has a positive minimum $d$ on its unit sphere. Otherwise some unit state would be orthogonal to both time orbits throughout an interval. Analyticity would make it orthogonal to every generating power, a contradiction. Starting from $x$, mean success on one wait is $b>0$. Each two successive tests therefore succeed with probability at least $db$ conditional on prior misses.

Failure after $2m$ tests is at most $(1-db)^m$. Finite mean follows. This is a statement about ideal measurements and random waits, with no deterministic deadline. The logical signal is home on success. The physical wave has moved.

## 8. What was supplied and what could fail

**A prediction with a control.** In the uniform network every wrong terminal site is dark at all times. Multiplying each entire interlayer conductance by a positive factor changes the clock rates, yet preserves the labels. The path matrix acquires the corresponding weighted diagonals and off-diagonals. The blocked channel stays blocked. Its cancellation depends on relative weights within each layer transition.

For a star, deleting just the link between sites zero and 120 in the specified construction opens a wrong channel. At $t=21.5$ the computed chance of reporting a path is about $0.0295$ percent of all launches. The first wrong coefficient is already nonzero in the exact integer calculation. No device has been built or measured here.

**A necessary distinction.** On a connected ordinary graph, a single site launch cannot keep another site dark throughout an interval under this law. At distance $d$, the first contributing Laplacian power has sign $(-1)^d$ and counts shortest paths. Launching on a bond provides an endpoint difference, so this argument no longer applies.

**Scope.** The wiring uses the incidence data and the sign schedule. It is an implementation of a computation in a larger graph. It still requires construction, a prepared input, port measurements and a way to keep the outcome. No uniqueness of the dynamics, emergence of a physical observer or identification with nature follows.

**Context.** The construction uses established ideas from [Bianconi on incidence dynamics](https://arxiv.org/abs/2106.02929), [Costales, Gunning and Dorlas on Feynman clocks](https://arxiv.org/abs/2309.09331) and [Christandl and colleagues on transfer through fixed networks](https://arxiv.org/abs/quant-ph/0309131). It also uses the sign decomposition of two-lifts studied by Bilu and Linial. No priority claim is made.
