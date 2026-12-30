# Will a later observer find the same record?

**Daniel John Murray · Bounded Observer R451 · 30 December 2026 · Written theorem for review**

[Guide and replay](README.md) · [First reading](First.md) · [How fast](Window.md) · [False alarms](Closed.md) · [Counterexample](Revival.md) · [Physical implementation](Local.md)

Imagine a detector that lights if the sign of a quantum bit changes. A second change can restore the original sign. The detector must remember that something happened even when there is no longer a difference in the sign. We want a person arriving late to see the record, and a second reader to be able to check it.

In [R450](../Draft-R450/Main.md) an examiner tested a **joint** property of the port and detector at one chosen time. Here the examiner can read a separate flag without access to the port. The detector runs at fixed coupling. Its reliability can be bounded over a whole interval and any finite number of inspections, including their disturbance. This requires a design condition on the spectrum. Some detectors with a large energy gap fail spectacularly when read more than once.

## 1 · A precise question

Use duration one, $\hbar=1$ and a fixed $`0<T\le1`$. The port starts in the plus eigenstate of $X$. A sign change is a $Z$ flip. A pointer starts at $u$, the ready state. A time-independent laboratory Hamiltonian $C$ acts throughout. Consider these models from R450.

* In the **fresh model** flips occur at Poisson rate $\lambda>0$. A flip does not directly write the pointer. Its rate and action are assumed unchanged by the detector or its readers.
* In the **closed model** there are no injected flips. A fixed $H$ acts on the port and a private system that starts independently. Its norm after subtraction of a scalar is at most $K$. The total generator is $C+H$.

Inspect an alarm flag at any nonempty finite list of times in $[T,1]$. Each inspection is an ideal binary projective read in the flag basis. Between reads the laboratory evolves normally. No other intervention is allowed. Count separately

```math
 L=\Pr_{\rm fresh}\{\text{a flip by }T\ \text{and at least one blank reading}\},\qquad
 F=\Pr_{\rm closed}\{\text{at least one lit reading}\}.
```

These are joint trial probabilities. Divide $L$ by $1-e^{-\lambda T}$ for a miss probability conditional on an early event. With no event at all the fresh model stays blank. An event **after** $T$ can also light the detector. There is no claim that the observer knows the event time or can tell on which side of $T$ it fell. The deadline defines the test and the protected read interval. It does not switch the detector.

## 2 · An alarm with a separate record

Choose an integer $M\ge2$, $m=2M-1$ and a gap $a>0$. Take $p_j$ equal to the probability that two independent uniform integers from 0 to $M-1$ sum to $j$. These weights specify one pure state. They introduce no new randomness in the detector. In an orthonormal basis $|j\rangle$ with $`0\le j<m`$, set
$$
 u=\sum_j\sqrt{p_j}|j\rangle,\qquad P=|u\rangle\langle u|,\quad Q=I-P,
 \quad C_+=a Q,\qquad C_-=\mathrm{diag}(a+\pi j).
$$
The plus and minus blocks together define $C$. The minus band has width $B=2\pi(M-1)$, and $C$ has width $a+B$.

To write into $r\ge1$ physical flag qubits, embed the pointer by the isometry
$$
 Vv=Pv\otimes|0^r\rangle+Qv\otimes|1^r\rangle.
$$
Use $VC_\pm V^\dagger$ on the image and energy $a$ on its orthogonal complement. The ready state has all flags blank. The dynamics preserve the image, as do the port flips, private coupling and flag measurements. Reading any one flag induces $P,Q$ in the original coordinates. Tracing out the pointer leaves a classical mixture of the two unanimous strings because $Pv$ and $Qv$ are orthogonal. The encoded dimension is $2m$ including the port. The full space has dimension $`2m\,2^r`$ before counting the hidden system or external readers. This Hamiltonian can make a collective change of all flags. [Local.md](Local.md) examines the cost of that choice.

## 3 · Result

For the detector above, at every fixed $\lambda,T$ and $K$ the estimates
$$
 \boxed{L\le\frac{2\lambda(1+3\pi)}{M},\qquad
 F\le\frac{2(4+2\pi^2)K^2(1+K)}{a}}
$$
hold uniformly in the finite list of read times. Cap the bounds at one. With $a=M$ both errors vanish at least as fast as $1/M$. These bounds control error probabilities. They leave the timing and energy costs of the individual read operations unspecified.

* [First.md](First.md) proves that a first read at $T$ already forces error of order at least $1/M$ at these resources and solves the leading first-read optimization for arbitrary large minus bandwidth and level count.
* [Closed.md](Closed.md) proves the false alarm estimate and gives a matching example in order for $T<1$. A single inspection on the same closed device has the stronger $4K^2/a^2$ bound.
* [Revival.md](Revival.md) gives a different spectrum where the first false light becomes arbitrarily unlikely and the chance of at least one false light across readings tends to **one**.
* [Window.md](Window.md) prices the speed of writing a record with a guaranteed response after a fixed delay. With a single flip and a single later read, optimal bandwidth times delay tends to $2\mathrm{arcosh}(1/\sqrt{\epsilon})$ at small delay for fixed worst miss probability $\epsilon$.

## 4 · Proof for a fresh source

Fix an event history with first flip $t_1\le T$. Put $t_2=\infty$ if no second flip occurs and
$$
 x=\min(t_2,T)-t_1.
