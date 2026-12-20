# A shared phase inferred from finite records

[Guide](Where-the-Reference-Goes.pdf) · [Stationary interval](ClockInterval.md) · [Internal triggers](Onboard.md) · [Checks](Operational.py) · [Output](Operational.txt)

Two observers mark three occasions, in order. They have two yes-or-no operations. Can their records tell them that both operations respond to the same rotating input, without first declaring that the apparatus contains a perfect clock?

**[P] A finite answer.** Compare the sum and difference of the two responses on successive occasions. These comparisons give a sharp interval for a later disturbance, averaged over the two directions. They can also exhibit an input on which the two readers have high contrast with a predictable phase. The finite implications require neither a stationary Hamiltonian nor an assumed invariant qubit. There is no distance, speed, equally spaced external time or energy spectrum in the argument.

**A limit.** Even knowing every record distribution in a specified finite experiment exactly can leave two stationary models. One has almost all of the inferred common response in a single line at the claimed frequency. The other has no such line. Section 7 gives a construction.

The proposal assumes quantum mechanics, identified interventions, the same preparation and unperturbed dynamics across settings, and trusted phase controls. The indices label ordered opportunities to act. A programmed phase advance per index is a test target. It does not supply an absolute unit of elapsed time. There are no experimental data.

## 1. Which small records are needed?

Use a common normalized initial state $\Omega$, including any unobserved environment and purification. Let $A_j,B_j$ be two self-adjoint involutions in the initial Heisenberg picture at occasion $j=0,\ldots,n$. They represent projective binary reads with signs $\pm1$. Pull them back through the **uninterrupted** evolution. This evolution can vary from step to step. The interventions have to act as specified on that evolution, with no advance message about the next setting.

For $\sigma=\pm1$ define

```math
 v_{\sigma j}=(A_j+\sigma B_j)\Omega/2,\qquad
 K_{\sigma j}=\|v_{\sigma j}\|^2,\qquad K_{+j}+K_{-j}=1.
```

At fixed $j$ these two vectors are orthogonal for the **real** inner product $\mathrm{Re}\langle\cdot,\cdot\rangle$. This follows from the two unit norms. No assumption of commuting readers is needed. Choose target angles $x_{\sigma j}$ in advance for the steps $j\to j+1$. Measure or estimate the numbers

```math
 p_{\sigma j}=\tfrac14\|v_{\sigma,j+1}-e^{ix_{\sigma j}}v_{\sigma j}\|^2 . \tag{1}
```

The quantities in (1) vanish if each vector advances by its assigned phase. All are probabilities in the following experiment.

**A coherent comparison with separate final bits.** Give the readers a pair of four-valued registers in $\sum_{h=0}^3 |h,h\rangle/2$. The four labels mean $A_j,B_j,A_{j+1},B_{j+1}$ respectively. Each party applies just its own specified controlled operation at the indicated occasion, doing nothing on the other labels. A label controls a unitary involution, with no intermediate outcome copied. Apply the four diagonal phases
$$
 (-e^{ix_{\sigma j}},-\sigma e^{ix_{\sigma j}},1,\sigma)
$$
on one register. Measure each register in the four-point Fourier basis and compare the two local results later. Record one when their sum is zero modulo four. Every attempt counts. Each of the four matching Fourier pairs carries the same field vector, the phased sum of the four histories divided by eight. Their total probability is exactly (1). The two-label version with histories $A_j,B_j$ and a plus sign gives $K_{+j}$. This protocol spends prior entanglement and coherent control. Even an uncontrolled relative phase of a controlled gate can invalidate it.

**A separate-read alternative.** For any earlier involution $C$ and later $D$, let $G(C,D)=\langle C\Omega,D\Omega\rangle$. The mean product of successive signs under a Lüders first measurement is $`\mathrm{Re}\,G`$. Indeed summing the signed sandwiches of $D$ by the two first projectors gives $(CD+DC)/2$. Replacing the first measurement by $\exp(\pm i\pi C/4)$ and subtracting the later positive probabilities gives $`\mathrm{Im}\,G`$. Thus all adjacent comparisons can also be recovered from separate binary statistics using

