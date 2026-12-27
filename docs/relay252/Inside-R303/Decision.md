[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Decision.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# Same count, opposite conclusion

Daniel John Murray · R303 · 27 December 2026 UTC · [Replay](../../../papers/relay-2026-12-28/Inside-R303/adaptive.py) · [Output](../../../papers/relay-2026-12-28/Inside-R303/adaptive.txt)

A measurement has to be specified before its information has meaning. The following two finite results locate the issue.

## If a reader can only see number

Each packet has occupations zero and one with no degeneracy. A reader who carries only classical outcomes and uses local effects commuting with number has a particularly simple optimum. Count **every occupation** and keep the string. This remains optimal with any amount of classical adaptation or randomization.

Indeed, at each leaf the effect is a tensor product of positive diagonal matrices, in whichever order the transcript specifies. On an arbitrary joint state only diagonal entries contribute. Completeness makes the leaf probabilities given a basis string a stochastic channel. The reader can therefore be simulated by measuring all occupations first and then sampling from that channel. By data processing, the reader learns no more than the string, which is itself allowed. Discarding an unobserved body before this argument changes nothing.

A fresh auxiliary state diagonal in charge, a charge-preserving interaction and a charge-invariant pointer give just such effects. Rotating the incident packet by any phase leaves the outcome distribution invariant, by rotating the auxiliary by the same phase and commuting the joint rotation through the experiment. The conclusion can fail with a phase reference, a carried quantum system or internal degeneracy in a number sector.

## Now allow a phase standard

Take $K=2m$ equiprobable messages $(x,j)$ where $x$ is a bit and $`0\le j<m`$. Encode each logical qubit in the two physical packets $|0_L\rangle=|10\rangle$ and $|1_L\rangle=|01\rangle$. For the first bit use two logical qubits with

$$
 \Phi=(|0_L0_L\rangle+|1_L1_L\rangle)/\sqrt2,\quad
 \Psi=(|0_L1_L\rangle+|1_L0_L\rangle)/\sqrt2,
$$
$$
 |s_0\rangle=a\Phi+b\Psi,\qquad
 |s_1\rangle=b\Phi-a\Psi,\qquad
 a=\sqrt p,\quad b=\sqrt{1-p}.
$$

For each of the $\lceil\log_2 m\rceil$ bits $u$ of $j$ append $(|0_L\rangle+(-1)^u|1_L\rangle)/\sqrt2$. Every word has exactly $2+\lceil\log_2 m\rceil$ particles. All words are orthogonal. An emitter can hold the prepared sequence and release one slot into a fresh empty packet per tick by swaps and a cyclic shift. Preparation of the word is an input resource. The mechanism differs from the eight-site experiment.

* Each physical packet has reduced state $I/2$ for every word. Even a perfect measurement on an isolated packet gives zero information about the label.
* Counting the full string gives a noisy copy of $x$ in the parity of the first two logical occupations, with error $1-p$. Everything else is fair conditional on the parity and carries no additional information. This gives $1-h_2(p)$ bits, tunable to any value in $[0,1]$.
* With ideal phase-sensitive single-packet measurements, **all** $\log_2 K$ bits are recoverable. Count the first logical pair. For either outcome the two possible normalized states of the next pair are orthogonal real combinations $\alpha|10\rangle+\beta|01\rangle$. Measure the first packet in the $X$ basis. For sign $s=\pm1$ the last packet has amplitudes $(s\alpha,\beta)$ in number order, an orthogonal pair of alternatives. Use the basis selected by the preceding results. For each remaining logical pair the product of two $X$ signs is $(-1)^u$. Only classical outcomes pass between measurements.

Take $K=70$. With $p\simeq0.920523598575$ the count gives 0.599668434 bits, exactly the [random-basis average](Uniform.md) at the unrounded root. Set $p\simeq0.920617399519$ to get 0.600000 bits. In either case the adaptive read gives 6.129283017 bits in this 16-packet example. Matching a scalar statistic does not match the 48-packet model, its state or its particle count. The example extends to any even $K$.

An ideal phase standard is a resource. The finite references used in [the actual switch](Reader.md) only approximate unit visibility. A related general result on perfect local discrimination of two pure orthogonal states is [Walgate, Short, Hardy and Vedral](https://arxiv.org/abs/quant-ph/0007098). The calculation here uses explicit settings for the entire alphabet.

## Why compare these two experiments?

At $n=64$ in the full qubit space with $K=2^{64}$ and no carried quantum memory, the [uniform bound](Uniform.md) with $\epsilon=0.01,\chi=0.0001$ puts every fully refined read within 0.03526 bits of the random mean except on a set of bases of probability less than $\exp(-10^9)$. At $n=128$ even 32 qubits of carried memory give an upper bound within 0.04166 bits of the mean, with a smaller exception. These examples are analytical bounds evaluated in [adaptive.py](../../../papers/relay-2026-12-28/Inside-R303/adaptive.py), with no exponentially large matrix allocated. The random-basis hypothesis is doing essential work.
