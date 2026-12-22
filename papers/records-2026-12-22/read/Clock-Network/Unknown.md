[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Network/Unknown.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What if nobody knows when to read the result?

[Guide](README.md) · [Stationary supplies](Reference.md) · [Path check](../../collection/Clock-Network/unknown.py) · [Results](../../collection/Clock-Network/unknown.txt) · [Earlier path construction](../Local-Clock/Trigger.md)

Take the two-quantum finite port experiment in [Reference §§1–5](Reference.md). Its source and receiver supplies can already be stationary and separable. But someone still ordered the exchanges and compared the signs. Here a mobile register orders them under one Hamiltonian. The terminal bit is informative even after averaging away the external time of observation. The entire averaged state commutes with the full Hamiltonian.

This result uses a local path graph with degenerate internal memory and the preconfigured mode ports of Reference. It does not turn their three-dimensional mode labels into a propagating gravitational field. The [radiation construction](Clock.md) is a different implementation. The costs and strengths of the two cannot be interchanged.

## 1. A reversible route

A single carrier holds the link port, a neutral sign bit and a neutral register for comparing outcomes. Positions along a path are $0,\ldots,62$. Each successive edge transports the same internal space. Put the first laboratory at the source end, the second four hops away, and use separate outward and return tracks. Additional idle positions wind away from the second laboratory. Only the forward-oriented edges below have gates $U_j$, applied from $j-1$ to $j$. The reverse direction applies $U_j^\dagger$. The local gates act only on the travelling system and the appropriate stationary laboratory.

| Edge | Operation |
|---:|---|
| 1 | Source sign controls the exchange of source supply and the empty link. |
| 4 | Receiver label controls the exchange with one of its two supply ports, or identity. |
| 8 | At the source, write the sign of the chosen contraction to the travelling memory by binary unitary dilation. |
| 12 | At the receiver, write its local sign, compare the two retained signs and write the chosen product convention to the output. |

All other edges apply the identity on registers. The sign on the return trip is used only for the final classical comparison. The internal state of the receiver before this comparison never interacts with the received sign. Choose the classical setting before launch, independently of the supplied states. Gates are block diagonal in the setting. Write the final answer reversibly to a ready bit, then swap it with the designated stationary output bit, which started in a fair mixture. Keep the displaced bit and all auxiliaries. The output before the last gate is exactly fair and the final probability is exactly that of Reference. No histories are discarded. There is no resetting when the walker reverses.

Let $H_0$ be the sum of the free port energies including the mobile link. At most two quanta with $k\le12$ give $0\le H_0\le24$ in units $1/\ell$. Work in the invariant sector of total number at most two. All four gates commute with $H_0$ by mode matching and neutral pointer energies. With $J>0$ use

```math
 H=H_0+J\left(2I-\sum_{j=1}^{62}
 [\,|j\rangle\langle j-1|\otimes U_j+
 |j-1\rangle\langle j|\otimes U_j^\dagger\,]\right).
```

The sum $H_0$ is the identity on the path coordinate. This is the single-carrier description of edges that hop into a vacant neighbour and update local registers. All gate dimensions, though very large, are finite. There is no additional pulsed drive.

Put $D_0=I$, $D_j=U_j\cdots U_1$. Conjugation by the position-diagonal $D$ with blocks $D_j$ reduces $H$ to $H_0$ plus the ordinary path operator. Each off-diagonal product $D_j^\dagger U_j D_{j-1}=I$ and $D^\dagger H_0D=H_0$. Thus $`0<H<24+4J`$ on the stated sector. At $J=1$ this gives a hard bound $28/\ell$ including the generator of motion, **excluding** rest energies and the construction of the modes. The path contribution has initial expectation $2J$. It supplies order. All register gates preserve the free port energy separately. This is different from the energy debit for displacement generation in the radiation model.

## 2. Exact stationary readout

Start at position zero with the commonly averaged preparation of Reference and fresh memories. At each time and position $j$, the register history is $D_j$ applied to the freely evolved input with the plain walker probability at $j$. This follows directly from the conjugation above. The observable after tracing path position gives
$$
 p(t)=1/2+w(t)(p_{\rm finished}-1/2),\qquad
 w(t)=\Pr(j\ge12).
$$
The same $w(t)$ applies to all settings and packet choices. The entries of the density matrix at different positions need not be zero.

For a path of $L$ sites the normalized eigenvectors have values $\sqrt{2/(L+1)}\sin(\pi n(j+1)/(L+1))$, $1\le n\le L$, with distinct kinetic energies $J[2-2\cos(\pi n/(L+1))]$. The infinite uniform time average removes all unequal path eigenvalues. Equivalently conjugate back from the dephased walker times the stationary register input. This is a stationary density matrix of the complete generator. Expanding the two squared sines into cosines and summing roots of unity gives
$$
 \bar p_j=\frac{1+\tfrac12\mathbf1_{j=0}+\tfrac12\mathbf1_{j=L-1}}{L+1}.
$$
At $L=63$ the finished weight is $1-12.5/64=103/128$. No postselection on a clock reading or agreement between two distant time labels is necessary.

This averaging has operational content. For a uniform observation time in any interval of duration $T$ the off-diagonal phases average to magnitudes at most $`2/(T\,\mathrm{gap})`$. Adjacent energy differences are at least $12J/(L+1)^2$, using $\sin x\ge 2x/\pi$ on $[0,\pi/2]$ and reflection for the high end. The sum of products of absolute input amplitudes is at most $L$ by Cauchy–Schwarz, and the final-position projector has norm one. Hence
$$
 |\mathbb E w(t)-103/128|\le 2L(L+1)^2/(12JT).
$$
Already $JT=10^7$ suffices for $\mathbb E w>0.8$ regardless of the interval origin. A highly concentrated distribution near launch or a recurrence can fail completely. The sense of unknown time here is explicit. The stationary ensemble comes from dephasing an initially localized launch. It is not a proof that an already stationary closed state starts evolving or prepares its own launch.

## 3. Consequences for observers

The completed four-setting test has probability above 0.513 for the calibrated centered model at half occupancy, against a separable ceiling 0.5. With common independent sampling of the reading time as above the mean exceeds 0.5104. Separable finished records retain the same ceiling. At offset 3 the completed probabilities are below 0.473 for T and above 0.555 for S. After averaging the two bounds become 0.4784 and 0.544. For the randomized angular test every centered bit mean, including the small residual, is multiplied by the same positive weight. The test still separates the specified patterns.

| Test after time averaging | Decision threshold | Sufficient independent trials |
|---|---:|---:|
| Entanglement, positive above | 0.505 | 110,000 |
| Offset 3, scalar above | 0.511 | 3,000 |
| Weighted angular test, sixth power below | 0.499735 | 42,000,000 |

The bounds in [unknown.py](../../collection/Clock-Network/unknown.py) use finite sums for the exponential in Hoeffding's bound and give one-sided errors below $1/200$. The script also diagonalizes the path and separately tests a full gated matrix with noncommuting two-dimensional gates at 51 times. The main result for the much larger port space is analytic.

The four-edge path is local in its graph coordinates and finite but has early analytic tails, as in [Trigger §4](../Local-Clock/Trigger.md). No exact light cone is asserted. The two-quantum supply restriction counts port excitations, not the additional walker. A common unobserved time and a scrambled **relative** source phase have sharply different consequences. The former leaves this test possible. The latter still destroys the source register entanglement by the argument of Reference §1. The distinction is visible in the output of an observer with access only to a single finite bit across repetitions.

### Optional internal completion flag

One extra degenerate output bit initially zero can be flipped on edge 12 along with the final write. Its reverse cancels the change. Conditional on observing this flag at one, the output probability is exactly the finished one for **any** observation-time distribution with positive completion probability independent of settings and input. This follows by the same block conjugation. The flag is accessible in the second laboratory. At zero acceptance no information can be recovered. The figures and trial counts above use all observations without this filter. For background on time-independent quantum walks implementing computations see [Childs](https://arxiv.org/abs/0806.1972).
