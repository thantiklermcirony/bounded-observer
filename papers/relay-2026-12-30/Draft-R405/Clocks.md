# A finite set of pulse lengths can force a continuous wave law

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Exact inverse theorem**

[One launch](Root.md) · [Common apparatus](Ports.md) · [Independent sampling obstruction](Steps.md) · [Tests](clocks.py) · [Output](clocks.txt)

The derivative tests in [Ports](Ports.md) need a limiting experiment. Here is a different route. It uses only equal-duration pairs of pulses and three choices of duration. **A finite list of ideal readings fixes the Hamiltonian on the sector reached by the experiment, including arbitrary subsequent visible operations.** There is no upper bound on the size or energy of the unseen system in the exact theorem. The timing and equality requirements are correspondingly strong.

## 1. What is supplied?

A visible $d$-level system with $d\ge2$, an isolated reference, a finite hidden system and one common time-independent Hermitian $H$ generating $U_t=e^{-itH}$. Prepare a maximally entangled pair $\Phi$ and any calibrated vector from a hidden launch space of dimension $b$ with isometric inclusion $P$. Below $P$ denotes the inclusion, so the projection is $PP^\dagger$. Let $Q$ include the same space as $\Phi\otimes P$ inside the enlarged system. Extend $H$ by identity on the reference as needed. The Bell coefficients $B_t,C_i(t)$ are defined by $U_t=I\otimes B_t+\sum_i F_i\otimes C_i(t)$ in [Root](Root.md).

The extra resource is coherent interference between the pulse and an idle arm, with the same phase convention at all durations. A control qubit prepared in the plus state and read along $X$ measures the real part of the overlap with the unmodified input. This assumes a controlled implementation. Averaging over a random global phase or having access only to an unlabelled channel will not do. A common energy shift can be compensated **only** with a calibrated phase. No final hidden label need be read.

## 2. The readings

Take positive $t_1,t_2,t_3$ with all pairwise ratios irrational, for instance $\tau,\sqrt2\tau,\sqrt3\tau$. For each $t$ reconstruct the Hermitian matrix

```math
 A_t=Q^\dagger\cos(tH)Q=\mathrm{Re}_{\rm op}(P^\dagger B_tP)
```

by interference on basis ports, their normalized pair sums and sums with relative phase $i$. Here $`\mathrm{Re}_{\rm op}Z=(Z+Z^\dagger)/2`$. This needs $b^2$ input settings. At $2t$ only the sum of the diagonal readings is needed. Separately measure the ordinary success $a_v(t)$ at each basis port $v$. Form two numbers
$$
 D_t=\tfrac12\mathrm{tr}(I+A_{2t})-\mathrm{tr}(A_t^2),\qquad
 L_t=\sum_v a_v(t)-\mathrm{tr}(A_t^2).
$$
**One more test per port.** Define the visible row map $F:(\xi_1,\ldots,\xi_m)\mapsto\sum_i F_i\xi_i$ and choose an orthonormal basis $\xi^\alpha$ of $\ker F$ in the direct sum of $m$ visible spaces. Its dimension is $q=d(m-1)$ since $FF^\dagger=mI$. For each basis port $v$ define

```math
 w_{\alpha,v}(t)=\sum_i\xi_i^\alpha\otimes C_i(t)Pv,\qquad
 N_t(v)=\frac1{4q}\sum_\alpha\|(U_t-I)w_{\alpha,v}(t)\|^2 .
```

These are actual joint probabilities. After the first pulse on the entangled pair use the basis $|0\rangle=\Phi$, $|i\rangle=(F_i\otimes I)\Phi$. Apply a heralded linear filter sending $|0\rangle$ to zero and $|i\rangle$ to $q^{-1/2}\sum_\alpha |\alpha\rangle\otimes\xi_i^\alpha$. It acts only on the accessible pair and produces an index register and a new visible input. Its squared Hilbert–Schmidt norm is one, so it is a contraction. It can be completed to an isometry with failure operator $\sqrt{I-L^\dagger L}$ for filter $L$. On success, interfere a second pulse with idling on this new input. Count success of the filter **and** the minus outcome on the control, with all initial trials in the denominator. Tracing the index register gives exactly $N_t(v)$. No conditional probability on a zero event is needed.

