# A private challenge inside one energy sector

[R91 overview](../README.md) · [R90 apparatus](../../R90/Inside/README.md) · [Checks](check.py) · [Replay](results.txt)

**Can an observer test a memory without giving it the answer key?** Send half of a correlated pair. Wait until the memory hands over its output. Only then form the random basis choice. The observer can score the response using an internal record alone.

There are two distinct guarantees.

* **Repeated-channel test.** With fresh, identical uses and a completed publication, the public error count has the binomial law for the 34 equiprobable energy and phase challenges. This is an implementation of the sampling task in the overview.
* **One retained pair.** Even if a device attacks an entire batch jointly, a secret random choice after handoff can protect one pair. For $N$ pairs and no test errors allowed, the probability of passing times the retained pair's conditional Bell infidelity is **at most $1/N$**. This is sharp. It needs trusted access to the returned quantum registers. It certifies a resource already in hand.

Both designs use finite, time-independent Hamiltonians. The timing, confidentiality and trusted-control assumptions matter.

## 1 · Where the random input comes from

Use two 17-level ladders. Their summed bare Hamiltonian has eigenvalues $(j+k)\hbar\omega$. Write $|j\rangle_L=|j,16-j\rangle$ for the 17 logical states in one energy sector. All other registers have zero bare energy. Thus the energy label refers to the first ladder. The Fourier phase is relational. The fixed quantity is the summed **bare** energy $16\hbar\omega$. The launched state need not be an eigenstate of the full interacting Hamiltonian.

Let $d=17$, $\zeta=\exp(2\pi i/d)$, $U_Z=I$ and $`(U_X)_{jk}=\zeta^{jk}/\sqrt d`$. Prepare

$$
|\Phi\rangle_{RL}=d^{-1/2}\sum_{j=0}^{16}|j\rangle_R |j\rangle_L
$$

from zero registers by a logical Fourier transform and modular copying into private register $R$. Give only $L$ to the memory. For any input vector $|v\rangle$,

```math
(\langle\bar v|_R\otimes I)|\Phi\rangle=|v\rangle_L/\sqrt d.
```

Consequently applying $U_b^\top$ to $R$ and reading $j$ prepares the same statistics as choosing $U_b|j\rangle$ in advance, even when this rotation follows a channel acting on $L$. The reference and channel operations commute. A fresh Hadamard on a private zero bit chooses $b$ with equal probabilities. Each of the 34 labels has probability $1/34$. The memory sees $I/d$ before the basis is chosen. The later decoder may learn $b$ and must never see $R$ or $j$.

All controls here can stay coherent. Their orthogonal branches are preserved and read only as controls afterward. Tracing these registers when reading the public record gives precisely the stated random mixture. No classical random oracle, outside phase standard or intermediate collapse is needed. The preparation gates, fresh initialized registers and protected interfaces are supplied.

## 2 · A record of the 34-state test

Use five circuit links per trial.

1. Prepare the pair above in fresh $R$ and the reusable ladder $L$.
2. Transfer through the tested memory. For an isometry $V:L\to M\otimes E$ use the link $|\psi\rangle_L|0,0\rangle_{ME}\mapsto|0\rangle_L V|\psi\rangle_{ME}$. Here $M$ is the delivered memory and $E$ is inaccessible. The map extends to a unitary by completing two orthonormal frames in the same energy sector. This returns the ladders to their launch state.
3. Generate the private basis bit and rotate $R$ by $U_b^\top$.
4. Use the output $M$ and basis bit to write a guess $y$. For any specified decoder effects $D_{by}$ summing to identity, the isometry is $|\psi\rangle_M\mapsto\sum_y\sqrt{D_{by}}|\psi\rangle_M|y\rangle_Y$. Include a distinct failure symbol alongside 17 guesses. Use a fresh 18-state register. Extend to a unitary as before.
5. With $R,Y$ as controls increment a private tally modulo $N+1$ if the labels disagree or the guess is failure. Keep all control and environment registers. A separate final link publishes only the number of errors.

For the channel $`\Lambda=\mathrm{Tr}_E V(\cdot)V^\dagger`$, direct scoring gives

