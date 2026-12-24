# Can a completely random spare register reveal the interaction?

[Research map](../README.md) · [Two Hamiltonians](../Dynamics/README.md) · [Lean inequality](Capacity.lean) · [Simulated circuits](check.py) · [Results](results.txt)

**Yes, in this model.** A probe and a spare bit can each finish looking completely random. Their agreement or disagreement can reveal the interaction sign with certainty. The spare register enters maximally mixed, undergoes a reversible exchange, and ends just as mixed. The probe starts ordered. The missing information is carried by a correlation.

There is a precise limit. With the same pulses and an initially uniform spare register of three levels, the optimal probability of correctly distinguishing equally likely signs falls from one to **five sixths**. At four levels it returns to one. Enlarging a uniformly occupied register changes its initial state and the available partitions. If the extra level may be left empty, this penalty disappears.

## Experiment and assumptions

Use $S$ for a probe, $B$ for an inaccessible qubit initialized to $I/2$, and $M$ for an observer's register of dimension $m$ in a known independent state $\eta$. The probe starts in $(I+rX)/2$, $0\le r\le1$. All three are physical registers. There is no initially correlated reference or retained classical outcome beyond them. Use the tuned pair and forward echoes from [Dynamics, section 5](../Dynamics/README.md). The common coupling scale, time, local axes, tensor split and applied pulses are inputs.

For sign $\sigma=\pm1$ use $H_\sigma=g(XX+YY)/2+\sigma g ZZ/4$ on $SB$, with one tick $\pi/(2g)$. At total duration $T$ wait $(T+1)/2$ ticks, apply $Z$ on the probe, wait $(T-1)/2$ and apply $Z$ again. This swaps the single-excitation states with phase $q=-i\exp(i\sigma\pi T/4)$ up to a global phase.

1. At $T=8$ the first echo has $q=-i$ for both signs. The joint state on $SB$ becomes $(I-r Z\otimes Y)/4$. Equivalently the probe has a uniform classical label $\ell=\pm1$ in the $Z$ basis with hidden state $(I-r\ell Y)/2$.
2. Apply one common unital trace-preserving quantum channel $\Lambda$ on $SM$. Keep $M$. No other record of this operation reaches the readout. Unital means that a uniform joint input would stay uniform. Any joint unitary qualifies.
3. At $T=2$ the second echo has $q=\sigma$. This is an ordinary exchange for one sign, and exchange followed by $Z\otimes Z$ for the other. Read $SM$ and ignore $B$.

Let $`\mu_\ell=\mathrm{tr}_S\Lambda(|\ell\rangle\langle\ell|\otimes\eta)`$ for the two $Z$ eigenstates. Direct substitution gives the final state
$$
\rho_\sigma=\tfrac14[I\otimes(\mu_++\mu_-)-\sigma rY\otimes(\mu_+-\mu_-)].
$$
Thus the trace distance $`D=\|\rho_+-\rho_-\|_1/2=r\|\mu_+-\mu_-\|_1/2`$. The positive and negative eigenspaces of the memory difference, together with a local $Y$ readout on the probe, achieve this distinguishability. For equal priors the success rate is $(1+D)/2$, by maximizing the probability difference of a binary decision effect in an eigenbasis.

## Exact capacity for one intervention

Let $\lambda_{\min}$ be the least eigenvalue of $\eta$, counting zeros. With arbitrary joint unitaries on $SM$ available,

```math
D_{\max}=r
\begin{cases}
1 & m\ \text{even},\\
1-\lambda_{\min} & m\ \text{odd}.
\end{cases}
```

**Upper bound.** Let $\Pi$ be the positive spectral projector of $\mu_+-\mu_-$, of rank $k$. Pull back $I_S\otimes\Pi$ through $`\Lambda^*`$ to an effect $F$. It obeys $0\le F\le I$ and $`\mathrm{tr}\,F=2k`$ by trace preservation and unitality of the channel, respectively. Write its diagonal in the product basis of the probe label and memory eigenbasis as $a_i,b_i$. These numbers lie in $[0,1]$, with $\sum(a_i+b_i)=2k$. Thus

