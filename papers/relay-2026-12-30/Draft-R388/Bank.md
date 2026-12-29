# Where does the charge for a clock come from?

**Daniel John Murray · Bounded Observer · R388 · 29 December 2026 · Written proof for review**

[The record law](../Draft-R387/Order.md) · [Physical contacts](../Draft-R387/Boundary.md) · [Earlier comparison across particle counts](../Draft-R374/Port.md) · [Checks](bank.py) · [Results](bank.txt)

Suppose lighting one mark takes one unit of a conserved quantity. Something else in the world has to give up that unit. Can a collection of small independent suppliers drive a long ordered clock?

**A common supplier is forced under pairwise interactions.** For a connected component of $s$ marks in the prerequisite order, one physical site must directly supply all $s$ marks and possess at least $s+1$ consecutive charge levels. This holds even if the suppliers start entangled, with arbitrary interactions between suppliers. It can be tested with record probabilities alone. A chain exhibits a second cost. With a cap $J$ on the interaction strength incident at any one site, the fastest exact clock of this kind takes time of order $s^2/J$. Allow three-site interactions and a chain takes time of order $s/J$, using only two-level sites.

These bounds concern a specific physical encoding. A charge could be particle number. The argument is not a bound on energy alone, nor on the growth of an arbitrary computer.

## 1. Premises

Take a finite tensor product with distinguishable marks, one physical two-level site per mark, with charges $0,1$. The other sites, called banks, have integer-valued local charges $Q_j$ with arbitrary finite degeneracies. Let the time-independent Hamiltonian $H$ conserve the additive charge

```math
Q=\sum_a n_a+\sum_j Q_j,\qquad n_a=|1\rangle\langle1|_a .
```

Use $\hbar=1$. The interactions that touch a mark have at most two sites per term. Each term may be assumed to conserve the charge on its support. Indeed averaging every term over $e^{i\phi Q}$ preserves the sum and its support bound, without increasing any term norm. Bank-only dynamics may be many-body. The tensor-product convention matters. In particular the argument does not posit bare anticommuting fields on different banks.

Observe one component $S$ of an order of prerequisites for the marks. Connectivity refers to the undirected graph joining immediate prerequisites to their successors. Start these $s$ marks blank. The other degrees of freedom may be in any state. For the proof purify them, calling the resulting vector $\psi$. Projectively read the word on $S$ after each of $s$ intervals of duration $t$. For a permutation $w=(a_1,\ldots,a_s)$ record the **joint** probability $p_w(t)$ of the successive prefixes of $w$. Use the same preparation and dynamics for every route. There are no interventions on the unmeasured degrees of freedom at each reading. No phase-sensitive measurement is needed.

In the target clock legal records are all the downward closed subsets. A route is allowed precisely when all its prefixes are legal. One-mark changes have nonzero amplitudes on every legal edge. Each allowed route has strictly positive leading amplitude magnitude

$$
L_w=\lim_{t\downarrow0}\frac{\sqrt{p_w(t)}}{t^s}.
$$

For fixed strengths $c_a$ on the component it is $W=\prod_{a\in S}c_a$. All forbidden routes have zero leading amplitude. This is the prediction of the R387 clock from blank. The only target data used for the common-supplier conclusion are the leading magnitudes on a particular set of routes. The physical implementation need not assign a single hidden state to each record.

## 2. The common-supplier theorem

For this argument include any marks outside $S$ among the banks. Their two-level charges will preclude them from serving as a common supplier for $s>1$. A change of exactly one observed bit from zero to one in a matrix element of $H$ has bank operator

$$
B_a=\sum_j B_{aj},\qquad [Q_j,B_{aj}]=-B_{aj},
$$

where $B_{aj}$ acts only on site $j$. A two-mark term within $S$ can exchange an excitation, but cannot add exactly one. The expression is independent of the other observed marks because the term already touches $a$ and $j$. Taking the first power of $H$ in each short interval gives

```math
L_w=\|B_{a_s}\cdots B_{a_1}\psi\| .
```

A hidden apparatus or a later compensating motion of the banks cannot change this leading term.

