[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R108/Coupled.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Measure here, decide there

[R108](README.md) · [Dynamics](Dynamics.md) · [Echo](Field/README.md) · [Transmission](Return/README.md) · [Replay](../../../papers/observation-2026-12-24/Inside-R108/Joint/check.py) · [Bounds](../../../papers/observation-2026-12-24/Inside-R108/Joint/results.txt)

**Claim.** For the E and B input bands, one homogeneous semiclassical system can measure an evolving length at one station and transmit the resulting decision to a separate spin. The probability of a wrong sign at that spin is below $10^{-8}$ uniformly in the stated bands, in a single trial. All three switch clocks have finite spectra bounded below. The reader, transmitter, receiver and excited waves contribute to the evolution of the scale they measure.

There is also an exact statement about causal access. Reverse the polarity of the sender using a prepared bit. The entire classical geometry and total mean pressure are unchanged at all times. Prior to the first null transit from initialization the receiver cannot tell which polarity was used. In the late window $2.9\le t\le3$ the sign can be decoded given the underlying decision, or vice versa. This test excludes an early metric signal for this particular choice. General operations can change the homogeneous scale everywhere.

## 1. A single Hamiltonian

Use $A=10^{260}$, $-1/16\le t=\tau/A\le3$ and the constrained dynamics of [Dynamics](Dynamics.md), with zero uniform flux. Put a comoving echo guide and its three $2^{38}$ dimensional registers at the sender as in [Field, sections 1–6](Field/README.md). Align the driven end with the sending contact on a separate Dirichlet line. Its two contacts are a comoving distance $d_{\rm link}=A/10$ apart. Use the mode functions, vacuum and positions 15.5 and 16.5 on a line of length 32, in units of $d_{\rm link}$, from [Return, sections 1–4](Return/README.md). Each guide has its own field. Place no joint operation across the stations.

Denote the echo and link free energies in their own units by $K_f,H_f$. Put $K=K_f+10H_f$. Clock coordinates $c_0,c_S,c_R$ each have period 8 in $t$ units. Set $M=10^{210}$, $\omega=\pi/4$. Each clock starts in the normalized band projection of the sine packet of delay $0\le t_i-c_j\le\sigma=10^{-6}$ in Field section 6. Each retains labels $-M,\ldots,M$ and generator $-i\partial_{c_j}+\omega M$. Denote their sum by $P_c$. Denote the joint band projector by $\Pi$. Use the full echo schedules $F,W$ there as functions of $c_0$, with the momenta of the three registers treated as operators.

In the Fourier reading basis of the echo registers define a local sign $Z_D=+1$ when all three readings are positive and
$$
100(X_0^3+X_2^3)^2>412 X_1^6 .
$$
Give it value $-1$ otherwise. This direct register interaction is a supplied finite comparator. A prepared binary label $b_m=\pm1$ chooses transmission polarity. It can be the eigenvalue of a further conserved degenerate spin. Use $\alpha=2^{18}$, $\beta=\pi/(2\alpha)$ and the compact cosine pulse $f$ of Return, periodizing the following functions in **clock time of period 8**:

```math
B_S=10\alpha f(10(c_S-2.25))\,b_m Z_D,\qquad
B_R=10\beta f(10(c_R-2.75))\, Z_R .
```

Here use just the central compact pulse before periodizing. Start the receiver in $+X$ and read $-Y_R$ at any one chosen time in $[2.9,3]$. For $b_m=+1$, positive means B. For negative polarity reverse the interpretation.

Use the time-independent material term
$$
U=S+P_c+\Pi[-F\phi_0+W+B_S\phi_S+B_R\phi_R+10\cdot32 B^2]\Pi,
\quad S=10^{212},\quad B=4(2^{18}+1).
$$
The $\phi$ are the free field coordinates at the specified points in the Schrödinger picture. Compress the displayed forms directly. The total generator is $K/R+U$ and the proper energy is its expectation divided by $A$. All clock packets, vacua and the blank spin are supplied at the initial time. There is no subsequent command at 2.25 or 2.75.

From the two half-field square completions,
$$
h\ge S-3\cdot10^{32}+\langle K\rangle/(2R),
\qquad h_i<2\cdot10^{212}.
$$
The initial upper bound follows from the three shifted clock maxima, the bounded ports and zero vacuum field means. Therefore $0\le P_{\rm app}\le2\rho_{\rm app}/3$. Section 2 of Dynamics gives $h<3\cdot10^{215}$ and $`\|K^{1/2}v\|<2\cdot10^{108}`$ for the physical state $v$. Indeed $27h/(32^3 A^2)<6\cdot10^{-9}$ by an enormous margin. This closes the loading estimate used there. The effective energy includes an assumed constant rest allowance. The mass and binding of a realizable guide remain uncomputed.

## 2. The ordered comparison

Hold the actual loaded metric history fixed for the comparison only. Translate all three unprojected packets at unit speed. Their independent offsets lie in $[0,\sigma]$. The last echo drive finishes by $2+1/16+\sigma$. The first possible sending time is 2.20. The last sending time is $2.30+\sigma$, and the receiver starts no earlier than 2.70. It finishes by $2.80+\sigma$. No extra period enters.

Thus every comparison characteristic completes the acquisition **before** it couples the sign observable to the second field. Evaluate the echo channel as in Field. The derivation needs only the uniform derivative and scale bounds, which hold by Dynamics. Apart from probability below $9.34\cdot10^{-9}$, the three relative errors against the actual scales, allowing for the initial clock delay, are below $0.000206+12\sigma$. The common gain is $J_0\ell$. Including the log scale correction below $10^{-5}$ keeps the relative errors against the templates below 0.001. The decision gap in Field therefore applies. No exact normalization of $R(0)$ is required.

In link units the minimum conformal delay between the pulses exceeds $10(0.4-\sigma)/3>1$. The longest relevant delay from first contact to inspection is at most $10(3-2.2)/0.5=16<31$. The free link vacuum is invariant before first contact even in the changing scale. Thus the retarded coefficient is exactly $1/2$ and the vacuum noise estimate in Return section 3 gives an additional error of at most $1.42\beta^2<5.2\cdot10^{-11}$. The ideal sender coupling commutes with $Z_D$ during this stage. Tracing the sender removes off-diagonal terms between sign sectors. This holds even for a superposition entangled with the first field. We transmit **one decision**, while sending the full three registers would take 114 bits.

## 3. Project all three clocks at once

The compressed pulses have tails. In particular $Z_D$ need not commute with register momenta. It would be wrong to assume the three momentum sectors remain invariant during the physical joint experiment. Instead compare the entire evolution with the ordered translating state $\psi$ above.

In the translating state $`\|K^{1/2}\psi\|<10^{19}`$, by the echo wave estimate, the link bound $\sqrt{\langle H_f\rangle}<7B$ and the factor 10 in the energy. These bounds hold uniformly in offsets and in the respective orthogonal label sectors. After the first stage any operation on the registers and second field leaves the first field's mean free energy unchanged apart from its known scale factor.

**Clock tails.** A variation of the first delay changes the conditional state by at most $2\cdot10^{46}$ times the delay change, by Field section 6. Later common unitaries preserve that bound. For either link clock only the second stage changes. In fixed $Z_D,Z_R$ sectors a delay change $r$ changes the proper-time force in $t$ units by at most $10^{10}|r|$ pointwise, using $|f'|\le100$ and the two factors of 10. The sum of absolute pulse areas including the amplitudes is below $3\cdot10^5$. The retarded phase of the displacement overlap is bounded by $4\cdot10^{16}|r|$ using the kernel bounded by 1, the duration below four and the sum and difference of forces. For its vacuum noise use the Dirichlet sine-mode expression with conformal coordinate $u'=10/R$. The Fourier integrand is $(R/10)\Delta B$ in $u$, extended by zero over length 64. Parseval with both signs gives variance at most $`64\int (R/10)|\Delta B|^2\,dt<10^{23}r^2`$. This includes partial pulses. Hence the conditional vector is Lipschitz with constant below $10^{18}$ in either link delay, by $2(1-e^{-a}\cos b)\le2a+b^2$. Sector orthogonality preserves the estimate. These derivatives are with respect to the delay at fixed metric, so a rapidly changing field is never differentiated at a sharp point.

The normalized packet derivative costs $\pi/\sigma$ for each variable. In the translating frame the same bounds hold on the support, with zero boundary values for the envelopes. Parseval in the three clock coordinates and the triangle inequality therefore give

```math
w=(1-\Pi)\psi,\qquad \|w\|<10^{49}/M .
```

**Unbounded fields.** In the overlap derivative of $v$ with $\psi$, the free and clock terms cancel by projection. The constants commute with the band. Only the interaction matrix elements between $v$ and $w$ remain. For each point, the annihilation coefficient divided by the square root of the corresponding frequency in $K$ has norm at most 1 and tail above mode $M$ at most $2/\sqrt M$. The unweighted coefficient norm through $M$ is below 100 by the harmonic sum. Apply annihilation on $v$ for the creation term. For the other term move the low modes to $v$ at cost at most the additional 100. Apply the high annihilations to $w$, using $`\|K^{1/2} w\|\le\|K^{1/2}\psi\|`$. All force operators commute with fields and their norm sum is below $4\cdot10^{21}$. Consequently
$$
|\partial_t\langle v,\psi\rangle|
\le [3\cdot10^{32}+4\cdot10^{21}(4\cdot10^{108}+100)]10^{49}/M
 +4\cdot10^{21}(2/\sqrt M)10^{19}<10^{-29}.
$$
These form pairings are valid by finite spectral testing and the energy bounds. Equivalently test the translating equation against the clock-band solution, using its finite Fourier support, then pass to form-domain tests by density. There is no point variance assumption.

Initial overlap is at least $1-(10^{49}/M)^2$. Over less than four time units $`\|v-\psi\|<10^{-13}`$. This also bounds the change of any one event probability. Adding the three allowances gives
$$
\boxed{\Pr[\text{wrong receiver sign}]<9.34\cdot10^{-9}+5.2\cdot10^{-11}+10^{-13}<10^{-8}.}
$$
The statement compares the receiver to the externally specified family label. No conditioning on a successful local reading is needed.

## 4. The symmetry that keeps a message out of the geometry

At the same family parameters and preparation, compare two choices of $b_m$. Let $J$ multiply the second field by its number parity and act by $X_R$ on the receiver. This unitary preserves the initial vacuum and receiver state. It leaves $K$, the clocks and the echo system unchanged. At the sender it flips the field sign. At the receiver it flips both the field and $Z_R$. Thus for every scale, even after clock compression,
$$
J\mathcal H_+(R)J^\dagger=\mathcal H_-(R),\qquad
J(-Y_R)J^\dagger=Y_R .
$$
The initial scalar resource is identical. By [uniqueness](Dynamics.md) the scale, canonical momentum, total mean energy and mean pressure coincide throughout. The two receiver sign means are opposite. With equal prior polarities, any statistic of that classical metric history alone achieves exactly chance accuracy. At a known family the late receiver distinguishes the polarities with error below $10^{-8}$. With unknown polarity, that same sign alone cannot label the family under a fair independent polarity prior.

For $`\int_{t_i}^t 10\,ds/R(s)<1`$ the receiver statistics are exactly independent of polarity. The histories just proved equal allow the fixed-metric commutator argument of Return section 5. One can include the entire echo operation in the sender evolution. In its interaction picture the source coefficients become bounded time-dependent operators that still commute with receiver coefficients. Smear the two link contacts in disjoint small neighbourhoods. Cross interactions then commute before the shortened null time, so the receiver statistics lose the sender factor. The weighted coefficient tails from section 3 allow the smearing radius to go to zero by the overlap estimate, using the uniform energy bound for each smearing or the link Parseval bound. Take this limit on the common fixed history. The initial state need not factor across the spatial regions of the link vacuum.

This is an exact front measured from **initialization**. A finite clock gives no exact waiting interval until its nominal switch time. Changing a source midway or comparing different families can also change the metric. The sign symmetry supplies a controlled test where that ambiguity is absent. The [classical spatial solution](Gravity/README.md) exhibits a related stress degeneracy by a different mechanism. The two calculations do not yet constitute one local quantum-gravitational solution.
