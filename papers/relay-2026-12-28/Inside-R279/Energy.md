# What one energy store can hide

[Overview](README.md) · [R278 experiment](Reader.md) · [Fifteen settings](Every.md) · [Optimum](Optimum.md) · [Other devices](Devices.md)

**Claim.** For the one-intervention experiment below, exact additive energy conservation leaves the R278 optimum unchanged. For repeated interventions, whether a hidden energy store is reused coherently can be detected in the joint record. The first claim concerns a restricted set of accessible outputs. An arbitrary Bell measurement on a stand-alone input cannot generally be performed exactly with a finite reference and a neutral pointer.

## 1 · A finite construction

Use integer energy units. All system input and output charges fall in $0,\ldots,D$. Include charged waste as part of the system whenever it can be used again. The battery has levels $0,\ldots,2D$, initially at $D$. Neutral blank registers, timed control and arbitrary unitaries inside a total-energy sector are available. This assumes considerable control. It does not supply a clock or prescribe an interaction Hamiltonian.

For any matrix $A$ between energy-labelled bases, make a copy in each total sector $D+t$, $0\le t\le D$,

$$
 |x,D+t-E_x\rangle\longmapsto
 \sum_y A_{yx}|y,D+t-F_y\rangle .
$$

Every indicated level exists. Write $\widetilde A$ for the resulting matrix set to zero off these central sectors. Multiplication and adjoint obey

```math
 \widetilde C\,\widetilde A=\widetilde{CA},\qquad
 (\widetilde A)^\dagger=\widetilde{A^\dagger}.
```

There is exactly one intermediate battery index per intermediate system index. The lifted identity projects onto the central sectors. An isometry stays isometric on them. For a physical implementation complete its columns to a unitary in each total sector, embedding the input and output spaces in a common finite space with blank ancillas as needed. The matrices set to zero outside the band in [Lean](Record.lean) represent the restriction before completion. This argument works for any finite sequence on the same bounded band. New charged inputs or growing charged waste can enlarge the required band.

