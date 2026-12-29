# Which histories can hide a larger world?

**R370 · Companion theorem to [Where does the detector begin?](Boundary.pdf) · Daniel John Murray · 29 December 2026**

Suppose there is only one world to observe. The observer can keep trying different experiments. There is no reset to the same starting state. Even an infinite history can tell a different story from the complete set of experiments repeated from the original start.

Here is an exact restriction. Suppose the true model has dimension $d$ and a rival has dimension $D$. Start the rival at normalized trace. Under the assumptions below, the probability that the rival's **entire limiting table** passes the true exclusion test is

$$
\boxed{\displaystyle \Pr(\text{pass})=\frac{j d}{D},\qquad
0\le j\le \left\lfloor D/d\right\rfloor,\qquad j\ \text{an integer}.}
$$

Full probability forces the active physical model of the main paper. A rival with $`D<d`$ passes with probability zero. An inequivalent one with $D=2d$ can pass with probability at most one half. All the allowed fractions occur. The fractions concern a probability across independently initialized histories. A particular sign within a single history can have other frequencies.

## 1. What is tested

Use the true network, controls, projection and depth $`k_*`$ of the paper. In each block draw a fresh, independent setting from a fixed countable distribution. Give every finite list of control words with up to $`k_*`$ reads positive probability. Include the four bare controls, a bare read and the empty block. The distribution can decay arbitrarily quickly. There is no feedback within a block. Keep every sign. This is a mathematical limit with a supply of settings, time and storage.

The rival follows page 2 with a further recurrence condition. The channel $\Phi$ for **one read, forgetting its sign**, has a faithful invariant density $\tau$. This holds for every unital channel. It implies $\Phi(I)>0$ since $I\ge\tau$ implies $\Phi(I)\ge\tau$. No common invariant density with the controls is required.

For each setting and sign string $w$, use the limiting relative frequency within that setting, $q(w)$. Compare it with $p(w)$ of the true model started at normalized trace. Accept exactly when

```math
\lim_{m\to\infty}\ \sup_{\{w:\ p(w)\le 1/m\}} q(w)=0,
```

where the empty supremum is zero. This countable event is the page 2 one-way limit test. There are finitely many sign strings through this depth. First take the time limit for each fixed setting, then check increasingly rare events across settings. A finite run cannot certify acceptance.

## 2. What one history estimates

Let $\rho_n$ be the conditional density at the start of block $n$. Let $\mathcal T$ average a complete block over settings and signs. Its Kraus list includes the four controls and the read operators with nonzero scalar weights. Conditional expectation gives $\mathbb E_n\rho_{n+1}=\mathcal T(\rho_n)$.

Write $\bar\rho_N=N^{-1}\sum_{n=1}^N\rho_n$. Then $\mathcal T(\bar\rho_N)-\bar\rho_N\to0$ almost surely. The boundary term telescopes and the bounded martingale differences have vanishing averages. For the latter, divide difference $n$ by $n$. The sum is a martingale bounded in second moment by square summability, so it converges almost surely. Summation by parts gives the assertion. Work in a finite real basis of Hermitians.

Thus every accumulation point is stationary. For each fixed observable of $`\mathcal T^*`$, its expectation in $\rho_n$ is a bounded martingale and converges almost surely. A finite basis of such observables separates the stationary states. Indeed a stationary difference orthogonal to that basis is in the range of $I-\mathcal T$. If $X=Y-\mathcal T(Y)$ is stationary then $nX=Y-\mathcal T^n(Y)$ is bounded in trace norm, forcing $X=0$. Compactness gives a single limit $\sigma$ of the averages, possibly random.

For any setting of weight $a>0$ and event effect $E_w$, the conditional expected indicator of this setting and event is $a\mathrm{Tr}(\rho_n E_w)$. The same martingale argument and the setting frequency $a$ give

$$
                         q(w)=\mathrm{Tr}(\sigma E_w)
$$

almost surely, simultaneously for the countable menu. In the true model the block average is unital. Each fixed density commutes with every Kraus operator $K_i$ since expanding $`\sum_i\|[K_i,\sigma]\|_2^2`$ with the ordinary Hilbert–Schmidt norm gives zero by unitality, trace preservation and stationarity. Density of the controls forces $\sigma=I/d$ even for an arbitrary launch. This explains the reference table.

## 3. A sector where the whole test passes

Call a stationary state compatible if its table passes. Take the span of supports of all compatible stationary states and denote its orthogonal projection by $Q$. In finite dimension finitely many supports generate this span. Their average is compatible by linearity and has full support on $Q$. If there are none, take $Q=0$.

