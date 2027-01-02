# What must a measuring device exchange with the spins?

**Bounded Observer R589 · Autonomous sign readout and limits on parity**  
[Previous comparison](../Draft-R588/Experiment.md) · [Numerical checks](reference.py) · [Transcript](reference.txt)

A single two-level sensor can read whether two spins turn in the same direction, restore **any** joint spin state, and do both under a fixed Hamiltonian. The coupling stays on. The sensor has to be read at the right time. We also identify a restriction under which that same task is impossible even with an arbitrarily large apparatus.

Two distinctions carry the argument. Reading the signs of the generators and faithfully reading the parity of the instantaneous states are different tasks. A fixed physical interaction and a fixed scattering unitary are different assumptions when the specimens keep moving inside the detector.

## 1. A working sensor

Take $\hbar=1$, $a=1/\sqrt3$, $b=\sqrt{2/3}$ and $h=bX+aZ$. Allow independent signs $s_i=\pm1$ with free dynamics $F=\sum_i s_i h_i$. R588 used $s_0=+1$. A degenerate sensor starts in the positive X state. Use the time-independent joint Hamiltonian

```math
 H=I\otimes F+K,\qquad
 K=\sum_{j=0,1}|j\rangle\langle j|\otimes\sum_i k_{ji},\qquad
 k_{0i}=\sqrt3\,Y_i,\quad k_{1i}=h_i.
```

The two spins can be in an arbitrary mixed state, even entangled with a spectator. Both are within range of the sensor. The sensor has no input telling it which signs to expect.

**Exact readout.** At $T=\pi/2$ the answer to a single X question on the sensor is $s_0s_1$ with certainty. The spins have returned to their initial joint state, including all correlations with a spectator.

**Proof.** On branch 0 each local field has length 2 because $Y$ anticommutes with $h$. Its propagator is $-I$. On branch 1 the field is $(1+s_i)h_i$ and the propagator is $-s_i I$. Distinct sites commute. For $n$ spins the entire propagator is therefore

$$
 (-1)^n\mathrm{diag}(1,\prod_i s_i)\otimes I.
$$

A single pointer accumulates the product without recording the factors separately. In particular the two-spin apparatus reads relative orientation even if both spins start maximally mixed. There is no preparation or measurement of the spins. This is an inference about the **coupled** dynamics restricted to a known family. It cannot serve as a Lüders measurement of $Z_0 Z_1$. The latter must respond to changes of state at fixed generator, which this detector ignores completely.

**A weaker coupling using only laboratory Y and Z.** Take

$$
 \beta=\frac{13-\sqrt{94}}{5\sqrt3},\qquad
 \alpha=\sqrt{\beta^2+2a\beta},\qquad
 T=\frac{3\pi}{\sqrt{1+\alpha^2}}.
$$

Use $k_{0i}=\alpha Y_i$, $k_{1i}=\beta Z_i$. The first branch has angle $3\pi$ for both signs. The second has $3\pi$ for positive and $2\pi$ for negative since $5(1+\beta^2)=26a\beta$. This gives the identical terminal operator at $T\approx7.4832$. Both designs require calibrated axes and scale. A transverse direction is a physical resource. The second design avoids coupling along $h$ itself.

## 2. Sharp time and strength in a specified class

Consider the same two-branch architecture, with arbitrary traceless local fields $`k_{ji}=\mathbf{k}_{ji}\cdot\sigma_i`$ independent of signs, no other interactions, and a sensor initially in $|+X\rangle$. Require the product of all signs to be read perfectly for **every** sign string at one time, with the full input spin state returned for every input. Take $n\ge1$.

**Minimum time is $\pi/2$.** For any fixed signs, branch evolution on the spins must be a scalar in each branch. Indeed tracing the pointer gives the equal mixture of two pure-state outputs for a pure input. To equal that pure input both outputs must be the same ray, for every input. A product unitary proportional to identity has each factor scalar. Each local Hamiltonian is traceless, so the local scalar phases are $\pm1$. Write

```math
 T\,|\mathbf{k}_{ji}\pm\mathbf{h}|=\pi m_{ji,\pm}
```

with nonnegative integers $m$ and $|\mathbf{h}|=1$. Flipping one sign must reverse the sensor phase. At its site exactly one branch has an odd difference $m_+-m_-$, the other an even difference. The reverse triangle inequality gives $\pi\le\pi|m_+-m_-|\le 2T$ on the odd branch.

