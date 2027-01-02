# What a detector must ignore to produce a quadratic score

**Daniel John Murray · The Bounded Observer · R555 · 1 January 2027 · Local research draft**

[Proof](Split.lean) · [Calibration experiment](Device.md) · [Finite rivals](Failures.md) · [Replay instructions](README.md)

Suppose two piles of identical tokens go to a detector. One output responds only to the combined pile. At the other output we add a token to each pile at once. The change may be nonzero, but is always the same for that token, regardless of what was already there.

If the two outputs account for the two original readings, these properties leave surprisingly little freedom. Every single-pile reading is a baseline, a sum of individual contributions and a quadratic score. The pair coefficients of that quadratic score form a positive semidefinite matrix. The proof starts with counts. No norm, angle, negative pile, real-valued input control or continuity assumption on the detector is needed.

This replaces the **assumed quadratic score** in [R553](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R553/Flags.md) with two restrictions on how the outputs may change. The restrictions have real content. A device can conserve all readings and fail them. The representation theorem is conditional on the availability of such devices, even for arbitrarily long finite lists. The result alone cannot establish that nature supplies them.

## 1. The two observations

Lists have an associative and commutative operation $+$ with an empty list $0$. A repeated token is another **alternative in one preparation**. Repeating independent trials only estimates the score more precisely. Let $F(x)$ be the input score. Use a common scale, even when an input or output is very weak. The first output is $A(x+y)$ and the second is $R(x,y)\ge0$. Require

$$
F(x)+F(y)=A(x+y)+R(x,y),
$$

$$
R(x+t,y+t)-R(x,y)=R(t,t)-R(0,0).
$$

The first equation combines total accounting with insensitivity of the first output to the division of the list. The second is a **measurable change** in the second output. Checking it for each kind of added token in every background suffices. Add a longer packet one token at a time and telescope, including on an initially empty pair. In an apparatus with a finite capacity these conditions can be tested only within the accessible range.

We allow nonzero baselines and a charge for adding matched alternatives. We do not prescribe $A(s)$ as a fraction of $F(s)$, or assume that identical lists cause no rejection. The abstract algebra uses nonnegativity only on the second output. The two-way reconstruction also asks that both other readings be nonnegative. The equations describe unnormalized readings. A fixed maximum probability cannot serve as one universal unit for a score that grows quadratically.

## 2. How the square appears

Write $\Delta_t(x,y)=R(x+t,y+t)-R(x,y)$. Subtract the two accounting equations before and after adding $t$. Compare $(x,y)$ with $(x+y,0)$. The first output cancels because its total is the same. The result is

$$
I_3(x,y,t)=F(x+y+t)-F(x+y)-F(x+t)-F(y+t)+F(x)+F(y)+F(t)-F(0)
=\Delta_t(x+y,0)-\Delta_t(x,y).
$$

The right side vanishes. Consequently

$$
B(x,y)=\frac{F(x+y)-F(x)-F(y)+F(0)}{2}
$$

is additive in each argument. This is the measured excess from putting two lists together, divided by two. With $Q(x)=B(x,x)$, both $L(x)=F(x)-F(0)-Q(x)$ and $C(x)=R(x,x)-R(0,0)$ are additive. The common-increment hypothesis gives additivity of $C$ directly. For any finite menu $e_i$ and ordinary multiplicities $n_i$ the result is

$$
F\left(\sum_i n_i e_i\right)=F(0)+\sum_i n_i L(e_i)+\sum_{ij} n_i n_j B(e_i,e_j).
$$

A duplicate test on each generator, $F(2e_i)-F(0)=4[F(e_i)-F(0)]$, is necessary and sufficient for its individual linear term to vanish. Without those tests the pair excess $B$ is still determined. In particular, **the result does not assert that every observed count is purely quadratic**.

## 3. Why the square cannot be negative

Put $\mathcal D(x,y)=B(x,x)+B(y,y)-2B(x,y)$. Compute the same first output using $(2x,2y)$ and $(x+y,x+y)$. The unknown first-port function drops out of the difference. At every natural repeat count $m$,

$$
R(2mx,2my)=2m^2\mathcal D(x,y)+mC(x+y)+R(0,0).
$$

If $\mathcal D(x,y)$ were negative, a sufficiently large finite experiment would predict a negative reading. Thus it is nonnegative. No limit of physical apparatus is postulated, but the proof needs the rules at unbounded finite counts. For a fixed cap one gets the explicit lower bound

$$
\mathcal D(x,y)\ge -\frac{C(x+y)}{2m}-\frac{R(0,0)}{2m^2},\qquad m>0.
$$

The [capped example](Failures.md) attains the leading error scale. If both nuisances vanish, no amplification is needed for the chosen pair.

Any signed integer vector is a difference of nonnegative multiplicities. Therefore $H_{ij}=B(e_i,e_j)$ has nonnegative quadratic form on all integer vectors. Clear denominators for rational vectors. Apply continuity only to the **constructed finite polynomial** to obtain positivity on all real vectors. The unknown detector was never evaluated at a negative or irrational count.

Conversely, every real symmetric positive semidefinite matrix admits such readings. On integer lists take the quadratic score of the matrix, give the first output half the score of the sum and the second half the score of the difference. This proves the exact single-menu equivalence in the Lean theorem `tested_iff`. It does not mean a given physical detector must implement that particular split. Odd-count responses retain a freedom described in [Failures](Failures.md).

