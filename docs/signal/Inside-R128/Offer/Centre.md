[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Offer/Centre.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What could a busy mind recover?

**Daniel John Murray · I Develop Awareness · R128 · 25 December 2026**

[Try the synthetic comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R128/index.html) · [Calculator](../../../../papers/signal-2026-12-25/Inside-R128/Offer/choice.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R128/Offer/choice.txt) · [Lean steps](../../../../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R128/Offer/Choice-log.txt) · [Timing comparison](README.md) · [Two cues](../Recall/README.md)

A musician absorbed in practice and a reader stuck on the same sentence can both be busy. Ask which direction each would choose if changing course were easy. **The proposed target is the ability to remain, leave or return by choice at a tolerable cost.** A moment of quiet might be valuable in its own right. The person decides.

The simplest engineering hypothesis is that a trustworthy way back could let someone release an unfinished intention. A private line such as “When I return, compare the last two measurements” stores just enough to restart. The person can choose quiet, continue, or decline. The cue can itself be a distraction. [Planning experiments](https://pubmed.ncbi.nlm.nih.gov/21688924/) and [research on external reminders](https://pmc.ncbi.nlm.nih.gov/articles/PMC4448673/) motivate a comparison. Neither establishes relief for this design.

## A test that can catch a misleading success

For an optional, independently reviewed, low-stakes task, suppose both continuing and changing activities are acceptable in advance. Compare an offer of a private next-step note with equal time in quiet. Only **after** that interval reveal one of two equally likely requests, to continue a neutral task or move to an agreed alternative. The offer cannot anticipate the request. People can always decline or stop. This is a narrow comparison of responses to invitations. A person's own priorities and how they feel are separate outcomes.

Let $q$ be the probability of switching on a switch request, and $p$ the probability of switching on a stay request. With binary responses define
$$
 J=q-p,\qquad \text{balanced success}=(1+J)/2.
$$
Adding the same switch bias to both probabilities leaves $J$ unchanged. If the request passes through a binary record and a fixed decoder that switches with probabilities $r,s$ depending on the bit, then $J_{\rm out}=(r-s)J_{\rm record}$. A decoder receiving only that bit cannot amplify this contrast. Direct access to the request, extra memory or a changed task alters that premise.

| Invented probabilities | Switch when asked | Stay when asked | Balanced success | $J$ |
|---|---:|---:|---:|---:|
| Quiet | 40% | 80% | 60% | 0.20 |
| Interruption | 65% | 55% | 60% | 0.20 |
| Easier in both directions | 85% | 95% | 90% | 0.80 |

An interruption can look like a 25 percentage point improvement if we count switches alone. Even a rising $J$ can hide a loss in one direction. Keep **both** rates, task difficulty, intrusion and worsening. An instruction-following score does not measure consciousness, wellbeing or the quality of the original activity. Someone who deliberately rejects a prompt can be exercising excellent judgement. A practical follow-up would let the person choose their own direction and check later unaided resumption as well as immediate experience. That requires separate evidence.

## What is worth building first?

1. **A private return point.** A paper note or local text field, timer, two ordinary choices and a stop option suffice. Record no thought content. In a reviewed comparison collect the selected activity, time to start, whether it was sustained, ease, intrusiveness, worsening and later unaided return as separate measurements. An improved memory score alone is insufficient.
2. **A fair comparison of cues.** Use matched time and wording for a static display or an optional familiar sound if that is the question. Compare with quiet and with the same number of offers on a simpler schedule. [Bone conduction](https://www.accessdata.fda.gov/cdrh_docs/pdf8/k082108.pdf) is another way to convey sound. It can be considered for access or comfort if needed. Nothing here ranks it above ordinary sound.
3. **Only then ask what a sensor adds.** First lock a rule using the person's choices and recent behaviour. A research reader could add synchronized EEG, pulse timing and independent contact and motion checks. Compare forecasts on held-out occasions and compare resulting decisions at equal burden. Check the joint errors against outcomes on the very same occasions. A [public replay](https://github.com/thantiklermcirony/bounded-observer/blob/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1/apps/ida-lab/PLACEMENT.md) found that the original screen retained enough eyes-open reference windows in 0 of 109 AF7 recordings and 1 of 109 AF8 recordings. That is a calibration failure for these recordings. Keep abstentions visible.
4. **Stop where evidence runs out.** The proposal provides no targeting, benefit or safety basis for delivering energy to the brain. Infrared sensing and intentional exposure are separate questions. [One sham-controlled exposure trial](https://pubmed.ncbi.nlm.nih.gov/35950904/) in a different setting found no primary symptom advantage at the conditions tested. [TMS is a clinical procedure](https://www.nimh.nih.gov/health/topics/brain-stimulation-therapies/brain-stimulation-therapies). Neither belongs to this build. The calculators operate offline and control no hardware.

## Replaying the two-direction comparison

Run **python -B choice.py** for five synthetic tests or **python -B choice.py table.csv --n 8192** for a table of that fixed size. Replace the size with the actual prespecified roster. The example size is arbitrary. The UTF-8 header is

~~~text
slot,arm,request,action,after,intrusive,worse,status
~~~

Use consecutive slots 1 through $n$ in any order, one eligible participant per slot. Code arm as cue or quiet, request and action as stay or switch, difficulty after the task as an integer from 0 to 10, intrusive and worse as 0 or 1, and status as clear, stop, concern or unknown. A refusal takes priority. Leave unobserved outcomes blank, including any action that is neither response. The binary score for such a slot is then bounded over both completions. If that binary task is inappropriate, change the design before testing. Preserve every assignment. Any safety flag blocks advancement. Omitted slots invalidate this fixed-roster analysis.

Assume independent fair random assignments of arm $A=\pm1$ and subsequent request $G=\pm1$, with plus denoting cue and switch. Fix all four potential responses for each person before assignment. Require no interference, no selective exclusions or interim tuning and a fixed roster. The future request must be concealed until after the quiet or cue interval. Preassigning it in concealed form can retain a slot even if participation stops early. The code cannot check these prerequisites. Do not carry out human research without appropriate review and consent.

For action $X=\pm1$ with switch positive, average $2AGX$ across the roster. Its expectation is $J_{\rm cue}-J_{\rm quiet}$, by summing the four assignments. Setting it to zero on stay requests gives the gain in switch success and vice versa for stay success. For a lower-is-better outcome $Y$ ranging from 0 to $B$, average $A(B-2Y)$. Its expectation is the mean reduction averaged over requests. Thus each signed score is bounded by $B$ in absolute value, with $B=2$ for the three behavioural comparisons.

For $m$ missing scores sum observed values, divide by the full $n$ and widen by $Bm/n$. For each endpoint add a half-width $B\sqrt{2\log(12/0.05)/n}$ by Hoeffding's inequality and the union bound over six two-sided comparisons. Intersect with the logical effect range. This gives simultaneous coverage at least 95% over assignment for this roster. Missing scores need no random-missingness assumption. The intervals cover neither a new population nor lasting benefit.

Proposed minimum gains are 0.20 in $J$, zero in each direction, one point in ease, and zero in intrusion and worsening reductions. The latter protect against accepting a decline in exchange for more task completions. Require each lower bound to reach its minimum. A single upper bound below it defeats this joint target. Otherwise keep the result inconclusive. No score overrides a safety concern. These are design proposals for review. The [separate timing audit](README.md) asks whether a second reading can improve *when* an already justified offer is made. Its assignments and CSV columns differ.
