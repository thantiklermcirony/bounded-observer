# Can the readers prepare their own trace?

**Daniel John Murray · Bounded Observer R544 · Comparing the orders of two words**

[Matrix checks and trial counts](phase.py) · [Transcript](phase.txt)

An experimenter may know how to start a device without knowing its state. The first 15 comparisons on that state can give the ideal answers on just eight levels. Here we vary the journeys being compared. This supplies a lower bound on the number of levels and, in the minimal case, a way to prepare the uniform state from the unknown starting state.

A prospective test with **161 two-path comparisons and no failures** would reject every model of size at most 26 at the 5% level under the stated controls. Its settings are longer composite operations. It is a different experiment from repeating the 15 elementary comparisons. No data have been collected.

## 1. The experiment

Fix a candidate pairing, orientations and order of six reversible probes on a finite complex system of dimension $D$. Prior exploratory data can guide this choice. Freeze it before validation. Label the probes $Z_i,X_i$ for $i=1,2,3$. These names make no assumption that they act on different factors.

For $l=(a_1,b_1,a_2,b_2,a_3,b_3)$ in $G=\mathbb F_3^6$ form the word $W_l=Z_1^{a_1}X_1^{b_1}\cdots Z_3^{a_3}X_3^{b_3}$ with exponents represented by $0,1,-1$. Negative exponents require genuine inverse operations. Put $N=|G|=729$, $\omega=e^{2\pi i/3}$ and for $`s=(c_i,d_i)_{i=1}^3`$ define

$$
 k(l,s)=\sum_i(a_i d_i-b_i c_i)\pmod3,\qquad \chi(l,s)=\omega^{k(l,s)}.
$$

Start with an arbitrary fixed target state $\rho$ independent of the two labels. Choose $l,s$ independently and uniformly. Put $W_sW_l$ and $W_lW_s$ on the two arms of an equal coherent superposition. Both branches must implement the same named unitaries without order-dependent memory or unaccounted relative phase. Their overlap is

```math
 z_{ls}=\mathrm{tr}\big[\rho (W_sW_l)^* W_l W_s\big].
```

A binary equatorial measurement of the control at the predicted phase gives conditional mean $\mathrm{Re}(\overline{\chi(l,s)} z_{ls})$. Record the negative outcome as a failure. With $p$ the marginal failure probability,

```math
 1-2p=\mathrm{Re}\,\mathbb E_{l,s}\overline{\chi(l,s)}z_{ls}.
```

Each arm has at most twelve elementary operations. The construction needs a coherent control of the orders and the named operations. It needs no source of maximally mixed states, independent copy of the target or prior split of that target into parts. The control is an additional physical resource outside the counted dimension. In the ideal three-pair model satisfying $Z_iX_i=\omega X_iZ_i$ and exact commutation across pairs, every input passes.

## 2. From a comparison to a dimension bound

Define

```math
 F=\max_{\nu=\pm1}\left|\mathbb E_{l,s}\overline{\chi(l,s)^\nu}z_{ls}\right|,
 \qquad
 \sigma=N^{-1}\sum_s W_s\rho W_s^* .
```

Then

```math
 \boxed{1-2p\le F\le\sqrt{D/N}\ \mathrm{tr}\,\sqrt{\sigma}\le D/27.}
```

**Proof.** Purify the input as $|\psi\rangle$ on target and reference. All words act on the target only. In this proof alone, form

$$
 |g\rangle=N^{-1/2}\sum_s |s\rangle W_s|\psi\rangle.
$$

Its target reduction is $\sigma$. For either choice of $\nu$ compare $W_l|g\rangle$ with

$$
 |\xi_l\rangle=N^{-1/2}\sum_s\chi(l,s)^\nu |s\rangle W_s W_l|\psi\rangle .
$$

The inner product $\langle\xi_l|W_l|g\rangle$ is the desired phase-weighted overlap averaged over $s$. The $\xi_l$ are orthonormal. Indeed, in each cross product $`W_s^*W_s`$ cancels, and for $l\ne l'$ the sum of the nonconstant character over $s$ is zero. Nondegeneracy follows by choosing a coordinate paired with a differing entry.

Write $|g\rangle=\sum_j\sqrt{\lambda_j}|u_j\rangle|v_j\rangle$ across the target versus everything else. For each $j$ the vectors $W_l|u_j\rangle|v_j\rangle$ all lie in the same $D$-dimensional subspace with projection $P_j$. Orthonormality implies $`\sum_l\|P_j\xi_l\|^2\le D`$. Consequently the average absolute overlap with these unit vectors is at most $\sqrt{D/N}$ by Cauchy–Schwarz. Sum over $j$ with the indicated weights and use $\sum_j\sqrt{\lambda_j}\le\sqrt D$. This proves the bound. The 729-dimensional coherent label register and the purification are proof devices only.

