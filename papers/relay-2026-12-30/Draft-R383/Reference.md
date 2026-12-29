# How much bandwidth does an internal clock need?

**Daniel John Murray · Bounded Observer · R383 · Mathematical research draft**

[Finite calculations](reference.py) · [Replay output](reference.txt)

Two systems have exactly the same free evolution after one interval. An apparatus coupled throughout that interval can still tell them apart. What resource makes that possible?

A common interaction that preserves the uncoupled energy for both alternatives writes no information. At the least commutator budget permitting arbitrarily accurate discrimination in one return, finite bandwidth forces an error. We derive matching upper and lower powers. The best error at that budget scales as inverse bandwidth to the fourth power. With surplus coupling, even a stationary input and two qubits suffice for a perfect temporary record. The full Hamiltonian conserves its own energy throughout.

## 1. The physical question

Use finite-dimensional spaces, $\hbar=1$, and a common split into the hidden system and everything the observer can read. The alternatives have Hamiltonians

$$
 G_j=H_j\otimes I+I\otimes K,\qquad L_j=G_j+V,\qquad j=0,1.
$$

The coupling $V$, apparatus generator $K$ and initial joint state $\rho$ are identical under both hypotheses. Include any internal clock, memory, battery and controls in the apparatus. There is no externally switched gate during the run. At elapsed time $t$ the output is
$`\tau_j(t)=\mathrm{Tr}_{S}(e^{-itL_j}\rho e^{itL_j})`$. Distinguishability is $`D(t)=\|\tau_0(t)-\tau_1(t)\|_1/2`$. A decision with both errors at most $\epsilon$ requires $D\ge1-2\epsilon$, by taking the difference of the probabilities of one outcome. The positive spectral subspace of $\tau_0-\tau_1$ attains the maximal probability difference.

Write $w(A)=\lambda_{\max}(A)-\lambda_{\min}(A)$ for spectral width. Without subscripts the norm is the operator norm. Use upper budgets

```math
 \sum_j\|[G_j,V]\|\le C,\qquad \max_j w(G_j)\le\Omega .
```

$C$ bounds how fast the coupling can change in the two free frames together. It has units of inverse time squared. It bounds the sum of absolute rates of change of the bare energies, without specifying the work actually spent. $\Omega$ counts bare bandwidth including inaccessible degrees of freedom.

A **common free return** at $P>0$ means $e^{-iPH_0}$ and $e^{-iPH_1}$ agree up to a phase. Thus a tester limited to queries of these free channels at multiples of $P$ gets no contrast. The chains in R382 supply examples. Continuous interaction changes the question.

## 2. The obstruction and its quantitative form

At all times and, more strongly, at a common free return,

$$
 \arcsin D(t)\le Ct^2/2,\qquad
 \arcsin D(P)\le CP^2/4. \tag{1}
$$

With $\Omega P\ge2$ the latter improves to

$$
 \boxed{\displaystyle\arcsin D(P)\le CP^2/4-C/(8\Omega^2).} \tag{2}
$$

One may enlarge an upper bandwidth budget to $2/P$ if needed. Each right side can also be capped at $\pi/2$. If both $[G_j,V]=0$, even a highly coherent battery or entangled common input cannot help. Indeed the propagator factors as $e^{-itG_j}e^{-itV}$ and the free hidden rotation disappears on tracing it out. Simultaneous conservation of the **uncoupled** energy by the same interaction is stronger than conservation of $L_j$.

### Proof

In the interaction pictures the states evolve with $V_j(s)=e^{isG_j}Ve^{-isG_j}$. The outer hidden rotation traces away and the outer apparatus rotation is common. For $W(s)=V_0(s)-V_1(s)$,

```math
 \arcsin D(t)\le \int_0^t\|W(s)\|\,ds .
```

