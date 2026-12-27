# What does the clock cost when the observer keeps the answers?

Daniel John Murray · Bounded Observer · R296 · 27 December 2026 UTC

[Guide](README.md) · [Relational clock](Grid.md) · [Calculation](clock.py) · [Output](clock.txt)

Four fresh preparations are to be inspected after $1,3/2,2,3$ ticks. Can one finite device keep the four answers, with no external switching between launch and completion?

**For a known signal, yes.** A device can implement the four tests on one autonomous run. A sharp count of completed answers at each half-tick costs at least seven distinguishable stages. The least occupied width of the entire device is $24\pi/7$ in tick units. At least $3/8$ of its prepared spectral weight lies outside every interval of width $2\pi$. Both bounds are sharp, with different clocks.

**For a continuously unknown signal, the coupling matters.** An always-on unknown qubit gap and otherwise fixed finite interactions cannot implement the earlier tests exactly at the final deadline. Even with controlled coefficients of the unknown gap, giving the correct marginal twice can fall short of retaining the first answer. Section 6 gives an exact obstruction for a record that survives one later check.

## 1. What counts as a clock

Use $K=H_{\rm total}T/\hbar$ for the entire apparatus, including the signal registers, observer and memory. Times are in units of $T$. Its half-tick is $V=e^{-iK/2}$. Start in a fixed density matrix $\rho$ of rank $r$ with support $D$. The occupied width $B$ is the distance from the least to the greatest eigenvalue of $K$ with positive weight in $\rho$. The full spectral width can only be larger.

A sharp stage means that one fixed measurement can identify it with certainty. Distinct required labels have orthogonal state supports. Indeed an effect accepting one state with certainty and rejecting another with certainty has eigenvalues one and zero respectively on their supports. The stages are specified on the uninspected orbit. An intervention at each half-tick is unnecessary.

Consider two different demands.

- **Five appointments.** At half-ticks $0,2,3,4,6$ the device has five distinct labels. Nothing is checked at $1,5$.
- **A growing log.** At half-ticks $0,1,2,3,4,5,6$ the count of available answers is respectively $0,0,1,2,3,3,4$. A zero answer can be distinguished from an unwritten answer using this count. The construction will also preserve written bits at the remaining inspection times.

For the lower bounds, the five appointments and a single extra distinction between stages $1$ and $6$ suffice for the second demand. If only a final string is available and no timed stage condition holds, neither bound follows.

### Missing lags

Whenever different labels occur at $i,j$, orthogonality gives $D\perp V^{j-i}D$. Pairwise positive differences among the five appointments include $1,2,3,4,6$. Distinguishing $1$ from $6$ adds $5$. Consequently the spaces $V^kD$, $`0\le k<N`$, are mutually orthogonal for $N=5$ or $7$ respectively, even where the count repeats. In particular the dimension is at least $Nr$, and

```math
 \mathrm{Tr}(\rho V^k)=0,\qquad 1\le k<N .
```

Nothing here assumes that the whole apparatus advances cyclically or that all its hidden states were sampled.

## 2. Sharp width and the equality case

For the odd values $N=5,7$,

$$
 B\ \ge\ 4\pi(N-1)/N .
$$

To see this, center the occupied spectrum at $c$ and put $x=\cos((E-c)/2)$ for a spectral draw $E$ from $\rho$. The first $N-1$ Chebyshev moments vanish by the missing lags. Thus every polynomial in $x$ of degree at most $N-1$ has the same expectation as on $x=\cos(2\pi j/N)$ for uniform $j=0,\ldots,N-1$. This follows by expanding in $T_k(\cos u)=\cos(ku)$.

Assume $B\le4\pi(N-1)/N$. The support lies in $[a,1]$ with $a=\cos((N-1)\pi/N)$. The polynomial

$$
 (1-x)(x-a)\prod_{j=1}^{(N-3)/2}
       \big(x-\cos(2\pi j/N)\big)^2
$$