```math
 \begin{aligned}
 K_{\sigma j}&=(1+\sigma\,\mathrm{Re}\,G(A_j,B_j))/2,\\
 G_{\sigma j}&=\tfrac14\big[G(A_j,A_{j+1})+G(B_j,B_{j+1})
 +\sigma G(A_j,B_{j+1})+\sigma G(B_j,A_{j+1})\big],\\
 4p_{\sigma j}&=K_{\sigma j}+K_{\sigma,j+1}
                -2\mathrm{Re}(e^{-ix_{\sigma j}}G_{\sigma j}).
 \end{aligned}
```

At the same occasion the real product requires commuting reads or a calibrated ordered pair without intervening drift. This route uses more settings and estimates a small difference of potentially large numbers. The rare-event confidence calculation below is specific to the coherent comparison.

## 2. A sharp forecast from adjacent records

The later quantity of interest is the **average signed kick response**
$$
 F_n=\tfrac12\mathrm{Im}\big[G(A_0,B_n)+G(B_0,A_n)\big]
 =\mathrm{Im}\big[\langle v_{+0},v_{+n}\rangle-
                        \langle v_{-0},v_{-n}\rangle\big].
$$
It is measurable by the two earlier kick choices in each direction. The difference of the two directional responses need not vanish. There is no subtraction of a fitted background here.

Take positive $K_{\sigma j}$ and upper bounds $p_{\sigma j}\le P_{\sigma j}$. Temporarily suppress the sign. Put
$$
 d_j=\arccos\left(\frac{K_j+K_{j+1}-4P_j}{2\sqrt{K_jK_{j+1}}}\right),
 \quad D=\min\left(\pi,\sum_{j=0}^{n-1}d_j\right),
 \quad \chi=\arcsin\left(\sin\sum_{j=0}^{n-1}x_j\right).
$$
An argument below $-1$ can be replaced by $-1$. An argument above one means incompatible bounds. A vanishing intermediate norm gives no directional constraint through that step. Use $D=\pi$ in this case. A vanishing endpoint gives zero contribution. Define
$$
 L=\sqrt{K_0K_n}\sin\big(\max(-\pi/2,\chi-D)\big),\qquad
 U=\sqrt{K_0K_n}\sin\big(\min(\pi/2,\chi+D)\big).
$$
With the signs restored, the exact range given these individual upper bounds and exact weights is
$$
 \boxed{L_+-U_-\le F_n\le U_+-L_-.} \tag{2}
$$
For uncertain weights take valid extrema over their allowed range or use conservative enclosures.

**Proof.** Normalize the vectors and remove the accumulated target phase from each. The real angle between neighbours is at most $d_j$ by (1). Angles of unit vectors obey the triangle inequality, by resolving the outer vectors along a middle one and applying Cauchy–Schwarz to the remainders. Thus the final corrected direction lies within $D$ of the first. For the uncorrected final vector its projection onto $`i v_0/\|v_0\|`$ gives the imaginary part after normalization. The target direction has angle $\pi/2-\chi$ to that axis. The claimed extrema follow by bounding that angle from above and below.

**Attainment with just four states.** Work in an orthonormal basis $\Omega,e_+,e_-,e_3$. For each occasion choose the two target vectors
$$
 v_{+j}=\sqrt{K_{+j}}e^{i\phi_{+j}}e_+,\qquad
 v_{-j}=\sqrt{K_{-j}}e^{i\phi_{-j}}e_- .
$$
Take the starting phases zero. Realize each desired endpoint by advancing through the assigned increments plus signed errors of magnitude at most $d_j$. The errors can be distributed across the steps up to their total allowance. The sine extrema used in (2) occur in precisely these two planes. A zero intermediate vector leaves the phases on opposite sides independent.

For completeness, with $c=\sqrt{K_{+j}}$, $b=\sqrt{K_{-j}}$ use the matrices acting on columns

```math
 \begin{aligned}
 A(c)(w,x,y,z)&=(cx+by,cw-bz,bw+cz,-bx+cy),\\
 B(c)(w,x,y,z)&=(cx-by,cw-bz,-bw-cz,-bx-cy).
 \end{aligned}
```

Conjugate by the diagonal unitary with the required phases on $e_+,e_-$. These are commuting involutions at each occasion, with the required actions on $\Omega$. The four simultaneous eigenvalue pairs each occur once, as the traces of $A,B,AB$ vanish. Thus each pair can be obtained from one fixed pair by a common conjugation. Successive changes of conjugation specify a single reversible sequence fixed before the run. With constant weights, constant target steps and equal per-step allowances, distribute the optimum errors equally. Then even a **single repeated step** suffices. This proves sharpness in a class containing two local qubit reads at each instant. The construction leaves the intervening interactions unrestricted.

