# A finite drive for the two-path vacuum echo

**R178 · A positive-energy autonomous realization of the finite comparison**  
[Guide](README.md) · [Pulse formula and two hypotheses](Pulse.md) · [Arithmetic](drive.py) · [Recorded run](drive.txt)

Can the same object that pays for hidden excitation also return close enough to a common state on the two paths for the echo to survive? In a finite model the answer is **yes**. A moving packet controls the oscillator inertia by its position. The packet can lose energy. It travels far enough to cross the whole programmed region and remains coherent to a quantified accuracy.

For the two hypotheses in [Pulse §4](Pulse.md), a single time-independent Hamiltonian per hypothesis gives these bounds.

* In a read window of width one, the actual joint state on **each** path lies within $0.0063$ in vector norm of the intended state with the same returned drive and clock. The visibility error is below $0.0126$.
* The loss of mean drive energy at that time is above $0.41$ in the two-field model. The absolute change is below $0.011$ in the one-field revival. The recoil is part of the evolution.
* With a coarse independent read time and a visible position check, acceptance exceeds $`7.2\%`$ and the conditional visibility error stays below $0.014$.

The construction is large. Its purpose is to give finite numbers and a controlled approximation. The spatial program, register, clock, coherent launch and selected standing modes are resources of this model. They have not been derived from the complete R177 matter action.

## 1. Same pulse, now operated by position

Use $\hbar=1$, one real mode of wave number 1 for each species, and the two hypotheses $b=3$ or $`b\in\{9,3/7\}`$. In the second hypothesis there is one oscillator at each of the two couplings. Adopt the settings and times of Pulse,

$$
 s=1/36,\quad h=1,\quad t=2\pi,\quad u=\pi\sqrt5/4,\quad R=2+t+u .
$$

For each species put $m_c=1+bc$, $\omega_s=1/\sqrt{m_s}$ and $\rho^2=m_s/m_h$. Use dimensionless endpoint quadratures $Q,P$, with $[Q,P]=i$. Suppressing species indices and summing the indicated terms gives

$$
 H_s=\sum_b\frac{\omega_s}{2}(Q^2+P^2),\qquad
 H_h=\sum_b\frac{\omega_s}{2}(Q^2+\rho^2 P^2).
$$

The initial state $\Omega$ is the product endpoint vacuum. Denote by $\Pi$ the projection keeping levels $0,\ldots,256$ of each endpoint number operator. On its range use $H_c^{(L)}=\Pi H_c\Pi$ with $L=256$. Form the quadratic operators before compression. The finite matrices need no exact finite-dimensional canonical commutator.

The track has sites $x_j=ja$ from $-2$ through $13$, including both ends, with $a=10^{-12}$. Use zero extension at the ends. Define

```math
 (D_a v)_j=(v_{j+1}-v_{j-1})/(2a),\qquad K=a^{-1}I-iD_a.
```

The difference is skew-adjoint and $`\|D_a\|\le1/a`$, so $0\le K\le2I/a$. Away from the ends the plane-wave symbol is $(1+\sin(ak))/a$, with unit velocity near wave number zero. The shift $1/a$ supplies a positive spectrum. The energy at launch and the finite bandwidth are both accounted for below.

A 16-state clock starts in the equal superposition $C_0$ of its energy states with generator $`Z=\mathrm{diag}(n\pi/8)_{n=0}^{15}`$. Its Fourier states give orthogonal marks at integer readings modulo 16. It runs at rate $\sqrt c$ in a region of setting $c$. The track sets the rate. Prepare an equal coherent superposition of labels $A,B$ in a visible path register. Set

$$
 c_A(x)=h\ \text{on }[1,1+t],\qquad
 c_B(x)=h\ \text{on }[1+u,1+u+t].
$$

Each function equals $s$ elsewhere. On register label $d=A,B$ the time-independent Hamiltonian is

$$
 \mathcal H_d=K\otimes I+
 \sum_j |j\rangle\langle j|\otimes
 \left(H_{c_d(x_j)}^{(L)}\otimes I+I\otimes\sqrt{c_d(x_j)} Z\right).
                                                               \tag{1}
$$

Use the direct sum of these blocks with no transitions between the register labels. There is no timed gate during flight. The physical setting is controlled by the quantum coordinate $j$. The variable $r$ below is elapsed time for the proof and for specifying the final read.

For comparison only, take the ideal trajectory $x=r$, oscillator state $\eta_d(r)$ propagated by the full $H_{c_d(r)}$ from $\Omega$, and clock state

```math
 C_d(r)=e^{-i Z\int_0^r\sqrt{c_d(v)}\,dv}C_0 .
```

