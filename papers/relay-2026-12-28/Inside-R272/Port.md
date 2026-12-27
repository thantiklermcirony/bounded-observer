# Finding a chain with one named endpoint

**Daniel John Murray · The Bounded Observer · R272 · Conditional draft**

[Guide](README.md) · [Temporal test](pulses.py) · [Inverse problem](Path.md) · [Noise](Stability.md)

The earlier experiment in *Distances behind the edge* used 91 questions, each already naming two of 14 sites. Could the observer find the sites without those names? A single static body state with unknown encoding cannot determine an interior factorization. Rotating an interior state by an arbitrary unitary and composing the encoding with the inverse leaves every exterior outcome unchanged. We now give the observer one named port and a way to intervene there at different times. This changes the data.

## 1 · What is given

Assume a finite quadratic number-conserving fermion Hamiltonian with single-particle matrix $h$, a real open path with zero diagonal and nonzero real nearest-neighbor hopping. The signs of the links can be removed on a path by site phases. The path size, link magnitudes and labels beyond the first are unknown. A common time unit fixes the energy scale with $\hbar=1$. The pulse identity needs only free evolution. The [interpretation as a list of places](Path.md) uses the path assumption.

Write $U(t)$ for the many-body unitary, $X=c_1+c_1^\dagger$ for a Hermitian endpoint Majorana, and $X(t)=U(t)^\dagger X U(t)$. The canonical anticommutation relations and linear free evolution imply

```math
X(t)^2=I,\qquad X(t)X(s)+X(s)X(t)=2 f(t-s) I,\qquad
f(z)=\mathrm{Re}\,[e^{-ihz}]_{11}.
```

Indeed the annihilation coefficients evolve by $e^{-iht}$. In the anticommutator only the mixed creation and annihilation terms survive and give a row inner product plus its conjugate. A parity-preserving implementation can use an idle ancillary Majorana $a$ anticommuting with the system modes. Each pulse $iaX$ is even, Hermitian and unitary, and $(iaX(t))(iaX(s))=X(t)X(s)$. This requires an auxiliary mode and coherent controls. Without an auxiliary mode, parity-preserving unitaries on one isolated endpoint mode are diagonal in occupation. From vacuum they and number-conserving hopping alone cannot reveal propagation.

Keep the initial state $\rho$, end time $T$ and final effect fixed. The effect $G$ in the initial frame is $U(T)^\dagger V^\dagger VU(T)$ for a fixed final linear map $V$. It can have deficient rank. Assume $w_0=\mathrm{tr}(G\rho)>0$. The readout bit must be retained outside this map. Neither $\rho$ nor $G$ has to be known.

## 2 · Read a real cross term

For $s\le t$ coherently compare a blank branch with two instantaneous pulses at $s,t$. Both branches run forward to $T$. Factoring out the common evolution leaves

```math
B(t,s)=X(t)X(s),\qquad C(t,s)=\mathrm{Re}\,\mathrm{tr}(G B(t,s)\rho)/w_0.
```

With an initially balanced control the two system amplitudes in the sum and difference basis are $(I\pm B)/2$. The weight difference is $w_0 C(t,s)$. In a second ensemble read the control in the branch basis. The blank weight is $w_0/2$. Total weight is identical in the two bases. Therefore the difference of the two sum and difference frequencies among survivors, divided by twice the relative blank frequency in the branch basis, gives $C$. This ratio can exceed one in magnitude. It is not itself an expectation of a two-valued outcome. If the unconditioned blank weight is available, a separate unpulsed calibration suffices.

**Cancellation.** Regard $C(t,s)$ as a mathematical expression also when $`t<s`$. By linearity and the anticommutator,

$$
\frac{C(t,s)+C(s,t)}{2}=f(t-s).
$$

No commutation is required of $G$ or $\rho$. The issue is that only one order is directly available.

## 3 · A finite forward protocol

Suppose $n\le N$ and use a step $\delta$ with $`\delta\|h\|<\pi`$. The latter condition is used to extract energies. Times in the following indices are multiples of $\delta$. Choose central index $J=N$ and common deadline $3N$. Acquire

$$
a_j=C(J+j,J),\qquad 0\le j<2N,\qquad
b_j=C(J,J-j),\qquad 1\le j\le N.
$$

Here $a_0=1$ is known. This uses $3N-1$ nontrivial timing pairs, each requiring repeated preparations and, with only conditional data, both readout bases.

**Recover the missing order.** The signed sequence $a_j$ is a sum of at most $n$ exponential modes with nonzero roots. To see this expand $X(J+j)$ into the eigenmodes of the free path. The frequencies are the eigenvalues and their negatives. The alternating site-sign matrix conjugates $h$ to $-h$, so these lists coincide. Taking the real part adds no new frequencies. Coefficients can vanish through filtering. Nothing requires every frequency to appear in this one sequence.

Two candidate continuations differ by a sum of at most $2N$ modes. Each term $z^j$ is killed by the forward shift minus $z$. Multiplying these commuting factors gives a recurrence with nonzero constant term. A block of $2N$ zeros propagates backward, proving uniqueness. The recurrence implication is formalized in [Lean](Record.lean). No physical reverse evolution is needed.

For construction, the $N\times N$ matrix $`(a_{i+j})_{0\le i,j<N}`$ has rank $r$ equal to the number of visible modes. Its leading $r$-square block is a Vandermonde matrix times a diagonal of nonzero coefficients times the transpose. Distinct roots make that block invertible, and the full matrix has rank at most $r$. Solve for the recurrence $a_{j+r}=\sum_{i=0}^{r-1}c_i a_{j+i}$ using the first $2r$ entries. It agrees with the polynomial recurrence of the roots, so $|c_0|=1$. Extend it algebraically to $a_{-1},\ldots,a_{-N}$.

The observable return samples now follow,

$$
f(j\delta)=\frac{a_{-j}+b_j}{2},\qquad 1\le j\le N,\qquad f(0)=1.
$$

[Path](Path.md) gives the remaining inverse. We needed a bound on the unknown dimension. Invisible modes in $a$ need not be invisible in the combined return. The [script](pulses.py) checks that distinction separately on synthetic sequences.

## 4 · Two useful alternatives

**Short intervals and exact derivatives.** Fix a center $c$. Take $C(c+z/2,c-z/2)$ for nonnegative $z$. The quantity at negative $z$ reverses the order. The function is analytic in finite dimension. Its even derivatives from the right at zero equal those of $f(z)$, hence give $`(-1)^j(h^{2j})_{11}`$ at order $2j$. This version uses no explicit frequency bound. It assumes exact derivatives, which can be badly conditioned.

**Fully mixed input.** If $\rho=I/D$ on the full system, interfere one early pulse with one late pulse. For $K_\pm=(XU(t)\pm U(t)X)/2$,

$$
K_\pm K_\pm^\dagger=(1\pm f(t))I/2.
$$

Indeed the cross terms are the same anticommutator. Every common nonzero output filter cancels in the signed contrast. A common idle interval after the second pulse changes nothing. This shortcut can fail for a ground state. In a four-site example the true return 0.312988 became −0.601926 after a projection on sites two and three. Unequal retention on the branches also changes the answer. [Full test](filter.txt).

## 5 · Scope

These protocols assume coherent access to a common dynamical endpoint, the same state and output effect across pulse choices, a common time unit, free evolution and sufficient survival. No claim is made that a one-way causal horizon supplies this interface. A time-dependent fall, interactions or loss of the control can invalidate the cancellation. A static body by itself still admits the original ambiguity.
