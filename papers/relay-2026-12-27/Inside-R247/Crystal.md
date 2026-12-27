# One atom couples to the wave. The whole body recoils.

**Daniel John Murray · Bounded Observer · R247 · Analytical model**

[Guide](README.md) · [Why exact restoration fails](Recoil.md) · [What to remember](Tag.md) · [Rational certificate](certificate.py) · [Numerical checks](crystal.py)

Does the nearly invisible loss of motion require a device that selects a different interaction for every incoming momentum? Here a single vertex, one storage gap and one duration work across the entire input distribution. The vertex acts at one tagged site of a harmonically bound body. It uses one selected plane mode, so it is spatially extended in its radiation content. It is an engineered interaction. A derivation of a local relativistic quantum field theory is outside this result.

## 1 · Model and claim

Let $L$ be even, $N=L^3$, $\hbar=1$. The moving body has one centre coordinate $X$ and momentum $P$ on a ring of circumference $2\pi$, with energy $G_N(P)=N f(P/N)$. Take $f(p)=\sqrt{7+p^2}$. Its velocity at $p=3$ is $v=3/4$ and its limiting speed is one. A second dispersion supplies a mode of momentum $k=1$ and energy $c k=1/2$. The storage level has energy $w=1/4$ and no independent momentum. These values satisfy $w+ck=vk$. They are chosen inputs.

There is one scalar displacement per site of a periodic cubic graph, with unit masses and unit nearest-neighbour spring coefficients for the internal motion. Remove the common translation mode. The internal Hamiltonian $A$ is the sum of harmonic mode energies above the ground. With one forward bond per site and positive coordinate direction, even for $L=2$, the nonzero frequencies are

$$
 \Omega_q=2\sqrt{\sum_{i=1}^3\sin^2(\pi q_i/L)},\qquad q\in(\mathbb Z/L)^3,\quad q\ne0.
$$

We prescribe the separate collective dispersion and internal graph. The three graph indices are labels of the harmonic solid. The selected recoil is along one physical axis. The construction assumes a product description of centre and internal modes. It does not derive mass-energy coupling of internal states to the centre.

Write $r_1$ for displacement of the tagged site relative to the centre, $a$ for the selected mode and $\sigma_+$ for the storage excitation. Switch on

$$
 gV=g\big(\sigma_+ a^\dagger e^{-ik(X+r_1)}
                +\sigma_- a e^{ik(X+r_1)}\big),\qquad g=L^{-3/2}.
$$

The two channels (empty, vacuum) and (charged, one wave) form an invariant sector because wave number of quanta minus storage occupation is conserved. The interaction is bounded with norm $g$ on this sector. Total linear momentum is exactly conserved. Throughout, the body to be compared includes centre and all internal vibrations. The storage and radiation are the outputs. The external switch is accounted for in mean work. An autonomous return of the switch or a working ticking clock has not been assumed.

Start with the uniform classical mixture over $P_j=3N+(j-L/2)k$, $1\le j\le L$, internal ground, both outputs empty. The velocities differ from $3/4$ by $O(L^{-2})$. The initial energy above the minimum of $G_N(P)-vP$ is at most $k^2/(8\sqrt7 L)$ by the curvature bound $f''\le1/\sqrt7$. Its laboratory kinetic energy is extensive. No input label is retained at first.

**Result.** At time $T=\pi/(2gF_N)$, where $F_N$ is the ground-state displacement amplitude below, the probability of charging tends to one. The body trace distance from its initial state is $(1+o(1))/L$. The absolute mean switching work and residual mean vibrational energy are $O(L^{-2})$. The centre spends $3/4+o(1)$ in mean laboratory energy. Recording initial momentum parity instead makes the change detectable with probability tending to one.

## 2 · The part of the response outside the internal ground state

In the fixed total momentum block subtract $G_N(P_j)$ from the energy. The Hamiltonian now reads $H=A+W$ with $W=D_j\Pi_e+gV$, where $\Pi_e$ projects onto the charged channel and the centre shift in $V$ is implicit. The detuning is