```math
\delta=1-\frac1{34}\sum_{b,j}
\mathrm{Tr}\!\left[D_{bj}\Lambda(U_b|j\rangle\langle j|U_b^\dagger)\right].
```

An explicit failure always costs one error. Assigning it a guess instead could only decrease the error for a guessing theorem. Fresh private registers, a common channel with independent environments, identical decoders and isolated previous trials give the exact $\mathrm{Binomial}(N,\delta)$ distribution. The controlled tally does not alter any trial probabilities.

### How to break the inference

* If the **encoder** learns the basis, it can dephase in that basis and pass every question. Its action on a Bell pair then has fidelity $1/17$. Telling the **decoder** the basis after an irrevocable handoff is essential to the stated task.
* A setting label, retained entanglement or hidden wire shared between the encoder and decoder can carry information outside $M$. Such a wire must be counted as part of the delivered system or physically excluded. Merely naming a channel in software does not enforce isolation.
* For a reused device let one hidden fair bit choose between identity on every trial and complete replacement on every trial. With the matching projective decoder the marginal error is $8/17$, yet the probability of zero errors exceeds $1/2$ for any finite $N$. Independent selectors alone cannot justify binomial statistics. A device that knows the trial schedule can also behave perfectly until the tests end.

A narrower claim survives arbitrary past dependence. If every conditional error probability given the past is at least $\delta_0$, the chance of at most $r$ errors is at most the lower tail of $\mathrm{Binomial}(N,\delta_0)$. Generate the classical error transcript successively with independent uniform variables and its actual conditional probabilities. Thresholding those same variables at $\delta_0$ gives no more errors on any path. This tests a conditional null. It gives no prediction about an untested future use.

## 3 · Protect one pair against a joint attack

Here require an actual returned qudit per trial, including any fixed basis-independent recovery inside the device. Missing outputs cause abort or are replaced by a designated qudit state under a predefined rule. A pair of classical guessing routines alone is insufficient.

1. Prepare $N\ge2$ pairs, transferring each $L$ by a swap into a fresh 17-state register $Q_i$. Use one further link for any joint channel on all $Q_i$, dilated with an inaccessible environment. The security calculation works for **any** joint state of the resulting pairs. All outputs are now irrevocably under trusted control.
2. Generate a private uniform index $J$ by an $N$-point Fourier transform of zero. Swap pair $J$ with pair $N$, leaving the selector isolated. The last pair stays untouched.
3. Test each other pair in a fresh independent random basis. One link generates the bit and applies $U_b^\top$ to $R$ and $U_b^\dagger$ to $Q$. A second increments the tally on disagreement. Publish the error count after all tests. Accept if it is at most a preassigned $r$.

Let $p$ be the probability of a pass, and $F$ the expectation of $P=|\Phi\rangle\langle\Phi|$ on the retained pair conditional on passing. Interpret $p(1-F)$ as zero when $p=0$. Then

```math
\boxed{p(1-F)\le
\max_{1\le k\le N}\frac{k}{N}\,
\Pr\{\mathrm{Binomial}(k-1,1/2)\le r\}.}
```

**Proof.** The two agreement projectors are $P_b=\sum_j |\bar u_{bj},u_{bj}\rangle\langle\bar u_{bj},u_{bj}|$ for $u_{bj}=U_b|j\rangle$. Their cross overlaps are all $1/d$, so $P_Z P_X=P_X P_Z=P$. The random agreement effect $\Omega=(P_Z+P_X)/2$ has eigenvalue one exactly on $P$. On its orthogonal complement the eigenvalues are $1/2$ or zero.

The joint event of passing and finding the withheld pair outside $P$ is diagonal in the tensor product of these common eigenspaces. Coherences between sectors cannot raise its expectation. In a sector with $k$ bad pairs, the chance of withholding a bad one is $k/N$. The other $k-1$ bad pairs each fail with probability at least $1/2$ under independent basis choices. This proves the formula. It is attained by applying the phase shift $|j\rangle\mapsto\zeta^j|j\rangle$ to the returned halves of exactly $k$ pairs for a maximizing $k$. Those pairs always pass in $Z$ and always fail in $X$.

For $r=0$, $k/2^{k-1}\le1$ gives $1/N$. At $N=100$ the sharp bounds for $r=0,1,2$ are $0.01,0.0225,0.035$. A rare pass can still be unreliable. Leaking the retained index before handoff destroys even the joint bound. Apply the phase shift only to that pair and all tests pass with $F=0$.