**Minimum coupling norm at that time.** At $T=\pi/2$ each odd branch has length difference 2. Equality forces a collinear local field with strength at least 1. Each even branch has equal lengths, hence a transverse field with $\sqrt{1+|\mathbf{k}|^2}$ a positive even integer. Its strength is at least $\sqrt3$. The norm of the total coupling is the larger of the two branch sums of strengths because the site terms act on distinct factors. The minimum is
$$
 \lceil n/2\rceil\sqrt3+\lfloor n/2\rfloor.
$$
At least one branch contains $\lceil n/2\rceil$ or more transverse fields. Balancing these assignments attains the bound. For two spins swap the field choices at site 1 only. The final operator becomes $\mathrm{diag}(s_1,s_0)\otimes I$ and the coupling norm is $1+\sqrt3$. This is a restricted optimum. It does not cover a larger sensor, a different circuit, or a requirement allowing the spins to end in some other state.

### Exact tradeoff at any imposed read time

Put $k=2T/\pi\ge1$. Let $p_e,p_o$ be the smallest even and odd nonnegative integers at least $k$. The least possible strengths of the even and odd branches at one site are
$$
 E(k)=\sqrt{p_e^2/k^2-1},\qquad O(k)=\sqrt{(p_o^2+1)/k^2-1}.
$$
The smallest norm of the whole coupling is $\lceil n/2\rceil\max(E,O)+\lfloor n/2\rfloor\min(E,O)$.

To prove this, put $p=m_++m_-$ and $q=|m_+-m_-|$. The two distances from the field vector to $\pm\mathbf h$ are $2m_\pm/k$ in some order. These distances exist exactly when $q\le k\le p$, by the triangle inequalities for two centers separated by 2. The squared length of the field is $(p^2+q^2)/k^2-1$ by adding the two squared distances. The two integers have the same parity. Minimizing therefore uses $(p_e,0)$ or $(p_o,1)$, as applicable. A field realizing each pair exists in a plane through $\mathbf h$. Choose $m_+\ge m_-$ at each site. The phase at the negative sign can supply a known offset, removed once by fixing the output labels. Balancing the larger strengths across branches gives the norm formula. The jumps when an integer time is exceeded arise because exact spin return is required at the specified instant.

### The least interaction action for two spins

For two spins, minimizing $`T\|K\|`$ over **all** admissible read times gives $\pi\sqrt6/2$ at $T=\pi$. Indeed, after dividing by $\pi/2$, the minimum at fixed $k$ is
$$
 \sqrt{p_e^2-k^2}+\sqrt{p_o^2+1-k^2}.
$$
It decreases on each interval $(j-1,j]$ with constant $p_e,p_o$. At an even integer $j\ge2$ it is $\sqrt{2j+2}$. At an odd integer $j\ge1$ it is $1+\sqrt{2j+1}$. The smallest value occurs at 2.

**One sensor taking two paths.** Set $`B_i=3h_i/4+\sqrt{15}\,Y_i/4`$ and
$$
 K=|0\rangle\langle0|\otimes B_0+|1\rangle\langle1|\otimes B_1.
$$
In each arm only the spin at that site feels the sensor. Its field length is 2 for positive sign and 1 for negative. The other spin evolves freely and returns with phase $-1$ after time $\pi$. Thus the entire operator is $-\mathrm{diag}(s_0,s_1)\otimes I$. Recombining the paths and reading the interference gives the relative sign. The minimum refers to the dwell interaction alone. Path preparation, transit, recombination and synchronization require separate resources. A relative path phase error $\delta$ changes the success probability to $\cos^2(\delta/2)$. Full loss of path coherence gives a fair coin. A blind run with both couplings absent tests the path phase under the assumption that adding the couplings does not introduce further arm-dependent phases.

### Reading at separated sites

Encode the two arms as $|10\rangle,|01\rangle$ of two distant sensor qubits. Start with their equal positive superposition. At each site $i$ use only the local coupling $`|1\rangle\langle1|_i\otimes B_i`$. The one-excitation sector is invariant. At time $\pi$ the sensor state up to a common phase is
$$
 \frac{s_0|10\rangle+s_1|01\rangle}{\sqrt2}.