Purify the common input and evolve it with the relative unitary $U_0(s)^\dagger U_1(s)$ of the two interaction pictures. The derivative of the resulting unit vector has norm at most $`\|W(s)\|`$. The angle $\arccos|\langle\psi(0)|\psi(t)\rangle|$ is at most the length of this curve, since the real unit-sphere angle already bounds it. The joint pure-state trace distance is the sine of that angle. Restricting the available measurements cannot increase this distance.

Now $W(0)=0$ and $`\|W'\|\le C`$. At a common free return $W(P)=0$ too. The graph of $`\|W(s)\|`$ lies under $C\min(s,P-s)$. Integration proves (1).

Finite bandwidth rounds the top. In fact $`\|W''\|\le\Omega C`$ because $`\|[G,A]\|\le w(G)\|A\|`$ after subtracting the spectral midpoint of $G$. Put $b=P/2$ and $h=1/\Omega$. Choose a unit vector and a sign so that the corresponding signed expectation $q$ of $W$ equals $`\|W(b)\|`$ at $b$. Averaging the Taylor bounds at $b\pm h$ gives

```math
 \|W(b)\|\le \tfrac12(q(b+h)+q(b-h))+\tfrac12\Omega C h^2
 \le Cb-C/(2\Omega).
```

The difference between the triangular ceiling and the norm is nonnegative and $2C$-Lipschitz. Its integral is at least the area of the smaller triangle of height $C/(2\Omega)$ and half-width $1/(4\Omega)$, which is $C/(8\Omega^2)$. This proves (2), with $C=0$ immediate.

### Reading the threshold

Let $A=CP^2/4$. For $A<\pi/2$, even unlimited bandwidth leaves at least one error at or above $(1-\sin A)/2$. Section 3 reaches this limiting value for both errors. At $A=\pi/2$, a common upper error $\epsilon<1/2$ must obey

$$
 2\arcsin\sqrt\epsilon\ \ge\ \frac{\pi}{4(\Omega P)^2},
 \qquad \Omega P\ge\sqrt{\frac{\pi}{8\arcsin\sqrt\epsilon}}. \tag{3}
$$

The best worst-case error at this budget is at least of order $(\Omega P)^{-4}$. No finite apparatus reaches zero. Changing the budget changes the claim. Additional free periods can help. For integer $k$, applying the area argument in each free interval gives at most $k$ times the right side of (2) for the angle at $kP$.

Replacing $K$ by any common Hermitian $K'$ in the **cost calculation** conjugates $W(s)$ by a common apparatus unitary and leaves its norm unchanged. The length bound for the true dynamics therefore also holds with the resulting pair of cost bounds. This does not change the physical Hamiltonian. It prevents an irrelevant fast reference from disguising a weak coupling. In (2) use $C$ and $\Omega$ from the same choice.

## 3. A finite clock that attains the bandwidth exponent

For any $`0<A\le\pi/2`$, fix $c=2A/P^2$ and $C=2c$. Choose integer $m\ge2$, dimension $d=3m$ and frequencies in the two hidden systems

$$
 H_+|j\rangle=\frac{\pi(j-1)}P|j\rangle,\qquad
 H_-|j\rangle=\frac{\pi(d-j)}P|j\rangle,\qquad j=1,\ldots,d.
$$

The free channels agree at $P$ because the phases differ by a common sign. The alternatives move a packet in opposite directions. The apparatus is a single qubit with $K=0$, starting at $|+x\rangle$. The same hidden packet is supplied in both cases. Its nonzero entries are

$$
 a_{m+j}=\sqrt{\frac{8}{3(m+1)}}\sin^2\frac{\pi j}{m+1},\qquad 1\le j\le m.
$$

The sum of fourth powers of sines gives normalization. The initial mean bare energy is $\Omega/2$ in either case, with $\Omega=\pi(d-1)/P$. This is a prepared resource. No generation from equilibrium is claimed.

On the circle $[-P,P)$ use Fourier modes $e^{i\pi jx/P}$ with measure $dx/(2P)$. Let $\Pi$ project onto modes $1,\ldots,d$. Define a periodic triangle by $F(x)=x$ for $|x|\le P/2$, and $F(x)=\mathrm{sgn}(x)(P-|x|)$ for $P/2\le|x|\le P$. Use the fixed coupling

