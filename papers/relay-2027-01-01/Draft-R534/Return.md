# A comparison that needs no independent incoming questions

**R534 · Conditional theorem and finite designs**  
[Core Lean proof](Reverse.lean) · [One-round computation](model.py) · [Block certificates](blocks.py) · [Three rates](Rate.md) · [Why an equal exit?](Arms.md)

What if a source and a reader share an arbitrarily detailed past? A regular answer test can be defeated if a copy of the questions is already inside the reader. A reversible comparison can instead charge for keeping that copy. This requires control over how a trial is undone.

## 1. The test

Label the possible questions by $i=1,\dots,m$. At the start allow an arbitrary collection of work vectors $x_i$ with $`\sum_i\|x_i\|^2=1`$. The arm probabilities may be anything at all. Work vectors may include a reference system. They may encode the entire arm label.

1. In each arm run the prescribed computation $U_i$ reversibly. Retain its work history. A fixed work subspace can be embedded isometrically in a larger space with specified scratch registers. Count an initially invalid workspace as failure.
2. Apply a success filter $G_i$ in the forward space. Its eigenvalues are amplitudes between zero and one. Operationally one can rotate a flag conditional on the computed score and require the accepted flag.
3. Apply the actual reverse $`U_i^*`$ and check the starting work subspace. The effective operation is $`K_i=U_i^*G_iU_i`$. This is different from resetting the work to an agreed answer.
4. Project the question arms onto the equal superposition, leaving the work state untouched. Every failed requirement counts. In a binary implementation apply a Hadamard to each label digit and require all zeros.

The measured probability is

```math
p_{\rm return}=\frac1m\left\|\sum_i K_i x_i\right\|^2 .
```

An ordinary archive of measured questions cannot implement these coherent operations. A black box that claims to be carrying them out is insufficient. We assume the controls, their isolation, the allowed starting subspace, and a final measurement. The physical question is whether those can be built and checked inside a system. [Arms](Arms.md) derives the equal comparison on a calibrated span under specified path tests.

## 2. Why the reverse matters

If for every common work vector $v$ we have $`\sum_i\|K_i v\|^2\le m B\|v\|^2`$, the return probability is at most $B$ even for different $x_i$. Put $y=\sum_i K_i x_i$. Then

```math
\|y\|^2=\sum_i\langle x_i,K_i y\rangle
\le\Big(\sum_i\|x_i\|^2\Big)^{1/2}\Big(\sum_i\|K_i y\|^2\Big)^{1/2}.
```

We used self-adjointness. In a complex space take real parts. More generally the sharp bound uses $`K_i K_i^*`$ on the output side. It need not follow from an input-side bound for nonreciprocal operations. In finite dimensions the sharp bound for the specified positive filters is the largest eigenvalue of $m^{-1}\sum_i K_i^2$, by taking inputs proportional to $K_i v$ at a top eigenvector. A compression obeys $`K_i^2\le U_i^*G_i^2 U_i`$ since $`U_iU_i^*`$ is a projection.

For a deterministic classical mechanism allow a fixed orthogonal basis of strategies. Each may carry an arbitrarily large advance record. At fixed strategy the writer gets the current two-bit input, sends one bit and the reader gets the requested index. For each of the eight arms the success operator is diagonal in this common basis. Every strategy succeeds on at most six arms. A mixture or coherent superposition of fixed strategies still obeys the average bound **for every common vector**. A device that can choose its strategy through another live channel is outside the comparison. The overall experiment uses quantum controls even when the message strategies under test are classical.

For a binary win projector in the forward space, let $P_i$ be its compression. Attenuate a loss by amplitude $b\in[0,1]$ and leave a win unchanged. Then $K_i=bI+(1-b)P_i$ and

$$
K_i^2\le b^2 I+(1-b^2)P_i,\qquad
p_{\rm return}\le\frac34+\frac14 b^2 .
$$

This bound is attained by a six-win deterministic rule with initial amplitudes proportional to 1 on hits and $b$ on misses. Thus a source can make the classical return larger than the value on a flat launch. The ceiling already pays for that possibility.

[Reverse.oneBit](Reverse.lean) checks the bound at $b=3/4$ for fully arbitrary incoming vectors from the average operator inequality, compression property and symmetry assumptions. Its proof uses the real inner product on histories. [Factor.lean](Factor.lean) covers scalar estimates. The implementation assumptions and transition from classical strategies to the operator inequality are argued here.

## 3. A small comparison and a false reversal

Use two probes 7 and 8 and the four state directions of [Joint](Joint.md). In the two-dimensional plane take the real unit vectors

