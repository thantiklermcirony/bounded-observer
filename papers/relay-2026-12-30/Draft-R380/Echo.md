# An echo from one recycled qubit

**Daniel John Murray · Bounded Observer · R380 · 29 December 2026**

[Checks](echo.py) · [Numerical report](echo.txt)

Can the same qubit expose that a box is reusing finite memory, without a supply of prepared qubits? **Yes, if the hidden memory starts maximally mixed and the box repeats one unitary.** The recipe uses one preparation, a randomly chosen schedule of bit flips, and one final measurement. Even a device that has never been calibrated must produce a positive mean sign. Independent dephasing and independent replacement both give zero.

The advantage is a guarantee over all fixed unitaries. The price is a clock, random settings, a quadratic bound on the number of calls and a small signal. An extension in §5 buys arbitrary initial states with an extra measurement and a much longer preparation.

## 1. The protocol

The port is a qubit. A hidden space of dimension $d_B\le D$ starts independently in $I/d_B$. Each call applies the same unknown unitary $U$ on their joint space of dimension $m=2d_B\le d=2D$. All hidden persistent degrees of freedom belong to that space. The box has no access to the chosen schedule except through the port. A pulse acts only on the qubit. Waiting and operating the controls add no unmodelled evolution. The fresh alternatives apply complete dephasing in the known $Z$ basis or replacement by $I/2$ independently on each call. There is no promise about the first four calls, in contrast with R379.

Choose integer windows $K,L\ge2$. Independently draw a spacing $k$ and a repetition count $n$ with laws $p_K,p_L$, where

```math
 p_H(j)=\frac{2(H-j)}{H(H-1)},\qquad 1\le j<H .
```

This is the absolute difference of a uniformly chosen ordered pair of distinct integers from $0$ through $H-1$.

1. Prepare the $+1$ eigenstate of $X$.
2. Run $k$ consecutive calls, then flip the port with $X$. Repeat for $n$ blocks in total. Omit the final flip.
3. Measure $X$ and return its sign. Drop the schedule from the report.

The final flip would commute with the readout. Both fresh alternatives leave the port maximally mixed after the first call and give a fair sign. In the finite box the mean sign satisfies

$$
 \boxed{\displaystyle \mathbb E C \ \ge\
 b(d,K,L)=\frac{KL-d(K+L-1)}{d(K-1)(L-1)}.}
$$

For $K=L=3d$ this gives $(3d+1)/(3d-1)^2$. The gap in positive outcome probability is half the sign gap. With equal priors, assigning a positive sign to the finite device gives success probability at least $1/2+b/4$. A single outcome offers little confidence. Repeated independent trials require an additional preparation or reset assumption.

## 2. Two averages that force the signal

Write $A=X\otimes I$, $V=A U^k$ and $A_i=V^{-i} A V^i$. The joint initial state is $(I+A)/m$. Hence the conditional mean is $C(k,n)=\mathrm{Tr}(A A_n)/m$, a real number. For $Q=\sum_{i=0}^{L-1} A_i$, cyclicity and counting index differences give

```math
 \frac{\|Q\|_{\rm HS}^2}{m}
    = L + L(L-1)\mathbb E_n C(k,n).
```

Here is why the bit flip matters. Its square equals the identity, so every term in $\mathrm{Tr}(QV)$ has the same value $\mathrm{Tr}(AV)=\mathrm{Tr}(U^k)$. Cauchy–Schwarz against $V^\dagger$ and $`\|V\|_{\rm HS}^2=m`$ imply

$$
 \mathbb E_n C(k,n)\ge
 \frac{L|\mathrm{Tr}(U^k)/m|^2-1}{L-1}.
$$

Use the Gram matrix $G$ of $I,U,\ldots,U^{K-1}$ divided by $\sqrt m$ as Hilbert–Schmidt vectors. All powers are diagonal in one basis, so the rank is at most $m$. Its trace is $K$. Cauchy–Schwarz on its eigenvalues gives

```math
 \frac{K^2}{m}\le \|G\|_{\rm HS}^2
  =K+K(K-1)\mathbb E_k|\mathrm{Tr}(U^k)/m|^2.
```

Combining the inequalities and using $m\le d$ proves the bound. The experiment never measures a trace of the hidden unitary. These traces enter only in the proof.

## 3. How much machinery?

The maximum call count is $N=(K-1)(L-1)$, with mean $(K+1)(L+1)/9$. The maximum number of flips is $L-2$, with mean $(L-2)/3$. There is no intermediate readout or coherent ancillary register in this version. A classical timer still has to know which calls receive flips. At most $N(N+1)$ classical states encode the pair of settings and a tick $0,\ldots,N$. For each pair the timer can advance cyclically, with pulses after multiples of $k$ strictly before $kn$. Stop at $kn$. Running for a common total time would require bypass or storage after that point. Preparing the independent random schedule, operating the timer and recording a result are physical costs.

