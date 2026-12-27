# Which rotations can a finite observer identify exactly?

Daniel John Murray · Bounded Observer · R290 · 27 December 2026 UTC · Local mathematical research

[Guide](README.md) · [Proof components in Lean](Record.lean) · [Deterministic circuit](direct.py) · [Other constructions](Examples.md) · [Independent replay](Checks.md)

## The device and the observer

Fix the two input questions of R289 on one real plane. The first ray is $(1,0)$ and the second is $(c,s)=(\cos\chi,\sin\chi)$ with $0<\chi<\pi/2$. The normalized first return is $a=W(pq)/W(p)=c^2$. This relation holds for rank one and for uniform overlap at higher rank. Here we **specify** that the unknown device either applies identity or the rotation

```math
 U=\begin{pmatrix}c&s\\-s&c\end{pmatrix}.
```

One of these alternatives is fixed throughout a trial. Either sends its designated ray to the first output ray. The output wire is available. Many different devices agree on that binary answer. This is a task about these two alternatives.

The basic laboratory has finitely many two-level wires in ordinary zero states, arbitrary permutations of their computational basis words, ordinary forward uses of the device on a wire, and a final basis measurement. There is no switch that turns a use into an idle step in just one coherent branch. The larger laboratory also permits intermediate basis measurements, discarded wires, stored classical outcomes, finite adaptive control, classical randomization and the two canonical readers

$$
 (I-P)\otimes I+P\otimes X,\qquad (I-Q)\otimes I+Q\otimes X
$$

with $P,Q$ the above ray projectors. All branching is finite. A preparation may flag success with positive probability before the first use. Once a device call has occurred every branch counts. The program may be chosen for the specified pair of hypotheses. The observer may know the angle exactly. This does not give it a gate with that angle.

## Exact criterion

Write $t=c/s$ and $y=t^2=a/(1-a)$. The following are equivalent.

1. The larger laboratory can always identify the alternative on successful preparation.
2. **$y$ is an algebraic integer**, a root of a monic polynomial with integer coefficients.
3. The basic laboratory can identify the alternative with certainty by a fixed finite sequence, starting at zero, with neither a special reader nor a preparation failure.

The obstruction in 1 implies 2 survives even if an arbitrary state shared by the two hypotheses is supplied before the first call. The construction in 2 implies 3 needs a polynomial witness. It gives a sufficient number of uses, which can be very far from optimal. The case of an identical device at zero angle is impossible and a right angle takes one use.

This criterion addresses **exact** zero error. An interval of measured values cannot settle it. Algebraic integers on the positive real axis are dense. For example take the smaller root of $x^2-Mx+\lfloor Mb\rfloor$ for increasing integers $M$ and any fixed $b>0$. It approaches $b$. Positive rational nonintegers are dense too. Every interval therefore contains both possibilities.

## Necessity from the wrong decisions

Fix a random seed and an accepted preparation transcript of positive weight. Resolve a mixed input into pure components if needed. Zero error holds for each component of positive weight. Call the nonzero vector on the full input space $v$. Refine every discarded register in the basis and keep every measurement result, including intermediate results, and the final basis coordinates. Complete unreachable classical branches with arbitrary decisions. Each refined path contributes a nonnegative probability, the squared modulus of one **unnormalized** row applied to $v$. No division by a conditional probability occurs.

Freeze the instructions, and temporarily evaluate both devices at $\chi=0$. Both devices are identity. Both known readers are permutations. Each input basis word $i$ then follows a deterministic path to a distinguished row. The row is $e_i^\top$. Different initial words lead to different refined rows because a permutation is injective and discarded and measured coordinates were retained. At each such row select the hypothesis on which its declared guess is wrong. At the true angle all these chosen rows must kill $v$.

Write each selected row in the variable $t$. Clear one factor $s$ for every rotation on that path and $s^2$ for every use of the second known reader. The rotation numerator is $tI+J$ with $J$ an integer signed quarter turn. The second projector numerator is

```math
 (1+t^2)Q=\begin{pmatrix}t^2&t\\ t&1\end{pmatrix}.
```

The corresponding reader numerator is integral polynomial with the first reader as leading coefficient. All other path operations are coordinate selections, permutations or integer insertions. Thus row $i$ has degree $m_i$ equal to the number of rotations plus twice the number of second-reader uses. Its leading coefficient is $e_i^\top$ by the zero-angle evaluation. The determinant of the square stack is consequently a monic integer polynomial. It vanishes at $t$ since the stack has nonzero kernel. Hence $t$ and $y=t^2$ are algebraic integers.