is nonnegative there and has expectation zero by the uniform comparison. All weight lies at its roots. The centered phases $(E-c)/2$ therefore belong to the $N$ equally spaced values $2\pi j/N$, $|j|\le(N-1)/2$. Inverting their finite Fourier transform gives probability $1/N$ at each, since every nonconstant Fourier coefficient is zero. Both ends are required. A narrower width is impossible.

Hence the respective minima are $16\pi/5$ and $24\pi/7$. In either equality case, each occupied energy eigenspace has dimension at least $r$. Apply the same argument to each unit vector in $D$ using the common center. The projection into each energy eigenspace multiplies every norm on $D$ by $1/\sqrt N$, so is injective there.

This is an orthogonal evolution bound of the kind studied by [Margolus](https://arxiv.org/abs/2111.00297). The specific stage requirements determine which consecutive lags must vanish.

## 3. Spectral weight without a width assumption

For a growing log and any center $c$, use $x=\cos((E-c)/2)$ again. The event $|E-c|\le\pi$ implies $x\ge0$. The converse can fail if the spectrum wraps. We only need the implication.

Write $b=1/\sqrt2$. Let $Q$ be the polynomial of degree at most six interpolating the indicator of $x\ge0$ on $-1,-b,0,b,1$, with zero derivative at $\pm b$. These seven conditions determine it uniquely because a homogeneous solution would have seven zeros counting multiplicity. On $[-1,1]$ it majorizes the indicator. Here is a sign check.

The derivative has the two prescribed roots and one root in each of $(-1,-b),(0,b),(b,1)$ by Rolle's theorem. These exhaust its degree, so each is simple. On $(-b,0)$ it is positive since the values rise from zero to one. Following the alternating signs shows a nonnegative hump on $[-1,-b]$ and two humps above one on $[0,b]$ and $[b,1]$. The endpoint at zero is included.

The first six moments again agree with uniform phases, now using eight equally spaced phases. Five of the eight have nonnegative cosine and every cosine is an interpolation node. Therefore

$$
 \Pr(|E-c|\le\pi)\le\Pr(x\ge0)\le\mathbb E Q(x)=5/8 .
$$

The eight-stage clock below attains $5/8$ in one closed interval. At the minimum width, seven equally weighted levels spaced by $4\pi/7$ allow at most four in such an interval, giving the stronger outside fraction $3/7$ there.

These total-apparatus bounds hold even if the signal never changes. A bound on energy weight from four missing signal returns answers a separate question.

## 4. One implementation for the three clock sizes

Let $K_{\rm sig}$ be a specified finite signal generator on $d$ levels. Start four registers independently in the same state $\rho_{\rm sig}$ supported on the return projector $P$. Supply a clean bit for each. We want the probabilities

```math
 p_j=\mathrm{Tr}\!\left(P e^{-ijK_{\rm sig}/2}
 \rho_{\rm sig} e^{ijK_{\rm sig}/2}\right),\qquad j\in J=\{2,3,4,6\}.
```

One signal repeatedly measured would in general be disturbed. Here each register receives exactly one return test. This replaces random delay selection by four prepared copies. Independence, the common dynamics and the copy interaction are supplied assumptions.

Let $U=e^{-iK_{\rm sig}/2}$ and $C_P=P\otimes X+(I-P)\otimes I$ where $X$ flips a bit. For a logical stage $n$ define the cumulative unitary on data and bits

```math
 D_n=\bigotimes_{j\in J}
   \left[C_P^{\mathbf{1}_{n\ge j}}
       (U^{\min(n,j)}\otimes I)\right] .
```

Each completed pair is left alone in subsequent prefixes. Let $S$ advance a cyclic label by one on $N$ levels. In the Fourier basis with components $e^{2\pi ikl/N}/\sqrt N$ at position $k$, choose $K_c$ with eigenvalues

$$
 E_l=4\pi l/N,\qquad
 -\lfloor(N-1)/2\rfloor\le l\le\lfloor N/2\rfloor .
$$

Thus $e^{-iK_c/2}=S$. Use the stage assignment $a(k)=k$ for $N=7,8$, with $D_7=D_6$ on the eight-stage clock. Define

$$
 W=\sum_{k=0}^{N-1}|k\rangle\langle k|\otimes D_{a(k)},\qquad
 K=W(K_c\otimes I)W^\dagger .
$$

Starting from label zero, the exact state vector at half-tick $n$ is $|n\bmod N\rangle D_{a(n\bmod N)}|\psi\rangle$ for any initial data vector $\psi$. The density-matrix statement follows by linearity. The label alone supplies the count. At stage six all four bits have the product Bernoulli law with probabilities $p_j$. Between designated stages the unitary on the occupied label is $D_{a(n'\bmod N)}D_{a(n\bmod N)}^\dagger$. It acts identically on previously completed pairs, including after projection onto an earlier recorded answer. Re-reading a written bit at a later designated appointment therefore agrees with certainty through stage six. On the five-label schedule below, half-tick five is outside those appointments and temporarily resets the log.

Every preparation at label zero has uniform occupied clock energies, since $D_0=I$. Seven labels attain $24\pi/7$. Eight labels give width $7\pi/2$, with the five energies $l=-2,\ldots,2$ inside $[-\pi,\pi]$. The data, bits and clock together use $16Nd^4$ dimensions. This is a sufficient size, not a minimum for the entire computation.

**Why five appointments are weaker.** For $N=5$ use the same formulas with the stage list $a=(0,6,2,3,4)$. At half-ticks $0,2,3,4,6$ every designated prefix is correct. Yet half-tick one already shows a complete log and half-tick five returns to blank. This attains the smaller width and fails the growing-log condition.

These finite clocks undo their computation on wraparound. Their records are guaranteed at the stated times, with no claim of indefinite storage or stability between inspections. The static generator may couple distant labels and contains products of the prescribed operations and their inverses. This is a compiled implementation, in the tradition of Hamiltonian clock programs such as [de Falco and Tamascelli](https://arxiv.org/abs/quant-ph/0504024). It gives no procedure for obtaining these interactions from an unknown forward evolution.

## 5. A stationary device can give the same conditional reports

A joint history vector can encode every conditional data and pointer state above,

$$
 |\Omega\rangle=W\left(N^{-1/2}\sum_k|k\rangle\otimes|\psi\rangle\right).
$$

Choose instead the static generator

$$
 K_{\rm stat}=\epsilon W\big[(2I-S-S^\dagger)\otimes I\big]W^\dagger,
 \qquad\epsilon>0 .
$$

The vector has eigenvalue zero. Its occupied width is zero and even the full width is at most $4\epsilon$. Conditional on label $k$, its data and bits are exactly $D_{a(k)}|\psi\rangle$. This remains true if the four specified returns vanish. For example choose a uniform pure superposition of five signal energies $4\pi l/5$ for $l=-2,-1,0,1,2$, and take its own ray as $P$. None of the four half-tick numbers is divisible by five, so all four amplitudes vanish.

The stationary state has a uniform label and no verified launch from label zero. Measuring its clock can change it. Conditional data alone do not establish that the total apparatus evolved from a blank state through these stages. Conversely, a genuinely advancing seven-stage apparatus can carry four always-positive returns for $K_{\rm sig}=0$ while its total width is $24\pi/7$.

For conditional time and records compare [Giovannetti, Lloyd and Maccone](https://arxiv.org/abs/1504.04215). The distinction here is between conditioning on one label in an existing history and verifying the physical-time motion of the total system.

## 6. An unknown gap changes the problem

Can a single finite apparatus do this for every signal in an open interval of possible frequencies? Consider just the qubit $K_{\rm sig}(z)=z|1\rangle\langle1|$, prepared and tested on $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Its return probability at time $\tau$ is

$$
 p_\tau(z)=\frac{1+\cos(\tau z)}2 .
$$

Supply a fixed finite initial state independent of $z$, fixed output observables, and one static generator

$$
 K(z)=zA+C,\qquad U_t(z)=e^{-itK(z)}
$$

with arbitrary fixed Hermitian matrices $A,C$. The clock and all controls are included. Any mixed preparation can be purified with identity dynamics on the reference. Write its unit vector as $\psi$. We allow exact questions on the whole device. To require an unknown gap means that the **same** choices work at every $z$ in some open real interval.

Three restrictions follow.

1. An output effect commuting with $A$ cannot report $p_\tau(z)$ exactly at any fixed positive deadline for $\tau>0$.
2. For the usual additive drift on any number of always-present qubits, even an arbitrary final effect at time three cannot report any of the three earlier probabilities exactly.
3. Even allowing arbitrary slopes in $A$ and output observables that do not commute with $A$, an exact return bit for $\tau>0$ cannot survive a second physical inspection with certainty. Here the first inspection is an ideal binary projective reading, with the projected state returned and no external feedback.

These are exact claims for a continuous family. One successful calibration at a particular frequency or an approximate measurement on a bounded interval is a different demand.

### A finite frequency calculation

Let $A=\sum_a aP_a$, and put $C_0=\sum_a P_a C P_a$. At each fixed $t>0$,

$$
 U_t(z)=e^{-itzA}e^{-itC_0}+O(1/|z|)
 \qquad (|z|\longrightarrow\infty)
$$

in operator norm. This is the finite Hamiltonian strong-coupling limit, treated more generally by [Burgarth and colleagues](https://arxiv.org/abs/1807.02036).

For a direct proof set $Y_t=e^{itzA}U_t$. Its generator is $C_0+D_t$ where

$$
 D_t=\sum_{a\ne b}e^{itz(a-b)}P_a C P_b .
$$

The primitive $`\int_0^t D_s\,ds`$ has norm at most $`2\sum_{a\ne b}\|P_a C P_b\|/(|z||a-b|)`$. Write the difference $Y_t-e^{-itC_0}$ as the integral of $-i e^{-i(t-s)C_0}D_sY_s$. Integrating by parts gives at most this primitive bound times $`1+t(\|C_0\|+\|C\|)`$, because $`\|Y'_s\|\le\|C\|`$.

Matrix entries, expectations and joint probabilities here are real analytic in $z$. This follows from the convergent matrix exponential series with the adjoint written using the positive sign of time. Any exact equality on an open interval extends to all real $z$. We use large $z$ only as a mathematical test of that equality. Also, a finite trigonometric sum tending to zero as $z\to+\infty$ vanishes identically. Average against each opposite frequency over $[0,L]$ and take $L\to\infty$ to isolate its coefficient. Both statements apply entry by entry to vectors.

At deadline $t$ the expectation of a fixed effect $M$ therefore differs by $O(1/|z|)$ from a trigonometric sum with frequencies $t(a-b)$. If $[M,A]=0$ only its constant term remains. Such a pointer is called neutral here. This proves restriction 1. For an ordinary independent memory and a drift acting only on the signals, every memory effect is neutral.

If $A$ is the sum of $|1\rangle\langle1|$ on any number of qubits tensored with identity elsewhere, its eigenvalue differences are integers. At $t=3$ the available frequencies are multiples of three. None is $1,3/2,2$. This proves restriction 2 by the same trigonometric argument, even if the observer can inspect the signals as well as the memory. A clock-driven interaction independent of $z$ is already included in $C$.

### Controlled coupling can reproduce a marginal

If the hardware can multiply the unknown drift itself by a chosen coefficient and conjugate it by a known joint gate, the last argument changes. For $P=|+\rangle\langle+|$ and a pointer initialized to zero, let $B=P\otimes I+(I-P)\otimes X$. The generator

```math
 K(z)=\frac{\tau}{3}z\,B\big(|1\rangle\langle1|\otimes I\big)B^\dagger
```

fixes the desired effective elapsed time at deadline three. In fact $B$ fixes the initial state $|+\rangle|0\rangle$, and the final $B$ writes zero on return and one otherwise. The pointer sign $I\otimes Z$ then has mean $\cos(\tau z)$. It does not commute with the supplied coefficient of $z$. Four such independent terms on separate qubit pairs give all four probabilities at the deadline. This is a different physical access assumption from adding a known interaction to a bare unknown drift. No record at the earlier physical times has been demonstrated.

### Even two correct answers can fail the retention test

Take two distinct fixed inspection times $`0<t<s`$. Allow even different binary projective questions at these times, with sign observables $R_t,R_s$ satisfying $R_v^\dagger=R_v$ and $R_v^2=I$. Define their Heisenberg vectors

```math
 g_v(z)=U_v(z)^\dagger R_v U_v(z)\psi,\qquad v\in\{t,s\}.
```

The probability of disagreement when both are actually inspected is

```math
 d(z)=\frac14\|g_t(z)-g_s(z)\|^2 .
```

Indeed, with $P,Q$ the Heisenberg positive projectors, the two disagreeing branch weights are $`\|(I-Q)P\psi\|^2`$ and $`\|Q(I-P)\psi\|^2`$. These vectors are orthogonal and their difference is $(P-Q)\psi$.

Suppose the first answer has mean sign $\cos(\tau z)$ for $\tau>0$ and $d(z)=0$ on an open interval. By analyticity these statements hold for all real $z$. Replace each $g_v$ by its asymptotic expression

$$
 h_v(z)=e^{ivzA}L_v e^{-ivzA}\psi,\qquad
 L_v=e^{ivC_0}R_v e^{-ivC_0}.
$$

The error is $O(1/|z|)$. Both $h_v$ are finite trigonometric sums. Their difference tends to zero, so they are exactly one function $h$. Likewise $\langle\psi,h(z)\rangle=\cos(\tau z)$ identically. Since $h$ has norm one, $h(0)=\psi$. Differentiating $`\|h(z)-\psi\|^2=2-2\cos(\tau z)`$ twice at zero gives

```math
 \|h'(0)\|^2=\tau^2>0 .
```

On the other hand, differentiating the formula for $h_v$ at zero yields

$$
 A\psi+\frac{i}{v}h'(0)=L_v A\psi .
$$

The right side has norm $`\|A\psi\|`$ by unitarity. The real polynomial $`\|A\psi+i y h'(0)\|^2-\|A\psi\|^2`$ has degree at most two and roots $0,1/t,1/s$. Its quadratic coefficient must vanish. This contradicts $\tau>0$ and proves restriction 3.

The first two restrictions concerned final means. This third result tests whether a single answer persists under the actual two-time reading rule. It does not grant an independent recorder outside the finite device, an outcome-dependent update beyond the stated projection, or time-varying control pulses.

### A concrete failure with correct marginals

Use the seven-label clock above, independent of two qubits in $|+\rangle|+\rangle$ with gaps $z$ and $z/3$. At label two inspect $X$ on the first qubit and at label six inspect $X$ on the second. One fixed binary observable can make this selection using the clock label, with identity on the remaining labels. Both mean signs at times one and three are $\cos z$. The actual answers are independent, so their disagreement probability is $\sin^2(z)/2$. It reaches one half even though every individual probability is correct.

## 7. What the comparison settles

The [calculation](clock.py) propagates the three finite clocks, checks all sixteen bit patterns at each stage, repeats earlier projections at completion, tests the stationary construction and checks the frequency examples. It uses an eigendecomposition of the clock and the exact factorization of the data operations. The floating-point checks illustrate the algebra. They do not certify a physical device.

A known generator can be compiled into a single Hamiltonian with a sharp growing log. On the unknown-gap family, that compilation generally changes the couplings nonlinearly with the gap. It cannot be claimed as a fixed affine instrument. A terminal report, a set of conditional histories and a bit that remains readable after writing make different physical demands. An experiment must say which it has actually verified.
