# What equilibrium remembers, and what only a change can tell us

**The Bounded Observer · R167 · Research in progress**

[Start with the interactive example](index.html) · [Strongest measurement result](Twin.md) · [Direct Lean theorem](Ledger.lean) · [Reproduce the work](Checks.md)

**Can an observer inside a world recover its law of motion from the state it settles into?** Two worlds in this calculation have the same parts, the same conserved quantity and the same equilibrium for every positive product input with the same conserved mean. They disagree about whether two motions match. An internal comparison can leave a mark under one law that is impossible under the other, at *every* elapsed time for the matching law.

There is a broader result. Give the observer two independently prepared systems, a prepared comparison bit, a set of known reference interactions and control of their relative strength. With repeated trials, the observer can recover the coefficients of an unknown generator within that set **without reading the elapsed times or knowing the initial equilibrium populations**. The observer can also test whether the set left something out. This is a conditional mathematical reconstruction. A physical implementation, the origin of the available interactions and the selection of our universe's laws remain open.

## Read in this order

| Question | Answer in this edition |
| --- | --- |
| What does a stationary local record imply? | [From the One Law to a conserved operator](Ledger.lean), with the assumptions unpacked below. |
| Can we infer the parts and count the conservation laws? | [Exchange readings](Access.md) identify factors and conserved directions under access and completeness tests. |
| Why should repeated experiments settle at all? | [Entropy accounting](Equilibrium.md) and the [positivity proof](Interior.md) give geometric convergence from a positive product without putting the starting state back in. Independent preparations remain essential. |
| What if everything, including the controller, must be reversible? | [The finite cycle](Cycle.md) gives an exact average and local Gibbs limit. The whole system returns to its start. |
| Which motion survives the test? | [Two four-site laws](Chain.md) and the [interactive comparison](index.html) show the difference and the blind cases. |
| Can we find errors in our own list of interactions? | [Two-copy comparison](Twin.md) turns a bit frequency into a reconstruction and a lower bound on the omitted part. |
| What does it cost to record a result? | [Memory and control](Records.md) derives copying limits and a finite-controller obstruction for charge-changing probes. |
| When do three independent directions emerge? | [The two tilted preparations](Edge.md) select the spin algebra under a finite stability criterion and bracket closure. A missing question can imitate it. |
| Does that internal cone determine where a message can go? | [First arrivals](Route.md) separate three contact graphs with identical equilibrium. One tick identifies the direct neighbors in this model. |
| Do the same readings force spacetime geometry? | [Light cones and redshift](Gravity.md) gives a test with a sharp boundary and an explicit failed table. |

## 1. Start at the original law

The [pinned One Law theorem](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) concerns a complex loop count $W$ on a monoid with a star operation. A specific positivity condition on all its exchange counts is equivalent to a finite complex matrix realization with $W$ as trace. The condition is stronger than the statement that a human has limited memory. Its physical applicability is a hypothesis.

[Ledger.fromLaw](Ledger.lean) starts with this law. Add a reversible word $u$ and a labelled family of sharp questions $e_i$. Each is self-adjoint, idempotent and has count one. The total count $W(1)$ equals the number of labels and the pair overlaps have zero squared count for distinct labels. Supply positive local factors $r_a(i)$ with $p_i=\prod_a r_a(i)$. In the physical interpretation the labels are a product basis and these are independent local probabilities. The formal calculation needs only their positive factorization.

The transition weights are themselves loop readings,

```math
B_{ij}=\mathrm{Re}\, W\!\left((e_i u e_j)^*(e_i u e_j)\right).
```

The sharp questions become a complete set of orthogonal projections $P_i$. The matrix for $u$ is unitary. The weights are nonnegative with row and column sums one. Suppose each local log mean is unchanged, $`\sum_i(Bp)_i\log r_a(i)=\sum_i p_i\log r_a(i)`$. Unchanged local populations suffice when the factors refer to the respective local outcomes. Then [Balance](Balance.lean) gives

$$
0=\sum_{ij}B_{ij}\left[p_j\log(p_j/p_i)-p_j+p_i\right].
$$

The bracket is nonnegative and zero only for equal positive arguments. Hence $P_i U P_j=0$ whenever $p_i\ne p_j$. Every operator $\sum_i f(p_i)P_i$ commutes with $U$. In particular the state and its negative logarithm commute. **The latter is additive for a product input.** A correlated input with unchanged marginals can evade this inference. Approximate equalities need error bounds, such as those in [Access](Access.md).

## 2. A finite arithmetic consequence

Take a fixed partition with local dimensions $d_j$ and a nonuniform, full-rank stationary product. Suppose the space of additive conserved Hermitian operators, modulo scalars, has exactly one dimension. Choose each site's eigenbasis and subtract a reference value from each list of local negative log probabilities. Write the $m=\sum_j(d_j-1)$ remaining gaps in a vector $v$.

