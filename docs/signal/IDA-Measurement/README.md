[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/IDA-Measurement/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How much can a reliable reminder let you put down?

**Daniel John Murray · IDA working note · 25 December 2026 · Local follow-up**

[Published centre question](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/CENTRE.md) · [Lean steps](../../../papers/signal-2026-12-25/IDA-Measurement.zip) · [Reports](../../../papers/signal-2026-12-25/IDA-Measurement/Recall-log.txt) · [Exhaustive tests](../../../papers/signal-2026-12-25/IDA-Measurement/recall.py) · [Transcript](../../../papers/signal-2026-12-25/IDA-Measurement/recall.txt)

The first question is whether a cue can relieve a storage requirement. The second is whether that relief frees attention and feels helpful. Only the first follows from the calculation.

## A finite record result

A system will need one of $K$ possible labels later. It learns the actual label now. It can keep one of $D$ internal records and write one of $V$ external notes. The note is missing at the later inspection with probability $q$, independently of label and encoding. Missingness is evident at inspection. The writer knows the probability but does not know whether this particular note will survive. Both parts can be designed together. The system is scored on exact recall. All additional persistent cues must be included. There is no cost for writing and reading in this first bound.

Sort label probabilities from largest to smallest. Write $S(n)$ for the sum of the largest $n$, capped at one. Then the **greatest achievable recall probability** is
$$
 q S(D)+(1-q)S(DV).
$$

For any fixed number $d$ of available messages, a deterministic decoder can name at most $d$ labels. A randomized decoder is a mixture of deterministic choices for each message. The same upper bound follows. Allowing shared randomness independent of the label also cannot improve it, by conditioning on the random seed. Apply the bound once after loss and once on recovery of the note.

To attain both simultaneously number the labels from zero in probability order. Store $i\bmod D$ inside and $\lfloor i/D\rfloor\bmod V$ in the note. Without a note return the internal index. With it return the internal index plus $D$ times the note index. Extend unused pairs arbitrarily. This recovers the top $D$ labels in the first case and the top $DV$ in the second with the same encoding.

For equally probable inputs the success numerator over $K$ is the minimum of $K$, $D(q+(1-q)V)$ and $qD+(1-q)K$. To guarantee recall at least $r$ when $`0<q\le 1`$, the least integer number of internal alternatives is
$$
 D_{\min}=\max\left(1,\left\lceil\frac{Kr}{q+(1-q)V}\right\rceil,
 \left\lceil\frac{K(r+q-1)}q\right\rceil\right).
$$
For zero loss it is $\max(1,\lceil Kr/V\rceil)$. With sixteen tasks, sixteen possible notes and a 95% target, the necessary internal alternatives are 16 with no usable note, eight when loss is 10%, and one when loss is 5%. That last design achieves 61/64 by reading the note when available and guessing one fixed task otherwise. Requiring perfect recall gives a very different result. **Any positive chance of losing the note requires retaining all sixteen alternatives internally.** The guarantee someone demands changes what they can safely delegate in this model.

[Lean](../../../papers/signal-2026-12-25/IDA-Measurement.zip) verifies the uniform decoder bound, lower-envelope identity and threshold reduction. The nonuniform attainability argument, integer rounding and interpretation are written proofs. The [script](../../../papers/signal-2026-12-25/IDA-Measurement/recall.py) checks 355,968 weighted encodings and 48,400 parameter settings. Use Python 3 with assertions enabled. Lean uses mathlib as in the public IDA Choice proof.

## What a person might teach us

A person may demand near certainty about something consequential even when a reminder is available. They may mistrust a theoretically reliable reminder. A predicted reduction in required storage need not change effort, let alone anxiety. Nothing here counts thoughts in bits or treats a 95% target as advisable.

One nonclinical hypothesis is that the **expected reliability** of getting an intention back matters to the ease of setting it aside. In an appropriately reviewed low-stakes task, give truthful information about cue availability. Compare equal writing effort and the same visible notice, varying known retrieval reliability. Ask the person to estimate that reliability before measuring any effect. Use invented task labels and exclude important obligations. Separate later exact recall from an intervening activity and the person's own difficulty turning attention to it. Do not silently remove someone's real reminder.

If cue reliability improves recall while reported effort and intervening performance stay the same, the storage result survives and the proposed link to relief has not been demonstrated. If merely forming a plan works just as well, the external reminder may be unnecessary. The published [choice test](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/CENTRE.md) and the [earlier literature on planning](https://pubmed.ncbi.nlm.nih.gov/21688924/) help separate those questions. No treatment follows.

[Archived EEG placement checks](https://github.com/thantiklermcirony/bounded-observer/blob/main/apps/ida-lab/PLACEMENT.md) are a separate measurement issue. The local copies of placement.py and placement.txt correspond to that public analysis and require its baseline.py and signals.py.


In this reading copy, the Lean links open [the separate archive](../../../papers/signal-2026-12-25/IDA-Measurement.zip) containing the original proof and study instructions.