All three diagnostics are nonnegative. Indeed

```math
 D_t=\|\cos(tH)Q-Q A_t\|_{\rm HS}^2,\qquad
 L_t=\|B_tP-P A_t\|_{\rm HS}^2 .
```

For $D_t$ use the double-angle formula. In the second expansion the cross term uses the Hermitian part of $P^\dagger B_tP$ under the trace. This is why summing over a full basis is important.

**Test.** Require $D_t=L_t=\sum_v N_t(v)=0$ at all three durations. These are at most $3(b^2+3b)$ distinct preparation and measurement settings including the doubled durations. Exact probabilities require more than a finite number of shots.

## 3. The conclusion

These equalities hold if and only if, up to a hidden isometry and a sector never visited, there is a positive semidefinite $b$ by $b$ matrix $M$ with the following action of $H=I\otimes K+\sum_i F_i\otimes V_i$.

```math
 KP=0,\qquad KT_i=0,\qquad V_iP=T_i\sqrt{M/m},\qquad
 V_jT_i=\delta_{ij}P\sqrt{M/m}\big|_{\mathrm{ran}\,M} .
```

Here $T_i$ are isometries on $`\mathrm{ran}\,M`$ with orthogonal ranges perpendicular to the ports. In particular $B_sP=P\cos(s\sqrt M)$ for **every real time** $s$. Returning waves solve $\ddot x=-Mx$ at zero initial velocity. No spatial dimension, neighbour list or external metric occurs in the hypothesis. The existence of the port algebra, the reference and the clock does.

The three measured $A_t$ determine $M$ uniquely. Jointly diagonalize them and assign to a joint triple the unique $\lambda\ge0$ with entries $\cos(t_j\sqrt\lambda)$. This is mathematical uniqueness. A search through arbitrarily large energies at finite precision is ill conditioned.

## 4. Proof

**Recover the square.** $D_t=0$ makes the range of $Q$ invariant under each of the three commuting Hermitian cosines. If two real energies $p,q$ give the same triple, each time has either $t_j(p-q)\in2\pi\mathbb Z$ or $t_j(p+q)\in2\pi\mathbb Z$. Two times use the same sign. An irrational ratio forces the corresponding difference or sum to vanish. Thus the triple distinguishes all different squared energies. On the finite spectrum each joint projector is a polynomial in the cosines, for example by multiplying factors which separate its triple from each other one. Hence $H^2 Q=QM$ for $M=Q^\dagger H^2Q\ge0$. The maximally entangled vector tests all columns of an operator, so without the reference
$$
 H^2(I\otimes P)=I\otimes PM .
$$
Cosine restriction gives the claimed joint diagonalization and uniqueness.

**Recover the first step.** Take $Mx=\omega^2x$, $\omega>0$, write $p=Px$, $b_i=V_i p$, $c=\cos(t\omega)$ and $s=\sin(t\omega)/\omega$. Then
$$
 U_t(I\otimes p)=c I\otimes p-is H(I\otimes p).
$$
Here $I\otimes p$ sends any visible vector to that vector tensored with $p$. The zero of $L_t$ implies $s Kp=0$. At most one of the three times has $s=0$. Thus $Kp=0$ and $C_i(t)p=-is b_i$. For $\omega=0$, $H$ kills the input by its squared norm and the visible coefficients all vanish on it.

**Use the second record.** A sum of squared norms vanishes only if each vector is zero. Hence the null test holds for all launch superpositions and all tuples in $\ker F$. For each time with $s\ne0$ this gives
$$
 U_t\sum_i \xi_i\otimes b_i=\sum_i \xi_i\otimes b_i\quad (\xi\in\ker F).
