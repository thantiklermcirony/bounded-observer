# What a phase reference buys at low temperature

**Daniel John Murray · R406 · 30 December 2026 · Written corollary**

[Full setting](Screen.md) · [Which calls matter](Marker.md) · [Test](coefficient.py) · [Transcript](coefficient.txt)

Keep the thermal tape with $n$ useful carriers, one retained register of dimension $D$ and $q=p/(1-p)$ as in [Screen, section 1](Screen.md). The output comparison measures the optimal entanglement fidelity $F$. No environment outside the tape and the register is available for decoding. The initial state has exactly the prescribed product marginal on the tape.

For a **fixed** register spectrum, let $J=\sum_r d_r d_{r-\Delta}$ be the number of ordered resonances one carrier gap apart, counting degeneracies. The optima below are over preparations. For fixed finite $n,D$ as $q\downarrow0$,
$$
 \max (F-\tfrac12)=\sqrt{m q}+O(q^{3/2}).
$$

| Preparation restriction | Value of $m$ |
| --- | --- |
| Stationary, specified spectrum | $\min(n,J)$ |
| Stationary, any spectrum of dimension $D$ | $\min(n,\lfloor D^2/4\rfloor)$ |
| Any preparation, dimension $D$ | $\min(n,D^2-1)$ |

For a qubit register and at least three useful carriers, the respective maximal stationary and unrestricted coefficients are $1$ and $\sqrt3$. At fixed $D$ and sufficiently large $n$, the ratio of the last two coefficients tends to two as $D$ increases with $n\ge D^2-1$. This concerns the **excess above one half**, in the specified order of limits. It is not a doubling of fidelity or a work valuation.

## Proof

Write $w_0=(1+q)^{-n}$, $w_1=q w_0$. The even and odd probabilities are $\pi_e=w_0+O(q^2)$ and $\pi_o=nq+O(q^2)$. The unrestricted parity bound supplies $m\le n$ at leading order. In the stationary case the sum $K$ in [Screen, section 3](Screen.md) is at most $Jq+D^2 q^3$, because every other contributing gap is at least three carrier gaps. This proves the first upper bound including the case $J=0$. The even/odd partition of resonant levels gives $J\le\lfloor D^2/4\rfloor$, attained at two adjacent levels split as evenly as possible.

For unrestricted preparation split the overlap of the **unnormalized** parity components with an arbitrary decoding unitary by the vacuum environment projector $Q$ in Screen, section 5. Cauchy–Schwarz gives the upper estimate
$$
 F-\tfrac12\le\sqrt{\pi_e (D^2-1) w_1}+
              \sqrt{(\pi_e-w_0)\pi_o}.
$$
The second term is $O(q^{3/2})$. This version also covers $D=1$. Together with the parity estimate it proves the last upper bound.

For the stationary lower bound select any $m=\min(n,J)>0$ of the resonant ordered pairs $(i,j)$ of register basis vectors, high then low. Let $l_i$ count those starting at $i$. Give each pair a distinct one-excitation word $x_{ij}$. In the purification use columns

```math
 u_{0^n}=\sum_{i:l_i>0}\sqrt{l_i/m}\,|i\rangle_R |i\rangle_E,
 \qquad u_{x_{ij}}=|j\rangle_R |i\rangle_E .
```

Give every remaining word a new orthogonal environment label and a definite register basis state. The columns are orthonormal since $i\ne j$ on every pair. For each environment label all participating amplitudes have one total energy, even if a middle level is used in two different roles. The cross block after tracing $E$ has orthogonal rows and disjoint columns, with singular values $l_i\sqrt{w_0w_1/m}$. Their sum is $\sqrt{m w_0 w_1}$.

For unrestricted preparation take $m=\min(n,D^2-1)>0$. Assign the vacuum and $m$ one-excitation words distinct maximally entangled columns on $R$ and a $D$-dimensional part of $E$. For example use the $D^2$ vectors

```math
 D^{-1/2}\sum_{i=0}^{D-1} e^{2\pi i b i/D}|(i+a)\bmod D\rangle_R|i\rangle_E
 \qquad(0\le a,b<D).
```

Use independent orthogonal environment labels for the remaining words. The vacuum and the normalized superposition of the selected single excitations have identical reduced states $I/D$ on this environment subspace. The accessible overlap criterion in Screen, section 1 therefore gives the same $\sqrt{m w_0 w_1}$. For $m=0$ a diagonal product preparation suffices for the lower bound zero. Since $\sqrt{w_0 w_1}=\sqrt q(1+q)^{-n}$, both leading bounds follow.

The freedom to select the preparation includes coherence between different total energies in the last row. An implementation would have to supply and characterize that resource. The result keeps the memory size and observed tape fixed while changing what the preparation apparatus can do.