The argument uses unitarity and shared labels. It even holds for a fixed table of unrelated unitaries $W_l$. A conclusion about the original six probes additionally requires that the physical implementations really compose those probes.

## 3. How a uniform preparation emerges

Suppose a separate capacity argument gives $D\le27$. Then $F>26/27$ forces $D=27$. If $F=1$, equality in Cauchy–Schwarz gives $\sigma=I/27$. A reader can prepare this state by applying one uniformly random word to the original source, then forgetting the label. In fact at saturation the words themselves are orthonormal for the normalized trace. Equality forces $W_l|g\rangle$ to equal a common phase times $|\xi_l\rangle$ for every $l$, giving $`\mathrm{tr}(\sigma W_l^*W_{l'})=\delta_{ll'}`$. Thus the words form a full orthonormal matrix basis and uniform averaging by them depolarizes **every** input. To see this directly, completeness gives $`\sum_l(W_l)_{ij}\overline{(W_l)_{uv}}=27\delta_{iu}\delta_{jv}`$.

For $D=27$ and $F\ge1-2q$ the eigenvalues of $\sigma$ satisfy

```math
 \sum_j(\sqrt{\lambda_j}-1/\sqrt{27})^2\le4q,\qquad
 \|\sigma-I/27\|_1\le4\sqrt q,\qquad
 \sigma\ \ge\ (1-2\sqrt{27q})_+^2 I/27 .
```

The second inequality follows by factoring the difference of squares and applying Cauchy–Schwarz. The third uses the first bound on each term separately. One can take $q=p$ with calibrated comparisons. In data analysis use a valid upper confidence bound, accounting for other tests in the joint confidence statement.

Let $E$ be any positive effect, including a failure effect for a subsequent elementary comparison. Put $`c=(1-2\sqrt{27q})_+^2`$. If $c>0$, then

$$
 \mathrm{tr}(E)/27\le \mathrm{tr}(\sigma E)/c.
$$

This converts an error estimate on the randomized preparation into a bound on the tracial error. It requires a stable source, fresh independent randomization and no leakage of the forgotten label. In particular a zero failure probability with $c>0$ implies a zero operator. This lets the original 15 phase equalities on the randomized preparation establish global relations. A finite run without failures cannot assign zero probability to failure.

## 4. Removing the dimension ceiling in the exact case

There is a separate route to the full **reachable** system. Before choosing the labels, prepare a random prefix of elementary probes. Give every finite word positive probability. For example choose length $h$ with probability $2^{-h-1}$, then independent uniform letters at that length. The mean length is one. Forget the prefix.

The resulting mixture has support equal to the span of all word translates of the initial support. Its kernel is the intersection of the kernels of all those positive terms. Each probe preserves that span, hence maps it onto itself by finite dimensionality and unitarity. If an upper bound $B$ on dimension is already available, it suffices to include all lengths through $B-1$, since one step without growth makes the span invariant thereafter.

Now exact $p=0$ on the mixed source forces each squared norm error to vanish on this span. Every elementary pair occurs among the word settings, so the three twisted commutations and all cross commutations hold on it. Cubes are then central. Dividing each generator by a central cube root of its cube yields ordinary order-three probes. The three corrected clocks have simultaneous eigenspaces translated bijectively by the shifts, with all 27 eigenspaces equally large. The reachable dimension is $27r$ and the corrected operations generate a full three-register algebra there. Unreachable sectors remain unconstrained. A short expected prefix length gives no uniform lower bound on the probability of reaching each direction, so exact support reasoning alone is fragile under noise.

The same argument applies if $F=1$ without calibrated orientation. All unit-disk terms in the maximizing average must have the same phase, and a word equal to identity fixes the phase to one. The choice of $\nu$ simply reverses the phase convention.

## 5. Two uncalibrated detector settings

It is possible to weaken the calibration of the final measurement. Assume two stable binary analyzers with response to an overlap $z$ of the form

```math
 m_j(z)=b_j+u_j\mathrm{Re}\,z+v_j\mathrm{Im}\,z,\qquad
 |b_j|+\sqrt{u_j^2+v_j^2}\le1,\qquad j=A,B.
```

This includes a fixed binary measurement on the control, with unknown offset, visibility and direction. It excludes access by the analyzer to the target, class or labels through any other path. Only the conditional overlap may vary. An arbitrary class-dependent response would void the test.

Sample pairs uniformly within each class $k=0,+1,-1$. Their conditional mean overlaps are $t,x+iy,x-iy$ with $t$ real, since swapping labels conjugates the overlap. Denote the corresponding means from each analyzer by $m_{j,k}$. Form