$$
Each local X result is fair. Their product is $s_0s_1$. No information about the relative orientation arrives at one site until the two results can be compared. This realization uses prior entanglement, synchronized local axes and a later classical message. The coupling norm quoted above applies within the invariant sector. The full two-qubit extension has twice that norm. The experiment spends the entangled sensor state. It establishes no need for entanglement if separate sign measurements and an absolute reference are allowed.

**A drifting-phase control.** Interleave signal trials with matched reference trials having both couplings off. For the reference both spins evolve freely for $\pi$ and return. In each pair of trials randomly choose one of two correlations, $X\otimes X$ or $X\otimes Y$, with equal probabilities. Use that same choice on both trials. Multiply the two measured correlation signs to form one variable $W=\pm1$. With no detector bias, positive visibilities $v_s,v_r$ and arm phases $\delta_s,\delta_r$ fixed independently of the random choice, the two vectors of mean correlations are $s_0s_1v_s(\cos\delta_s,\sin\delta_s)$ and $v_r(\cos\delta_r,\sin\delta_r)$ in a suitable phase convention. Conditional independence of the two trials gives
$$
 \mathbb E W=\tfrac12 s_0 s_1 v_s v_r\cos(\delta_s-\delta_r).
$$
Thus a phase that changes arbitrarily **between** pairs cancels when equal within each pair. A positive lower bound $m$ on $v_s v_r\cos(\delta_s-\delta_r)$ gives a wrong-sign probability at most $\exp(-N m^2/8)$ for the sign of the sum over $N$ pairs, counting ties as errors. Indeed, conditional on previous pairs, the true sign times $W$ lies in $[-1,1]$ with mean at least $m/2$. Its negative exponential moment at parameter $u>0$ is at most $\exp(-um/2+u^2/2)$ because the second derivative of the log moment is the variance of a tilted sign, at most 1. Iterate and choose $u=m/2$. At $m=1$, the conservative bound falls below 1% at 37 pairs. A signal-only phase shift by $\pi$ imitates the opposite generator perfectly. The control cannot exclude that failure without independent evidence about the phase difference.

**Timing, energy and access.** The total interacting Hamiltonian is conserved. The sum of the uncoupled energies generally changes during the run, even though it returns exactly at $T$. A sensor accessible at both sites and a final timed reading are supplied here. The result gives no instantaneous communication over a distance. In a finite time-independent model an exactly constant pointer probability on an open interval is constant for all time by analyticity. An initially uninformative sensor cannot acquire a perfect permanent record by this mechanism alone.

For a static Hamiltonian error $D$ and actual read time $t\ge0$ the probability of the wrong sign is at most

```math
 \min\{1,(t\|D\|+|t-T|\|H\|)^2\}.
```

Duhamel's integral bounds the propagator difference by the sum inside the square. The ideal output has zero projection onto the wrong answer. For the fast two-spin sensors $`\|H\|=4`$ (one sign choice can lower it for the balanced design). A timing error at most 0.025 in these units thus guarantees at most 1% failure with otherwise ideal apparatus. This is a sufficient tolerance. It does not cover pointer errors or a mistaken model family.

## 3. A conservation condition that rules out the whole signal

Now ask what happens when a reader is limited to **common operations conserving the free sum**. Return to $F_s=h_0+s h_1$. An apparatus with arbitrary finite Hamiltonian $R$ has a fixed state independent of the signs. Suppose a single unitary $V$ obeys

$$
 [V,F_s+R]=0\quad\text{for both }s.
$$

Here and below identity factors are suppressed. Subtracting the two equations gives $[V,h_1]=0$, hence $[V,h_0+R]=0$. This is stronger than conservation for one specified specimen. Every common operation of this kind preserves the sectors of $h_1$.

**No sign information.** Interleave any number of these operations with free waits. Assume the initial state is identical in the two cases and the readouts act only on the apparatus. On any outcome branch, commute every sign-dependent phase to the end. It acts only on spin 1 and disappears on taking the partial trace. Even adaptive waiting times give identical branch probabilities. The same obstruction holds for a common continuous coupling $K(t)$ commuting at all times with both free sums. Its propagator factors off the sign-dependent phase. A direct, phase-sensitive readout on spin 1 from outside these operations would change the problem.

In section 1 the coupling $K$ is common, while the actual terminal unitaries $V_s$ **differ**. They commute separately with their free sums at the read time. The interaction violates the continuous free-sum condition in between. Therefore the two conclusions are consistent.


## 4. The exact price of a parity effect

