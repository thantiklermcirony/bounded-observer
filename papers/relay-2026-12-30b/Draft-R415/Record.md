# When do good records force the clock to return?

**Daniel John Murray · Bounded Observer R415 · 30 December 2026 · Mathematical draft for independent review**

[Study guide](README.md) · [Autonomous device](Apparatus.md) · [Timing as a resource](Context.md) · [Calculations](record.py) · [Output](record.txt)

Start a machine and ask whether its lamp lights. Now find a lit lamp and ask whether the machine was started at the proposed earlier time. The second question needs a prior over possible histories. With a stationary prior the answers can be very different. If we insist on doing well in both directions at several different delays, we can deduce a restriction on the spectrum **seen by the record**.

## 1. Two probabilities and one observable

Work in finite dimension with a time-independent Hermitian $H$, $U_t=e^{-itH}$ and a stationary density $\rho$. Two mutually exclusive nonzero projections $P,Q$ denote launch and record. A third event $I-P-Q$ allows everything else. Assume $[\rho,P]=[\rho,Q]=0$, and write $p=\mathrm{Tr}(\rho P)>0$, $q=\mathrm{Tr}(\rho Q)>0$. For the normalized trace these are the two ranks divided by the dimension. At a pair of times, make projective measurements with the Lüders update, retaining the full subspace at each outcome. Every delay has a fresh trial. Define
$$
 J_{AB}(t)=\mathrm{Tr}(\rho A U_t^\dagger B U_t).
$$
This is the joint probability since $A$ commutes with $\rho$. The row and column sums are the same stationary masses. Measuring the full first partition and forgetting its answer leaves $\rho$ unchanged. Inserting intermediate measurements in a trial can change the result.

At a delay or a specified distribution of delays, write $J$ for the corresponding table, $c=J_{PQ}$ and
$$
 f=c/p=\Pr(Q_{\rm later}\mid P_{\rm earlier}),\qquad
 b=c/q=\Pr(P_{\rm earlier}\mid Q_{\rm later}).
$$
The backward inference $b$ concerns the ensemble of possible starts. If a technician guaranteed a launch, that information already changes the prior. A later lamp gives no automatic evidence for the stationary-prior value of $b$.

For the main result assume reciprocity $J_{QP}=J_{PQ}$. This holds for a real symmetric generator, state and events in the same basis by conjugation and stationarity. It also holds for symmetric signed delays, or whenever $Q=I-P$ by the marginal sums alone. Put
$$
 A=qP-pQ,\qquad D=\mathrm{Tr}(\rho A^2)=pq(p+q).
$$
The normalized real correlation $`h(t)=\mathrm{Re}\,\mathrm{Tr}(\rho A U_t^\dagger A U_t)/D`$ has form
$$
 h(t)=\sum_{ij}\nu_{ij}\cos((E_i-E_j)t),\qquad
 \nu_{ij}=\rho_i|A_{ij}|^2/D,\qquad \sum_{ij}\nu_{ij}=1. \tag{1}
$$
Choose a common eigenbasis of $\rho,H$. No spatial metric or time reversal operation is derived here. The group of times and the Hamiltonian are inputs.

## 2. The sharp timing budget

Let $\mu$ describe the delay, independent of both readings, and $g(\omega)=\mathbb E_\mu\cos(\omega t)$. Write $h=\mathbb E_\mu h(t)$. Expanding $A$ gives the exact identity
$$
 1-h-f-b =
 \frac{q^2(p-J_{PP}-c)+p^2(q-J_{QQ}-c)}{D}\ge0 . \tag{2}
$$
Each remainder is a transition to the outside of the two events. Hence for any lower bound $k$ on $g$ at gaps with nonzero weight,
$$
 \boxed{f+b\le 1-h\le 1-k.} \tag{3}
$$
For a two-level system take $P,Q$ to be the two computational basis states, $\rho=I/2$ and $H=\omega X/2$. Then $f=b=(1-g(\omega))/2$. Optimizing over gaps proves sharpness, as a supremum if the infimum is unattained. This equality case is reciprocal.