The familiar sector embedding for energy-conserving circuits is prior work. Here the initial battery has a definite energy. We demand agreement only on particular data. [Chiribella, Yang and Renner, equations 11–15](https://arxiv.org/pdf/1908.10884#page=4)

For one operation let $A_\Delta$ collect entries raising the system by $\Delta$. Acting on the initial level yields an isometry with components $A_\Delta\otimes|D-\Delta\rangle$. Ignoring the battery gives the channel

$$
 \rho\longmapsto \sum_\Delta A_\Delta\rho A_\Delta^\dagger.
$$

Suppose the joint input including any spectators commutes with total energy. For any final effect commuting with total energy, each discarded term with $\Delta\ne\Delta'$ has zero trace against that effect. It connects different joint energy sectors. Thus the probabilities agree exactly with those for the ideal operation $A$. Pulling an invariant effect back through any covariant later channel preserves that property. The proof also covers every entry of a neutral record matrix by taking matrix units on that record.

For a sequence, using one unobserved store coherently gives the same statement for the entire product, with only the **net** shift distinguished. Fresh stores distinguish intermediate shifts too. Keeping a readable copy of a shift can have the same effect as replacing the store. A coherent record of a measurement *answer* is different from a record of energy transferred.

**Sharpness with a stated scope.** For a store initially at a fixed energy, a test family requiring all net shifts $-D,\ldots,D$ with nonzero probability on energy eigenstate inputs requires at least $2D+1$ distinct final energies in the aggregate work system. Conservation fixes one for each shift. The argument counts all helpers that may absorb energy. It does not force a single ladder when resources can change with the setting or establish minimality from invariant Bell scores alone.

## 2 · Applying the construction to the earlier reader

Use $B$ for the new qubit, $D$ now for the older qubit, $R$ for memory and $N$ for the decoder output. The energy orders in the computational basis are $B=(1,0)$ and $D=N=(0,1)$. This is an explicit choice of which levels comprise a physical pair. The standard mathematical target $\Phi=(|00\rangle+|11\rangle)/\sqrt2$ has one excitation on either $BD$ or $BN$. With equal energy order and that same formula, any stationary preparation would instead have $p=\Pr(\Phi_{BD})\le1/2$, because the relevant off-diagonal matrix element would vanish.

Fix $p$. Require the final $BN$ comparison to succeed with certainty on omission. Otherwise the earlier intervention on $BD$ is the lift of $A=\sum_j P_j\otimes|j\rangle$ for a complete Bell basis with projectors $P_j$. The earlier pointer and battery remain inaccessible to the decoder. Use one five-level store at level two. The output qubits are kept. The pointer can be read. For general inputs the actual instrument with the battery discarded is the shift-dephased version, so this model specifies which intervention is performed. The fifteen settings include all five possible shifts, as checked in [charged.py](charged.py).

**Upper bound.** Take any stationary preparation on $BDR$, any covariant decoder on $DR$ and the specified intervention. The previous trace identity gives exactly the same $p$, omission and intervened scores as in R278 with that preparation and decoder. This places the [R278 upper bound](Every.md) on every such implementation.

**Attainment.** Write $\Phi_i=(I\otimes\sigma_i)\Phi$ for the Pauli directions. Use the purification

```math
 \sqrt p\,\Phi\otimes|0_R\rangle
 +\sqrt{(1-p)/3}\sum_{i=X,Y,Z}\Phi_i\otimes |i_R\rangle .
```

Give the ordered memory vectors $(X+iY)/\sqrt2,0_R,Z,(X-iY)/\sqrt2$ energies $0,1,1,2$. Here $X,Y,Z$ in the memory are orthonormal kets. Expanding the Pauli pairs shows the entire preparation has energy two. Arbitrary rotations within the sector allow its preparation from a basis vector.

Up to a scalar, time translations act by conjugate qubit rotations on $B$, ordinary rotations on $D$ and the associated real rotation of the three memory labels. The [optimal decoder effect](Every.md) has the form $Q=SHS^\dagger+\sum_i T_iJT_i^\dagger+cP_2$. The columns of $S$ are invariant up to the common scalar, the $T_i$ transform by the same orthogonal rotation on $i$, and the remaining projector is invariant. Thus $Q$ commutes with total $BDR$ energy.

Factor $Q=\sum_\ell q_\ell q_\ell^\dagger$ inside its energy blocks. For a vector in block $j$ define $`(K_\ell)_{b,r}=\sqrt2\overline{(q_\ell)_{b,r}}`$ where $r$ labels $DR$. These matrices are complete by the partial trace condition in [Reader](Reader.md). Their nonzero entries obey $E_{DR}-E_N=j-1$. A waste register initially at one and finishing in mutually orthogonal labels of charge $j$ realizes this decoder isometrically. The decoder uses neither the earlier pointer nor its battery.

At $p=0.95$ the implemented waste multiplicities by sector $0,\ldots,4$ are $(0,1,2,1,0)$ in [the calculation](charged.txt). The net offsets are $0,1,1,2$, so the operation also fits in the original three two-level wires with one returned and two discarded. It attains the worst-case success **0.29832621**. The same symmetry argument extends to the positive-matrix reduction with imperfect omission. The check uses 425 settings and preparations, including all entries of the neutral pointer matrix with and without the final success effect.

**Different family without a work store.** Allow only complete rank-one projective bases respecting $BD$ energy. These resolve the two singleton sectors and choose any basis of the one-excitation doublet. This family includes the computational basis and is not the R278 Bell family. Its sharp guarantee is $1/2$ for every $p$. The computational measurement leaves a separable output across $B$ and the reader, giving the upper bound. Prepare $(|00\rangle u+|11\rangle v)/\sqrt2$ with unit neutral tags of real overlap $2p-1$. A decoder controlled by $D$ aligns them and returns $D$, passing perfectly on omission. Dephasing in any doublet basis is the equal mixture of identity and a sign reflection. The identity component supplies the lower bound. A preliminary assertion of equality for every basis failed. The correct result concerns the minimum. [Replay](history.txt)

## 3 · One repeat separates the devices

Start at $|01\rangle$ of energy two. In the ordinary Bell basis only the two signs of $(|01\rangle\pm|10\rangle)/\sqrt2$ occur. Read twice with separate neutral pointers. If the same store is reused coherently, multiplication of the lifted projectors makes unequal outcomes impossible. Replacing the battery by a fresh level-two battery leaves the two system energies incoherent within either first outcome. The second answer is then an independent fair coin.

| Store between readings | ++ | +− | −+ | −− |
|---|---:|---:|---:|---:|
| Same store and unchanged phase | 1/2 | 0 | 0 | 1/2 |
| Fresh store or complete energy dephasing | 1/4 | 1/4 | 1/4 | 1/4 |

More generally let the battery levels 2 and 4 imprint normalized environmental states of overlap $g$ between readings, including any relative phase. The same-answer amplitude adds their vectors and the opposite-answer amplitude subtracts them, with the two final energy components contributing equally. Explicitly each diagonal probability is $`(1+\mathrm{Re}\, g)/4`$ and each off-diagonal is $`(1-\mathrm{Re}\, g)/4`$. Thus

```math
 \Pr(\text{disagreement})=(1-\mathrm{Re}\,g)/2 .
```

A phase flip can give perfect disagreement. A 50% rate alone cannot distinguish a random phase, a quarter-cycle phase and a replaced battery. Compare a calibrated phase sweep, a reset and a dephasing control. Independently verify that a genuine early label has been written. A device can otherwise fake repetition by simply copying a bit. [Explicit history calculations](history.py) include 187 complex overlaps, rectangular gates and twelve-step products.

All numbers here describe the stipulated operations. They do not show that the same interventions are accessible on a physical emission trajectory. The next task is to test which of them a specified dynamics actually supplies.
