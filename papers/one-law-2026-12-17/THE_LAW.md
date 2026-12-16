# The law of closed loops

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet.

**Added 16 December 2026.** The three rules below have turned out to be one law **[Lean]**: *nothing is ever less than nothing, however many alike travellers go* ([`THE_ONE_LAW.md`](THE_ONE_LAW.md)).

**Update.** [`THE_CLOSED_LAW.md`](THE_CLOSED_LAW.md) gathers the whole chain. It adds a fourth rule, since the three below also allow classical worlds, and it lists what does not yet close. [`ECHOES.md`](ECHOES.md) generalizes rule 2: below, $g^{-1}$ assumes that going back undoes going out. That holds for turns and not for observers in relative motion.

## 1. The law

An inside observer has no outside labels. It can only go out, return, and compare. So let nature be described by one thing: a number $W(g)$ for each closed loop $g$ of relays and readings, starting and ending at the same record.

> **What is real is what survives the round trip.**

Three rules:

1. **No starting point.** $W(gh)=W(hg)$. A loop has the same value wherever it is entered.
2. **No negative chances.** $`\sum_{i,j}\bar c_ic_j\,W(g_i^{-1}g_j)\ge0`$ for all complex weights $c_i$.
3. **Bounded.** For some whole number $n$, with $W(1)=n$, every choice of $n+1$ loops satisfies
$$\sum_{\pi\in S_{n+1}}\mathrm{sgn}(\pi)\prod_{\text{cycles of }\pi}W(\text{loops joined in that cycle})=0.$$

Rule 3 says that $n+1$ things cannot all be told apart by a record of capacity $n$. For $n=1$ it reads $W(g)W(h)=W(gh)$.

Loops that exchange $i$ and $-i$ need one addition, in section 4.

## 2. Closure [Lean]

**Theorem 1.** Every $W$ obeying the three rules comes from one web of capacity-$`n`$ quantum records joined by unitary relays. That web is unique up to relabelling. Conversely, every such web gives a $W$ obeying the rules.

*Proof.* The converse is direct: $`W(g)=\mathrm{Tr}\,\rho(g)`$, and rule 3 is the trace over the antisymmetric part of $n+1$ copies of $\mathbb C^n$, which is zero.

For the forward direction, rule 2 lets loops act as unitaries on a Hilbert space built from $W$ itself (the GNS construction). Let $M$ be the von Neumann algebra they generate. By rule 1, $W$ extends to a faithful trace $\tau$ on $M$ with $\tau(1)=n$. Rule 3 is linear in each entry, so it extends to all of $M$ by continuity.

Put the same projection $p$ in every entry and write $t=\tau(p)$. Rule 3 becomes

$$t(t-1)(t-2)\cdots(t-n)=0.$$

So every projection has whole-number weight. At most $n$ nonzero orthogonal projections can then exist, and $M$ is a finite sum of matrix algebras $M_{k_a}(\mathbb C)$. A minimal projection in block $a$ has some whole weight $m_a\ge1$. Hence $`W(g)=\sum_am_a\mathrm{Tr}\,\rho_a(g)`$, the trace of a unitary representation of size $\sum_am_ak_a=n$. Such a trace determines the representation up to unitary equivalence. $\square$

**Machine-checked.** This theorem, its converse and its uniqueness are now proved in Lean, with echoes in place of inverses: [`Reconstruction.lean`](formal/InsideKernel/Reconstruction.lean) for one observer and [`Web.lean`](formal/InsideKernel/Web.lean) for any number of observers, finite or not.

Four consequences follow.

- **Why there are quanta.** Weights come in whole units, in quanta. Boundedness forces this: no record can be fractionally present. Rule 3 writes the size $n$ as a whole number, but that need not be assumed either **[Lean]** (`capacity_whole`).
- **Finite knowledge is enough [P].** For finitely many basic relays, loops of at most $n^2$ steps fix all the others (Procesi, Razmyslov). In a test with two relays and $n=2$, short loops predicted loops of 20 steps to fourteen decimal places.
- **Classical records are included.** They are the case where all loops commute.
- **One rule is spare.** Rule 1 follows from rule 3 **[Lean]** (`start_is_free`). Rules 2 and 3, as they stand here, are both needed, and the check gives an example for each. Ask rule 2 of crowds of every size, whose travellers may finish in one another's places, and it alone gives the other two ([`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 2).

