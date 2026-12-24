[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Reference/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Two internal clocks can keep the answer without telling the time

**Daniel John Murray · Bounded Observer R124 · Research draft**

[Entanglement and load](Cost.md) · [A physical pointer](Pointer.md) · [Offline calculation](../../../../papers/records-2026-12-25/Inside-R124/Reference/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R124/Reference/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean) · [Axiom report](../../../../papers/records-2026-12-25/Inside-R124/Reference/Reference-log.txt)

A bit is written into the phase of a two-level witness. The phase keeps rotating. A reader inside the system cannot ask what cosmic scale it has reached, look up the momentum of the traveling clock or inspect the source. Can it still read the sign?

**Yes. One more two-level system suffices to recover the entire written contrast, at any later scale, in the matched model.** Both individual systems can have exactly the same density matrix for either sign. Their common storage load can have exactly zero shift and zero variance. A reader learns the sign by comparing them. It never estimates the elapsed time.

[An explicit pointer](Pointer.md) takes that comparison and retains the answer with sign error below $5.2\times10^{-13}$ in a worked example. Even while this pointer gravitates, the **whole reduced kinetic clock state** remains identical for the two signs, including all off-diagonal coherences. The pointer's load fluctuates. The derivation counts it.

There is a cost to this result. That two-level reference must participate in the preparation. A fresh independent two-level reference, even one supplied with a perfectly calibrated phase at the start of storage, is limited to 75% success for an ideal written bit. A reference first supplied at the late readout with no information about the intervening evolution gives no advantage over guessing in the worst case.

## 1. The physical question

Use the homogeneous expanding root in R123. A positive kinetic momentum $P$ enters the same gravitational constraint as internal matter. Write $P_0=2^{40}$, $\kappa=3/P_0$, $r=1+P/P_0$ and $|r-2|\le2^{-20}$. Allow any common probability law $w$ of the kinetic lines on this band, including just one line. The conclusions also hold for a continuous distribution. Use density $\rho_{\rm mat}=P_0a^{-4}M(a)$ with scale factor $a$. A matter eigenvalue $M$ accumulates a phase in the propagator with exponent

```math
 -i\,2P_0\int\sqrt{r+M(a)-1}\,da .
```

The spin and reference are two tensor factors in the stipulated internal space. They are available for a joint measurement in one cell. The model assumes this factorization, a calibrated internal interaction and the usual probability rule. It does not supply a remote comparison across two sites.

The source has equiprobable signs $j=\pm1$. Let $Z$ have eigenstates $|\uparrow\rangle,|\downarrow\rangle$ with values $+1,-1$. During writing, $1\le a\le2$, use
$$
 M=I+q(a)(4jI+sZ),\qquad
 q=(a-1)^3(2-a)^3(2a-3),\qquad s=182012220447/10^{18}.
$$
The reference is present with a degenerate spectrum. Prepare a joint density matrix $\rho$ of witness and reference independent of $j,P$. The writing action commutes with the reference. Since $q(3-a)=-q(a)$, the phase integral $`\phi(k,r)=2P_0\int_1^2\sqrt{r+kq(a)}\,da`$ is even in $k$. Up to a common phase, writing acts by
$$
 e^{ijD(P)Z/2},\qquad D(P)=\phi(4-s,r)-\phi(4+s,r).
$$
Set $Y=\mathbb E_w\sin D(P)$. The [calculation](../../../../papers/records-2026-12-25/Inside-R124/Reference/check.py) rechecks $|D(P)-\pi/2|<1.2\times10^{-6}$ throughout the band, so $1-Y<7.2\times10^{-13}$. A sign is not supplied to the reader.

Add a reference of $m$ levels numbered $0$ through $m-1$. Let $N$ be this number operator. During storage, $a\ge2$, use
$$
 M=I+b h(a)Q,\qquad Q=Z+2N-(m-1)I,\qquad b=1/(256m).
$$
Here $h=10t^3-15t^4+6t^5$ for $t=(a-2)/2$ until $a=4$, then $h=1$. Both the witness and the reference now contribute to the matter law. The bound $|bQ|\le1/256$ is independent of size. This keeps a fixed maximum loading by reducing the gap as $m$ increases. For fixed $m$ the same decision result holds with any positive $b$ in the admissible range. [The pressure audit](Pointer.md) includes these extra levels.

## 2. What any one late reader can recover

Use one binary effect on the witness and reference, independent of both $P$ and the readout scale $A\ge2$. The observer can bring a fixed ancillary system independent of those variables. No information from an intervening measurement is supplied. Define
$$
 c_n=\langle\uparrow,n|\rho|\downarrow,n+1\rangle,\qquad
 V(\rho)=2\sum_{n=0}^{m-2}|c_n|.
$$

**Exact guarantee.** The largest worst-case sign success over all such effects is
$$
 \boxed{\displaystyle \max_E\inf_{A\ge2}p_E(A)=\frac{1+YV(\rho)}2.}
$$

The off-diagonal terms connecting $\uparrow$ and $\downarrow$ are the only terms that change under sign reversal. In the difference of the two conditional density matrices each such entry acquires the factor $2i\sin D(P)$ before storage. On the plateau, any pair of unequal charges $q_1,q_2$ acquires an extra rotating phase with nonzero frequency
$$
 2P_0\left(\sqrt{r+bq_1}-\sqrt{r+bq_2}\right).
$$
At each fixed $P$ the average of this phase factor from 4 to $4+T$ tends to zero as $T$ increases. The ramp contributes a fixed initial phase. Bounded convergence permits the momentum average. This step uses the long interval only to upper-bound a worst case. There is no claim of convergence of the state at late times, and there is no assumed distribution of arrival times.

Equal charges for opposite witness values occur precisely in the pairs
$$
 |\uparrow,n\rangle,\quad |\downarrow,n+1\rangle.
$$
Within each pair the **entire** storage root, including the ramp, is a scalar. The averaged difference is the direct sum of Hermitian two-by-two matrices with top right entry $2iYc_n$, diagonal zero, and two one-dimensional zero sectors. Its trace norm is $2YV$. The infimum of a reader's score is at most its limiting average. Choosing the positive eigenspaces maximizes that average, with success one half plus a quarter of the trace norm.

This same effect $E$ attains the upper bound at **every** $A$. For $c_n\ne0$ project onto
$$
 (i c_n|\uparrow,n\rangle/|c_n|+|\downarrow,n+1\rangle)/\sqrt2.
$$
Choose any fixed assignment on the zero sectors preserving charge. These projections commute with the storage law for every $P$. A projective reading can be repeated after any further wait and gives the same answer. Repeating it supplies no new evidence about whether that answer was correct.

For a single witness with no reference all opposite-spin terms average out. A reader receiving another state only at the end, fixed independently of the wait and sign, still has just an effect on the witness after inserting that state. This proves the late-supply claim. A calibrated reference that has actually evolved alongside the witness is a different resource.

## 3. The smallest successful comparison

Let $m=2$ and prepare
$$
 |\Psi\rangle=(|\uparrow,0\rangle+|\downarrow,1\rangle)/\sqrt2.
$$
Both components have $Q=0$. The state has $V=1$. During storage $M=1$ on its entire occupied subspace. Its pressure and material density are exactly those of the common background. The kinetic clock still gravitates. The comparison remains sensitive to the sign at every allowed momentum. After tracing either member, the other is $I/2$ regardless of the sign. This holds at fixed momentum too. The difference is entirely in their correlations.

There is no hidden absolute clock angle in this preparation. It can be prepared from one basis vector by a rotation confined to $Q=0$. That rotation and the final comparison require a known relative phase in the internal interaction. A common change of phase generated by $Q$ has no effect. Random uncertainty in the phase **between the two components** can destroy the result. The preparation is an assumed resource. It differs from attaching a new reference after a pure $X$ witness has already been written.

The result also survives arbitrary common changes to the rate of storage within the charge sectors. Even a different scalar function of $P,Q,a$ acts identically on both partners of each pair. Equality of the two loads before taking the square root is sufficient. A model that evolves the two members with independent draws of $P$ discards this feature.

## 4. What does an independent clock cost?

For a separable preparation, including any classical mixture of product states,

```math
 V\le\cos\!\left(\frac{\pi}{m+1}\right).
```

A balanced pure witness and an independent reference with normalized amplitudes proportional to $\sin((n+1)\pi/(m+1))$ attain this value. [The resource theorem](Cost.md) proves this and gives the exact entanglement price of doing better. Even the separable optimum can be prepared with both marginal phases absent by averaging the joint state over a common phase generated by $Q$.

| Reference levels | Best separable success for $Y=1$ | Least preparation concurrence at $V=1$ |
|---:|---:|---:|
| 1 | 50% | Impossible |
| 2 | 75% | 1 |
| 3 | 85.36% | 0.86603 |
| 4 | 90.45% | 0.70711 |
| 8 | 96.98% | 0.38268 |
| 16 | 99.15% | 0.19509 |

The entanglement column minimizes over preparations with unrestricted distribution of storage charges. A smaller concurrence at large $m$ uses several degenerate sectors. Insisting on **one** occupied storage charge and full visibility requires one maximally entangled pair at every finite size. At two levels the exact minimum concurrence for observed visibility $V$ and normalized squared load $s_Q=\langle Q^2\rangle/4$ is $\max(0,V-s_Q)$ throughout $0\le s_Q\le1-V$.

## 5. How this can fail

Replace $2N$ by $2(1+\epsilon)N$, recentering the reference term. If no pair satisfies $(1+\epsilon)(k-n)=1$, the same plateau average gives exactly 50% for any preparation. This includes every sufficiently small nonzero fixed mistuning at fixed $m$. The stress can be kept inside the original bound by reducing $b$ slightly. Exact matching is a genuine assumption for the unlimited-time guarantee.

There is no discontinuity at a finite deadline. For the two-level matched preparation under a mismatch of dimensionless loads $\Delta$ on the plateau, the phase error by $A$ is bounded by $`P_0|\Delta|\int_2^A h(a)\,da`$, since both square-root arguments are larger than one. For $A\ge4$ the integral is $A-3$. A bound $\psi\le\pi/2$ on this error guarantees at least $(1+Y\cos\psi)/2$ for the original reader. Conversely for a single known kinetic line and a plateau query window of length $T$, the best reader on this occupied pair has success

```math
 \tfrac12\big(1+Y\cos(\min\{|\omega|T/2,\pi/2\})\big)
```

where $\omega$ is the mismatched frequency difference. The rotating difference vectors fill an arc. Up to a semicircle the midpoint direction attains the bound from averaging the two endpoints. A longer arc contains antipodes, forcing chance. This prediction concerns direct readout with no earlier pointer. A [density-triggered pointer](Pointer.md) can capture the answer during a chosen finite interval and then decouple.

The experiment distinguishes common drift from differential drift. Vary the delay with the same input, compare an uncorrelated preparation and the matched pair, and then detune the reference. Calibrate $Y$ independently before converting a decision score into visibility. Extra labels or uncontrolled coupling to the source would invalidate the entanglement inference.

Relational encodings and optimization of quantum clocks have substantial prior literature. See Bartlett, Rudolph and Spekkens, *Reference frames, superselection rules, and quantum information* (arXiv quant-ph/0610030), and Bužek, Derka and Massar, *Optimal Quantum Clocks* (arXiv quant-ph/9808042). The claims here concern the specified gravitating storage and preparation problem. No laboratory test or priority claim is made.
