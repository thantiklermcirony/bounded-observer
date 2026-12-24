[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Transit/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When the carrier reacts but cannot tell the signs apart

**Daniel John Murray · Bounded Observer R125 · 25 December 2026 · Ongoing research**

[Research map](../README.md) · [Speed, packet and holding proof](Speed.md) · [Moving material and force bound](Bonds.md) · [Closing the chain](Loop.md) · [Computation](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R125/Transit/Transit-log.txt)

A single excitation passes a pair of spins and visits a row of readers. It writes a sign into whatever polarization each has available. The row can move, and a successful passage forces a nonzero integrated load on the bonds. Yet the mechanical response to the two signs is identical. A second effect is easy to miss. Even if every reader is initially maximally mixed, an observer able to interfere the traveling wave at the right time can recover much of the sign.

These statements refer to different accessible systems. The result is an exactly specified Hamiltonian example, with a finite chain, finite preparation and no imposed pulse sequence.

## The results at a glance

* **64 distinct readers.** At any chosen instant in a window of length 23,552 the probability that the carrier has failed to reach the last reporter in its current forward history is below $3.3\times10^{-7}$. This bounds incomplete delivery, **not** the spin or reporter error. Each local contrast includes the reporter's own polarization and a shared source of uncertainty.
* **Travel.** With coupling $J$ and kinetic energy $E$ in the fixed chain the mean speed cannot exceed $\sqrt{E(4J-E)}$. Smooth finite packets approach the bound. To reach the fastest front to within order $(Jt)^{1/3}$, the initial packet requires at least order $(Jt)^{1/3}$ sites for a fixed nonzero delivery probability on a sufficiently long chain. The construction attains this order.
* **Return.** No trap, absorbing boundary or external stop is used. At a later specified time the reporters have almost certainly been restored in the unmeasured evolution. A separate finite-window inequality limits retention even without solving the trajectory.
* **Material response.** A dynamic support preserves the sign independence of mechanical observables for any allowed coupling strength. The [force theorem](Bonds.md) bounds the direct bond impulse from below, conditional on successful passage. Its numerical example includes feedback into propagation.
* **One extra link.** In a separate [closed-loop test](Loop.md) with a localized head, the first energy moment that distinguishes the signs has order equal to the number of sites. Even maximally mixed reporters suffice. The same note connects the open chain to the gravitating cell and the reader calibration test.

## 1. The local Hamiltonian

Set $\hbar=1$ and initially measure distance in lattice sites. A particle with two internal states, called its digit, moves on sites $1,\ldots,M$. There is exactly one particle. It can be realized with a vacancy and two occupied states at each site. Spin and pointer operations accompany the hop onto a site, with their inverses on the reverse hop.

The source is a pair in the code $|0_L\rangle=|01\rangle$, $|1_L\rangle=|10\rangle$. One excitation is shared with common bare energy $\omega$. The sign $j=\pm1$ is encoded as
$$
 |\psi_j\rangle=(|01\rangle-ij|10\rangle)/\sqrt2 .
$$
These states are orthogonal. Either spin alone is maximally mixed. Define $Y_L=(Y_A X_B-X_A Y_B)/2$ and $R=(Y_L^2+Y_L)/2$. Inside the code $R$ projects onto the minus sign. It commutes with $Z_A+Z_B$. A calibrated exchange phase is required. A different exchange phase changes the question the reader asks. The sign is the input here. For the writing law with relative phase $-jD$ the correct control probability becomes $(1+\sin D)/2$.

On entering site $g$ from $g-1$ the unitary is $U_g=(I-R)\otimes I+R\otimes X$, acting on the adjacent pair and digit. On entering each reporter site $d_i>g$, $U_{d_i}$ flips its local pointer if the digit equals one. Both pointer labels and digit labels are degenerate. Every other $U$ is identity. Put $T_n=|n+1\rangle\langle n|\otimes U_{n+1}$ and $P_n=|n\rangle\langle n|\otimes I$. Define
$$
 B_n=P_n+P_{n+1}-T_n-T_n^\dagger,\quad
 H=(\mu+\omega)I+J\left(P_1+P_M+\sum_{n=1}^{M-1}B_n\right),\qquad J>0 .
$$
The optional particle rest cost is $\mu\ge0$ relative to the empty chain. Each $B_n$ is positive with norm two by taking the squared difference of neighboring amplitudes after the local gate. The end terms give Dirichlet walls at sites zero and $M+1$. The pair energy, head count and total energy are conserved. In the local vacancy representation extend the hopping operators by zero when the destination is already occupied and replace $P_n$ by local occupation. No many-particle dynamics is required.

Let $V_1=I$, $V_{n+1}=U_{n+1}V_n$. Conjugating by the inverse of the block diagonal unitary $V$ cancels every gate, since $V_{n+1}^\dagger U_{n+1}V_n=I$. This gives the bare operator $H_0=J(2I-S-S^\dagger)$ on position, where $S|n\rangle=|n+1\rangle$ away from the right endpoint and $S|M\rangle=0$. The fixed rest terms are omitted. Every individual bond transforms by the same rule. Initial support lies to the left of $g$, where $V_n=I$. Thus at any time, conditional on position $n$, the electronics have undergone $V_n$ exactly. Backtracking erases gates. No classical trajectory or arrival measurement is assumed.

On the infinite uniform chain this is an exactly reflectionless scattering problem. An incident mode $e^{ikn}$, $`0<k<\pi`$, with internal vector $v$ has the solution $e^{ikn} V_n v$ everywhere at kinetic energy $2J(1-\cos k)$. The outgoing vector is the ordered product of the gates applied to $v$, with unit flux and no added delay. Finite packets, walls and a tolerable read interval are addressed [separately](Speed.md). The stationary scattering calculation alone does not supply that interval.

## 2. What the local readers actually see

Take the digit initially in $(I+hZ)/2$, $0\le h\le1$, independent of the pointer bank $\rho$. Its pointer marginals are $(I+r_i Z)/2$ with $0\le r_i\le1$. Let $p_n$ be the position probabilities, independent of the sign. For each $n$, $F_n$ flips just the pointers with $d_i\le n$. Ignoring the particle and source, the exact pointer law for ideal input $j$ is
$$
 A=\sum_n p_n F_n\rho F_n^\dagger,\qquad
 \sigma_j=\frac{1+jh}{2}\rho+\frac{1-jh}{2}A .
$$
The formula includes $`n<g`$ since then $F_n=I$. It holds with correlated pointers. For a nonideal phase $D$ replace $h$ by $h\sin D$ when the phase and apparatus are independent. If not, condition before averaging.

With $`D_{\rm tr}(\rho,\sigma)=\|\rho-\sigma\|_1/2`$ and $q_i=\sum_{n\ge d_i}p_n$,

```math
 \boxed{D_{\rm tr}(\sigma_{+,i},\sigma_{-,i})=h\,r_i q_i,\qquad
 D_{\rm tr}(\sigma_+,\sigma_-)=h D_{\rm tr}(\rho,A)\le h.}
```

Indeed $\langle Z_i\rangle_j=r_i(1-q_i+q_i jh)$. With equal priors the best local success is $(1+hr_i q_i)/2$ by reading $Z_i$. On the full bank the incomplete-prefix correction to the fully written state has trace distance at most $1-q_K$ for either sign, by convexity. A single imperfect digit biases the entire row together. More reporters cannot overcome that common error. In particular $h=0$ kills the durable pointer signal. These statements require independence of digit and bank. A hidden correlation with the digit can serve as an extra reference.

For diagonal product inputs, the reporters are independent **conditional** on the digit and position. For correlated inputs their marginals alone do not determine the collective contrast. For example a uniform distribution on the four even-parity strings of three bits has zero individual polarizations. Flipping all three makes an orthogonal distribution. Those correlations have a preparation cost.

## 3. A transient observation with no polarized pointers

Set $h=1$ and $\rho=I/2^K$. All pointer-only measurements are blind at all times. Suppose the wave is entirely past the pair. Divide its positions into sectors between successive flips, grouping positions with the same prefix. Let $a_b$ be its unnormalized position vector on sector $b$, with $`p_b=\|a_b\|^2`$, and $a=\sum_b a_b$.

The plus position state is $|a\rangle\langle a|$. For minus, tracing the bank gives $\sum_b|a_b\rangle\langle a_b|$ since distinct prefixes differ by a nonempty product of traceless flips. Testing the projection onto the plus wave therefore gives

```math
 D_{\rm tr}(\text{position}_+,\text{position}_-)
 \ \ge\ 1-\sum_b p_b^2\ \ge\ 1-\max_b p_b .
```

This test needs coherent access across the wave. A position measurement alone is blind. The projection is not a conserved energy measurement and its physical implementation is not supplied.

At $t=2560$ in the [packet example](Speed.md) the comparison wave lies between sites 5120 and 7168, entirely inside the reporter array. Every sector has at most 64 sites of nonzero amplitude. Its mass is at most $64(128/35)/2048=4/35$. The two true position states differ from their comparison states by at most $0.00006$ each in trace distance, by the vector norm estimate and partial trace. Thus the actual position contrast exceeds **0.885**. For the comparison wave the explicit projection scores contrast 0.9182. When only one prefix remains occupied this resource disappears. The logic is compatible with sign-independent motion because the physical current contains the gates and a bare interference measurement does not.

## 4. Energy and preparation

The incoming pure positional wave has kinetic mean $E$ and the particle costs $\mu+E$ above the empty prepared device. There is no further work during autonomous evolution. An absolute rest cost requires specifying $\mu$ and the preparation sector. Even with $\mu=0$ and bounded kinetic energy, placing one particle in a known packet and digit is a resource.

For the fixed chain let $\beta>0$ and $S$ denote von Neumann entropy in nats. Condition on one particle and the two-dimensional source code. The joint Gibbs partition function factorizes in the transformed frame since the gates are unitarily removed. For a product preparation of the pure incident wave, the digit $\gamma$, the bank $\rho$ and the source $\xi$, the free-energy excess over that **sector's** Gibbs state is

```math
 E+\beta^{-1}\left[
   \ln\!\sum_{\ell=1}^M e^{-\beta e_\ell}
   +\ln2-S(\gamma)+K\ln2-S(\rho)+\ln2-S(\xi)\right],
 \qquad e_\ell=2J\big(1-\cos(\pi\ell/(M+1))\big).
```

This follows directly from mean energy minus entropy divided by $\beta$ and the free energy of the Gibbs state. The rest terms cancel within the sector. A known pure source and its unknown unbiased mixture have different preparation accounts. Correlations between preparation factors require the full joint entropy. For a product bank the cost separates into $\ln2-H_2((1+r_i)/2)$ per bit in the bracket, with $H_2$ the binary entropy in nats. For a general bank an additional $\sum_i S(\rho_i)-S(\rho)$ appears.

At fixed $J,\beta$ the position contribution lies between $E-4J+\beta^{-1}\ln M$ and $E+\beta^{-1}\ln M$. It is 11.2212 for the example at $\beta=1$. Supplying the one-particle sector from unconstrained thermal equilibrium would add $-\beta^{-1}\ln\Pr_{\rm Gibbs}(\text{sector})$ to the free-energy difference when the sector is a conserved block. These are state-function differences and lower bounds in a reversible isothermal work comparison. No exact cost of coherent single-shot preparation, refrigeration, measurement, external references, manufacture or reuse follows. The support in [the moving model](Bonds.md) also requires its own preparation.

## 5. Verification and scope

Run **python -B check.py** with NumPy and **lean -j4 -DwarningAsError=true Transit.lean** with mathlib. The rational enclosures certify the chosen constants. A sine transform checks the large finite packet. Direct diagonalization checks the small model including mixed and correlated preparations, two currents and a quantum bond. Quantities printed to eight decimal places can round tiny nonzero values to zero. [32 Lean statements](../../../../papers/records-2026-12-25/Inside-R125/Transit/Transit-log.txt) cover selected scalar, finite-sum and composition arguments. The Hamiltonian, contour, transport and mechanical proofs are written arguments.

For context see [de Falco and Tamascelli on a traveling clock](https://arxiv.org/abs/quant-ph/0610130), [Childs on scattering computation](https://arxiv.org/abs/0806.1972) and [Banchi on ballistic wave-packet transport](https://arxiv.org/abs/1309.0069). These are established settings. No priority claim, experimental verification or unique fundamental dynamics is asserted.