The bound is positive exactly when $(K-d)(L-d)>d(d-1)$. At a fixed product $(K-1)(L-1)$ it is best to minimize $K+L$, hence to balance the windows when possible. The first positive equal window is $K=L=2d$, giving $1/(2d-1)^2$. Choosing $3d$ instead improves the order to $1/d$.

| Hidden bound $D$ | $K=L$ | Maximum calls | Mean calls | Maximum flips | Guaranteed mean | Range in 17 R379 examples |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 24 | 529 | $625/9$ | 22 | $25/529$ | 0.18412–0.25142 |
| 16 | 96 | 9025 | $9409/9$ | 94 | $97/9025$ | 0.16301–0.34660 |

The first examples use the dephasing family and the second use the replacement queue. Their particular signals exceed the uniform guarantee. The six-call test in R379 exploits extra promises and different apparatus.

For a preparation within trace distance $\epsilon$ of the specified state, the guarantee drops by at most $2\epsilon$. If a call and a flip each incur errors at most $\eta_U,\eta_X$ respectively in half diamond distance on the full system, subtract at most $2\eta_U\mathbb E(kn)+2\eta_X\mathbb E(n-1)$ more, by telescoping and trace-distance contraction. This budgets errors in the finite alternative. Errors in a physical reference require a separate budget. Very long circuits can exhaust the signal.

## 4. What fails and how small the signal can be

**No pulses.** With only a preparation, a positive number of consecutive calls and a final binary decision, even randomized schedules can be defeated in the unpromised model. The phase gate $\mathrm{diag}(1,e^{i\theta})$ with uniform $\theta$ averages to complete dephasing at each positive integer time. For replacement, take a qubit bath and a joint unitary diagonal in the Bell basis with four independent uniform phases. At each positive time phase averaging dephases in that basis, and every Bell vector has reduced state $I/2$. For either construction the decision probability averaged over phases equals the fresh probability. Continuity on the connected phase torus supplies a single fixed unitary with exactly that probability. The same argument covers randomized input states and readout settings independent of the box, with a bounded schedule. This concerns one binary report.

**One fixed spacing.** In this echo choose $U$ to be a unitary $`k`$th root of $A(\mathrm{diag}(1,e^{i\theta})\otimes I)$. Then $C(k,n)=\cos(n\theta)$, whose phase average vanishes for every $n\ge1$. Randomizing only the repetition count cannot guarantee separation for a fixed spacing.

**Worst case for the two-window test.** Let $D=p$ be prime. Define the shift $S|j\rangle=|j+1\bmod p\rangle$ and $Z_p|j\rangle=e^{2\pi i j/p}|j\rangle$. In the port $Z$ basis take diagonal blocks $S$ and $e^{2\pi i a/K} Z_p^h$, with $a,h$ uniform independent residues modulo $K,p$ respectively. These are choices of a *fixed* box before the test.

For odd $n$ the two port histories use the second block a different number of times, with difference one. Their relative phase contains $e^{\pm2\pi i ak/K}$ and averages to zero. For $n=2r$ the histories are powers of the two opposite orderings of $S^k,Z_p^{hk}$. Commuting them gives signal $\cos(2\pi h r k^2/p)$. Its $h$ average is the indicator of $p\mid r k^2$. Thus the ensemble mean is at most

$$
 \Pr[p\mid k]+\Pr[2p\mid n]\le \frac{3}{2p}.
$$

For a decreasing mass function, each multiple of $q$ carries at most $1/q$ of the mass of the length-$`q`$ block ending there. At least one fixed box has mean no larger than the ensemble average. Even arbitrarily long triangular windows cannot guarantee a signal of larger order along prime dimensions for this protocol. This does not bound other protocols.

**A biased initial bath.** At $D=2$, $K=L=12$, let $U$ cycle the three vectors $(+,0)\to(-,0)\to(-,1)\to(+,0)$ in the $X$ basis and fix $(+,1)$. Pulses add phases only. The chance that $3\mid kn$ is $57/121$, giving signal $-7/121$ from bath state $0$ and $+1$ from state $1$. A full-rank bath with weights $121/128,7/128$ gives exactly zero. The maximally mixed assumption in §1 cannot simply be erased.

## 5. Optional extension for an arbitrary initial state

One intermediate projective measurement, one sign of classical memory and a long randomized preamble suffice even for an initially correlated joint state. No second coherent qubit is used. The construction gives a deliberately loose polynomial upper bound.

