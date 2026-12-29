# An observer that pays for its own question

**Daniel John Murray · Bounded Observer · R380**

[Single-round proof](Timing.md) · [Exact arithmetic](rounds.py) · [Results](rounds.txt) · [Earlier autonomous readers](../Draft-R378/Machine.md)

## 1. Repeating the experiment on the same hidden state carrier

After the previous observations, even conditional on all earlier settings, records and hits, the finite device has some density matrix. Leave all earlier records isolated from future tests. The device still has the same dimension bound and the same dynamics. Supply the next control bank independently of that conditional state. For monitoring, swap in a clean port, retaining the old port in the reader. For the direct test the old port can remain in place.

Write $Y_i=1$ for the hit in round $i$ and $\mathcal F_{i-1}$ for the available history before choosing the next schedule. Use $d=D$ for monitored dephasing, $d=2D$ for the direct test. With the register readout,
$$
 \Pr(Y_i=1\mid\mathcal F_{i-1})=p_0=1/K\quad\text{under independent service},
$$
$$
 \Pr(Y_i=1\mid\mathcal F_{i-1})\ge p_1=(J-d)/(d(J-1))\quad\text{under finite reuse}.
$$
These formulas average over the new private settings. They need not hold conditional on the new settings. With a random pair and a plus outcome (including any flag), replace the two rates by $1/2$ and $(1+b(d,J,K))/2$. Use $p_1>p_0$. No hidden reset or independence of successive device states is assumed.

To see the consequence, generate each hit by thresholding a new uniform variate at its conditional probability and draw any other records from the corresponding conditional distribution. This constructs the specified joint classical law. Thresholding the same variates at $p_1$ gives independent Bernoulli hits no larger on each finite trial. Thus with $R$ rounds, calling the device finite when $\sum_iY_i\ge t$ yields

```math
 \alpha=\Pr\{\mathrm{Bin}(R,p_0)\ge t\},\qquad
 \beta\le\Pr\{\mathrm{Bin}(R,p_1)<t\}.
```

Here $\alpha$ calls independent service finite, $\beta$ misses finite reuse. In an error model it suffices to have a conditional upper bound for independent service, giving an inequality for $\alpha$ as well.

## 2. How tight is the evidence?

For multiples of $d$ the clock and shift examples attain the averaged rate $p_1$ on **every** input. They give iid hit bits even on repeated use with no hidden reset. At the decision stage use only those bits. For the simple endpoint pair, the likelihood ratio is increasing in the total count. Moving acceptance toward higher counts improves finite detection at a fixed type-I level. Randomize on the boundary count to equalize errors. This minimizes the larger error against the endpoint pair. It remains optimal against the finite class by the coupling above, since the rule is monotone. Extra rounds can always be ignored. This proves minimality for these settings and these compressed observations. Retaining schedule labels, changing the experiment or adapting settings is a different optimization.

| Memory cap 4 | $J=K$ | Rates $p_0,p_1$ | Rounds | Decide finite at | $\alpha$ | Worst $\beta$ | Calls after padding |
|---|---:|---:|---:|---:|---:|---:|---:|
| Monitored dephasing | 16 | 1/16, 1/5 | 63 | 8 | 0.041962 | 0.047319 | 1,890 |
| Same, conditional deviations up to 0.01 | 16 | 0.0725, 0.19 | 86 | 11 | 0.046418 | 0.048282 | 2,580 |
| Direct, either target | 32 | 1/32, 3/31 | 146 | 9 | 0.040593 | 0.049683 | 9,052 |

The middle row reports upper bounds. Its allowance covers the entire conditional probability error per round, including preparation, control, isolation and readout. A laboratory would have to establish such bounds separately. An average gate error is insufficient. Shared drift can defeat an unconditional error budget.

For the first row the best randomized rule at 61 rounds has worst error 0.050164737. At 62 rounds decide finite for eight or more, and with probability about 0.177078182 for exactly seven. This gives 0.047994325. A deterministic count threshold takes 63 rounds. The script uses integer binomial masses and exact fractions for all comparisons, printing rounded values. The one-sided [support test](Prior.md) has a different tradeoff in coherence and duration.

## 3. A finite reversible controller

A time-dependent list of ideal controls may look like help from outside the system. Here is an explicit finite enlargement for a preassigned number of rounds. It requires initialized resources and an isolated part of the observer.

1. Allocate one independent bank per round. Store a coherent setting $j$ with amplitudes $\sqrt{w_j}$ on $J-1$ orthogonal labels. Use a $K$-level uniform placement register. Initialize a clean flag counter of size $N+1$ and a clean port for each monitored round, $N=J+K-2$. Keep one output bit per round. No settings or records are recycled.
2. For ticks $h=1,\dots,N$, the pulse is selected exactly when $`r<h\le r+j`$. Use the direct or monitored controls in [Timing](Timing.md). After $K-1+j$ active calls turn off the monitoring and allow common unconditioned calls through tick $N$. They do not alter the reduced statistics of the private return measurement. Distinct $j$ labels stay orthogonal throughout.
3. Undo the uniform preparation on the placement register. Copy the Boolean predicate “placement zero or counter nonzero” to the hit bit, omitting the second clause without monitoring. Use the bits as unchanged controls on a reversible tally modulo $R+1$, then XOR the threshold comparison into a final bit. Retain all work registers. Orthogonal labels never mix again, so tracing them out gives the classical mixture and the same count distribution as immediate measurements.
4. Write the whole padded circuit as $G_0,\ldots,G_{L-1}$ on one fixed Hilbert space, with any idle steps included. One unitary
$$
 C=\sum_{\ell=0}^{L-1}|\ell+1\bmod L\rangle\langle\ell|\otimes G_\ell
$$
advances both program and laboratory. Orthogonality of clock positions and unitarity of each gate give $C^\dagger C=CC^\dagger=I$. Start the clock at zero and read at the agreed stopping time. The waiting interval must be finite if this clock is cyclic.

An upper bound on initialized bank dimension for each monitored register round, including its hit bit and one swap port, is $4(J-1)K(N+1)$. In the first example this is 29,760 per bank. Sixty-three banks use at most 945 physical qubits for this encoding with 15 per bank, before the common clock, working port, hidden device, tally, comparison output and gate implementation. This intentionally simple construction uses large protected storage. The direct register version omits the spare port and counter. Perfect controls on arbitrary finite spaces, state preparation and a readout convention remain explicit costs. No energetic cost or hardware fidelity is obtained from this dimension count.

The finite alternative plus this controller lies in the trace representation of the founding law. The ideal service over a finite horizon can also be dilated by allocating fresh inaccessible systems for each call. The result therefore discriminates one specified **resource bound**. A positive or negative conclusion can never determine the total size of the universe from these data alone.

## 4. How to try to break it

In a closed circuit simulation use the equality device, a non-block-diagonal unitary and a random initial state entangled with a reference. Check the return effect's least eigenvalue before averaging over devices. Include every leak and the final round. Attempt to beat the false-acceptance bound while changing the conditioned memory state. For a hardware study the key control is withholding the private schedule from the device except through its port. If an apparatus reads the controller or draws new hidden degrees of freedom, it lies outside the finite model. Distinguishing those failure modes requires calibration or a larger model. No laboratory run or independent review is reported.
