[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R134/Choice/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When could a sensor change a choice?

**IDA · Two frozen rules · Synthetic software checks only**

[Try the examples](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R134/Choice/index.html) · [Even a perfect sensor](Ceiling.md) · [Code](../../../../papers/signal-2026-12-25/Inside-R134/Choice/check.py) · [Offline replay](../../../../papers/signal-2026-12-25/Inside-R134/Choice/check.txt) · [Earlier decision question](https://github.com/thantiklermcirony/bounded-observer/blob/a6b3cb680fd8f40d71be140fdc0c83a42a116f32/apps/ida-lab/CENTRE.md) · [Earlier binary comparison](https://github.com/thantiklermcirony/bounded-observer/blob/a6b3cb680fd8f40d71be140fdc0c83a42a116f32/apps/ida-lab/Return/First.md)

Suppose a person wants to switch activities. Would a private reminder help or interrupt? First ask what the person wants. A device that always leads to the same offer as the person's answer and context has no room to improve the outcome **through that choice**.

This audit takes two proposed actions recorded before any outcome. It does not estimate a mental state, read a signal, choose an action or deliver a cue. No physical or human trial took place. These files provide no treatment, recommendation or evidence of relief.

## Check the ceiling before collecting outcomes

Freeze two rules. **Basic** uses preference, task, history and available quality flags. **Extra** also sees a specified EEG or cardiac feature available by the same deadline. Both obey a refusal and make identical choices when the signal fails. Each may offer the same voluntary cue or leave the person in quiet. Keep every eligible occasion in the denominator, including failures and binding refusals. Participation consent is separate.

For example, define success as a yes to “Could you give your attention to what you chose, with effort you found acceptable?” Ask at the agreed time before any later return task. This proposed question is unvalidated. Keep actual return, interruption, worsening, later unaided function and safety separate.

Let $q$ be the probability the two rules choose differently. For a binary outcome, let $\delta$ be the average extra-minus-basic effect among those disagreements. If wearing, timing, expectations and all other consequences are identical whenever the two actions agree, their outcome difference on agreements is zero. Splitting the expectation gives

$$
\Delta=q\delta,\qquad |\Delta|\le q.
$$

If $q=0$ the gain is zero. On a fixed roster the analogous ceiling is exactly the share of differing actions. This ceiling is attainable if extra succeeds and basic fails on every disagreement. A new population requires uncertainty bounds. In the [invented example](../../../../papers/signal-2026-12-25/Inside-R134/Choice/shadow.csv), zero differences in 100 rows gives an upper limit of 4.287 percentage points under the independent sampling model below. That would exclude a ten-point target for these two rules even without outcome data. A large disagreement rate alone says nothing about who benefits.

Count both directions. If extra alone offers on a fraction $q_+$ and basic alone on $q_-$, a constant offer effect $\tau$ gives $\Delta=(q_+-q_-)\tau$. Simply offering more often can imitate better timing. A timing claim needs a separate comparison matching offer frequency and burden with replay. A claim about buying or wearing hardware needs a comparison of complete strategies including cost, discomfort, delay and failure against no hardware. The ceiling concerns information with equal burden.

## Test the gain where the rules differ

For one fixed analysis assume $N$ independent identically distributed people with one eligible visit each, no interference and a well-defined outcome under each assigned offer. On disagreements alone, suppose a fresh independent fair coin assigns the extra or basic rule after both actions are logged. Keep the source of the choice hidden and use the same presentation. Analyze assignment even if an offer is declined. Never override a refusal. Repeated visits, changing either rule, peeking, unequal allocation or selecting the best of many sensors require a different design.

The disagreement count $D$ is binomial with parameters $N,q$. Among disagreements score one for extra yes or basic no, zero otherwise. Basic no represents difficulty for a person. It enters only as a subtraction in the comparison. With complete reports, conditional on $D$ the score total $W$ is binomial with probability

$$
\tfrac12 P(\text{yes under extra}\mid\text{differ})+
\tfrac12 P(\text{no under basic}\mid\text{differ})=(1+\delta)/2.
$$

Thus $(2W-D)/N$ estimates the all-occasion effect. The script inverts binomial tails at 0.0125 each for two limits on $q$ and two on the conditional score probability. A union bound gives at least 95% simultaneous coverage under these assumptions. The limits are computed numerically. Convert the latter pair by doubling and subtracting one, then take the smallest and largest of the four endpoint products. With no disagreements use $[-1,1]$ for the unknown conditional effect. Count every missing disagreement report as zero for the lower score and one for the upper. This covers all binary completions. Undefined outcomes support only a sensitivity analysis.

In [20 synthetic records](../../../../papers/signal-2026-12-25/Inside-R134/Choice/assignments.csv) with [invented reports](../../../../papers/signal-2026-12-25/Inside-R134/Choice/reports.csv) the two rules differ eight times. The estimate ranges from +20 to +30 points across completions. The uncertainty interval spans roughly −26 to +67 points. The illustrative +10 point target remains unresolved. A flag withholds the decision. Estimates after a safety stop are descriptive only.

## Run locally

Use Python 3.10 or newer with its standard library. Run from this directory.

~~~sh
python -B check.py
python -B check.py --shadow shadow.csv --n 100
python -B check.py --logs assignments.csv reports.csv --n 20
~~~

Use the exact example headers and ordered ordinal IDs 1 through the predetermined total. Both ledgers must cover the full roster. Use **yes/no** for permission to offer, **ok/fail** for signal availability, **offer/quiet** for the two choices, **same** on agreement or **basic/extra** for the randomized assignment on disagreement. The outcome ledger repeats the assigned action. Use **yes/no/?** for ease and **clear/concern/stop/?** for status. The shadow calculation requires only the first five columns of the assignment ledger.

Missing rows, duplicate IDs, inconsistent assignments and malformed values stop the calculation. The parser cannot verify consent, unique people, original total, randomization, adequate signal quality, real delivery or absence of hidden editing. Check these independently. Keep any private data outside the repository. No names, note contents or raw traces belong in either ledger. Appropriate review, informed consent, agreed outcomes and a safety and data plan would be needed before any human study.
