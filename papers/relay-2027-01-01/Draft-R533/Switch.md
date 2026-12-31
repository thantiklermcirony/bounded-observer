# When the first answer changes, what can the middle answer tell us?

**Daniel John Murray · Bounded Observer R533 · Research draft for review**   
[Lean from the One Law](Return.lean) · [Lean scan theorem](Scan.lean) · [Matrix controls](scan.py) · [A whole word](Order.md)

Can an observer obtain an independent challenge by questioning the same physical carrier whose memory could spoil the test? A pair of ordinary sharp operations suffices on the part of the carrier outside the joint sign eigenspaces. The protocol sometimes produces no question. The frequency of that failure is part of the result.

## 1. What is granted

Use complex linear histories with composition, reversal, identity, and weight positive on $`f^*f`$. In the inner product $`\langle f,g\rangle=W(f^*g)`$ quotient out null histories, which remain null under left composition by Cauchy–Schwarz against $`a^*af`$. Normalize the launch $h$ to length one. A sign question $A$ is a reflection, with two **specified** branch maps $P_a=(I+aA)/2$, $a=\pm1$. They are complementary orthogonal projections. Branches compose in time order with the first on the right. Their squared norms give frequencies. All relevant uncontrolled memory must be included in the model. No dimension, tensor decomposition, coordinates, distance or external random settings are used for the scan.

The observer can retain signs in an isolated classical record. Read that record only in its prescribed basis. Other equipment has access to the returned carrier and any stated public information. It does not obtain the private record, any copy of it, or an additional unmodelled signal. Before disclosure, future controls must be the same on branches being compared. This restriction is essential. An observer allowed to read the chosen question can of course predict it.

**Independence in this paper** means that, conditional on release and the stated public transcript, the question is uniform and every possible subsequent readout of the returned carrier has the same distribution at every question value. This covers inaccessible extensions already included in the histories. It does not assert absence of a hidden variable outside the model. Only an explicitly retained comparison with the original state can establish non-disturbance.

## 2. The elementary operation

Ask $A$, then $B$, then $A$ again. If the last sign is opposite the first, keep the middle sign as the question. Announce the first and last signs, but withhold the middle one. Write $Q_b=(I+bB)/2$. For every launch,

$$
P_{-a}Q_+P_a+P_{-a}Q_-P_a=P_{-a}P_a=0.
$$

Thus the two returned maps are negatives of one another. Their probabilities agree and so do **all** their future branch probabilities, even after an arbitrary common continuation. In each nonzero accepted branch the middle sign is exactly fair. This is stronger than agreement of its two frequencies in a histogram. No fixed launch, angle calibration, pure carrier or assumption that the apparatus has forgotten the past enters that identity.

In fact, in any ordered experiment with earlier map $M$, two middle maps $K_0+K_1=I$ and final filter $F$ with $FM=0$, the maps $F K_0 M$ and $F K_1 M$ are opposite. The middle operation can be unsharp. A final event that is impossible when the middle question is skipped supplies the cancellation. With a history-dependent implementation the condition must hold on the full branch maps, including the history memory.

In [Return.lean](Return.lean), the result starts directly from the project's [One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). For marked journeys $b,c$ test

```math
\sum_{i,j\in(b,c)} W(i j^*)-\sum_{i\in(b,c)}(W(i)+W(i^*))+W(1)=0 .
```

Sums are over the two labelled entries, counting multiplicity. The representation theorem turns the left side into the squared Hilbert–Schmidt norm of $Q(b)+Q(c)-I$. The second test $`W(d a (d a)^*)=0`$ kills the skipped path. The theorem **Inside533.Return.sameFuture** proves equality of the weights for arbitrary launch and continuation around a product of any number of these paired paths interleaved with identical steps. This use of the full One Law concerns actual marked journeys satisfying the two tests. It does not assert that all formal linear combinations are implementable. Physical outcome probabilities additionally need completeness of the instrument. The direct projection proof above needs only the single-history positive form with the specified operations.

## 3. A complete test for a finite family

For $m$ sharp questions let $\mathcal C$ be the orthogonal sum of their joint sign eigenspaces, including eigenspaces that have dimension greater than one. Equivalently it is the span of vectors with definite answers to every question. There are only finitely many possible sign tables, even in an infinite history space. The joint space and its orthogonal complement are invariant under every branch.

Use this fixed schedule. Number questions in the order introduced.

1. Read question 1.
2. For each new question $j=2,\dots,m$, visit $i=j-1,\dots,1$ in descending order. Read the triple $i,j,i$ at each visit. Stop at the first change of endpoints and keep its middle sign privately.
3. If no triple changed in that block, read $j$ once. Continue on the same carrier. If the schedule ends without a change, declare no output.

This version uses at most $m+3\binom m2$ readings. Redundant consecutive readings can be merged. The choice to continue depends only on equality of the endpoints. Record the entire prefix and both endpoints of the successful triple as public information.

**Theorem.** The scan has zero chance of releasing a bit exactly when $h\in\mathcal C$. When it releases a bit it has the independence property of §1. The family supplies a bit on some launch exactly when some pair of projections fails to commute. More strongly, on any launch with support outside $\mathcal C$, every finite number of independent bits can be supplied with positive probability.

**Proof of the zero criterion.** A vector with a joint table follows only that table. A sum of such vectors has no changing branch by linearity. For the other direction suppose every changed branch vanishes. A failed triple with fixed first sign $a$ satisfies

$$
P_a Q_b P_a v=Q_bP_a v
$$

