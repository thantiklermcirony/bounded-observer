# When does a count force an order of events?

**Daniel John Murray · Bounded Observer · R387 · 29 December 2026 · Written proof with selected steps checked in Lean**

[Learning the order](Returns.md) · [What physical neighbours follow?](Boundary.md) · [Calculations](returns.py) · [Output](returns.txt) · [Scope of the formal checks](README.md)

Suppose an instrument stores a string of marks. At each elementary move just one mark changes. We have no list of possible strings and no rule saying one mark must precede another. Could an observation about the *total number of marks* force all the possible strings to have exactly that description?

**Yes, under a demanding condition on the acceleration of the mean count.** An additional test of interference then selects how strongly the marks can change. The result concerns a specified class of finite systems. It distinguishes three questions.

1. Does an order of prerequisites have to exist?
2. If we know the order, what fixes the motion?
3. Could someone restricted to counting ever discover that order?

The first two have the conditional answers below. [The third has a negative answer](Returns.md) for a blank start with only count operations, even if the observations are adaptive. A modest number of distinct types of control suffices in an ideal model. The cost of implementing those controls matters.

## 1. A characterization

Allow a finite family $F$ of distinct subsets of $m\ge1$ marks, one orthonormal state per subset. Every mark varies somewhere. Use continuous quantum evolution with $\hbar=1$ and a fixed Hermitian generator

```math
K=D+X+Y,\qquad Y=X^\dagger,\qquad R|I\rangle=|I|\,|I\rangle.
```

$D$ is an arbitrary real diagonal potential. $X$ adds one mark. Any addition may be absent. The nonzero amplitudes can depend on the whole record and have arbitrary complex phases. Require a connected undirected graph of nonzero moves. No starting string, time of arrival, space, neighbour list, partial order or equality between amplitudes is specified. The bit representation, orthogonality, one-mark restriction, quantum law and way of measuring time **are** specified.

**Test A.** Whenever two preparations have the same initial mean count, they give the same initial acceleration of that mean. Allow all density matrices including coherent preparations. The initial velocities need not agree.

**Conclusion A.** The records are *all and only* the downward closed sets of a unique partial order on the marks. Every allowed one-mark edge is present. An empty and a full record exist. The potential is constant. Rephasing records makes every addition positive. Up to the scalar energy shift there is one clock scale $g>0$ with

$$
[Y,X]=g^2(m-2R).
$$

The magnitudes need not yet be independent of context.

**Test B.** Compare reaching full in $m$ short intervals from empty with and without a detailed record of the route. In both experiments require the count to increase by one in each interval. The ratio of leading success probabilities must equal the number $L$ of possible forward routes. Section 4 defines this test precisely. It is the largest possible gain from allowing those histories to interfere.