**Missing time information.** For a difference of two independent identically distributed visit times, $g$ is the squared modulus of a characteristic function. Its absolute delay gives the same $g$. With reciprocity, $f+b\le1$. The infinite-time Cesàro average has the same bound, since nonzero gaps average to zero and zero gaps give one. In the trace ensemble, with launch rank $a$ and record rank $r$, this implies $f\le r/(a+r)$. A record that appears on 99% of such visits after a launch has at most a 1% stationary probability of having come from that particular launch time. This last sentence concerns a specified earlier event and a delay law. It does not imply that historical memories in general are unreliable.

**Directed currents.** Without reciprocity write $d=J_{QP}$. The expansion uses $-pq(c+d)$ instead of $-2pqc$. Row $P$ and column $Q$ still give $J_{PP}\le p-c$ and $J_{QQ}\le q-c$. Consequently $c(p^2+pq+q^2)\le(1-k)D$ and $f+b\le4(1-k)/3$. A three-state cyclic permutation at one tick with uniform mass, $P$ followed by $Q$, has $c=1/3,d=0,f=b=1$. Its occupied nonzero phase differences have cosine $-1/2$, and $A$ has zero diagonal in the Fourier eigenbasis. This attains the factor and rules out silently assuming reciprocity.

## 3. Solve backwards from the best possible record

Fix a tick $\tau>0$ and test each of the delays $j\tau$ for $1\le j\le m$, $m\ge1$. Use the same operations at every delay and reciprocity at these delays. Put $N=m+1$ and write $h_j=h(j\tau)$. The optimal guaranteed score over finite such models is
$$
 \boxed{\sup\min_{1\le j\le m}\min(f_j,b_j)=\frac{m+1}{2m}.} \tag{4}
$$
If attained, the measured distinction must return at tick $m+1$ and at all its multiples. More precisely the observable $A$ returns on the support of $\rho$. The Hamiltonian on the rest of the universe need not recur.

**Proof.** In (1) set $z=e^{i(E_i-E_j)\tau}$ and regard its law as symmetrized by conjugation, which leaves every $h_j$ unchanged. The spectral average of the squared geometric sum is
$$
 R=\mathbb E_\nu\left|\sum_{j=0}^{N-1}z^j\right|^2
   = N+2\sum_{j=1}^{N-1}(N-j)h_j\ge0 . \tag{5}
$$
If both probabilities at every delay are at least $a$, each $h_j\le1-2a$ by (2). Substitute into (5) to get $0\le N+N(N-1)(1-2a)$, giving (4). Conversely take the equally weighted direct sum of $m$ two-level systems from section 2 with $\omega_k\tau=2\pi k/N$, $k=1,\dots,m$, and the normalized trace. For each tested $j$ the mean cosine is $-1/m$ by summing the roots. This gives equality at every delay.

**What equality forces.** Every inequality is tight, $p=q$, there is no leakage out of the two events at the tested delays and $R=0$. Thus every phase carrying positive weight is a nonidentity $`N`$th root of unity. The symmetrized weights are exactly uniform on these $N-1$ phases. Indeed $h_0=1,h_1=\cdots=h_{N-1}=-1/(N-1)$ determine all weights by finite Fourier inversion. Every occupied matrix element of $A$ therefore acquires phase one at tick $N$. The support of $\rho$ is invariant for $H,P,Q$, so $P,Q$ return there by the distinct eigenvalues of $A$. This conclusion constrains the gaps coupled by the record, modulo the tick frequency. Absolute energies, multiplicities, inactive degrees of freedom and dynamics between ticks can still vary.

**With a score deficit.** If all $f_j,b_j$ are at least $N/(2(N-1))-\epsilon$, then $R\le2\epsilon N(N-1)$. The identity $z^N-1=(z-1)\sum_{j=0}^{N-1}z^j$ gives
$$
 1-h_{\ell N}=\tfrac12\mathbb E_\nu|z^{\ell N}-1|^2
 \le4\ell^2\epsilon N(N-1), \quad \ell=1,2,\dots . \tag{6}
