# A finite observer that compares two target energies

**R373 · Autonomous constructions by Codex research agent clock364 · Written proof and synthetic matrix checks**

[Python](autonomy.py) · [Output](autonomy.txt) · [Earlier guarded clocks](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/relay-2026-12-29/Draft-R362/Clock.md) · [Reversible trial reader](../Draft-R364/Reader.md)

An energy exchange can leave every total-energy reading unchanged. It can even leave both local mean energies unchanged. A memory recording the **difference between two readings on the same target** detects the exchange.

Below are two finite time-independent Hamiltonians. The first gives an exact conditional experiment at any successful inspection and allows a retry without resetting the data. It requires a link implementing a unitary gate. The second accepts an unknown Hermitian interaction directly at one clock position. For this model a finite interval of possible inspection times gives a quantitative test with every failed arrival counted. There are no timed changes of the Hamiltonian during either experiment.

## 1. The meter and the boundary

Let $E=\sum_i e_iP_i$ be a specified target energy with spectral projectors $P_i$, tensored with identity on any hidden apparatus. Set $\hbar=1$. For the circuit take integer energy labels $e_i$ in a common unit. Choose a cyclic meter of dimension $m=2(\max e_i-\min e_i)+1$ initially at zero and a controlled addition

$$L=\sum_i P_i\otimes X_m^{e_i},\qquad X_m|j\rangle=|j+1\bmod m\rangle.$$

The instructions are to subtract the initial label by $L^\dagger$, allow a process on target and apparatus, then add the final label by $L$. The residue gives the signed jump. For distinct energies with noninteger gaps, a larger finite meter can store a pair of level indices and use a lookup on the pair. Both designs require the target projections to be physically accessible. Identifying that boundary is a separate premise.

Use the normalized trace $\tau$ on the joint data of dimension $d$. From tracial input the mean squared jump for an intervening unitary $V$ is

```math
\sum_{ij}(e_j-e_i)^2\,\|P_j V P_i\|_{\rm F}^2/d
      =\tau([E,V]^\dagger[E,V]).
```

The formula follows by expanding the commutator into energy blocks. The clean meter supplies the initial correlation through a gate. No phase reference between input energies is needed. The same jump law with the corresponding input weights holds for an energy-diagonal preparation. A coherent superposition across different initial energies requires care if one wishes to preserve its phases.

In the examples a bare energy $H_b$ commutes with $E$ and the intervening operation. It remains present during the entire clock evolution. Its common final unitary factor does not affect the readings. This allows actual target energy to be exchanged with a physical resonant partner while the bare total is exactly conserved.

## 2. A completed trial at an unspecified time

Take six clock positions $0,\ldots,5$ and five successive link gates

$$G_1=L^\dagger,\quad G_2=V,\quad G_3=L,\quad G_4=G_5=I,$$

with the identity on unused factors implicit. Add to $H_b$ the static propagation Hamiltonian

$$
H_c=\omega\sum_{j=1}^5\sqrt{j(6-j)}
\big(|j\rangle\langle j-1|\otimes G_j+\text{adjoint}\big).
$$

Launch at zero. A coarse inspection asks whether the position is in $`\{3,4,5\}`$. If yes, read the meter. If no, the experiment is incomplete. Writing $A_j=G_j\cdots G_1$ and $A_0=I$, conjugation by the block diagonal prefixes $A_j$ turns the bare clock into $H_c$. In these coordinates the evolving state factors into clock and data. All three completed prefixes agree. Thus at **any** time with nonzero arrival probability the conditional score distribution is exactly the intended gate experiment. Arrival is independent of the input and the tested gate. With $s=\sin^2(\omega t)$ the completion probability is $10s^3(1-s)^2+5s^4(1-s)+s^5$.

**A failed attempt can be retried.** An ideal coarse negative result projects only the clock in the prefix coordinates. Neither the data nor meter need reinitialization. The same factorization therefore holds after any sequence of failed inspections, even when the next inspection depends on the previous failures. This requires leaving the data alone until success. The first successful read can disturb them.

