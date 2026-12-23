# A moving charge writes a bit and leaves it behind

**R50 · Finite quantum analogue**  
[Calculation](check.py) · [Checks and controls](results.txt)

One quantum of a conserved charge travels along a tube. It can circulate either way around the tube while moving forward. The two preparations have identical probabilities at every position, at every time, and identical energies. At one link a stationary memory responds to the **direction of circulation**. It writes the correct bit with certainty at a specified arrival time. The same carrier can leave matching records at several different places.

This addresses a measurement problem from R49. There, reading the wrong current could hide spatial transfer. Here a local coupling is given explicitly and changing its calibration can erase the evidence. The model uses a finite lattice and ordinary Schrödinger time. It does not implement the cosmological field equations or establish that the earlier charge counter can be built.

## 1. Material and receiver

Use $L+1$ rings numbered $r=0,\ldots,L$, with $L$ odd. Each ring has four sites $y=0,1,2,3$ and shift $T|y\rangle=|y+1\bmod4\rangle$. A single particle has position $(r,y)$. One degenerate memory bit at link $d=(L+1)/2$ starts in $|0\rangle$. Let $X,Z$ be its Pauli matrices with $Z|0\rangle=|0\rangle$, $P_\pm=(I\pm X)/2$. Take $\hbar=1$ and the time-independent Hamiltonian
$$
 H=\mu I-K(T+T^\dagger)
 -\sum_{r=1}^L J_r
   \left(|r\rangle\langle r-1|\otimes U_r+
         |r-1\rangle\langle r|\otimes U_r^\dagger\right),
 \qquad J_r=\frac{g\sqrt{r(L+1-r)}}{L+1}.
$$
Here $K,g>0$, omitted identities are understood, and $U_r=I$ except
$$
 U_d=I\otimes P_+ + i e^{i\epsilon}T\otimes P_- .
$$
The two memory components use a straight hop or a hop shifted by one site around the ring. The latter carries a phase. The marked interaction occupies two adjacent rings and one bit, a fixed region as $L$ grows. Every hopping term moves the particle and preserves its total charge. No time-dependent instruction triggers a gate. The engineered real hopping strengths, phase bias, blank memory and single-particle preparation are resources.

Launch at $r=0$ in either of the modes
$$
 |s\rangle=\tfrac12\sum_{y=0}^3 e^{is\pi y/2}|y\rangle,\qquad s=\pm1 .
$$
They have $iT|s\rangle=s|s\rangle$. The ordinary forward ring-bond current from amplitudes $a_y$ is $`2K\,\mathrm{Im}(\bar a_y a_{y+1})`$, by differentiating the site probabilities under the ring hopping. It equals $sK/2$ on each occupied launch-ring bond. The sum of the four currents is the expectation of $2K S$, with $S=i(T-T^\dagger)/2$. Both launch states have uniform density and zero transverse energy. The two signs refer to this physical circulation. Both carriers travel down the tube in the same longitudinal direction.

## 2. Exact writing and energy cost

Each link is unitary and commutes with $T$. Set $G_0=I$, $G_r=U_r\cdots U_1$ and $G=\sum_r|r\rangle\langle r|\otimes G_r$. Conjugating to $G^\dagger H G$ removes every link matrix. The longitudinal dynamics now factor from the ring and memory. On returning to the physical frame, every particle amplitude beyond the marked link has applied $U_d$ exactly once net. Backtracking cancels. At $\epsilon=0$, $U_d$ acts as $I$ on the bit for $s=+1$ and $X$ for $s=-1$. The carrier retains its mode. At any time the probability of position $(r,y)$ is $\Pr(r)/4$ for either sign.

The longitudinal chain is the symmetric weight representation of $-g\sum_{j=1}^L X_j/(L+1)$ on $L$ auxiliary spins. These spins only calculate the matrix. Flipping one bit connects weights $r-1,r$ with matrix element $\sqrt{r(L+1-r)}$ by counting the flips between uniform strings. Independent rotations therefore give
$$
 \Pr(r)=\binom Lr p^r(1-p)^{L-r},\qquad p=\sin^2(gt/(L+1)).
$$
At $`t_*=\pi(L+1)/(2g)`$ all auxiliary spins flip, mapping **every** $|r\rangle$ to $i^L|L-r\rangle$. Any longitudinal packet initially supported on $`r<d`$ then lies beyond the receiver, so the ideal write is insensitive to its detailed shape. An arbitrary superposition of the two circulations becomes correlated with the bit. It does not create two copies of an unknown quantum state.

Several links may have independent bits and the same calibrated coupling. For sign $-1$ every bit up to the particle's position is one. For sign $+1$ all are zero. Starting at $r=0$, all bits are correct at $`t_*`$ with no postselection. Their readout joint distribution follows from the same cumulative product $G_r$. The [direct simulation](check.py) includes two spatially distinct receivers.