## 3. The law of us [D]

A yes/no reading $r$ returns you to where you were if you look twice: $r^2=1$. So readings are loops, and $P=(1+r)/2$ is the record that the answer was yes.

Let $P$ be my record now. The chance of then finding $Q$, and after it $R$, is

$$p(Q\mid P)=\frac{W(PQ)}{W(P)},\qquad p(Q\text{ then }R\mid P)=\frac{W(PQRQ)}{W(P)}.$$

For sharp records this is Born's rule. **No separate quantum state is needed.** What is usually called the state is the record an observer already carries. Take away every record and the expectation left is $W/n$, which favours nothing.

> **Nature is the loops. An observer is a record that loops pass through. Chance is what one closed loop says about another.**

## 4. The Möbius loop [D]

Some loops may return a record with $i$ and $-i$ exchanged, as in [`COMPOSITES.md`](COMPOSITES.md). This is a Möbius band: one trip reverses, two trips restore. On records, one trip acts as

```math
x\mapsto A\,\bar x\,A^\dagger .
```

**One trip has no value.** Relabelling the record by $V$ sends $A$ to $VAV^{T}$, which changes $`\mathrm{Tr}\,A`$. Two trips give $\mathrm{Tr}(A\bar A)$, which does not change. So $W$ is defined on the loops that keep $i$, and a Möbius loop $g$ enters by one extra rule:

$$W(ghg^{-1})=\overline{W(h)}.$$

**Theorem 2.** If the loops that keep $i$ generate all of $M_n(\mathbb C)$, this rule determines $A$ up to phase, and $A\bar A=\pm\rho(g^2)$. The sign is one further fact about the web.

*Proof.* The rule says that $h\mapsto\rho(ghg^{-1})$ and $\bar\rho$ have the same trace, so they are unitarily equivalent by some $A$, unique up to phase. Let $T=AK$, with $K$ complex conjugation. Then $T^2$ and $\rho(g^2)$ act alike on all records, so $`T^2=c\,\rho(g^2)`$. Since $T$ commutes with both, $\bar c=c$, and $c=\pm1$. $\square$

**The three number systems.** Suppose two trips return every record exactly. The records left unchanged by one trip are then:

| Web | Unchanged records | Count for $n=4$ |
| --- | --- | ---: |
| No Möbius loop | Complex quantum theory | 16 |
| Möbius loop, sign $+$ | Real quantum theory | 10 |
| Möbius loop, sign $-$ | Quaternionic quantum theory | 6 |

Three number systems that looked like rival theories are one law on differently twisted webs. The grouping of these three by such symmetries is old (Frobenius and Schur, Wigner, Dyson).

**Is nature's web Möbius? [H]** If it is, no choice of $i$ holds for the whole. Each observer carries one locally, as each person on a Möbius band has a left and a right. Work in quantum gravity reaches a similar place from a different start: [Harlow and Numasawa](https://arxiv.org/abs/2311.09978) argue that a closed universe must have a *real* Hilbert space and that spacetimes without a consistent direction of time must be included. That is an encouraging parallel and not a confirmation.

## 5. What each earlier result becomes

| Earlier | In loops |
| --- | --- |
| I1 No outside ignorance | Not contained in the three rules. It is a fourth: every record has a twin |
| I2 Shared facts | $W(PQ)=W(QP)$ |
| I4 Local actions stay valid | Relays are unitary |
| Distance | Two records are unlinked when every commutator loop $aba^{-1}b^{-1}$ has value $W(1)$ |
| Force, or curvature | A loop of relays that does not return what left |
| Twist | A Möbius loop |
| Capacity | The $n$ of rule 3 |

This is a shorter statement and not a derivation from nothing. Rule 2 lets loops be combined with complex weights, and quantum interference enters there. [`WHY_QUANTUM.md`](WHY_QUANTUM.md) gives separate reasons for it.

## 6. Why old discoveries keep returning

Many lasting discoveries are statements about closed loops. Labels, pictures and substances were replaced. The round trips stayed.

