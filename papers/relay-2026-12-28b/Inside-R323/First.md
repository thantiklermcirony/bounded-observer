# How a switch can reveal an unknown energy

**Daniel John Murray · The Bounded Observer · R323 · Conditional mathematical result for review**

[Overview](README.md) · [General control criterion](Orbit.md) · [Calculation](first.py) · [Results](first.txt)

Imagine a switch between a reference device whose energy law is known and a second device whose law is unknown. Start on the reference side. Let the switch move during the experiment. At the end, measure the part of the energy that can already be priced. Whatever is missing must be accounted for on the other side. Repeating the experiment with different inputs gives linear equations for the entire unknown Hamiltonian.

The decisive condition is itself measurable. The states that arrive on the other side must cover every direction needed by those equations. For the specified switch, one fixed observation time and almost any one switch strength suffice in exact arithmetic. This is a statement about many repeated preparations at **one setting**. A small transfer probability can make the cost of estimating the equations prohibitive.

## 1. Apparatus and reconstruction

Work in a fixed finite $d$-dimensional sector. Set $\hbar=1$. A two-state actuator distinguishes a flat reference, labelled 0, from the device under test, labelled 1. The total Hamiltonian is constant during the experiment,

```math
 K=\begin{pmatrix}F&gI\\ gI&H\end{pmatrix}
 = M + |1\rangle\langle 1|\otimes H,\qquad
 M=\begin{pmatrix}F&gI\\gI&0\end{pmatrix}.
```

The two arms have a known common basis. $F$ is known, $H$ is an arbitrary unknown Hermitian matrix and $g$ is a calibrated real coupling. A simultaneous constant shift of $F,H$ chooses the energy origin. The offset of $H$ **relative to** $F$ is observable. No preparation in arm 1 or direct measurement of its energy is needed.

Prepare $|0\rangle\langle0|\otimes\rho_j$, let the entire device evolve to time $T>0$, and denote its state then by $\sigma_j$. Measure two quantities on repeated copies,

* the unnormalized output block $Y_j=\langle 1|\sigma_j|1\rangle$, including its trace, the chance of arrival
* the number $z_j=\mathrm{tr}(M\sigma_j)$, obtainable from the reference energy conditioned on arm 0 and weighted by its probability, plus $g$ times the mean of the switch Pauli $X$.

These observations need not commute. They may use separate trials. Pick $d^2$ pure inputs whose projectors span the Hermitian matrices over the reals. For example, use each basis vector and, for every $`j<k`$, the normalized sums $e_j+e_k$ and $e_j+i e_k$. Subtracting the diagonal parts isolates the two real coordinates of each off-diagonal entry.

**Energy identity.** Since $\exp(-iTK)$ conserves $K$ and the initial switch coherence vanishes,

```math
 \boxed{\operatorname{tr}(H Y_j)=\operatorname{tr}(F\rho_j)-z_j.}
 \tag{1}
```

This holds for every input. Using any real orthonormal basis $E_a$ of the Hermitian matrices under $\mathrm{tr}(AB)$, form the **observed** matrix and vector

```math
 L_{ja}=\operatorname{tr}(Y_j E_a),\qquad
 r_j=\operatorname{tr}(F\rho_j)-z_j .
```

If $L$ is invertible, then $`H=\sum_a (L^{-1}r)_a E_a`$. Thus two candidates giving these same readings must agree exactly. Even the time $T$ drops out of the reconstruction, provided the same constant generator governs every preparation. Accurate timing matters to the predicted response.

**When the equations suffice.** Set $U=e^{-iTK}$ and $B=U_{10}$. Then $Y_j=B\rho_j B^\dagger$. The measured matrix $L$ is invertible exactly when $B$ is. Indeed congruence by an invertible $B$ has the inverse congruence by $B^{-1}$. If $B$ is singular, every output lies in the same proper subspace. If $P_{ja}=\mathrm{tr}(\rho_j E_a)$, singular value decomposition gives

```math
 s_{\min}(L)\ge s_{\min}(P)\,s_{\min}(B)^2 .
```

Here $s_{\min}(B)^2$ is the least probability of arriving in arm 1 over all pure inputs. Singularity means the linear equations alone are insufficient to identify an unrestricted Hermitian matrix. Additional dynamical data or a smaller parameter family could still select an answer.

