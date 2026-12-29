# How much blank memory does a yes-or-no observer need?

**R368 · Written proof and simulation**

[Permutation and quantum checks](resources.py) · [Output](resources.txt) · [Earlier binary experiment](../Draft-R367/README.md)

R367 needs the frequency with which **every** reading in a trial is positive. Suppose an observer can examine each sign once, cannot erase anything into an uncounted environment, and wants only the number of successful trials. For three readings in each of a thousand trials the final answer fits in ten bits. A universal closed detector of the kind below requires **1,594 initially pure qubits**, even with a perfectly programmed sequence of operations. The cost grows linearly with the number of trials. Its origin is the information hidden inside each negative answer.

## 1. Specify the instrument and the task

There are $k\ge1$ trials of $m\ge1$ binary slots each. For a deterministic input tape, count the trials whose signs are all positive. On quantum inputs reproduce the distribution of this count for the sequential projection experiment of R367. The latter requirement concerns the final statistic. We consider preserving every individual reading separately below.

The detector has dimension $d$, initially in an independent state $\rho$ of rank $r$. It meets a slot once by a nondemolition coupling

$$P_+\otimes U_{t,+}+P_-\otimes U_{t,-}.$$

The two pointer operations are unitary. They may vary with slot number. All working space carried by the detector, including hidden garbage, belongs to $d$. It never inspects a previous slot again. No new ancilla arrives during the run. The final answer is read from the detector alone. Predetermined scheduling is allowed, with a separate finite clock construction in Section 6.

The detector must count correctly for **every deterministic sign stream**, including calibration inputs. This prevents a device from exploiting advance knowledge of the answer distribution. A particular Hamiltonian with restricted possible histories, an observer able to revisit its inputs or a device that needs only an approximate frequency can present a different problem.

## 2. Exact size and preparation theorem

Define $R_m(k)=m^{k-1}(m+k)$. In this model the exact condition is

$$\boxed{d\ \ge\ r R_m(k).}$$

This is necessary for deterministic inputs alone. It is sufficient also for the quantum tally with separate trial systems as specified below. With base-two entropy $S$, the initial entropy deficit obeys

$$\log_2 d-S(\rho)\ \ge\ \log_2 R_m(k).$$

Equality is attained by a flat ready state of rank $r$ in dimension $r R_m(k)$. For fixed $d\ge R_m(k)$ the minimum deficit is $\log_2 d-\log_2\lfloor d/R_m(k)\rfloor$. A fully mixed pointer cannot perform even a single exact binary copy. The same statement does not apply to the measured system, which can start fully mixed.

### Why a negative answer leaves room occupied

Classify prefixes by the function they induce on all remaining input signs. At a trial boundary the class is the tally $j$. Within a trial keep $j$ and whether every sign so far in that trial was positive. Distinct classes have a common continuation giving different final answers. For example, when tallies differ one can spoil the current trial by a negative sign. With equal tallies, finishing positively distinguishes a live trial from a failed one.

The pointer supports for distinct classes at the same time are orthogonal. Apply the common continuation, which is a fixed unitary on the pointer. The final answers must be perfectly distinguishable. Take the span over all prefixes within each class. For a particular destination class, all source classes entering on a fixed sign have orthogonal images. The least possible dimension of the destination is therefore at least the maximum, over the two signs, of the sum of their source dimensions.

This recursion is attainable. Give each destination that many basis cells. For a fixed sign inject each incoming group disjointly into its destination. The two signs can reuse cells since they select separate operations. Each injection extends to a permutation of the full pointer. Total width cannot decrease because either fixed sign maps the whole old layer injectively into the next. The final layer therefore sets the needed dimension.

### Solve the recursion

Measure dimensions in units of $r$. Let $d_j$ be the widths after some whole trials, with $d_0=1$ at launch and missing entries zero. After $s$ slots of the next trial, $`1\le s<m`$, the live and failed classes at tally $j$ have widths $d_j$ and $s d_j$. Each negative sign carries both previous classes into failure. At the last slot a negative sign sends $m d_j$ into total $j$. A positive sign sends $(m-1)d_j+d_{j-1}$ there. Thus

```math
d'_j=(m-1)d_j+\max(d_j,d_{j-1}).
```

