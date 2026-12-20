# A clock that returns while two memories change

[Illustrated guide](When-the-Meter-Returns.pdf) · [Returning material](Stores.md) · [Two-meter test](Pair.md) · [Real circuit counts](Observed.md) · [A radiating source](Reserve.md) · [Numerical checks](EchoClock.py) · [Transcript](EchoClock.txt) · [Lean](Duration.lean)

The material example in Stores has an autonomous update, but its conserved packet energy cannot generate that update. Here the conserved energy **does generate the evolution**. One particle moves on a finite track. Two stationary qubits control three local transitions. In a fixed time the particle and its internal state return exactly, while the qubits acquire a controlled phase. No timing instructions arrive during the trip.

There is a cost in what an energy measurement must resolve. To hide a relative sign from all moments of total energy through order $n-1$, yet obtain it at an exact return time $T$, the occupied energy width $W$ must satisfy
$$
 WT\ge n\pi\hbar .
$$
The track attains equality. A single measurement capable of distinguishing alternating levels can still reveal that sign. Keeping a copy of this measurement has a calculable effect on the joint score.

This is a finite quantum mechanism for the readout in [Pair](Pair.md). It also supplies a counterexample to attributing that readout to gravity on its own. Its engineered transition strengths are assumptions. It is distinct from both the packet dynamics of Stores and the continuum field in [Window](Window.md).

## 1. A limitation independent of the track

Consider any two normalized preparations $\psi_+,\psi_-$ of a time-independent Hamiltonian $H$ with bounded occupied spectrum. Suppose at time $T>0$ each returns to itself, with phases $e^{i\phi}$ and $-e^{i\phi}$. The squared norm of the difference from the required return is the spectral integral of $|e^{-iET/\hbar}\mp e^{i\phi}|^2$. It vanishes, so the two distributions are supported on disjoint alternating levels of one comb with spacing $\pi\hbar/T$. The spectral bound makes the occupied subset finite.

Suppose their moments of orders $0,\ldots,n-1$ agree. This includes normalization. Subtract the two distributions, translate the lowest occupied level to zero and measure in units of the spacing. All the same moments of the difference vanish by binomial expansion. If the largest index were below $n$, there would be at most $n$ distinct occupied levels. Polynomials of degree below $n$ could then isolate every weight by interpolation, an impossibility. This proves the width bound. [Duration.lean](Duration.lean) proves the finite signed moment claim by removing one level at a time.

At equality no level may be missing. The only possible signed weights up to overall sign are
$$
 d_j=2^{1-n}(-1)^j\binom nj,\quad 0\le j\le n .
$$
They annihilate all lower powers by taking an $`n`$th difference. Subtracting a multiple to remove the highest term and applying the same interpolation argument proves uniqueness. The positive and negative parts each have mass one.

This uses **equal moments**, not just equal average energy. There is no universal lower bound of this size without the moment and phase requirements. It concerns the entire interacting Hamiltonian. If the endpoint preparation were instead a common factorized apparatus with the same energy distribution under a decoupled degenerate-label Hamiltonian that generated the whole evolution, such a gate would be impossible. A time-dependent switch might evade the premise and then requires its own account.

## 2. One Hamiltonian and three controlled transitions

Take even $n\ge4$ and one particle on $n+1$ positions $0,\ldots,n$. Fold the path so positions 0 and $n$ are distinct local modes at A. Its turn is at B. A two-state marker travels with the particle. The two stationary data bits are $`a,b\in\{0,1\}`$ in the computational basis. Edge $j$ connects $j-1$ to $j$. Choose
$$
 G_1=G_n=X^a,\qquad G_{n/2}=Z^b,\qquad G_j=I\ \text{elsewhere}.
$$
These are fixed controlled Pauli operations on the marker. A coherent superposition of the labels is allowed. The gates act only on hopping across their respective edges. With $\Omega>0$ the Hamiltonian on the one-particle sector is
$$
 H=\hbar\Omega\left[n I+
 \sum_{j=1}^n\sqrt{j(n+1-j)}
 (|j\rangle\langle j-1|\otimes G_j+\mathrm{h.c.})\right].