For every nonzero transition, equality of the total costs gives a row equation in $v$ with coefficients $0,1,-1$. Conversely a solution of all those equations gives a conserved diagonal additive operator by checking each matrix entry. Thus the integer row matrix has rank $m-1$. Select $m-1$ independent rows. Their alternating maximal minors give a nonzero integer kernel vector. Divide by its greatest common divisor to obtain a primitive vector $h$. For $m=1$ take $h=(1)$. Necessarily

$$
v=\theta h,\qquad \theta\ne0 .
$$

If each selected transition changes at most $k$ sites, each row has norm at most $\sqrt{2k}$ and Hadamard's determinant bound gives $|h_j|\le(2k)^{(m-1)/2}$. For binary sites replace $2k$ with $k$. The same proof uses nonzero entries of a continuous generator when conservation holds for the entire flow. A finite-time step can connect more sites than its generator.

This predicts commensurate log odds under the hypotheses. In particular the conjugation flow generated by the negative log state returns after parameter $2\pi/|\theta|$. This is a **modular** parameter. Identifying it with elapsed physical time would be a further law. For the broader question of time defined by a state see [Connes and Rovelli](https://arxiv.org/abs/gr-qc/9406019). Within the [chain](Chain.md) the negative log state generates no exchange of occupations, whereas either physical generator does.

For positive binary gaps, a move changing at most two sites can only exchange equal costs. A connected graph of such exchanges therefore gives equal gaps. Allowing the particular three-site moves of the chain forces $1,1,2,3,5,\ldots$. The interaction list carries physical information. The integer theorem supplies a conditional test of that list and of the single conserved direction.

## 3. What the observer learns by looking for a missing term

The chain has just one nontrivial additive conserved direction and 35 real generator directions compatible with that charge after removal of the identity. We tested two of those possible generators. Their equilibrium occupations agree at $1/3,1/3,1/5,1/9$ for mean charge $7/5$.

* In the [one-register example](Chain.md) the reference bit reads one half the time. The test bit reads one half or one sixth, depending on the generator and the specified timing mixture.
* In the [paired version](Twin.md), the matching law has exactly zero ideal clicks at every time. For the detuned law the click probability is $[1-\cos^6(gt)]/2$ with prepared conditional equilibrium inputs. Exact return times hide the difference.
* In the [full reconstruction](inverse.txt), calculated probabilities at two strengths recovered all 35 coordinates with error below $0.000004$ in four constructed cases. Removing one direction left the aligned law compatible. The detuned law failed the reduced description under both timing distributions. These are simulated probabilities with a stated precision allowance. The shot cost of resolving such small errors could be prohibitive.

The squared-distance geometry in that reconstruction is derived from the variance of *differences of generators*. It tells us when a Euclidean representation is justified and what its coordinates mean. It says nothing by itself about distances in space.

## 4. The obstacle to a universal geometry

For a fixed single conserved direction, every equilibrium in the positive family has negative logarithm equal to a scalar plus $\theta Q$. Resolve the same ordered transitions in its common eigenbasis. All rows of log population ratios are multiples of one vector. Such a table has rank at most one. It cannot identify independent spatial directions of a Lorentz cone. Searching for them in that table would keep measuring the temperature parameter.

Adding more independent conserved directions permits richer tables. It does not guarantee a Lorentz cone. [Gravity](Gravity.md) constructs a four-by-four positive table with all 24 ordered triangle checks passing and no Lorentz realization in any dimension. In its family, the precise threshold for a timelike fit is $r<1/\sqrt2$. A separate reciprocity assumption gives a positive route to the cone, and a calibrated frequency standard is required for the redshift interpretation.

[The stability test](Edge.md) gives a positive result for a different set of costs. If the complete algebra of conserved questions has at least two independent directions and passes a finite strength test for stable response, it has exactly three. Its expectation values fill a ball. Positive scalar offsets of those questions form a Lorentz cone with one scalar and three internal coordinates. The directions have the brackets of spin. They cannot be equated to three commuting translation generators.

[First arrivals](Route.md) tests that identification. On 64 two-level sites the same complete set of additive conserved quantities and every equilibrium response survive three different contact graphs. The furthest first signal takes 32, 8 or 6 ticks. The topology of the contacts is extra information, and the observer can measure it by following a local disturbance. **The next physical question** is what constrains those contacts and makes a single signal geometry possible across different carriers. The present results do not derive Einstein dynamics, the particle list, the universal interactions or the emergence of experience.

## Scope

These arguments use finite systems, ideal comparison operations and explicitly specified preparations. The seven Lean files contain 46 named results including supporting lemmas. The matrix analysis, positivity construction, controller design, statistical bounds and physical interpretation have separate written arguments. [Checks and reproduction](Checks.md) identifies precisely what was checked. There are no new laboratory observations in this edition.
