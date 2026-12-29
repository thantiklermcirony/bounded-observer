# A clock that records the whole trial

**R364 · Constructive model with a finite memory · Written proof**

[Source and reader checks](reader.py) · [Results](reader.txt) · [Earlier clock construction](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Draft-R362/Clock.md)

Can the predicted record be made and assessed inside a single finite experiment? Here is one Hamiltonian that does this. It uses one initial state of the source, a clean memory, an initial clock position and no random choices. It preserves the failures as well as the successes. A different apparatus that uses the clock to tell the source which symbol to emit can counterfeit the result. The distinction matters for a test of the source's size.

## 1. What a clock position carries

Let $P_0,\ldots,P_3$ be orthogonal projections summing to identity on the tested source. One step is always the same unitary $U$. Each tape cell starts at 0. A writing gate on a fresh cell is

$$
W_j=\sum_{a=0}^3 P_a\otimes X_j^a,\qquad X|s\rangle=|s+1\bmod 4\rangle .
$$

Use $W_0$, then $U$ and $W_1$, and so on up to $W_{104}$. No gate in this list uses a previous symbol as a control. The backward gates are the inverses. For a pure input $v$, the state at the end of these 209 instructions is

$$
\sum_y P_{y_{104}} U P_{y_{103}}\cdots U P_{y_0}v\otimes |y_0\ldots y_{104}\rangle .
$$

Thus reading the tape has the law of consecutive sharp measurements with the usual projection update. This follows by squaring the norm of the coefficient at each orthogonal string. A mixed input or an untouched reference changes nothing in this argument. Writing can destroy interference. No copy of the unknown quantum state is required.

**Two sources attaining the target.** In dimension eight choose one of the words $00112233$ and $01123221$. For that word $w$, take $P_a$ to select those addresses $j$ with $w_j=a$, and $U|j\rangle=|j+1\bmod 8\rangle$. Both words have eight distinct cyclic ordered pairs. The rank lists are $(2,2,2,2)$ and $(1,3,3,1)$ respectively. Every initial address emits a rotation of the chosen word. Different addresses produce orthogonal histories. Every initial density matrix therefore passes the exact score with certainty at completion, with the initial diagonal giving the distribution of phases.

The same shift can be generated on the source alone over a duration $\tau$ by

```math
f_m(j)=8^{-1/2} e^{2\pi i m j/8},\qquad
H_*=\sum_{m=-4}^{3}\frac{2\pi m}{8\tau}|f_m\rangle\langle f_m| .
```

Indeed $`e^{-i\tau H_*}f_m=e^{-2\pi i m/8}f_m`$. The joint device below implements the shift directly on each source link. It does not run $`H_*`$ continuously in parallel. Its hop couplings must realize the chosen $U$ and its adjoint. Access to a sealed instrument that only supplies forward, classically timed queries would be a weaker resource.

## 2. How the reader decides

Freeze the two words and label meanings before launch. Allow their rotations, preserving the stated label names. Work on the tape after all 105 cells have been written.

1. For each of the sixteen rotations compare $y_0,\ldots,y_8$ against the eight letters and the repeated first letter. Count mismatches modulo 10 in a temporary register. If there are none, add the corresponding family number 1 or 2 to a tag modulo 3. Reverse the nine mismatch additions. The temporary register returns to zero coherently. At most one rotation matches. This costs $16(9+1+9)=304$ instructions.
2. For each $t=8,\ldots,103$ increment a counter modulo 97 if the pair $(y_t,y_{t+1})$ differs from $(y_{t\bmod 8},y_{(t+1)\bmod 8})$. These 96 comparisons test both endpoints at their assigned times. Keeping the learned first eight symbols makes the test independent of which rotation succeeded.
3. In one final instruction add a function of the tag and miss count to a five-level flag modulo 5. A zero tag or more than two misses gives flag 0. With a valid tag and zero misses the flag is 1 or 2 according to the family. With one or two misses it is 3 or 4 respectively. Any choice of which flags count as evidence must precede the run. The exact and tolerant tests have different statistical bounds.

Each instruction is a permutation on its basis or a source unitary. The label tape and accumulated errors remain available even when a flag is zero. If the clock is incomplete, return a separate inconclusive outcome. Never reinterpret a partially written tape as data.

The clean auxiliary dimensions, in addition to the clock, are $4^{105}$ for the tape and $10,3,97,5$ for the four registers. Including a source of dimension 8 and a clock of dimension 769 gives

$$
769\cdot8\cdot4^{105}\cdot10\cdot3\cdot97\cdot5 .
$$

An abstract binary encoding of this product needs 237 bits of address space, or qubits for coherent execution. A separate binary encoding of each factor uses 239 qubits. This accounting excludes implementation hardware and the resources for preparation and readout. The tape uses 210 bits because it can distinguish all $4^{105}$ strings. This is not a minimum for estimating just one decision bit.