A single initial state can probe many directions if a fully controlled reference register is supplied. For instance, use $d^{-1/2}\sum_j |j\rangle|j\rangle$ on the system and an idle register, starting in arm 0. Conditioning on a register projection onto the complex conjugate of a chosen unit vector prepares that vector on the system with probability $1/d$. Since the register is idle this projection can be measured at the end. This trades state preparation for an entangled reference and repeated joint readouts.

## 2. Why almost any strength works

**Claim.** For each fixed pair $F,H$ and time $T>0$, the real values of $g$ for which $B$ is singular are isolated. In any nonempty open interval of strengths, a single draw from a density works with probability one for that device. No lower or upper bound on the unknown spectrum is required for this exact statement.

Write $A=(F+H)/2$, $D=(F-H)/2$ and $K_0=gX\otimes I+I\otimes A$. In the interaction picture $W(t)=e^{itK_0}e^{-itK}$,

```math
 W'=-i(Z_t\otimes D_t) W,\quad
 Z_t=e^{igtX}Ze^{-igtX},\quad D_t=e^{itA}D e^{-itA}.
```

For standard Pauli matrices, $Q_t=-e^{igtX}Y e^{-igtX}/(2g)$ has derivative $Z_t$. Integrate by parts, differentiating $D_t$ and $W$ once. In operator norm $`\|D'_t\|=\|[A,D]\|`$, $`\|W'\|\le\|D\|`$, $`\|W\|=1`$ and $`\|Q_t\|=1/(2|g|)`$. Thus for $g\ne0$,

```math
 \|U-e^{-iTK_0}\|
 \le \frac{2\|D\|+T(\|[A,D]\|+\|D\|^2)}{2|g|}
 =b_g .
```

The transfer block of $e^{-iTK_0}$ is $-i\sin(gT)e^{-iTA}$. In particular,

```math
 s_{\min}(B)\ge |\sin(gT)|-b_g.
```

Along $gT=(k+1/2)\pi$ with increasing positive integers $k$, this lower bound tends to one. The determinant of $B$ is entire in $g$ by its convergent matrix exponential series. It is therefore nonzero except at isolated zeros. Large drives are a proof device here. An interval of weak drives can be very badly conditioned.

**A menu fixed before the device is chosen.** A stronger quantifier is available. With the same $F,T$, almost every list of $d^2+1$ real strengths in an open interval contains at least one successful strength **for every** Hermitian $H$ simultaneously. This is a sufficient count with exact settings.

To see this let $h$ contain the $d^2$ real parameters of $H$ and put $f(h,g)=|\det B|^2$. At any failed point there is a first nonzero strength derivative of order $k\ge1$, since $f$ is real analytic and never identically zero in $g$ at fixed $h$. Its predecessor $\partial_g^{k-1}f$ vanishes and has nonzero strength derivative there. For $m$ failed settings, the $m$ predecessor equations, one per setting, have invertible diagonal Jacobian in the $m$ strengths. The implicit function theorem gives local graphs over $h$. Countably many derivative choices and charts suffice. When $m>d^2$, their projections into the $m$ strengths have Lebesgue measure zero by the dimension bound for smooth images. This argument follows the incidence method of R164 §3.1. It gives no rounding tolerance for a preselected list.

## 3. A certificate under uncertainty

Estimate $L,r$ by $\widehat L,\widehat r$ with spectral and Euclidean errors at most $\epsilon_L,\epsilon_r$. For any reported coefficient vector $\widehat h$, if $s_{\min}(\widehat L)>\epsilon_L$, then

```math
 \boxed{\|\widehat H-H\|_{\rm HS}
 \le
 \frac{\|\widehat L\widehat h-\widehat r\|_2+\epsilon_r+
       \epsilon_L\|\widehat h\|_2}
 {s_{\min}(\widehat L)-\epsilon_L}.}
```

Apply $L$ to $\widehat h-h$ and bound the three resulting terms. The denominator bounds $s_{\min}(L)$ from below. There is no unmeasured norm of $H$ on the right. The same radius bounds the error of the lowest eigenvalue by the Rayleigh principle. It certifies the sign of a calibrated energy change only if the interval, enlarged for uncertainty in the subtracted energy, excludes zero.