Every stationary support is invariant under each block Kraus operator by positivity. The expectation in a vector orthogonal to the support is a sum of nonnegative terms giving zero. This covers each bare control and each bare read Kraus operator. Invariance under a finite unitary implies reducing, meaning that the orthogonal complement is also invariant.

For the read, invariance gives $`\Phi^*(Q)\ge Q`$. The effect $`\Phi^*(Q)`$ is bounded by identity and equals identity on the range of $Q$. Since $\tau$ is faithful and invariant for this read, the positive difference has zero expectation in $\tau$ and vanishes. Hence no read Kraus operator can take a vector from the complement into $Q$. Thus $Q$ commutes with all controls and read Kraus operators. [The Lean proof](Sectors.md) checks this reduction for the read.

If $Q\ne0$, restrict to its range. The compatible average is faithful there and $\Phi(Q)=Q\Phi(I)Q$ is positive definite there. The argument of pages 3–5 applies to this restriction. It needs a finite rival space, unitary controls and a read preserving full support when averaged. The restricted space need not factor as physical qubits. The images of all rays resolve identity in each basis and have one common positive rank $j$ by transitivity. Consequently

```math
                              \mathrm{rank}\,Q=jd .
```

If $Q=I$, apply the remaining pages to the unrestricted physical model. If $`0<Q<I`$, a restriction can lose physical two-body structure. In that case we recover an algebra of observables on a sector and cannot infer physical locations in the larger register.

## 4. Why the probability equals the weight

Start inside $Q$. Every limiting state is supported there. Every density there is dominated by a finite multiple of the compatible average on that space, so its nonnegative event probabilities satisfy all the same limiting exclusions. Acceptance is almost sure.

Start inside $I-Q$. A compatible limit would have its support both there and inside $Q$, impossible. Rejection is almost sure. For any initial $\rho$, the law of the entire record is a mixture of these two laws with weights $\mathrm{Tr}(\rho Q)$ and $1-\mathrm{Tr}(\rho Q)$. All finite-record effects reduce $Q$ and determine the law on the countable product. This proves

$$
                        \Pr_\rho(\text{pass})=\mathrm{Tr}(\rho Q).
$$

At trace this gives the stated fractions. If the rival operations have no common proper invariant subspace, $Q$ must be zero or identity. With a dimension cap $D_{\max}\ge d$, the probability of passing on every one of $L$ independent tracial histories for a fixed inequivalent rival is at most $(1-d/D_{\max})^L$. For $D_{\max}=2d$, seven such histories give at most $1/128$. Each of those histories is an **infinite** limiting experiment. The calculation gives no stopping time for a real experiment.

## 5. Every allowed fraction occurs

For $D=md$, use $H'=H\otimes I_m$ and the Lüders detector $P'=P\otimes F$ with a stationary flag projection $F$ of rank $j$. At trace the weight $j/m$ sees the true process. The rest always says no. The latter fails the all-no exclusion by the covering tests of page 4. Approximating these by forward controls drives the true all-no probability to zero and leaves the bad one equal to one. This realizes every fraction for the labelled detector problem. The endpoint $j=0$ permits a constant answer. For the qubit models $m$ is a power of two.

For $D=2d$ the two branches can even have different physical dynamics. Add a genuine term $A_j\otimes|1\rangle\langle1|$ to the Hamiltonian and take $F=|0\rangle\langle0|$. The active flag never changes. Half the histories see the true process and half fail. Averaging the two halves before applying the exclusion test would always reveal the difference. This is why initial overlap and long observation are separate resources.

## 6. A detector that gradually erases the answer

Keep that extra interaction but read the true $P_s$ on the original register regardless of flag. Independently at each read use the flag channel with Kraus matrices

```math
 K_0=\mathrm{diag}(1,\sqrt{1-\gamma}),\qquad
 K_1=\sqrt{\gamma}\,|0\rangle\langle1|,
 \qquad 0<\gamma<1 .
```

The unconditional read maps identity to $I\otimes\mathrm{diag}(1+\gamma,1-\gamma)>0$. It has no faithful stationary density, since the population of flag one shrinks with each read. At trace the flag is initially a classical random choice. It reaches zero in finite time almost surely, since reads recur infinitely often. From then on the reference table is recovered regardless of the state at absorption by §2. Every fixed setting is sampled infinitely often, so a finite prefix disappears from all limiting frequencies. An extra physical coupling has escaped the one-history test with probability one. Fresh tracial restarts restore the page 2 comparison.

[Exact finite calculations](histories.py) · [Results](histories.txt) · [Support and storage cost](Support.md) · [Earlier single-stream argument](../Draft-R369/Stream.md)

These statements concern the information in a specified record. They supply no reason for the universe to choose that dynamics, for an agent to have those switches or for a recorded sign to be felt.