There is also a uniform retry guarantee given modest timing control. For each attempt choose an independent uniform delay among $`t_*+j\pi/(6\omega)`$, $0\le j<6$, with any common nonnegative offset chosen before that draw. The bare clock is the symmetric restriction of $\omega\sum_{i=1}^5 X_i$ and has six simple equally spaced eigenvalues. Averaging over these delays removes all coherences in the clock energy basis. Every eigenvector has definite reflection parity, so its weight in the last three positions is exactly one half. The chance of remaining incomplete after $k$ attempts is **$2^{-k}$**, even for a clock disturbed by earlier negative results. The same holds for a uniform delay over a full probability period. A fixed sequence of inspections locked to revivals can fail forever. The retry guarantee charges random inspection timing as an extra resource.

## 3. An unknown interaction at the central position

A gate already placed on a clock link can hide the hard work of generating $V$. Consider instead only three positions with a fixed Hermitian operator $D$ on the data, potentially unknown. In addition to $H_b$ use

$$
K=g\big(|1\rangle\langle0|\otimes L^\dagger+
          |2\rangle\langle1|\otimes L+\text{adjoints}\big)
   +|1\rangle\langle1|\otimes D,\qquad g>0 .
$$

The resource required is position-dependent contact with $D$, with $[D,H_b]=0$. The measurement is the signed meter only when position two is reached. Give **zero numerical weight** to incomplete events in the *unconditional second moment* and separately retain the incomplete count. Unlike the gate experiment, arrival here can depend on the interaction and the data.

Conjugate the chain with identity hopping gates and the same central $D$ by the block diagonal unitary with blocks $L,I,L$. This inserts the two meter gates and leaves the central interaction unchanged. The transfer amplitude from zero to two is $L f_t(D)L^\dagger$, apart from the harmless bare factor, where

```math
C_x=\begin{pmatrix}0&g&0\\g&x&g\\0&g&0\end{pmatrix},\quad
\omega_x=\sqrt{2g^2+x^2/4},\quad
f_t(x)=\langle2|e^{-it C_x}|0\rangle
=\tfrac12\left[e^{-ixt/2}\left(\cos\omega_xt+
   \frac{ix}{2\omega_x}\sin\omega_xt\right)-1\right].
```

Splitting the two ends into symmetric and antisymmetric combinations gives this expression. In particular the raw second moment is

$$M(t)=\tau\left([E,f_t(D)]^\dagger[E,f_t(D)]\right).$$

### A finite interval with no undetectable noncommuting interaction

Assume $`\|D\|\le\Lambda`$, $`0<t_-\le t\le t_+`$, $\Omega=\sqrt{2g^2+\Lambda^2/4}$, $\Omega t_+<\pi$ and $\Lambda t_+<\pi$. Write $C^2=\tau([E,D]^\dagger[E,D])$. Then

$$
\boxed{a^2 C^2\le M(t)\le(g^2 t^3/6)^2 C^2,\quad
a=\frac{g^2\cos(\Lambda t_+/2)}{2\Omega^3}
\big[\sin(\Omega t_-)-\Omega t_-\cos(\Omega t_-)\big]>0.}
$$

Indeed differentiating the propagator in $x$ inserts the middle projector at an intermediate time. Both end-to-middle matrix elements over duration $s$ equal $-ig e^{-ixs/2}\sin(\omega_xs)/\omega_x$. Thus

```math
 f'_t(x)=i g^2e^{-ixt/2}\int_0^t
 \frac{\sin(\omega_xs)\sin(\omega_x(t-s))}{\omega_x^2}\,ds.
```

Its magnitude is at most $g^2t^3/6$. Its imaginary part is at least $a$ because $\sin z/z$ is positive and decreasing on $(0,\pi)$, and the integral with $\omega_x$ replaced by $\Omega$ equals $(\sin\Omega t-\Omega t\cos\Omega t)/(2\Omega^3)$, increasing on the stated interval. Integrate along a real interval between any two eigenvalues of $D$. The resulting divided difference lies between these two bounds in magnitude. In a $D$ eigenbasis each commutator entry acquires exactly that factor. This proves the estimate, including degeneracies.

Consequently an exactly zero raw second moment throughout this timing window is equivalent to $[E,D]=0$. A single exact mean at any one unknown time inside the window also suffices. The bound survives mixtures of inspection times independent of the data. It requires neither a precomputed $e^{-itD}$ link nor an exact switching time. It does require a specified norm bound, clock hopping rate, tracial launch and a suitable inspection window. A finite sample with no jumps does not establish an exact zero.

