# Does an internal label survive the journey?

**Daniel John Murray · The Bounded Observer · R222 · Analytical draft**

[Guide](README.md) · [Feedback](Feedback.md) · [Finite tests](Ticks.md) · [Time ambiguity](Alias.md)

R221 exposed a false inference. If two internal labels travel differently, one hidden site can register as two independent spatial directions. Can the observer check that assumption without seeing any hidden site?

## 1 · The observer's contact

Take a laboratory port $X=A\otimes C$ of dimension $D=ad$, with $a$ controllable modes and $d\ge2$ internal states. The laboratory supplies the tensor structure **on its port only**. Let $V:X\to\mathcal H$ be an isometry into the one-particle world with self-adjoint Hamiltonian $H$. Use $\hbar=1$ and define

```math
 U(t)=e^{-itH},\qquad K(t)=V^\dagger U(t)V,\quad
 \Pi X_0=\left(d^{-1}\mathrm{Tr}_C X_0\right)\otimes I_C,\quad
 R(t)=K(t)-\Pi K(t).
```

Here $X_0$ is a matrix on the port. The partial trace averages over internal labels. $\Pi$ is the orthogonal projection in the Hilbert–Schmidt inner product onto label-independent matrices. Equivalently average conjugations by internal unitaries. A uniform average of the $d^2$ clock and shift matrices (phases and cyclic permutations) suffices, since phases erase off-diagonal entries and permutations average diagonals. Thus $\Pi$ is also an operator-norm contraction.

Prepare normalized maximally entangled pairs on $A,A'$ and $C,C'$. Launch $A,C$ and retain $A',C'$. At a single time, flag if the particle has returned to the port **and** the label and its reference fail their original entangled-pair test. The joint probability per launch is exactly

```math
 p(t)=\frac{\|R(t)\|_{\rm HS}^2}{D}. \tag{1}
```

Indeed the unnormalized returning state is the vectorization of $K(t)/\sqrt D$. Projecting the label pair onto its original vector contracts the two internal indices and puts their normalized identity back. This is vectorization of $\Pi K(t)/\sqrt D$. The orthogonal residual gives (1). A lost particle contributes zero. The probability is even in time since $K(-t)=K(t)^\dagger$. It does not depend on a common carrier phase. No successful postselection is presumed. In an imperfect implementation, absence, noise and lost visibility need independent calibration.

## 2 · An exact criterion on the reachable system

The following are equivalent.

1. The flag has probability zero for every real time.
2. Every return matrix has the form $S(t)\otimes I_C$.
3. On the closed cyclic space $`\mathcal H_V=\overline{\mathrm{span}}\{U(t)Vx\}`$, there is a unitary identification $\mathcal H_V\simeq\mathcal B\otimes C$ taking $V$ to $J\otimes I_C$ and $U(t)$ to $W(t)\otimes I_C$, with $J:A\to\mathcal B$ isometric.
4. Every internal unitary at the port extends to a unitary of the cyclic space that commutes with the entire evolution and induces the specified action on the port.

The equivalence of 1 and 2 follows from (1). For 2 to 3, choose an orthonormal basis $e_i$ of $C$ and use the reachable span from $A\otimes e_1$ as $\mathcal B$. For each $i$ send each $U(t)V(x\otimes e_1)$ to $U(t)V(x\otimes e_i)$. The inner product between any two generators in copies $i,j$ is

$$
 \delta_{ij}\langle x,S(s-t)y\rangle .
$$

Thus these identifications preserve norms of all sums, respect zero vectors and extend by completion to orthogonal copies with dense joint span. Translation of the times intertwines the dynamics and the resulting unitary gives 3. It also supplies 4 by acting on the last factor. Conversely 4 implies $K(t)$ commutes with all internal unitaries, so equals its average. The extension in 4 is unique on $\mathcal H_V$ because the orbit of the port is dense there. In particular the group law on the extensions follows without a separate consistency axiom.

This proves an **operational** factorization. The unmeasured orthogonal complement can carry arbitrary laws. Even on the reachable space the identification can be highly nonlocal in a proposed microscopic basis. A site count needs a physical definition of a site. [Pair](Pair.md) investigates an extra operation to address this issue.

## 3 · A real comparison world

Even when (1) is positive, $\Pi K(t)$ is itself the full return function of a label-independent world. For each label $i$ let $V_i x=V(x\otimes e_i)$. Use $\bigoplus_i\mathcal H$ with identical evolutions on the copies, embed $x$ as $d^{-1/2}\bigoplus_i V_i x$, then tensor both by the inert label. Its compression is precisely $\Pi K(t)$. If the original $H$ is bounded below and the port mean energy above that floor is bounded by $E$ for every unit vector, the same is true in this construction. There are no new energy values.

Consequently small measured defects constrain predictions relative to an explicit alternative, without having to infer an unknown dimension or solve an ill-conditioned inverse. [Feedback](Feedback.md) gives the sharp worst-case order when these measurements have finite accuracy.

## 4 · Remove the reference pair

There is a passive test with no entangled reference. Choose an input spatial mode uniformly. Choose a label vector $c$ by the following lottery.

* With probability $1/(d+1)$ take a uniform basis vector.
* Otherwise use equal magnitudes $1/\sqrt d$ with independent phases chosen uniformly from the four fourth roots of unity.

Flag any return with a label orthogonal to the preparation, summing over output spatial modes. The per-launch probability is $`d\,p(t)/(d+1)`$. Indeed

$$
 \mathbb E[(cc^\dagger)^{\otimes 2}]=\frac{I+\mathrm{Swap}}{d(d+1)}.
$$

The phase average retains only index pairings, counting the all-equal case once. The basis part supplies exactly its second copy. For each spatial block $M$ of $K$, the mean of $`\|Mc\|^2-|c^\dagger Mc|^2`$ is therefore $`(\|M\|_{\rm HS}^2-|\mathrm{tr}\,M|^2/d)/(d+1)`$. Summing over outputs and averaging over input modes gives the claim. This replaces quantum memory by a record of a classical random choice. Consistent local preparation and readout frames are still required.