**Peeling lemma.** A finite connected order of size above one admits a minimal or maximal element whose deletion leaves the remainder connected. To see this, start with any extremal vertex $v$. If its deletion disconnects the graph, choose a component $C$ of the remainder. It contains a global extremal vertex $u$. For instance, if $v$ was minimal, start in $C$ and follow upward edges to a maximal element. This never visits $v$. If deleting $u$ also disconnects, choose a component away from $v$. It lies strictly inside $C$, since every vertex outside $C$ is still connected to $v$. Continue with this smaller component. Finiteness ends the descent. Deleting an extremum does not change the cover relations between remaining elements.

**The bracket.** Recursively peel such a vertex $v$, take the bracket $T$ of the remainder, and form $[B_v,T]$, with the single vertex case $T=B_a$. Expand in formal words, with the rightmost operator acting first. Exactly one of these $2^{s-1}$ distinct words is a legal route. At every stage the extremum can occur at only one end of the route because it has a neighbour. Placing it at that end permits precisely the legal orders of the remainder. Induction proves the assertion. Let $`w_*`$ be that route.

Now the bracket on $\psi$ has norm $`L_{w_*}>0`$ since all forbidden products annihilate $\psi$. Yet operators on distinct banks commute. Multilinearity leaves only summands in which **every factor acts on the same bank**. At least one such term must be nonzero. This bank touches all $s$ marks. A nonzero product of its $s$ lowering operators must pass through $s+1$ consecutive charge levels, proving the claim. The physical site is a specified tensor factor. Combining many unrelated sites into one new site changes the premise and the resource count.