$$
This uses the engineered chain of [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0309131) and the history construction of Hamiltonian computation, for example [Nagaj](https://arxiv.org/abs/0908.4219). Distant gates from engineered transfer also appear in [Yung and Bose](https://arxiv.org/abs/quant-ph/0407212). For speed limits and spectral constraints see [Yung](https://arxiv.org/abs/quant-ph/0603179) and [Song](https://arxiv.org/abs/2609.23633). We use these ideas to compare a restored carrier, the moments of its energy and the cost of recording a global sign.

Let $V_0=I$, $V_j=G_j\cdots G_1$ and $V=\sum_j |j\rangle\langle j|\otimes V_j$. Conjugating the unmarked chain by $V$ gives $H$. The unmarked hopping matrix is the restriction of $\sum_{i=1}^n X_i$ to the symmetric subspace of $n$ auxiliary spins. The weight-$`j`$ basis gives the square roots by counting flips. Thus the spectrum in this sector lies between 0 and $2n\hbar\Omega$, and the evolution at $T=\pi/(2\Omega)$ is reflection $j\mapsto n-j$ before conjugation. Indeed each spin flips with phase $-i$ and the offset supplies another $(-i)^n$.

Prepare at A
$$
 |\chi\rangle=\frac{|0\rangle+|n\rangle}{\sqrt2}\otimes|0\rangle_{\rm marker}.
$$
In fixed label sectors $V_n=X^aZ^bX^a=(-1)^{ab}Z^b=V_n^\dagger$. The two directions exchange the endpoints and agree on the marker. Hence
$$
 e^{-iHT/\hbar}|ab\rangle|\chi\rangle=(-1)^{ab}|ab\rangle|\chi\rangle .
$$
By linearity the same carrier returns for an arbitrary input entangled with a spectator. If left alone for a second period the controlled phase cancels. The clock has no built-in stop. Sampling or extracting the result is a separate operation.

## 3. What remained hidden in the energy?

Write $q=(-1)^{ab}$. In unmarked coordinates the initial particle has relative endpoint sign $q$. Resolve all auxiliary spins in the $X$ basis. For $k$ spins with eigenvalue $+1$ the relative sign between the endpoint amplitudes is $(-1)^{n-k}=(-1)^k$. Thus
$$
 \Pr(E=2k\hbar\Omega\mid q)=2^{-n}\binom nk[1+q(-1)^k].
$$
Both distributions have mean $n\hbar\Omega$ and variance $n(\hbar\Omega)^2$. Every moment below order $n$ agrees. The first difference, in units of $(\hbar\Omega)^n$, is $2n!$. The union has width $2n\hbar\Omega$, so $WT=n\pi\hbar$ exactly. The difference lives in the spectral weights of a Hamiltonian already coupled to the two labels. There is no extra record in the final particle after an undisturbed run.

The same sign appears at halfway. The amplitude from the left endpoint to site $j$ before conjugation is proportional to $\sqrt{\binom nj}(\cos\Omega t)^{n-j}(-i\sin\Omega t)^j$, with the reflected term from the right. At $t=T/2$ the site distribution is
$$
 \Pr(j\mid q)=2^{-n}\binom nj[1+q(-1)^{n/2+j}].
$$
A site parity measurement can therefore reveal $q$ on label inputs. Positions must be resolved on the two tracks. The existence of this intermediate record is compatible with its later erasure by evolution. Saving that record changes the experiment.

## 4. What if someone actually keeps the sign?

Either coherently read the energy comb parity or copy just the halfway position parity with its known shift. Model the two pointer states by unit vectors of real overlap $0\le c\le1$, initially independent of the apparatus. This is an added ideal measurement interaction, not part of the free Hamiltonian. A projective energy measurement that resolves each individual level could have extra effects. For the sign alone each fixed-label state is in a definite sector, so the carrier still returns and coherences between opposite signs are multiplied by $c$.

For a plus preparation at both labs the two corrected means $\langle X_A Z_B\rangle,\langle Z_A X_B\rangle$ each equal $(1+c)/2$. These are the local-axis version of [Pair](Pair.md) used in [Observed](Observed.md). The specified Bell combination is $S=\sqrt2(1+c)$, so it exceeds two exactly for $c>\sqrt2-1$. Complete sign recording reduces this score to $\sqrt2$. It need not remove every type of entanglement. With equal prior probabilities in a separate sign discrimination task the optimal probability of reading this pointer is $(1+\sqrt{1-c^2})/2$, from the two eigenvalues of the difference of pointer projectors. Equal priors apply to that decision task. The plus preparation itself puts mass $3/4$ on the positive sign. This is a sign of **two** labels, distinct from guessing a single final bit.

With no sign measurement, an error $\delta$ in the return time costs at most $n(\Omega\delta)^2$ in fidelity with the target joint pure state. Subtract the mean energy. The norm of the change is at most $|\delta|\sqrt{\mathrm{Var}(H)}/\hbar$ by the spectral theorem and $|e^{ix}-1|\le|x|$. Squaring bounds the probability outside the target ray. The corrected Bell observable has norm $2\sqrt2$ and the ideal state is a top eigenstate. Therefore $|\Omega\delta|\sqrt n\le0.35$ guarantees a score above 2.13. The [transcript](EchoClock.txt) compares that bound to direct evolution.

**Physical scope.** The graph is an input. A fixed bound on each hopping rate requires $\Omega$ to shrink at least inversely with length. The Hamiltonian is nearest-neighbour but has small propagation amplitudes outside any strict finite-speed cone at positive times. No identification of its transfer time with light travel time follows. The device has no losses or outgoing radiation and no claim to the gravitational stress tensor. It supplies an autonomous comparator for the measurement and a sharp constraint on any proposed replacement with the same return and spectral assumptions. A carrier that radiates energy must also pass the [supply test](Reserve.md).

[EchoClock.py](EchoClock.py) checks spectral moments exactly through order $2n+2$ against an independent tridiagonal recurrence in binomial coordinates. It directly diagonalizes the two-state hopping matrix for all four label sectors at eight lengths and checks the midpoint, first return, second return and a timing offset. It also checks 101 pointer overlaps with rational arithmetic. [Duration.lean](Duration.lean) checks the comb argument and selected inequalities. The Hamiltonian construction is a written derivation.

[Two local clocks](Drive.md) generates the pulses autonomously and accounts for both supplies in a finite-time effective model. The internal pointers still need a material realization.