In the entire window $R-1/2\le r\le R+1/2<11$ these two ideal clock states coincide, with reading $t+\sqrt{s}(r-t)$. The oscillator states are the Pulse outputs preceded by a unit dwell at $s$ and followed by a common dwell $r-1-t-u$ at $s$. The initial dwell adds a common vacuum phase. Thus the **complex overlap** $z=\langle\eta_A(r),\eta_B(r)\rangle$ is constant throughout the window and is exactly the Pulse overlap. With $s$ and $h$ as specified the one-field modulus is 1 and the two-field modulus is bounded by $\sqrt{32}/9$.

## 2. Packet and comparison state

For $\sigma=10^{-4}$ let

```math
 f(x)=\sqrt{\frac4{3\sigma}}\cos^2\!\left(\frac{\pi x}{2\sigma}\right)
 \quad(|x|\le\sigma),\qquad f(x)=0\quad (|x|>\sigma).
```

Its norm is 1. Both $f$ and its first derivative vanish at the ends of its support. Its weak derivatives have norms $`\|f'\|=\pi/(\sqrt3\,\sigma)`$ and $`\|f''\|=\pi^2/(\sqrt3\,\sigma^2)`$. Write $f_r(x)=f(x-r)$ and let $J$ take cell averages with the normalization

```math
 (Jg)_j=a^{-1/2}\int_{x_j-a/2}^{x_j+a/2}g(x)\,dx .
```

All comparison packets for $0\le r\le11$ and their one-site shifts are well inside the track. The map $J$ is a contraction. The piecewise constant reconstruction $`J^*Jg`$ differs from $g$ by at most $`a\|g'\|`$ in norm on these supports, by integrating differences within each cell. Hence $j_r=Jf_r$ differs from its normalization $\widehat j_r$ by at most $`a\|f'\|`$. Cell averaging commutes with the one-site shifts here. Averaging $f_r'$ over translations in $[-a,a]$ gives

```math
 \|D_a j_r-Jf_r'\|\le \frac{1}{2a}\int_{-a}^a |v|\|f''\|\,dv
 =\tfrac a2\|f''\|.                                               \tag{2}
```

Launch the normalized packet $\widehat j_0\otimes\Omega\otimes C_0$ on both paths. Write $\Psi_d(r)$ for the exact evolved conditional state under (1). For the proof use the **unnormalized** comparison

```math
 \Phi_d(r)=e^{-ir/a}\,j_r\otimes\Pi\eta_d(r)\otimes C_d(r).
```

Differentiation acts on a translation and on ordinary time evolutions of the oscillator and clock. It never differentiates a spatially discontinuous oscillator basis. Across the finite number of ideal switch times the comparison is continuous and piecewise differentiable, which suffices for

```math
 \|\Psi_d(r)-\Phi_d(r)\|
 \le a\|f'\|+\int_0^r\|(i\partial_v-\mathcal H_d)\Phi_d(v)\|\,dv .   \tag{3}
```

This is the fundamental theorem of calculus after conjugation by the exact unitary. Equation (2) controls the transport contribution. The following two estimates handle the other terms, including the mismatch between projection and evolution.

## 3. Switching and cutoff

**Where a packet straddles an edge.** Write $`c_*=c_d(r)`$ and $c_j=c_d(x_j)$. At each occupied site the oscillator residual in (3) contains

```math
 \Pi H_{c_*}\eta_d-\Pi H_{c_j}\Pi\eta_d
   =\Pi(H_{c_*}-H_{c_j})\eta_d+\Pi H_{c_j}(I-\Pi)\eta_d .            \tag{4}
```

Bound the first term on the full ideal Gaussian. In a partial $h$ dwell the symplectic matrix in endpoint units is

```math
 \begin{pmatrix}\cos\theta&\rho\sin\theta\\
 -\rho^{-1}\sin\theta&\cos\theta\end{pmatrix}.
```

It is a rotation conjugated by $\mathrm{diag}(\sqrt\rho,1/\sqrt\rho)$, so its operator norm is at most $1/\rho$ for $\rho\le1$. Baseline rotations before or after it preserve that bound. Thus $\langle P^2\rangle\le1/(2\rho^2)$ in the evolving ideal vacuum, and $\langle P^4\rangle=3\langle P^2\rangle^2$ for the centered Gaussian. The triangle inequality gives

```math
 \|(H_h-H_s)\eta_d\|
 \le \sum_b\frac{\sqrt3\,\omega_s}{4}(\rho^{-2}-1)<2.9
```

in both hypotheses. The visible clock adds at most $`(1-\sqrt s)\|Z\|=25\pi/16<4.91`$. These bounds multiply the norm of the occupied packet in the mismatched sites, at most one. The switch contribution is supported only within $\sigma+a$ of each of two edges in elapsed time, so its integral is below $4(\sigma+a)(2.9+4.91)$.

