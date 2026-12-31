# When a device changes the mixed state

**Daniel John Murray · R485 · Follow-up to R484 · 31 December 2026 · Written derivation for review**

[The failure being repaired](../Draft-R484/Noise.md) · [Original two-carrier reader](../Draft-R484/Main.md) · [Finite tests](recurrent.py) · [Transcript](recurrent.txt)

A three-level process preserves an arbitrary qubit on two levels and drains a third level into the first. The full error algebra with adjoints misses the qubit. Which part of the device should we examine instead? Here is an operational answer for arbitrary fixed, memoryless completely positive trace-preserving buttons. The environment is allowed to take information away on each call. It carries no state from call to call. There is no unitality assumption.

**Reconstruction theorem.** With exact means, three simultaneous mixed carriers and the R484 swap controls suffice to determine all recurrent sector dimensions, the number of transient dimensions and the maximum size of a certainly recoverable quantum memory for arbitrary hidden histories. The third carrier is an upper bound. We do not claim it is necessary. The transmitter and decoder in the capacity statement are unrestricted. The reader that diagnoses them has the limited controls.

## What persists

Use a fixed mixture $M$ assigning positive weight to identity and every button. Its powers converge to a trace-preserving completely positive projection $E$ onto the fixed matrices. Indeed a channel is power bounded by trace-norm contraction on Hermitian inputs and decomposition into real and imaginary Hermitian parts. Thus eigenvalues have modulus at most one and peripheral eigenvalues have no nontrivial Jordan blocks. Mixing identity with positive weight less than one sends the closed unit disk inside itself except for the point one. Consequently the characteristic polynomial with all factors $(x-1)$ removed and normalized at one gives $E$ by Cayley–Hamilton. The two-sign trace calibration in R484 applies even though $E$ can be oblique. It uses trace of a superoperator, never stationarity of the initial state.

Let $\sigma=E(I/D)$ and $R$ denote its support projection, with $`d=\mathrm{rank}\,R`$. Every positive input is bounded above by a scalar times $I$. Positivity therefore places the whole range of $E$ inside matrices supported on $R$. Since $\sigma$ is stationary and strictly positive on $R$, each Kraus matrix of each button maps this subspace into itself. Indeed the sum of squared amplitudes escaping from a positive eigenvector of $\sigma$ has to vanish. Restrict all buttons to $R$, where they remain trace preserving. No outside subspace can carry an additional stationary state.

