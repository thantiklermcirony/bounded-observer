# The price of keeping the record

**Bounded Observer R585 · Critical lifetime with finite storage, written proof**  
[Reserve law](../Draft-R584/Pressure.md) · [Forecast from persistence](../Draft-R584/Persistence.md) · [Arbitrary fresh quantum calls](Supply.md) · [Bounded-order construction](Tape.md) · [Checks](history.py) · [Transcript](history.txt)

At break-even, a reserve of size $M$ can finance order $M^2$ attempts. But where can their records go? With only order $M$ physical memory bits, a machine retaining a perfectly recoverable transcript can last only order $M$ attempts in expectation. Here we calculate the transition between these scales. We also give a closed reversible realization of the **ordinary service protocol** with finite credit, charge, clock and record storage.

## 1. Two kinds of record

Take the hard-cutoff model of [Pressure](../Draft-R584/Pressure.md) at the critical rebate $b=e$. At each paid attempt the policy chooses an affordable design with bill $c_i$ and conditional success probability $p_i$ before seeing its binary outcome $X_i$. It can use previous outcomes and independent private coins. The storage of credits starts at its cap $M$, and updates to $\min(M,R-c_i+bX_i)$. Let $N$ count paid attempts and $Z=\sum_{i\le N}X_i$. Voluntary stopping is allowed. The unique efficient probability is denoted by $`p=p_*\in(0,1)`$, so the fixed efficient bill is $bp$. Set

$$
 h=-p\log p-(1-p)\log(1-p),\qquad
 \sigma^2=b^2p(1-p).
$$

Here $h$ is the outcome entropy in nats. The preparation overhead is already in $c_i$. At a final reading the pair $(N,X_1,\ldots,X_N)$ must be recovered with error tending to zero. Count every register carrying usable evidence, including the stopping time if encoded by a clock. Classical records and arbitrary joint quantum encodings are allowed. Private coins independent of the innovations may be supplied to the decoder even for free in the upper bound. There is no other external side information. Each result below is a sharp asymptotic supremum of $\mathbb E N/M^2$ under its stated requirement.

* **Any memory with log dimension $\alpha M^2+o(M^2)$.** The answer is $F(\alpha/h)$. With an additional irrecoverable charge transfer into a tally of one quantum per success and at most $Q=qM^2+o(M^2)$ quanta, it is $F(\min(\alpha/h,q/p))$.
* **A binary tape of $L=\ell M^2+o(M^2)$ cells holding exactly $Z$ excitations at readout**, with initial write stock $Q=qM^2+o(M^2)$ and all other record-bearing registers of log dimension $o(M^2)$. The answer is $F(\min(\ell,q/p))$. Any encoding in that sector is allowed. Blank tape cells are initially empty. In this convention compression cannot improve the leading time limit of the raw tape.

Here $q$ is the stock coefficient, unrelated to a switch's equilibrium bias. A missing stock limit means the corresponding argument is infinity. In both answers

$$
 F(t)=\mathbb E\min(t,\tau),\qquad
 \mathbb E e^{-s\tau}=\frac1{\cosh(\sqrt{2s}/\sigma)},\qquad
 F(\infty)=1/\sigma^2 .
$$

A useful numerical formula with $\lambda_j=\sigma^2\pi^2(2j+1)^2/8$ is

$$
 F(t)=\frac1{\sigma^2}
 -\sum_{j=0}^\infty\frac{4(-1)^j}{\pi(2j+1)\lambda_j}e^{-\lambda_j t}.
$$

For the rescaled [R584 example](../Draft-R584/Pressure.md) with $p=3/4$, bill three and rebate four, $\sigma^2=3$. A tape of $M^2/3$ cells with sufficient write stock gives about $0.23315151 M^2$ expected rounds to leading order, compared with $M^2/3$ without the limit. Some runs end before capacity is used. Others would have continued long after the tape filled. Applying a hard cap to the **mean** would miss both effects.