**Levels omitted from the packet.** For each ideal squeezed state the mean occupation at every comparison time obeys

```math
 \nu\le(\rho-\rho^{-1})^2/4\le49/32,\qquad
 q=\nu/(1+\nu)\le q_*=49/81 .
```

This uses the single excursion and the final rotation. By the even-level formula in [Pulse §2](Pulse.md), the probability of level $2m$ is at most $`q_*^m`$. The probability of exceeding 256 in at least one species is bounded by $`2q_*^{129}/(1-q_*)`$.

The second term of (4) vanishes for $H_s$. For $H_h$ only level 258 can return to the retained even levels in one application of a quadratic operator. Each species contributes an absolute matrix element $\omega_s(1-\rho^2)\sqrt{258\cdot257}/4$. The other species, if present, has norm at most one after projection. The norm is controlled by the **square root** of the omitted level probability. Thus the total residual cost through time 11 is at most

```math
 11\,\frac{2\sqrt{258\cdot257}}4\,q_*^{129/2}<2\cdot10^{-11}.
```

The final comparison with the full state adds at most $`\sqrt{2q_*^{129}/(1-q_*)}<2\cdot10^{-14}`$. This calculation justifies the number cutoff for the prescribed modes and these dwell times. It makes no limit claim about increasing the number of spatial modes.

## 4. Return error and actual energy exchange

Embed the finite states in the full endpoint basis for comparison. Combining (2)–(4) and the two normalizations of the visible packet gives, uniformly for $0\le r\le11$,

```math
 \begin{aligned}
 &\left\|\Psi_d(r)-e^{-ir/a}\widehat j_r\otimes\eta_d(r)\otimes C_d(r)\right\|\\
 &\qquad\le 2a\|f'\|+\frac{11a}{2}\|f''\|
       +4(\sigma+a)(2.9+4.91)+2\cdot10^{-11}+2\cdot10^{-14}\\
 &\qquad<\epsilon,\qquad \epsilon=0.0063 .                            \tag{5}
 \end{aligned}
```

The transport and edge terms cost less than $0.00314$ and $0.00313$ respectively. The comparison has the same visible packet on both paths at all times, and the same clock during the read window. Only the path register and the intended oscillator outputs need differ there. By the triangle inequality for overlaps, the actual complex overlap differs from $z$ by at most $2\epsilon$ in the window. This bound holds for its modulus as well. Mixing unresolved read times anywhere in the window preserves the bound because $z$ itself is constant. No path-dependent phase correction is used.

**Recoil.** The large but finite kinetic energy can change between nearly equal packet states. For either path let $P_h$ project onto its high-setting sites. During the read window the ideal packet misses those sites by a margin of at least $1/2-\sigma-a$, so $\langle P_h\rangle\le\epsilon^2$ in the exact state. Write $E_\Omega=\sum_b\omega_s/2\le1$. The conserved quantity $Z$ commutes with the entire Hamiltonian. Energy conservation therefore gives the exact mean kinetic energy debit

$$
 \langle K\rangle_0-\langle K\rangle_r=
 \left\langle (I-P_h)H_s^{(L)}+P_h H_h^{(L)}-E_\Omega
             +(1-\sqrt s)P_h Z\right\rangle_r .                     \tag{6}
$$

For the two-species hypothesis the ideal $b=9$ mode has $\nu\ge49/64$ by Pulse §4. Its probability of at least two quanta is at least $1-8/\sqrt{113}$. It has even parity throughout. Projection onto the low-setting sites and this excitation event therefore has exact amplitude norm at least $\sqrt{1-8/\sqrt{113}}-\epsilon$. On those sites the excitation costs at least $2\omega_s=4/\sqrt5$. On high-setting sites all energy terms except the subtracted vacuum baseline are nonnegative. Consequently (6) is bounded below by

$$
 \frac4{\sqrt5}\left(\sqrt{1-8/\sqrt{113}}-\epsilon\right)^2-\epsilon^2
 >0.41 .
$$

For the single-field revival the ideal output is the endpoint vacuum up to phase. The exact probability outside it is at most $\epsilon^2$. Since $0\le H_h^{(L)}\le H_s^{(L)}$, (6) lies between $-E_\Omega\epsilon^2$ and $(256+6)\epsilon^2$. Its absolute value is below $0.011$. Thus the same autonomous evolution that approximates the specified echo also transfers energy. Exact restoration of the initial energy supply is neither claimed nor required.

