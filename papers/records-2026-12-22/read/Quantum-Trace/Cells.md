[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Trace/Cells.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Collect separately and decide later

[Guide](README.md) · [Collective comparison](Decision.md) · [Parameter checks](../../collection/Quantum-Trace/cells.py) · [Results](../../collection/Quantum-Trace/cells.txt)

The three-bit gate consumes averages from the entire apparatus in one operation. Can the same decision be made by keeping separate records? **Yes, if the cells are supplied with synchronized auxiliary timers.** This construction gives up the single-clock decision gate. The original clock field still operates both interactions and carries the recoil. Each cell stores only its own measurement. The numerical resources are deliberately extreme. The result separates two assumptions that would otherwise be easy to confuse.

## 1. Allocate the equipment

Keep the seven interacting fields of [Joint](Joint.md), the smooth weight and both designs of [Decision](Decision.md), with $`N=30\,000\,000`$ and now $L=10^{40}$. Partition $[-4.5,4.5]^3$ into $9^3=729$ unit cubes $D_j$ with one central cube. Each cell has one observable

```math
 O_j=\int_{D_j}w(y)(\Pi_T(y)-1)\,dy.
```

Their sum equals the original $Q$. The central cell also has two observables $M_i$ supported within it. Call these 731 observables collectively $O_j$, with the last two indices assigned to the probes. Define $b_j$ to be $0.001$ for each charge and $0.002$ for each probe. Clip each $O_j$ to $[-b_j,b_j]$, writing the result as $A_j$. Clipping limits the strength of the readout Hamiltonian. The same electronics is used for both hypotheses. No mass or unknown input enters the readout settings.

Give each cell a separate free timing particle with position $Z_l$, momentum $P_l$ and mass $M=10^{80}$. Start them independently at mean position zero and mean momentum $M$, with minimum uncertainty Gaussian position width $s=10^{-40}$ and zero symmetric covariance. Their common epoch and drift are resources. Their mean kinetic energy per timer is $M/2+1/(8Ms^2)$. In free evolution through time 20 each has position rms error from $t$ at most $\sigma=11\times10^{-40}$, since its variance is $s^2+t^2/(4M^2s^2)$.

Use one independent memory per observable with canonical coordinate $q_j$, momentum $p_j$ and zero bare Hamiltonian. Let $`P_j^*=10^{15}`$ for the charges and $10^{11}$ for the probes. Write $D(p_j)$ for the momentum clipped to $`\pm P_j^*`$. In momentum space each memory starts in the real wavefunction

```math
 (P_j^*)^{-1/2}\cos(\pi p_j/(2P_j^*))\mathbf1_{|p_j|\le P_j^*}.
```

It has zero mean momentum and coordinate. Its coordinate standard deviation is $`\pi/(2P_j^*)`$, by integrating the squared derivative. A spatially separated cell requires access only to its own memory and timer. These ideal memories have continuous spectra, finite variances and no drift. Their preparation and stability are assumed.

Set $\delta=10^{-18}$ and let $k(c)=(2/\delta)\sin^2(\pi(c-3+\delta)/\delta)$ on $[3-\delta,3]$, zero otherwise. Its integral is one. The static physical Hamiltonian is
$$
 H_f+\sum_l P_l^2/(2M)+\sum_j k(Z_{l(j)})A_j D(p_j) .
$$
Here $l(j)$ is the cell of observable $j$. The last sum is a bounded self-adjoint perturbation with norm at most $`(2/\delta)\sum b_jP_j^*`$. Adding that constant to the generator makes the apparatus interaction nonnegative without changing any probability. All memory momenta are conserved. The comparison below includes disturbance of the timers and fields from the actual interaction.

## 2. Compare to shifts by the classical cell values

Let $o_j(t)$ denote the classical Galerkin values. At time 3 every $`|o_j(3)|<b_j`$. This follows from $`\|\dot{\bar Z}-e_0\|_2<0.000014`$ in [Cutoff](Cutoff.md) and the calibrated probe bound. For comparison only replace $k(Z_{l(j)})A_j$ by $k(t)o_j(3)$. The product state then evolves with the interacting fields alone, free timers and independent memory translations. After time 3 its memory coordinates have means $o_j(3)$ and their original independent noise. Clipped momenta act exactly as ordinary momenta on the prepared supports.

On this comparison vector a sum of generator errors with one factor $D(p_j)$ in each term has squared norm equal to the sum of squared norms. Indeed different translated memory states have zero momentum mean in their own factors, even for two memories sharing a timer. Write the coefficient difference as
$$
 [k(Z_{l(j)})-k(t)]A_j+k(t)[A_j-o_j(3)] .
$$
This expansion needs no reordering of field operators. As in [Decision](Decision.md), integrate the norm of the difference on the comparison vector to bound the distance to the fully interacting state.

**Timing term.** Write $`B=(\sum_j (b_j P_j^*)^2)^{1/2}<2.8\times10^{13}`$. In the interval $[3-2\delta,3+\delta]$ the global Lipschitz bound $2\pi/\delta^2$ gives integrated error at most $6\pi B\sigma/\delta$. Outside, at distance $d$ from the active window, the amplitude of a free timer in the window is at most $\sigma/d$. Using $\int dt/d\le2\log(20/\delta)<90$ out to time 20 yields a further $180 B\sigma/\delta$.

**Field term.** On $[3-\delta,3]$ the unassisted field rms errors relative to the Galerkin solution are at most $10^{-22}$ per cell charge and $4\times10^{-19}$ per probe, using (2) in [Joint](Joint.md) and $`\|\mathbf1_{D_j}w\|_2\le1`$. The classical Galerkin clock has left the switch everywhere by this time. Indeed (4) of [Cutoff](Cutoff.md) bounds its uniform position error by $K/\sqrt N+0.12(1200K)/N^{3/2}<0.001$ and the continuum clock differs from $t$ by under $6\times10^{-6}$. Thus

```math
 \|\ddot{\bar T}\|_2=\|\Delta\bar T\|_2
 \le0.0009+\sqrt3(\pi/24)N(26.4/N^2)<0.001.
```

Here the continuum clock's differentiated energy bound $0.0009$ controls the Hessian as well as the gradient of its velocity. The projected error uses (3) of [Cutoff](Cutoff.md). For either probe $`\|\dot{\bar\chi}_i\|_2\le 2.15(0.153)10^{-3}+26.4/N^2`$ by the continuum massive energy estimate and projection. Consequently $|\dot o_j|\le0.001$ for charges and $|\dot o_j|\le4$ for probes. Clipping is a contraction around each $o_j(3)$ by the scalar spectral theorem. Integrating with $\int k(t)dt=1$ bounds the second contribution by
$$
 27(10^{15})(10^{-22}+0.001\delta)
 +2(10^{11})(4\times10^{-19}+4\delta).
$$
The sum of both timing terms and the field term is **below 0.00004** in norm. This holds at every fixed time through 20. Only the free timer tail estimate is used beyond the window.

## 3. Read the memories later

At any one time in $[3,20]$ copy the 731 memory coordinates by final inspection. In the comparison state the sum of the 729 charge readings has standard deviation $27\pi/(2\times10^{15})$ and each probe has standard deviation $\pi/(2\times10^{11})$. Use the same tolerances $1.6\times10^{-11}$ and $5\times10^{-8}$ as in [Decision, section 3](Decision.md). The norm of the comparison state outside the joint tolerances is at most
$$
 \frac{27\pi}{2(10^{15})(1.6\times10^{-11})}
 +\frac{2\pi}{2(10^{11})(5\times10^{-8})}.
$$
Only the comparison noise is assumed independent. Add $0.00004$ to this amplitude and square. The resulting joint failure probability is below **0.000012**. The earlier deterministic margins apply to the sum. Both copied probes then estimate $x$ to within $`0.02\%`$ of $|x|$, and the sign of minus the summed charge minus $0.00465$ times the square of the first copied probe identifies the instrument.

This version retains the individual records long enough in model time for a light signal to cross from any cell to the centre. Classical communication after inspection and the arithmetic to evaluate the sign are assumed. We have not built a network carrying those messages. The Fourier cutoff gives each cell smearing a tail in canonical field coordinates. No strict relativistic locality follows. This test removes a simultaneous coupling to the entire room by adding synchronized local timers, very precise timing, ideal memories and a larger prepared field. It does not combine these advantages at the lower resources of the other design.