Here is the finite-dimensional fixed-point argument, following the theory of [Blume-Kohout, Ng, Poulin and Viola](https://arxiv.org/abs/1006.1358). Write the restricted channel as $N$ with Kraus operators $L_a$. If $N^\dagger(X)=X$, then
$$
 \sum_a (XL_a-L_aX)^\dagger(XL_a-L_aX)=N^\dagger(X^\dagger X)-X^\dagger X .
$$
The right side pairs to zero against the faithful stationary state, so every commutator is zero. Apply this to $X^\dagger$ as well. Conversely any matrix commuting with all Kraus operators and their adjoints is fixed by $N^\dagger$. Thus the fixed observables are the commutant of the restricted star algebra. Decompose the algebra and commutant on $R$ as in R484,
$$
 \mathcal A_R=\bigoplus_i M_{n_i}\otimes I_{m_i},\qquad
 \mathcal B_R=\bigoplus_i I_{n_i}\otimes M_{m_i},\qquad
 d=\sum_i n_i m_i .
$$
Each moving factor has a faithful stationary density $\tau_i$ for its restricted averaged evolution, obtained by tracing the corresponding block of $\sigma$ over the multiplicity factor and normalizing. Hence $\bigoplus_i\tau_i\otimes M_{m_i}$ consists of fixed matrices. This already accounts for $\sum_i m_i^2$ dimensions, the dimension of the adjoint fixed space, so exhausts the fixed space. The conserved adjoint observables determine the limit uniquely on supported inputs,

```math
 E(X)=\bigoplus_i \tau_i\otimes\mathrm{Tr}_{A_i}X_{ii}
       \quad(X=RXR),\qquad
 \sigma=\bigoplus_i \tau_i\otimes s_i,\quad s_i>0.
```

The $s_i$ need not be scalar because transient inputs can feed particular states into the surviving factors.

## What this proves about certain recovery

Every individual button on $R$ preserves the multiplicities. Encoding inside one such factor achieves dimension $\max_i m_i$. Conversely an encoder and decoder correct on **every** word are correct on all powers of $M$ by linearity, and thus on $E$ by continuity. Test them on half of a maximally entangled state of dimension $k$. After $E$ the joint state is a direct sum of states on the reference and multiplicities with a tensor factor $\tau_i$ in each block. This follows by applying the range description to each reference entry and using positivity. It is a mixture of vectors of Schmidt rank at most $\max_i m_i$. Local decoding cannot increase that bound on the ranks of vectors in a mixture, as is seen by applying each decoding Kraus matrix separately. Returning a pure maximally entangled state forces $k\le\max_i m_i$. This proof uses certain success. A heralded scheme with success probabilities tending to zero can fail to survive passage to the limit.

## How to remove the bias with a third carrier

All auxiliary preparations and maps here are signed linear combinations of branch data. They suffice to diagnose a memory. They are not assumed to be physical deterministic preparations.

1. **Prepare a copy of the stationary state in the signed calculation.** Start a fresh carrier mixed and implement the polynomial for $E$. With a target $X$ and this auxiliary $\sigma$, the signed swap followed by discarding the auxiliary implements
$$
                J_\sigma(X)=(\sigma X+X\sigma)/2 .
$$
This is the partial trace of the two terms in the signed update. The identity holds on entries of any spectator as well.
2. **Recover the support.** Starting on $I/D$, $j$ successive applications with fresh copies give $\sigma^j/D$. The traces through $D$ give all eigenvalues $\lambda$ of $\sigma$ with multiplicities by Newton identities. Positive eigenvalues count $d$. Interpolate a polynomial equal to one on them and zero at zero. Applied as a polynomial in $J_\sigma$ to $I/D$ and rescaled by $D/d$, this prepares $R/d$. It needs a target and one temporary carrier.
3. **Cancel the stationary weighting.** The eigenvalues of $J_\sigma$ on matrix units in an eigenbasis are $(\lambda+\mu)/2$. Interpolation supplies its pseudoinverse $J_\sigma^+$, with zero value at zero. Define $T=J_\sigma^+ E$. Since $J_\sigma(I_{A_i}\otimes Y)=\tau_i\otimes J_{s_i}(Y)$ in each recurrent block and $J_{s_i}$ is positive definite, the range of $T$ is exactly $\mathcal B_R$. For supported inputs,

```math
 T(X)=\bigoplus_i I_{A_i}\otimes J_{s_i}^{-1}(\mathrm{Tr}_{A_i}X_{ii}).
```

On $\mathcal B_R$ itself the action on block $i$ is $n_i J_{s_i}^{-1}$, positive definite in the Hilbert–Schmidt inner product. It follows that the full matrix space splits as the direct sum of $\ker T$ and $`\mathrm{ran}\,T`$, since $T$ is invertible on its range. The sum need not be orthogonal there.
4. **Calibrate once more.** Measure the superoperator power traces of $T$ through $D^2$ by a signed swap before and after on the target with an idle second carrier, multiplying by $D^2$. The third carrier supplies $J_\sigma$ as often as needed. The swap trace identity is linear, so it holds for the signed maps. Recover the characteristic polynomial. Remove all factors $x$ to get $q$. Then
$$
                  H=I_{\rm super}-q(T)/q(0)
$$
is identity on $\mathcal B_R$ and zero on $\ker T$. For supported inputs the kernel consists exactly of matrices with all diagonal-block partial traces zero. These are precisely the supported matrices orthogonal to $\mathcal B_R$. Hence

```math
             H(X)=\bigoplus_i (I_{A_i}/n_i)\otimes\mathrm{Tr}_{A_i}X_{ii}
                      \quad(X=RXR).
```

5. **Use the previous observer.** Run the two-carrier reader with dimension $d$, initial and refreshed states $R/d$, and $H$ for its sweep. A third slot suffices for each temporary use of $J_\sigma$ or preparation of $R/d$ while retaining the other carrier. There is no fourth slot needed to prepare $\sigma$ since the polynomial for $E$ uses only forward steps on that very auxiliary. Swap and the effective operations preserve the supported subspace on which the formula holds. Each assertion concerns the signed average, so intermediate physical branches can leave that subspace. The fresh choices implement composition by linearity. The resulting histogram gives every $(n_i,m_i)$ on the recurrent support, and $D-d$ counts the remaining dimensions. For $d=1$ the only pair is $(1,1)$.

A dimension bound on the number of means follows immediately. Use $D^2$ powers for the first calibration, $D$ for the state, $D^2$ for the last calibration and $d$ for the memory reader. The total is at most $2D^2+2D$ exact weighted means. The number of circuits underlying a mean and the required precision can be large. Very small stationary eigenvalues cause poor conditioning.

## A direct exclusion test without inverting a state

For $2\le k\le D$, let $A$ be the alternating tensor from [Clock](../Draft-R484/Clock.md) on $r=2k-1$ slots and $Q$ any real polynomial in $M$ whose coefficients sum to one. Test

```math
              \frac{\|(Q^\dagger)^{\otimes r}A\|_2^2}{\|A\|_2^2}.
```

Reverse **the roles of preparation and measurement** in [Forward](../Draft-R484/Forward.md). Start with $r$ disjoint signed swaps between two groups. Apply independent copies of $Q$ to each slot and read the real symmetric signed effect $A\otimes A$. The final contraction is the trace of the square of $(Q^\dagger)^{\otimes r}A$, with the known parity sign and mixed normalization removed. No adjoint channel has to be run.

In the stationary state subspace use orthonormal matrices $`\tau_i\otimes E_{ab}/\|\tau_i\|_2`$. Each is fixed by $Q$. Restricting the tensor pairing to these slots makes the coefficient multiplier $`\mathrm{Tr}(\tau_i^r)/\|\tau_i\|_2^r`$, which is at least $n_i^{1-r/2}$ by the power mean inequality. Thus the squared norm ratio is bounded below by
$$
   \frac{\sum_i n_i^{2-r}P_k(m_i)}{P_k(D)},\qquad
   P_k(x)=x\prod_{j=1}^{k-1}(x^2-j^2).
$$
If any $m_i\ge k$, this gives at least the same positive threshold $\tau_k$ in dimension $D$ as in R484, even for the raw choice $Q=M^t$. Conversely when all $`m_i<k`$, the alternating pairing vanishes on the entire range of $E$ by the norm lemma in Clock. Taking $Q=E$ gives zero. Unitality was needed for the earlier monotonicity argument. Here a single sufficiently low reading still rules out that size with a valid experimental uncertainty bound. The exact projection decides both ways under the assumptions.

## What remains

The five examples check finite matrix identities and the signed projection in exact fractions, with additional floating-point checks of the adjoint norm. The spectrum supplied to the simulation is verified by polynomial division at every root. Each stationary state in these tests is diagonal in the simulation basis. The proof does not require knowing such a basis. Keep this folder beside Draft-R484 and run python -B recurrent.py with NumPy installed. There is no general shot guarantee. Memory retained by the environment, or later evolution dependent on earlier settings, can invalidate the repeated-channel description. [Horizon](Horizon.md) tests that boundary with independent restarts. [The main paper](Main.md) gives a different criterion without restarts. The derivation assumes finite quantum channels throughout. This is a written proof with model calculations. It has no external review or formal verification.