A different requirement, keeping only a current estimate or a recent window, can evade these memory bounds. The [supply theorem](Supply.md) asks a different question again. It reproduces all fresh quantum experiments including inputs chosen by another user. Here the only required test in service is to load one occupied switch and read its population.

## 2. A finite estimate that applies before taking any limit

Let $\Delta_i=c_i-bp_i\ge0$. Finite expected lifetime follows from the uniformly positive probability of long failure streaks. Summing the reserve balance with nonnegative spill gives $\mathbb E\sum_{i\le N}\Delta_i\le M$. The smooth support function $\Gamma$ in Pressure has $\Gamma(b)=h_{\rm overhead}$ and $\Gamma'(b)=p$. On a fixed neighborhood of $b$ one has
$\Gamma(b+v)-\Gamma(b)-vp\le C_0 v^2$. Testing the actual action at the comparison price $b+v$ gives $v(p_i-p)\le C_0v^2+\Delta_i$. Take $v=\eta(p_i-p)$ with $\eta$ small and fixed. Then for a constant $C$ depending only on the fixed price and model parameters,

$$
 \mathbb E\sum_{i\le N}(p_i-p)^2\le C M .
$$

Let $H(x)$ be binary entropy in nats, and $D$ the total dimension accessible for the record. The secant slopes of $H$ from the fixed interior point $p$ are bounded, including at the endpoints by continuity. With **perfect** decoding, every positive-probability transcript at fixed private seed must occupy a distinguishable subspace. The entropy of a distribution on those subspaces is at most $\log D$. Given the seed, the probability of any stopped string is the product of its conditional bit probabilities, as stopping is then determined by the observed prefix. Averaging its negative log and using Cauchy–Schwarz gives

```math
 \boxed{\log D\ge\mathbb E\sum_{i\le N}H(p_i)
       \ge h\,\mathbb E N-C_1\sqrt{M\,\mathbb E N}.}
```

In particular $\mathbb E N=O(\log D+M)$. Similarly $\mathbb E Z\ge p\mathbb E N-\sqrt{CM\mathbb E N}$. A stock $Q$ from which one excitation is transferred irrecoverably per success gives $\mathbb E N=O(Q+M)$ even without an archive. The memory estimate is an information capacity bound. It is not a heat-of-erasure assertion.

## 3. The reserve cannot be kept alive longer by reshaping rare branches

We need more than a mean bound because the record may fill in mid-run. We derive a uniform comparison with a reflected centered walk.

Write $D_j=M-R_j$ in this section for the credit deficit. Given all private coins, realize each $X_i$ using an independent uniform random variable $U_i$ by $X_i=\mathbf1_{U_i\le p_i}$. This is a probabilistic coupling of the required classical law. Set $Y_i=\mathbf1_{U_i\le p}$ even after stopping. On each paid prefix the cumulative deficit before reflection is

$$
 S_j+\sum_{i\le j}\Delta_i+Q_j,\qquad
 S_j=\sum_{i\le j}b(p-Y_i),\qquad
 Q_j=\sum_{i\le j}b(p_i-p-X_i+Y_i).
$$

Here $Q_j$ is a martingale correction unrelated to the write stock $Q$. Stop the correction at $N$. For any fixed $T>0$ write $J=\lceil TM^2\rceil$. The mean square of the maximum absolute correction through $J$ is at most
$4 b^2\mathbb E\sum_{i\le N\wedge J}|p_i-p|\le4 b^2\sqrt{JCM}=o(M^2)$.
This uses the martingale maximal inequality and the fact that the conditional probability of different coupled bits is $|p_i-p|$.

For any cumulative sequence $S$ starting at zero, one-sided reflection is $`\mathcal R(S)_j=\max_{0\le k\le j}(S_j-S_k)`$. This implements the cap exactly. Adding a nondecreasing sequence can only increase the reflected value. A perturbation of supremum norm $a$ changes it by at most $2a$. Thus on every paid prefix through $J$,

```math
 \mathcal R(S)_j\le D_j+2\max_{i\le J}|Q_i|\le M+o_{\Pr}(M).
```