For a second, state-sensitive task, require the probability of even Z parity to be reproduced on **every** input spin state. Set $P=Z_0 Z_1$. A binary readout has effective signed observable $B=2E_{\rm even}-I$ after inserting an independent apparatus state $\rho$. Its worst absolute probability error is $`\epsilon=\|P-B\|/2`$ in operator norm. This measures only the outcome statistics. Any accurate instrument must first pass that test.

Take the common $V$ of section 3. Require the apparatus pointer observable to commute with $R$. Let $\Pi_E$ project onto energy $E$ of $R$, with absent levels assigned zero. Budget the amount of coherence at the spin energy gap by

```math
 C_2(\rho)=\sum_E\|\Pi_E\rho\Pi_{E+2}\|_1\le c
```

where the subscript 1 denotes trace norm. The sum runs over distinct levels. A stationary reference has budget zero. With a degenerate pointer, this condition includes any available clock state in the apparatus.

**Theorem.** Over all such finite apparatuses at budget $c\ge0$, the minimum worst-state probability error is
$$
 \boxed{\epsilon_{\min}(c)=\tfrac12\sqrt{b^2+\big[\max(0,a-c/b)\big]^2}.}
$$

| Coherence budget | Minimum error |
|---|---:|
| 0 | 50.0000% |
| 0.2 | 44.0783% |
| 0.4 | 41.0583% |
| $\sqrt2/3$ or greater | 40.8248% |

At zero budget a fair coin is minimax. The floor $1/\sqrt6$ survives unlimited reference size because no common conserving operation can use the component of spin 1 transverse to $h_1$. These percentages are errors of predicted event probabilities maximized over input states. They are distinct from misclassification rates on a selected distribution.

### Lower bound

Choose Pauli coordinates $z=h$, $x=(Z-ah)/b$ and a perpendicular $y$ on each spin, so laboratory $Z=A=az+bx$. Then $P=A\otimes A$. The pulled-back signed pointer is a contraction commuting with $z_1$ and $z_0+R$. In either fixed sector of $z_1$, its off-diagonal block between $z_0=\pm1$ connects only apparatus energies two apart. Each block has norm at most one. Taking the expectation against $\rho$ and using trace duality bounds the absolute off-diagonal entry of each effective spin-0 block by $C_2(\rho)$.

For the lower bound replace $B$ successively by $(B-y_i B y_i)/2$ at both sites. Each averaging step fixes $P$ and cannot increase its distance from $B$. Since $B$ commutes with $z_1$, the resulting matrix has form
$$
 B'=(u z+v x)\otimes z,\qquad |v|\le c.
$$
The coefficient $v$ is half the difference of the real parts of the two previous off-diagonal entries. No physical implementation of these averages is required.

By squaring the difference and using Pauli multiplication,

```math
 \|P-B'\|^2=b^2+(a^2-u)^2+(ab-v)^2+2b|bu-av|.
```

Indeed $P-B'=(aA-u z-v x)\otimes z+b A\otimes x$ and the cross term has opposite eigenvalues of magnitude $2b|bu-av|$. This proves the floor for $c\ge ab$. For $0\le c\le ab$ and $|v|\le c$, the minimum over $u$ lies at $u=av/b$. To see this, $|a^2-av/b|\le 2a^2=b^2$ places zero between the two one-sided derivatives. Substitution gives $b^2+(a-v/b)^2$, minimized at $v=c$.

### Attainment with one reference qubit

Use $d=\min(c,ab)$, a two-level reference of energies $0,2$ and state $(I+2dX)/2$ in its energy basis. This is positive since $ab=\sqrt2/3<1/2$. On spin 0 and this reference define a signed observable $J$ as follows.

- Exchange $|+,0\rangle$ and $|-,2\rangle$ with unit amplitude. They have the same total free energy.
- Give $|+,2\rangle$ the value $2ad/b$ and $|-,0\rangle$ the opposite value.

These values have magnitude at most $2a^2=2/3$. Thus $J$ is a contraction commuting with $z_0+R$. Read $O=J z_1$. Its effective signed operator is $(d/b) A\otimes z$, giving exactly the claimed error. A degenerate pointer initially in $|0\rangle$ realizes this with the conserving unitary
$$
 V=\sqrt{(I+O)/2}\otimes I-i\sqrt{(I-O)/2}\otimes Y
$$
followed by pointer Z readout. The square roots commute, giving unitarity directly. This construction consumes a specified input reference and assumes no ability to reuse it.

