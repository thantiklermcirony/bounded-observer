# What can an earlier record protect?

**Bounded Observer · R526 · Finite order audit of the R525 Bell proposal**

If a lamp already lit before a free switch is thrown, the switch cannot change that earlier fact. A difficulty appears when a list contains two lamps which the argument wants to compare with the same earlier lamp. The list makes them exclusive.

**Result.** For one shared tree of irreversible flags, at most **18 of 23 calibration comparisons** can literally reuse the same earlier event. A six-stage circuit attains 18 while realizing all 19 reduced calibration instruments in ordinary quantum mechanics. Five independent frequency conditions remain in that circuit. The eight further comparisons to the live game need separate justification. None is protected by this kind of common flag in the strict physical tree specified below.

The count concerns event identity. Two exclusive events can have exactly equal probabilities. No probability discrepancy, physical violation or lower bound on the drift parameter of R525 follows from this result.

## 1. What gets counted

Use the Bell projector $H=|\phi\rangle\langle\phi|$ on two two-level factors, with $|\phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$. Write

```math
R_j=\sqrt{j/20}\,H,\qquad C_j=I-H+\sqrt{1-j/20}\,H.
```

* In the six binaries $B_j=(R_j,C_j)$, $j=1,2,4,8,16,20$, call the first event $E_j$. Use $q=\Pr(E_{20})>0$.
* In the five triples $T(i,k)=(R_i,R_k,C_{i+k})$ with $(i,k)=(1,1),(2,2),(4,4),(8,8),(16,4)$, compare the three flags to $E_i,E_k,E_{i+k}^c$. These are **15** links.
* In the game, bits $a,b$ win on settings $x,y$ when $a\oplus b=xy$. For each of the eight losing answers there is a binary $L=(P_{ab|xy}H,C_j)$ where $j=2-x$ and $P_{ab|xy}$ is the answer projector of R525. Compare its complement to $E_j^c$ for **8** links. Compare its positive flag to that exact game loss including the start for **8** more.

There are 31 links in all. The common herald is fixed separately. Use ideal calibration probabilities $\Pr(E_j)=jq/20$, the corresponding triple and loss-binary probabilities, and a fixed preparation. The upper bound within the calibrations only needs all $E_j$ to have positive probability.

**Protection rule.** In one experiment with alternative continuations, a protected link reads the same immutable classical bit on both sides, already recorded before the independent choice separating them. No later control can write to that bit, suppress trials or change its meaning. The setting schedule is independent of records and hidden controls. Each list has one implementation in the tree. Intermediate records which remain unread must still be counted.

Such a tree admits a common assignment of all its classical flags per sample. Sample a prefix, then sample each possible continuation conditional on that prefix, recursively. Path marginals are preserved and protected events agree almost surely. This is a mathematical coupling of recorded variables. The construction requires no claim that incompatible quantum observables have simultaneous values. A protocol using a different realization of a list for each link, or coherently erasing a provisional flag, needs a different argument.

## 2. Five failures are unavoidable

Each doubled triple has two exclusive positive slots. If both were literally $E_i$, then $E_i$ would be empty almost surely. At least four links must therefore be dropped, one per double.

With only four dropped, each doubled triple keeps one positive and the complement. That forces
$$
E_1\subseteq E_2\subseteq E_4\subseteq E_8\subseteq E_{16}
$$
up to null sets. The last triple would require $E_{16}$ and $E_4$ disjoint. This contradicts positive weight on $E_4$. In fact the extra break must occur in one of the upper three triples, since those three already give this contradiction. With exactly five dropped triple links, $E_1\subseteq E_2$ still holds.

## 3. A physical circuit attaining the calibration bound

Start unresolved at $a=0$, with $C_0=I$. Advance through $b=1,2,4,8,16,20$. On the unresolved branch only, use the two operators

```math
D_{ab}=\sqrt{\frac{b-a}{20-a}}\,H,\qquad
F_{ab}=I-H+\sqrt{\frac{20-b}{20-a}}\,H.
```