$$
 V=c(\Pi F\Pi)\otimes Z.
$$

Here $F$ denotes multiplication. Equivalently the hidden matrix element at difference $k\ne0$ is $-2iP\sin(\pi k/2)/(\pi^2 k^2)$ before the factor $c$, and the diagonal vanishes. Conjugation by the free evolutions translates $F$ to $F(x\pm s)$ before compression. Since the slope has magnitude at most one, $`\|[G_\pm,V]\|\le c`$. The total cost is within budget, and $`\|V\|\le cP/2`$ independent of $m$. The circle parametrizes a finite matrix. No physical spatial continuum or local geometry is inferred. This coupling is dense in the energy basis.

If the packet were exactly at zero, the pointer rotation would be $e^{\mp iAZ/2}$ at $P$ because $\int_0^P F(s)ds=P^2/4$. Measuring $Y$ would give signed mean $\sin A$ in each case.

### The finite error

Put

```math
 \mu=\frac{P^2}{\sqrt3}\sin^2\!\frac{\pi}{m+1},
 \qquad E_m=c\mu(1+c\pi P^2/2)+\frac{2c^2 P^4}{\pi^2m^2}.
```

In the interaction picture the final joint vector differs in norm from the initial packet times the ideal pointer by at most $E_m$. Hence the distance from the ideal pointer outcome distribution is at most $E_m$. At $A=\pi/2$ the ideal outcomes are deterministic. Projection onto the wrong outcome gives **each error at most $E_m^2$**, of order $m^{-4}$. With (3), the least required bandwidth at the critical budget is of order $\epsilon^{-1/4}/P$. The infimum here allows arbitrary finite hidden systems and apparatus splits satisfying the hypotheses. This is no lower bound on the dimension of every clock or on the resources needed to identify a particular chain.

| Hidden dimension | Larger wrong probability in the model | Conservative ceiling, rounded up |
|---:|---:|---:|
| 48 | $6.013\times10^{-4}$ | 0.138 |
| 96 | $4.339\times10^{-5}$ | 0.00985 |
| 192 | $2.915\times10^{-6}$ | 0.000657 |
| 288 | $5.901\times10^{-7}$ | 0.000133 |

A finite reading window is possible. At $P+u$ with $|u|\le P/2$, each critical error is at most

$$
 \left(E_m+c|u|\sqrt\mu+cu^2/2\right)^2 . \tag{4}
$$

Starting with the ideal vector at $P$, the deviation from the ideal changing phase in the additional interval is at most $`c|u|\|x a\|\le c|u|\sqrt\mu`$, also for backwards propagation. The ideal phase moves by magnitude $cu^2/2$. Unitarity carries the old error unchanged. One still needs access to the record within the specified interval. Persistence beyond that window is open.

### Proof of the finite error

The packet satisfies $`\|x^2a\|\le\mu`$. Indeed $|x|\le(P/2)|e^{i\pi x/P}-1|$, and multiplying by $2-2\cos(\pi x/P)$ takes the second difference of the Fourier coefficients. Its norm is
$4\sqrt{m/[3(m+1)]}\sin^2(\pi/(m+1))$. To check, the $m$ interior differences before normalization are $-2\sin^2(\pi/(m+1))\cos(2\pi j/(m+1))$. Include the two outside differences $-\sin^2(\pi/(m+1))$ and sum squares.

Factor out the ideal pointer rotation, which commutes with all remaining interactions. Write $f_s(x)=F(x\pm s)-F(\pm s)$, $g_s=f_s a$ and $D_s=c\Pi f_s\Pi\otimes Z$. The new Hamiltonian is $D_s$. The first time integral acting on the packet has norm at most $c\mu$, since $F(x+P)=-F(x)$ and

