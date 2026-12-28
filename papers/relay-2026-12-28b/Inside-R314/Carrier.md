# Which end of a transfer sets the clock?

**Daniel John Murray · Bounded Observer · R314 · Finite construction for review**

[Guide](README.md) · [Coordinate test](Null.md) · [Calculation](carrier.py) · [Output](carrier.txt)

If the **receiving** site's switches control a crossing that requires three open directions, a carrier unchanged by every crossing has probability proportional to inverse volume. If the **sending** site controls it, the weight is proportional to volume. Both exchanges are reversible and agree on all homogeneous calibrations. For the same three sites the clocks read $11/14$ and $5/8$.

## 1. Calibrating the switches with a moving record

Use the supplied four-state spin of R310, Rigidity and Waves. Its three directional readers $A_i$ and clock generator $G$ are pairwise anticommuting Hermitian involutions. Add four two-state switches to the three cyclic counters. Let $B(z)$ be the real rotation with first column $b(z)=(\sqrt{1-z},\sqrt z)^T$. A homogeneous station prepares

```math
 f=b(N)\otimes b(t_1)\otimes b(t_2)\otimes b(t_3),\qquad 0<N,t_i\le1 .
```

The on-projectors are $D$ for the clock and $P_i$ for spatial switches. Rotate the spin when the clock is on. Shift by the sign of $A_i$ when the clock and switch $i$ are both on. Finish with a local flag reflection. In Fourier coordinates this is

```math
 U(k,\theta)=R\,e^{-i\theta DG}\prod_{i=1}^3 e^{-ik_i DP_i A_i},
 \qquad R=2|f\rangle\langle f|-I .
```

The all-on setting realizes the R310 walk. Other settings allow holds and extra memory outside the strict hypotheses of R310.

At uniform position prepare the positive $A_i$ sign and read $-iGA_i$ after one flight. Expanding the rotation gives mean $N\sin(2\theta)$. For a localized origin along $i$, uniform transverse counters and that same initial sign, the mean signed step counting a hold as zero is $v_i=Nt_i$. The final reflection leaves both readings unchanged.

The numbers also describe long waves. Put $J\psi=f\otimes\psi$, $H=\theta DG+\sum_i k_i DP_i A_i$ and $\delta=|\theta|+\sum_i|k_i|$. Then

$$
 U^2 J=J(I-2iH_{\rm eff})+O(\delta^2),\qquad
 H_{\rm eff}=J^\dagger HJ=N\left(\theta G+\sum_i t_i k_i A_i\right).
$$

Indeed $(H+RHR)J=2JJ^\dagger HJ$. Scaling all angles together from zero gives a second derivative norm at most $4\delta^2$ for the two-flight product by the product rule. Comparing with $J e^{-2iH_{\rm eff}}$ and telescoping costs at most $4m\delta^2$ after $m$ pairs. The effective generator squares to $N^2(\theta^2+\sum_i t_i^2 k_i^2)I$. This estimate concerns modes present on the array.

Use a shared signal speed and local clock unit across homogeneous calibrations. Then directional lengths in those units are $a_i=N/v_i=1/t_i$. For diagonal geometry

$$
 V=a_1a_2a_3,\qquad \tau=t_1t_2t_3=1/V .
$$

Common unit changes cancel in normalized weights. The interpretation assumes these standards, orthogonal directions and independently tunable switches. No shear measurement follows.

## 2. The transfer itself selects a state

Put one spin-carrying excitation with blank flags on a finite connected graph in the cell. For each adjacent pair $i,j$ define a bank $C_{ij}$ that applies the calibrated spatial rotations $\bigotimes_k B(t_{jk})$ at $i$ and $\bigotimes_k B(t_{ik})$ at $j$. These controls extend across just that edge. The competing rule instead uses the local settings at each end. Neither touches the clock flag.

Write $S_{ij}$ for the site swap and $\Pi$ for an accepted subspace projector on the spatial flags. Conjugate a conditional swap by the bank,

$$
 U_{ij}=C_{ij}^\dagger\big[I+(S_{ij}-I)\otimes\Pi\big]C_{ij},\qquad
 E_{ij}=(I-U_{ij})/2 .
$$

This local unitary involution moves a record with arbitrary spin and external entanglement intact. $E_{ij}$ projects onto its minus sector. Undoing the bank after transfer need not restore the flags. They are physical outputs. Reversing the full exchange restores the input.

**When must all three switches be open?** Use the same nonzero $\Pi$ everywhere. Demand zero transmission when any one directional dial is zero for every choice of the other two. This can also be a limiting blocking test. At each binary corner except $111$ the flag vector is that basis vector and its transmission probability is its squared projected norm. Thus $\Pi$ kills seven basis vectors, forcing $\Pi=|111\rangle\langle111|$. Factorized rotations, a fixed acceptance subspace and these tests are extra premises. A crossing along one direction alone need not pass them.