In particular for any $\epsilon>0$, with probability tending uniformly to one, $N\wedge J$ is at most the first crossing time of $(1+\epsilon)M$ by the reflected centered walk. The efficient policy without a record limit stops exactly on first crossing of $M-bp$, with crossing understood as strictly above. This couples every policy to the same comparison law.

The normalized lifetimes are uniformly integrable. To see this directly, the potential $x^2+L'x$ of [Pressure, section 5](../Draft-R584/Pressure.md) with $L'\ge b$ has conditional mean increment at least $L'\Delta_i+b^2 p_i(1-p_i)$ before stopping. The pointwise inequality $(p_i-p)^2\le C\Delta_i$ gives a positive uniform lower bound for fixed $L'>0$. The potential is bounded on $[0,M]$ by $M^2+L'M$. Hence from any history the conditional mean remaining lifetime is $O(M^2)$. Markov's inequality iterated on blocks of twice that bound gives a geometric tail in $N/M^2$.

## 4. The comparison law by direct finite-walk analysis

Let $`W_j=\mathcal R(S)_j`$ and $T_c$ be its first crossing of $cM+O(1)$, $c>0$. One increment $J'=b(p-Y)$ has mean zero, variance $\sigma^2$ and magnitude at most $b$. The same potential bound as above gives a finite mean crossing time of order at most $M^2$ and uniform integrability after scaling. On stopped steps let $`L_j=(-W_{j-1}-J'_j)_+`$ be the reflection correction. The stopped mean-zero walk identity gives $\mathbb E\sum_{j\le T_c} L_j=\mathbb E W_{T_c}\le cM+O(1)$.

For $s>0$ set $`v(x)=\cosh(\sqrt{2s}\,x/\sigma)`$. Taylor expansion at $W_j/M$ gives the one-step expectation of $e^{-s/M^2}v((W_j+J')/M)$ equal to $v(W_j/M)+O(M^{-3})$, uniformly up to crossing, before reflecting that step. Reflection changes it by at most $C_s L_{j+1}/M^2$, since $v'(0)=0$ and $L_{j+1}\le b$. Summing the discounted increments gives

$$
 \mathbb E[e^{-sT_c/M^2}v(W_{T_c}/M)]=1+O(M^{-1}).
$$

The overshoot is bounded by $b$, so $\mathbb E e^{-sT_c/M^2}\to1/\cosh(c\sqrt{2s}/\sigma)$. Tightness follows from the mean bound, and the transform determines the limit since the moments of $e^{-T_c/M^2}$ determine its distribution on $[0,1]$ by polynomial approximation. The limit is $c^2\tau$. Its mean follows by taking the right derivative of the transform at zero. Thus expectations of capped times converge as well.

For the numerical series, the Laplace transform of the survival probability of $\tau$ equals $(1-\mathrm{sech}(\sqrt{2s}/\sigma))/s$. This is $w(0)$ for the boundary problem
$sw-\sigma^2 w''/2=1,\ w'(0)=0,\ w(1)=0$.
Expand in $\cos((2j+1)\pi x/2)$ on $[0,1]$. Twice integrating by parts gives coefficients $4(-1)^j/[\pi(2j+1)(s+\lambda_j)]$. The expansion converges absolutely and equals $w$ by the ordinary Fourier series of its even extension at zero and odd extension at one. Therefore $\Pr(\tau>t)$ has the corresponding exponential series with coefficients $4(-1)^j/[\pi(2j+1)]$ for $t>0$. This follows also by uniqueness of the Laplace transform, with absolute integrability of the exponentially weighted terms after integrating in $t$. Integrate from $t$ to infinity and subtract from the mean to get section 1.

## 5. A reliable transcript imposes an additional stopping time

For a paid prefix define $I_j$ as the sum of the realized negative log conditional bit probabilities. Terms of probability zero never occur. Stop $I_j$ and the success count $Z_j$ at $N$. Uniformly for $j\le N\wedge J$ one has

$$
 I_j=jh+o_{\Pr}(M^2),\qquad Z_j=jp+o_{\Pr}(M^2).
$$

Indeed the conditional mean errors have expected cumulative absolute value $O(\sqrt{JM})$ by section 2. The centered martingale parts have mean square maximum $O(J)$ by the uniform bound on $u\log^2u+(1-u)\log^2(1-u)$ on $[0,1]$. These estimates hold with the same constants for every policy.

At fixed private seed a terminal string $v$ of length $j$ has probability $\exp(-I_j(v))$. For any collection of strings with probability at most $e^{-w}$ each and final states in a common dimension $D'$, the total probability of a correct readout from that collection is at most $D'e^{-w}$. In fact $\mathrm{tr}(E_v\rho_v)\le\mathrm{tr}(E_v)$ and the measurement effects sum to at most the identity in that subspace. This argument includes quantum codes with nonorthogonal states. The side information restriction is important. A decoder receiving another copy of the source could bypass this price.

Consider lengths $`tM^2<N\le TM^2`$ for fixed $t>\alpha/h$. Except on an event of vanishing probability, every realized string there has $I_N\ge (th-o(1))M^2$. The dimension estimate bounds the probability of correct decoding there by an exponentially small quantity. Average over private seeds, use the required vanishing total error and let $T$ grow. This proves that exceeding the nominal time limit by any fixed fraction of $M^2$ has vanishing probability. The same argument for $Z_N$ gives the charge limit $q/p$.

For the charged tape, fix both terminal length and number of successes. Now $D'\le\binom LZ e^{o(M^2)}$. At length $j/M^2\to v>\ell>0$, with $Z/M^2\to pv$, its log dimension divided by $M^2$ is at most $\ell H(pv/\ell)$, or the event is impossible if $pv>\ell$. Whenever $pv\le\ell$,

```math
 \ell H(pv/\ell)<vH(p)
