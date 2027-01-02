# What the open stack supplies without learning a color basis

**Bounded Observer R570 · Conditional application to R566–R569**  
[Hand estimate](Hand.md) · [Counting theorem](Scale.md) · [Controllers](Control.md) · [Additional bands](GateBands.md) · [Reference protocol](../Draft-R569/Blank.md)

Here $q$ is the color dimension and $N=q^2$ the number of paired colors. Assume the whole unmarked open determinant with $b=3/4$ and the baseline sequence $\beta=q^{96}$ of [Cut](../Draft-R569/Cut.md), including the stated comparison estimates. Use the open midpoint state in its exterior representation. All probability claims below hold conditionally on the high-probability event in that analysis. They require access to this representation. The scalar weight alone does not force that access.

## 1. An exactly initialized part of the system

Identify a paired color with a matrix by vectorization. The normalized identity $\omega=I/\sqrt q$ is fixed by **every** paired door in its respective frames, for every tuple. Its orthogonal complement is also invariant. On this line the five spin tables sum to zero and each paired action is one. Consequently the two-site transfer has

```math
 B_0=\begin{pmatrix}5+b&-5\\-5&5+b\end{pmatrix}\otimes I_2,\qquad
 C_0=0,\qquad T_0=\mathrm{diag}(B_0^{-1},B_0).
```

The open boundary has both spin components of this line occupied in the lower hand at each site and none in the upper hand. Propagating by any real power of $T$ preserves that filled subspace exactly. The lower part remains full under every layer-time unitary. The midpoint state factors, up to a fixed fermionic ordering, into this pure occupation state and the rest. The same holds on site A alone. All gates discussed here preserve parity.

Thus a single spin choice on the identity line gives two modes containing exactly one particle, in the known lower mode. Rotations of that pair act as rotations of a clean qubit. The other spin gives a second qubit. Using them requires access to the line. Recognition by a controlled test on a supplied pair in [Mirror](../Draft-R569/Mirror.md) alone would not establish control of a mode in the exterior space. Section 3 and [Control](Control.md) give an alternative route independent of using these qubits first.

This is a boundary resource. Replacing the midpoint by a completely mixed state would remove it. The natural layer evolution preserves the occupied pattern on this line and by itself performs no gate sequence on the remaining modes conditioned on that occupation.

## 2. A larger supply on one site

Take all four internal components of site A. The four come from two spin values on each hand. The allowed rotations here act identically for every paired color. Both with and without the identity line the one-particle occupation has two high means and two low ones by [Hand](Hand.md). Order the lower hand first. Write $N'=N$ or $N-1$ accordingly. In unnormalized units,

```math
 H=\begin{pmatrix}h_+I_2&0\\0&h_-I_2\end{pmatrix}+E,\qquad
 h_+-h_-\ge N'/2,\qquad \|E\|_{\rm op}=o(1).
```

Deleting the identity line subtracts one from each high occupation and nothing from the low ones. The smallness of $E$ relative to $\sqrt{N'}$ matters. A bare asymptotic separation of eigenvalues would leave room for an unknown tilt.

For the converse in [Scale §4](Scale.md) we need a uniform lower bound on the fluctuations of all internal tests. Replace $C$ by the commuting filled-band block list in [Cut §2](../Draft-R569/Cut.md). The difference in the quadratic form of Scale (1) is $`o(N)\|X\|_F^2`$ by the normalized Frobenius bound on $C$ and the product rule. At coincidence the filled-band compression is $I_4/2$. In a fixed open neighborhood its spectrum is inside $[1/4,3/4]$ by continuity. A fixed positive fraction of the angle pairs lie there by convergence to Haar. Each contributes at least $`\|X\|_F^2/16`$ and all others contribute nonnegatively. Removing the identity line changes the total by at most a fixed multiple of $`\|X\|_F^2`$. This proves (1).

The algebra here is the full collective algebra on the retained modes. Its **clean quantum dimension and distinguishable orientation count**, in base-two logarithms at any fixed error strictly between zero and one half, are both

$$
 4\log_2 N+O(1)=8\log_2 q+O(1).
$$

The first is about a pure input factor available for use. The second concerns classical messages under one common collective measurement. They are alternative experiments. The same result holds if the two exact qubits are reserved and only the traceless colors are used.

## 3. A construction fixed before the draw

Use [Scale §2](Scale.md) with $h=(h_+,h_+,h_-,h_-)$. Even with $E\ne0$ the expectation of $A$ is at most $`16N'+\|E\|_F^2`$. For the sector label $\lambda$ put

$$
 k=\lambda_1+\lambda_2-m_1-m_2 .
$$

The cost sum in (2) of Scale equals $(h_+-h_-)k$. Thus except on a set of weight at most $17/K$, for fixed large $K$ and sufficiently large $q$, we have $k\le K$ and $\lambda_2-\lambda_3\ge N'/4$. The same reasoning permits $K\to\infty$ with $K=o(N')$. Neither of the two conditions to be tested uses an unknown mean.

Let $d_0=(\lambda_1-\lambda_2+1)(\lambda_3-\lambda_4+1)$. The four lowering operators crossing between hands commute with one another. Each decreases the high-hand occupation by one. Therefore the dimension with $k\le K$ is at most $d_0\binom{K+4}{4}$ by counting the four exponents. The four cross factors in the dimension formula have denominator product $2\cdot3\cdot1\cdot2=12$. On the retained sector they contribute at least $(N'/4)^4/12$. A guaranteed logical dimension is consequently

$$
 r=\left\lfloor\frac{(N'/4)^4}{12\binom{K+4}{4}}\right\rfloor
$$

for large size. Choose a fixed weight basis in each irreducible representation with the $k\le K$ vectors placed first. This defines the same logical interpretation for all tuples. In particular for $K=\lceil\log_2 q\rceil$ a site supplies $8\log_2 q-4\log_2\log_2 q-O(1)$ clean qubits at vanishing error. Smaller divergent $K$ give smaller asymptotic losses. The logical units are subspaces of the existing sample. They are not pure single orbitals.

For messages use a packing of rank-two projectors $P_x$ in $\mathbb C^4$, at spacing $C/\sqrt{N'}$. The volume estimate of Scale gives order $(N')^4$ elements at fixed $C$. Rotate the lower-hand plane onto the selected plane. Estimate the output mean by the sequential binned readout of Scale. Subtract its scalar part and normalize its Frobenius norm. Before the small bias this yields $P_x-I/2$ since that matrix has norm one. The initial signal has norm at least $N'/2$, and normalization changes its direction by at most twice the error divided by that norm. A sufficiently large fixed $C$ therefore gives the desired error without knowing either occupation. The reader, writer and message list can all be chosen independently of the color tuple.

## 4. Scope of the count

The lower bound for usable quantum memory is a statement about collective control in the irreducible sectors. The lower bound for distinguishable orientations needs only ordinary rotations and binned collective readout. The [control analysis](Control.md) separates these permissions. A calibrated number-preserving observer has [more access](Purity.md). A reader allowed extra spectral tests can use [several bands](GateBands.md). One cannot apply the upper bound for a smaller algebra to those observers. The count does not determine the geometry of ordinary space.
