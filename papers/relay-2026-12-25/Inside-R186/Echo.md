# Keeping a joint phase when the local references drift

**Daniel John Murray · Bounded Observer · R186 · Finite control and noise bounds**

[Guide](README.md) · [Original two-register comparison](Prior.md) · [Pulse model](Prior.md) · [Exact checks](echo.py) · [Transcript](echo.txt)

The original comparison predicts a small joint phase riding on a much larger local rotation. Can the observer remove the local rotation while keeping the joint one? Yes, given a change to the apparatus. Simply duplicating the registers inside the same energy constraint can erase the entire signal.

We give two conditional designs. Both tolerate arbitrary independent phase origins on the two sides when each origin acts equally on the two rails of that side. Both allow additional, smaller differences between the rails. One uses repeated, mirrored copies of the earlier scale profile. The other uses larger gaps for a much shorter time. For the noise budgets below, **53 wins in 60 trials** rejects the trusted separable model with false rejection probability below $0.0002$. The predicted miss probability is below $0.01$. These are model calculations for proposed preparations and measurements.

## 1. Why two copies can give the wrong answer

Each side $i=A,B$ has two registers called rails. Use a two-dimensional code
$$
 |0\rangle_i=|0,1\rangle_i,\qquad |1\rangle_i=|1,0\rangle_i,\qquad
 N_i=n_{i1}+n_{i2}=1,
$$
where $n$ counts the logical one in a rail. The two states of a rail can themselves be the equal-charge words of [R185](Prior.md). Here $N_i$ is an additional conserved count during the proposed experiment. Every unknown rotation $e^{-i\gamma_i N_i}$ acts as a scalar on this code. This holds independently on both sides and even when the angles change between trials. A phase that rotates one rail relative to the other has a different effect.

The cancellation concerns reference rotations on the state or measurement axes. Adding an energy proportional to $N_i$ **inside** the square root changes the baseline and can change the joint phase. An energy-bearing reference must be included in the source.

Suppose every rail has the same energy gap. On the code the total number of ones is two. The **single** square root of the total matter energy then acts as a scalar at every free scale. Projecting two identical simultaneous preparations onto these local counts after a diagonal evolution gives the same result as projecting first. In particular, projecting an initial product across the sides cannot reveal entanglement from this free evolution. Forming the tensor product of two separately evolved pairs would silently replace the single constraint by two generators.

## 2. Stagger the gaps, keep all the energies

Use $a$ as expansion scale, $g>0$ as energy unit and $\lambda=2\sqrt g/(\hbar\sqrt\alpha)$. Strip the factor $g/a$ from the additive matter energy. A matched pair of intervals has the following remaining energy table on the code.

| Interval | Active rails | Dimensionless energy for logical input $ij$ |
|---|---|---|
| First | First rail on each side | $Q+(i+j)d$ |
| Second | Second rail on each side | $Q+(2-i-j)d$ |

The baseline $Q$ includes all four rails. Each rail can carry $Q/4$, with the additional term $dn$ on active rails only. Our examples have positive energies even with this assignment. All terms are local in the matter Hamiltonian. No conditional operation reads the other side's bit.

On an interval with active count $l$ the reduced phase increment is $`\lambda\sqrt{Q+l d}\,da`$. Permit a positive, common multiplicative factor $1+\epsilon(a)$ on that increment. For example multiplying all participating matter coefficients on the free interval by $(1+\epsilon)^2$ inside the constraint gives this law. This models uncertain physical rates at the same scale. A lapse relabelling alone cannot change accumulated phases. A change of shape or errors placing the intervals require separate bounds.

Write $\phi_l^+$ and $\phi_l^-$ for integrated phases summed over all first and all second intervals respectively. For input count $l=i+j$ the total phase is $T_l=\phi_l^++\phi_{2-l}^-$. Define
$$
 \chi=T_1-\frac{T_0+T_2}{2},\qquad
 \delta=\frac{T_2-T_0}{2}.