[Lean](Record.lean) takes an equivalent route after this path argument. Multiply each row by $t^{D-m_i}$ for a common positive $D$. The leading block is $t^D I$. Stack $v,tv,\ldots,t^{D-1}v$. The row equations give an integer matrix with eigenvalue $t$ on this nonzero stack. Its characteristic polynomial supplies a monic witness. Theorems integer_eigen, recurrence, necessary and no_finite_rows prove this implication for arbitrary finite dimension. The conversion of a physical decision tree into the rows is the paper step above.

The polynomial method has clear precedents. [Aaronson, Lemma 4 and Theorem 5](https://arxiv.org/pdf/0806.0450) treats a verifier with an arbitrary witness and rotation oracle. [Aaronson, Harris and Witteveen, Eq. 2](https://arxiv.org/pdf/2509.21131) use the determinant of a rejection operator. Here the deterministic basis limit fixes the leading coefficient to one. The converse requires a circuit for every passing value.

## Sufficiency by a fixed finite circuit

Choose a monic relation $p(y)=y^d+b_1 y^{d-1}+\cdots+b_d=0$ of positive degree. Drop factors of the variable so the constant term is nonzero. The objective is to construct a circuit whose amplitude to return to word zero is

$$
 c^T\big(1+b_1\tan^2\chi+\cdots+b_d\tan^{2d}\chi\big)
 =c^{T-2d}s^{2d}p(y).
$$

A single call, conjugated by a basis permutation, implements any ordered perfect matching of the words, applying the same two-by-two rotation to each pair. Staying in a word contributes $c$. Crossing a pair contributes $s$ or $-s$, with sign selected by the ordering. Under identity every such layer is identity. No call is bypassed.

Reserve the data word zero. For each unit of $|b_j|$ make a separate path with exactly $2j$ crossings. Write $L=\sum_{j=1}^d |b_j|$. Use three stages.

1. In $L$ successive calls pair zero with one fresh path entrance per call. The branch entering that path becomes its live position. The branch staying at zero is available for the next entrance.
2. Over $2d-2$ calls each path advances through $2j-2$ fresh positions, one per call, then waits. An advance retires the previous position. At each advance the chosen continuation is the crossing.
3. Over $L$ calls pair each live path end once with zero. Order the pair so the product of crossing signs on that path equals the sign of $b_j$. Retire its end immediately. No path may start in this stage.

Every waiting position, including zero when it is waiting, is paired with a fresh blank at each call. Only the stay amplitude remains live. Retire that blank immediately. Retired positions are paired among themselves, adding one fresh blank when necessary. Unused future positions are paired among themselves and therefore remain zero. Allocate enough words for all stages up front and round up to a power of two. This is finite since the number of live positions is at most $L+1$ and each layer needs at most $L+2$ new positions. A blank here is a basis word with zero initial amplitude. This does not require a fresh physical wire at each step.

There are exactly two kinds of path back to zero. One stays put throughout. Each other takes a single chosen entrance and all its advances, crosses back and stays. A path cannot take two excursions since every entrance precedes every return. Crossings into retired positions never come back. The claimed polynomial follows with $T=2L+2d-2$. Thus under rotation word zero has probability zero. Under identity it has probability one. This proves the criterion.

[direct.py](direct.py) compiles full matchings, checks the exact polynomial coefficients and replays the physical matrices on all words. It checks 624 signed polynomials and seven target settings. Lean proves the final polynomial cancellation in paths_exact after the path enumeration, plus the finite exponent and trigonometric identities. The scheduling and absence of unintended return paths are proved here and checked on examples in code.

## Return weights and the equipment boundary

If $a=p/q$ in lowest terms with $`0<p<q`$, then $p$ and $q-p$ are coprime. A rational algebraic integer is an integer. Therefore the criterion is simply $q-p=1$. The rational test and change of variable are checked in Lean. See the [examples](Examples.md) for a sharper experiment that also works if the observer only sees answers.

Extra operations can change this classification. Even an arbitrary input state fails to evade the obstruction if all subsequent controls belong to the larger laboratory. Allow a continuously tuned final measurement and the obstruction need not survive. Conversely, withholding the returned wire can invalidate the constructive proof. Nothing here requires spacetime to have any particular geometry. The first law provides a scalar relation between questions. The choice of the device and the controls supplies the operational meaning.