## 3. Exhibit the rotating input instead of postulating it

Suppose both signs have constant phase targets $x_+,x_-$ with nonzero sines and $P_{\sigma j}\le P$. Put
$$
 m_j=\langle\Omega,v_{+j}\rangle,\qquad q_j=\langle\Omega,v_{-j}\rangle .
$$
These numbers are real. Taking the imaginary part of either oriented edge error in (1) gives
$$
 |m_j|\le m=\frac{2\sqrt P}{|\sin x_+|},\qquad
 |q_j|\le q=\frac{2\sqrt P}{|\sin x_-|}.
$$
Every occasion must touch at least one tested edge. Define
$$
 d=\sqrt{K_{+0}-m_0^2}>0,\qquad
 |1\rangle=(v_{+0}-m_0\Omega)/d .
$$
This is a common orthogonal partner of the reference state. For either $C=A,B$, the positive probability difference on the two opposite inputs $(\Omega\pm e^{ijx_+}|1\rangle)/\sqrt2$ is

```math
 T_{Cj}=\mathrm{Re}\,[e^{-ijx_+}\langle1|C_j|\Omega\rangle].
```

At the initial occasion $T_{C0}\ge d-mq/d$. The real cross term of the sum and difference vectors is zero. For later occasions with accumulated plus angle $D_j\le\pi/2$ and $D_j+\arccos\sqrt{K_{+j}}\le\pi$, the same angle argument gives
$$
 \boxed{T_{Cj}\ge
 \frac{\sqrt{K_{+0}}}{d}
  \left(\sqrt{K_{+j}}\cos D_j-\sqrt{K_{-j}}\sin D_j\right)
 -\frac{m(m+q)}{d}.} \tag{3}
$$
Indeed $C_j\Omega=v_{+j}\pm v_{-j}$ is a unit vector with real projection $\sqrt{K_{+j}}$ onto the normalized sum. Move that axis by at most $D_j$, then subtract the known upper bound for the centring term. This gives an explicit finite response on one common input subspace. No invariance under infinite future evolution was needed.

With exact closure $P=0$ the two vectors advance by their specified phases and are orthogonal to $\Omega$. If $x_+-x_-$ is not a multiple of $\pi$, their real orthogonality at two consecutive occasions also forces their complex inner product to vanish. Both transition amplitudes then rotate exactly with the common phase on these occasions.

**Preparation.** On a pure accessible reference, a successful sum comparison at the initial occasion produces $v_{+0}/\sqrt{K_{+0}}$. More generally $I,A_0,B_0$ suffice for a coherent linear combination preparing the stated inputs. Weight a shared branch by the square root of each absolute coefficient divided by their absolute sum, apply its phase and operation, then project the registers onto the original weight vector. The desired normalized combination succeeds with probability the inverse square of that sum. This requires calibrated means and coherent preparation. A heralded input must be prepared before choosing any later setting. No data trials are discarded. If the purification is inaccessible, (3) is a statement on the purified input space. Controlling that space is an additional requirement.

## 4. A finite timing implementation and its error

Use the nearby four-state example of [Onboard, section 2](Onboard.md). Fix
$$
 K=0.811^2,\qquad x_+=\pi/6,\qquad
 x_-=\arcsin[(K/2-0.009)/(1-K)] .
$$
There are three occasions $j=0,1,2$. In the comparison dynamics $K_{+j}=K$, all four adjacent $p_{\sigma j}$ vanish and $F_2=K\sin(2x_+)-(1-K)\sin(2x_-)$ is about 0.34189.

The following is a change to the internal switches of Onboard. It requires **additional controlled operations**. The original twelve circuits do not measure these probabilities. For each sign and adjacent pair use the four labels of section 1, initially in a coherent equal superposition, degenerate in free energy. At each of the two selected occasions couple only the labels addressing that occasion. On their two orthogonal blocks the pulse generator is $\pi A/2$ or $\pi B/2$. All other blocks are zero. Evolution on an addressed block applies $-iA$ or $-iB$. Exactly one common $-i$ is acquired per ideal history. The weight test uses just two labels at one occasion. The final label measurement is independent of subsequent free signal motion.