$$
 D_j=G_N(P_j-k)-G_N(P_j)+vk,\qquad
 |D_j|\le \frac{k^2(L-1)}{2N\sqrt7}.
$$

For the bound, integrate the velocity difference over the step. The interval in units of $k$ is $[j-1-L/2,j-L/2]$. It does not straddle zero in its interior for even $L$, so the mean absolute offset is at most $(L-1)/2$. For $f(p)=p^2/2$ and a compatible central velocity, the exact mismatch is $k^2((L+1)/2-j)/N$.

Let $\Pi$ project onto the two internal-vacuum channels and $Q=1-\Pi$. The harmonic vacuum is Gaussian. In real normal coordinates $r_1=\sum_q b_q x_q$ with the sum of $b_q^2$ in any degenerate frequency subspace equal to its multiplicity divided by $N$, by translation symmetry of the graph. Thus

$$
 V_N=\langle r_1^2\rangle=\frac1{2N}\sum_{q\ne0}\frac1{\Omega_q},\qquad
 F_N=\langle e^{-ikr_1}\rangle=e^{-k^2V_N/2}.
$$

The inverse restricted to nonvacuum modes in $B=A^{-1}QV\Pi$ exists for each finite graph. A bound by the smallest frequency alone would lose the rate needed here. A displaced oscillator vacuum has mean occupation $k^2 b_q^2/(2\Omega_q)$ in mode $q$, as seen by conjugating momentum by $e^{-ikr_1}$. For a nonempty vibration configuration of occupations $n_q$,

$$
 (\sum n_q\Omega_q)^{-2}\le\sum n_q/\Omega_q^2 .
$$

Averaging and noting that the two initial channels have orthogonal destinations gives

```math
 \|B\|^2\le \Lambda_N^2=\frac{k^2}{2N}\sum_{q\ne0}\Omega_q^{-3}.
```

To see the scaling, group the centered indices by maximum absolute component $r$. There are at most $26r^2$ indices at radius $r$ and $\Omega_q\ge4r/L$. Hence $V_N\le13/16$ and $\Lambda_N^2\le(13k^2/64)\sum_{r=1}^{L/2}1/r$. These nonoptimal constants suffice. The bound on $V_N$ follows from $(13/(4L^2))\sum_{r=1}^{L/2}r$ for $L\ge2$.

## 3 · A uniform bound on the full evolution

Put $J=\Pi W\Pi$. Starting in $\Pi$, the difference between the exact evolution and $e^{-itJ}$ comes from $gQV\Pi$. Integrate the derivative of $e^{-iH(t-s)}B e^{-isJ}\Pi$ in $s$. Since

$$
 HB-BJ=QV\Pi+WB-BJ ,
$$

Duhamel's identity gives

```math
 \|(e^{-iHt}-e^{-itJ})\Pi\|
 \le g\Lambda_N[2+2t(g+|D_j|)] .
```

The derivative is legitimate because the finite-dimensional input of $B$ maps into the domain of $A$ and $W$ is bounded on the invariant sector. No perturbative rate or limit in which a photon continuum is assumed comes into this bound. At $T$ the error $e_L$ using the largest detuning is $O(L^{-3/2}\sqrt{\log L})=o(1/L)$. Vector norm error bounds the trace distance of pure outputs, survives discarding systems and can be averaged over the classical preparation.

This estimate also holds for a finite compression to any finite number of oscillator number states containing the vacuum, using the **compression of the full vertex**. The projected matrix element is unchanged and the sum bounding $\Lambda_N$ only decreases. Keep both total-momentum channels for each prepared label. This gives finite matrix models. Exponentiating a truncated displacement coordinate instead changes the vertex slightly. Our small numerical calculation uses the latter convention and checks convergence across cutoffs.

## 4 · Return, readout and work

The projected Hamiltonian has off-diagonal entry $gF_N$ and diagonal entries zero and $D_j$. Its success probability is