## 4. One matrix description for all journeys

Use the journey operations of [R547](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/relay-2027-01-01b/Draft-R547). Labels form a monoid with idle and involutive reversal that reverses composition. A journey routes labelled strands by permuting endpoints. Comparing journeys $i,j$ gives a multiset $X_{ij}$ of words round the relative cycles. The measured excess in every menu must depend only on this multiset, so $B(e_i,e_j)=S(X_{ij})$. This cross-menu consistency could fail if a record of the preparation survives elsewhere.

Let $`d=S(\{1\})>0`$ and $r(X)=S(X)/d^{|X|}$. The other requirements are

1. Adding an idle leaves $r$ unchanged.
2. For packets of at most two words, including repeats, $S(Y+Y)+S(Y+\bar Y)=2S(Y)^2$, where the bar reverses each word.
3. Every finite journey menu has nonnegative readings of the stated kind with the given pair excesses. Each menu admits arbitrarily large finite multiplicities.

**Theorem.** These requirements are equivalent to existence of one finite complex matrix model of the prescribed type whose real cycle records equal $S$ on every multiset. Whole reversal follows from symmetry of $B$ by comparing a list of words with an equally long list of idles. Normalization at the empty packet follows from the idle rule and the one-idle reading. The all-menu positivity just proved supplies the input to R553. The reverse implication constructs the canonical two outputs for each menu from its matrix table. See **devices_iff** and **reconstruction** in [Split.lean](Split.lean).

The theorem represents the excesses. It leaves the additive terms and apparatus outside that representation. Different menus can have different devices. The physical availability of consistent devices and the cycle and duplicate rules remain assumptions. An arbitrary matrix of scores, without those rules, gives no such reconstruction.

## 5. A finite prediction with two protected records

The [R554 certificate](Markers.lean) uses four joint bins for Alice only, Bob only, both and neither. Alice's yes probabilities on the two routes are $9/16,1/16$, Bob's are $1/16,9/16$. Let $p_c,q_c$ be the two yes/yes coincidence probabilities. Let $J$ be the balanced rejection rate. All bins and losses must be tracked on the same exposure scale.

Apply the new test separately to each exclusive bin's rejected score. Use $x$ for the favoured route and $y$ for the other. The roles of the routes swap in the second bin. Write $f=F-F(0)$, with direct rejected scores converted to the convention in [Device](Device.md). Define

$$
M(x,y)=2 I_3(x,y,y)+I_3(x+y,y,y)+3[f(2y)-4f(y)] .
$$

Even for arbitrary $F$ one has

$$
3f(x+y)-f(x+3y)=2f(x)-6f(y)-M(x,y).
$$

Only the duplicated **other** route requires calibration here. With $M_a,M_b$ for the two bins, the marginal laws above, nonnegative rejected scores and the stated conversions, the [formal bound](Split.lean) is

$$
J+\frac{M_a+M_b}{12}\ge\frac18+\frac{p_c+q_c}{3}.
$$

Under the common-addition rules and zero duplicate defects this recovers the strengthened R554 result without postulating quadratic response at every weight. For uncertainty analysis use a simultaneous upper bound on the left and a lower bound on the right. If the margins are uncertain replace $1/8$ by $[P_A+Q_B-3(Q_A+P_B)]/6$ with appropriate simultaneous limits, where $P_A$ is Alice's yes rate on route P and similarly for the others.

**Avoiding a tautological test.** Computing $M$ from the response curve being tested merely rearranges the data. Predict using independent calibration runs, measured output increments and bounded failures of the accounting equations. The theorem **observable** retains all four accounting residuals. A uniform error $\epsilon$ per accounting equation and an absolute mismatch at most $\eta$ between the two increments give $|I_3|\le\eta+4\epsilon$. With duplicate error $\delta$, each bin has $|M|\le3(\eta+4\epsilon+\delta)$ if the same limits apply to both stages. Check the balanced rate on held-out launches. Stationarity and the equivalence of preparations also require tests.

The [late tag example](Device.md) takes a different route to the same contrast. It exhibits a standard quantum implementation and a counterexample to inferring its branch calibration from the unchanging earlier record alone. The example uses normalized quantum amplitudes and Born probabilities for feasibility. Neither implies that the two operational rules are forced in the world.

## 6. Relation to prior work

The third difference is related to [Sorkin's hierarchy](https://arxiv.org/pdf/gr-qc/9401003#page=6) for disjoint events. Here the inputs can include repeated instances of the same alternative. The decomposition into an additive term and a biadditive diagonal on a commutative monoid is established mathematics, as in [Stetkær, Corollary 15](https://pure.au.dk/ws/files/137584404/The_kernel_of_the_second_order_Cauchy_difference_on_semigroups.pdf#page=10). For strong positivity and Hilbert space representations see [Gudder, Theorem 6.1](https://arxiv.org/pdf/1011.1694#page=17). The [discussion of remote preparation](https://arxiv.org/pdf/1412.3361#page=10) is pertinent to the separate assumptions in the tag example.

The programme-specific step is a route from changes at two outputs, through a positive excess table with a measured background, to the existing single representation and the protected-record test. There is no priority claim. No physical data were collected.