Record a first click on $D_{ab}$ and leave all earlier clicks alone. Set $a=b$ for the next step. Direct multiplication gives

```math
D_{ab}^\dagger D_{ab}+F_{ab}^\dagger F_{ab}=I,\quad
D_{ab}C_a=\sqrt{(b-a)/20}\,H,\quad F_{ab}C_a=C_b.
```

After the update at $b$, choose independently whether to continue or to stop for a list ending there. Use the same choice schedule on clicked and unresolved trials. A first-click timestamp and the current stage determine all earlier threshold bits.

* For $B_b$, read whether a click occurred by $b$. On the system alone, the earlier click operations sum to $\rho\mapsto (b/20)H\rho H$ because all are proportional to $H$.
* For $T(i,k)$ at $b=i+k$, read a click by $i$, a fresh click in $(i,b]$, or no click. These give the three required system operations.
* For $L$ at $b=j$, use the same no-click output. On a click, rotate $\phi$ unitarily to $P_{ab|xy}\phi/\sqrt{j/20}$, a unit vector by the R525 operator calculation. This produces $P_{ab|xy}H$ as the grouped positive operation.
* For the game, continue through 20. Use the cumulative yes bit as the herald. Only then draw the two private settings.

The first arm and complement of each triple and all eight loss-binary complements are actual earlier flags. That gives $10+8=18$. Each new increment differs as an event from the earlier cumulative flag of the same nominal size. **The extra timestamp is retained.** The stated quantum maps are reduced operations after ignoring the timestamp at the system output. The implementation would need further justification if equality of the entire recorded environment were required.

### The missing numerical input

Let $d_b$ be the frequency of first clicking at stage $b$ conditional on a click by 20 in the continued tree. The $d_b$ sum to one. The five remaining calibration equalities are
$$
d_2=d_1,\quad d_4=d_1+d_2,\quad d_8=d_1+d_2+d_4,\quad
d_{16}=d_1+d_2+d_4+d_8,\quad d_{20}=d_1+d_2+d_4.
$$
Their unique solution in stage order is $(1,1,2,4,8,4)/20$. Successive substitution expresses every coordinate in terms of $d_1$ and normalization fixes it. Thus the five equations have rank five on the normalized simplex. Every interior law, including the uniform six-stage law, is compatible with causal ordering and all 18 flag links alone. One can draw a first-click time at the source and merely disclose whether it has been reached. This countermodel tests causal reasoning only. Textbook quantum probabilities in the circuit already impose the desired law.

A fresh fair bit could split a grouped click into two equally likely displayed slots. The missing step would then be identifying each half with the earlier binary rate. Five is a statement about these flag links and this simplex of free rates. A stronger symmetry or a law for the rates could supply many equalities at once.

## 4. Why the live game needs something else

For the following physical conclusion require the actual herald to be an irreversible $H$ versus $I-H$ record before the private settings. Require the full $C_j$ operation on all input states, the fixed rank-one herald output channel, and the stated Bell readouts on that output isolated from earlier tags. Use the ordinary quantum interpretation of zero and nonzero branches. This is an implementation test inside that model.

**The loss binary must diverge from the live path before the herald.** Recording the projective herald before deciding to run $L$ removes coherence between its sectors. To see the cost, let $v$ be a unit vector orthogonal to $\phi$ and prepare $\psi_\pm=(\phi\pm v)/\sqrt2$. The earlier recorded herald gives identical classical and post-measurement states for both signs. Any continuation of those states gives the same complement output for both. The intended subnormalized $C_j$ outputs are the outer products of

```math
(\sqrt{1-j/20}\,\phi\pm v)/\sqrt2.
```

Their half trace-norm distance is $\sqrt{1-j/20}$. By the triangle inequality at least one error is at least $\sqrt{1-j/20}/2$ in this metric. Dephasing at the herald and then applying $C_j$ attains that bound for this pair. An extra coherent copy that could undo the recorded distinction lies outside the irreversible-record assumption.