For an illustrative sampling bound, measure each of the $N_o=d^2(d^2+1)$ expectations separately, scaling $M$ by $`\lambda=\|F\|+|g|>0`$. Every outcome of the scaled observables and of $|1\rangle\langle1|\otimes E_a$ is in $[-1,1]$. With at least $2\eta^{-2}\log(2N_o/\alpha)$ independent trials per expectation, Hoeffding's inequality and a union bound put all errors within $\eta$ in scaled units with probability at least $1-\alpha$. Then $\epsilon_L=d^2\eta$ and $\epsilon_r=d\lambda\eta$ suffice by the Frobenius and Euclidean bounds. This assumes ideal repeated inputs, settings and readout, with the observable $M$ itself available for that bound. Additional systematic errors need separate allowances. A tiny singular value can make a nominal identification useless.

## 4. An exact failure if switch coherence is lost

Take $H_\pm=F\pm 2\delta I$ with $\delta>0$. The system undergoes the same $e^{-iTF}$ in either case and the switch evolves independently. With $\Omega=\sqrt{g^2+\delta^2}$ the probability of reaching arm 1 is

```math
 p=\frac{g^2}{\Omega^2}\sin^2(\Omega T).
```

Both output blocks on the diagonal are identical for the two choices, at **all** strengths and times, on every flat input. Even if $p>0$, a measurement restricted to those two blocks misses the sign. Energy conservation gives $g\langle X\rangle_\pm=\mp2\delta p$. Direct exponentiation gives identical imaginary off-diagonal entries in the two reduced switch states. Their trace distance for $g\ne0$ is therefore $2\delta p/|g|$, attained by measuring $X$ alone.

For any one prescribed $g$, choose an integer $k$ with $k\pi/T>|g|$ and put $\delta=\sqrt{(k\pi/T)^2-g^2}$. Then $p=0$ and the two complete unitaries agree up to an overall phase. Thus a particular strength cannot give a universal guarantee for unbounded $H$.

There is also a precision obstruction over a whole bounded interval of strengths. Set $\delta=k\pi/T$ instead. From $\Omega-\delta=g^2/(\Omega+\delta)$ and $|\sin x|\le |x|$,

```math
 p\le \frac{g^6 T^2}{4\delta^4},
 \qquad
 \frac{2\delta p}{|g|}\le
 \frac{|g|^5 T^2}{2\delta^3}.
```

As $k$ increases the two Hamiltonians separate without bound while even the optimum flat-input discrimination on a single trial tends uniformly to chance over bounded strengths. A common measurement restricted to whole ticks can still have an exact inverse and arbitrarily poor resolution.

## 5. Example and relation to earlier work

In the active one-particle plane of R322, take $F=\mathrm{diag}(-1,2)$ and $n=2m^2-1$. Candidate A has $H=F$. Candidate B adds off-diagonal entries $3\sqrt{n+1}/n$. At $T=2\pi n/3$, $gT=\pi/2$, the [calculation](first.py) recovers both Hamiltonians on this plane from four reference inputs per candidate. For $m=2$ the smallest arrival probabilities are 1 and about 0.01924. Subtracting the common homogeneous energy $-1-2/n$ gives $+2/7$ and $-1/7$. Identifying the plane's lowest eigenvalue with the full bond ground energy uses R322's separate sector analysis. The test requires a nonzero coupling throughout the tick. R322 excluded that experiment.

Energy conservation for Hamiltonian inference has substantial precedent, including [Li, Zou and Hsieh, Hamiltonian Tomography via Quantum Quench](https://arxiv.org/abs/1912.09492). The large-drive argument is a finite case of familiar strong-coupling averaging, as studied by [Burgarth, Facchi, Gramegna and Yuasa](https://arxiv.org/abs/2111.08961). [R164 §3](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R164/Profiles.md) treats calibrated controls using variable-time comparisons. The result here combines a known reference arm, motion during a fixed interval, a measurable rank criterion and a direct error test. No priority or experimental claim is made.

The switch participates in one conserved Hamiltonian. Preparing that switch, measuring its coherence, maintaining a clock, storing the results and resetting the apparatus remain physical tasks. The inference does not explain why these operations exist or select a unique Hamiltonian for nature.