## 4. A resonant exchange that a total-energy test misses

Take $E=n_S$ on a target qubit, $H_b=n_S+n_A$ with an apparatus qubit of the same gap, and $g=1$. Use either the SWAP operator or $Z_S Z_A$ for $D$. Both commute with $H_b$ and square to identity. A global energy meter reports no change in either example. With the local target meter the static SWAP example has $C^2=1/2$ and the phase example has $C^2=0$. A phase interaction can still alter the target's coherences. Energy conservation alone cannot identify a common clock rate.

| Center interaction and launch at $t=1.7$ | Down one | No change | Up one | Incomplete |
|---|---:|---:|---:|---:|
| SWAP, tracial | .034809 | .565349 | .034809 | .365032 |
| SWAP, target excited with probability $1/4$ | .017405 | .565349 | .052214 | .365032 |
| Joint phase, tracial | 0 | .634968 | 0 | .365032 |

The colder target has Gibbs inverse temperature $\log 3$ in these energy units, with a tracial partner. The tracial run has no mean energy change despite real jumps. For any unknown inspection time between 1.5 and 1.9 the bound gives SWAP jump probability at least .017832. Each jump has magnitude one, so 256 independent fresh launches give at least 99 percent chance of seeing a jump. A jump is impossible for the phase control under the ideal assumptions.

**An alias and its removal.** At $t=\pi$ both examples finish with probability $4/9$ and neither records a jump. For either involution $D$, $`f_t(D)=\mathrm{Re}\,f_t(1)I+i\mathrm{Im}\,f_t(1)D`$ and $f_t(1)=e^{-2it}/6+e^{it}/3-1/2$. Five equally spaced inspection phases over $2\pi$, with any unknown common offset, average the completion probability to $7/18$ and the raw second moment to $(5/72)C^2$. These are finite Fourier averages of degree at most four. This is an alternative to the interval promise under the extra spectral assumption. Each phase uses a fresh launch.

### A fixed-count version

Put two hard-core particles on five sites numbered 0 through 4. Let $E=\sum_i i n_i-n_1n_2$ and add one battery qubit. Exchange occupancy from site 0 to 1 and back. If site 2 is occupied that hop costs zero and leaves the battery alone. Otherwise require the battery to lose or gain the matching one unit. Take amplitude one on the allowed pairs. The 20-dimensional data operator $D$ is a sum of disjoint swaps with zeros elsewhere. It commutes with the full target energy plus battery energy. Four ordered transitions change the actual target energy, giving $C^2=4/20$. A meter ignoring the binding term counts eight and gives $8/20$. This example assumes the neighbour-conditioned contact. It is not a generic two-body hopping interaction.

## 5. Physical accounting

* In the two-qubit examples the three signed results fit in one clean three-level meter. A separate incomplete result is identified by the clock. The gate and static-center versions use 72 and 36 joint levels. For tracial data, clean meter and launch position require $\log_2 18$ and $\log_2 9$ bits of initial entropy deficit respectively. The colder target adds $1-h_2(1/4)$ bits. A general energy spacing may require a substantially larger meter.
* The norm of the six-position propagation Hamiltonian is $5\omega$ and the time of first certain completion is $\pi/(2\omega)$. For the static-center example the additional generator has norm at most $(\sqrt{\Lambda^2+8g^2}+\Lambda)/2$ by its spectral decomposition, equal to two in the example. These bounds exclude $H_b$. A common scalar offset can make the generators positive. The initially localized clock is a prepared superposition in its energy basis.
* These are ordered, nearest-position hops in the clock coordinate. Tagging a general interacting spectrum can require nonlocal control over the target. The joint Hamiltonians include controlled operations on several factors. A sealed apparatus allowing only free, unconditional evolution need not supply these interactions. The trusted meter, inspection, storage of the returned result and preparation of fresh trials remain operational assumptions. A successful trial is not reset for free by the failed-inspection argument.

Run **python -B autonomy.py** with NumPy. The [checks](autonomy.txt) compare full matrix evolution with the compressed transfer function, verify the six-phase retry rule through ten attempts, test the five-phase averages and evaluate the finite window on the two-qubit and fixed-count examples. These are model calculations without hardware or Lean verification.