```math
\frac12\|\mu_+-\mu_-\|_1=\sum_i\lambda_i(a_i-b_i)\le 1 .
```

The deficit from one is at least $\lambda_{\min}\sum_i(1-a_i+b_i)$. That sum is at least $|m-2k|$, by bounding either $\sum b_i$ below by zero or $\sum a_i$ above by $m$. For odd $m$ it is therefore at least one. The [Lean file](Capacity.lean) proves this finite inequality and its one-overlap equality case. The density-operator reduction and attainability are written arguments.

**Attainment.** Order the memory eigenvectors from largest to smallest eigenvalue. For $m=2k$, each input label has $m$ eigenvectors. Send them by a permutation into distinct $k$-level output memory blocks, using both output probe levels per memory level. For $m=2k+1$, do this for the first $2k$ vectors of each label. Send the last vector of each label into the same leftover memory level, using opposite output probe levels. This is a permutation of all $2m$ basis elements. The two output memory distributions overlap only at mass $\lambda_{\min}$. It attains the bound even for zero eigenvalues and also covers $m=1$.

For a uniform memory this becomes $`D_{\max}=r\,2\lfloor m/2\rfloor/m`$. The same factor appears for a **different** resource in [Dynamics](../Dynamics/README.md), where it counts the inaccessible register in a deterministic reset experiment. Here it counts the observer's accessible register in a specified echo protocol. Neither formula can be applied to arbitrary multiple interventions.

## A two-level memory requires no initial polarization

Take $m=2$, $\eta=I/2$ and an ordinary exchange of probe and memory at the midpoint. Then

```math
\rho_\sigma=\tfrac14(I-\sigma rY\otimes Z),\qquad
\mathbb E[(-Y)_S Z_M]=\sigma r .
```

Each marginal is exactly uniform. With $r=1$, comparing the signs distinguishes the two Hamiltonians with zero ideal error. Ignoring either register restores equal probabilities. Tracing out the spare register right after the exchange gives a completely depolarizing probe channel, which by itself supplies no signal. The difference is whether its other output remains available.

The final joint entropy is $\ln2+h((1+r)/2)$ with binary entropy $h$ in nats. Mutual information is $\ln2-h((1+r)/2)$, exactly the initial probe entropy deficit. The final pair is a mixture of product eigenstates, so entanglement of the final registers is unnecessary. If the probe also starts uniformly mixed, $r=0$ and no sign is accessible. The observation used an initially prepared probe, timing, a coupling, controlled operations, and a final comparison. This is no claim of free work or costless permanent storage.

For odd $m\ge3$ and a pure probe, perfect sign discrimination requires a zero eigenvalue of $\eta$. Its entropy is then at most $\ln(m-1)$, attained by uniform occupation of the other levels. Hence the least initial memory entropy deficit for perfect success is $\ln(m/(m-1))$ in this protocol. At two levels that deficit is zero by the even case. The apparent odd penalty concerns a fixed mixed-state preparation rule, with no restriction on ignoring unused levels if the preparation is allowed to change.

## Check and physical scope

The [simulation](check.py) exponentiates both Hamiltonians and propagates all three registers before tracing out the hidden one. It checks the predicted bound for uniform, nonuniform and pure memories through dimension ten, random mixtures of unitaries, optimizing permutations, and a literal exchange. These are synthetic checks of a finite model. They do not measure a quantum processor or identify the mechanism in the [rare measurement data](../Rare/README.md).

For context, [Chiribella, D’Ariano and Perinotti](https://arxiv.org/abs/0803.3237) discuss discrimination using a memory, and [Milz, Pollock and Modi](https://doi.org/10.1103/PhysRevA.98.012108) discuss restricted operations. We do not assume priority for the underlying tools or for this example.