For two marks $`a<b`$ the entire observation is that $B_b B_a\psi$ is nonzero while $B_a B_b\psi$ vanishes. A bank with just charges zero and one gives zero for both products on that site. More generally if all $B_a$ commute, every permutation gives the same leading vector. A nonzero completion then allows **every** order. In this case the leading count-only to resolved probability ratio in [R387's interference test](../Draft-R387/Order.md#4-what-recording-the-route-costs) is $s!$, since the unresolved vectors add coherently. This recovers the maximum gain on independent marks while ruling out every nontrivial prerequisite. Exact charge conservation by itself does not force that gain.

## 3. A finite experiment

Let $P$ range over word projections on $S$. Use upper bounds $b,h$ for $`\|[H,P]\|,\|[H,[H,P]]\|`$. They may be obtained from local term norms by

```math
 b=2\sum_{X\cap S\ne\emptyset}\|H_X\|,\qquad
 h=4\sum_{X\cap S\ne\emptyset}\ \sum_{Y\cap(X\cup S)\ne\emptyset}
 \|H_X\|\|H_Y\|.
```

Set $E=s^2 b^{s-1}h/2$. For every route,

$$
\left|\sqrt{p_w(t)}-t^sL_w\right|\le E t^{s+1},\qquad t\ge0 .
$$

Indeed let $P_k$ project on the $`k`$th prefix, $P_k(u)=e^{iuH}P_ke^{-iuH}$. In the Heisenberg picture the route amplitude acts by $P_s(st)\cdots P_1(t)P_0$. Replace each $P_k(kt)$ by $P_k(kt)-P_k((k-1)t)$, starting with the leftmost factor. The subtracted term is zero by orthogonality at equal times. Each difference has norm at most $bt$ and differs from $it[H,P_k]$ by at most $(k-\tfrac12)ht^2$ by integration. Telescope the product. Its first term is $(-it)^sP_s H P_{s-1}H\cdots P_1 H P_0$, and the sum of the errors gives the stated bound.

Write $\mathcal W$ for the bracket routes and $M=2^{s-1}$. The contrast

```math
Z(t)=\sqrt{p_{w_*}(t)}-\sum_{w\in\mathcal W\setminus\{w_*\}}\sqrt{p_w(t)}
```

obeys $Z(t)\le M E t^{s+1}$ in any model with vanishing bracket, by the triangle inequality. In the target clock, forbidden intermediate words never occur. Therefore $`Z(t)\ge Wt^s-E_*t^{s+1}`$ for target constant $`E_*`$. For $`(M E+E_*)t\le W/2`$ these predictions are separated by at least $Wt^s/2$. A sharper direct observation is possible if exact forbidden-route probabilities are known.

To allow sampling error, estimate every joint probability within $\eta=(Wt^s/(8M))^2$. Each square root errs by at most $\sqrt\eta$, so the contrast error is at most $Wt^s/8$. Comparing with the midpoint of the two bounds separates the hypotheses. By Hoeffding's inequality and a union bound, $\lceil\log(2M/\delta)/(2\eta^2)\rceil$ independent runs suffice at risk $\delta$ since each run can be sorted into route categories. This cost can be prohibitive. The bound assumes the given norm limits, a common timing convention and ideal repeatable projective readings. At an uncontrolled time a slower many-step process could imitate a direct transfer.

## 4. The price of a common bank

Suppose $`\sum_{X\ni v}\|H_X\|\le J`$ at every site. Take $`d_{aj}=\|B_{aj}\|`$. Its row and column sums are at most $J$ by compression of the two-site terms. For the target with fixed strengths the bracket argument implies

$$
W\le 2^{s-1}\sum_j\prod_{a\in S}d_{aj}
\le 2^{s-1}\sum_j\left(\frac{\sum_a d_{aj}}{s}\right)^s
\le\frac{2^{s-1}J^s}{s^{s-1}}.
$$

The first inequality uses the norm bound for a commutator at each stage and remains valid for arbitrary additional bank dynamics. In particular

$$
J\ge(s/2)^{1-1/s}W^{1/s}.
$$

For an [R386 clock](../Draft-R386/Count.md) of rate $g$, the ladder norm gives $W=g^s s!/e(S)$, with $e(S)$ the number of legal orders in the component. Other components are independent because the prerequisites and fixed strengths factor. The component rate follows from the same imbalance law by holding other components fixed. For a chain $e(S)=1$ and $c_a=g\sqrt{a(s+1-a)}$ for $a=1,\ldots,s$. Thus $J$ must be at least asymptotically $g s^2/(2e)$, with $e$ here Euler's number.

**Attainment in order of growth.** Store the chain's remaining charge in one bank with levels $0,\ldots,s$ and use

```math
H=\sum_{a=1}^s \bigl(|1\rangle\langle0|_a\otimes B_a+
|0\rangle\langle1|_a\otimes B_a^\dagger\bigr),\qquad
B_a=c_a|s-a\rangle\langle s-a+1|.
```

Starting at charge $s$ in the bank with blank marks, the only accessible words are prefixes. The bank always stores $s$ minus the number of marks, and the Hamiltonian on the joint code is exactly the target. The budget at the bank is $\sum_a c_a\sim \pi g s^2/8$ by the semicircle integral. The first perfect blank-to-full time is $\pi/(2g)$ by the binomial ladder law. Consequently its best order of growth under pairwise interactions at fixed $J$ is $s^2/J$. This statement requires the exact clock dynamics, not merely the ability to fill the register once. A bank storing a fixed total charge makes different counts orthogonal in the bank. Tracing it out loses their coherence. The logical dynamics is on the joint states.

**Distributing the charge.** Give each mark a private two-level companion. Encode logical zero as $|01\rangle$ and one as $|10\rangle$. Replace a mark flip by the exchange $F_a=|10\rangle\langle01|+|01\rangle\langle10|$ on that pair. For a chain use

$$
H=\sum_{a=1}^s c_a F_a(n_{a-1}-n_{a+1}),\qquad n_0=1,\quad n_{s+1}=0 .
$$

Every term after expansion touches at most three qubits, conserves charge and implements the same prefix clock. Each site has incident budget at most $5\max_a c_a$ by counting its own two contributions and neighbouring checks. Conversely any exact implementation with physical mark $a$ has $J\ge c_a$ because only incident terms can change that mark. Thus the three-site time scale is $s/J$. The extra sites are initialized with charge and have to be restored if the device is reused.

More generally in this particular two-rail encoding the minimum interaction order is exactly $2+\max_a\max(|L_a|,|U_a|)$, where $L_a,U_a$ are the immediate predecessors and successors. For sufficiency replace $X_a$ by $F_a$ in [the split extension](../Draft-R387/Boundary.md#2-a-sharp-minimum-graph). For necessity the mixed differences of the flip amplitude in the predecessor bits used there remain nonzero. Both physical qubits of $a$ must change and the amplitude must depend on at least one rail of each indicated control. The target word may be illegal, in which case the matrix element vanishes by invariance. Reverse the argument for successors. Under both R387 tests at most four sites per term therefore suffice. Negative amplitudes outside the legal records are allowed.

## 5. When are exactly $s+1$ states enough?

Assume a connected clock realized on an invariant joint code in one fixed total charge sector. Each legal word is represented by that physical word times a bank vector, and the Hamiltonian acts exactly as the logical generator. Count all bank degrees of freedom. If the bank has total dimension $s+1$, the common-supplier theorem leaves just one state per remaining charge. A mark's upward amplitude magnitude then depends only on the count, whenever that mark is absent.

For fixed positive legal strengths, this minimal bank is possible precisely for **successive layers of independent marks**. Each mark in an earlier layer must precede every mark in a later one. To prove necessity, suppose $`x<y`$ and some $z$ is incomparable with both. Choose $x$ immediately below $y$ by moving along a saturated chain if needed. Put in $I$ all strict prerequisites of $y$ except $x$, together with all strict prerequisites of $z$. Then $I+x$ and $I+z$ are legal, have the same count and both lack $y$. Only the former permits adding $y$. This contradicts the one-dimensional charge sectors. In the absence of this three-element pattern, equality or incomparability is transitive, and its equivalence classes are linearly ordered layers. Conversely give each $B_a$ the matrix element $c_a$ between consecutive bank levels for each upward count step in its layer and zero elsewhere. All permitted additions and removals work, with no leakage. This proves sufficiency.

For a connected clock passing A and B, the only possibilities at this minimum are a chain or a chain with one incomparable pair in its centre. To see this normalize $g=1$. A layer of $h\ge2$ marks after $r$ earlier marks must have equal squared strengths $w$ by symmetry and [uniqueness](../Draft-R386/Count.md). After $k$ of the layer are filled, $`0<k<h`$, the imbalance is $(h-2k)w=s-2r-2k$. For $h\ge3$ this forces $w=1$, $s-2r=h$. Just before the layer the imbalance is $h$ minus the removable weight of the previous layer, forcing $r=0$, hence the whole order would be an antichain. For $h=2$ one obtains $s=2r+2$, so a pair can occur only in the middle. The example exists. Give both central marks squared strength $(r+1)(r+2)/2$ and keep ordinary chain weights elsewhere. The imbalances at the two surrounding grades and the central grade agree with the clock law. A pair alone is disconnected.

An arbitrary finite order with fixed strengths can always use one bank with one basis state $|I\rangle_B$ per ideal, of charge $s-|I|$. Make $B_a$ carry $|I\rangle_B$ to $c_a|I+a\rangle_B$ on each allowed addition and to zero otherwise. This upper bound can be exponential. It writes the entire rule into one site, leaving the physical origin of such a site unexplained.

**A test of the premises.** With two marks one three-level bank already supports both an ordered chain and a counterexample to the maximal interference assumption. Set $x=\sqrt\alpha$, $y=\sqrt{2-\alpha}$, $0<\alpha\le2$, and

$$
B_1=x|1\rangle\langle2|+y|0\rangle\langle1|,
\qquad B_2=y|1\rangle\langle2|+x|0\rangle\langle1|.
$$

Use the pairwise Hamiltonian of section 4, starting with two units in the bank. For $\alpha=2$ this is the ordered chain on the accessible states. For $\alpha<2$ this realizes [R387's two-mark example](../Draft-R387/Order.md#5-two-switches-that-settle-the-logical-issue). At two intervals of length $\pi/4$ the coherent joint probability is $1/4$ for all these models. Distinguishing the first move gives probabilities $\alpha^2/16$ and $(2-\alpha)^2/16$ for the two successful routes. This includes $\alpha=1.8$, which passes A and fails B. Exact conservation, pair interactions and a small bank therefore leave the choice of interference law open.

## 6. Scope and checks

The general distinction between absolute and relational encodings is discussed by Bartlett, Rudolph and Spekkens in [Reference frames, superselection rules, and quantum information](https://arxiv.org/abs/quant-ph/0610030). The earlier [spare-site experiment](../Draft-R374/Port.md) used one hopping interaction to make a comparison between particle counts. Here each increment of the observer's record is itself charged. We supply the tensor factors, the meanings of their charges, the time law and the ideal readings. No common spacetime, independent physical clock or charge of human memory has been derived.

[The replay](bank.py) enumerates 407 naturally numbered orders through size five, tests the single-level condition in both directions, and checks 3,055 bracket words over the 204 connected orders. It also checks chain brackets, split-bank cancellations, asymptotic budget examples, the three-level counterexample and 200 finite-amplitude bounds. The examples use exact enumeration and small numerical matrices. The general results are mathematical arguments for review, with no experiment or Lean verification claimed here.