$$
Launch $|+\rangle_A|+\rangle_B$. After removing the common phase, the state in binary order is
$$
 \frac12\left(1,\ e^{-i(\chi+\delta_B)},\
                 e^{-i(\chi+\delta_A)},\ e^{-i(\delta_A+\delta_B)}\right),       \tag{1}
$$
where $\delta_i=\delta+\beta_i$ includes any additional setting-independent local relative phase error $\beta_i$. Exact matching gives $\delta=0$ and $\chi=2\phi_1^+-\phi_0^+-\phi_2^+$. Strict concavity makes this difference positive for a nonzero gap. The mixed phase of the full experiment is $2\chi$. We target $\chi=\pi/2$.

For a common classical expansion rate the free generator on each trajectory is a scalar multiple of the sum of local terms. Starting with a separable preparation, the result stays separable even under correlated classical fluctuations. This is a comparison with that specified class of models.

## 3. The recorded signs

Use local Pauli operators on the code, with $Y|0\rangle=i|1\rangle$. They preserve $N_i$. In each trial choose uniformly among the three joint tests
$$
 XX,\qquad -YZ,\qquad -ZY .
$$
Record a win for a signed product of $+1$. The minus sign means reversing one reported bit. On a product state the sum of expectations is the dot product of one Bloch vector with an orthogonal transform of the other. It is at most one. By convexity **every separable preparation wins with probability at most $2/3$**. This assumes an independent setting choice after preparation, compatible calibrated axes across settings and isolated readouts. It is a trusted witness and supplies no Bell inequality violation.

For (1) the exact win probability, averaged over any joint distribution of the phases, is
$$
 p_{\rm win}=\frac12+\frac16\mathbb E\left[
 \cos\delta_A\cos\delta_B+\sin\chi(\cos\delta_A+\cos\delta_B)\right].       \tag{2}
$$
This follows directly by pairing amplitudes differing in the measured bits. No independence between errors is needed in (2).

**An exact failure threshold.** For independent sign-symmetric errors $\delta_A,\delta_B,\chi-\pi/2$ with nonnegative mean cosines $r_A,r_B,r_c$, averaging (1) gives
$$
 \rho=\tfrac14(I+r_A r_B XX-r_A r_c YZ-r_B r_c ZY).
$$
The state is entangled exactly when $r_A r_B+r_c(r_A+r_B)>1$. Above one the witness detects it. At or below one this expansion is a convex mixture of $I/4$ and states $(I\pm P\otimes Q)/4$ for single-qubit Pauli operators $P,Q$, each a mixture of product eigenstates. With perfect $\chi$ and equal local attenuation this requires $r_A=r_B>\sqrt2-1$. For general correlated errors the witness remains sufficient and can miss entanglement.

## 4. A mirrored version of the earlier scale profile

On the free interval $1\le a\le3$ use $N$ matched pairs. In pair $k=0,\ldots,N-1$ trace the profile coordinate $1\le r\le2$ once forward then backward. The two physical locations of the same $r$ are
$$
 a_k^+(r)=1+(2k+r-1)/N,\qquad a_k^-(r)=1+(2k+3-r)/N.
$$
Use the gap from R185, retaining twice its two-register baseline,
$$
 Q(r)=4\left(\frac{16561}{4176}+\frac{159049}{29928r}
                   +\frac{1531441}{727272r^2}\right)+\frac{12}{r},
 \qquad d(r)=1-3/r+2/r^2 .
$$
The gap vanishes at the joins. The active rails change there. The same code state is carried throughout. Repeating and reversing this profile in $a$ and holding the idle rails at their baseline are **new engineered matter laws**. They do not follow from the free scalar power laws of R185.

Set $\lambda=234647$. For $H_l(r)=\sqrt{Q(r)+ld(r)}$ the nominal quantities obey

