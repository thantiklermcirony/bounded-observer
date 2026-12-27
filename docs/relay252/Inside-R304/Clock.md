[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Clock.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# A hand that returns while the message moves

Daniel John Murray · R304 · 27 December 2026 UTC · [Guide](README.md) · [The transfer](Echo.md) · [Checks](../../../papers/relay-2026-12-28/Inside-R304/clockwork.py)

In the three-pass protocol the reader would seem to need someone outside the experiment to operate the switches. Here a **single time-independent Hamiltonian** implements the sequence with 24 binary sites, four particles and a hand with 48 distinguishable settings. At the transfer time the hand is back at its initial setting, the body and unused slots are blank, and the receiver holds the original message. The inputs and couplings are engineered. This is an existence result.

## 1 · Use the data to distinguish two visits to the same setting

There are 51 unitary steps. Steps 1–16 emit, 17 reflects the selected light subspace, 18–33 run the inverse, 34 changes the relative phase of light vacuum, 35–50 emit again and 51 formats the message. We count one complete body beat and swap as a gate. Write $S_j$ for the step from stage $j$ to $j+1$, starting at zero. Optionally append identity steps to reach $N\ge51$ links.

At stage $j$ let $P_j$ denote a data projector specified only by the following allowed packet weights. Work always at total charge four.

| Stage | Allowed number in the packets |
|---|---|
| 0 to 3 | 0 through $j$ |
| 4 to 46 | 0 through 4 |
| 47 to 49 | $j-46$ through 4 |
| 50 to $N$ | 4 |

The first restriction follows because a swap with a fresh slot releases at most one particle. For the last forward pass there must be four particles in the packets by stage 50 and a swap changes their number by at most one. Thus the earlier state has no component with fewer than four minus the remaining number of swaps. Formally, a forbidden component would evolve to a vector supported on final weights below four. Orthogonality under the unitary would contradict the actual final state having weight four. Formatting and padding stay in that sector.

Assign hand settings $h_j$ as follows. Stages 0 through 47 have their own index. Stages 48, 49 and 50 reuse settings 1, 2 and 3. Stages 51 through $N-1$ use $j-3$. The final stage $N$ reuses zero. Thus two stages sharing a setting have disjoint allowed weights. The joint markers

$$
 |h_j\rangle\langle h_j|\otimes P_j
$$

are mutually orthogonal. **There are $N-3$ hand settings.** This is minimal if a stage has a fixed pure hand label and must be distinguishable for every data vector in its listed envelope. Stages 4 through $N$ all admit the entire four-particle light sector. Pairwise orthogonality on that common space requires $N-3$ orthogonal labels. No such lower bound is claimed if additional details of the state, a different encoding or a different gate sequence are used.

## 2 · Eliminate the external switches

For a launch isometry $W_0$ that inserts a four-particle message and blank light, define $W_{j+1}=S_jW_j$. By construction $P_jW_j=W_j$. Define

$$
 H=\frac{\pi\hbar}{2T}\sum_{j=0}^{N-1}
 \sqrt{(j+1)(N-j)}
 \left(|h_{j+1}\rangle\langle h_j|\otimes P_{j+1}S_jP_j
 +\mathrm{adjoint}\right).
$$

The projections are couplings in a Hamiltonian. No packet count is taken. Every term preserves total charge. The hand can be a neutral register or one additional particle on $N-3$ modes with hopping in place of each hand transition. The latter realization uses the same binary occupation convention and five particles altogether. It still prescribes interactions within degenerate charge sectors.

The maps $|h_j\rangle\otimes W_j$ have orthogonal ranges. Acting on any one of these ranges, only its adjacent links contribute. On the backward link use $S_{j-1}^\dagger W_j=W_{j-1}$. These ranges form an invariant subspace in which the Hamiltonian is exactly the [binomial chain](Order.md) times identity on the unknown message. This is a direct intertwining calculation. It also applies to an input entangled with an untouched reference. There is no measurement between steps.

At time $T$ the state is $(-i)^N |h_0\rangle\otimes W_N|\psi\rangle$. This is a complete return of the hand and an exact transfer of the unknown input. The 24 sites at fixed charge have $\binom{24}{4}=10626$ configurations. With $N=51$ the model uses 510,048 dimensions in this sector, of which 3,640 are reached from the specified input subspace. The generator on that active subspace has occupied width $N\pi\hbar/T$. The final marker has vanishing launch moments through degree $N-1$, so the [R89 bound](Order.md) is attained. Padding increases the order of reaching the last marker. The order of writing the message remains 51.

## 3 · An interval of readiness

The total probability of being past the formatting step is

$$
 p_{\rm ready}(t)=\sum_{j=51}^{N}\binom Nj s^j(1-s)^{N-j},\qquad
 s=\sin^2(\pi t/(2T)).
$$

Conditional on the joint ready projection the message is exact, since the data state is identical at every accepted stage. This test can be made without resolving a particle configuration. Even without a flag, projecting the data onto the correct message on the receiving sites succeeds at least this often. In the folded clock some early stages share a hand setting with late stages. The early data components then have lower packet weight and cannot cancel an already complete message.

For $T/2\le t\le3T/2$, $s\ge1/2$. The binomial tail is increasing in $s$ by a coupling with the same uniforms. The worst miss probability in this interval is therefore exactly $\sum_{j=0}^{50}\binom Nj/2^N$. [Integer checks](../../../papers/relay-2026-12-28/Inside-R304/clockwork.txt) give the least link counts within this design.

| Desired miss ceiling | Links | Hand settings |
|---|---:|---:|
| 0.001 | 137 | 134 |
| One in a million | 161 | 158 |
| One in a billion | 181 | 178 |
| One in a trillion | 198 | 195 |

At 204 links the worst miss in the interval is below $8.06\times10^{-14}$. At fixed $T$ this uses four times the original spectral width. At fixed width it takes four times as long. These are single inspections on otherwise undisturbed runs.

## 4 · Reset and its limit

With no further coupling the device continues. At $2T$ every register returns to the launch state up to phase. The message is back in the source. Thus repeated cycles on this one input are possible, with no permanent file. A finite sequence of orthogonal labels can be copied reversibly at the receiving end if a fresh record is supplied for each copy, but those records are additional resources. Copying a superposition in a fixed basis generally entangles it with the file. A device returning *every* degree of freedom to what it was cannot leave a new distinguishable record inside. [Latch](Latch.md) quantifies what one may retain if the inspection time varies.

This is a static implementation of a prescribed operation list. The stage amplitudes are coherent, so the 51 gates are not observed at 51 equally spaced times. In particular the source is **not** independently left to run its original Hamiltonian on an external schedule. The beat matrices, inverse, collective packet controls, time scale, blanks and clean launch all enter the construction. A physical signal source with only outgoing channels cannot use it. The [calibration test](Test.md) shows how the hand can remain perfect even when the delivered message is wrong.

Earlier work in this programme used a [joint recorder in R139](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/signal-2026-12-25/Inside-R139/Clock). The general methods include [Hamiltonian computation](https://arxiv.org/abs/1712.07395) and [engineered spin transfer](https://arxiv.org/abs/quant-ph/0309131). Here the count of admissible packet weights lets the same hand setting have different functions on different visits.