for both $b$, because its opposite endpoint branch is zero. When all branches of this triple fail to change, its returning vectors sum to $v$ as amplitudes. Any property defined by vanishing of subsequent changed paths is closed under addition. Consequently, if a whole block is silent on $v$, every suffix of that block is silent on the **original** $v$ as well.

Suppose $v$ already has definite answers to all older questions. For an older $i$ let $a$ be its answer. Skip to its triple in this block by the preceding addition argument. The displayed identity now says $P_a Q_b v=Q_b v$. This holds for every older question. So both new branches $Q_b v$ retain every old answer and have definite new answer $b$. They also satisfy the remaining silent-scan conditions by skipping to the final reading of $j$ in the block. Starting with the first reading, recursively split each vector this way. At the end the launch is a finite sum of vectors with definite complete tables. This is the argument checked as **Inside533.Scan.dichotomy** in [Scan.lean](Scan.lean). It only needs an additive commutative group, complementary branch addition and idempotence. Its predicate HasTable expresses membership in the smallest set closed under addition and containing the definite vectors and zero. In the physical model this is exactly $\mathcal C$.

If every pair commutes, multiplying their resolutions of the identity decomposes every launch into simultaneous eigenspaces. Conversely, on the span of joint tables all pairs commute. If a triple succeeded, every resulting vector is orthogonal to $\mathcal C$, since the successful map kills $\mathcal C$ and preserves its orthogonal complement. The scan can therefore be repeated on this vector, with positive probability for a further bit. The two signed returns differ only by an overall sign, so a future schedule that ignores the retained private bits keeps every bit string equally weighted conditional on the public transcript.

**What is minimal?** Among schedules using only endpoint changes in designated triples with fixed pairs, every unordered pair must occur in the worst case. Otherwise make precisely the omitted pair Pauli $X,Z$ and take all other controls to be identities. No designated triple can signal. This does not prove a lower bound for every possible coherent experiment or on the total count of individual readings.

## 4. How often can the observer succeed?

Let $D$ be the effect for at least one change during one scan, so $\ker D=\mathcal C$. In finite dimension, if the complement is nonzero, let $\gamma$ be its smallest eigenvalue on the complement. It is strictly positive. Repeat a failed scan without resetting, and after each success start the next scan. Failures and successes preserve the complement. For $L$ bits by $r$ scans the success probability is at least

```math
\|(I-\Pi_{\mathcal C})h\|^2
\Pr\{\mathrm{Binomial}(r,\gamma)\ge L\}.
```

This follows by induction on the remaining attempts since every conditional success probability on the complement is at least $\gamma$. There is no independence assumption on these attempts. The classical component contributes zero. As $r$ grows the bound tends to the full nonclassical weight. A fixed positive gap is a further condition in infinite dimension. Even two-dimensional nearly aligned questions can give arbitrarily small $\gamma$.

**Converse for the available operations.** Allow a deterministic controller that can use the listed sharp reads, retain their ordinary outcomes, and process the transcript without an extra private random source. Require a uniform nontrivial released label independent of the complete returned carrier. On each joint sign subspace all histories are deterministic and leave that component intact. If the controller ever releases on this component, projecting the returned carrier onto that joint sign subspace identifies one specific label. The joint sign table can also be read by the same controls on that sector. This contradicts independence against full terminal inspection. Thus the classical weight cannot contribute to release, even for a mixed launch. Together with the repeated scan this gives the **exact supremum eventual release probability** $`1-\|\Pi_{\mathcal C}h\|^2`$ for any prescribed finite positive bit count in finite dimension. The converse allows inspection on the entire terminal carrier and excludes additional randomization, selective disposal of parts of that carrier, and new coherent operations between reads. For a mixed launch replace squared lengths by the corresponding probabilities.

The supremum describes a family of finite protocols with growing time and record resources. It promises neither arbitrary duration in a fixed finite closed machine nor a guaranteed answer on a fixed deadline. [Capacity](Capacity.md) accounts for keeping the output histories.

## 5. A check where testing all pairs separately gives the wrong verdict

On eight basis states labelled by three bits, let $A$ flip the first, $B$ flip the second, and $C$ flip the third with a minus sign if the first two bits are both one. Each operation is a reflection. Start at $000$. Every commutator kills this launch. Every individual triple starting from a fresh $000$ therefore has zero change probability.

Run the ordered scan. After the first block the first two flips have definite signs. In the $B,C,B$ triple the operations commute where bit one is zero and anticommute where it is one. The two sectors have equal weight because the first flip had definite sign. The change probability is $1/4$. Conditional on no change the state has a definite second flip sign, so the next $A,C,A$ triple has the same $1/4$ change probability. The total probability is

$$
1-(3/4)^2=7/16 .
$$

The same count works on any launch for this family. Replacing $C$ by an ordinary third flip makes the count zero. One minus sign around a square is invariant under changes of the signs assigned to vertices, a standard feature of [signed graphs](https://people.math.binghamton.edu/zaslav/Tpapers/npc.pdf). The cube is a list of possible histories. No spatial cube or spacetime curvature is inferred. [scan.py](scan.py) checks the effect on the whole eight-dimensional space, omitted pairs, complex controls and the identity for arbitrary later operations.

## 6. What a table of ordinary frequencies cannot show

Without the physical branch rule, store a complete random tape for the fixed schedule at preparation, with a duplicate in the response memory. Read it in order. Drawing tapes with the target transcript distribution reproduces every visible frequency including the first-change rate. The duplicated tape predicts the released bit perfectly. The tape can also store a finite response tree. This is why the theorem has an explicit operation model. The issue left for physics is which histories can actually implement and protect that model.