$$
At a reciprocal return delay this also upper-bounds $f_{\ell N}+b_{\ell N}$. For a direct measure of return, the mean squared change of the three-valued observable $A$ in two readings at that delay is $2D(1-h_{\ell N})$. Leaving $P$ costs at least $q^2$ per transition, and the stationary incoming flux to $P$ equals the outgoing flux. Thus
$$
 1-\Pr(P_{\ell N}\mid P_0)\le\frac{p+q}{q}(1-h_{\ell N}).
$$
Exchange $P,Q$ for the other estimate. Clip probability bounds at one. For a two-outcome partition the sharper equality $f+b=1-h$ holds. No inequality uses measurements made between the two endpoints.

For example if both conditional scores at one and two ticks are at least 0.749, the score sum at three ticks is at most 0.024 under the same reciprocity. For equal launch and record masses that gives at most 0.012 in either direction. These thresholds concern true probabilities. A statistical test must build simultaneous intervals and check the stationary preparation, common generator and measurements.

## 4. What a single noninvasively readable history could do

Suppose **all** the readings at $N$ successive visits have one joint stationary distribution whose two-time marginals match the separately tested ones. A classical noninvasive record has this property. In a realized string let $u,v$ be the counts of the two events. There are $uv$ unordered cross pairs. Since $uv\le\lfloor (u+v)^2/4\rfloor$ and $\lfloor l^2/4\rfloor/l$ increases for positive integer $l$,
$$
 uv\le (u+v)\frac{\lfloor N^2/4\rfloor}{N}.
$$
Take expectations. Each pair contributes $2c_j$ by reciprocity and stationarity, at least $(p+q)a$ if both scores exceed or equal $a$. Consequently
$$
 a\le\frac{\lfloor N^2/4\rfloor}{\binom N2}. \tag{7}
$$
The bound is attained by a periodic binary sequence sampled uniformly from all strings with the most balanced possible counts of each symbol, mixing complements equally. A uniformly random starting offset ensures stationarity. This gives a classical countermodel attaining (4) for even $N$. For odd $N$ the classical bound is strictly lower.

| Delays tested, in ticks | One joint noninvasive history | Separate quantum pairs | Forced return at quantum optimum |
|---|---:|---:|---:|
| 1 | 1 | 1 | 2 |
| 1, 2 | 2/3 | 3/4 | 3 |
| 1, 2, 3 | 2/3 | 2/3 | 4 |
| 1 through 4 | 3/5 | 5/8 | 5 |

For $m=2$ this is the familiar three-time Leggett–Garg effect. Pairwise quantum readings can disturb the later record, so their distributions need not be marginals of one string. A classical device with invasive readout can fail the same common-history premise. The cut-count interpretation is closely related to [Avis, Hayden and Wilde](https://arxiv.org/abs/1004.3818). Projection rules matter as discussed by [Budroni and Emary](https://arxiv.org/abs/1309.3678). Here the additional targets are both directions of the conditional inference with a possible third event and the spectrum and return that the observed scores constrain. No priority claim is made.

## 5. Other measurement schedules

For a finite list of timing laws with reciprocal tables and a compact set $G$ of allowed gap magnitudes containing every occupied gap, define $g_j$ as in (3). Suppose two-level models at each allowed frequency are available. The best simultaneous worst-case score is precisely

```math
 \tfrac12\left(1-\min_{\lambda\in\mathcal P(G)}
                       \max_j\int_G g_j(\omega)\,d\lambda(\omega)\right).
```

The upper bound follows from (1)–(3). The vector of integrals belongs to the compact convex hull of the vectors $`(g_j(\omega))_j`$. For $m$ schedules at most $m+1$ atoms suffice by Carathéodory's theorem. Implement them by the corresponding direct sum of two-level systems with those stationary block probabilities. Rational weights can be implemented by block repetition with the normalized trace, giving the same supremum. A restriction on the width of the **entire** Hamiltonian is also respected when $G=[0,\Lambda]$ by centering each block. This formulation tests the effect of changing the clock contract without picking a geometry.

[Record.lean](Record.lean) checks the spectral floor, identity and scalar probability inequalities under the expansion and row bounds. [Return.lean](Return.lean) checks the geometric sum, weighted deficit and first return estimate. The Hilbert space reduction, equality cases, classical comparison and optimal designs above are written proofs. [The numerical checks](record.txt) are simulations.
