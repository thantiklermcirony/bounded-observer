# Does the card need to say in advance which digit it will give back?

**Daniel John Murray · IDA · 25 December 2026 · Local follow-up to the [return codes study](https://github.com/thantiklermcirony/bounded-observer/tree/main/apps/ida-lab/ReturnCode)**

Imagine setting a puzzle down with a friend's help. You will need two digits later. Your friend will bring one back. Does it matter now whether you know which one?

**It depends what you are able to do with the information.** If you can only repeat one particular digit to yourself, knowing what your friend will bring can be decisive. If you can retain a relation between the two, you can have the same best chance either way. Two systems with the same storage capacity can need different kinds of help.

## A numerical example

Use digits zero through seven for arithmetic. The puzzle is 5 and 6. The friend will return a digit **and its position**. You can keep one digit.

* If you know they will give you the 5, keep the 6.
* If they have not decided, keep 3. This is 5 plus 6, wrapped around after eight. Given 5 later, subtract 5 from 3 and wrap to get 6. Given 6, the same rule gives 5. The task still takes one stored digit. Computing and using it could feel quite different.

This is a finite example of [complementary delivery](https://arxiv.org/abs/0804.1602). The coding principle has prior art. The proposed IDA comparison asks which cost matters to a person before the card reappears.

## The precise result

Let $a,b$ be independent and uniform on $0,\ldots,n-1$ with $n\ge2$. Keep one of $M\ge1$ states. A separate fair coin, independent of the values, determines whether the known position and digit at return are the first or second. Compare telling the observer that choice before encoding with disclosing it only at return. Require the ordered pair, with no other informative record available to the reader.

**[D] For an unrestricted encoder the optimal success probability in both designs is $\min(1,M/n)$.** With the coordinate fixed and its value given, the decoder can answer correctly for at most M different values of the remaining digit. This proves the bound even with early disclosure. The late design can attain it. First take the sum modulo n. If $`M<n`$, replace all sum labels from $M-1$ onward by $M-1$. Every row and every column still contains exactly $\min(M,n)$ distinct labels. For a given row and label let the decoder return any one represented column, and conversely for a given column. Each distinct label supplies one correct pair per line. Randomizing strategies independently of the digits cannot raise this optimum.

**[P] Exact recovery at $M=n$ requires every row and every column of the encoding table to be a permutation.** If two columns in a row give the same stored state, revealing the row cannot distinguish them. The same holds for the other direction. Injectivity at equal finite size gives permutations, a Latin square. Conversely invert each line. The [Lean source](SideRecord.lean) checks both injectivity conditions, the lower bound, the inverse construction given bijections and exact recovery by addition in an abelian group. The equal-size observation, probabilistic counts and interpretation are separate. [Compiler output](SideRecord-log.txt)

**A restricted strategy changes the answer.** If the only allowed memory is a copy of one coordinate chosen in advance independently of the values, a delayed fair choice gives $(1+1/n)/2$. Half the time the same digit comes back, leaving the other a guess. With eight symbols this is 56.25%. Early disclosure allows perfect performance by copying the other digit. This bound does not apply to content-dependent selection, auxiliary information, or a person whose available memory is unknown.

## Why this matters for centre [H]

A [series of concurrent memory experiments](https://escholarship.org/uc/item/2pq0p7m2) did not establish better performance on a second intention when a reminder covered the first. Remembering how to use the reminder is one possible extra cost. The study did not test this puzzle or measure the proposed feeling of freedom. It gives a reason to separate three questions.

1. **What must be carried?** In the original puzzle, the number of possibilities changes. Here the ideal minimum stays fixed.
2. **What must be done with it?** In one design simple copying can work. In the other, a reliable one-symbol solution needs a relation. The effort of computing, trusting and decoding that relation is outside the storage count.
3. **Does it feel easier?** Only a person can answer. Preserve the option of quiet and the person's own support. A system could do arithmetic for them and still make a break worse.

A possible nonclinical comparison, after independent review and consent, would randomly disclose the card position early or late. Cross this with access to an automatically prepared sum label and an explained recovery aid versus ordinary presentation. Match contact and duration and keep the actual return distribution fixed. Check comprehension first. In both timing groups the aid must work for either return. Ask about ease during the pause before any late disclosure. Then score use of the cue and return accuracy separately. Keep willingness, changed goals, discomfort, interruptions, stopping, missing reports and later unaided performance visible. The comparison cannot impose or diagnose a one-digit memory limit on a person. A controlled software reader can enforce it.

A timing advantage that shrinks when the aid handles the coordination would motivate further testing. The aid could itself add burden, trust or reassurance. If a precise test rules out the agreed reduction in the timing advantage, drop that version of the coordination hypothesis. Better retrieval alone does not establish relief. Compare any proposed service with ordinary quiet separately. A failure here provides no reason to escalate stimulation.

## Checks

Run **python -B check.py** with assertions enabled and **lean -DwarningAsError=true SideRecord.lean** with Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. [Code](check.py) · [Results](check.txt). The checks enumerate all 16 binary and 19,683 ternary encoding tables using exactly those alphabets as the available labels. Only 2 and 12 respectively permit exact reconstruction. They also verify an attaining construction for 527 combinations of alphabet size and state budget. No human observations were used.