$$
 \Delta_A=m_{A,0}-(m_{A,+}+m_{A,-})/2,\qquad
 \Delta_B=(m_{B,+}-m_{B,-})/2.
$$

The biases cancel. Then $|\Delta_A|\le|t-x|$ and $|\Delta_B|\le|y|$. The following bound is exact at the ideal settings.

$$
 \boxed{F\ge(1+2/N)(|\Delta_A|+\sqrt3|\Delta_B|)/3-2/N.}
$$

**Proof.** For uniform independent labels the three class probabilities are $(1+2/N)/3,(1-1/N)/3,(1-1/N)/3$, since only $l=0$ gives a constant character. Hence

$$
 3F=|(1+2/N)t-(1-1/N)x|+\sqrt3(1-1/N)|y|.
$$

The absolute term is at least $(1+2/N)|t-x|-3|x|/N$. The unit disk gives $|x|+\sqrt3|y|\le2$. Substitution proves the claim. In the ideal case real- and imaginary-axis readers give $\Delta_A=3/2$ and $\Delta_B=\sqrt3/2$. No such alignment is an assumption in the inequality. Poor alignment can cost all sensitivity.

## 6. Three prospective decisions

Fix one design in advance. The following counts concern independent trials, fixed inputs in distribution and stable devices, with the prescribed controls and no unmodelled readout errors. They bound the risk of rejecting $D\le26$. None certifies exact commutation in finite data.

* **Calibrated, short.** Under $D\le26$, the bound forces $p\ge1/54$. Zero failures in 161 fresh comparisons therefore occur with probability at most $(53/54)^{161}=0.04931961$ rounded. The ideal model has no failures.
* **Calibrated, allowing failures.** At most eight failures in 1,000 comparisons has probability at most 0.00488415 rounded under the same null. If $p\le0.003$, the probability of exceeding eight is at most 0.00374243 rounded. These are binomial sums. Extra apparatus errors can invalidate the model or reduce power.
* **Two unknown analyzers.** Choose analyzer A with probability $2/(2+\sqrt3)$. Use class zero half the time with sign $+1$, either other class one quarter each with sign $-1$. Otherwise use analyzer B with equal chances of classes $+1,-1$ and the corresponding sign. Multiply the observed binary output by that sign. Its mean is $(\Delta_A+\sqrt3\Delta_B)/(2+\sqrt3)$. The null mean is at most $3(26/27+2/N)/[(2+\sqrt3)(1+2/N)]$. The ideal aligned mean is $3/(2+\sqrt3)$. Compare the average of 32,000 independent signs to the midpoint, approximately 0.789002239. The probability of exceeding it under the null and the probability of missing it at the ideal aligned mean are each at most 0.029419 by Hoeffding's bound for signs. Equivalently the bound is $\exp[-32000(\mu_{\rm ideal}-\mu_{\rm null})^2/8]$. Choose signs on separate calibration data if desired. No sign fitting on validation trials is included.

## 7. Two failure cases

**Unknown input on only 15 tests.** In each of three two-level factors let $Z=\mathrm{diag}(1,\omega)$ and let $X$ flip the two levels. On the all-zero state every elementary order comparison has its ideal phase. The relation reverses on the other basis state. The system has dimension eight. The randomized word test gives $p=0.45610425$ rounded.

**Source knows both labels.** Take the direct sum of six three-level sectors and one scalar sector, a system of size 19. Each three-level sector implements just one of the three clock-shift pairs, in one of its two orientations. Other probes are identity there. If $k=0$, prepare the scalar sector. Otherwise select any nonzero local contribution to $k$ and the orientation giving the requested sign. The fixed probes now pass **all 531,441** word settings. Concealing the random choices until preparation is complete is a substantive condition. There is no dimension inference from perfect scores alone.

## Context and replay

Coherent order control has an experimental precedent in [Procopio and colleagues](https://www.nature.com/articles/ncomms8913). The proof uses the same finite resources that connect orthonormal unitary bases, dense coding and depolarization in [Werner](https://arxiv.org/abs/quant-ph/0003070), with related success bounds for partially entangled inputs in [Feng, Duan and Ji](https://arxiv.org/abs/quant-ph/0604149). For related work on unknown measurements under dimensional assumptions see [Tavakoli and colleagues](https://arxiv.org/abs/1801.08520). The specific assumptions above include coherent order control and repeatability. There is no device-independent claim.

The accompanying script checks the overlaps by direct matrix action, verifies the two counterexamples, tests the two-analyzer inequality numerically and reproduces the proposed trial counts. Run **python -B phase.py** with Python 3.11 and NumPy, assertions enabled. All trials described are prospective.
