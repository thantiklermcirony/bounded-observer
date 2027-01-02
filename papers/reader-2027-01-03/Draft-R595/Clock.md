# The price of writing a record at the right time

**R595 · A finite autonomous Hamiltonian and an energy bound for a stable reading**

[Source](clock.py) · [Transcript](clock.txt) · [R594 light comparison](../Draft-R594/Signal.md) · [Original gap check](../Draft-R594/Marks.lean)

A clock that has waited quietly must change quickly and then leave the answer visible. Meeting only the deadline is much cheaper. Here a positive conserved Hamiltonian forces the mean energy cost of two reliable plateaus to grow at least as $\log(1/\epsilon)$ at fixed timing resolution. We give a local finite construction achieving the same order of growth. There is no time-dependent switch and no discrete copy gate in the Hamiltonian.

**Concrete target.** The detector should be blank until proper time $1/4-10^{-6}$. It should show the appropriate one of six marks from $1/4$ until $1/2$. The bound is uniform over the time of a **single** query in either range. It does not guarantee repeated measurements or indefinite retention.

For the moving input in section 4, a finite construction with mean internal energy $`32\,000\,000\hbar`$ has failure below $10^{-4}$. At $`60\,000\,000\hbar`$ the bound is below $4.1\times10^{-9}$. Energies are in inverse model time times $\hbar$. The apparatus has an expensive prepared state and many internal levels. It is a conditional quantum model of the read step. No cosmological light field or microscopic stress tensor is derived here.

## 1. The constraint that comes from waiting and holding

Let $H$ be a time-independent finite Hamiltonian, including source, reader and interactions. Use the energy above its lowest eigenvalue in the accessible conserved sector. Write $\bar E$ for the mean of that nonnegative operator. A fixed ready effect has probability at most $\epsilon$ on $[0,T-\Delta]$ and at least $1-\epsilon$ on $[T,L]$ with $0<\epsilon<1/2$. Then

```math
 \boxed{\displaystyle
 \frac{\bar E\Delta}{\hbar}\ \ge\
 \frac{1-\Delta/L}{\pi}
 \log\!\frac{1}{4\epsilon(1-\epsilon)} .}
```

No assumption about the apparatus' number of alternatives is needed. The bound applies separately to each calibrated input. It charges **all** energy supplying the timing, including a moving input when it acts as the clock.

**Proof.** Purify the initial state with a spectator if needed. Decompose the overlap between two times using the square roots of the ready effect and its complement. Cauchy–Schwarz bounds its modulus by the binary outcome overlap, at most $r_0=2\sqrt{\epsilon(1-\epsilon)}$ between any early and late pair. All lags in $[\Delta,L]$ occur. Time independence now matters. For $K=(H-E_{\min})/\hbar$ the characteristic function
$$
 f(z)=\langle e^{iKz}\rangle
$$
has modulus at most $r_0$ on both signed lag intervals and at most one throughout the upper half-plane. At $z=iy$, $y>0$, convexity gives $\log f(iy)\ge-y\bar E/\hbar$.

On the upper side, $\log|f(iy)|$ is at most $\log r_0$ times the harmonic measure of the two intervals. To see this, send the unit disk to the upper half-plane with its centre at $iy$ by $z=iy(1+w)/(1-w)$. Apply the disk mean inequality to $\max(\log|f|,\log r_0)$. This bounded subharmonic function has radial boundary limits almost everywhere, and uniform circle measure maps to density $y/[\pi(t^2+y^2)]$. Consequently
$$
 \bar E/\hbar\ge\frac{2\log(1/r_0)}{\pi}
 \int_\Delta^L\frac{dt}{t^2+y^2}.