```math
 \int_0^P f_s(x)\,ds=\mp2\int_0^x F(y)\,dy,\qquad
 \left|2\int_0^x F(y)\,dy\right|\le x^2.
```

The cancellation here matters. Integrating the norm first would lose a power of bandwidth.

For the remaining error, iterate the integral equation once, leaving the exact unitary after the later insertion. If $b$ is a unit pointer vector, its norm is bounded by

```math
 \int_0^P dt\int_0^t ds\,\|D_tD_s(a\otimes b)\|
 \le c^2 P\int_0^P \|x\Pi g_s\|\,ds,
```

since $|f_t(x)|\le |x|$. Controlling the projection is essential. Put $U=e^{i\pi x/P}$. Then

```math
 \|x\Pi g_s\|\le \tfrac P2(\|(U-I)g_s\|+\|[U,\Pi]g_s\|)
 \le \tfrac{\pi}{2}\mu+\tfrac P2\sqrt{|\widehat g_s(0)|^2+|\widehat g_s(d)|^2}.
```

In the last bound $`\|(U-I)g_s\|\le (\pi/P)\|x^2a\|`$, and multiplication by $U$ shifts the Fourier series by one place. The commutator sees just the two boundary coefficients. Both boundary indices are at least $m$ modes away from the packet's support. For $k=0,d$, the subtracted scalar in $f_s$ contributes nothing to the coefficient. Parseval over a full translation period and the displayed Fourier coefficients of $F$ give

```math
 \int_0^P |\widehat g_s(k)|^2\,ds
 \le 2P\sum_j |a_j|^2|\widehat F(k-j)|^2
 \le 2P\left(\frac{2P}{\pi^2m^2}\right)^2.
```

Cauchy-Schwarz in $s$ bounds the integral of $`\|x\Pi g_s\|`$ by $\pi P\mu/2+2P^3/(\pi^2m^2)$. Substituting and adding the first integral gives $E_m$. At fixed $A$ the angle also approaches its ceiling at order $m^{-2}$. For small $E_m$, each vector differs from its ideal in real unit-sphere angle by at most $2\arcsin(E_m/2)$. Projecting onto the correct outcome therefore makes the success amplitude at least $\cos(\pi/4-A/2+2\arcsin(E_m/2))$ whenever the argument lies in $[0,\pi/2]$. This gives $\arcsin D(P)\ge A-4\arcsin(E_m/2)$ when the right side is positive.

## 4. Starting without a moving packet

Suppose the input is $\rho=\sigma\otimes\tau$ with $[\sigma,H_0]=[\sigma,H_1]=0$. The apparatus state is arbitrary. Write $B=H_1-H_0$, $\Delta=w(B)$ and $g=w(V)/2$. Then

$$
 D(t)\le \Delta g^2t^3/3,\qquad
 D(t)\le \Delta g^2t^3/12+
 \frac{w(L_0)^4+w(L_1)^4}{48}t^4. \tag{5}
$$

The leading coefficient in the second bound is sharp. This restriction concerns the supply of an initial stationary hidden state. No assumption of thermal equilibrium for the coupled dynamics has been made.

**All-time bound.** Let $\mathcal U_j(t)$ and $\mathcal F_j(t)$ denote conjugation by the full and free propagators. Duhamel's formula for the state difference gives an integral with integrand $\mathcal U_1(t-s)(-i[B\otimes I,\mathcal U_0(s)\rho])$. After tracing the system, one can replace the first propagator by $\mathcal U_1-\mathcal F_1$ because partial trace kills a hidden commutator followed by free evolution. Likewise replace $\mathcal U_0$ by $\mathcal U_0-\mathcal F_0$ because the freely evolved state still commutes with $B\otimes I$. Each difference has trace-norm operator bound $2g$ times its duration by Duhamel. The commutator costs $\Delta$. Dividing by two and integrating gives the first bound.

**Short-time coefficient.** The first two reduced Taylor coefficients agree. At third order, terms with the difference as the last commutator disappear under partial trace, and those with it acting first vanish by stationarity. With the difference in the middle, the free part of the first or last commutator likewise contributes zero. The remaining nested term, apart from the factor $i$, is

