# What a fastest perfect clock must look like

Daniel John Murray · Bounded Observer programme · R89

[Overview](../README.md) · [Speed](../Speed/Speed.lean) · [Equality](../Equality/Equality.lean) · [Joint theorem](../Rigidity/Rigidity.lean) · [Numerical checks](results.txt) · [Early arrivals](../Early/README.md) · [Changing the reading](../Lens/README.md)

One can watch an indicator move through a machine without knowing what the machine is doing. Here we can derive the exact distribution of that indicator at **every** time using a condition on its arrival. We also exhibit two machines with the same entire distribution that do different work.

## 1 · Assumptions and result

Let $H$ be a time-independent finite-dimensional Hermitian Hamiltonian. Start in a unit vector $\psi$, and let $Q$ project onto an arrival subspace. Take an integer $h\ge1$ with

```math
QH^k\psi=0\quad(0\le k<h).
```

This holds for a device with orthogonal layers $0,\ldots,h$, a starting state in layer zero, a target in layer $h$ and matrix elements only within or between neighboring layers. The moment hypothesis alone also allows cancellations. Let $W$ be the largest occupied energy minus the smallest, where occupation is defined by $\psi$. Perfect arrival at time $T>0$ requires

$$
\boxed{ WT\ \ge\ h\pi\hbar. }
$$

At equality, the **occupied** energy levels are $E_0+j\pi\hbar/T$, $0\le j\le h$, with probabilities $2^{-h}\binom hj$. In the layered case the probability of observing layer $j$ at any time $t$ is forced to be

$$
P_j(t)=\binom hj p^j(1-p)^{h-j},\qquad p=\sin^2(\pi t/2T).
$$

This includes degeneracies and complex couplings. A subspace never occupied by this input is unconstrained. The theorem does not require that a measured distance in space be an integer or that evolution is a sequence of projective measurements. Sampling an intermediate time means using a separate run.

## 2 · The proof from arrival to spectrum

Write $`w_i=\|P_i\psi\|^2>0`$ for occupied spectral projectors, and $x_i=(E_i-E_0)T/(\pi\hbar)$. The shifted Hamiltonian has the same vanishing moments through degree $h-1$. Perfect arrival puts the final vector in the range of $Q$, perpendicular to all these moments. For every real polynomial $f$ of degree below $h$,

$$
\sum_i w_i f(x_i)e^{i\pi x_i}=0 .
$$

If all $x_i\in[0,h]$, choose $f(x)=\prod_{k=1}^{h-1}(k-x)$, including the empty product at $h=1$. Then $f(x)\sin(\pi x)$ is nonnegative and strictly positive off the integers in that interval. Consecutive factors and the sine flip signs at the same interior points. The imaginary part forces every occupied $x_i$ onto the integer grid. The real part is positive at zero and vanishes on the interior grid. An occupied point at $h$ is necessary. This proves the bound.

Pool weights at each integer, writing zero for an absent level. They annihilate every degree-below-$`h`$ polynomial after multiplication by $(-1)^j$. The row $\binom hj$ also does, by the $`h`$th finite difference. Subtract a multiple matching the weight at zero. For each remaining $k$ test against the degree-$`h-1`$ polynomial with roots at all points except zero and $k$. Only the difference at $k$ can survive. Normalization fixes the multiplier at $2^{-h}$.

Lean checks the certificate and width from the finite moment equations, the finite difference and uniqueness argument, and [their composition for pooled weights](../Rigidity/Rigidity.lean). The spectral reduction and layer argument are written proofs.

## 3 · Why an energy measurement fixes a position measurement here

Center the energies. The symmetric subspace of $h$ two-level systems with generator $(\pi\hbar/2T)\sum_\ell X_\ell$ has the same occupied spectral measure on the all-zero input. Each factor has equal weight on the two $X$ eigenstates. Grouping by the number of plus signs gives the required binomial probabilities. Matching normalized spectral components defines a unitary between the two cyclic subspaces, the spans of all powers of their generators applied to the respective inputs.