**Cost.** The track has $15\cdot10^{12}+1$ sites. The path register has two states and the clock has 16. Each species has 257 retained levels. For all states the total spectrum is contained in $[0,2/a+520]$, since the two oscillator contributions together are at most $2(256+1/2)$, the clock contribution is below 6 and $K$ is bounded. The real launch vector has zero mean of $-iD_a$. Its mean kinetic energy is $1/a$ and its standard deviation is at most $`\|f'\|/(1-a\|f'\|)`$ by the averaging estimate. The launch is a coherent resource with large energy spread. The spectral ceiling and this mean energy concern the specified dynamical degrees of freedom. They exclude the cost of building a track, making a vacuum, preparing the coherent state, resetting and reading an apparatus.

## 5. A finite read protocol

**One width-one window.** A visible path measurement can read either transverse quadrature of the register, giving the real and imaginary parts of the overlap up to the choice of sign. Read once at any elapsed time in $[R-1/2,R+1/2]$. The systematic error in the visibility is below $0.0126$ by (5). The 16-state clock participates in the coherent evolution and returns to a common phase state within the same norm budget. Its tick resolution alone does not select that window.

**A coarse alternative using the drive position.** To avoid demanding sub-unit timing, suppose the elapsed read time is independently uniform in $[0,11]$. Read a single binary position flag for $|x_j-R|\le 0.4$ simultaneously with the path quadrature. These measurements commute. Accept the quadrature only when the position flag is true. No hidden observation enters, and the position criterion is identical for the two paths. This sampling assumption still requires an initial launch and a final read in the stated coarse interval.

Write $P$ for the flag projection, $`p=(\|P\Psi_A\|^2+\|P\Psi_B\|^2)/2`$ and $b=\langle P\Psi_A,P\Psi_B\rangle$. The accepted complex signal is $`\int b\,dr/\int p\,dr`$. Set $w=\sigma+a$. Over the inner interval $|r-R|\le0.4-w$ of length $L_0=0.8-2w$ the ideal packet is wholly accepted, so $p\ge1-\epsilon^2$ and $|b-pz|\le2\epsilon+\epsilon^2$. On the two partial shells of total length $4w$ the ideal packet is common and the clocks match. With $`p_*`$ the ideal acceptance at that time its ideal projected overlap is $`p_* z`$. By (5), $`|p-p_*|\le2\epsilon`$ and $`|b-p_*z|\le2\epsilon`$, giving $|b-pz|\le4\epsilon$. Outside these intervals the ideal packet is rejected, so $p\le\epsilon^2$ and $|b-pz|\le2\epsilon^2$ even when the ideal clocks differ. Hence

```math
 \Pr(\mathrm{accept})\ge \frac{L_0(1-\epsilon^2)}{11}>0.072,\qquad
 \left|\frac{\int b\,dr}{\int p\,dr}-z\right|
 \le\frac{L_0(2\epsilon+\epsilon^2)+16w\epsilon+22\epsilon^2}
          {L_0(1-\epsilon^2)}<0.014 .
```

This is an error bound for the conditioned data. It includes leakage into the selected position interval. With independent fresh runs and identical timing laws for both quadratures, use the first 900 accepted measurements of each. If the trial cap is 18,000 per quadrature, the chance of obtaining fewer than 900 is at most $e^{-60}$ per quadrature. Indeed for the acceptance count $S$, apply Markov's inequality to $e^{-S/3}$ and use $1-e^{-1/3}\ge5/18$. For the first 900 accepted values per quadrature the Pulse sampling bound gives probability at most $4e^{-4.5}$ that either estimate misses its conditional mean by more than $0.1$. Equivalently, couple to an unlimited independent sequence and add the event of exhausting the cap. With probability at least $1-4e^{-4.5}-2e^{-60}$, the modulus estimate is within $0.014+\sqrt2/10$ of the ideal one. The threshold $0.81$ then separates the two specified hypotheses.

## 6. What the construction assumes

The control is a static spatial variation of both the hidden inertia and the visible clock rate. The branch choice selects one of two fixed locations for that variation. A freely evolving scalar clock in the full field theory need not realize this dependence on a quantum track coordinate. The construction proves a finite autonomous implementation of the prescribed oscillator echo in this enlarged model. It leaves open the origin of the coupling, feasible energy densities, gravity of the apparatus, losses into other modes and access to the required preparations. Each fresh launch assumes its own correctly initialized endpoint vacuum. Uncontrolled path records, apparatus noise or unknown modes can invalidate the stated error bound.

The [calculation](drive.py) verifies rational upper and lower bounds, including the square-root cutoff error and the finite sampling margins. It also checks the differentiation and switch bookkeeping on a small example. The written estimates apply to the full track without a site-by-site simulation.
