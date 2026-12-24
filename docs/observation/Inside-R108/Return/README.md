[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R108/Return/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A causal return path for 72 pointer bits

[R108](../README.md)

Three pointers with $2^{24}$ bins each contain 72 classical bits in their reading basis. Suppose they have already been written at remote stations. Can the readings reach a central observer while retaining the error margin of the measurement?

**Yes for a specified set of waveguides.** Each bit controls one local source. The receiver uses its own clock and one memory spin. In the continuum model no choice at the source affects the receiver before a null signal could arrive. The chance of any wrong bit is below $4\times10^{-9}$ per word for every prescribed scale history $1/2\le R\le3$. The receiver needs no estimate of $R$. This is an additional error conditional on having the records to send.

The construction uses a finite region, finite clocks, finite mean energy and an infinite set of field modes. A separate finite matrix approximation has explicit errors. Exact causality belongs to the continuum description. No nontrivial finite-dimensional autonomous system with a time-independent Hamiltonian can have an exactly sharp signal front. Its outcome probabilities are finite sums of exponentials, so two such functions agreeing on an initial open interval agree forever. Section 8 proves that the peak energy times distance scales as the reciprocal of the target bit error for this protocol.

## 1. Use the inside of the light cone

Take light speed and $\hbar$ equal to one. Let $d$ denote comoving endpoint separation, $t=\tau/d$ elapsed proper time in separation units, and $z$ comoving distance along the guide in the same units. The induced metric is $d^2(-dt^2+R(t)^2 dz^2)$. Set

$$
u(t)=\int_0^t \frac{ds}{R(s)},\qquad
\ell=32,\qquad z_S=15.5,\qquad z_R=16.5.
$$

Assume an independent lossless, massless scalar line on $`0<z<\ell`$ with fixed zero boundary values. Its action is $`\tfrac12\int[(\partial_u\phi)^2-(\partial_z\phi)^2]\,du\,dz`$. This is the two-dimensional minimally coupled scalar action in the stated metric. Thus disturbances propagate at unit speed in $u$. The extra guide length on either side keeps reflections away. A physical installation would have to provide this length, the supports, and isolation between guides.

The retarded Green function before any reflections is $1/2$ everywhere **inside** the future cone and zero outside. Integrating the two first-order characteristic equations of the wave equation gives this step response. Equivalently, for later $t$ and earlier $s$ the free commutator is

```math
[\phi(z,t),\phi(z',s)]=-iG(z,z';u(t)-u(s)),\qquad
G(z,z';v)=\tfrac12\,\mathbf 1_{v>|z-z'|}.
```

The displayed formula applies away from the front and before a reflected path can arrive. At $0\le t\le8$ the conformal duration is at most 16 and the shortest reflected path between any of the two sites and themselves is 31.

Use a positive source pulse of unit proper-time area in these units near $t=1$ and a receiver pulse near $t=6$. Each has half-width $1/2$ and clock offset at most $1/8$ in the ideal translation comparison. The minimum conformal separation of the two complete intervals is $(5-2(1/2+1/8))/3=1.25>1$. Hence the signal coefficient is **exactly $1/2$** across the whole receiver pulse for every allowed history. This property of a one-dimensional line is central. A freely radiating three-dimensional pulse generally needs a different protocol.

## 2. Put both switches in the Hamiltonian

Use wave numbers $k_n=\pi n/\ell$ for $n\ge1$, the Dirichlet modes and the vacuum-subtracted conformal energy

$$
H_f=\sum_n k_n a_n^\dagger a_n,\qquad
\phi(z)=\sum_n c_n(z)(a_n+a_n^\dagger),\qquad
c_n(z)=\frac{\sin(k_n z)}{\sqrt{\ell k_n}}.
$$

The point field is used as a quadratic form. Section 5 constructs the propagation by a cutoff limit. There is no zero mode. Initially the field is in its vacuum independently of the clocks and data.

For each endpoint take a clock coordinate $c$ of period 16 with $P=-i\partial_c$. Keep modes numbered $1,\ldots,2K+1$, $K=10^{23}$, of energies $\pi n/8$. Hats denote compression to these modes. Define the periodized pulse, zero outside its indicated support in a period,

$$
f(y)=\frac{128}{35}\cos^8(\pi y),\qquad |y|\le 1/2 .
$$

It has integral one and height below 4. The source observable $Z_S$ has eigenvalue $s=+1$ or $-1$ for the two bit values. $Z_R$ is Pauli $Z$ on the receiver, initially in the $+1$ eigenstate of $X$. Put

$$
\alpha=2^{18},\qquad \beta=\frac{\pi}{2\alpha},\qquad
B_S=\alpha\widehat f(c_S-1)Z_S,\qquad
B_R=\beta\widehat f(c_R-6)Z_R .
$$

The shorthand for compression means compress the translated multiplication operator. With $B=4(2^{18}+1)$ we have $`\sum_j\|B_j\|\le B`$. The dimensionless generator, with proper energy obtained by division by $d$, is

$$
H(t)=P_S+P_R+\frac{H_f}{R(t)}+
B_S\phi(z_S)+B_R\phi(z_R)+\ell B^2 I .
$$

Only the background scale is time dependent. The two contacts use separate clock coordinates. Each begins in the normalized band projection of

$$
e^{i\pi(K+1)c/8}\chi(c),\qquad
\chi(y)\ \propto\ \cos^8\left(\frac{\pi y}{2b}\right)\mathbf 1_{|y|\le b},
\qquad b=1/8 .
$$

The initial clock alignment and blank receiver are resources. The constant energy floor is included in the budget and cannot do switching work.

The receiver reads $-Y_R$ in the interval $7\le t\le8$. For three pointers, use their 72 commuting binary projectors in the recorded basis to define the source signs on 72 parallel lines. These are local contacts only if the relevant records are already available there. The sender labels commute with the evolution. A superposed input gives the usual bin probabilities in a joint comparison with the sender. This operation communicates a reading basis and can destroy coherences between distinct readings.

## 3. Signal and noise for translating clocks

First extend each clock to all integer modes. Along each characteristic $c_j=t+y_j$ the apparatus acts with real pulses $f_j(t)=f(t+y_j-t_j)$ where $t_S=1,t_R=6$. Work in the field interaction picture and define $`F_j=\int f_j(t)\phi(z_j,t)\,dt`$. Each time-ordered contact equals the exponential of its integrated linear generator times a scalar phase. This follows by multiplying infinitesimal Weyl displacements whose commutators are scalars. Its self-phase is independent of the sign since $Z_j^2=I$.

The separated contacts give $[F_R,F_S]=-i/2$. Conjugating $F_R$ by the source evolution replaces it by $F_R-s\alpha/2$. The receiver therefore undergoes a known spin rotation with vacuum dephasing. With $V=\langle0|F_R^2|0\rangle$, the exact conditional mean is

```math
\langle -Y_R\rangle_s=s\sin(\alpha\beta)\,e^{-2\beta^2 V}.
```

Indeed the two receiver eigenstates see the relative displacement from $2\beta F_R$, whose vacuum characteristic function is $e^{-2\beta^2 V}$. Our product $\alpha\beta=\pi/2$ gives a bit error at most $\beta^2 V$.

**Uniform noise bound without a derivative of the metric.** Write $I_n=\int f_R(t)e^{ik_nu(t)}dt$. Then

```math
V=\sum_{n\ge1}\frac{\sin^2(k_n z_R)}{\pi n}|I_n|^2,\qquad
\sum_{n\ge1}|I_n|^2\le\ell\int R f_R^2\,dt<8\ell .
```

For the latter inequality extend the real function $R f_R$ by zero in $u$ on an interval of length $2\ell$ and apply Parseval using both signs. The pulse has $\int f^2=(128/35)^2\binom{16}{8}/2^{16}$. Also $|I_n|\le1$. With $\theta=\pi z_R/\ell$, partial geometric sums of $\cos(2n\theta)$ have magnitude bounded by $1/|\sin\theta|$. Partial summation gives the same bound after division by $n$. Thus

$$
V\le \frac1\pi\left[
\frac12\left(\sum_{n=1}^{511}\frac1n+\frac1{|\sin\theta|}\right)
+\frac{8\ell}{512}\right]<1.42.
$$

The reference error is below $5.2\times10^{-11}$ per bit. This estimate holds for every occupied pair of offsets, so no clock conditioning or postselection is needed.

## 4. A positive energy account

For a normalized state write $E=\langle H_f\rangle$. Since $\sum_n c_n(z)^2/k_n\le\ell/6$, annihilation-operator Cauchy–Schwarz gives

$$
|\langle B_S\phi(z_S)+B_R\phi(z_R)\rangle|
\le 2B\sqrt{\ell/6}\sqrt E
\le\frac{E}{2R}+\ell B^2 .
$$

Consequently $H\ge P_S+P_R+H_f/(2R)$. This is a positive energy model despite the signs. Vacuum subtraction and the material energy floor are choices.

There is a cutoff-independent field bound even if $R$ varies rapidly. In the Heisenberg picture the oscillator equation is linear with an operator-valued drive. On the initial vacuum product vector $\psi$ it gives

```math
a_n(t)\psi=-i e^{-ik_nu(t)}\sum_{j=S,R} c_n(z_j)
\int_0^t e^{ik_nu(v)} B_j(v)\psi\,dv .
```

Here $B_j(v)$ is the fully evolved operator. For vector-valued integrands one can sum over both signs in Parseval and keep the factor of two. The triangle inequality across the two sources gives, for $0\le t\le8$,

```math
\sqrt E\le \sum_j\left(2\int_0^t R(v)\|B_j(v)\psi\|^2dv\right)^{1/2}
\le\sqrt{48}\,B .
```

This argument retains the response of clocks and spins to the field. The estimates hold first for finite mode cutoffs with full oscillator spaces and then in the limit. They yield $\langle H\rangle<2K$ at all times for one guide. In static geometry total energy is conserved. For a differentiable changing scale the work rate at finite cutoff is $-R'(t)E/R^2$ in dimensionless units. The mean-energy bound does not need a bound on that derivative.

## 5. The point limit and the signal front

Start with modes $n\le M$ coupled and all other modes freely evolving. The interaction-picture Dyson series converges on finite-particle vectors. A field insertion on the sector through $m$ quanta has norm at most $`2\max_j\|c(z_j)\|_2\sqrt{m+1}`$ there. Iterating gives factorial convergence after time ordering. Equivalently take a particle cutoff first and pass to the limit on this dense set in both time directions.

For two mode cutoffs with smaller value $M$, use the derivative of the overlap of their solutions with the same initial state. Only the difference interaction remains. For any vectors $\xi,\zeta$, a source term with coefficients $c_n$ obeys

```math
|\langle\xi,B_j\phi\,\zeta\rangle|\le
\|B_j\|\,\|c/\sqrt k\|_2
\left(\|\sqrt{H_f}\xi\|\|\zeta\|+\|\xi\|\|\sqrt{H_f}\zeta\|\right).
```

On the omitted tail $`\|c/\sqrt k\|_2\le\sqrt{\ell/(\pi^2 M)}<2/\sqrt M`$. Thus for the initial vacuum preparation the squared distance between solutions is bounded by

$$
4T B(7B)\frac{2}{\sqrt M},\qquad T=8.
$$

This proves uniform norm convergence. For any initial finite-energy vector add its initial $\sqrt E$ to the bound in section 4. Applying the argument also to reverse propagation gives a unitary limit by density. Field energy bounds pass by lower semicontinuity. The static limit conserves the energy form as well. To see this for fixed initial vacuum data, the bounded operators $B_j(v)$ in the cutoff evolutions converge strongly by both propagation limits. The integrands in section 4 converge in vector $L^2$, so Parseval gives convergence of the full list $`(\sqrt{k_n}a_n(t)\psi)_n`$ in squared-sum norm. The varying final projections onto retained modes converge to identity. This gives convergence of $E$, and hence convergence of the interaction expectations by the form bound and approximation with a fixed finite set of modes. In differentiable geometry with integrable $R'$ the same argument passes the integrated work law to the limit.

**Exact absence of early information.** A spectral cutoff by itself would give the wrong argument. Instead, average each point over a nonnegative smooth spatial mollifier of integral one and radius $\epsilon$. Its coefficients have the same bound $1/\sqrt{\ell k_n}$ and converge to the point coefficients in the weighted norm $`\|c/\sqrt k\|_2`$. The preceding overlap argument gives the same point limit. If $u(t)<1-2\epsilon$, every pair of interactions at opposite sites up to $t$ is spacelike separated. The free commutator vanishes there and the two local clocks commute. The interaction-picture Dyson series therefore factors into commuting source and receiver unitaries. The source factor cancels out of every receiver statistic. Smooth smearing makes the field coefficient vectors square summable for this step. Sending $\epsilon$ to zero proves no sender dependence for $u(t)<1$. The earliest null delay lies between $d/2$ and $3d$ in proper time. This statement holds at fixed metric and with independent initial resources. The field's vacuum correlations are included.

**Explicit finite approximation.** Take $M=10^{84}$ and restrict total oscillator excitation to at most $L=10^{18}$. The mode tail above costs less than $10^{-13}$ in norm. For the retained coefficients $`\|c\|_2^2\le (1+\lceil\log_2 M\rceil)/\pi<100`$. On the vacuum the order-$`m`$ Dyson term is bounded by $X^m/\sqrt{m!}$ with $X=2TB\cdot10$. The particle cutoff agrees through order $L$, and $L>12X^2$ bounds the difference of tails by $4\cdot2^{-L}$ using $m!\ge(m/e)^m$. Hence any bit probability changes by less than $2\times10^{-13}$. Before arrival, two sender choices differ by at most twice this tolerance in any receiver event in the finite approximation. These large cutoffs suffice. Smaller choices may work.

## 6. Replace the translating controls by the finite clocks

The ideal clock used in section 3 has both signs of momentum. Here we bound the error from replacing both clocks by the positive finite bands of section 2. Work first at any finite mode cutoff with full oscillators. All estimates below are uniform in this cutoff.

**Offset derivatives.** Remove carrier phases and use the interaction picture for the free field. For each pair of spin signs the field along a characteristic is a normalized coherent vector

$$
\psi(y)=e^{i\Phi(y)}|a(y)\rangle,\qquad
a_n=-i\sum_{j=S,R}c_n(z_j)\int_0^t h_j(v)e^{ik_nu(v)}dv ,
$$

where $h_j$ are the two signed pulses including strengths. The scalar $\Phi$ is, up to sign convention, half the ordered double integral of the drives against the field commutator kernel. For either offset derivative, through $l=8$ including order zero,

```math
\|\sqrt k\,\partial^l a\|_2\le 2\cdot10^6\,26^l,\qquad
\|\partial^l a\|_2\le 7\cdot10^6\,26^l,\qquad
|\partial^l\Phi|\le 3\cdot10^{12}\,52^l .
```

Indeed the first seven derivatives of the pulses vanish at their edges. Their weak derivatives through order eight are bounded by $4(8\pi)^l$ on supports of length one, by the cosine expansion. Apply the real Parseval bound to the truncated exposures for the first two estimates, using $k_1=\pi/\ell$. The truncated commutator obeys $|G_M|<3$. Its product of three sines expands into four sine sums with coefficients of magnitude $1/(2\pi)$. Each $\sum_{n=1}^M \sin(nv)/n$ has magnitude at most $1+\pi$. Reduce to $`0<v\le\pi`$, bound terms up to $\lfloor1/v\rfloor$ by $v$ each, and use partial summation with geometric-sum bound $1/\sin(v/2)\le\pi/v$ on the rest. Thus the differentiated phase integral costs at most $24(\alpha+1)^2 52^l$.

Use the coherent overlap as a generating function for derivative norms. Its exponent for two offset arguments $v,w$ on the same axis is

```math
i(\Phi(w)-\Phi(v))-\tfrac12(\|a(v)\|^2+\|a(w)\|^2)+\langle a(v),a(w)\rangle.
```

Any derivative of this exponent, of total order $m>0$ and order at most eight per argument, is bounded by $`C\,52^m`$, $C=2\cdot10^{14}$, by the product rule. Differentiate the overlap $j$ times in each argument and evaluate at $v=w$. The result is $`\|\partial^j\psi\|^2`$. The exponential derivative sums over partitions of $2j$ labels. Their number is at most $(2j)!$ since each partition can be encoded by permutation cycles in increasing cyclic order. Using $\sqrt{(2j)!}\le16^j$ through $j=8$ gives $`\|\partial^j\psi\|\le(16\cdot52C)^j`$.

The normalized clock envelope derivative norms through order eight are bounded by $101^j$ from the finite cosine expansion on its support. Thus after multiplying by both envelopes the ordinary derivative norms in either direction are bounded by $D^j$, $D=16\cdot52C+101$. In the $\sqrt{H_f}$ norm use $a_n^{\rm op}|a\rangle=a_n|a\rangle$ and differentiate this product. The bound becomes $2\cdot10^6(D+26)^j$. Orthogonality of the spin labels retains both estimates for superpositions.

**Compare the full and band evolutions.** If $\Pi$ retains both clock bands, write $\Psi$ for the translating solution. Parseval and a sum over the two clock offsets give

```math
\|(1-\Pi)\Psi\|\le\epsilon=q D^8,\qquad
\|\sqrt{H_f}(1-\Pi)\Psi\|\le\epsilon_E=q\,2\cdot10^6(D+26)^8,\qquad
q=2\left(\frac8{\pi(K+1)}\right)^8 .
```

The free generators commute with $\Pi$. In the derivative of the overlap of the band solution with $\Psi$, only the coupling between the retained and discarded sectors contributes. Use the form estimate of section 5 on the band solution and $(1-\Pi)\Psi$. Including the initial normalized projection, the squared vector error is bounded by

$$
(2\epsilon)^2+2TB\cdot3\left(7B\epsilon+\epsilon_E\right)<10^{-24}.
$$

The factor $3$ bounds $\sqrt{\ell/6}$. This comparison avoids treating a point field as a bounded operator. The ideal coherent solutions converge as the mode cutoff increases by Parseval for the amplitudes and bounded convergence of the commutator kernel in the phase integrals. Thus the finite-clock error is below $10^{-12}$ in the continuum, including during the flight.

For a fixed source word, a union bound over the 72 labels now gives

$$
\Pr(\text{some wrong bit})\le72(1.42\beta^2+10^{-12})<4\cdot10^{-9}.
$$

The bound also holds when adding the finite approximation cost per bit. No statistical independence of the input labels is required.

## 7. The transported energy is observable in the model

At $t=3$ the ideal source is finished and the receiver has not started. The first standing mode has coherent amplitude of magnitude at least

$$
\frac{\alpha}{\sqrt\pi}\cos(\pi/64)\cos(\pi/32)>\alpha/2 .
$$

The first cosine is the spatial sine factor. The second follows by projecting the positive unit-area pulse onto the middle phase of an arc of width at most $2\pi/32$. The occupation of this coherent mode is Poisson with mean $\mu>\alpha^2/4$. Its probability of falling below $\alpha^2/8$ is at most $4/\mu$ by the variance bound. This holds for every offset and sign. Restoring the finite clocks gives

$$
\Pr\left(\frac{H_f}{Rd}>\frac{2.8\cdot10^8}{d}\right)
\ge 1-\frac{16}{\alpha^2}-10^{-12}>1-10^{-9}.
$$

This standing-mode test is an energy certificate. The receiver uses only its own spin. At $t=0,3$ the ideal contact multipliers vanish on the corresponding packets. Therefore $`\sum_j\|B_j\Psi_{\rm band}\|\le B\,10^{-12}`$ at those times, by the uniform vector comparison and contraction on projection. The interaction expectation is bounded by $`2\sqrt{\ell/6}\,(7B)B\,10^{-12}<50`$. In static geometry, conservation then shows that the two clocks together have given up more than $2.7\cdot10^8/d$ of mean proper energy by $t=3$.

**A necessary cost for this protocol.** Allow $0<\alpha\le2^{18}$ and $0<\beta\le1$ with arbitrary product and the same pulse and readout. All clock bounds still hold. The same first-mode projection gives $V>1/4$ for the receiver. If the finite-clock bit error is at most $6\cdot10^{-11}$, the translating error is at most $p=6.1\cdot10^{-11}$. Even after averaging over offsets, section 3 implies

$$
|\sin(\alpha\beta)|e^{-\beta^2/2}\ge1-2p.
$$

Thus $|\alpha\beta|>1.56$ and $\beta^2\le-2\log(1-2p)\le4p/(1-2p)$. This forces $\alpha^2>9.9\cdot10^9$. The preceding energy argument then requires a wave energy exceeding $4\cdot10^7/d$ with probability above $1-2\cdot10^{-9}$. Other carriers, pulse shapes or receiver measurements need their own accounting.

## 8. A sharp scaling law within the model

Use the peak mean proper energy $E_{\rm peak}$ of the modeled line, both clocks and contacts. Consider this single-pulse sign protocol with fixed support lengths, nonnegative unit-area pulses and bounded receiver strength. Require both a final error at most $p$ per bit and a vector distance at most $p$ from the translating-clock comparison throughout the experiment. In the high-reliability limit the least sufficient energy has order

```math
\boxed{E_{\rm peak}\,d=\Theta(1/p).}
```

Here the delay is fixed in units of $d$. The two bounds concern the specified protocol and the comparison requirement. Different encodings, input field states or collective receiver measurements could have a different cost.

**Lower bound.** The reference error is at most $2p$. For any nonnegative unit-area pulse in the stated width the first-mode estimate gives $V>1/4$. The section 7 noise argument forces $\alpha^2=\Omega(1/p)$ and the transported first-mode energy then exceeds a fixed multiple of $\alpha^2/d$ with probability tending to one. Section 4 bounds the total Hamiltonian below by half the free field energy. Consequently $E_{\rm peak}d=\Omega(1/p)$. The bounds in sections 4 and 7 apply here with the actual maximum switch strengths used to set $B$.

**Upper bound.** For this asymptotic construction use tenth powers in both the pulse and the packet, normalized as before. This gives nine continuous derivatives and leaves the arrival windows unchanged. The numerical example in sections 1–7 retains its eighth powers. Choose $\alpha$ a sufficiently large fixed multiple of $p^{-1/2}$ and $\beta=\pi/(2\alpha)$. The variance is bounded uniformly by Parseval, so the reference error is below $p/2$. Recalculate $B=O(\alpha)$ using the new pulse height. It remains to show that a clock bandwidth of order $\alpha^2$ suffices. We retain the oscillating phase when estimating the Fourier tail.

Fix a spin branch, one clock offset axis, the other offset and any observation time. Use the carrier-removed variables of section 6. Write $F(v,w)$ for the exponent of the coherent overlap there. Uniformly in the metric and field cutoff,

```math
\mathrm{Re}\, F\le0,\qquad
|\partial_w^j F|\le C_*\alpha^2\quad (1\le j\le9).
```

Indeed all coherent amplitude derivatives through order nine are $O(\alpha)$ in both norms, by the same Parseval argument. The ordered commutator phase derivatives are $O(\alpha^2)$ by the uniform sine-sum bound. The constants depend on the fixed shape. No time derivatives of $R$ enter.

The squared norm of the Fourier coefficient at offset index $n$ on this axis is proportional to

```math
\int\!\!\int A(v,w)\exp\!\left(F(v,w)-i\omega_n(w-v)\right)\,dv\,dw,
\qquad \omega_n=\pi n/8,\qquad A(v,w)=\overline{\chi(v)}\chi(w).
```

The constant of proportionality is set by the period. The other packet contributes its normalized weight on integration over the other offset. For the squared field energy norm of the coefficient, multiply $A$ by $`\langle\sqrt k\,a(v),\sqrt k\,a(w)\rangle`$. The latter factor and its derivatives through order eight are $O(\alpha^2)$.

Take $K=\lceil c\alpha^2\rceil$ for fixed $`c>16C_*/\pi`$. For $|n|>K$ put $D_n=\partial_w F-i\omega_n$. Then $|D_n|\ge|\omega_n|/2$. The reciprocal and each of its first eight $w$ derivatives are $O(|n|^{-1})$. This follows by repeatedly differentiating $D_nD_n^{-1}=1$, using $|\partial_w^jD_n|=O(\alpha^2)=O(|n|)$ for $1\le j\le8$.

Integrate by parts eight times in $w$, each time replacing the amplitude by $-\partial_w(A/D_n)$. Boundary terms vanish by the packet zeros. The exponential has modulus at most one. Thus the two squared coefficient norms are respectively $O(|n|^{-8})$ and $O(\alpha^2|n|^{-8})$. Sum the tails and use both axes to obtain

$$
\epsilon=O(K^{-7/2}),\qquad \epsilon_E=O(\alpha K^{-7/2}).
$$

The squared clock comparison error in section 6 is now $O(K^{-7}+\alpha^2 K^{-7/2})=O(\alpha^{-5})$. Its square root is $o(p)$, so both accuracy requirements hold for sufficiently small $p$. Section 4 gives $E_{\rm peak}d=O(K+\alpha^2)=O(1/p)$, completing the upper bound. These asymptotic estimates are independent of the particular conservative constants checked for the finite example.

## 9. Size and limitations

For separation $d=2\cdot10^{43}$ and sample interval $A=10^{60}$ in fixed units, reception finishes within $1.6\cdot10^{44}$ after launch. The 72 guides and clocks together have mean proper energy below $144K/d<10^{-17}$ in this model. The full guide length $32d$ per bit, a common start, the fixed contacts, perfect boundaries, the initial vacuum, 144 prepared clocks and no unwanted coupling are assumptions. Identical bits can also be sent from different stations if the geometry and delay guarantees apply to each link. Storing the outputs indefinitely, deciding from them and powering a reset are separate tasks.

For example, records available at $\tau=9A/4$ can reach the receiver well before $\tau=3A$. If the initial record is wrong with probability at most $p_0$, communicated labels support a decision with error at most $p_0+4\cdot10^{-9}$ provided the same decision rule is used, the input labels are available and the channel assumptions hold in the combined experiment. No independent-error assumption is needed.

This solves transfer of available records on a prescribed background. It does not produce the initial spatially distributed measurement, include the stress of a material realization or solve the gravitational response. In particular, changing a metric instantaneously through a spatially averaged energy could itself spoil a signaling argument. The causal theorem compares different sender choices **at the same metric**.

Run `python -B check.py` with standard Python. The inequalities use integer and rational bounds. The last three lines before PASS independently sum 4096 standing modes at constant $R$ as a diagnostic. They use the exact transform of the pulse, $\mathrm{sinc}(\xi)\prod_{j=1}^4(1-\xi^2/j^2)^{-1}$ with $\mathrm{sinc}(\xi)=\sin(\pi\xi)/(\pi\xi)$ and removable values filled from the cosine series. The measured quantity in that replay is the **integrated commutator** $G=1/2$ and the calculated coherent energy divided by $\alpha^2$ agrees with $R\int f^2/2$ for the two outgoing waves. The expected output is in `results.txt`. The estimates are analytic and have no Lean verification.