Every energy level satisfies $|E-\mu|\le 2K+gL/(L+1)$. For $K=g/2,\mu=2g$ the spectrum is positive. The launch states at site 0 have mean energy $\mu$ and standard deviation $J_1=g\sqrt L/(L+1)$. Both are conserved. Adding receivers leaves the spectrum unchanged apart from multiplicity and requires more initialized memory. A single marked link has interaction norm $J_d=g/2$. At exact arrival from site 0 for $L\ge3$ the central interaction annihilates the state, so an ideal bit read there leaves its energy expectation unchanged. Other reads can exchange energy. For an unread projective $Z$ measurement only the off-diagonal bit part of that link changes. Its energy change in magnitude is at most $J_d[\Pr(d-1)+\Pr(d)]$ by Cauchy–Schwarz. Preparation, implementation of a meter and resetting the blanks have no cost model here.

## 3. When is the record accessible?

Write $P_R=\Pr(r\ge d)$. For an initial ring state $\rho$ at $r=0$ the bit reads

```math
 \langle Z\rangle=1-P_R+P_R\mathrm{Re}\!\left[i e^{i\epsilon}
                   \mathrm{tr}(\rho T)\right].
```

Indeed $Z$ interchanges the $X$ eigenstates and tests interference between the two paths. At calibration and complete transfer this measures $\langle S\rangle$. At $\epsilon=\pi/2$ the **fixed $Z$ readout** is blind to the two signs. At $\epsilon=\pi$ the assignments reverse. The two transmitted bit states remain orthogonal for a common known phase error, so a recalibrated basis can recover them. The phase reference matters.

For equal prior signs and the calibrated receiver the bit-only optimal success is $(1+P_R)/2$. The two bit states are diagonal, one always blank, the other flipped with probability $P_R$. The signal cannot be available immediately with high fidelity. Let $D$ denote longitudinal position. With arbitrary links of norm at most $g/2$ and on-site terms, $|d\langle D\rangle/dt|\le g$ by summing $2J_r\sqrt{\Pr(r-1)\Pr(r)}$ over bonds. Thus in this write protocol success $1-\delta$ from $r=0$ requires $t\ge d(1-2\delta)/g$. The exact construction has the same linear distance scaling.

For $`0\le t\le t_*/3`$ the transmission probability is at most $(\sqrt3/2)^L$. For $`2t_*/3\le t\le4t_*/3`$ the **wrong-side** probability is at most that same number. Indeed $p\le1/4$ in the first interval and $p\ge3/4$ in the second. Each unfavorable binomial term without its coefficient is at most $[p(1-p)]^{L/2}$, and the coefficients sum to $2^L$. These are small tails, not a strict relativistic light cone.

The record lasts for a window proportional to $L$ at bounded hopping strength. At $`2t_*`$ the charge has returned and the undisturbed bits are blank again. In finite dimension a fixed observable under a time-independent Hamiltonian has a finite sum of exponential terms for its expectation. Exact constancy on an open interval would imply constancy for all times. Perfect permanent writing requires some change to this setup.

## 4. Repeated reads on one run

Keep the single marked link. Perturb hopping strengths by at most $10^{-6}g$ each and add arbitrary spin-independent longitudinal site energies of magnitude at most $10^{-6}g$. Both branches use the same perturbation. The link transformation remains exact. In the transformed frame the operator change is at most $3\cdot10^{-6}g$ by row sums. Integrating the propagator difference bounds the change of the wrong-side **amplitude norm** by $3\cdot10^{-6}gt$.

Take $L=127$, $K=g/2$, $\mu=2g$, input at site 0 and $|\epsilon|\le0.005$ radians. Throughout the read window, $gt<269$. The marginal probability of a wrong $Z$ decision for either sign obeys
$$
 e_i\le\left[(\sqrt3/2)^{L/2}+269\cdot3\cdot10^{-6}\right]^2
      +\sin^2(0.005/2) < 7.1\cdot10^{-6}.
$$
Separate-time errors alone do not prove stability under repeated measurement. For actual ideal projective reads at ordered times let $P_i$ be the correct bit projectors pulled back through the **unmeasured** evolution. Put $v_0=\psi$, $v_i=P_i v_{i-1}$, $r_i=v_{i-1}-v_i$. Failure on at least one read has probability $`F=1-\|v_n\|^2=\sum_i\|r_i\|^2`$. The vectors $r_i$ lie in the respective wrong subspaces. Thus

```math
 F=2\mathrm{Re}\,\langle\psi,\textstyle\sum_i r_i\rangle
       -\|\textstyle\sum_i r_i\|^2
 \le 2\sum_i\|(I-P_i)\psi\|\|r_i\|
 \le 2\sqrt{F\textstyle\sum_i e_i}.
```

Consequently $F\le4\sum_i e_i$. For **100 reads of the same bit in one run**, at any prescribed times in this window, the probability all are correct exceeds **0.9971** with the stated errors, and **0.9999953** without perturbations. The proof accounts for measurement disturbance. It assumes instantaneous ideal readout and excludes back-action from additional hardware.

The [replay](results.txt) independently evolves the actual link matrices, verifies position probabilities and the mirrored packet, then simulates a sequence of 100 projections. Tiny residuals around $10^{-13}$ in exact-zero cases are numerical. The uniform error guarantee follows from the inequalities, independently of the seeded disorder example.
