# A local signal and a distant flag

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Main written result for review**

[Guide](README.md) · [One signal qubit](Spin.md) · [Distance](Distance.md) · [Calibration cost](../Draft-R422/Bands.md) · [Checks](relay.py) · [Transcript](relay.txt)

How long must an observer wait when the switch is uncertain, only one local term carries the signal, and the reader can touch just one distant bit? The answer in the following class is the sum, up to constant factors, of the distance and the number of digits of reliability.

## 1. What the instrument is allowed to use

A device has any finite number of sites with finite local dimensions. A single site may grow in dimension. Each interaction term acts on at most four sites. At every site the sum of the norms of the terms touching it is at most $J$ on the promised signals. Only one term changes, by $dB$ with $`\|B\|\le J`$. It acts on one qubit. Time evolution is unitary and time independent. The preparation and the one-qubit effect are fixed independently of $d$ and of arrival time. The output is a single inspection with no discards.

The distance $D$ is the minimum number of common interaction terms linking the signal qubit to the flag by overlaps, as in [Distance](Distance.md). All couplings and controls after launch count. An observer might supply a different graph or a precomputed nonlocal readout. Both change the problem.

Fix $0<\delta\le1/8$. Require a zero for $|d|\le\delta$ and a one for $|d-1|\le\delta$, throughout $[3T/4,T]$. Minimize $T$ subject to worst-case error $\epsilon$. For $D\ge2$ and sufficiently small $\epsilon$,

$$
 \boxed{ JT_{\min} = \Theta_\delta\big(D+\log(1/\epsilon)\big). }
$$

The use of a minimum here denotes the infimum over permitted machines. The statement is unchanged for a required distance of at least $D$. No global bandwidth assumption is required in the lower bound. The upper construction has bounded occupied bandwidth as well. Its large numerical prefactors are proof allowances.

**Lower bound.** The [weighted propagation estimate](Paths.md) gives $JT=\Omega(D+1)$. Independently, at time $T$ the probability as a function of $d$ has derivatives bounded by $(2JT)^n$ by interaction-picture expansion. Interpolation from the lower band to $d=1$ as in [R422](../Draft-R422/Bands.md) gives $\epsilon\ge(\delta/2)^{n-1}/4$ with $n=\max(2,\lceil4eJT(1+\delta)\rceil)$. This requires $JT=\Omega_\delta(\log(1/\epsilon))$ even if the drift is arbitrarily strong. The maximum of the two lower bounds controls half their sum.

## 2. The instrument

Take odd $n\ge1$ and put $k=D-2$, $n\ge8k$. Use the unflagged version of [Spin](Spin.md). Write $S$ for its signal qubit and $C$ for its $(n+1)$-dimensional clock. Its launch is positive $Z$ and clock label zero. The generator is

$$
 H_d^{\rm sense}=\frac J3\left(X_S+dZ_S+10^{-3} Z_S L_C\right).
$$

Let $P$ project onto clock labels at least $c=(n+1)/2$. With $T_s=6900n/J$, the isolated sensor gives the wrong half with probability at most $256e^{-0.065n}$ throughout $[3T_s/4,9T_s/8]$ on both promised bands. No one inspects this clock.

In parallel use a line of $n+1$ sites, each with a vacuum and two possible labels for a single traveling excitation. Start an excitation with label zero at position zero. A separate flag starts at zero. Set $T=2T_s$. Between positions $j-1,j$ take hopping strengths

$$
 a_j=\frac{\pi}{2T}\sqrt{j(n+1-j)} .
$$

Each link moves a neighboring excitation into a vacuum, with the stated amplitude, together with the adjoint reverse move. The link operator is zero in the two-vacuum and two-excitation blocks. All hops preserve the label except for the following two gates, which are involutions.

* At link $c$, flip the carried label conditioned on $P$.
* At link $c+k$, flip the flag conditioned on a carried one.

For $k=0$ use a single gate at $c$ that flips the flag conditioned directly on $P$. There is no need to use the label in this case. Each gate and hop is one joint Hamiltonian term. Reading the flag at the destination is the only requested operation.

The shortest chain of common interactions starts with $Z_S L_C$, continues with the controlled hop at $c$ and uses $k$ additional hops to the flag. Thus the distance is exactly $D$. There is no externally timed relay. The incident strength at the sensor is at most $(1+9/8+10^{-3})J/3$ and the clock site also fits since $a_j\le \pi(n+1)/(4T)$. Each line site meets at most two such links, and the flag meets just one. On the one-excitation sector the hopping part has norm at most $2\max_j a_j$ by the block row bound. The total occupied norm is below $J$.