```

because $H(x)/x$ decreases strictly on $(0,1]$. The gap is uniform for lengths in any compact interval strictly above $\ell$ where the event is possible, by continuity and compactness. There are only polynomially many length and charge classes up to $TM^2$. Summing the exponentially small correct probabilities and the negligible atypical probabilities proves the tape time limit. For $\ell=0$ the total log dimension suffices.

Combining these bounds with the comparison walk, uniform integrability and finally $\epsilon\downarrow0$ in section 3 gives the asserted upper bounds. For example with time cap $t_0$ first compare $N/M^2$ with $\min(T_{1+\epsilon}/M^2,t_0+\epsilon)$ outside events of vanishing probability, then use section 4. An infinite cap uses the uncapped crossing comparison.

## 6. Attainment with a finite reversible stock

Use the efficient fixed choice whenever continuing. Reserve stopping alone gives $T_1$ with threshold $M-bp$. With a tape, stop also at length $L$, or when $Q$ excitations have been written. The tape holds the raw prefix padded by zeros and a separate length counter. With general memory, stop when $I_j$ first reaches $\alpha M^2-o(M^2)$, reserving sufficient logarithmic slack for ancillary registers, or on the applicable charge limit. For clarity one can use the actual available log dimension less a margin $M^{3/2}$ at positive fixed rate.

Each of the two possible information increments for the fixed efficient design is positive and bounded. The tree therefore has bounded depth $O(M^2)$ at a finite positive information rate. Every terminal leaf has probability at least $\exp[-\alpha M^2+o(M^2)]$ with at most one bounded increment of overshoot. Their probabilities sum to one, so a label per leaf fits. The binary tree has at most twice as many nodes as leaves. The charge tally can be kept separately with $O(\log M)$ additional log dimension if charge is recorded outside the general memory. For a raw tape simply allot a bit per trial. Zero limiting rates give zero normalized lifetime. An unrestricted limit can be approached by increasing the deterministic horizon in units of $M^2$ slowly.

On an infinitely extended efficient bit stream the information and success crossing times, normalized by $M^2$, converge in probability to the stated time caps by the law of large numbers. Their minimum with the reserve crossing therefore has the limiting capped distribution even though the times are dependent. Uniform integrability gives convergence of means. The information stop and the tape are both perfectly decodable.

### A closed implementation of the bit service

Here is an explicit resource interpretation of this attainment. It also explains why charging once for every *fresh arbitrary quantum call* would be too strong a lower bound for an instrument that only uses one input and one readout.

1. **Credits.** Pair the initially full reserve $R=M$ with a supplier meter $W=b$ and conserve $R+W=M+b$. Transfer the bill $bp$ up front. On success transfer the rebate with any upper-cap spill returned to the supplier. The supplier always has enough after payment since $W\ge b$ between rounds. The separate meter is allowed to grow to $M+b$. At any finite horizon $J$ only polynomially many reserve levels are needed even if $bp/b$ is irrational. After reflection each deficit is a sum of a suffix of the two increments, hence of the form $jbp-kb$ for $0\le k\le j\le J$. Payment levels add one copy of that set. Exact level spacings and access to them are assumptions.
2. **A prepared pair.** Use the efficient finite ladder with hidden probabilities $\pi_j$ and a partner of the same size. Prepare $\sum_j\sqrt{\pi_j}|j,D_{\rm lad}-1-j\rangle$ by a rotation from $|0,D_{\rm lad}-1\rangle$ within the fixed charge $D_{\rm lad}-1$. The ladder dimension $D_{\rm lad}$ is independent of $M$. An occupied switch borrows one excitation from the source. Apply the actual ladder wait unitary to switch and ladder alone. It preserves their sum of occupations. The two possible port outcomes correspond to orthogonal normalized vectors of switch, ladder and partner, both in total charge $D_{\rm lad}$. Their amplitudes have squared magnitudes $p,1-p$.
3. **A recoverable outcome.** A fixed isometry on these two vectors writes the corresponding bit into the next record address and restores the switch, ladder and partner to their starting empty-switch configuration. Their spare excitation returns to the source on a failure, and moves to the tape or separate tally on a charged success. Stop before another attempt if none remain. With a degenerate address and no deposited charge it returns to the source in both cases, so one borrowed excitation can be cycled. Distinct parent prefixes have distinct child addresses. Thus the maps preserve inner products and each conserved quantity. They can be extended to unitaries sector by sector. The purification partner and both conditional vectors are accessible and known. Without that access this particular restoration need not work.
4. **One internal time label.** Store each step and prefix coherently. Pad halted branches with distinct idle time labels through a common final reading. The number of time, meter, phase and tally labels is polynomial in the horizon. All specified step maps have mutually orthogonal images across steps by including the next time label. Extend their direct sum to a single repeated unitary in each sector. A Hermitian log gives stroboscopic evolution as in [Supply](Supply.md). The total logarithmic overhead beyond the main record is $O(\log J)$. No external observer must erase a branch during the run.

The classical probabilities arise from orthogonal record branches. Reading the final transcript gives the same statistics as measuring the bit on each round because the branches never recombine before that reading. There is no assertion of a thermodynamic entropy increase of the joint pure state. The useful records occupy distinguishable subspaces and consume capacity. Reversing the full evolution could restore the initial blank stock while losing the record.

The sum of the credit meter energies can be counted in the R584 energy units. The deposited-charge account uses a specified positive energy per excitation, and the record labels in the general-memory construction may be degenerate. These are genuine conservation rules for the constructed discrete service. The quoted overhead, market rebate, initially ordered memory, accessible purification, protected level spacings, arbitrary within-sector control and clock readout remain premises. This does not derive the prices from a microscopic work cycle or realize all between-tick interventions on the ladder. It gives an autonomous finite sequence at the observation ticks and an exact accounting of its record capacity under these rules. For the rescaled tape example, [Tape](Tape.md) gives a construction with bounded term order and an observation interval. Bounded graph degree or keeping only selected summaries would change the question.