**A cost of incomplete blanks.** Suppose the tape starts in an independent state $\sigma$ of rank $r$ on a memory of dimension $D$. Require a distinct, perfectly readable record of every possible classical history under memory-only conditional unitaries $V_y$. Then the translated supports $V_y\mathrm{supp}(\sigma)$ must be mutually orthogonal. Hence $`D\ge r\,4^{105}`$. More generally the success probability of any memory-only decoder for a uniform choice of history is at most $`D\|\sigma\|_{\rm op}/4^{105}`$. Multiply $`V_y\sigma V_y^\dagger\le\|\sigma\|_{\rm op}I`$ by the corresponding positive decoding effect, take traces and sum. For the actual tape filled with a maximally mixed state every classical history gives exactly the same tape state. These bounds concern a general historical recorder. The two ideal cyclic sources use only sixteen histories in total.

## 3. One time-independent generator

There are 610 instructions. Denote them by $G_j$ in chronological order, pad with identity gates through $N=768$, and write $A_j=G_j\cdots G_1$ with $A_0=I$. Let the clock start at zero. With $\hbar=1$ and fixed $\omega>0$ use

$$
H=\omega \sum_{j=0}^{N-1}\sqrt{(j+1)(N-j)}
\left(|j+1\rangle\langle j|\otimes G_{j+1}
+ |j\rangle\langle j+1|\otimes G_{j+1}^\dagger\right).
$$

The clock hops only between adjacent positions. Each hop touches at most five data registers. This is a sparse instruction graph, with no claim of nearest-neighbour geometry for the data wires. Conjugating a bare clock by $\sum_j |j\rangle\langle j|\otimes A_j$ gives exactly $H$. The bare clock is the sum of $N$ independent bit flips restricted to the symmetric subspace, in the basis of excitation counts. Thus $`\|H\|=N\omega`$. From clock position zero and data $v_0$ the joint state at phase $x=\omega t$ is

$$
\sum_{j=0}^N \sqrt{\binom Nj}(-i\sin x)^j(\cos x)^{N-j}|j\rangle\otimes A_jv_0 .
$$

All clock positions $j\ge610$ carry the same finished data. The completed part therefore factors into the completed clock wave and exactly the desired experiment. Its weight is independent of the entire input and of the gate values. No stream of externally scheduled reads is used. This calculation refers to a final flagged read. A record of the apparatus at every intermediate physical time would be a different experiment. There is no claim of a monotone classical trajectory of the clock.

At $x=\pi/2$ completion is certain. More generally for $\sin^2 x\ge15/16$ let $J$ be the measured position. Applying Markov's inequality to $2^{-J}$ gives

$$
\Pr(J<610)\le 2^{609}\left(\frac{17}{32}\right)^{768}<3\cdot10^{-28}.
$$

At the least favourable endpoint the direct binomial sum is about $1.80\cdot10^{-40}$. These are ideal timing tails. The clock still needs initial alignment and an opportunity for the final read. At $x=\pi$ the experiment has undone itself. If $`\|H\|\le E`$ the first exact endpoint costs time at least $\pi N/(2E)$ for this design. This follows directly from the chosen normalization. No universal speed limit is asserted.

The transfer and propagation techniques build on [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131) and [Bausch and Crosson](https://arxiv.org/abs/1609.08571). The specific application here is a fixed-source history instrument, a downstream comparison with retained failures and an explicit cost for the internal reader.

## 4. The boundary of the inference

The tested source has eight directions in the examples. The full autonomous machine has vastly more. The source inference applies only if the same $U$ and projections are used at all interrogation links, with no extra controls from the tape or clock phase. The joint Hamiltonian has reciprocal hops. The exact finished state implements a circuit with no feedback of earlier answers into later questions. This is an operational statement about that circuit.

A counterexample needs just four source directions. Initialize one in the desired starting symbol and use single-address projections. At transition $t$ replace $U$ by the cyclic addition of $w_{t+1}-w_t$ modulo four, extending $w$ periodically. The same clock construction now prints a perfect history from that launch. Encoding the successive gates in a time-independent clock Hamiltonian preserves autonomy. The clock is supplying the missing pattern. A fixed four-direction source with no such time instruction does not acquire that capability by being observed. Even an ideal score cannot by itself certify the tested boundary.

One separate commissioning check can reject a printer that ignores the source. Replace the first post-training advance, between $y_8$ and $y_9$, by identity while keeping the recording and scoring gates unchanged. Each of the last 95 ordered pairs is now one position out of phase. Because the cyclic ordered pairs are distinct, all 95 disagree. The reader rejects both genuine cyclic sources under this change. A tape prefilled with the answer and disconnected from the altered link would keep passing. A controller programmed to anticipate both tests can imitate both, so the intervention and its isolation still need physical justification.

The [check](reader.py) exhausts all nine-symbol training strings, all single substitutions in the sixteen ideal histories, the one-step hold and the clock coefficient identities. It also checks the Fourier formula numerically. The large Hamiltonian is treated by its exact decomposition. No physical trial is reported.