```math
 \mathrm{Tr}_{S}[V,[B\otimes I,[V,\rho]]]=[M,\tau].
```

Diagonalize $B,\sigma$ together, with eigenvalues $b_a,p_a$. Expanding into blocks gives
$M=\sum_{a,b}p_a(b_b-b_a)V_{ab}V_{ba}$. The two middle terms containing $V_{ab}\tau V_{ba}$ cancel. Center $V$ by its spectral midpoint. Since $\sum_bV_{ab}V_{ba}\le g^2 I$ and $\bar b=\sum p_a b_a$,
$$
 g^2(\min b_a-\bar b)I\le M\le g^2(\max b_a-\bar b)I.
$$
Thus $`\|[M,\tau]\|_1\le w(M)\le g^2\Delta`$. Include the Taylor factorial and trace-distance factor. The fourth derivative of each joint density matrix has trace norm at most $w(L_j)^4$ by four commutators. Taylor's remainder gives the second bound.

## 5. Two qubits write an exact bit and later erase it

Set $P=4\pi$, $H_j=\mathrm{diag}(0,\omega_j)$ with $\omega_0=1/4$, $\omega_1=7/4$, and $K=0$. These are two endpoint frequencies from the $n=2$ example in R382. This example uses just two gaps and does not implement the complete R382 chains or match their static gains. Start with the common hidden ground state and a blank pointer, $|0\rangle|0\rangle$. Use
$$
 V=(gX-I/8)\otimes|-x\rangle\langle-x|,\qquad g=\sqrt{15}/8.
$$

The inactive $+x$ branch has the same hidden propagator $Z$ under either hypothesis at $P$. The active branch has energy midpoint $\omega_j/2-1/8$, equal to 0 or $3/4$. Its traceless part has norm $\sqrt{g^2+\omega_j^2/4}$, equal to $1/2$ or 1. Thus the active propagator at $P$ is $I$ or $-I$ respectively. Recombining the pointer components gives exactly $|0\rangle$ or $|1\rangle$. At $2P$ both complete propagators are the identity. The record has disappeared.

The initial state is stationary for both uncoupled generators. For this example $M=\Delta g^2|-x\rangle\langle-x|$ and $\tau=|0\rangle\langle0|$, so $`\|[M,\tau]\|_1=\Delta g^2`$. The leading cubic coefficient in (5) is attained. The commutator budget $C=(\omega_0+\omega_1)g$ is far above the threshold $2\pi/P^2$. Preparing the initial state while the coupling is present costs a resource. It is not stationary for the full Hamiltonians. The exact bit needs a read at the right stage, and cannot be read arbitrarily late.

## 6. What a finite observer has gained

If every possible world rescales the entire Hamiltonian together, elapsed times in these formulas rescale inversely. The dimensionless products $CP^2$ and $\Omega P$ stay fixed. No absolute rate has been inferred. Here the hidden system and its fixed coupling furnish different references. The packets show how a return that is silent in free snapshots can leave a usable record in a persistent coupling. The two-qubit example shows why having once recorded something does not guarantee continued access.

These are mathematical limits with preparation and a readable pointer supplied. Neither a viable intrinsic origin of the initial state nor a permanent record follows. The calculations check 48 unrelated pairs of free generators, an energy-preserving exchange, the exact two-qubit case and finite packets in both regimes. They are tests of constructed models. All general arguments on this page are written proofs awaiting independent review.

For context see [Aharonov, Massar and Popescu on distinguishing Hamiltonians](https://arxiv.org/abs/quant-ph/0110004), [Ozawa on conservation laws in measurements](https://arxiv.org/abs/quant-ph/0112154) and [Woods, Silva and Oppenheim on autonomous finite clocks](https://arxiv.org/abs/1607.04591). The particular budget, common free return and restricted record here define the discrimination problem. No priority claim is made.