$$
Two such times have irrational ratio. Their common fixed space is $\ker H$ by the spectral theorem. Decompose an arbitrary tuple into its kernel part and $F^\dagger F\xi/m$. Then
$$
 H\sum_i\xi_i\otimes b_i
 =\frac1m H\sum_i F_i(F\xi)\otimes b_i
 =\frac1m H^2((F\xi)\otimes p)
 =\frac{\omega^2}{m}(F\xi)\otimes p .
$$
Use a tuple supported on index $i$. Comparing coefficients of the visible basis now gives $Kb_i=0$ and $V_j b_i=\delta_{ij}\omega^2p/m$. By linearity $V_j V_iP=\delta_{ij} PM/m$ on the entire port space. The orthogonal copies, their perpendicularity to the ports and the action on them follow as in [Ports section 2](Ports.md). No injectivity of $M$ is needed.

**Converse.** The displayed action gives $H^2(I\otimes P)=I\otimes PM$ and $KP=0$, proving $D_t=L_t=0$. A launch eigenvector gives $C_i(t)p=-is b_i$, and $H\sum_i\xi_i\otimes b_i=(\omega^2/m)(F\xi)\otimes p$. This kills every tested kernel combination and proves $N_t(v)=0$ for arbitrary superpositions at every duration.

## 5. What each test buys

* The cosines give the square. The first-pulse agreement sum removes hidden drift on launch. If both pass, the entire uninterrupted agreement curve is already fixed. The last test checks what happens after intervention.
* A counterexample is a visible-only qubit with $H=\sigma_z$. At its only port the cosine and first-pulse tests pass exactly with $M=1$. Every unmodified agreement curve is correct. Yet the device has no hidden labels at all. The last test detects it whenever $\sin t\ne0$. For instance choose a nonzero component on the $z$ label and cancel its image using the $x$ label. The surviving vector is moved by $U_t$.
* A tempting stronger demand fails. The two-pair residual $E$ in [Ports](Ports.md) vanishes to fourth order under the ideal product equation but need not vanish at finite duration. In the qubit star at unit strength the part of $U_t$ acting from label $i$ to label $j$ is $\delta_{ij}I+(\cos t-1)F_j F_i/3$. This creates nonzero off-diagonal comparison amplitudes for generic $t$. The null test examines whole linear combinations that **must** stay still.
* Substituting the all-port interaction for one scalar wave in [Site](../Draft-R404/Site.md) changes which subspace counts as agreement. Check the discrepancy in [Ports](Ports.md) before applying this conclusion to a physical experiment.

## 6. Precision is part of the problem

For the scalar version of the canonical model, choose a positive frequency $g$. For any finite list of ideal durations there are arbitrarily large shifts $h$ making all $h t_j$ as close as desired to integer multiples of $2\pi$. To see this, use multiples $h=2\pi n/t_1$ and partition the unit cube of remaining fractional parts into small boxes. Two multiples must occupy the same box. Subtract and refine. Either arbitrarily large differences occur or a fixed difference is an exact period, whose multiples also work. The full pulse unitaries at frequencies $g$ and $g+h$ are then close at every specified time and its double. At time $\pi/(2h)$ their agreement probabilities approach one and zero. Thus no uniform precision guarantee over all energies and all times follows from the ideal uniqueness result.

Even simplified, the test has a useful stable part. With $X=\cos(tH)$ let $d_t=\sqrt{D_t}$. At integer multiples of this same tick

```math
 \|\cos(ntH)Q-Q T_n(A_t)\|_{\rm HS}\le n^2 d_t.
```

$T_n$ is the Chebyshev cosine polynomial. In eigenbases of $X$ and $A_t$, each residual entry is the corresponding entry of $Q$ times a scalar difference. Use $|T_n'(x)|\le n^2$ on $[-1,1]$, obtained from $|\sin(n\theta)|\le n|\sin\theta|$. This certifies the even part on a grid. It does not control arbitrary interventions or interpolate between ticks. [Steps](Steps.md) explains why a frequency bound matters there. Exact irrational timing and exact zeros are idealizations. No implementation is claimed.
