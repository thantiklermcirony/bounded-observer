[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Timing.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# When waiting beats reading every tick

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC

[Guide](README.md) · [Receiver proof](Receiver.md) · [Integer calculation](../../../papers/relay-2026-12-28/Inside-R308/ring.py) · [Intervals](../../../papers/relay-2026-12-28/Inside-R308/ring.txt) · [Asymptotic proof](Scaling.md)

The same source, carrier and moving port can need three billion ticks to reach 90% recovery when visited every tick and under half a million when visited sparsely. The frequent visits change the field. The observer is part of the evolution.

## 1 · A finite physical law with a chosen clock

Take 32 periodic fermion sites with nearest-neighbor hopping of strength one, one half unit of distance between neighbors and $\hbar=1$. With $S|j\rangle=|j+1\rangle$ the one-particle Hamiltonian is $H=S+S^\dagger$. The many-body Hamiltonian is $\sum_j (a^\dagger_{j+1}a_j+a^\dagger_ja_{j+1})$. It is local, finite-dimensional, stable and number preserving. One possible background fills all negative energies and leaves the zeros empty. Shifting the many-body ground energy to zero has no observable effect. No equilibrium distribution in a moving frame is assumed.

For a normalized plane wave with components $e^{iqj}/\sqrt{32}$ and $q=2\pi l/32$, $S$ has eigenvalue $e^{-iq}$. Write $p=q+\pi/2$ modulo $2\pi$. Then the energy $2\cos q=2\sin p$ has group velocity $\cos p$ in the distance units above. The input mode has $p_0=\pi/8$, or $q=-3\pi/8$. It has the same energy $2\sin(k/2)$ and velocity $\cos(k/2)$ as the positive branch in [the local ray calculation](Inbound.md) at $k=2p_0=\pi/4$. This realizes its one-dimensional frequency law relative to a carrier phase. It does not turn a fermion chain into a three-dimensional bosonic atmosphere.

A tick lasts $\tau=5131/10000$. A reader moves $v$ sites each tick with $v=0,1$ or $-1$. At tick $t$ the port is at $vt$ modulo 32. Free propagation in these coordinates has matrix $U_v=S^{-v}\exp(-i\tau H)$. At a visit the reader exchanges each selected site with a fresh empty fermionic mode. All outgoing slots may be processed together. They never go back. Free ticks without a visit have **no swap**. The port is externally timed. Its preparation, transport and energy costs are additional physical inputs.

The [receiver theorem](Receiver.md) gives the exact optimum $F=(1+\sqrt\eta)^2/4$ for recovering the designated input mode's Bell partner from these slots. This is a probability, averaged over all trials. If the visits are $g$ ticks apart and $Q$ deletes the ports in reader coordinates, after $m$ visits

```math
 1-\eta=\|(Q U_v^g)^m u_{\rm in}\|^2 .
```

Use $Q$ for both ports when two are visited. Increasing the number of visits in a fixed schedule prefix can never lower the optimal score. Inserting a visit earlier into another schedule can.

## 2 · Comparing schedules

| Motion and ports | Spacing in ticks | Visits at first 90% | Elapsed ticks |
|---|---:|---:|---:|
| One site against the positive group velocity | 1 | 16 | 16 |
| Two neighboring fixed sites | 1 | 59 | 59 |
| One site moving with the wave | 1 | 3,047,844,995 | 3,047,844,995 |
| Same moving port with pauses | 8,795 | 48 | 422,160 |
| One fixed site | 1 | Never | — |
| Two fixed sites separated by eight | 1 | Never | — |

The sparse spacing was selected by a numerical search and then independently checked. It is an example, with no optimality claim. A schedule suggested by the [three-mode proof](Scaling.md) gives 92.7867% by tick 403,070. It uses three blocks of 10,000 consecutive visits. The blocks begin at ticks 1, 196,536 and 393,071. These schedules use the same free dynamics and port trajectory. Only the interaction times change.

The two impossible rows follow already from a hidden mode. The plane waves of momenta $q$ and $-q$ are exactly degenerate and indistinguishable at the origin. Their difference vanishes there. It also vanishes at site eight for the specified $q$. This leaves half the squared target norm invisible for all time. Even with arbitrary operations at those ports the score cannot exceed $(1+1/\sqrt2)^2/4$, about 72.8554%. See [the common inaccessible subspace](Scaling.md). Neighboring ports remove that degeneracy.

The near coincidence is unusually severe. The signed extra phase of the carrier in the moving frame after removing a common site phase is $-\phi$ where $\phi=2\tau\sin(\pi/8)-\pi/8\approx1.06565943\cdot10^{-5}$. It is close to zero, just where a reader following the wave sees very little change. The huge numerical ratio is not a generic speedup. It requires a tuned sampling interval, long coherence and an idealized clock.

## 3 · A reproducible experiment with a background

Prepare the same negative-energy modes occupied in independent runs. Alternate between an empty and an occupied target, keeping the other nonnegative modes empty. Use the predicted matched output in each schedule. The [reference replay](../../../papers/relay-2026-12-28/Inside-R308/receiver.py) computes both click probabilities by propagating all 32 columns. The squared coefficient of the target is the difference. The independently filled columns give the background.

| Schedule | Empty target | Occupied target | Bell test |
|---|---:|---:|---:|
| Against, 16 ticks | 0.01372 | 0.84538 | 0.91389 |
| Fixed, 16 ticks | 0.03941 | 0.25610 | 0.53692 |
| With, 16 ticks | 0.35602 | 0.41345 | 0.38418 |
| With, 48 visits spaced by 8,795 | 0.03715 | 0.84321 | 0.90042 |

The Bell test uses a separate preparation retaining the input reference. The predicted relation between the two tests is $4F=(1+\sqrt{p_1-p_0})^2$. Use a matched output with its phase calibrated. For example, at 200,000 independent trials per setting, Hoeffding's inequality and a union bound give probability at most $6e^{-10}$ that any of the three measured frequencies in one schedule differs from its true probability by more than 0.005. Compare intervals rather than taking the square root of a noisy negative difference. A persistent mismatch rules out at least one assumption about the network, preparation or controls. This is a test of the specified quantum mechanism. Standard quantum mechanics gives the same predictions.

## 4 · Why the billionth visit is resolved

The [integer verifier](../../../papers/relay-2026-12-28/Inside-R308/ring.py) uses a real gauge $D_{jj}=(-i)^j$. Then $D^\dagger e^{-i\tau H}D=\exp(\tau(S-S^{-1}))$ and $D^\dagger S^{-v} D$ is $S^{-v}$ times a global phase, which may be dropped in a norm calculation. The carrier becomes $e^{i\pi j/8}/\sqrt{32}$. All integer matrix products use unbounded Python integers on grid $G=10^{46}$, with entrywise floor after each product.

* Taylor terms through degree 60 share denominator $`10000^{60}\,60!`$. The exponent has norm below two. The tail is bounded by $8\cdot2^{61}/61!<10^{-60}$. Shifts and deleting rows do not enlarge errors. A single grid rounding has operator error at most $32/G$.
* The initial sine and cosine values are obtained by integer square roots of nested halves from $\sqrt2$. Rounding the inner root by $1/G$ changes the outer half-angle roots by less than $1/G$ since both exact roots exceed 0.38. Allow $3/G$ per component. Keep the factor $1/\sqrt{32}$ outside the two-column real calculation. After normalization the initial vector error is below $5/G$ and a vector rounding costs less than $2/G$.
* All ideal products are contractions, including the normalized complex input as a column. Combining errors $e_1,e_2$ costs at most $e_1+e_2+e_1e_2+32/G$. Bound each primitive's error and each multiplication rounding by $10^{-42}$. Unroll the squaring tree with multiplicities, even if the code reuses powers. Up to $2^{32}$ ticks there are fewer than $2^{36}$ such error contributions per evaluated column, including the initial vector and spacing products. Induction bounds one plus final error by $(1+10^{-42})^{2^{36}}$, hence vector error below $10^{-30}$. The squared norm error is smaller than the padding $10^{-24}$. This bound is intentionally loose.
* The program sees the residual as an exact rational number, adds padding on both sides and encloses the square root by integer comparison. Binary lifting searches for the last visit strictly below target. Every decision must have its whole interval on one side. The next visit must be wholly above. At the decisive two consecutive visits of the slow scan the intervals are $[0.899999999946179,0.899999999946180]$ and $[0.900000000008339,0.900000000008340]$. A second calculation with high-precision complex spectral phases gives the same crossing.

Plain binary64 repeated squaring in an exploratory implementation shifted this crossing by more than a thousand ticks. The reported decision uses the integer bounds. The model parameters themselves are exact for this purpose. No physical calibration with this precision is claimed.

## 5 · Can it survive timing errors?

Use the same deadline, tick 403,070. [Integer bounds](../../../papers/relay-2026-12-28/Inside-R308/ring.txt) give 0.92786707 for three blocks and 0.62203790 for continuous visits. Now allow a timing error of at most $3\cdot10^{-8}$ per tick in model units, and a one-particle operator norm error at most $10^{-7}$ at each contact. Errors can be adversarial and correlated. Keep the chosen contact sites, the passive number-conserving structure, independent input, fixed output slots and exact decoder. No extra noise or loss of external phase reference is included.

The one-particle generator has norm at most two. A telescoping comparison of unitaries bounds output vector error by $d=2T\cdot3\cdot10^{-8}+m\cdot10^{-7}$ with $m$ visits by time $T$. Always include all empty apparatus slots in the unitary comparison. For the three blocks, apply the original calibrated decoder. The complex transfer coefficient $z$ in its chosen mode differs from $\sqrt\eta$ by at most $d$. The Pauli calculation gives Bell score $|1+z|^2/4$, including a possible phase error. The square root of the score can therefore drop by at most $d/2$. For the continuous schedule even a retuned decoder can gain at most $d/2$ in root score because the accessible norm itself changes by at most $d$.

With $m=30,000$ or $403,070$ respectively, three blocks **still exceed 90%** and the continuous schedule **stays below 68%**. The [Lean comparisons](../../../papers/relay-2026-12-28/Inside-R308/Record.lean) use conservative endpoints. This is a sufficient precision window. Hardware performance would need a measurement. The comparison at a common deadline survives much wider errors than resolving the exact first crossing billions of ticks later requires.