From $i$ with blank flags, arrival at $j$ has probability $\tau_j$ under receiving control and $\tau_i$ under sending control. The initial flags are fixed and final flags summed over, so differing probabilities respect reciprocity of the full unitary matrix elements.

A blank-flag state of site amplitudes $\psi_j$ is fixed by every exchange precisely when the accepted amplitudes on each edge match before swapping. For receiving control

```math
 \sqrt{\tau_j}\,\psi_i=\sqrt{\tau_i}\,\psi_j .
```

Connectedness and positivity force a unique normalized site vector up to phase, independently of the spin. Reversing the control assignment inverts the ratios. The probabilities are

$$
 w_j^{\rm receive}=\frac{1/V_j}{\sum_l1/V_l},\qquad
 w_j^{\rm send}=\frac{V_j}{\sum_l V_l}.
$$

An unread label of origin can spoil this cancellation. A classical mixture with the same weights does not pass the interference test.

If an edge along $k$ checks only switch $k$ under receiving control, it demands $w_j/w_i=t_{jk}/t_{ik}$. A positive common vector exists exactly when these ratios multiply to one around every cycle, by transporting a root amplitude along paths. Inverse volume works exactly when the product of the other two switches agrees across every such edge. Separate stretches $t_{jk}=t_k(x_{jk})$ on a rectangular grid pass. An uneven isotropic grid with $t_{jk}=1/a_j$ instead gives $w_j\propto1/a_j$ for this one-switch rule.

## 3. Which clock reads this average?

The common vector must be prepared. Use the measured transfer ratios and a spanning tree. Starting with unit amplitude at its root, rotate each parent's remaining amplitude into successive child subtrees according to their shares of the remaining weight. Recurse with common phases. This costs one calibrated two-site rotation per tree edge. Reversibility does not prepare the reference spontaneously.

There is also a local, time-independent energy test. In units of a positive penalty take

$$
 K=Q_{\rm unready}+\sum_{ij\ {\rm edges}} E_{ij},
$$

where $Q_{\rm unready}$ penalizes any nonblank flag. Each term is positive and each exchange projector generates its exchange by $e^{-i\pi E_{ij}}=U_{ij}$. The common blank vector $d$ spans the zero eigenspace before including spin. The finite orthogonal complement has some gap $g>0$. No commutativity is required.

Apply the clock switch from the flight in the input frame with real strength $\lambda$,

$$
 C=\sum_j |j\rangle\langle j|\otimes B(N_j)^\dagger D B(N_j),\qquad
 K_\lambda=K\otimes I+\lambda C\otimes G .
$$

Unused factors are identities. This is the same clock pulse in a rotated flag basis. Its exact compression gives spin energy $\lambda\mu G$ with

$$
 \mu=\langle d|C|d\rangle=\sum_j w_jN_j .
$$

For receiving control this is the inverse-volume lapse, giving the $r=-3$ isotropic clock of R312, Merge. A clock-only pulse on the prepared vector also gives the exact mean $\mu\sin(2\theta)$ in the sign test of §1.

Compression need not describe the full evolution. For the lowest energies $e_\pm$ in the two spin sectors, when $`2|\lambda|<g`$,

$$
 0\le \pm\lambda\mu-e_\pm\le
 \frac{\lambda^2\mu(1-\mu)}{g-2|\lambda|}.
$$

The trial vector $d$ gives the first inequality. Write a competing unit vector as $c d+z$ with $z\perp d$. Its excess over the trial energy is at least $`(g-2|\lambda|)\|z\|^2-2|\lambda|\sqrt{\mu(1-\mu)}\|z\|`$, since $C^2=C$. Minimize that quadratic. Thus the derivative of half the signed splitting gives the clock average. No exact finite-strength phase gate or uniform gap in system size follows.

## 4. What can change the answer?

For the [three-site calculation](carrier.txt), $\tau=(1/4,1/8,1/16)$ and $N=(7/8,3/4,1/2)$. The weights are $(4,2,1)/7$ and $(1,2,4)/7$. The first-to-second transfer probabilities are $1/8$ and $1/4$.

Writing amplitudes in a density $\rho_j>0$ replaces $\psi_j$ by $\phi_j=\psi_j/\sqrt{\rho_j}$ with inner product $\sum_j\rho_j\bar\phi_j\chi_j$. Conjugate transport operators by the same map. Site probabilities remain $\rho_j|\phi_j|^2=|\psi_j|^2$. Preparing constant components after changing density would generally prepare a different physical state. A coordinate change cannot select either rule.

The boundary wiring across unequal sites remains an extra law. So do the common calibration of different carriers and the choice to read the invariant mode. The calculation does not fix a length mean, turn the probe into electromagnetic energy, or supply the missing directional response in the [coordinate test](Null.md).
