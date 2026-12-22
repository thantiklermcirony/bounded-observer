[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Ledger.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What does a second reading cost?

[The moving reader](Transport.md) · [The order in a history](../Selection-Clock/Matching.md) · [Energy conversion](../Selection-Clock/Work.md) · [Calculation](../../collection/Internal-Paths/ledger.py) · [Results](../../collection/Internal-Paths/ledger.txt)

The walker can bring its clock back to the starting point even after someone has read the pointer. What needs restoring is the internal state. For the example with four failure routes, restoring it after a classical reading costs **0.701890 nats** per use in the reversible large-block limit. The pointer alone has entropy **0.935723 nats**. The difference is order still available inside the reader.

There is a separate obstacle to starting the first run. However long a classical history we supply, its ordering alone cannot prepare the sharply timed launch under energy conservation without a time reference.

## 1. The launch and the return

Use the notation of [Transport, section 3](Transport.md). The path has $N+1$ positions. Write $q=n^2$ for the mixed data dimension and $a=6(d+1)$ for the number of rail, route and pointer labels in that implementation. In the coordinates defined by $D^\dagger$, the Hamiltonian acts on the clock alone. The initial internal state occupies $q$ of the $aq$ available dimensions with equal weights. Thus internal preparation from equilibrium requires $\ln a$ nats of order. Each pure register of size $k$ supplies $\ln k$. The two maximally mixed data copies cost zero on this scale.

At inverse temperature $\beta=1/(k_BT)$, the entire launch has excess free energy in units of $k_BT$ equal to

$$
D(\rho_{\rm start}\Vert\gamma_H)
=\ln a+\beta\omega N+\ln\sum_{j=0}^{N}e^{-2\beta\omega j}.
$$

Indeed the mean energy is $\omega N$, the entropy is $\ln q$ and each level $2\omega j$ has degeneracy $aq$. This is the value of the prepared state relative to equilibrium. It does not guarantee a means of making it.

**An obstruction.** If the joint initial state commutes with the total input Hamiltonian (for instance, a product of stationary resources), an energy-conserving unitary followed by discarding subsystems leaves a stationary reader. This includes classical order within equal-energy sectors, Gibbs baths and batteries in definite energy levels. In the transformed coordinates a stationary reader is block diagonal in the clock energy index $j$. Its chance of occupying position zero is at most

$$
\max_j 2^{-N}\binom Nj.
$$

The overlap weights follow by expanding the all-zero launch in the symmetric flip eigenbasis of Transport. The bound is attained in a central energy level. For $N=8$ it is only **0.2734375**. The statement assumes additive Hamiltonians at input and output and no coherent timing resource. It concerns the localized launch. Stationary marginals alone can hide timing coherence in correlations. [An equilibrium reader](Equilibrium.md) has its own preparation conditions.

**A return.** At $`t_*=\pi/(2\omega)`$ every launch column reaches position $N$. Measure the pointer there, preserving coherence among failure routes with the same reported value. At $`2t_*`$ the clock is exactly at zero on every branch. In the transformed coordinates the measurement changed only the internal state at the occupied endpoint. The free clock takes that endpoint back to zero, regardless of the new internal state. This also explains why an untouched reader returns fully ready. The argument needs a read at transfer. An untimed local measurement generally disturbs the clock.

## 2. What becomes irreversible

Fix the device and suppose the only irreversible step is losing coherence between different pointer values. No one can access the environment that carried away that coherence. Let $J$ embed the ready data into the internal space, $P_y$ project onto pointer $y$ and

$$
C_y=P_yV_NJ,\qquad E_y=C_y^\dagger C_y,\qquad
p_y=\mathrm{tr}(E_y)/q .
$$

Here $E_\pm=K_\pm^\dagger K_\pm$ and $E_0=I-E_+-E_-$. The returned internal state is unitarily equivalent to the orthogonal blocks $C_y C_y^\dagger/q$. Each block has the nonzero spectrum of $E_y/q$. The entropy increase is exactly

$$
\boxed{\Delta=-q^{-1}\sum_y\mathrm{tr}(E_y\ln E_y)},\qquad
0\le\Delta\le H(Y).
$$

Use $0\ln0=0$. The lower bound follows from $0\le E_y\le I$. It is attained precisely for projective effects. For the upper bound the entropy of the returned state is $H(Y)+\sum_y p_y S_y$, where $S_y$ is the normalized branch entropy and $S_y\le\ln q$ by rank. Equality at the upper bound requires $E_y=p_y I$ for each outcome. Distinguishing individual failure routes and then forgetting which one was seen can increase the loss. A diagonal reduced pointer alone does not cause this loss if the entire coherent state remains available.

### Sharp reset prices

Allow arbitrary unitaries on the degenerate internal degrees of freedom, fresh fully mixed registers and disposal. A supply of pure levels measures the cost. In physical coordinates an allowed internal unitary $U$ can be implemented abstractly by $D(I\otimes U)D^\dagger$, which commutes with $H$. Such controls can depend on the entire apparatus and be highly nonlocal. Access to them, the endpoint read and its timing are additional assumptions.

* **Erase all records.** For $b$ independent dephased runs, let $`r=\sum_y\mathrm{rank}\,E_y`$. A pure auxiliary register of size $\lceil(r/q)^b\rceil$ is necessary and sufficient for exact reset under these operations. The input support has dimension $r^b$ and the output must fit in the ready space of dimension $q^b$ times the auxiliary size. Fresh mixed dimensions cancel. Conversely, rotate the support into those slots and replace the data by fresh mixed copies. With vanishing error the price per run drops to $\Delta$. Indeed eigenvalue strings of probability tending to one occupy $\exp[b(\ln q+\Delta+o(1))]$ slots by the law of large numbers for their negative log probabilities. Fewer slots at any strictly lower exponential rate miss almost all the mass.
* **Keep a classical copy.** Supply a separate blank $k$-symbol tape covering all outcomes. Copy the pointer and dephase. Conditional on each record, the reader fits exactly into the ready subspace by rank. A controlled rotation and mixed data replacement suffice. With many independent runs one can first recover $H(Y)-\Delta$ nats per run from the conditional data, since $\ln q-\sum_y p_y S_y=H(Y)-\Delta$. Apply the same typical-slot argument within each typical output sequence while leaving that sequence intact. This is also the entropy upper bound. Charging the blank from a fully mixed tape, the net cost is $\ln k-H(Y)+\Delta$. Of that, $\ln k-H(Y)$ remains in the output tape.
* **Reuse that copy.** Resetting the tape after the reader has been restored costs $H(Y)$ per run in the same limit. The blank is then returned, so the net expense of a whole cycle is $\Delta$. An accessible duplicate can instead clear a copy reversibly. Count the last remaining copy once. These rates assume no other side information or hidden correlations with a source.

The underlying principles are [purity concentration](https://arxiv.org/abs/quant-ph/0212019) and [erasure with side information](https://arxiv.org/abs/1009.1630). Here the spectrum giving the price comes from the actual comparison. All prices below use natural logarithms.

| Comparison against the stated partner | $H(Y)$ | $\Delta$ | Exact reset rate $\ln(r/q)$ |
|---|---:|---:|---:|
| Quarter turn against identity | 0.562335 | 0.346574 | 0.405465 |
| Half turn against identity | 0.693147 | 0 | 0 |
| Four failure routes in Transport | 0.935723 | 0.701890 | 1.098612 |

In the half-turn case a fair sign was already present in the mixed data. In the quarter-turn case half the data subspace produced a new fair choice. A reset rule charging only the uncertainty of the reported sign ranks these two examples backwards.

## 3. Spending an earlier history on an actual comparison

Consider the [two possible clocks](../One-Proof/Counterexample.md) with $T=\mathrm{diag}(1,z)$, $z=i$ or $-1$, and swap $X$. Route $(TX)^2=zI$ and $(T^\dagger X)^2=\bar z I$ along the two arms. The pointer gives $\mathrm{Re}(z^2)=-1$ or $+1$ with certainty. Copy that sign at transfer by flipping an external bit for one of the signs. In either case the internal state is undisturbed and the return is exact. This assumes coherent access to both words with matched phases.

Now the sign is useful because it records an **unknown choice**. For independent fair choices, keeping $b$ reliable signs on an initially blank binary tape uses $b\ln 2$ nats of blank capacity. Its marginal is fair and the same amount of information resides in correlations with the choices. If those choices are inaccessible after the run, local erasure costs $b\ln 2$. If one fixed fair choice persists throughout the batch, reversible exclusive-or operations clear all but the first bit. One bit then suffices. With access to a repeatable perfect comparison even the last bit can be cleared. These are different resource assumptions.

**Finite supply.** Protect the letter counts and both endpoints of the [earlier binary history](../Selection-Clock/Matching.md). Initially the output bank has $M$ equally likely states. In each protected sector let the $K$ order probabilities be $u_1\ge\cdots\ge u_K$. Write $K=Ml+s$ with $`0\le s<M`$. The greatest probability of making the whole bank blank is

$$
\sum_{i=1}^l u_i+(s/M)u_{l+1},
$$

omitting the final term when $s=0$. Exactly $K$ output slots have a blank bank. Fill them with the largest incoming weights, each $u_i/M$ repeated $M$ times. Complete the permutation on the remaining slots. The spent history can be discarded. Full support prevents an exactly pure bank for every finite history and $M>1$.

For the stationary Markov sign repeating with probability $0.9$, the best order ranks fewer switches first. With **64 interior letters**, the probability of preparing eight blank bits together is **0.9922871259**. Copy eight unknown independent signs into them as above. That is also the probability all eight reports are right, without checking or rejecting any output. The protected fixed-hidden-sign history has exactly the same adjacent-pair law, yet its conditional order is uniform. Its corresponding probability is **1/256**. Both claims apply to this bank preparation and copy protocol.

For a stationary ergodic history of $L$ interior letters the limit is $H_1-h$ nats of blanks per letter, where $H_1$ is the entropy of a letter and $h$ the entropy rate. For $`\ln M/L<H_1-h`$ with a fixed positive margin, the typical arrangement rank divided by $K$ is exponentially smaller than $1/M$ by [Matching, section 3](../Selection-Clock/Matching.md), so preparation succeeds with probability tending to one. Conversely a bank with blank error $\epsilon$ has entropy at most $H_{\rm binary}(\epsilon)+\epsilon\ln M$. The relative entropy ceiling there forces $(1-\epsilon)\ln M-H_{\rm binary}(\epsilon)\le L(H_1-h+o(1))$.

This supplies up to **0.531004 bits per letter** for the Markov example. To erase all records after block readings costs $\Delta/(H_1-h)$ letters per reading in the same vanishing-error limit when $H_1>h$. The loss example therefore needs **1.907 letters per use** in this limit. The [thermal engine](../Selection-Clock/Work.md) can instead turn the same order into stored work. Spending it twice is excluded.

Run **python -B ledger.py** with NumPy and the adjacent transport module. The [log](../../collection/Internal-Paths/ledger.txt) checks the full return after pointer projections, branch spectra, entropy and exact integer slot counts against small exhaustive cases. This is a conditional charge for records. Preparing the first clock, delivering ordered inputs, controlling the read time and physically implementing the compression are still outside the demonstrated cycle.