$$
(1,0),\quad(-\sqrt{2/3},\sqrt{1/3}),\quad
(\sqrt{2/3},\sqrt{1/3}),\quad(0,1).
$$

The writer rotates a clean qubit to the input direction. The reader rotates the chosen probe to the first axis. The correct digit chooses an axis. The trusted scorer can use both labels **after** the response is formed. Attenuate a wrong answer by $3/4$, undo both operations, check the blank and require the equal exit. On the clean reference launch the mean success is $29/36$, so

$$
p_{\rm ideal}=\left(\frac34+\frac14\frac{29}{36}\right)^2
=\frac{18769}{20736}=0.905141\ldots,\qquad
p_{\rm classical}\le\frac{57}{64}=0.890625.
$$

The exact gap is $301/20736$. [model.py](model.py) checks a real circuit on three label bits, one flying qubit and a flag and all 256 deterministic rules. A symmetric operator error smaller than $(137/144-\sqrt{57/64})/2$ on each complete accepted map still leaves a strict separation by the triangle inequality. This is about 0.00383 in amplitude. It is not a per-gate error budget.

**Failed extension.** Let a label stored in a second register equal the probe digit. The writer sends the requested input digit using that record. All ordinary answers are right. With a coherent uniform bank and the record restored, the equal exit succeeds with probability one half. If the supposed reverse instead flips the extra register conditional on the probe to put both possible records in the same state, the exit succeeds with certainty. That controlled operation can be unitary. Reversibility alone is insufficient. It must be the inverse of the specified forward work, or satisfy the relevant output-side inequality. [Check](model.txt)

## 4. The shortest design in one family

Use $n$ trials with the same two probes and a single coherent comparison. The forward rule may adapt to the whole classical past, while the present response is limited to the same message interface. Its fixed-strategy reference score has conditional hit probability at most $3/4$ under a uniform independent bank. Treat declines and missing answers as misses here. For any nondecreasing function of the hit count, its expectation is bounded by that of a $\mathrm{Bin}(n,3/4)$ count. Induct backwards on the remaining steps. A six-win rule repeated each time attains this count law.

Write $Q_k$ for those binomial probabilities and $P_k$ for $\mathrm{Bin}(n,29/36)$ under the clean ideal construction. Give $k$ hits a filter amplitude $g_k$ between zero and one. The worst classical return for nondecreasing filters is exactly $\sum Q_k g_k^2$. The ideal clean return is $(\sum P_k g_k)^2$. Both formulas concern the final return of a single computation. The bank need not be uniform on the classical launch. The reference binomial enters through the exit operator.

For a false-return ceiling $\alpha$ the best amplitudes are

$$
g_k=\min(1,cP_k/Q_k)
$$

with $c$ chosen so the squared cost equals $\alpha$. The ratio increases by $29/21$ per hit. For any competing $h_k\in[0,1]$, $2P_k(h_k-g_k)\le (Q_k/c)(h_k^2-g_k^2)$, by completing the square and using $h_k\le1$ at saturation. Sum to prove optimality. Any filter of the hit count must at least withstand the repeated six-win rule, so this argument also bounds nonmonotone competitors. The optimizing filter is itself monotone.

The optimum cannot decrease with $n$. Ignore the extra trial and replace the old gain by its conditional average given the new total. The conditional distribution of the old count given the total is the same under both binomials. The honest mean stays fixed and the squared cost cannot rise by Jensen's inequality.

| Target ideal return | First length with 1% classical ceiling | Previous optimum | At this length |
|---:|---:|---:|---:|
| 80% | 692 | 0.799245 | 0.800106 |
| 90% | 852 | 0.899905 | 0.900392 |
| 95% | 998 | 0.949803 | 0.950057 |
| 99% | 1,312 | 0.989969 | 0.990027 |

[blocks.py](blocks.py) certifies the adjacent lengths using integer binomial sums and bounds the square root of the required pivot gain between adjacent multiples of $10^{-12}$. [Transcript](blocks.txt). These minima apply to hit-count amplitude filters with this clean implementation. They are not universal resource lower bounds. At 998 rounds the straightforward design already has 2,994 binary question labels, in addition to work and comparison records. No physical operation at this scale is claimed.

For the full sixteen probabilities, the output pattern carries information that the hit count loses. [Rate](Rate.md) gives a separate exponent and finite experiment. Earlier work on coherent verification includes [Marriott and Watrous](https://arxiv.org/abs/cs/0506068) and [rank-one quantum games](https://arxiv.org/abs/1112.3563). This note addresses a particular reversible interface and gives no priority claim.
