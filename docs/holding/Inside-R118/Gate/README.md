[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R118/Gate/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A moving reader with no scheduled gate

[Overview](../README.md) · [Time bound](Speed.md) · [Joint test](../Rates/Joint.md) · [Hamiltonian calculation](../../../../papers/records-2026-12-25/Inside-R118/Gate/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R118/Gate/check.txt)

The signal moves through a stationary reader. Crossing one bond does the work. Crossing back undoes it. For the specified couplings, **spatially short contact and autonomous operation need not worsen the best clock-limited accuracy**. Reading too soon or too late can spoil it.

## 1. From a conserving operation to an interaction

Pack the signals into one carrier. The clock and a degenerate pointer sit at one bond. Write $Q$ for the sum of their internal energies, including that of the signals. Let $B$ be a finite unitary on these internal degrees of freedom with $[B,Q]=0$. The sector isometries in the [read-and-return calculation](../Rates/Joint.md) can be completed to such a unitary with enough internal states. In particular we can use the [nine-energy reader](../Rates/Decision.md).

Let $K$ be a scalar nearest-neighbor path Hamiltonian, and $P_L,P_R$ the position projections on opposite sides of the chosen bond. Set
$$
 V=P_L\otimes I+P_R\otimes B,\qquad
 H=V(K\otimes I+I\otimes Q)V^\dagger.
$$
Only one bond changes. The forward hop carries $B$ and the reverse hop carries $B^\dagger$. The position-dependent unitary is a way to specify and solve the Hamiltonian. No device has to apply that unitary across the path. The spectrum is unchanged. A nonnegative free Hamiltonian gives a nonnegative interacting one. The total $H$ and the internal energy $Q$ are both conserved. In general the separate free kinetic term does not commute with $H$. The motion cannot supply uncounted coherence for $Q$ under this restriction.

For a packet $\phi$ initially on the left and internal input $\eta$, write $\phi_t=e^{-itK}\phi$. The exact state is
$$
 (P_L\phi_t)\otimes e^{-itQ}\eta+
 (P_R\phi_t)\otimes B e^{-itQ}\eta.
$$
Ignoring position implements the desired gate with weight $`p=\|P_R\phi_t\|^2`$ and leaves the input alone with weight $1-p$ in the free frame. For an initially plus pointer and equal priors the unconditioned error is
$$
             E(t)=p E_B+(1-p)/2 .
$$
This holds separately for the decision and for either joint return test. Motion can remain entangled with the readout between crossings. The [writing-time theorem](Speed.md) gives an exact bound even for devices outside this path construction.

## 2. Finite time and a finite path

Use sites $0,\ldots,L$ for odd $L$ with a central cut, scale $J>0$ and initial position zero. Choose
$$
 K_{xx}=\frac{JL}{L+1},\qquad
 K_{x+1,x}=K_{x,x+1}=-\frac{J\sqrt{(x+1)(L-x)}}{L+1}.
$$
This is a normalized perfect-transfer chain. The spin representation and the use of propagation to perform operations have a substantial history. See [Christandl et al.](https://arxiv.org/abs/quant-ph/0309131), [their extended construction](https://arxiv.org/abs/quant-ph/0411020) and the [unitary clock background](https://arxiv.org/pdf/1406.5631#page=3). Earlier in this programme R108 used an engineered journey to collect field measurements. Here we ask about an energy-limited internal reader.

In the symmetric subspace of $L$ auxiliary spins, position $x$ corresponds to $x$ excitations. Counting single-spin flips gives precisely this matrix for $J\sum_{i=1}^L(I-X_i)/(L+1)$. Its energy range is $[0,2JL/(L+1)]$. Every hopping norm is at most $J/2$ and the perturbation norm at most $J$. Independent spin rotations give
$$
 p(t)=\Pr\left[\mathrm{Bin}\big(L,\sin^2(Jt/(L+1))\big)\ge (L+1)/2\right].
$$
At $`t_*=\pi(L+1)/(2J)`$ the packet is at $L$ exactly and the internal gate has acted once. At $`2t_*`$ it is back at zero and the record has been unwritten unless another device has intervened. These describe separate trials with no prior read. For $`|t/t_*-1|\le1/3`$, the binomial parameter $u$ is at least $3/4$. Every scalar term $u^x(1-u)^{L-x}$ with $`x<L/2`$ is at most $[u(1-u)]^{L/2}$. Summing the binomial coefficients gives $1-p\le(\sqrt3/2)^L$. More sites buy a wider usable time window at a linear cost in travel time.

[Direct diagonalization](../../../../papers/records-2026-12-25/Inside-R118/Gate/check.py) builds all hopping blocks in eleven internal energy sectors, using the symmetric two-signal subspace. The total dimension is 432. For seven links and $J=1/4$, sign error at $`t_*`$ is 0.540252% and full target error is 0.584106%. The clock populations optimize the decision to the certified precision. A different choice improves the [full target error](../Rates/Joint.md) to 0.581440%. Halfway through the journey the sign error is 25.270126%. On completing the round trip it is 50%.

## 3. No scheduled pickup in the scattering limit

On the infinite line choose dispersion $J(1-\cos k)$. A smooth incoming packet with compact momentum support in $(0,\pi)$ has strictly positive minimum group speed there. The norm on the right tends to zero in the distant past and the norm on the left tends to zero in the distant future. Repeated integration by parts in the Fourier integral bounds the amplitude on the wrong side by $C_m(1+|x|+|t|)^{-m}$ for large $|t|$. Squaring and summing proves the claim.

The evolution $V e^{-it(K+Q)}(\phi\otimes\eta)$ is therefore asymptotic in the past to the incident free wave and in the future to the same free wave with internal state $B\eta$. The stationary reader can keep the answer without a scheduled pickup in this asymptotic model. The proof is the one-carrier counterpart of the [two-carrier collision](../Collision/README.md). It makes no assertion of exact finite-time settling on the infinite line.

## 4. Remaining resources

The path uses finite-range motion and a time-independent interaction. The internal gate can still involve complicated simultaneous couplings among many levels. If clock and pointer travel with the carrier, a sequence of energy-sector two-level rotations and phases can instead be placed on successive bonds. Reduce each unitary block to diagonal form by eliminating subdiagonal entries with two-row rotations. Use the cumulative product of the resulting gates in place of the two values of $V$. Each forward hop then applies one factor. This version changes where the answer is stored.

Both models require an initial wave, a calibrated clock state and resources to read and protect the answer. Making $J$ small reduces the motional bandwidth and slows the motion. It does not make preparation or long-term memory free. These are conditional Hamiltonian constructions. They do not derive the couplings from boundedness.