First randomize the qubit by an independent uniform Pauli, ignoring which Pauli was applied. This realizes the Hilbert–Schmidt orthogonal projection $`\mathcal P(R)=I/2\otimes\mathrm{Tr}_{\rm port}R`$ on average. Draw $t$ uniformly from $0,\ldots,M-1$. Repeat a call followed by fresh Pauli randomization $t$ times. Measure $X$, store its sign, and continue on the *same* qubit with the echo schedule from §1, without the preparation. Report the product of measured signs. Independent dephasing and replacement again give zero since the first call of the echo erases the measured $X$ polarization.

Let $\omega_0=\mathcal P(\rho)$ for any initial state $\rho$, $\omega_{j+1}=\mathcal P(U\omega_jU^\dagger)$, and $\omega=M^{-1}\sum_{j=0}^{M-1}\omega_j$. Because there is no feedback from the discarded settings, $\omega$ is the averaged state just before the intermediate measurement. It commutes with $A$. Telescoping gives

```math
 \begin{aligned}
 \|U\omega U^\dagger-\omega\|_{\rm HS}^2
 &=2\mathrm{Tr}\big[\omega(\omega-\mathcal P(U\omega U^\dagger))\big]\\
 &=\frac{2}{M}\mathrm{Tr}[\omega(\omega_0-\omega_M)]\le 1/M.
 \end{aligned}
```

The final inequality uses $\omega_0\le I/2$ and positivity. Consequently $`\delta=\|U\omega U^\dagger-\omega\|_1\le\sqrt{d/M}`$. No rate of convergence to a unique bath state is assumed.

The signed state after measuring $A$ is $\omega A$ by summing the two projected states with opposite signs. Thus $C(k,n)=\mathrm{Tr}(\omega A A_n)$ is now the mean product of signs. For $i\ge0$,

```math
 \|V^i\omega V^{-i}-\omega\|_1 \le ik\delta
```

by telescoping, since $A\omega A=\omega$. For $`i<j`$, moving $V^i$ through the trace replaces $\mathrm{Tr}(\omega A_i A_j)$ by $C(k,j-i)$ with absolute error at most $ik\delta$. The average of $i$ over these pairs is $(L-2)/3$. The reverse pairs contribute the conjugates. Hence

$$
 \mathrm{Tr}(\omega Q^2)\le
 L+L(L-1)\left(\mathbb E_n C(k,n)+\frac{L-2}{3}k\delta\right).
$$

Likewise $\mathrm{Tr}(\omega QV)/L$ is within $(L-1)k\delta/2$ of $z_k=\mathrm{Tr}(\omega U^k)$. Both complex numbers have modulus at most one. Cauchy–Schwarz in the positive form $\langle B,C\rangle_\omega=\mathrm{Tr}(\omega B^\dagger C)$ now gives

$$
 \mathrm{Tr}(\omega Q^2)/L^2\ge
 |\mathrm{Tr}(\omega QV)/L|^2\ge |z_k|^2-(L-1)k\delta.
$$

The Gram argument of §2 in the same weighted form still has unit diagonal, rank at most $m$ and entries $z_{j-i}$. It needs no commutation of $\omega$ and $U$. Combining the estimates gives

$$
 \mathbb E C\ge b(d,K,L)-\frac{(4L-2)(K+1)}{9}\sqrt{\frac dM}.
$$

For $b>0$, choosing $M\ge 4d[(4L-2)(K+1)/(9b)]^2$ keeps at least half the signal bound. This costs up to $M-1$ additional calls, $M$ independent Pauli choices and the intermediate record. For $K=L=3d$ the sufficient preamble scales as $O(d^7)$. Even for $D=4$, rounding the stated sufficient window up to a power of two gives over a billion settings of the stopping time. This is an existence bound. There is no claim of experimental practicality or optimality.

## 6. Reproduction and context

Run **python echo.py** with NumPy. The report includes the two R379 families, generic and degenerate spectra, direct state evolution for selected schedules, Gram checks, exact rational sums for controls and the prime-dimension examples. The optional extension is tested on twelve small systems, including slow unitaries. The preamble average there is evaluated by repeated squaring on the bath superoperator, with Hermiticity and trace restored after floating-point roundoff. These are numerical checks of the paper argument. They contain no laboratory data.

The triangular weights come from counting the same differences as in the [Fejér kernel, p. 15](https://arxiv.org/pdf/1601.03978#page=15). Optical correlation echoes using a bit flip have experimental precedent in [Xu et al.](https://arxiv.org/abs/1005.4510). For pulse control in an explicit dephasing environment see [Addis et al.](https://arxiv.org/abs/1502.02528). The finite-dimensional guarantee here uses a specified closed unitary model. A measured revival by itself would not identify a unique microscopic mechanism.