```math
 \chi_0=\lambda\int_1^2(2H_1-H_0-H_2)\,dr,\quad
 D=\frac{\lambda}{2}\int_1^2(H_0-H_2)\,dr,\quad
 |\chi_0-\pi/2|<10^{-5},\quad 1412.22<D<1412.23.
```

The factor $1/N$ of each traverse cancels the number of pairs. Here $D$ is the size of a local phase before balancing.

Suppose $|\epsilon|\le s$ and the total variation of $\epsilon$ over the whole free interval is at most $V_\epsilon$. The mixed integrand has fixed sign, and so does $H_0-H_2$. Thus
$$
 |\chi-\chi_0|\le s\chi_0,\qquad
 |\delta|\le D\min(2s,V_\epsilon/N).                                 \tag{3}
$$
For the second estimate use the difference of rates at $a_k^+(r)$ and $a_k^-(r)$. Its magnitude is bounded by the variation on that pair, and those variations sum to at most $V_\epsilon$. This includes arbitrary correlations with the two local errors.

With $N=2048$, $s=0.10$, $V_\epsilon=0.20$ and $|\beta_i|\le0.10$ radians, one gets $|\delta_i|<0.239$ and $|\chi-\pi/2|<0.158$. The large number of changes and their scale calibration are real costs. They can also imply large pressure derivatives in a homogeneous description.

**A small error that destroys the signal.** Make the rate error $+\sigma$ on every first traverse and $-\sigma$ on every second, or reverse both signs with equal probability per trial. Take $\beta_i=0$. With $\sigma=\pi/(4D)$, between $0.000556$ and $0.000557$, one gets $\delta_A=\delta_B=\pm\pi/2$ and unchanged $\chi$. Averaging leaves $(I+YY)/4$, which is separable. This example violates the assumed total variation bound. Increasing $N$ does not protect against an error synchronized with the switches.

## 5. A shorter alternative with larger gaps

Keep $\lambda=234647$. Use two consecutive windows of equal scale width $w=\pi/(32\lambda)$, starting at $a=1$. Set the four-rail baseline to $Q=64$ and the full active gap to $d=24Q$. The three square roots at full gap are $8(1,5,7)$. The ideal rectangular schedule thus gives
$$
 \chi_0=8\lambda w(10-1-7)=\pi/2,\qquad
 |D|=8\lambda w(7-1)/2=3\pi/4.
$$
The factor 24 is chosen for this phase ratio. Such a large gap has no derivation from the earlier scalar registers.

Allow identical ramps on the two windows, with gap between zero and the maximum and full height for at least 98% of each window. The gap-dependent quantities $2H_1-H_0-H_2$ and $H_2-H_0$ increase with positive gap by differentiation. The first stays nonnegative. For $|\epsilon|\le0.05$ everywhere and $|\beta_i|\le0.10$,
$$
 |\delta_i|\le0.10+2(0.05)(3\pi/4)<0.337,\qquad
 |\chi-\pi/2|\le(0.05+0.02)\pi/2<0.111 .
$$
This allows arbitrary temporal variation of the multiplicative rate error. The ramps must be matched. The scale width is less than $4.2\cdot10^{-7}$ per window. A shift in the closing scale that cuts off part of one window is a different error. This design exchanges repeated switches for large local energies and precise control of a short interval.

## 6. Finite local controls and statistical decisions

Start each side in its logical zero. Hold the gaps at zero during control intervals just before the first free scale and after the last. Keep the corresponding endpoint baseline $Q>16$. Prepare the two logical plus states sequentially, then after the free windows copy each selected Pauli sign sequentially to a blank local pointer. Each logical Hadamard or controlled pointer flip is a Hermitian unitary $I-2P$. The pulse in [Readout §2](Prior.md) adds $`(g/a)(2\sqrt Q\,r+r^2)P`$ with $r=\pi(1-\cos(2\pi u/w_c))/(\lambda w_c)$ for $0\le u\le w_c=0.1$ measured from the pulse start. Only one pulse acts at a time. The reduced generator then gives the desired gate exactly up to a common phase. These gates exchange rail occupations locally while preserving $N_i$. Separate read windows matter since overlapping pulses inside the same square root can generate a joint phase at measurement.