## 3. A relay which runs without disturbing its source too much

For either band let $b$ be the correct bit, and compare with an ideal generator in which the condition $P$ at the sampling link is replaced by the scalar $b$. The comparison is only used in the proof. This ideal evolution factors into sensor and transport. The latter is the transfer chain with a known gate on each link. Successive cumulative label permutations at the positions conjugate it to the bare chain. Its position $K$ is binomial with parameter $p_t=\sin^2(\pi t/(2T))$. In particular the flag is correct after the destination link and is initially zero.

The actual and ideal Hamiltonians differ only at the sampling link. Applied to the ideal state the difference has norm at most

$$
 2a_c\sqrt{\Pr_{\rm sense}(\text{wrong half})}
     \sqrt{\Pr_{\rm line}(K=c-1\ \text{or}\ c)}.
$$

The factor two bounds the difference between the two unitary gates on the wrong subspace. The two incoming positions have orthogonal destinations. No independence of the actual state is assumed.

For $|t-T_s|\le T_s/8$ the sensor factor is at most $16e^{-0.0325n}$. Outside that interval and up to time $T$, use only the line factor. Writing $n=2r+1$, the combined probability of the two central sites is

$$
 \binom nr [p_t(1-p_t)]^r\le 2\big(2\sqrt{p_t(1-p_t)}\big)^{n-1}.
$$

The parenthesis is $\cos(\pi(t-T_s)/(2T_s))$. The bound $\cos z\le e^{-z^2/2}$ gives a square root at most $\sqrt2 e^{-(n-1)\pi^2/1024}$ outside the interval. Integrating the Schrödinger equation for the state difference with the actual propagator unitary gives a vector error at any time up to $T$ of at most

$$
 \eta_n=\frac{\pi(n+1)}{2}
 \left(16e^{-0.0325n}+\sqrt2 e^{-(n-1)\pi^2/1024}\right).
$$

The launch is pure, so this also bounds the error in any binary probability. This method explicitly charges the disturbance from the controlled hop. Substituting an undisturbed intermediate measurement outcome without the comparison would miss it.

## 4. Arrival and cost

At $3T/4\le t\le T$ the ideal wrong probability is at most

$$
 [2\sin^{3/4}(\pi/8)]^n ,
$$

by [the delayed flag estimate](Distance.md), since $k\le n/8$. The base is below one. The actual error is at most this expression plus $\eta_n$, capped at one. It decays exponentially in $n$ after absorbing the linear prefactor. An odd $n$ above a sufficient constant times $D+\log(1/\epsilon)$ therefore works. The switch is the only signal-bearing qubit, every physical operation after launch is fixed, and the final effect acts on one flag. This proves the claimed order.

## 5. The scope of locality

The growing clock site is a substantive resource. It need not have a Euclidean position. It participates in two interactions and has internal dimension $n+1$. The spectrum of the single-qubit signal term is repeated across that clock and the traveling registers. It is not a rank-one signal on the occupied space. Neither a constant local dimension nor a fixed number of physically distinct microscopic interactions per large site has been derived.

One can impose bounded site dimensions at a price. Replace $C$ by the legal domain-wall states $|1^j0^{n-j}\rangle$ of $n$ qubits. Hop $j$ flips bit $j$ conditional on bit $j-1$ being one and bit $j+1$ being zero, taking fixed boundary values one and zero. Only the two legal neighboring hops can act in a legal state. The local predicate for the clock half is now bit $c$. Each clock hop includes the signal $Z_S$ and has support at most four. The sum of their bare norms at $S$ can grow like $n$. Keep the signal and $X_S$ terms fixed. Use $c_{\rm small}=10^{-3}/n$ instead of $10^{-3}$ for the sensor interaction only, and set $T_s=6900n^2/J$. All the dimensionless linear angles in Spin are unchanged, since $\tau c_{\rm small}/n$ is unchanged. The bound on the residual exponent only decreases, since $\tau c_{\rm small}^2$ gets smaller. Each of the $n$ clock links has norm at most $Jc_{\rm small}/3$. Thus all incident budgets hold, even counting the signal qubit, and the slower relay has the same error bound. This gives $JT=O((D+\log(1/\epsilon))^2)$ using two- and three-state sites with fixed signal calibration. The distance remains $D$ since a sensor hop touches both $S$ and bit $c$ and no earlier route touches the traveling line. The [domain wall construction](Wall.md) attains linear time under this site dimension and strength budget.