**Conclusion A+B.** Each mark has one positive strength in every context, up to the basis rephasing. We have exactly the [R386 clocks](../Draft-R386/Count.md). Their squared amplitudes are unique given the order and the time unit. Conversely each such clock passes both tests. A particular order may admit no solution. [The branching bound](Boundary.md#5-the-two-copy-law-restores-a-smallest-positive-graph) shows that every mark then has at most two immediate prerequisites and at most two immediate successors. With one physical qubit per mark an implementation on the permitted strings requires at most three sites per interaction term.

The extra premise B has real content. Two switches suffice to violate it while passing A. Neither test follows from the bare fact of finite observation.

## 2. The smallest interference experiment forces a square

The acceleration observable is

$$
A=-[K,[K,R]]=2[Y,X]+[D,X-Y].
$$

For any state, a mixture of a minimum-count and a maximum-count state has the same mean for an appropriate mixing probability. Test A and linearity force $A$ to be affine in $R$ as an operator. Equivalently one could test the diagonal values against that line and use the real and imaginary two-state superpositions to exclude off-diagonal entries. This is stronger than testing only definite strings in two copies. The part changing the count in the displayed formula forces equal potentials at every edge. Connectivity makes $D$ constant. Remove it.

Take two strings of the same size that differ by exchanging marks $a,b$. Their only possible common lower neighbour is their intersection $I$, and their only possible common upper neighbour is their union $U$. Write the two bottom amplitudes as $x,y$, the two onward amplitudes as $z,u$, respectively.

~~~text
                 U
              z / \ u
              I+a I+b
              x \ / y
                 I
~~~

A missing edge has amplitude zero. The vanishing off-diagonal entry of $[Y,X]$ gives

$$
x\overline y=\overline z u . \tag{1}
$$

Consequently any two moves up from the same state complete a square. The same holds for two down. Where all are present, $xz$ and $yu$ have the same phase. This conclusion uses the single-bit labels to guarantee there is at most one common neighbour on each side. Multiple hidden states with the same string would invalidate that step.

**A quantitative failure.** Suppose two edges from one side have magnitudes at least $\lambda$ but the other side does not close. Superpose the two middle states with equal magnitudes and opposite choices of a suitable relative phase. Their initial mean counts agree and their accelerations differ by at least $4\lambda^2$. For an unknown phase, the larger of the real and imaginary contrasts gives at least $2\sqrt2\lambda^2$. Thus an independently justified minimum edge strength turns approximate agreement into a sharp test of missing edges. Weak edges without such a bound can be invisible.

## 3. From the square to a world of prerequisites

Allow a step to stay still. A path adding marks from $P$ to $Q$, and one extra possible step from $P$ to $T$, give a path up from $T$ to $Q\cup T$ and a step there from $Q$. Slide the extra step along the path, completing a square at each edge, doing nothing where the two steps coincide. Repeating for a second path shows that any two upward paths from the same start can continue to their union. Reverse the construction for downward paths and intersections. [Diamonds.lean](Diamonds.lean) checks these path inductions in a general ordered setting.

Choose any minimum-size record $B$. Every record has a descending path to $B$. Indeed, propagate this statement along an undirected path from $B$. A new vertex above the previous one descends to it. For a new vertex $T$ below the previous one, slide that single downward step along the known descent to $B$. Its endpoint is $B\cap T$, reached by at most one downward step from $B$. Minimality forces $B\cap T=B$. This proves the induction. Thus $B$ is contained in all records and must be empty since every bit varies. Dually the full record exists and can be reached by ascent from anywhere.

All records now have common bottom and top. By the path argument, $F$ is closed under union and intersection. If $S\subseteq T$ are records, the same argument from the bottom gives an ascending path from $S$ to $T$. A difference of one bit therefore gives a genuine edge.

Define $a\le b$ if every record containing $b$ contains $a$. This is reflexive and transitive. A path from empty to full adds one mark at a time and separates any two marks, giving antisymmetry. Every record is downward closed. Conversely the intersection of all records containing $b$ is the set of prerequisites of $b$, including $b$ itself. Every downward closed set is a union of these intersections. It is therefore present, as [Records.lean](Records.lean) verifies. [Shape.lean](Shape.lean) combines the two square rules, connectedness and the single-bit premises into one proof of the record family and edge conclusions, including the existence of the two extreme records. The implication relation recovers the unique possible order since a principal downward closed set witnesses each failed implication.

Every forward path to a record is an ordering of its elements consistent with the prerequisites. Such paths are connected by adjacent swaps of incomparable marks. Move the desired first mark to the front by such swaps, then repeat on the suffix. Equation (1) makes the accumulated phase invariant under each swap. Give each basis state the phase of any path to it, relative to empty. This makes every edge positive. This basis choice can change the representation of other experimental controls and need not be a product of single-site phases.

The diagonal imbalance $[Y,X]$ is affine, positive at empty and negative at full. Write it as $g^2(\nu-2R)$ with $g>0$. Positivity gives $X^m|\emptyset\rangle\ne0$. Applying $Y/g$ to $(X/g)^{m+1}|\emptyset\rangle=0$ gives $(m+1)(\nu-m)(X/g)^m|\emptyset\rangle$ by the [lowering identity](../Draft-R386/Growth.lean). Hence $\nu=m$. This proves A.

## 4. What recording the route costs

Work in the positive gauge. For each forward route $\gamma$ let $a_\gamma$ be the product of its $m$ amplitudes. The following experiments start blank, wait a time $t$ between successive readings and accept exactly the counts $1,2,\ldots,m$. Keep the **joint probability** of acceptance, charging every rejected run.

* In the first experiment project on count alone, preserving coherence within each accepted sector.
* In the second resolve the entire string at each reading and sum the probabilities of the accepted histories.

The rank-raising block of $e^{-itK}$ starts at $-itX$. With $P_c,P_d$ the two success probabilities,

$$
\lim_{t\to0} \frac{P_c(t)}{t^{2m}}=C=\left(\sum_\gamma a_\gamma\right)^2=(m!)^2g^{2m},
\qquad
\lim_{t\to0} \frac{P_d(t)}{t^{2m}}=B=\sum_\gamma a_\gamma^2 .
$$

The last expression for $C$ follows by the ladder norm and the one-dimensional top grade. The ratio $C/B$ can never exceed $L$, since

$$
2(LB-C)=\sum_{\gamma,\eta}(a_\gamma-a_\eta)^2 .
$$

Equality is exactly uniform route amplitude. The normalized deficit $1-C/(LB)$ is the mean squared deviation from the mean route amplitude divided by the mean square amplitude. This does not bound the *worst* route uniformly in $L$. A rare discrepancy can be cheap in an average.

To apply equality to any square, take the same history to its bottom and the same continuation from its top. Cancel their positive factors. The two routes give $xz=yu$. Equation (1) gives $xy=zu$. Positive numbers with these two properties satisfy $x=u$ and $y=z$. [Routes.lean](Routes.lean) checks the deficit identity, equality and this algebraic step. Contexts admitting the addition of $a$ are connected by adding and deleting marks incomparable to $a$. Indeed, delete maximal optional marks down to the strict prerequisites of $a$. No optional mark precedes a required one. Each deletion sits on a square with $a$. Thus the strength of $a$ is constant across contexts.

Conversely one strength per mark makes every route product identical. For the clocks of R386 the exchange paths cancel, the imbalance is affine and the acceleration depends on the mean for all states. The uniqueness proof there applies. This proves the characterization.

**In principle only finitely many time settings are needed for B after A.** Put $S=(X-Y)/g$ and $H=m-2R$. In units $g=1$, $[S,H]=2K$ and $[S,K]=-2H$. Thus $e^{\pi S/4}H e^{-\pi S/4}=K$. Every frequency of the evolution is an integer of magnitude at most $m$ in the calibrated time variable $gt$, after dropping the scalar potential. With $m$ equal steps the probabilities are trigonometric polynomials of degree at most $2m^2$. Values at $4m^2+1$ equally spaced points over one period determine the leading coefficients by discrete Fourier inversion. This is a statement about exact probabilities. Estimating high derivatives from noisy data can be extremely expensive. Counting the routes also requires knowledge of the support, or an independent count of $L$. There is no efficient model-certification claim.

## 5. Two switches that settle the logical issue

Take all four strings. In the diagram let $x=z=\sqrt{\alpha}$, $y=u=\sqrt{2-\alpha}$ with $0<\alpha<2$. Test A holds for the entire family at $g=1$, including all rank superpositions. All count-only experiments from blank in [Returns](Returns.md) agree. Yet $C/B=4/(\alpha^2+(2-\alpha)^2)$ reaches two only at $\alpha=1$.

Use just two intervals of length $\pi/4$, and accept count one then count two. The coherent probability is $1/4$ throughout. The detailed probability is $(\alpha^2+(2-\alpha)^2)/16$. Indeed the normalized middle vector coupled to blank and full has components $x/\sqrt 2,y/\sqrt 2$. Its orthogonal mate is stationary. The probability of passing each step in the coherent ladder is $1/2$. Resolving which middle record was reached multiplies the joint probability by the sum of fourth powers of those components.

| $\alpha$ | Count only | Detailed | Coherent gain |
|---:|---:|---:|---:|
| 1 | 25% | 12.5% | 2 |
| 1.5 | 25% | 15.625% | 1.6 |
| 1.8 | 25% | 20.5% | about 1.22 |

There is a separate reason to require coherence in A. Reverse the sign of just one edge in the uniform square. All four definite accelerations remain unchanged but the two middle superpositions can differ in acceleration by eight. The [verifier](returns.py) checks the examples, Fourier recovery and the square condition against all subsets of possible cube edges through three bits, retaining connected supports with every bit varying, without requiring blank. In the three-bit case 2,367 such supports give exactly 19 passing graphs, one per labelled partial order.

## 6. Relation to established mathematics

The order-ideal representation, diamond equations and ladder algebra have established precedents. See Donnelly on [diamond-coloured modular and distributive lattices](https://arxiv.org/abs/1812.04434), Proctor on [the classification of representations on posets](https://doi.org/10.1016/0001-8708(86)90095-2) and [R386's discussion](../Draft-R386/Count.md). Here we use the observer's tests to work backwards from an unspecified connected subgraph of the bit cube. We give no claim of priority for the underlying algebra or classification. The theorem does not recover the bit encoding or quantum evolution from boundedness alone. It gives a way of asking which parts of a proposed dynamics really follow once those inputs and the tests are granted.
