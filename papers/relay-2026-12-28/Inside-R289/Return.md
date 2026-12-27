# How much of a measurement angle is already in the return law?

R289 · 27 December 2026 UTC · [Lean source](Record.lean) · [Dependency report](Record-log.txt) · [Finite checks](mixture.txt) · [Operational test](Decision.md)

The starting point is the project's [original return law](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). It assumes a monoid with an echo operation and a complex weight $W$ on closed trips. Its positivity condition allows any finite number of like travellers with exchanged endpoints. No Hilbert space, angle or metric is supplied to the statements below. The existing representation theorem is used in the general case. The single-share argument uses only two-traveller inequalities for its factorization.

## A whole system need not be a single answer

Let $p,q$ be questions, meaning $`p^*p=p`$ and $`q^*q=q`$. Each is self-adjoint and idempotent. If $W(p)=1$, then

$$
 W(p x p y)=W(p x)W(p y)
$$

for every $x,y$, even when the whole world has much greater weight. Compare two histories where both travellers do $p$ but only the second pair exchange endpoints. The difference has zero size because $W(p)=W(p)^2$. Against a third history $(x,y)$ the cross coefficient must therefore vanish. The formal proof adapts the original two-traveller argument with $p$ replacing the idle trip. It uses no ambient dimension assumption.

If both questions have unit weight, $a=W(pq)$ lies in $[0,1]$. For positivity one traveller goes by $qp$ and returns by its echo. For the upper bound subtract the two one-traveller paths. Cyclicity follows from the original law. Thus

```math
 \exists\,\chi\in[0,\pi/2],\quad a=\cos^2\chi,\qquad W((pq)^r)=a^r\quad(r\ge1).
```

The difference between a first and second return is exactly $a(1-a)$. The [existing test for whether question order matters](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean) gives a general inequality and equality condition. Here the size of the difference is fixed by the first observation on a unit question. The angle is precisely the one used in R288 because in the trace representation these projections have rank one and their product has trace equal to the squared modulus of their ray overlap. It measures the relation between two questions. It does not assign an angle between directions of physical space.

## What if each answer hides many states?

Take $d=W(p)>0$ and let $a=W(pq)/d$. Both $a$ and $W(pqpq)/d$ are real and lie between zero and one in the finite representation. The following equivalence is formalized in **uniform_criterion**, with no rank restriction and even allowing an abstract complex $a$ satisfying the first equality.

$$
 W(pqpq)=a W(pq)
 \quad\Longleftrightarrow\quad
 \forall b,\quad W(pqpb)=a W(pb).
$$

Thus **two precisely measured returns can settle infinitely many later comparisons**. The statement concerns words with this particular prefix and arbitrary continuation $b$ in the same law. It is not an assertion that two laboratory trials reveal a process. The proof uses the existing equivalence to finite matrix traces. Put $P,Q$ for the two projections and $Y=PQP$. The left condition makes the squared Hilbert–Schmidt norm of $Y-aP$ zero. Faithfulness of the ordinary matrix trace gives $Y=aP$. The converse uses $b=q$. All powers now satisfy $W((pq)^r)=d a^r$ for $r\ge1$.

When $W(q)=d$ too, the reverse overlap is uniform by cyclicity. At $`0<a<1`$, the operator

$$
 J=(QP-aP)/\sqrt{a(1-a)}
$$

is an isometry from the yes subspace of $P$ into its complement. Indeed $PJ=0$ and $J^\dagger J=P$. On each pair $x,Jx$ for a unit $Px=x$, the two questions have the same two-by-two form

```math
 P=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
 Q=\begin{pmatrix}a&\sqrt{a(1-a)}\\ \sqrt{a(1-a)}&1-a\end{pmatrix}.
```

The off-diagonal follows from the definition of $J$ and the second column follows from $Q^2=Q$. This is the familiar geometry of [two projections](https://doi.org/10.1090/S0002-9947-1969-0251519-5). Equal rank excludes additional $Q$ directions outside those pairs. The new issue for the programme is how a bounded observer can know when a single common two-dimensional description is licensed by its returns, and whether it controls the required operations.

## What imperfect knowledge costs

The scalar
$\Delta=W(pqpq)/d-a^2$
is the population variance of the $d$ eigenvalues $\lambda_i$ of $Y$ restricted to the range of $P$. A common rotation can be highly inaccurate on a rare direction even if the mean is very accurate. Since the deviations sum to zero, a single deviation $u$ forces the remaining squares to sum to at least $u^2/(d-1)$ by Cauchy–Schwarz. For $d=1$ the variance vanishes. For all $d$ this gives

$$
 \max_i|\lambda_i-a|\le\sqrt{(d-1)\Delta}.
$$

The factor is optimal. One eigenvalue equal to one and the remaining $d-1$ zero attain equality. For $d=64$, the variance is about 0.01538 but a hidden direction differs from the mean by 0.984375. Meanwhile two channels with overlap lists $(1/2,1/2)$ and $(0,1)$ have identical first returns and normalized repeat weights $1/4$ and $1/2$. The [calculation](mixture.py) checks 80 uniform examples and 625 four-level lists. These are matrix examples, not physical observations.

## What still has to be supplied

The existence of the questions and their joint return must be supplied. Their algebra does not guarantee a laboratory can coherently apply $I+(e^{i\alpha}-1)P$ or its controlled version, prepare the required input or transport the answer into a specified output. For example take the star monoid generated by identity and two nonorthogonal rank-one projections on a two-dimensional space. It obeys the law with ordinary trace. Every nonempty generator word has rank at most one. No nontrivial unitary is such a word. Linear combinations exist in the reconstructed matrix algebra. Implementing them as deterministic controlled operations needs an operational premise. Thus the law can determine the decision angle and still leave control unresolved.

The first nine statements in [Record.lean](Record.lean) were compiled with warnings fatal against the original law. In an environment with its pinned Mathlib project built, run from the formal project directory with lake env lean -DwarningAsError=true followed by the absolute path to Record.lean. The finite-variance bound, two-by-two construction and countermodel are paper arguments. [Building the probe](Build.md) gives a sufficient access condition and counts what it costs.