**One predeclared attempt.** If the adversary's pass-conditioned resource has $1-F>\eta$, then its chance of obtaining a pass with $r=0$ is below $1/(N\eta)$. For $N=2000$ a single pass rejects the null of mean conditional infidelity above 0.01 at level 0.05. The decision uses the record only. It concerns the conditional ensemble and is no guarantee about every hidden component. Repeating until the first pass without accounting for the number of attempts invalidates this test.

**What the retained pair can do.** Teleport an independent 17-state payload through it. With $W_{ab}=X^a Z^b$ the cyclic shift and phase operators, use the Bell basis $(I\otimes W_{ab})|\Phi\rangle$ on the payload and $R_N$. Apply $W_{ab}^\top$ at $Q_N$. For resource Bell error $W_{uv}$ the resulting payload error is $W_{uv}$ times phase $\zeta^{av+bu}$. Summing over the orthogonal outcome registers cancels all cross terms between distinct errors. The induced channel is a Weyl mixture with identity weight $F$. Half its diamond distance from identity is exactly $1-F$ by convexity above and a Bell input below. Thus the same bound controls **pass probability times operational transmission error**. This is for an independent payload, averaged over accepted records. Two extra links before publication suffice for a coherent Bell basis change and a controlled correction. Supply one extra 17-state payload register. The two sender registers supply the $17^2$ possible correction labels. This tests the retained entangled resource. Storage of a payload while waiting for it is a separate cost. Sending these controls to the receiver is an explicit resource.

## 4 · Run everything inside the apparatus

Use the [static path construction](../../R90/Inside/README.md) with the complete links above. Let $\ell$ count links including publication, $K$ be idle sites, and $D=\ell+1+K$. On progress sites $0,\ldots,D-1$ set

$$
H=H_0+\hbar\kappa\sum_{a=0}^{D-2}
\left(|a+1\rangle\langle a|\otimes V_a+\text{adjoint}\right)
$$

with identity links after publication. All links preserve the bare energy and are fixed in the apparatus. The progress couplings are trusted, including the isolation of the launch and challenge registers. The attack model allows arbitrary committed data operations within their assigned ports. An adversary that changes the Hamiltonian, observes coherent launch histories or rewrites the verifier is outside that model.

For tally $a$, publication adds $1+a$ modulo the public record size to a register launched at zero. Zero therefore means **unfinished**. Conjugation by the successive partial products of the links gives the ordinary path adjacency. All sites at or beyond $\ell$ carry the identical completed computation. Earlier sites have a blank public record. Reading only this register gives either a blank or the completed score law, with readiness independent of data. Charge blank as $N$ errors for a conservative upper error bound in the first test and as abort in the second. Under a long-time average the ready probability is $1-(\ell+1/2)/(D+1)$ by the path endpoint weights. A chosen time can have zero readiness. A single snapshot is assumed. Sampling times must be independent of hidden data, and failed launches stay in the trial count. Finite reversible evolution can undo publication.

| Design | Links $\ell$ | Full Hilbert dimension, without optional payload |
|---|---:|---:|
| Independent channel uses, output size $m$, environment size $e$ per use | $5N+1$ | $17^2 D (2\cdot17\cdot m e\cdot18)^N(N+1)(N+2)$ |
| Joint attack, one environment of size $e$ | $4N+1$ | $`17^2 D\,17^{2N}e\,2^{N-1}N^2(N+1)`$ |

The joint design uses $N$ possible hidden indices, $N$ tally values and $N+1$ public symbols. At $N=10$, $m=17$, $e=1$, $K=30$, rounding the log of the full dimension up gives 156 and 116 binary degrees of freedom respectively. These are space counts for ideal register encodings. The gates can involve many registers. No local fabrication cost, indefinite reset or permanent record is assumed.

Run **python -B check.py** with NumPy. The replay checks the delayed preparations, commuting projectors, teleportation convention, coherent two-pair attack calculations, publication and path averages. The matrix checks are numerical. The finite sector sweeps use rational arithmetic. It uses the register reduction above. The full apparatus is never allocated.