$$
This is how long the pointer first experienced the minus Hamiltonian before the deadline or the next flip, whichever came first. Write $s$ for cumulative time in the minus sector. We work from time $t_1+x$, when $s=x$. Disregard histories with $x=0$, a null set. A read at the deadline is included after evolution to it.

Remove scalar phases separately along this classical history. In the minus sector the generator becomes $D=\mathrm{diag}(\pi(j-M+1))$. In the plus sector it becomes $-aP$. Define
$$
 \theta(s)=e^{-iDs}u,\qquad
 f(s)=\langle u|\theta(s)\rangle
 =\left(\frac{\sin(M\pi s/2)}{M\sin(\pi s/2)}\right)^2.
$$
The expression follows from the two uniform sums. The actual pointer at the comparison start is $\theta(x)$ up to phase. Compare it to $v(s)=Q\theta(s)$. This vector lies entirely in the lit subspace and differs initially by norm $|f(x)|$. It evolves exactly on plus intervals, since $s$ then stays fixed and $Pv=0$.

During a minus interval its differential residual has norm

```math
 \|(i\partial_s-D)v\|=\|[Q,D]\theta\|
 \le\|D\|\,|f|+|f'|.
```

If $Mx\ge1$, the unsquared sine ratio on $[x,1]$ has modulus at most $1/(Ms)$ since $\sin(\pi s/2)\ge s$. Differentiating the ratio bounds its derivative by $\pi/(2s)+\pi/(2Ms^2)\le\pi/s$. Thus $|f|\le1/(Ms)^2$, $|f'|\le2\pi/(Ms^2)$ and the residual is at most $3\pi/(Ms^2)$.

Represent each ideal inspection by a unitary copy of the binary flag into a fresh transcript bit, leaving previous transcript bits alone. This yields the same joint outcome probabilities as the projective reads. The comparison vector always writes lit, so a read preserves its description and the norm distance to the actual vector. Port flips change the common sign without changing the pointer. Between operations, variation of constants bounds accumulated norm error by the integrated residual. The cumulative variable $s$ crosses each value at most once during minus evolution. The total vector error is therefore at most

```math
 |f(x)|+\int_x^1\frac{3\pi}{Ms^2}\,ds\le\frac{1+3\pi}{Mx}.
```

The comparison need not have norm one. The projection onto transcripts containing any blank annihilates it, so the **square** of the error bounds that event probability. This avoids multiplying the error by the number of reads. Transcript bits describe measurement statistics. If physically retained, their space and operations are additional resources.

For $0\le z\le T$, independence of the next exponential waiting time gives

```math
 \Pr(t_1\le T,\ x>z)=
 \int_0^{T-z}\lambda e^{-\lambda y}e^{-\lambda z}\,dy
 = e^{-\lambda z}-e^{-\lambda T}.
```

Thus the relevant subdensity is $\lambda e^{-\lambda x}$ on $[0,T]$. With $c_0=1+3\pi$, the trivial probability bound takes over at small $Mx$. Therefore

```math
 L\le\int_0^T\lambda e^{-\lambda x}\min\{1,c_0^2/(Mx)^2\}\,dx
 \le 2\lambda c_0/M.
```

The final integral follows by splitting the positive half-line at $c_0/M$. The proof also bounds a protocol that chooses its next read solely from earlier results. To first failure, the branch with previous results all lit defines a fixed schedule.

## 5 · What this resolves

For any fixed list of late inspections, the probability of an all-lit transcript differs between the two models by at least $1-e^{-\lambda T}-L-F$ in the fresh-minus-closed direction. Only one flag needs to be accessible. A single read at time one, allowing $T=1$, already approaches the R450 limiting distinction. The zero simulator still agrees on the no-event branch for every fixed protocol. The difference here is the ability to read a physical record without looking at the port, over an interval, with disturbance included.

At unit rate and $T=0.7$, the [synthetic calculation](readers.txt) shows the joint miss probability for 65 inspections falling from 0.19330 at $M=3$ to 0.01224 at $M=48$. The bounds are conservative. **Do not start reading immediately.** After one forced jump, repeated projections onto blank at very short intervals can keep the detector blank. In the displayed model with $M=8$, a single read at time 1 misses with probability zero. With 65,536 evenly spaced reads from just after the jump through time 1, the all-blank probability is about 0.99842. This is a finite example of the quantum Zeno effect.

This is a record valid for a finite period. On the chosen grid the minus evolution alone returns the pointer at time 2. Arbitrarily durable classical memory is a separate problem. The laboratory is prepared, the interaction is supplied and the inspection window is chosen externally. Crucially the fresh noise is still postulated to operate unchanged even at large gaps. [The energy constraint](../Draft-R450/Energy.md) remains in force.

For related work see [Woods, Silva and Oppenheim on finite clocks for autonomous control](https://arxiv.org/abs/1607.04591), [Woods on ticking clocks with a register](https://arxiv.org/abs/2005.04628), [Facchi and Lonigro on analytic constraints on positive-observable decay](https://arxiv.org/abs/2309.03625) and [Facchi, Lidar and Pascazio on Zeno control](https://arxiv.org/abs/quant-ph/0303132). The specific calculations here concern a flag recording a past sign change. No experimental confirmation or priority claim is made.