Use the two projected pointers, speed, width $w=10^{-5}$ and mode cutoff $N=10^{12}$ of Onboard. For a test starting at $j$ centre the relevant passes at $1+c+j\pi/6$ and, when needed, $1+c+(j+1)\pi/6$, with $|c|\le1/4$. The latest pass is complete before 2.5. The initial signal is stationary, so the common offset produces no relative phase. The finite device here allows both label registers and both readers to be addressed inside one apparatus. It establishes no physical separation between laboratories.

Both generator norms are at most $\pi/2<2$. The signal Hamiltonian has width below four. The variation estimate in [Onboard, sections 3 and 4](Onboard.md) now gives a **vector** error, after the same irrelevant phase, bounded by
$$
 \delta=8\pi w+(2+12/w)\frac{102}{(\pi N w/4)^2}<0.00026 .
$$
The finite width contribution uses the sum of generator norms at most $\pi$. The two coordinate derivative estimates and Fourier projection bounds are unchanged. The ideal comparison uses the same initial pointer envelopes and a label measurement tensored with identity on the pointer and signal. Thus a measured event probability $p'$ and its ideal probability $p$ obey
$$
 |\sqrt{p'}-\sqrt p|\le\delta .
$$
Apply the event projector and use the reverse triangle inequality. The bound survives a common mixture of launch offsets by adding the classical index to the vector. A zero ideal event therefore costs at most $\delta^2$ in probability. For the weights we may instead use the ordinary pure-state probability bound $\delta$. The final two-step reciprocal kick uses Onboard's original kick and write, with error below $0.0004$ on the difference.

## 5. A proposed screen

Use 50,000 independent trials per setting with reset, common calibrations and fixed binary handling of every failure. The following are thresholds for a **hypothetical** result. There are eleven settings, 550,000 trials.

| Settings | Required records or calculation |
|---|---|
| Three sum weights | Every measured value in $[0.653,0.663]$ |
| Four adjacent comparisons | Zero indicated events in each setting |
| Four later reads | Average the two signed differences for $F_2$ |

For each weight use sampling radius 0.008. For each zero count the probability of passing with underlying event probability above 0.00011 is below $\exp(-50000\cdot0.00011)$. For the observed mean of the four signed proportions with weights $\pm1/2$ use radius 0.008. The bounded independent sum estimate has the same exponent as for one proportion because the four squared weights sum to one. The combined probability of a missed confidence statement or a false zero-count inference is at most
$$
 8\exp[-2(50000)(0.008)^2]+4\exp[-50000(0.00011)]<0.03 .
$$
This is an unconditional simultaneous error guarantee. It is not a posterior probability conditional on passing.

With the stated pointer errors, or independent calibration bounds at least as strong, the first two rows imply
$$
 0.6447\le K_{+j}\le0.6713,\qquad
 p_{\sigma j}\le(\sqrt{0.00011}+0.00026)^2<0.000116 .
$$
For $K_j,K_{j+1}\ge L$ the angles obey $d_j\le2\arcsin\sqrt{P/L}$ by (1). Use $L=0.6447$ for the sum and $0.3287$ for the difference. Equations (2) and (3) imply

```math
 0.283<F_2<0.400,\qquad
 T_{C0}>0.80,\qquad T_{C1},T_{C2}>0.76 .
```

The arithmetic uses the two-step angle bound with $\cos D\ge1-8P/L$ and $\sin D\le4\sqrt{P/L}$. [Operational.py](Operational.py) checks conservative versions by rational inequalities. Including the last sampling error and the 0.0004 kick allowance, a final measured result **below 0.274 or above 0.409**, together with the first two rows, would challenge at least one premise of the common-history and calibration model. This tests consistency of a finite evolution. It does not determine the source of any disagreement. Errors from drift, loss, unwanted label paths or reset beyond the stipulated bounds need separate allowances. An unrecorded loss is particularly dangerous in a zero-count test.

### 5.1. Reproducible settings and a nonzero allowance

[Gate generator](HistoryCircuit.py) · [Local simulation](HistoryCircuit.txt)

The eleven OpenQASM 3 files implement the nearby example in section 4 with two signal qubits and up to four label qubits. Use the same signal pair and step in every setting. To regenerate the files, run `python -B HistoryCircuit.py --write exported` with a fresh folder. The verifier checks their bytes. The angles and step differ from the twelve equality circuits in ClockInterval. Keep the two experiments separate.

| Measurement | Files | Count one for |
| --- | --- | --- |
| Sum weights | [0](op_sum_0.qasm) · [1](op_sum_1.qasm) · [2](op_sum_2.qasm) | Equal two output bits |
| Sum errors | [0 to 1](op_plus_0.qasm) · [1 to 2](op_plus_1.qasm) | Identical two-bit labels |
| Difference errors | [0 to 1](op_minus_0.qasm) · [1 to 2](op_minus_1.qasm) | Identical two-bit labels |
| First reader kicks | [Plus](op_kick_0_plus.qasm) · [Minus](op_kick_0_minus.qasm) | Output zero |
| Second reader kicks | [Plus](op_kick_1_plus.qasm) · [Minus](op_kick_1_minus.qasm) | Output zero |

Here we use the two-bit Hadamard transform on each register instead of the cyclic Fourier transform. Equal labels are the four matching outcomes. Each yields the same phased sum as in section 1 because the two identical signs from the transform multiply to one. In zero-based output indexing compare bit 0 with 2 and bit 1 with 3. For kicks subtract minus from plus in each direction, then average. Interleave the settings across independent resets, log their executed order and keep every attempt. The ideal output is 0.657721 for each weight, zero for each adjacent error and about 0.34189 for the later response.

**Optional alternative to the zero-count screen.** Choose the rule before collecting data. At the same sample size, retain the three weight requirements and allow **at most 100 events in each of the four adjacent settings**. For a true event probability at least 0.0028 the chance of a proportion no larger than 0.002 is bounded by $\exp(-50000\cdot0.0008^2/(2\cdot0.0028))$ by the multiplicative lower-tail bound. This follows by exponential Markov using $1+p(e^{-s}-1)\le\exp(p(e^{-s}-1))$ and $e^{-s}\le1-s+s^2/2$ for $s\ge0$. The resulting exponent grows in magnitude for larger $p$. The simultaneous failure allowance including the weights and last read is below 0.027. The comparison calibration now gives $P<0.00283$. Using the same sine bounds as above yields $`0.118<F_2<0.558`$. A measured final response below 0.109 or above 0.567, after meeting those early requirements, would challenge the assumptions under this rule. Neither this allowance nor the ideal gate simulation establishes the required accuracy on hardware.

## 6. What changes if stationarity is supplied?

Suppose now that the reference is invariant and $A_j\Omega=U^j A_0\Omega$, $B_j\Omega=U^j B_0\Omega$ for one unitary step in the Heisenberg convention. Each comparison obeys

```math
 p_{\sigma j}=\int \sin^2((\phi-x_\sigma)/2)\,d\mu_\sigma(\phi)
```

where $\mu_\sigma$ is the spectral measure of $U$ in $v_{\sigma0}$ of mass $K_{\sigma0}$. Thus the weight at circular distance at least $w$ from $x_\sigma$, for $`0<w\le\pi`$, is at most $p_{\sigma j}/\sin^2(w/2)$. This bound is sharp up to the total mass cap by placing the leaking weight at the band edge and the rest at the centre. The example in section 5 forces over 92% of the sum weight into a radius of 0.1 radian per step. Frequencies differing by a whole turn per step are indistinguishable here.

**A consistency test for all measured pairs.** Suppose the complex products of section 1 have been measured through tick $n$. Collect them as a matrix $G$ indexed by reader and tick. A stationary realization of these products on an invariant reference exists exactly when $G$ is positive semidefinite with unit diagonal and depends on the time indices through their difference. This statement is about the specified products. Individual means, operations on other inputs, or prescribed microscopic dynamics are further constraints.

For sufficiency realize $G$ as inner products of vectors $u_j,v_j$. Sending the vectors of ticks $0$ through $n-1$ to their successors preserves their Gram matrix, hence is a well-defined isometry on their span. Extend it to a unitary $R$ on the whole finite span by matching orthogonal complements. To see both involutions explicitly, use the exterior-algebra construction of [ClockInterval, section 5](ClockInterval.md). For completeness let $\gamma(u)$ be creation plus annihilation in the finite anticommutation representation, $\Gamma$ the occupation parity. Use
$$
 A=\gamma(u_0),\qquad B=i\Gamma\gamma(i v_0).
$$
On the vacuum these produce $u_0,v_0$. Both square to one. The evolution acting by $R$ on each occupied mode separately advances them to $\gamma(u_j),i\Gamma\gamma(i v_j)$. It has a nonnegative generator by choosing the one-mode phase logarithms in $[0,2\pi)$ and summing over occupations. This is a spin representation with parity available, as in ClockInterval. All desired products follow. If the imaginary cross products vanish at certain measured delays, this realization even has commuting readers at those delays by the anticommutation relations. The observed zero means of commutators need not enforce operator commutation in every realization.

There is an exact version for a **claimed line** at phase $x$ with prescribed transition amplitudes $c_A,c_B$. Define $w_{C,j}=c_C e^{ijx}$. One must have
$$
 G_{ij}-\overline{w_i}w_j\succeq0
$$
in matrix notation. Indeed subtract the contribution of a single normalized eigenvector orthogonal to the reference. Conversely realize the residual matrix by the same shift construction with its reduced diagonal norms, then adjoin one orthogonal mode of phase $x$ with the required coefficients **before** forming the two unit involutions. Thus the test is sharp for products and transition amplitudes. Negative quadratic forms give direct linear witnesses on the measured products. In a finite experiment one must budget all estimation errors or predeclare the tested combination. Solving for an exact rank from noisy entries is unreliable.

## 7. Two stationary clocks that no finite record here separates

Fix a horizon $n\ge1$ and $`0<r<1`$. Take real unit vectors $z_0,\ldots,z_n$ with inner products $r^{|i-j|}$. One construction starts with a unit $z_0$ and uses

```math
 z_j=r z_{j-1}+\sqrt{1-r^2}\,e_j
```

with fresh orthogonal unit directions $e_j$. Their span has dimension $n+1$. Define
$$
 w_R=(z_n-rz_{n-1})/\sqrt{1-r^2},\qquad
 w_L=(z_0-rz_1)/\sqrt{1-r^2}.
$$
There are two orthogonal steps $T_\pm$ taking $z_j$ to $z_{j+1}$ for $`j<n`$, with $w_R\mapsto\pm w_L$. The added vectors are the unit complements of the domain and range of this partial shift.

Only $T_+$ has eigenvalue one. A fixed vector must have identical overlaps with every $z_j$, a one-dimensional condition on this span. Its overlaps with $w_R,w_L$ are then identical and nonzero for any nonzero solution. Exactly the positive extension preserves them. On normalizing the solution, the squared overlap of $z_0$ with this eigenspace is
$$
 M_n=\frac{1+r}{1+r+n(1-r)} .
$$
Indeed the coordinates of a vector with common overlap $c$ are $c$ along $z_0$ and $c(1-r)/\sqrt{1-r^2}$ along each $e_j$. Bessel's inequality on these same orthogonal directions shows that $M_n$ is the largest possible line fraction under those measured moments, even with additional unobserved dimensions.

Use the two constructions on the **same** complexified mode space. On the span above take $R=e^{ix_+}T_\pm$. On one additional orthogonal mode $v$ take phase $x_-$ different from $x_+$. Use the preceding spin representation with

```math
 u_0=\sqrt K z_0+\sqrt{1-K}\,v,\qquad
 v_0=\sqrt K z_0-\sqrt{1-K}\,v .
```

Then $u_j=R^ju_0$ and $v_j=R^jv_0$ are identical for the two devices through tick $n$. They agree on $K_{+j}=K$, $p_{+j}=K(1-r)/2$ and $p_{-j}=0$. In one device the sum response has line fraction $M_n$ at $x_+$. In the other it has zero there.

**Stronger than matching two-point functions.** The Heisenberg operators themselves are the same matrices at every allowed tick. Thus any finite history built from the two readers at those ticks has the same distribution in the two devices, including controlled histories, earlier outcomes used to choose later settings and records stored in external registers. Pull every operation back to the initial picture. The remaining common free evolution on each history in a given device cancels from the probabilities. This assumes that the observers have access only to the stated operations and their records. A measurement of a different operator, a controlled bypass of the free evolution, or access between ticks can distinguish other aspects.

At tick $n+1$ the two rotated autocorrelations of $z_0$ become $r^{n+1}\pm(1-r^2)$. For $n=2$, $r=0.9997$ and the phase settings of section 4, the line fractions are about 0.999700 and zero despite identical finite records. The two experiments are closed, stationary and finite. No stochastic drift or irreversible loss is needed for this ambiguity.

**Conclusion.** The finite comparison can support an approximate shared phase on a specified input and predict a later intervention within a tested schedule. An exact line, an unlimited continuation of the clock and a geometric interpretation each require further information.
