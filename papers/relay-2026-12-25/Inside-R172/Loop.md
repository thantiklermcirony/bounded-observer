# A finite local exchange while the signal is moving

**R172 · A construction and a converse** · [Guide](README.md) · [Record theorem](Record.md) · [Numerical experiment](loop.py) · [Results](loop.txt) · [A parallel alternative](Separate.md)

R171 asked for a reusable operation between three copies of a signal. Its rotor used a square of a collective generator. Here one marker travels along local links under a fixed Hamiltonian. At a known time it returns with the desired operation performed. With a single witness bit, a local observer can also identify successful exchanges at intermediate times.

## 1. Which operations are even possible?

Use $\hbar=1$. Let a finite signal on a line have one-site and neighboring terms $H_s$. Choose on-site Hermitian involutions $m_i$ and write $M=\prod_{i=1}^N m_i$. Consider autonomous devices with controller prepared in a pure state $c$, whose total Hamiltonian at launch satisfies

$$
 \langle c|H|c\rangle=H_s+\alpha I .
$$

Require exact signal evolution $V=e^{-iTH_s}M$ and restoration of the controller for every input. Then necessarily $[M,H_s]=0$. Total mean energy agrees before and after the operation on every pure signal input. Polarization gives $V^\dagger H_sV=H_s$. The same argument works with a changed witness if its final launch ledger is identical. A laboratory that supplies energy or leaves the controller altered with an input-dependent energy has different premises.

**Conversely**, for this signal class the symmetry suffices. The following construction uses only bounded-range terms and a finite apparatus. First average each signal term with its conjugate by $M$. This preserves the sum and the support. Thus each $h_i$ commutes with $m_i$ and each $h_{i,i+1}$ with $m_i m_{i+1}$. Individual endpoint flips can still change a bond.

## 2. The laboratory Hamiltonian

Take $N\ge2$. Two rails connect home $0$ to the tip $N$, with intermediate vertices $A_k,B_k$ for $`1\le k<N`$. Put site $k$ alongside the $`k`$th upper link. Conserve one marker excitation on the $2N$ vertices. Each hop is realizable with a raising operator on the arriving marker qubit and a lowering operator on the departing one, plus the Hermitian conjugate. The one-marker sector is a preparation condition. Optional bit $b$ sits at home, initially zero. It has no separate energy.

1. Include $H_s$ everywhere. When the marker occupies $A_k$, add only the change of one bond
$$
 n_{A_k}(m_k h_{k,k+1}m_k-h_{k,k+1}) .
$$
2. On each rail the marker diagonal is $\Omega N/2$ per occupied vertex, counting shared endpoints once. Between positions $k-1,k$ put a hop with matrix element $-w_k$. The lower hop acts as identity on the signal. The upper hop applies $m_k$ and, for $k=1$ only, flips the witness if installed. Include both directions.

```math
 w_k=\frac{\Omega}{4}\sqrt{k(2N-k+1)}
 \begin{cases}1/\sqrt2 & k=1,\\1&2\le k\le N.\end{cases}
```

Only the **first** pair of links is weakened. The last pair enters the same tip with the enhancement required at the middle of the effective path. Weakening both pairs spoils exact transfer. No remote product or sequenced switching appears in the physical Hamiltonian. Multiple local systems can interact in one term. No two-body implementation theorem is assumed.

## 3. Why the marker works

Including the bit unfolds the marker ring into a ring of $4N$ configurations. The two home states are opposite, at graph distance $2N$. On a walk from the initial home, multiply the signal by the accumulated upper-link operations. Backtracking cancels. Around the whole doubled ring every $m_i$ occurs twice, so this coordinate change is single-valued.

At an upper vertex the accumulated product is either $P_k=m_1\cdots m_k$ or $MP_k$. At a lower vertex or either tip it is $I$ or $M$. Both routes to the opposite home give $M$. Conjugating $H_s$ by $P_k$ changes just the indicated bond, by termwise invariance. Thus conjugation by the block-diagonal accumulated products removes the operations on all links *and* the bond change. The transformed Hamiltonian is the sum of $H_s$ and a scalar marker walk. The physical local terms, including the changed bond, are essential to this factorization.

The scalar walk starts symmetrically along its two paths. The normalized sum of both vertices at each interior distance reduces it to a path of length $2N$. Its first and final links are enhanced by $\sqrt2$, exactly compensating their original reduction. On the far half the order of weights is reversed. The resulting matrix is $(\Omega/2)C_{2N}$ from [the record proof](Record.md). Its visible spectrum spans $W=\Omega N$. The antisymmetric path is an interior principal submatrix. It adds no wider energies. The clock is positive on the one-marker sector. The construction can shift the total zero of energy if necessary.

Let $\theta=\Omega t$ and $u=\theta/4$. The two laboratory amplitudes as maps on arbitrary inputs are

