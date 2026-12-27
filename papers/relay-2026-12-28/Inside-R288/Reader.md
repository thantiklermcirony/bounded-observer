# The same two devices, the same 314 contacts

R288 · [Exact decision](Decision.md) · 27 December 2026 UTC · [Proof draft](Intervention.md) · [Reader program](compress.py) · [Numbers](compress.txt)

Compare the five-level reflection $U$ with $U$ preceded by a phase of 0.01 radians on input $k=10$. Start the store maximally mixed. The alternatives are equally likely and known, the same alternative is used throughout, phases are stable and the controls are ideal. This is a binary discrimination problem. It differs from testing an unknown device for every possible fault.

| Inputs | Probability of a correct decision |
|---|---:|
| The usual $h=01$ at every contact | Exactly 50% |
| A fresh maximally entangled carrier and reference at every contact, with any final joint measurement | At most 53.831% |
| A coherent choice between sending only $h$ and sending only $k$, with the reader below | Above 99.99% in the calculation |

Each experiment uses the device 314 times. They require different equipment. In particular the third relies on phase coherence across the entire run. It requires no measurement-conditioned choice of inputs.

## The upper bound for independent inputs

For the specified fresh Bell inputs the change is a phase on one reference label of probability $1/4$. The reference sequence has maximally mixed marginal because the process is trace preserving. A fixed purification then has squared overlap $(1-\tfrac34\sin^2(\theta/2))^n$ with its phase-rotated version. Discarding the inaccessible systems can only reduce the trace distance. At $n=314$ the distance is at most 0.07661730. This gives the stated decision bound. The nominal three-cell support test rejects the phase rival with probability about 0.0000529117. A [separate argument](Decision.md) addresses arbitrary fresh, classically selected probes.

## A reader that need not keep the whole record

Use an equal superposition of two control labels with the same charge. Each incoming blank is either left as $h$ or swapped to $k$ according to this control. Neither orientation changes its total charge. The unknown phase therefore accumulates as a relative $n\theta$. To read it back we must keep the two output branches coherent without measuring the initial or final store levels.

Write $D=S+1$. Use $D^2$ memory slots, indexed by a formal pair $(j,i)$ with charge $S+i-j$, plus the control. Start with a single definite charge-$`S`$ slot. The labels represent a basis for the span of all possible output histories. They are **not** readouts of the hidden initial and final levels. In each control branch, form the matrix whose columns are the compressed output amplitudes for store paths starting at $i$ and ending at $j$, including the pending carrier. Initially the column is the starting slot times $\delta_{ij}$. For a new output $x$, sum the old columns ending at $l$ times the transition amplitude from $l$ to $j$ for $x$.

By conservation every such column has total charge $S+1+i-j$. The sector indexed by $i-j=a$ has at most $D-|a|$ columns and exactly that many available memory slots with outgoing carrier fixed at $h$. Thus in each sector rotate an orthonormal basis of the column span into those slots, discharging $h$. This partial isometry extends to a unitary in that sector by completion of orthonormal bases. Control the two choices of rotations coherently. The extra phase on a $k$ input is a scalar throughout its branch and changes none of these subspaces. The same reader works under both alternatives. Every discarded carrier is now in the same definite state. Thus the overall distinguishability of control and outputs is preserved.

The final states commute with total accessible charge, so the positive and negative spectral spaces of their difference can be measured within charge sectors. Their trace distance is $F_n|\sin(n\theta/2)|$ as in the proof draft. [The calculation](compress.txt) checks sector sizes, rotations, state preservation and agreement of this compressed distance with a second calculation on the forgotten registers. For $S=4$ the distance is approximately 0.99999968 at 314 contacts. A measurement of the control alone need not attain this result.

## What is being counted

The register with control has $2D^2=50$ logical dimensions and charge width $2S=8$ pairs in this example. The two branches share the same physical charge range. It needs a fresh carrier at every step, access to it before and after the device, a time-dependent program, a clock, phase-stable control, a terminal measurement and a known model of both alternatives. Keeping 314 carriers or an arbitrary external phase source is not part of the construction. No claim of minimal memory, gate complexity, robustness to miscalibration or laboratory operation. For this particular extra phase the [qubit echo](Decision.md) needs less memory. The larger reader also supplies the initial record for [the final split](Split.md). The values are floating-point calculations supported by an analytic argument. They have not been externally reviewed.