| Discovery | Its loop | Relation to the law |
| --- | --- | --- |
| Carnot and Clausius, heat engines | A full cycle | Shared form only |
| Faraday, induction | A closed circuit | Holonomy, after Weyl |
| Frobenius, characters, 1896 | Traces of group elements | **Rules 1 and 3 themselves** |
| Heisenberg, 1925 | Observable transitions only | Same algebra |
| Born, 1926 | There and back | **Section 3** |
| Aharonov–Bohm, Berry | Phase round a circuit | **Values of $W$** |
| Wilson loops | Force from closed paths | **Values of $W$** |
| Einstein, curvature | A direction carried round a loop | Same idea; dynamics not derived |

My reading is that an inside observer could never have kept anything else.

## 7. What the law does not fix

**It does not choose the world [P].** Even one loop can carry any angle and obey every rule. The lawful worlds form a whole space, and nothing inside the rules selects a point in it. So the law is closed in *form*: it says what any knowable world must be like. The *values* of the loops must be found by looking. Adding a rule that picks them would be a new hypothesis and needs its own test.

**Stones still unturned.**

| Question | Status |
| --- | --- |
| Why these loop values: forces, masses, constants? | Open |
| Which values are likely? | Lead: for small loops the shortfall $`n-\mathrm{Re}\,W`$ starts as area² × curvature², the form used in Yang–Mills theory. Nothing yet says it must govern nature |
| Einstein's equations | Derived to first order from three bets in [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9. The last step is checked by machine **[Lean]** (`gravity_from_steps`), and the way to it is partly on paper. An older way is in [`WHY_GRAVITY.md`](WHY_GRAVITY.md), with its premises in [`WHY_AREA.md`](WHY_AREA.md) |
| Three dimensions | From the smallest complex record, if one such record carries direction: [`WHY_SPACETIME.md`](WHY_SPACETIME.md) |
| Why one outcome happens | Not explained. The law gives chances between records |
| The arrow of time | Half. A loop and its reverse have the same size, so a closed whole has no arrow, and someone who sees only a part can find one: [`WHAT_A_LOOP_LEAVES.md`](WHAT_A_LOOP_LEAVES.md). Why ours points as it does is open |
| A web with no largest record | Rule 3 holds for each record, not for the whole. Then $W/n$ survives as a trace. [Chandrasekaran, Longo, Penington and Witten](https://arxiv.org/abs/2206.10780) find an algebra with such a trace for an observer in de Sitter space, where its state describes empty space. [`CAUSAL_ATLAS.md`](CAUSAL_ATLAS.md) carries this further |
| When do separate charts fit together? | Exactly when they pass the merge test in `CAUSAL_ATLAS.md`. Which charts can meet is open |
| Why do short loops agree? | [`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md): frames are made of many records. [`ONE_LOOP_OR_TWO.md`](ONE_LOOP_OR_TWO.md): agreement grows from a trace, if shared facts are found matched. [`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md): this makes values sharp, not small. Why curvature is small: partly answered in [`WHY_CURVATURE_IS_SMALL.md`](WHY_CURVATURE_IS_SMALL.md) |
| Why is the web alike everywhere? | Rule 1 applied to the whole web: [`WHY_ALIKE.md`](WHY_ALIKE.md). One law, though not one landscape |
| A prediction only this law makes | **None.** In content it is quantum theory with curvature and twists allowed |

**How it loses.** A record of independently measured capacity $n$ that violates rule 3, a yes/no record of fractional weight, or chances that depend on where a loop is entered. Each would also break quantum theory.

## 8. Credit and checks

The parts are known. Identity 3 goes back to Frobenius, and Taylor and others showed that such functions come from representations, as [Chenevier](https://arxiv.org/abs/0809.0415) tells, who carries it further. Procesi and Razmyslov supplied the theory of trace identities. [Giles](https://inspirehep.net/literature/166195) rebuilt gauge fields from Wilson loops in 1981. [Oszmaniec, Brod and Galvão](https://arxiv.org/abs/2109.10006) describe quantum states by relational traces alone. What is offered here is the reading of all of these as one law of bounded observers. I have not established whether that reading is new. References were checked by abstract or search summary.

[`check_loops.py`](check_loops.py) tests each rule, the need for rules 2 and 3, rebuilding a web from short loops, the Born rule, the freedom left, small loops and the Möbius results. Nothing here has had independent review.