**An earlier classical tag cannot pick the answer.** Any retained tag refining the live successful operation $H\rho H$ gives Kraus operators proportional to $H$. Indeed, vectorizing operators turns their outer-product sum into the rank-one matrix $`|H\rangle\!\rangle\langle\!\langle H|`$. Testing vectors perpendicular to $H$ forces each summand to lie in its span. Conditional on any tag which can start, the isolated readers still receive $\phi$. For every setting all four answers have strictly positive weight. No such tag can already determine a particular loss. Since a shared immutable loss flag would have to precede the divergence, all eight game links fail this protection test.

Within this strict tree the optimum is therefore **18 of 31**. A delayed switch acting on a coherent complement, altered settings, alternate realizations, communication with the readers or equality of distributions without a common bit changes the question. The argument does not exclude probability reuse by other means.

## 5. A check with labels alone

Drop the circuit restrictions. Allow arbitrary joint assignments of calibration and game labels before choosing a list, with the same start $E_{20}$ and independent uniform questions. Keep the calibration tables ideal. A *full chain* means that both links of a loss binary hold, making its game event exactly $E_j$. At most one chain per setting can be full, since the two losses there are exclusive.

| Allowed game labels | Maximum literal links, out of 31 | Score at the exhibited maximum |
|---|---:|---:|
| Central response with both inputs, ideal game table | 22 | $17/20$ |
| Local response, game table left open | 21 | $29/40$ |
| Local response attaining its best score | 19 | $3/4$ |

These are bounds on common assignments. They make no claim to implement all the quantum operations.

**Proof.** At least five triple and four loss-chain links must be dropped. To attain 22 requires four full chains and $E_1\subseteq E_2$. A local deterministic plan $(a_0,a_1,b_0,b_1)$ loses on one or three settings by parity, since the XOR of the four left sides is zero and of the four targets is one. On $E_1$ four full chains require four losses, ruling out 22 for local plans. Local randomization can be incorporated into the sampled plan.

For at least 20 protected links at most 11 have been dropped, so at least two chains are full. If two use the same $j$, the plan loses at least twice on $E_j$, hence three times. If all full chains use distinct $j$, there are exactly two. Six loss chains are broken, leaving only five dropped triple links. Then $E_1\subseteq E_2$, again forcing three losses throughout $E_1$. Either way at least $1/20$ of starts carry a three-loss plan. The score is at most $3/4-(1/2)(1/20)=29/40$. Consequently attaining $3/4$ allows at most 19 links.

**Sharp witnesses.** On a start draw a uniform ticket $t=0,\ldots,19$. Use $`E_j=\{t<j\}`$, triple slots $`t<i`$, $`i\le t<i+k`$, $t\ge i+k$, and loss-binary positives $E_j$. On a failed start use complements everywhere and no game loss.

* A central table gives the first losing answer in lexicographic order for $`t<j`$, the other for $j\le t<2j$, then splits the remaining tickets equally between the two winning answers. It reproduces the full ideal game table.
* A local plan uses $(0,0,1,0)$ at $t=0$, $(0,1,1,0)$ at $t=1$ and $(1,1,1,1)$ otherwise. Three chains are full and exactly one ticket loses three settings.
* Using the $t=1$ plan also at $t=0$ leaves one full chain and scores $3/4$. No fair single-reader marginal constraint was imposed on the local examples.

## 6. Reproduce and interpret

Run [order.py](order.py) with Python 3.10 or newer and NumPy. The [transcript](order.txt) is deterministic. For every mask of 15 triple links the program keeps the possible six-bit binary records. For each mask of eight full chains it intersects these records with compatible answer plans. It only requires that each $E_j$ can occur, a relaxation for the upper bounds. It then checks the explicit witnesses at the required frequencies and tests the real operator identities numerically. These are finite synthetic checks and a paper proof.

The useful experimental distinction is between the branch already written before the switch, the rate of a newly written branch, and the response of the separated readers. The first can be protected by causal order. The other two still need a physical argument or direct calibration.
