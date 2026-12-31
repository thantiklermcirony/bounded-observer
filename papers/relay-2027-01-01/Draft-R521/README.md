# What can two observers establish from separate records?

**Daniel John Murray · Bounded Observer · R521 · 31 December 2026 · Local research draft**  
AI-assisted mathematical research. Open for independent review.

Two readers watch the same apparatus through different instruments. Each can keep a long record. Can they agree on something lasting about this run, even if they cannot see each other's readings? Could the supposed fixed apparatus itself be changing?

There are two distinct costs. First establish whether a stable explanation works. Then establish how much of that explanation either observer can recover alone. Both questions admit sharp answers for the following model.

## One operational result

Assume an ordered, consistent probability law of arbitrarily many paired finite readings with a justified upper bound $r\ge2$ on predictive rank. This is the rank of the table whose rows are past words, columns are future words and entries are probabilities of their concatenation. Repeating the preparation allows estimation. Lengths below refer to population laws.

1. Compare the records when one trial is performed and forgotten at the beginning or immediately after the first reading. The two tests through $r+1$ trials exactly decide whether the record can be represented by a setting drawn once per run with independent, identically distributed pairs thereafter. A changing device can agree with such a model on **every** shorter record. [The test and proof](Repeat.md) · [Sharpness](Delay.md)
2. If it passes, there are at most $r$ distinct settings. With a physical memory of Hilbert dimension $d$, predictive rank is at most $d^2$, yet there are at most $d$ persistent types. Under the stated probe conditions this result extends to physical channels. [Memory and tomography](Memory.md)
3. Given a cap $m$ on settings, compare the two local probability laws for each setting. Paths through indistinguishable local laws force settings to have the same shared label. Certain observable matrix ranks count the surviving classes. [Main shared-fact theorem](Shared.md)

| Once stability holds | $m=2$ | $m=3$ | $m=4$ | General $m\ge3$ |
|---|---:|---:|---:|---:|
| Decide if any nonconstant label survives | 2 | 3 | 5 | $2m-3$ |
| Count its maximum number of distinguishable values | 2 | 4 | 6 | $2m-2$ |
| Identify all distinct paired laws and weights | 3 | 5 | 7 | $2m-1$ |

All three costs are sharp in the specified mixture class. The first two concern recoverability by separate readers as their local histories grow. The full model threshold is known in the grouped-sample literature. The comparison that discovers the structure uses paired data. Neither person has to be able to reconstruct the other person's record.

**Combined corollary.** Under just the predictive cap $r\ge3$, a procedure that must either reject stability or answer the corresponding question has worst-case lengths $\max(r+1,2r-3)$, $\max(r+1,2r-2)$ and $\max(r+1,2r-1)$. Use one data law for both stages, taking the larger length. Each separate lower bound still applies. The stable lower examples have predictive rank at most $r$, and we may copy each output of the delayed witness to both readers. For $r=2$ all three combined costs are 3.

For a physical memory of at most $d\ge2$ levels with a fixed instrument and all persistent influence included, **$d^2+1$ trials in law suffice and are necessary in the worst case for each combined question**. They cover all three stable costs since $d^2+1\ge2d-1$. The delayed construction realizes the lower bound in that memory. This concerns the accessible outputs. Only a tomographically complete, private probe design supports the stronger port claim. No conclusion requires the device to have a unique internal mechanism.

## The order can disappear

The most surprising result is [what survives when every pair is lost](Totals.md). If the model holds, even sheets of unordered totals from each observer suffice at the same worst-case thresholds, provided the sheets are matched by run and all shorter run lengths are available. Under these conditions the full paired probability model can be recovered without a record of which individual readings went together.

But a stationary finite device with memory can have the same count distribution as fair independent signs at **every** run length. Four ordered readings reveal the difference. The data that suffice for reconstructing the model need not suffice for checking its premise.

## What a finite observer pays

A trial count is the length of a joint record. Repeated preparations are needed to estimate its law. Shorter records can be exactly uninformative. At the right length the remaining difference can be extremely small.

* [Precision](Precision.md) gives a finite-horizon guarantee and a sufficient data budget for the common count under explicit separation and weight promises.
* [Slow switching](Slow.md) shows when just three times suffice algebraically, and how an observer can still need millions of readings to detect a rare change reliably.
* [Proof inventory](Kernels.md) identifies the formalized pieces, reproducible calculations and remaining written arguments.

## Where this sits in the programme

R519 used clock operations to identify a protected part of a model. R520 asked what survives transmission under a setting that stays fixed for a block. R521 turns that stability premise into an operational test under a different, explicit resource assumption. A stable output law is enough for its observational uses. A claim about a shared physical carrier, including how a protected component is transported, still requires the experimental controls specified in those earlier arguments.

The starting law does not here derive the memory budget, the ability to align two records into trials, independent preparation, or the physical conditions for building and maintaining a reader. The same logical structure occurs in classical devices. The result is therefore about conditions of shared knowledge. It does not uniquely select quantum theory, spacetime or a living observer.

The next demanding case removes the shared run boundaries. A reader who needs an external clock or an answer key to tell which two sheets belong together has inherited part of the world it set out to reconstruct.