```math
 K_{0,0}=e^{-iN\theta/2}\cos^{2N}u\, e^{-itH_s},\qquad
 K_{0,1}=e^{-iN\theta/2}(-1)^N\sin^{2N}u\, M e^{-itH_s}.
```

At $T=2\pi/\Omega$ the scalar phases cancel and the bit flips with certainty. At any other time a **single** reading of home with the bit changed certifies the exchange relative to the actual free propagation. This occurs with probability $\sin^{4N}u$ for every input, even with an untouched reference. The bit alone can flip before the marker returns. Continuous monitoring could disrupt the motion. No observer can infer an absolute time or the number of completed cycles from this bit alone.

If the witness is omitted, equivalently prepare the bit in its $X=+1$ eigenstate. The return amplitude is the sum of the two maps, and the exact time operation restores the entire controller. At intermediate times a home reading alone need not mean the gate worked. The separate witness trades full reset for information. Another interval reverses the flip.

## 4. Why these weights, and what they cost

For an energy eigeninput of $H_s$, the signal energy gives a shift and $WT=2\pi N$. Every path from the initial home to changed home needs $2N$ hops. This reaches the [general bound](Record.md). With a wider input spectrum add its energy range to the clock width. Keep $\Omega=1/N$ to bound all clock link strengths independently of $N$. The transfer then takes time $2\pi N$. Rescaling all the rates to give constant transfer time would charge increasing bandwidth.

There is a restricted inverse result. For identical rails, identical site potentials on the two rails, no extra edges and real nonzero hops with the indicated sign, the active lifted path is tridiagonal and mirror symmetric. Equality forces the path matrix in the distance basis by §3 of [Record](Record.md). That basis has one symmetric vector per distance. Undo the normalization at home to get precisely the displayed weights, up to an overall energy shift and the time unit.

Alternatively, fold the path at its center. At the optimum its even and odd spectra in units $\pi/T$ are $0,2,\ldots,2N$ and $1,3,\ldots,2N-1$, respectively, after subtracting the lowest energy. The odd block is the leading principal minor of the even block. Given their two monic characteristic polynomials, long division in

$$
 q_{k+1}=(x-a_k)q_k-b_k^2q_{k-1}
$$

recovers the diagonal, the squared last coupling and the next monic polynomial at each step. The [rational check](chain.py) reconstructs all cases through $N=32$. The same observed clock law allows many other graphs.

## 5. A signal actually moves

Use one particle with three port labels per site and $m_k$ acting on its occupied site as the real reflection $R_{ij}=2/3-\delta_{ij}$. On vacancy it acts as identity. For the free position Hamiltonian choose diagonal $\Omega(N-1)/4$ and off-diagonal $-\Omega\sqrt{k(N-k)}/4$ between sites $k$ and $k+1$, tensored with port identity. This is $(\Omega/2)C_{N-1}$. At time $T$ all the auxiliary bits in its symmetric representation are complemented, so the particle arrives at the mirror position. The other operation reflects its port label. A particle launched on port one has output amplitudes $(-1,2,2)/3$ at the far end. Doubling this particular free generator instead restores positions. Both satisfy the exchange.

The [laboratory replay](loop.py) assembles the actual conditional terms before diagonalization. For $N=2,\ldots,7$ it checks every launch column at ten times, the folded prediction at the tip, the changed and unchanged home amplitudes, the full combined operation, the graph distance and the energy weights for each free eigeninput. At $N=4$ omitting the bond change gives an overlap loss of about **36.5%**. A 3% error on the final upper hop gives about **0.114%** loss. These are two different perturbations, calculated on one half of a maximally entangled input, with the target including ideal propagation and the correct bit.

For a timing offset $\Delta t$, the flagged success probability is $\cos^{4N}(\Omega\Delta t/4)$. The leading failure is $N(\Omega\Delta t)^2/8$. Separately, a static Hamiltonian error $D$ changes the propagator by at most $`t\|D\|`$ in operator norm for positive time, by differentiating the product of perturbed and inverse ideal evolution and integrating. The ideal witness need not remain reliable under arbitrary perturbations.

## 6. The physical obstruction is still there

The construction works for arbitrary symmetric signal terms, including noncommuting terms and different propagation rates for different species. For example take two distinguishable copies of the moving example, with the second position Hamiltonian multiplied by two and both using the same marker. The rates differ yet the completed witness statistics are identical. The signal has to be observed separately.

By contrast three independent quartic costs fail the raw reflection. On $(x,0,0)$ the sum of fourth powers changes from $x^4$ to $11x^4/27$. An exactly restored device with an unchanged launch ledger cannot do this on all inputs without work. The [quantum test](Resolution.md) and [classical test](Packet.md) show how weak-signal observations can obscure this issue.

Thus the device settles a realizability question for a finite on-site symmetry. It assumes a Hamiltonian and its local decomposition to implement the correction. It cannot measure an unknown interaction by silently programming that same interaction into the apparatus. Whether actual fields admit the R171 comparisons on independently calibrated loads remains open.