$$
 p_j=\frac{\sin^2((\pi/2)\sqrt{1+z_j})}{1+z_j},\qquad
 z_j=(D_j/(2gF_N))^2=O(1/L).
$$

Thus $p_j=1-O(1/L)$ uniformly. Since $f$ is convex the detunings decrease with $j$. For $z\le3$ the probability decreases with $z$, so the sequence is unimodal for large $L$. Tracing out the two orthogonal outputs leaves ordinary probabilities on the momenta. With $p_0=p_{L+1}=0$, the body distance in this approximation is exactly

$$
 \frac1{2L}\sum_{j=0}^L |p_{j+1}-p_j|=\frac{\max_j p_j}{L}.
$$

The full distance differs by at most $e_L$. Every actual success emits exactly one wave and changes the momentum label by one. A direct measurement of the label also gives the lower bound $\bar p/L$ for actual mean success $\bar p$, by the change in mean index over its range. A [saved parity bit](Tag.md) raises this lower bound to $\bar p$ on the joint record.

The sudden switch-on costs zero in expectation at entry. Switch-off costs $W_{\rm sw}=-g\langle V\rangle_T$. Consequently $|W_{\rm sw}|\le 2g\sqrt{\bar p(1-\bar p)}=O(L^{-2})$ by Cauchy–Schwarz on the two channels. Conservation during the pulse gives $`\langle A\rangle_T+\mathbb E[D_j{\bf1}_{\rm success}]=W_{\rm sw}`$. The mean internal excitation is therefore $O(L^{-2})$. The exact mean kinetic loss is $(w+ck)\bar p+\langle A\rangle_T-W_{\rm sw}$. Small average work does not certify a repeatable external timing device or bound work fluctuations. None of this is a closed engine.

## 5 · A finite certificate

For $L=100$, $N=1{,}000{,}000$ and $k=1$, [integer and rational inequalities](certificate.py) give the following conservative bounds.

| Quantity | Bound |
|---|---:|
| Probability of charging the storage level | at least 0.99787559 |
| Distance of returning body alone | at most 0.01201454 |
| Distance with a saved momentum-parity record | at least 0.99787559 |
| Magnitude of mean switching work | at most 0.00009219 |
| Mean kinetic energy spent | at least 0.74831451 |

The script bounds $\pi$ by Machin's identity, rounds sine and frequency estimates down and reciprocal sums up. It uses $\cos^2 x\ge1-x^2$ and $\sqrt{1+z}-1\le z/2$. The chosen $T$ uses the true form factor. Timing or coupling uncertainty requires an additional allowance. The calculation is a bound for the model, not an experiment or a simulation of a million coupled quantum oscillators. [Numerical details](crystal.txt) include exact matrix evolution up to oscillator truncation for an eight-site graph. The difference of the last two truncations is a convergence check, not a rigorous remainder bound.

## 6 · Can this force a common cone?

Suppose a branch of waves with energy $h(k)$ is accessible to a material probe with velocity $v$. If $v(k)>h(k)$ and an interaction of the displayed kind is available, choose the gap $w=v(k)-h(k)$. The argument only needs a smooth convex collective band along that recoil line with bounded local curvature, a compatible momentum grid and the specified internal form factor. It then produces a finite charge with vanishing body distance and vanishing mean switch work. This is a diagnostic of a resource in the motion.

Conversely, when all emitted channels satisfy $h(k)\ge v(k)$, a body initially within $o(1)$ of the minimum of $H-v(P)$ cannot pay a fixed gap with nonvanishing probability if the other inputs are at their minimum and the controls add only $o(1)$ in that reading. This follows by subtracting the conserved momentum account from the energy account. It uses no spatial norm.

If one required this stability for body velocities reaching the fast front and all slower waves were accessible, a speed mismatch would fail the test. A theory allowing fast signals and slower stable material clocks evades that inference. The existence of a record alone has supplied neither the velocity coverage nor the couplings. The model deliberately allows a moving body to spend kinetic energy. Forbidding that possibility by definition would already exclude ordinary drag.
