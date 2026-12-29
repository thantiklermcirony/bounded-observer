# A finite clock for a prescribed record

**Daniel John Murray · R397 · Uniform error theorem and synthetic checks**

[One continuing tape](Tape.md) · [A different finite clock](Example.md) · [Earlier pair machine](../Draft-R394/Machine.md) · [Checks](clock.py) · [Results](clock.txt)

Can a clock inside an experiment start and stop a sequence of contacts while the unknown world goes on moving? For a finite list of waits and binary reads we can give a single constant Hamiltonian with an explicit error bound for the **whole record**, including correlations between outcomes. The clock and controller need no propagator of the unknown system. Their costs grow with the length and accuracy of the requested record.

The spin chain used here is the engineered spin rotation of [Christandl, Datta, Ekert and Landahl, equations (13)–(14)](https://arxiv.org/pdf/quant-ph/0309131), up to site phases. Finite clocks controlling other systems have a substantial literature, including [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591) and [Malabarba, Short and Kammerlander](https://arxiv.org/abs/1412.1338). The calculation below uses binomial tails to control every switch in a prescribed sequence. No priority or optimality claim is made.

## 1. What is being built

Fix any finite, nonadaptive schedule. The source starts just once, possibly entangled with a reference that remains untouched. In the ideal schedule it evolves through $J$ waits totaling time $T$ and $R$ instantaneous binary Lüders queries. Zero gaps and successive queries are allowed. During each wait the source generator is $H+B_j$.

* $H$ is an unknown Hermitian drift which remains on throughout. Assume a bound $`\|H-cI\|\le\Lambda`$ for some scalar $c$. Scalar energy origins do not affect any of the probabilities.
* The static settings have known norm bounds $`\|B_j\|\le B`$. For example, in [the timing tests](../Draft-R396/Delays.md), use $H=D$ and $B_j=0,\pm A_a$ or $A_a+A_b$. The hardware must permit coherent gating of the indicated **generator terms**, including the indicated signs. Their entries may be unknown.
* For each tested effect $0\le E\le I$ first suppose a contact proportional to $\Theta(E)\otimes Y$ is available, where $\Theta(E)=\arccos\sqrt E$ and $Y$ is Pauli $Y$ on a fresh record bit. Section 5 replaces this by **linear** access to the unknown effect. For a projection, $\Theta(E)=\pi(I-E)/2$ already.

All controls, blank bits and the clock are installed before launch. There is no pause of $H$, external gate change, reset or observation during the run. These are Hamiltonian access assumptions. An instrument provided only as a sealed classical input-output channel does not automatically supply these couplings.

Give each contact width $w>0$, choose a final reading window $W>0$ and set
$$
 T_f=T+Rw,\qquad L=T_f+W.
$$
Write $K(t)$ for a **design specification** on the source and $R$ initially zero bits. In a wait it equals $B_j$, in a contact it equals $\Theta(E)\otimes Y/w$ on the addressed bit, and in the reading window it vanishes. Write $V$ for the sum of operator norms of its jumps strictly inside $(0,L)$. Any uniform upper bound may replace it. For these direct contacts,
$$
 V\le 2JB+\pi R/w .
$$

**Theorem.** An $(N+1)$-dimensional clock suffices for a single constant Hamiltonian whose record distribution at every time $t\in[T_f,L]$ differs from the ideal distribution in total variation by at most

```math
 \boxed{\ \Lambda Rw+\sqrt{8/\pi}\,\frac{LV}{\sqrt N}\ }. \tag{1}
```

The bound is uniform over the initial state, dimension and all compatible unknown operators. It holds for a first inspection anywhere in the window. The proof controls the joint purified state too, comparing the ideal source with its continued free evolution for $t-T_f$ after the list. No guarantee after the window is required.

For a target $\epsilon>0$, take $\Lambda Rw\le\epsilon/2$ and $N\ge\max(1,32 L^2V^2/(\pi\epsilon^2))$, rounded upwards. These conservative costs can be very large. A finite prefix of [Tape](Tape.md) can be compiled this way if the stated bounds and contacts are supplied. Every event defined by that record, including a decision based on empirical frequencies, changes probability by at most (1), with no factor for the number of possible records.

## 2. The constant matrix

Use the spin-$`N/2`$ representation with basis $|k\rangle$, $0\le k\le N$, counting down spins. Start in $|0\rangle$. The free clock is
$$
 H_C=\frac{\pi}{L}J_y,\qquad
 \langle k+1|H_C|k\rangle=\frac{i\pi}{2L}\sqrt{(k+1)(N-k)}
$$
with the conjugate reverse entries and zeros elsewhere. Put $p_s=\sin^2(\pi s/(2L))$ and $\Pi_s=\sum_{k/N\ge p_s}|k\rangle\langle k|$. For each interior jump $\Delta K_s=K(s+)-K(s-)$ install
$$
 \boxed{\mathcal H=H_C\otimes I+I\otimes[H+K(0+)]
                  +\sum_s\Pi_s\otimes\Delta K_s.} \tag{2}
$$
Equivalently each clock position $k$ carries just the setting at design time $2L\arcsin\sqrt{k/N}/\pi$ with the later value at a jump. No real-time evaluation occurs. Even if two jumps share a threshold, (1) remains valid.

Under $H_C$ alone the down count is $\mathrm{Bin}(N,p_t)$, by representing the clock as the symmetric subspace of $N$ independent spins rotating about $Y$. For $`0<s<L`$ the free clock vector $c_t$ obeys

```math
 \|(\Pi_s-\mathbf1_{t\ge s})c_t\|^2
 \le e^{-N D_{\rm bin}(p_s\Vert p_t)}
 \le \cos^{2N}\!\frac{\pi(t-s)}{2L}
 \le e^{-N\pi^2(t-s)^2/(4L^2)}.
```

The first step is the one-sided binomial Chernoff bound, obtained by optimizing the exponential moment $(1-p_t+p_t e^\lambda)^N$. For the second, Jensen's inequality gives $D(P\Vert Q)\ge-2\log\sum\sqrt{P Q}$, and this Bernoulli overlap is the displayed cosine. The last step follows by integrating $\tan x\ge x$ on the positive half-interval. Endpoint bounds hold by continuity.

Compare (2) with the evolution under $H_C+H+K(t)$, which leaves the clock in the free product state with the other registers. Duhamel's identity bounds the vector error at any $t\le L$ by

```math
 \sum_s\|\Delta K_s\|\int_0^t
       \|(\Pi_s-\mathbf1_{v\ge s})c_v\|\,dv
 \le \sqrt{8/\pi}\,LV/\sqrt N.
```

The last integral extends a Gaussian to the whole line. The actual coupled clock need never remain independent. Only the comparison trajectory factors, and the actual propagator multiplying the error is unitary. This accounts for back-action.

## 3. Why the bits have the right histories

Drop the irrelevant scalar $cI$ from the beginning. In the comparison evolution only, omit $H-cI$ during contacts. The total additional vector error is at most $\Lambda Rw$ by a second Duhamel estimate. Each resulting contact acts by
$$
 e^{-i\Theta(E)\otimes Y}|\psi\rangle|0\rangle
 =\sqrt E|\psi\rangle|0\rangle+\sqrt{I-E}|\psi\rangle|1\rangle .
$$
Each bit is addressed once. Expanding in the final bit basis multiplies the source by the ordered Lüders branch operators and wait propagators. The squared norm of each component is exactly its sequential probability, including measurement disturbance. Summing over unread middle bits implements the corresponding nonselective channels. Continued free motion after the last contact preserves all these probabilities. A vector norm error bounds pure-state trace distance, and ignoring systems or measuring cannot increase it. This proves (1).

## 4. Price and limits

The clock norm is $\pi N/(2L)$. The scheduled addition to the drift and free clock has norm at most $\max(B,\pi/(2w))$ by the diagonal position description. The clean bit supply is $R$, already present at the start. With zero bare bit energies it costs $R\log 2$ in initial relative entropy. At inverse temperature $\beta$ the pure clock costs $`\log\mathrm{Tr}\, e^{-\beta H_C}`$ relative to its own Gibbs state, since its initial energy expectation is zero. These are bare prices. The program, reference phase, interaction energy, recording and recovery need their own accounting.

Alternatively use a path of $N+1$ two-level cells with a single excitation. Neighbor hopping with the entries of $H_C$ above gives exactly this clock on that invariant subspace. Couple each local occupation to its programmed setting. The full path Hilbert space has dimension $2^{N+1}$ and the scheduled norm estimate above applies within the single-excitation sector. Clock hopping uses pairs. A single source sign coupled to a record bit and conditioned on occupancy can use **three** sites. Unlike the [R394 machine](../Draft-R394/Assembly.md), the present construction does not establish two-site implementation of every term.

**Why a drift bound matters.** Even recording one initial $X$ answer uniformly over $H=MZ$ is impossible with a fixed bounded addition $K$ independent of $M$ and only the record inspected. Include the entire clock in $K$. Conservation of $MZ+K$ gives $`\|[U(t),Z]\|\le2\|K\|/M`$. Inputs $|{+x}\rangle$ and $|{-x}\rangle=Z|{+x}\rangle$ with the same apparatus therefore give reduced apparatus states at trace distance at most $`2\|K\|/M`$. The final $Z$ acts only on the discarded source. Ideal answers are perfectly distinct, so the larger error is at least $`1/2-\|K\|/M`$. No lengthening of this constant run helps. This obstruction concerns unrestricted noncommuting drift. An arbitrarily large common term commuting with the remaining drift and every contact and control factors out of the records.

## 5. If only a linear coupling to the unknown effect is available

For an unsharp query the direct angle in section 1 is a nonlinear function of $E$. We can instead use just signed, scalable contacts $E\otimes Z$ and $I\otimes Y$ on the addressed bit. Here is an explicit uniform construction. Its cost is deliberately conservative.

Extend $F(x)=\arccos\sqrt x$ from $[0,1]$ to an even function of period two by reflection. For $x=\cos^2 a,y=\cos^2 b$, $a,b\in[0,\pi/2]$, one has $|x-y|=\sin(a+b)|\sin(a-b)|\ge\sin^2(a-b)$. Thus $F$ has modulus of continuity $(\pi/2)\sqrt{|x-y|}$, also using distance modulo two on the extension. Take the Fejér mean

```math
 F_m(x)=\tfrac12\int_{-1}^1 F(x-z)\,
 m^{-1}\left|\sum_{l=0}^{m-1}e^{i\pi lz}\right|^2\,dz
 =a_0+\sum_{l=1}^{m-1}a_l\cos(\pi l x).
```

The kernel integrates to one in the indicated measure. It is bounded by $\min(m,1/(mz^2))$ for $0<|z|\le1$. Integrating this bound against the modulus, split at $1/m$, gives
$`\|F_m-F\|_\infty\le4\pi/(3\sqrt m)`$. All coefficients depend only on $m$.

For each $l\ge1$ use $U_l=\exp[-i\pi l E\otimes Z/2]$. The average of the two conjugates of $I\otimes Y$ by $U_l$ and $U_l^\dagger$ equals $\cos(\pi l E)\otimes Y$. These averaged generators for different $l$ commute. To apply the $`l`$th rotation, alternate the two conjugated rotations of angle $a_l/(2r)$ for $r$ rounds. The error is at most $a_l^2/(4r)$. Indeed a first-order two-term product over one step of length $1/r$ costs at most $`\|[A,B]\|/(2r^2)`$ by integrating the conjugation difference twice, with $`\|A\|,\|B\|\le|a_l|/2`$. Telescope the $r$ unitary steps. Each conjugation uses the physical pulses of either sign on $E\otimes Z$, with the generator still unknown.

Including the constant rotation uses at most
$$
 P=1+6r(m-1)\quad\text{pulses},\qquad
 S=|a_0|+\sum_{l=1}^{m-1}(|a_l|+2\pi l r)
$$
in total absolute pulse angle $S$. Give each nonzero pulse time proportional to its absolute angle, within the same width $w$. Each contact now has norm at most $S/w$ and the same clock compiles the resulting finite list. Use $V\le2JB+2RPS/w$ in (1) and add
$$
 R\left(\frac{4\pi}{3\sqrt m}+\sum_{l=1}^{m-1}\frac{a_l^2}{4r}\right)
$$
to the error. This follows by the spectral theorem and unitary telescoping, independent of the dimension and spectrum of the effect. Choose $m$, then $r$, then $w$ and finally $N$. Rounding any elementary angles costs at most their total absolute error for these norm-one-or-less generators. This version requires no square-root or angle oracle for the unknown effect, and no externally timed access to its propagator.

## 6. What the numbers show

The [simulation](clock.py) uses $N=24,96,384$ and samples seven times across each final window. The first two error columns in the [output](clock.txt) are operator norms of differences of input isometries, so they cover every source input at those sampled times. The probability column uses the particular state $(|0\rangle+i|1\rangle)/\sqrt2$.

For one sharp read at $N=384$ the full sampled error is about $0.041$ and the continuous bound is $0.184$. For the two-read program the drift is either $0.23X+0.31Z$ or $-0.31Y+0.17Z$. The program waits $0.17$ with $+0.35Y$, reads $Z$, waits $0.42$ with $-0.35Y$, reads effect $0.5I+0.34X$ and leaves $0.22$ for inspection. At width $0.28$ the full error remains near $0.2$ for the largest sample clock even though the timing error has decreased. A better clock alone leaves the drift during the pulses. The continuous bound for these two-read simulations exceeds one and gives no useful probability certificate. The formula guarantees full error at most $0.05$ for width $0.03125$ and $N=127{,}138{,}685$ at drift norm up to $0.4$. This is a sufficient size, far beyond the simulation. The last calculation tests the linear-contact rotations of section 5 separately on 257 effect eigenvalues.

**Numerical caution.** The installed SciPy 1.16.2 interval routine for exponential actions lost unitarity when asked to begin at a large nonzero time relative to the width of the interval. The script instead evolves to the first read by a standalone exponential action and uses a zero-start interval from there. It checks preservation of the two input columns' inner products at every sample and compares the final action with a dense matrix exponential for $N=24$. These are floating-point checks on model systems.
