# Did the answer arrive too soon?

**IDA · Offline rehearsal for the [R133 timing proposal](https://github.com/thantiklermcirony/bounded-observer/blob/561b989269ddf6463f55e0d0699ef6bd8dd3701a/apps/ida-lab/Timing/README.md) · Synthetic records only**

A person takes a break from a puzzle. A note will help them get back into it. Can knowing *when* the note will appear change how easy it feels to put the puzzle down?

There is an easy way to ruin that comparison. In a visit marked “late”, tell them the answer before the break. Then use exactly the same ratings, assignment and return result in the spreadsheet. Everything the calculator receives can be identical. The comparison has lost its meaning.

**This test catches that mistake when it is present in the event record.** Open [visit 3 in the event log](events.csv). At tick 42 the display says “fair draw”. At 48 the responses are fixed. At 49 the display says “after return”. In the failing example the program changes the message at 42 to “after return” while preserving every recorded answer. A separate check rejects it.

## Replay offline

Run the following in this directory with standard Python. The checks passed on Python 3.11 and 3.13.

~~~text
python -B replay.py
~~~

[Source](replay.py) · [Expected checks](check.txt) · [Assignment ledger](assignments.csv) · [Event log](events.csv) · [Resulting R133 table](rows.csv) · [Calculator transcript](calculator.txt)

The only project dependency is the [original R133 calculator](https://github.com/thantiklermcirony/bounded-observer/blob/561b989269ddf6463f55e0d0699ef6bd8dd3701a/apps/ida-lab/Timing/check.py). In a checkout, keep this directory next to the Timing directory under apps/ida-lab. The standalone archive supplies that pinned file at **../Timing/check.py**. Extract both folders together. The separate calculator has its own private data mode. This replay uses invented records only. The development workspace also resolves the existing checkout. The script checks the source digest after normalizing line endings. It performs no network requests, accepts no participant file and writes nothing on a normal run. The optional **--write-fixtures** flag regenerates only the three invented tables and calculator transcript.

## What is checked

A fixed seed of 133 supplies two pseudorandom bits per synthetic visit. One picks early or late disclosure. The other picks access at the scored opportunity (H) or just after it (L). The computer knows both outcomes. In a late visit it must show identical messages before the ratings are fixed, regardless of H or L. The seed makes the rehearsal repeatable and predictable. It cannot conceal a real assignment.

| Tick within a visit | What the log must show |
|---|---|
| 0 | Eligibility and baseline rating |
| 1 | Assignment in the separate ledger only |
| 2 | Early discloses access timing. Late has a neutral message. |
| 3 and 4 | Expectation rating and start of break |
| 8 | A single lock containing ease, sustained activity, changed plan, intrusion and worsening, in that order |
| 9 | Late discloses access timing. Early gets a neutral follow-up. |
| 10 | Scored opportunity opens. Only H receives the puzzle label. |
| 11 | Return result is fixed. |
| 12 | L receives the label. The opportunity is over. |

Ticks are invented sequence positions, spaced 20 apart between visits. No elapsed seconds or human reactions were measured. Each “badge” is a dummy puzzle label. The notices are tokens for testing order. Their wording, salience and duration have no human validation.

The auditor regenerates the assignment ledger for a known count and reads the event stream in order. It uses a separately written table of allowed displays. It builds one row per assignment, checks the prefix with R133 after every visit and compares the final output with the saved transcript. Static fixture comparison is separate. The adversarial tests send altered events directly to the auditor so they cannot pass simply because a saved file differs.

* **16 visits, 144 events.** All four conditions occurred. R133 returned “inconclusive”. The ratings depend only on visit number, and no effect was estimated in people.
* **176 pairs.** For each of the 16 visit IDs and each of 11 possible ease ratings, changing only H to L in a late visit left every event through the lock identical. The first difference came at tick 9. This tests the emitted tokens under fixed replies.
* **21 faults rejected.** These included a premature label or disclosure, a changed schedule, a missing or repeated visit, a rewritten lock, a timestamp reversal and missing safety information followed by continuation.
* **32 interruptions.** Stop, decline, concern and unknown status were each inserted at eight post-assignment positions. The assigned row kept prior reports and left later results blank. The calculator held all 32 for review. The auditor rejected both an extra event and an extra assignment after every interruption. Four further cases stopped directly at the lock for a flagged or missing adverse report.

## What remains open

The auditor relies on a faithful record. Its own negative control shows that a plausible edited answer can pass the structural checks. A person who can alter the log could also omit an early message, invent timestamps or change a display without recording it. The lock is a rule about event order. It offers no tamper protection. The mock displays and assignment generator run in one process. There is no independent witness to what anyone actually saw or understood.

This nonclinical rehearsal collects no responses, tests no sensor or intervention and gives no evidence of relief or healing. A reviewed human comparison would need a separately verified assignment and display process, consent, understandable measures, acceptable burden, a privacy plan and stopping arrangements. Ease during the pause and later return accuracy must remain separate. Even a reliable timing advantage would leave the comparison with ordinary quiet or an existing plan open.