The normalized symmetric vector with $j$ excitations corresponds under this identification to some vector $v_j$ of the original device. In this basis only adjacent entries occur, of size

$$
g_j=\frac{\pi\hbar}{2T}\sqrt{j(h+1-j)},\quad 1\le j\le h.
$$

Counting the flips in the uniform sum of strings of weight $j-1$ gives this coefficient. All are nonzero. Forward powers through $k$ therefore span $v_0,\ldots,v_k$. At $T$ the product evolution has flipped all spins, so the final vector is $v_h$ up to phase. Backward powers through $h-k$ from that vector span $v_k,\ldots,v_h$.

By locality the first span lies in physical layers $0,\ldots,k$ and the second in layers $k,\ldots,h$. Their intersection places $v_k$ in **physical layer $k$**. This is the step needed to give the abstract energy law a physical readout. In the symmetric model the time-dependent amplitudes are

$$
\sqrt{\binom hj}\cos^{h-j}(\pi t/2T)(-i\sin(\pi t/2T))^j .
$$

The initial state returns at $2T$ up to phase. If a permanent record is required, another register or a specified stopping procedure must be added.

## 4 · What can be running behind the face?

For a circuit $U_1,\ldots,U_h$ choose the static Hamiltonian

$$
H=\sum_{j=1}^h g_j\bigl(|j\rangle\langle j-1|\otimes U_j+
|j-1\rangle\langle j|\otimes U_j^\dagger\bigr).
$$

With $V_0=I$ and $V_j=U_jV_{j-1}$, conjugating the plain path by the block diagonal matrix with blocks $V_j$ gives exactly $H$. Therefore at position $j$ the conditional work state is $V_j\psi_{\rm work}$, for arbitrary coherent inputs. The clock probabilities are unchanged if every $U_j$ is replaced by the identity. In a comparison using position alone, the two models are indistinguishable even with unlimited independent runs. Opening the work register changes the question.

For an input subspace of dimension $D$ transferred perfectly at a common global bound $WT=h\pi\hbar$, every input must saturate the same range. At an interior time all layer probabilities are positive and independent of the input. Projection of the evolution onto layer $j$ divided by $\sqrt{P_j(t)}$ is thus an isometry, by polarization. Each layer needs at least $D$ dimensions. The path realizes total dimension $(h+1)D$. This conclusion depends on saturation. It does not bound arbitrary serial computations by this amount.

Use the [guarded update](../Tape/README.md) on the $F_{h+3}$ legal data strings and $2^h$ program values. The whole logical device has dimension $(h+1)2^hF_{h+3}$. If only padded starts are required, the initial subspace has dimension $2^{h+1}$, so the larger count is a design choice. [The replay](check.py) exponentiates the full 1,040-dimensional programmed generator at $h=4$ and compares complex states to the product formula. The largest coupling grows on the scale $h\hbar/T$. A fixed maximum coupling removes the option of completing arbitrarily many layers in a fixed time.

## 5 · What this does and does not select

This Hamiltonian is supplied. Its work terms are controlled many-body operations. The [spin and room calculation](../Box/README.md) realizes an ordered gate list to bounded error using a different Hamiltonian. It has no demonstrated speed saturation. No inference here forces nature to minimize $WT$, to choose this locality graph or to forbid shortcuts. The dimension bound concerns reversible throughput, not the number of things a person can think about.

Perfect transfer in an engineered spin network is established prior work. [Christandl et al.](https://arxiv.org/abs/quant-ph/0309131) The clock conjugation belongs to circuit Hamiltonian methods. [Efficiency of Feynman's quantum computer](https://arxiv.org/abs/2309.09331) Related speed questions fix the largest link or restrict the polynomial Hamiltonian and the transferred pair. [Kay](https://arxiv.org/abs/1609.01854) [Spectral width and polynomial degree](https://arxiv.org/abs/2609.23633) The derivation above states its own hypotheses and makes no priority claim.

Even within this class the optimum changes with the objective. The [early transfer study](../Early/README.md) gives a minimax formula for all depths and solves it explicitly through three steps.