For $m=1$ this is the ordinary reversible counter. After $i$ trials the solution is

```math
d_j=m^i\Pr\{\mathrm{Binomial}(i,1/m)\ge j\}.
```

Indeed these entries are nonincreasing in $j$. At $j=0$ multiply by $m$, and for $j\ge1$ use the one-step binomial tail recursion. Summing the widths gives $m^k(1+k/m)$ by the tail-sum formula. The binomial law is a counting identity. It imposes no distribution on the measured signs.

The same argument handles different trial lengths $m_i$ within one tally. Replace the binomial variable by a sum of independent Bernoulli variables with parameters $1/m_i$. The width becomes $(\prod_i m_i)(1+\sum_i1/m_i)$. For consecutive groups whose **separate** counts must be available at the end, the widths multiply. Earlier counts stay distinguishable under every later continuation, and each old class runs its own scaled recursion.

## 3. Why the smaller detector gives the right quantum frequencies

Use a separate trial system for each trial. It may include a root qubit, its hidden neighbours and internal ancillary systems. Apply prescribed unitaries between slots. Once a trial finishes its system has no further interaction. Different trials can even be initially entangled, although independent draws are needed for ordinary independent-sample error estimates.

Let $K$ be the product of all positive projectors with the intervening trial unitaries and let $E=K^\dagger K$. On a pointer state in incoming tally class $j$, every failed sign path lands in class $j$ and the sole all-positive path lands in $j+1$. The latter has probability operator $E$ tensored with identity on that incoming class. By unitarity the complementary operator is $I-E$.

There is one potential interference term. An incoming $j$ success and an incoming $j+1$ failure can land in the same final count. If their last signs differ, the last root projectors have orthogonal ranges. If the last signs agree, the same pointer permutation preserves orthogonality of their distinct predecessor classes. Thus the cross term vanishes on tracing the finished trial system and compressing to the indicated tally. For a one-slot trial the two relevant last signs always differ.

Working backwards from the terminal count projector now gives the same effects as summing the tensor products of $E_i$ and $I-E_i$ over the corresponding pass patterns. This proves the tally law without requiring a coherent sum of failed paths to behave like a list of classical measurements. It does not guarantee the individual negative histories or their conditional quantum states.

**Failed control.** Take three nominal one-slot trials on a single coherently reused qubit starting at zero, applying a Hadamard before each computational-basis count. Call one positive. An incrementing pointer yields count probabilities $(1,5,1,1)/8$. Actual individual projective readings give $(1,3,3,1)/8$. The intervening reuse permits interference. A fresh-system assumption or a stronger instrument is essential.

## 4. The cost survives a nonzero error allowance

Let the terminal detector report the **exact count** with probability at least $1-\epsilon$ for each deterministic stream, $0\le\epsilon<1/2$. Let $h_2$ denote binary entropy. Then

$$
\boxed{\log_2 d-S(\rho)\ \ge\ \log_2 R_m(k)
-[k(m-1)+1]h_2(\epsilon)-\epsilon\log_2 k.}
$$

Here the error is a chance of a wrong integer count. Statistical uncertainty of an inferred frequency is a different quantity.

**Proof.** Construct a code of deterministic words using the width recursion with unit starting width. At each destination retain one sign attaining the maximum incoming sum, and append that sign to **all** previously selected prefixes feeding it on that sign. The union at the end has exactly $R_m(k)$ words. This selection is combinatorial and does not depend on any approximate device.

Choose a word uniformly on that code. Describe it by its final count and walk backwards. Given the current class the last sign is known by the selection rule. There are at most two possible predecessor classes. At the first slot of each trial there is only one predecessor once the chosen sign and destination are fixed. At most $k(m-1)$ binary predecessor choices, with deterministic padding if needed, complete the description.

Given the true later choices in this reverse description, one binary predecessor choice can be read from the final pointer with error at most $\epsilon$. Mathematically undo the fixed known suffix, including the current sign, then apply a common continuation separating the two predecessor classes. Measure the terminal count. The worst-case guarantee covers the continued streams, including those outside the selected code. This information bound requires no actual reverse control on the physical device.