$$
Let $y$ decrease to zero. This proves the claim. This is related to the well-known spectral lower-bound and logarithmic-integral arguments for survival amplitudes, discussed in [Lonigro, chapter 2](https://dottorato.fisica.uniba.it/wp-content/uploads/2021/02/Davide-Lonigro-PhD-thesis.pdf#page=43). The plateau comparison uses the overlap of the full closed state, even when only a subsystem is observed.

**Endpoint comparison.** For very short plateaus also impose the sharp two-time speed limit. Here is a direct parametrization, with the arbitrary-fidelity result of [Hörnedal and Sönnerborn](https://arxiv.org/abs/2301.10063) as prior work. For $x$ between the positive root of $x\cot(x/2)=1$ and $\pi$ put
$$
 a=\frac{\sin x-x\cos x}{1-\cos x},\quad
 b=x\cot(x/2)-1,\quad p=-b/(1-b).
$$
Choose $x$ so $|1-p+p e^{ix}|=r_0$. The endpoints sweep from one to zero by continuity. Then $\bar E\Delta/\hbar\ge px$. Indeed $v\ge a(1-\cos v)+b\sin v$ for $v\ge0$. The difference starts at zero with positive derivative, has a double zero at $x$ with positive second derivative $(x-\sin x)/(1-\cos x)$, and its derivative has only two zeros per period. Average this inequality at the scaled energies. The result is at least $a-r_0\sqrt{a^2+b^2}$. The weights $1-p,p$ at $0,x$ give equality because the complex overlap lies in the direction $(a,-b)$. A two-state measurement basis realizes the endpoint probabilities $\epsilon,1-\epsilon$ by rotating the pair of state vectors with this overlap to $(\sqrt{1-\epsilon},\sqrt{\epsilon})$ and $(\sqrt{\epsilon},\sqrt{1-\epsilon})$ up to phases.

At $\epsilon=4.1\times10^{-9}$ the endpoint cost is about $1.571\hbar/\Delta$ and the waiting-and-holding bound exceeds $5.706\hbar/\Delta$. We do not claim the plateau constant is sharp. A perfectly sharp write with an interval of perfect retention is impossible here.

## 2. An autonomous junction

Use a single excitation on a finite internal graph attached to a rest-frame detector. The blank arm has sites $-M,\ldots,-1$. Each of six record arms has sites $0,\ldots,M$. Output probabilities are total excitation weights in the arms. A physical port supplies mutually orthogonal local occupation projectors $P_j$ for $j=1,\ldots,6$. The missing sector can be empty or ambiguous. With free external motion $H_F$ acting on the external degrees of freedom alone, including the port and support, the Hamiltonian is
$$
 H=H_F+2\hbar g I-\hbar g\left[
 \sum_{\rm interior} |n+1\rangle\langle n|\otimes I+
 \sum_j|0,j\rangle\langle-1|\otimes P_j+\mathrm{h.c.}\right].
$$
Interior edges join consecutive sites on the same arm. Only the last blank site interacts with the port. These are hopping terms between adjacent internal modes. They do not instantly transform a register. The packet has to reach the junction and propagate into a record arm. In a sector of the $P_j$ the hopping graph is a union of paths. Therefore $0\le H-H_F\le 4\hbar g I$, even when $H_F$ mixes sectors.

For each input $j$ let $\Phi(t)$ be the freely evolving signal and support state. Impose the following port quality only during the gate,

```math
 \|(I-P_j)\Phi(t)\|\le\eta,\qquad T-\Delta\le t\le T .
```

The port may carry the wrong label outside this window. Section 4 supplies one autonomous realization. The condition is on the input evolving **without** coupling to the detector. The error proof bounds the coupled evolution, including the resulting disturbance.

For a direct bound on the contact strength, the time derivative of the total recorded probability $q$ has modulus at most $2g\sqrt{q(1-q)}$. This follows by splitting the state on the two sides and using the norm of the junction operator. Integration gives $g\Delta\ge\arccos r_0$. An isolated resonant edge attains this speed between suitable endpoint states. It would not keep the record reliably afterwards.

## 3. A focused clock state

Put $`t_*=T-\Delta/2`$, $`s=2g(t-t_*)`$, $d=g\Delta$ and $X=500001d$ for the stated $T,\Delta,L$. Thus $|s|\le X$. Remove a common phase. A straight infinite path has the solution

```math
 c_n(s)=C\int_0^\pi \sin^m p\ e^{i(np+s\cos p)}dp,\quad
 I_b=\int_0^\pi\sin^b p\,dp,\quad
 C=(2\pi I_{2m})^{-1/2},\qquad m=2r,\quad r\ge2.
```

Fourier unitarity normalizes it. The velocity $\sin p$ is positive in the interior. This packet is focused at the middle of the gate. Its initial phase pattern compensates the preceding dispersion.

**Finite preparation.** Put $R=32m$, $M=R+3X+4000$ with integer $d$. Let $A_M$ be half the adjacency matrix of the straight path $-M,\ldots,M$. Define

```math
 b(s)=e^{is A_M}\,(c_n(0))_{|n|\le M}.
```

Prepare the normalized projection of $`b(-2gt_*)`$ onto the blank sites. No record arm or knowledge of the input enters this preparation. This specification uses coherent phase control before the experiment. The cost of manufacturing it is open. The components are $i^n$ times real numbers by reflection $p\mapsto\pi-p$ at focus and bipartite hopping thereafter. The initial mean contribution from the internal Hamiltonian, including the junction, is exactly $2\hbar g$. The positive offset makes this a conservative energy budget.

The infinite and finite packets agree in norm up to
$$
 B=2(1/32)^m+2(11/12)^{3X+4000}.
$$
Embed the finite packet in the infinite line. At focus, $m$ derivatives of the zero-extended spectral profile have norm at most $m^m$ times the profile norm. The derivatives below order $m$ vanish at the endpoints, and on the full sine period the frequencies of $\sin^m p$ are bounded by $m$. The squared norms on the half period are half the full ones. Thus the norm beyond $R$ is at most $(m/R)^m$. On the remaining support the two Taylor expansions of the propagator agree through powers below $q=M-R$. The unitary integral remainder costs at most $X^q/q!$ for each propagator, bounded by $(11/12)^q$ using $e<11/4$.

**The two tails.** For $|s|\ge d$ define
$$
 a_r=\frac{\pi(2r)!}{2^r r!},\qquad b_r=\frac{2^{r+1}r!}{\sqrt{2r+1}},\qquad
 U=\frac{Ca_r d^{1-r}}{r-1},\qquad V=\frac{C(a_r+b_r)d^{1-r}}{r-1}.
$$
Then $|c_0(s)|\le C a_r |s|^{-r}$ and $|c_{-1}(s)|\le C(a_r+b_r)|s|^{-r}$. For the first, expansion of the exponential and integration of the even powers gives $C a_r J_r(s)/s^r$, with the ordinary integer-order Bessel function. Its modulus apart from the prefactor is bounded by one by Fourier representation. The cosine factor of $e^{-ip}$ gives the same prefactor with $i J_{r+1}$ by differentiation. For the sine factor integrate $(1-u^2)^r e^{isu}$ on $[-1,1]$ by parts $r$ times. Rodrigues' identity gives $(-1)^r 2^r r!$ times the Legendre polynomial with squared norm $2/(2r+1)$. Cauchy–Schwarz gives $b_r$.

Before $s=-d$ the norm on the nonnegative half is at most $V/2$. After $s=d$ the norm on the negative half is at most $U/2$. To see this, integrate the forced equation for the opposite half, with driving amplitude $c_{-1}/2$ or $c_0/2$ at its boundary, from the appropriate time infinity. The unwanted half norm vanishes there. For example, approximate the momentum profile by smooth functions supported strictly inside $(0,\pi)$. On the wrong half, two integrations by parts in $p$ bound each amplitude by a constant times $(|n|+|s|)^{-2}$ since the phase has no stationary point there. Sum the squares and use norm approximation.

**Error during the full evolution.** Compare the actual state with $b(s)\otimes\Phi(t)$ embedded along the blank arm and arm $j$. The normalized blank preparation differs by at most $\sqrt2(V/2+B)$ initially. The difference of the two generators acting on the ideal state, integrated in scaled time, contributes at most the integral of

```math
 \tfrac12\sqrt{2|b_{-1}|^2+|b_0|^2}\,\|(I-P_j)\Phi(t)\| .
```

Indeed a forward hop outside the correct sector can miss its arm and enter an orthogonal arm. The reverse discrepancy goes to the blank arm. The integral bound follows by unitary variation of constants. Replacing $b$ with $c$ costs at most $\sqrt2 X B$ over the entire run. The two exterior tails together cost at most $\sqrt{2V^2+U^2}$ using the common $|s|^{-r}$ envelope. Inside the gate, Fourier transformation in $u=\cos p$ gives $\int_{\mathbb R}|c_n(s)|^2 ds=I_{2m-1}/I_{2m}$. Apply Cauchy–Schwarz on the interval of length $2d$. The total state-vector error is bounded at **every time** by

```math
 e_*=\sqrt2(V/2+B)+\sqrt{2V^2+U^2}
     +\eta\sqrt{\frac{3d I_{2m-1}}{2I_{2m}}}+\sqrt2 X B .
```

Projection on the wrong subspace and the earlier tail estimate give failure at most $`(e_*+V/2+B)^2`$ on both plateaus. This controls a record that persists after the contact. It does not assert perfect permanence. Finite unitary recurrence eventually matters. For the full coupled output, the trace distance of the reduced signal and support from their free state is at most $`e_*+B`$ by projecting the ideal comparison onto the intended external state and using purity of that state. One can keep a purifying spectator for mixed test inputs.

**Error budget for a different port.** Let $e_{\rm base}$ be the value of $`e_*+V/2+B`$ at $\eta=0$. If an extra Hamiltonian term changes the evolution by integrated norm at most $\zeta$ in units of $\hbar$ on the reference trajectory, variation of constants gives the sufficient criterion
$$
 \eta\sqrt{3d I_{2m-1}/(2 I_{2m})}+\zeta
 \le \sqrt{\epsilon}-e_{\rm base}.
$$
Take the integrated norm on the unperturbed coupled state, or conservatively the operator norm integrated over the entire horizon. This does not assume that a change in gravitating stress is small. It gives a threshold a proposed additional coupling can be tested against. At $d=30$, $r=16$ the state norm budget remaining for additional couplings exceeds $0.00093$ at failure target $10^{-6}$ with $\eta=8\times10^{-6}$.

## 4. A finite port whose signal actually moves

Use two spatial sites related by exchange. Supply two distinguishable signal modes, each with one excitation and six possible degenerate rail labels. The first is the target and the second can be a decoy with a fixed label. At each site the bare energy term of each species is proportional to the sum of its six occupation numbers. A common hopping term
$$
 \hbar h\sum_{j=1}^6 (a_{0,j}-a_{1,j})^\dagger(a_{0,j}-a_{1,j})
$$
conserves each rail population of that species. In the one-excitation spatial sector it acts as $\hbar h(I-X)$ for the site exchange matrix $X$. Give the mobile support the same form with $h_D=2h$. Choose $`h=\pi/(2t_*)`$. Initially the support and decoy are at site 0, the target at site 1. Choose $P_j$ by looking at the support's current site only. It requires exactly one signal excitation there and its rail equal to $j$, irrespective of species. The clock graph rides with the support. The Hamiltonian is onsite or a single spatial bond. Both the propagation and the contact are fixed from the outset.

During the gate, the freely evolving probability of the support at its original site, the target there and the decoy away is

```math
 \cos^2(h_D(t-t_*))\cos^4(h(t-t_*)).
```

The union bound gives $`\eta\le\sqrt6\,h\Delta/2<8\times10^{-6}`$. Before the gate and long after, the detector can instead be exposed to the decoy. The proof allows this. Total simultaneous translation is conserved, so the total two-site crystal momentum is constant. The individual positions and momenta can change. These modes realize an internal label read in a finite lattice, not vacuum propagation with a relativistic dispersion relation.

All hopping terms are real. The parity of the internal site plus the three external site indices changes on every hop. Starting with the stated localized external preparation, the same imaginary relative phase on every edge is preserved after removing common scalar energies. Thus each bare hopping term and each contact term has zero off-diagonal **mean** on a calibrated input at every time. The external mean above bare carrier offsets is $\hbar(2h+h_D)=4\hbar h$. These equalities do not remove fluctuations, probability currents or entanglement. The [scaled simulation](clock.txt) checks a change in the correlation of the support and target translation operators despite unchanged mean free energy. The full initial, interaction and record energies are included in this Hamiltonian.

The rail labels define orthogonal invariant sectors. For a coherent sum of distinct target labels at fixed decoy, the norm bound extends by summing squared errors over those sectors. Reading the arm without erasing the original target gives the corresponding mixture of conditional statistics. The device identifies occupation labels. It makes no claim to copy an arbitrary quantum state. See the [R594 coherent alternatives bound](../Draft-R594/Alternatives.md).

## 5. Resource scaling and numerical checks

| $d$ | $r$ | Internal levels | Moving-port failure below | Mean internal energy, $\hbar/\Delta$ |
|---:|---:|---:|---:|---:|
| 12 | 7 | 126,031,394 | 0.00452 | 24 |
| 16 | 9 | 168,032,374 | 0.000092 | 32 |
| 20 | 11 | 210,033,354 | 0.000002 | 40 |
| 30 | 16 | 315,035,804 | $4.1\times10^{-9}$ | 60 |

The [calculations](clock.py) use rational upper rounding for the construction bounds. The large clocks are assessed by inequalities. No 315-million-level propagation was needed. A smaller explicit 28,048-dimensional Hamiltonian is propagated at 41 times with a window of width one, centre ten and end of hold twenty. The two active labels have distinct arms. Other arms are invariant and empty. Permuting the rail names gives the same dynamics on every distinct pair. This simulation checks the sparse construction and does not certify the large-clock parameters by extrapolation.

**Logarithmic scaling can also be achieved with a changing input.** Take $d=2r$. Since $`\log r!\le\int_1^r\log x\,dx+\log r`$, both tail constants after multiplying by $d^{1-r}/(r-1)$ are $O(r e^{-r})$, using $(2r)!/(2^r r!)\le2^r r!$. The normalization factor $C$ is $O(\sqrt r)$ by the central binomial lower bound from averaging binomial coefficients. The finite-chain term is exponentially smaller. For a perfect port this gives $O(r^3 e^{-2r})$ failure. The mean internal cost is $4r\hbar/\Delta$.

For the moving version of this scaling result, prepare $r$ targets of the same known-to-the-source classical label and $r$ decoys, distinguishable by species. This is an input specification. It does not clone an unknown photon. Set $h_D=e^{-r}/L$ for this family and keep the other hopping rates fixed. At the support site, require a unique label with occupation strictly above $r/2$. On the free gate the support displacement probability is at most $e^{-2r}$. Each target is missing or each decoy present with individual probability at most $q=(h\Delta/2)^2$. If fewer than half in each group are misplaced the desired projector fires, even if some decoys share the target label. The binomial tail above or at half is at most $(2\sqrt q)^r$ per group. Here $`2\sqrt q<e^{-2}`$. Thus $\eta\le2e^{-r}$, which preserves the stated error scaling. The transcript uses the more conservative $2(3/8)^r$. Bare carrier energies, if fixed per particle, and external hopping cost grow at most linearly in $r$. This family pays for repeated input preparation and a collective occupation-sensitive coupling at one site. There is no size-independent bound on the body order of that coupling.

For fixed time ratios this gives upper and lower **orders** $\Theta((\hbar/\Delta)\log(1/\epsilon))$ in this class, allowing apparatus size and contact strength to vary. The lower bound holds much more generally. Bigger clocks do not bypass it.

## 6. Implications for a gravitating reader

For the [six alternatives](../Draft-R594/Marks.lean) the travel-distance gap exceeds $2\times10^{-6}$ in initial spatial units. Since light advances by at most $\Delta$ during this gate, shift each nominal launch-distance interval back by $\Delta/2$ and paint it with an added half-width $10^{-6}$. The half-window costs at most $0.5\times10^{-6}$ and leaves $0.5\times10^{-6}$ for registration and position together. A detector half-width $0.25\times10^{-6}$ and an equal alignment allowance fit. This gives a classical constant-label region. One must still demonstrate a quantum port of adequate occupation quality there. The two-site example proves the quantum interface is possible for a different input dynamics.

As a scale check only, give the clock **all** the initial unit-density dust in a strip of full width $5\times10^{-7}$ across a $(2\pi)^2$ transverse area. Its numerical mass budget is about $1.974\times10^{-5}$ at $c=1$. At failure $4.1\times10^{-9}$ a closed system funded entirely from this amount requires numerical $\hbar$ below $3.46\times10^{-12}$ from the plateau bound. The $d=30$ clock alone would require $\hbar\le3.29\times10^{-13}$ using its positive internal offset. These comparisons assume matched time and energy units. They impose no constraint on physical Planck's constant without a scale assignment. If the source helps supply timing, the lower bound is on the joint system. A beam, binding energy, other reservoirs and any background contribution must be treated consistently. The given area is a generous budget, with no derivation that a single local detector can draw on it.

A permanent finite quantum memory, a clock prepared without outside resources, transport from the actual gravitational signal into the material modes, and the spatial stress of the contact are still open here. The time-independent bound applies directly to autonomous proper-time models with a positive conserved generator. An explicitly driven subsystem of a nonstationary spacetime need not satisfy it by itself. Counting a gravitating source does not justify declaring the bound violated or satisfied until the clock, source and geometry have a common dynamics.
