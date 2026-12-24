[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Collision/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The encounter itself can trigger an exact repair

**R118 · 25 December 2026 · Continuous time on a spatial lattice**

[Matrix and flight checks](../../../../papers/records-2026-12-25/Inside-R118/Collision/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R118/Collision/check.txt)

A fast packet overtakes a slow one. A contact compares the assignment of two labels to the two velocities. The slow packet leaves carrying the flag. The fast one carries away a copy, which the reader loses. Even though the comparison is sensitive to the relative group velocity, the balanced assignment, the logical qubit and the **entire incident wavefunction** can return exactly in the free comparison frame.

This result holds for asymptotic scattering. It uses a bounded, nonnegative Hamiltonian with finite-range couplings. There is no scheduled gate or external clock. The price is a specially matched interaction, degenerate controls, two blank bits per encounter and a restricted comparison. A literal time delay fails a separate test below.

## 1. The free carriers and the reported effect

Use two distinguishable rails on the infinite line of integer sites with slow position $x$, fast position $y$, separation $r=y-x$. In units with lattice spacing and $\hbar$ equal to one, the free energy and velocities are

```math
 H_0=\epsilon_s(k_s)+\epsilon_f(k_f),\quad
 \epsilon_e(k)=2J_e(1-\cos k),\quad v_e=2J_e\sin k_e,\quad
 w=v_f-v_s,\quad v_* = 2(J_s+J_f).
```

Here $J_s,J_f>0$. These are nearest-neighbour hopping bands. Use incoming momentum support with $w\ge\delta>0$. Both velocities can be positive. The slow rail carries a logical qubit. Let $|0\rangle_A=|L\rangle$ and $|1\rangle_A=|R\rangle$ denote opposite assignments of two locally distinguishable labels, one on each rail. In $L$ the first label rides on the slow packet. The two assignments have identical total free dynamics. Both labels are required to coherently exchange the assignments. The encoded input is the balanced assignment $|+\rangle_A$ with any logical qubit. All internal labels are degenerate in $H_0$.

We construct a reported binary comparison with first effect at each pair of momenta

```math
 \boxed{E_0(k_s,k_f)=\frac12\left(I+\frac{w}{v_*}Z_A\right).}
 \tag{1}
```

For example $J_s=1/2,J_f=3/2$ at $k_s=k_f=\pi/2$ gives velocities 1 and 3 and first-port probabilities $3/4$ and $1/4$ on $L,R$. At fixed $k_s$ the contrast varies sinusoidally with $k_f$. For a packet, integrate (1) against its momentum probabilities. The balanced assignment gives a fair flag **at each momentum**, which lets the repair restore relative amplitudes throughout a finite band.

## 2. What the scattering operator must do

Use a retained bit $F$ on the slow rail, a copy bit $G$ on the fast rail, a two-state selector $T$ and a spare bit $D$ on the slow rail. All start in zero. First describe the required operator in momentum space. Section 3 implements it by one time-independent Hamiltonian.

Prepare $T$ in $`\sum_{e=s,f}\sqrt{J_e/(J_s+J_f)}\,|e\rangle`$. With $X$ the qubit flip, set $P_\pm=(I\pm X)/2$, $\rho_s=1,\rho_f=-1$ and define

$$
 U_e=P_++i\rho_e e^{ik_e}P_- .
$$

This is a coherent comparison of a one-site displacement with no displacement, with a fixed quarter-turn phase. The negative-$`X`$ path acquires the translation phase. It is the sine in the group velocity that makes this a velocity measurement for these particular bands.

1. Apply $U_e$ to $F$ conditional on $T=e$. Flip $F$ if $A=1$. Copy $F$ into $G$.
2. Apply $U_e^\dagger$ to $A$ conditional on $T=e$. Flip $A$ if $F=1$, then apply a Hadamard to $A$. Undo the preparation of $T$.
3. Retain $F$, release $G$ and never use it in the recovery.

For $L$ the first probability at fixed $e$ is $|(1+i\rho_e e^{ik_e})/2|^2=(1-\rho_e\sin k_e)/2$. For $R$ it is the complement. Averaging with the selector weights proves (1). The flag really distinguishes the two assignments on calibration inputs.

For the encoded input, conditioned on $F=G=b$, the unnormalized assignment after step 1 is $U_e|b\rangle/\sqrt2$. This follows from the equal diagonal and equal off-diagonal entries of $U_e$. Thus step 2 gives $|+\rangle_A/\sqrt2$ for **both** flags and every $k_s,k_f,e$. The selector can be unprepared. The final joint state factors into the original encoded state and wavefunction, the clean auxiliaries and $`(|00\rangle+|11\rangle)_{FG}/\sqrt2`$. In this scattering circuit tracing out $G$ immediately after the copy gives the same accessible channel as tracing it at the end. Neither choice supplies a phase reference. Two blank bits have been spent. Irreversibility means loss of access to the departing copy.

**Does the logical qubit just sit out?** It can in the simplest setting. To remove any common unaffected internal factor, select one of four degenerate mixers before step 1 and its inverse after step 2. In physical assignment coordinates take

```math
 M_U=\frac1{\sqrt2}\begin{pmatrix}I&U^\dagger\\U&-I\end{pmatrix}
 (\mathsf H\otimes I),\qquad
 U\in\{I,i\sigma_x,i\sigma_y,i\sigma_z\}
```

with $\mathsf H$ the Hadamard and the Pauli matrices acting on the logical qubit. The mixed code is $(\psi,U\psi)/\sqrt2$. Immediately after recording, rotate the $R$ polarization by $U^\dagger$, perform step 2, rotate it back by $U$ and undo $M_U$. This recovers every logical state. In code and complement coordinates the four effective assignment differences are $`\begin{pmatrix}0&U^\dagger\\U&0\end{pmatrix}`$. They anticommute in pairs and square to identity. Their sixteen ordered subset products are trace orthogonal since every nonempty product changes sign under conjugation by a generator. Thus they span every four-by-four matrix. At any $w\ne0$ there is no common nontrivial commuting internal observable on that space. This is the four-setting mechanism of R117, now with the coefficient in (1). The mixer setting must be known.

## 3. Local motion supplies the trigger

Here is an explicit realization extending the position-dependent transformation used in R103. Write $B$ for the entire desired translation-invariant circuit, including the spare channel construction below. Every elementary operation commutes with the free motional Hamiltonian when applied uniformly. Construct a unitary $V$ that is identity far to the left in $r$ and equals $B$ far to the right. Replace each circuit gate by a version switched on to the right of its own cut $r=c_j$, and take their product in circuit order. Use increasing cuts with wide fixed gaps. Onsite internal gates simply act on all configurations with $r\ge c_j$.

A conditional translation needs care. Shifting just one component on a half-line would leave a missing site. For each selected rail $e$ set $S_e f(z)=f(z+\hat e)$ with $z=(x,y)$, whose Fourier multiplier is $e^{ik_e}$. On the negative-$`X`$ path implement $\mathrm{diag}(S_e,S_e^\dagger)$ on the two channels of $D$. First flip $D$ at each active configuration. Then swap channel 0 at $z$ with channel 1 at $z+\hat e$ for each active $z$. The scheduled pairs are mutually disjoint because the channel labels differ. On the whole line this gives exactly the stated pair of shifts. Truncating the swaps at the cut still gives a unitary. Use the corresponding phase $i\rho_e$ and undo the path basis change. Use the reverse sequence with conjugate phases for the inverse operation at the later cut. In the far-right circuit $D$ starts and ends at zero. The intermediate cut convention is immaterial for scattering as long as it is unitary and finite range.

Set

$$
 H=V H_0 V^\dagger .
$$

Then $0\le H\le4(J_s+J_f)I$. Common translations are a symmetry. The product $V$ has finite hopping range because the circuit has fixed depth. Far from any cut, every nearby gate is either absent or its uniform version. The latter commute with $H_0$. Hence $H-H_0$ has matrix elements only within a finite collar of the cuts. With sufficiently separated cuts, on each collar only the corresponding gate is active in the conjugation, since earlier uniform gates cancel against their adjoints and later ones are absent. Thus the copy can be followed by interactions that do not use $G$. The two carriers interact only at bounded separation. This is a two-body model with correlated hopping, not a scalar onsite potential. The nonlocal half-line definition of $V$ is a method of specifying the **local Hamiltonian**, not a half-line control operation performed by an observer.

Let $\Psi$ be any incoming state in the stated velocity band. Free evolution places $r$ to the left of every cut with probability tending to one as $t\to-\infty$ and to the right as $t\to+\infty$. For smooth momentum envelopes this follows by Fourier transforming in total momentum $P=k_s+k_f$ and integrating by parts in $q=k_f$ at fixed $P$. The derivative of $H_0(P-q,q)$ is $w$. On the wrong side the phase derivative $r-tw$ has magnitude growing at least linearly in $|t|$ and in distance beyond a fixed cut, so the squared tails are summable. Approximation in norm extends the result to the band. Therefore

$$
 \Omega_\pm=\lim_{t\to\pm\infty}e^{itH}e^{-itH_0},\qquad
 \Omega_-=V,\quad \Omega_+=VB^\dagger,\quad
 S=\Omega_+^\dagger\Omega_-=B
$$

on that subspace. In particular $[S,H_0]=0$ for the full continuous time law. It is $H$ that is conserved during the encounter. Generally $[H,H_0]\ne0$.

This does not implement a perfect test of whether the carriers are nearby **at one specified instant**. A free time translation of an incoming packet still encounters the contact and receives the same scattering operation. The local trigger evades no condition requiring a remote translated input to remain unaffected. It simply fails that extra condition.

## 4. A real obstruction to replacing the displacement by a delay

One might instead ask for the literal first probabilities $\cos^2(\kappa\epsilon_s)$ on $L$ and $\cos^2(\kappa\epsilon_f)$ on $R$. On the balanced code their average $p_0(k_s,k_f)$ is generally nonconstant. Put $p_1=1-p_0$. Restrict recovery to conserving both total momentum and the free energy of the two rails with degenerate registers. For $J_s\ne J_f$, at fixed $P$ the dispersion in $q$ is a single shifted cosine of nonzero amplitude. Each pair $(P,E)$ selects a unique positive-relative-velocity momentum pair away from thresholds. Consequently the result $b$ changes the incident weight in that sector from $d\mu$ to $`p_b\,d\mu`$ before normalization.

Even allowing arbitrary unitary recovery inside each conserved sector, the best average squared fidelity with a fixed pure incident state is

```math
 \overline F_{\max}=\sum_b\left(\int \sqrt{p_b}\,d\mu\right)^2
 =1-\sum_b\mathrm{Var}_\mu(\sqrt{p_b}).
```

The overlap in each sector is bounded by the product of its norms. Align the normalized vectors inside each sector to attain the bound for the chosen state. Such arbitrary alignment need not itself be finite range. For two equally weighted modes at $P=\pi$, $q=\pi/3,\pi/2$, the example couplings above and $\kappa=\pi/6$, the first probabilities on the code are $1/2,3/8$. The maximum average is $0.996014848$. Discrete modes illustrate the bound, also approached by sufficiently narrow incident bands.

**Finite range imposes a second limit.** In this scalar free lattice with finitely many degenerate internal states, a finite-range perturbation supported in finitely many relative sites cannot implement those exact nonzero time-delay probabilities on an open momentum interval. At fixed $P$, put $z=e^{iq}$. Both the free energy and the other propagation root are rational functions of $z$ because the free recurrence is nearest neighbour and the product of its roots is constant. Outside the contact use the incident, reflected and transmitted waves. Matching them across the finite contact gives a finite linear system rational in $z$. On any regular subinterval the scattering amplitudes are rational by elimination. Decoupled bound modes may be omitted. The two roots have equal absolute velocity, and complex conjugation on the unit circle replaces $z$ by $1/z$ and conjugates coefficients. Thus any sum of output port probabilities of this kind is rational too. In contrast $\cos^2(\kappa\epsilon_f)$ has an essential singularity at $z=0$ for nonzero $\kappa J_f$. Analytic continuation rules out agreement on the interval. This obstruction applies to a fixed finite contact with these free channels. A continuum of additional modes, an external time switch or agreement at a finite set of momenta changes the question.

## 5. Finite flight and testing

Start at $-t$ with free input $e^{itH_0}\Psi$ and compare at $+t$ with $e^{-itH_0}B\Psi$. Let $\delta_\pm$ be the free endpoint probabilities outside the corresponding constant regions, including a buffer for all shifted links. The norm error is at most $2(\sqrt{\delta_-}+\sqrt{\delta_+})$. Insert $V e^{-2itH_0}V^\dagger$ and bound each endpoint mismatch by twice its tail norm. This is a finite-time estimate, not exact finite-time localization.

**Why the limit cannot be uniform in arrival time.** Fix total momentum $P$ on the infinite line. For a finite contact the operator $D_P=H(P)-H_0(P)$ has finite rank, since only finitely many relative sites and internal states occur in it. In the free comparison frame over any finite interval of duration $T$, let $U_T$ denote the actual evolution. Integrating the derivative of the interaction-picture evolution gives the trace-norm bound

```math
 \|U_T-I\|_1\le T\,\|D_P\|_1 .
```

For $n$ orthonormal encoded packets $u_j$, the vectors $v_j=(B-I)u_j/\gamma$ are orthonormal with $\gamma=\sqrt{2-\sqrt2}$, since the target changes the blank pair $00$ to the same balanced superposition of $00,11$ on every input. If $`\|(U_T-B)u_j\|\le\varepsilon`$ on each, then

```math
 n(\gamma-\varepsilon)\ \le
 \sum_j |\langle v_j|(U_T-I)u_j\rangle|
 \ \le T\,\|D_P\|_1 .
```

The last step pairs the operator with a partial isometry with suitable phases. Thus no finite duration implements the stated joint gate uniformly over an open momentum interval in this fibre. Even if one cares only about the flag, compactness of $U_T-I$ makes the probability of changing the blank approach zero along any orthonormal sequence of such packets, whereas the scattering result gives $1/2$. These statements allow arrival times and locations to vary. They do not forbid high accuracy on a prescribed packet.

Run `python -B check.py` with NumPy. The first check uses 320 momentum pairs. The second implements the actual truncated swaps and autonomous propagator on a cyclic relative grid at $P=\pi$. The far seam is a second interface, counted among the bad tails. The script checks contact support, unitarity and the state error relative to the entire freely propagated output. At flight times $\pm320$ the norm error is about $0.0002863$ with bound $0.0010161$. This is a finite numerical illustration, not the infinite-line proof.

A test could prepare $L,R$ separately, compare their first-port contrast against $`w/v_*`$ across the bands, then test the balanced return by interference against a freely propagated copy on separate trials. The second test needs sensitivity to motional phase as well as the internal qubit. The model predicts zero asymptotic distortion under its calibrated contact. Mistuned hopping, reflected paths or correlations with unreturned controls can spoil it. A real apparatus would need independent verification of the Hamiltonian. Bounded band velocities and finite-range hopping do not establish strict relativistic microcausality. No laboratory or gravitational implementation is claimed.