## 5. How much violation of the free sum buys an accurate pulse?

Keep the **same** pulse $V$ for the two signs, relax conservation and define

```math
 r(V)=\tfrac12\max_s\|[V,F_s+R]\|,\qquad
 L(r)=\sin(2\arcsin(\min(r,1/\sqrt2))).
```

The norm is in the chosen energy units. It bounds the largest change of the free sum over all joint initial states, divided by two. It does not measure irreversibly dissipated heat. Here the apparatus reference size is unrestricted.

**Sharp infimum.** For $r(V)\le r$, the infimum of the parity probability error over finite apparatuses is $\max(0,b-L(r))/2$. This is an infimum over growing devices. The proof supplies no exact finite implementation of ideal parity where it vanishes.

**Bound.** Subtraction gives $`\|[V,z_1]\|\le 2r`$. The norm of either sector-flipping block of $V$ is at most $r$. For two unit inputs in opposite sectors let the norms of their respective leaked components be $p,q\le\min(r,1)$. Any signed pointer contraction commuting with $z_1$ has matrix element between the two outputs bounded by

```math
 \sqrt{1-p^2}\,q+p\sqrt{1-q^2}\le L(r).
```

For $r\le1/\sqrt2$ use the sine of the sum of the two arcsines, otherwise use the bound 1. The estimate survives insertion of a mixed apparatus by purification. Thus the off-diagonal block of $B$ in the $z_1$ basis has norm at most $L(r)$ while that of $P$ has norm $b$.

**Approach to the infimum.** Let $t=\min(b,L(r))$, $\theta=\arcsin(t)/2$. With probability $(1+a/\cos(2\theta))/2$ choose $\sigma=+1$, otherwise $\sigma=-1$. A degenerate coin can hold this choice. Rotate spin 1 by $e^{i\sigma\theta y_1}$ then read $\sigma z_1$. The mean signed observable is $a z_1+t x_1$. This is the only step incurring a defect, $r(V)=\sin\theta\le r$.

For spin 0 use a uniform pure superposition on $N$ reference levels of energies $2k$, $`0\le k<N`$. In each equal-energy pair $|+,k\rangle,|-,k+1\rangle$ use the matrix $A$, giving zero to unpaired states. Its reduction is $(1-1/N)A$. The product of the two signed questions after the rotation has a conserving pointer dilation of the form above, controlled by the coin. This construction has error at most $\max(0,b-L(r))/2+1/(2N)$.

**A separate, attainable sign test.** Starting spin 1 in laboratory $Z=+1$, wait freely for time $\tau$, then use one common pulse of defect at most $r$ and read only the apparatus. Assume a product initial preparation with the rest independent of the sign. The greatest total variation distance between the two record distributions is

```math
 \boxed{b\,|\sin(2\tau)| L(r).}
```

The post-wait density matrices differ by $b\sin(2\tau)y_1$. Applying the preceding matrix-element bound to the signed pointer for any event gives the upper bound. Rotating by $e^{-i\theta x_1}$ with $\theta=\arcsin(\min(r,1/\sqrt2))$ and copying $z_1$ into a degenerate pointer attains it. For fair priors the best guess succeeds with probability one half of one plus this distance. Its cap is below one even with arbitrary pulse strength because of the chosen initial state and the restriction to a single free wait followed by a common pulse. The static detector in section 1 has different dynamics throughout the wait.

## 6. Scope and reproduction

The conservation-law background includes [Ozawa's quantitative measurement limits](https://arxiv.org/abs/quant-ph/0112154) and [Mohammady, Miyadera and Loveridge on measurement disturbance and conservation](https://quantum-journal.org/papers/q-2023-06-05-1033/). The role of a reference system in obtaining observables subject to a symmetry is treated by [Loveridge, Miyadera and Busch](https://arxiv.org/abs/1703.10434). The simultaneous-sign restriction, the budget used here and the two explicit sensors were analyzed for this model. No claim of priority follows from this comparison.

Run `python -B reference.py` with NumPy and assertions enabled. The [transcript](reference.txt) covers explicit conserving dilations, random block tests, finite-ladder approximations, sign-pulse saturation, full static propagators for one to four spins and perturbed two-spin controls. The continuous bounds are written proofs. The numerics are consistency checks. No hardware, noise calibration or derivation of the assumed Hamiltonian from boundedness enters the results.

