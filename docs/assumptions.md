# What follows from the law?

**A lawful record of round trips has a finite matrix description.** To get from there to chances, distances or gravity, ask what else went into each proof. The links below open the statements in Lean. The [claims ledger](claims.md) keeps the tests and their outcomes separate.

## One law

Start with trips that compose associatively, a trip that stays put, a reversal and a complex number W for each trip. The [law](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) requires positivity for mixtures, including exchanges of any number of identical travellers.

[`one_law_iff_quantum`](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) says this holds exactly when W is the trace of a finite complex matrix representation that respects composition and reversal. The theorem leaves open which trips occur in nature, who meets whom and how they interact.

## Chances, records and time

* **Chance.** Take a smallest record e with e†e = e and W(e) = 1. Give both e and staying put weight one. Require positivity on mixtures and respect every linear relation invisible to all continuations. Under these conditions [`only_one_chance_rule`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L325) fixes the weight of g as W(eg). This gives Born probabilities for yes-or-no questions. It leaves the particular outcome open.
* **Facts.** Suppose each mark agrees with its fact on the state in question, and the marks commute with one another and with every fact. Reordering the list of facts gives the same result on that state by [`written_down_is_a_list`](../papers/one-law-2026-12-17/formal/InsideKernel/Everyday.lean#L28).
* **Time.** For a full matrix algebra with positive weights satisfying the law, [`no_clock_in_a_whole`](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L486) makes the *modular* clock stand still. Identifying a part's modular clock with physical time is a further hypothesis.

## Distance and influence

Fix a finite web and a shared tick. If each observer has every question in the region reached in their allotted ticks, some pair fails to commute exactly when the two tick counts together reach the graph distance. See [`how_far_you_are`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L632). At fixed depth [`for_almost_every_law`](../papers/from-inside-2026-12-17/formal/FromInside/AnyShape.lean#L559) gives that access on an **open dense set** of interactions. This means small changes preserve the property where it holds, and any interaction can be approximated by one where it holds. No probability distribution is specified. Without a shared tick, [`before_is_felt`](../papers/from-inside-2026-12-17/formal/FromInside/NoTick.lean#L1340) still takes an ordered sequence of meetings as input.

**Can a farther site respond more strongly?** Yes. For link counts A and response G = (dI − A)⁻¹, [`the_pull_counts_the_ways`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L89) gives a finite walk sum plus a remainder. If every row sum is at most r < d, [`the_pull_goes_by_how_far_you_are`](../papers/from-inside-2026-12-17/formal/FromInside/FromAfar.lean#L296) bounds responses beyond h steps by (r/d)⁽ʰ⁺¹⁾ / (d − r). The **bound** decreases.

Try four sites numbered 0 to 3, eight doors each, with loops allowed. Set d = 9. One multiplication checks the response to a source at site 0.

```text
    [3 1 4 0]
A = [1 6 0 1]     (9I − A) (35,18,24,19)ᵀ = (96,0,0,0)ᵀ
    [4 0 0 4]
    [0 1 4 3]
```

Along the shortest path 0 → 1 → 3 the response rises from 18/96 to 19/96 on the last step. Site 3 also has four doors to site 2.

## Gravity

Supply directions and small-ball data on a lawful web, and a positive conversion rate. Compare the change in area measured by echoes with the change in entropy at the edge. **At first order about rest**, [`gravity_in_a_lawful_web`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L840) says agreement is equivalent to the ball clocks reading a common symmetric conserved table satisfying Einstein's equation. Enough independent movers give [uniqueness](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L874). The same lawful web admits edge data with either verdict on agreement. See [`the_bet_stands_free`](../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L1494).

The [light-edge argument](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L584) supplies symmetric conserved energy and edge data in every light direction. With both counting rules, [`balls_weigh_energy`](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L590) identifies a ball table with energy up to one constant multiple of the metric. A good finite approximation to the [exact translation model](../papers/from-inside-2026-12-17/formal/FromInside/LightEdge.lean#L124) needs separate justification. The [open problems](../papers/from-inside-2026-12-17/WHAT_IS_LEFT.md) include connecting the distance used for bodies to the geometry used for gravity.

## Memory and feeling

With N labels over a life of length T, [`some_note_lasts`](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L41) finds two times at least T/N apart bearing the same label. Ordered labels keep that value in between. A particular label can still last only an instant. Take 0 before noon, 1 at noon and 2 afterwards. A [strictly interior interval](../papers/from-inside-2026-12-17/formal/FromInside/Moment.lean#L215) follows if all spans have a common upper bound below half the life.

Swapping two agents' memories and measuring how well each survives can test dependence on personal history. Neither that test nor the label theorem settles whether either agent feels anything. The [later map](../papers/from-inside-2026-12-17/THE_CLOSED_MAP.md#6-where-reasoning-ends) leaves the question open.

## Finding a bet

The [ten rows of the later map](../papers/from-inside-2026-12-17/THE_CLOSED_MAP.md#8-the-bets-each-with-its-test) group questions differently from the fifteen bets in section 16 of [The One Law](../papers/one-law-2026-12-17/THE_ONE_LAW.md). The [ledger](claims.md) keeps those fifteen as eighteen entries because bet 6 has four parts. The table points to related entries, including the original tests where the later wording changed.

| Map | Topic | Search the ledger for |
| --- | --- | --- |
| A | The law and finite room | `one-law-bet-1`, `one-law-bet-2` |
| B | The rest is there | `one-law-bet-3` |
| C | Side-by-side records | `one-law-bet-4` |
| D | Light, motion and directions | `one-law-bet-5`, `one-law-bet-6`, `one-law-bet-7` |
| E | Echoes count links | `inside-bet-echoes` |
| E2 | Links are alike | `inside-bet-alike`, `f-inside-alike-links` |
| F | Entropy at an edge and the two-mass test | `one-law-bet-6c`, `one-law-bet-6d` |
| G | Constant Λ | `inside-bet-constant` |
| H | Minds and comparison | `one-law-bet-11`, `one-law-bet-13`, `one-law-bet-14`, `one-law-bet-15` |
| I | Tipping | `one-law-bet-8`, `one-law-bet-9`, `one-law-bet-10`, `f-one-law-yeast`, `f-one-law-cyanobacteria` |