For the final count, the entropy left after its attempted readout is at most $h_2(\epsilon)+\epsilon\log_2 k$, by specifying an error bit and, on error, one of the $k$ alternatives. For each binary predecessor the remaining conditional entropy is at most $h_2(\epsilon)$ by the same argument. Apply data processing separately to these decoders given their true side information and sum by the chain rule, as in [R334](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Inside-R334/Switch.md). The mutual information of the uniform code and the final pointer is at least the displayed right side. It is at most $\log_2 d-S(\rho)$ because all conditional pointer states are unitarily related to $\rho$. This proves the bound.

For $m=3$, $k=1000$ the exact deficit is at least 1,593.347 bits. Even a one-percent chance of a wrong integer, guaranteed for each stream, leaves a lower bound of 1,431.580 bits.

## 5. Which record really needs to survive?

| Requested output for $k$ trials of $m$ slots | Minimum $d/r$ |
|---|---:|
| Every binary sign, with ideal conditional branches | $2^{mk}$ |
| Pass or fail of each trial | $(m+1)^k$ |
| Only the total number passing | $m^{k-1}(m+k)$ |

For all signs, every terminal deterministic word must be distinguishable. Fresh zero cells and controlled copies suffice, preserving the Lüders branches when read in their recorded basis. For individual flags use one tally per trial. These constructions allow coherent records up to readout. No environment-induced permanent decoherence has been assumed. The tally and flags meet the weaker output task for separate trial systems.

R367's two-qubit example uses 512 settings of three reads each and three calibration comparisons of two reads. Under its tracial preparation the first positive probability is known to be $1/2$, so the unconditional two-positive frequency suffices for each calibration comparison. For another initial state the denominator also needs to be obtained.

For illustration, with 1,000 trials per setting the final 515 counts have about 5,133 bits of possible labels. The exact universal detector requires at least **818,820.899 bits of entropy deficit**, or 818,821 pure qubits when rounded once across the entire device. Separate flags require about 1,028,755 bits and all signs require 1,542,000. This sample size illustrates the accounting. It is no guarantee of accurate Hamiltonian reconstruction.

## 6. Where the reset and the clock live

One closed realization preloads 515,000 separate maximally mixed two-qubit systems for this example, using 1,030,000 qubits of capacity and zero initial entropy deficit in those systems. Their generators and switch calibrations must match. An alternative could swap fresh full systems through one physical generator if that access were supplied. Endpoint access alone does not guarantee a way to replace the hidden system. These are sufficient architectures, with no minimum-copy claim for a specially controllable source.

The pointer cannot reset itself inside the one-pass model. A unitary mapping all selected, perfectly distinguishable histories back to the same ready subspace needs the distinctions elsewhere, including ones invisible in the count. Reusing the apparatus by jointly reversing earlier source operations would change the access model. For a full return of apparatus and sources, keeping independent extra classical records needs a further record space, as in [R339](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Inside-R339/Resources.md). Entropy deficit here measures state preparation relative to uniform. No heat bath, erasure energy or time scale is inferred.

For a fully specified circuit of $q$ slots and between-slot gates, [R364's finite transfer clock](../Draft-R364/Reader.md) adds $q+1$ positions in a pure initial position. With gates $G_j$, generator links $\omega\sqrt{j(q+1-j)}|j\rangle\langle j-1|\otimes G_j$ and their adjoints, the complete computation arrives at $\pi/(2\omega)$ with norm budget $q\omega$ for the generator. Counting each read coupling and each interval once, and absorbing local rotations into these gates, the illustration uses 2,569,000 links and 21.293 further bits of initial alignment. This is a conditional circuit embedding. Programming an unknown wait into a Hamiltonian link is an additional interface assumption. A device with an ordinary unknown free evolution need not supply it.

The earlier [R347 history bound](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Inside-R347/Capacity.md) asks how well a retained quantum environment can imitate independent dephasing. Here a persistent observer must itself read a particular statistic exactly or with bounded counting error. Its clean preparation depends on which histories are allowed to become indistinguishable.

**Reproduction.** Run **python -B resources.py** with NumPy. The [script](resources.py) checks 77,066 deterministic streams in 21 cases, the reverse code and its distinguishing continuations, coherent tallies for initially entangled trial systems, and the failed reuse control. [Output](resources.txt). No hardware or Lean verification.