In the common-rate model the relative gate rate has fractional deviation at most $\max r/(2\sqrt Q)$ from the ideal one by [Readout §3](Prior.md). Both sign copies together therefore have norm error below $0.00022$. The resulting probability error is at most this by purification and trace distance. Arbitrary local preparation errors in the common-rate model still leave a separable input under the hypotheses of Section 1.

The rate-noise budgets above apply **during the free windows**. The gates require their own calibration. For example, if a uniform fractional error bounded by $s_c$ also scales the reduced control generators, the norm error up to common phases is at most $4\pi s_c$ for four pulses, by summing their integrated phase errors. With 5% uncertainty in these control areas this estimate would fail to certify the statistical allowance. Unaccounted energy in the pulses or pointers, a shared readout coupling, or selection of convenient trials can invalidate the witness.

**Calibrated logical axes.** Both examples give ideal win probability above $0.96$ by (2) and $\cos t\ge1-t^2/2$. Allow a total systematic deviation of $0.01$ in the event probability per setting, including control and readout errors. The separable upper probability is $2/3+0.01$ and the alternative lower probability is $0.95$. Count missing results as losses. The exact binomial tails for at least 53 wins in 60 give false rejection below $0.0002$ and miss below $0.01$. These bounds also hold for adaptive fluctuations when the probability bounds hold conditionally on every past record, by coupling the win indicators to independent uniform draws.

**Unknown but stable logical phase origins.** Allow an additional arbitrary constant transverse rotation separately on each side. This goes beyond the arbitrary common rail phases that already cancel in the code. Use the four settings $XZ,YZ,ZX,ZY$, each chosen privately with probability $1/4$. Assign missing signs a fixed value before analysis and include this convention in the systematic bound. The sum of the Euclidean lengths of the first and last two correlations is at most one on separable inputs, by the Bloch-vector bound in [Return §4](Prior.md). The same bound holds for the average of conditional mean vectors. In the proposed designs the projection along each rotated negative $Y$ direction is at least $\cos|\chi-\pi/2|\cos|\delta_i|$ under the original residual bounds. Those two projections sum to more than $1.87$ even after averaging. The extra rotations must be fixed through this experiment and must preserve orthogonality of each local pair of transverse axes.

Use $65536$ trials. For each component average four times the signed product when its setting is chosen and zero otherwise. Reject separability if the sum of the two estimated lengths exceeds $1.35$. For each bounded score in $[-4,4]$ its conditional centered log moment generating function is at most $8t^2$, since the second derivative is a tilted variance at most 16 and the value and slope vanish at zero. Iteration and exponential Markov at $t=0.08/16$ bound the probability of any of the four component errors exceeding $0.08$ by $8\exp(-65536\cdot0.08^2/32)<0.00002$. A systematic probability error of $0.01$ per setting permits another $0.02$ of correlation error. The resulting length error is at most $2\sqrt2(0.08+0.02)$, leaving the threshold between the two hypotheses. This rule tolerates independent unknown fixed origins at the cost of more trials. Fully random logical phase drift can erase the coherences.

## 7. Replay and scope

The [script](echo.py) bounds each mirrored square root using integer square roots and composite Simpson quadrature on 2048 subintervals. Bounds on derivatives of order one to four follow recursively from differentiating $H_l^2=Q+ld$ and dividing by $2H_l>10$. On each two-step panel Taylor expansion through degree three bounds the total integrated and sampled remainders by the fourth derivative bound times $(1/60+1/36)$ times the fifth power of the step. The script checks the phase intervals, noise budgets and finite decision inequalities with fractions.

No trial outcomes have been collected. The coupling schedules and the ability to keep the free-window disturbances separate from the gate errors are assumptions. A direct additional interaction could reproduce the same statistics. The test addresses specified models of dynamics, preparations and trusted measurements.
