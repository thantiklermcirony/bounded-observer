# How many gates to turn a recoverable qubit?

**R264 · A typical-state bound for coherent control**

[Guide](README.md) · [Bell recovery](Bounds.md) · [Calculation](typical.py) · [Results](typical.txt)

Draw a pure state uniformly from the complex unit sphere of **32 qubits**. Fix a target qubit and a set of 26 other qubits before the draw. With probability above **0.9998**, both statements hold.

* Unrestricted control of those 26 qubits can recover a Bell partner with probability at least 0.995.
* Even with access to all 31 other qubits, recovering a Bell partner with probability 0.95 takes **at least one million gates** in the circuit model below.

This comparison concerns Haar-random states. The controller may know the exact state and design a different circuit for every draw.

## One test of coherent control

For $n$ qubits write $A$ for the target, $S$ for the $k$ controlled qubits and $E$ for the remainder. A coherent turn tries to reproduce the effect of a Pauli $Z$ on $A$ by acting only on $S$. Its score is the amplitude

$$
T(U)=|\langle\psi|Z_A\otimes U_S\otimes I_E|\psi\rangle|.
$$

All auxiliary qubits start in the product state of zeros. Compare with the same zero ancillas in the bra, which replaces $U$ by its all-zero block, a contraction. There is no division by a postselection probability.

A deterministic decoder uses a unitary circuit $W$ with one output qubit $B$ and may discard other outputs. If the Bell projector onto $(|00\rangle+|11\rangle)/\sqrt2$ on $AB$ has probability $p$, then

$$
T(W^\dagger Z_B W)=|\langle Z_A Z_B\rangle_{\rm decoded}|\ge 2p-1.
$$

The Bell state lies in the positive parity subspace. Retaining the discarded wires lets a $d$-gate decoder implement this turn in $2d+1$ gates.

## Why a short circuit rarely works

For any fixed contraction on $S$ and $0<\eta\le1$,

```math
\Pr\{T\ge\eta\}\le4(1-\eta^2/2)^{2^{n-1}}.
```

Take the Hermitian real or imaginary part of the operator inside the expectation. The $Z_A$ factor pairs its eigenvalues as $\pm\lambda_j$ with $|\lambda_j|\le1$. Generate the Haar state by normalizing independent complex Gaussians. Their squared moduli in this eigenbasis are independent unit-mean exponentials $X_j,Y_j$. An expectation at least $t$ requires

$$
\sum_j[(\lambda_j-t)X_j+(-\lambda_j-t)Y_j]\ge0.
$$

At $u=t/(1-t^2)$, the exponential moment per pair is $[(1+ut)^2-u^2\lambda_j^2]^{-1}\le1-t^2$. Use $t=\eta/\sqrt2$ and sum over both signs of both parts.

Allow at most $g\ge1$ arbitrary one- or two-qubit unitaries with any wiring. At most $2g$ clean auxiliary wires are touched, so relabel them and put $w=k+2g$. For $0<\epsilon<\eta$,

```math
\Pr\{\max_{|U|\le g}T(U)\ge\eta\}
\le 4\left[w^2(1+2\pi g/\epsilon)^{16}\right]^g
\left(1-\frac{(\eta-\epsilon)^2}{2}\right)^{2^{n-1}}.
```

Here $|U|$ counts gates. Pad with identities. There are at most $w^2$ wire choices per gate. A gate is $e^{iH}$ for Hermitian $H$ of operator norm at most $\pi$ in real dimension at most 16. A maximal $\epsilon/g$-separated set covers this ball. Packing disjoint balls of half that radius in the enlarged ball gives the count above. Integrating the derivative of $e^{i(1-t)H}e^{itK}$ shows exponentiation cannot increase this distance. Product errors telescope to at most $\epsilon$, including after ancilla compression. Apply the fixed-control bound to this finite cover. See [Knill, proof of Theorem 4.1](https://arxiv.org/pdf/quant-ph/9508006#page=14) for the circuit covering method.

At fixed positive threshold this excludes circuits up to a sufficiently small constant times $2^n/n$ with probability tending to one.

## Why unrestricted control succeeds

Let $\rho$ be the reduced state on $AE$, with dimensions $r=2^{n-k}$ for $AE$ and $s=2^k$ for $S$. For $s\ge r$ a purification of $I/r$ can place a Bell partner of $A$ on one qubit of $S$ and purify $E$ on others. By [Uhlmann's purification formula](https://arxiv.org/pdf/1106.0979#page=2) a unitary on $S$ attains overlap $`f=\mathrm{Tr}\,\sqrt\rho/\sqrt r`$ with this purification. Thus some decoder has

```math
1-p\le1-f^2\le2(1-f)
=\|\sqrt\rho-I/\sqrt r\|_2^2\le r\|\rho-I/r\|_2^2 .
```

These are Hilbert–Schmidt norms. The final inequality follows eigenvalue by eigenvalue. The [mean purity formula, Page equation 7 crediting Lubkin](https://arxiv.org/pdf/gr-qc/9305007#page=3) gives $`\mathbb E\mathrm{Tr}\,\rho^2=(r+s)/(rs+1)`$. Hence the probability the optimal Bell score falls below $1-\delta$ or the optimal turn below $1-2\delta$ is at most $(r^2-1)/[(rs+1)\delta]$ by Markov's inequality. Both scores tend to one in probability when $s/r\to\infty$.

## Checking the numbers

With $k=26$, $\delta=1/200$, this last bound is below 0.000191. For the circuit bound enlarge $k$ to 31 and set $g=2{,}000{,}000$, $\eta=0.90$, $\epsilon=1/16$. The wire and gate-cover bases are below $2^{22}$ and $2^{28}$ respectively, and the final probability base is below $2/3$. Its square is below $1/2$, giving a circuit success probability below $2^{-89741822}$. The two bounds and the decoder construction prove the opening claim. [The replay](typical.py) checks the thresholds with rational arithmetic and tests small matrices separately.

Local control leaves the reduced state of $A$ unchanged. The overlap and Bell tests require joint comparisons and enable no signalling to $A$ alone. This argument gives no hardness theorem for efficiently prepared states, a particular dynamical model or the reported ten-qubit example. It assumes no free state-dependent quantum advice, oracle calls or postselection.
