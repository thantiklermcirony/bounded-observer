[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Mixing.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which reservoir can actually reverse the pointer?

[Thermal prediction](Neutral.md) · [Signed reader](Signed.md) · [Cost of reset](Thermal.md) · [Calculation](../../collection/Inside-Cycles/mixing.py) · [Numerical and exact checks](../../collection/Inside-Cycles/mixing.txt)

At two colours and $g/(k_BT)=2\log 3$, the same three active modes can yield either sign. If only the active singlets and pointer contact the bath, an input in their two-placement space stays there. Its equilibrated reading is **$-4/5$**. Give the bath access to exchanges with the spectators as well, with four carriers and four conjugates in all, and a concrete reversible dynamics below gives **$+20/157$**. With two of each, it still gives **$-4/5$**.

This is a preparation result inside a specified neutral sector. It also gives a control experiment. Change which exchanges can occur during thermalization, leave the readout Hamiltonian unchanged, and compare the two equilibria. Adding spectators that remain completely isolated cannot produce the predicted reversal.

## 1. The apparatus and the three choices of contact

Use the [neutral space](Neutral.md#1-what-is-held-fixed) of $N$ labelled carriers and $N$ labelled conjugates, with common symmetry $U(n)$, $n,N\ge2$. Let $P_{i\bar j}$ be the singlet projector on carrier $i$ and conjugate $j$. Order the two lists so $A=P_{1\bar1}$ and $B=P_{2\bar1}$ are the original and crossed singlet tests. The physical active sites are the same as in the signed reader. The pointer is neutral.

```math
K=A+B-I,\quad H=gK\otimes Z,\quad
\rho=\frac{e^{-\beta H}}{\mathrm{Tr}\,e^{-\beta H}},\quad s=\beta g,\quad
m=\mathrm{Tr}\,\rho(S\otimes Z).
```

$S$ exchanges the first two carriers. The trace is restricted to the entire neutral space including the pointer. $g>0$ and $0\le\beta<\infty$. A pointer basis change replaces $Z$ by $X$ if desired. All other matter modes have zero bare Hamiltonian in this model. They may interact with a bath during preparation.

The following lists specify **system contact operators** $V$. Each has norm one. All include both pointer Pauli operators $X,Z$ as independent contacts.

| Contact list | Additional system operators | Converges from every neutral state? |
|---|---|---|
| Active only | $2A-I,2B-I$ | Only if the two placements already exhaust the sector and have multiplicity one |
| Two rows of like charges | Adjacent swaps within each row, $2(N-1)$ operators | Yes for $N\ge3$. No for $N=2$ |
| Two rows and one bridge | Same swaps and **one** reflection $2A-I$ | Yes for every $N\ge2$ |

Contacts act on labelled modes at one station. The result assumes the individual operators are addressable. A collective sum with one common fluctuating coefficient has a different commutant.

## 2. Finite energy-conserving collisions

Here is one exact channel, with no weak-coupling limit. It uses [thermal collisions](https://arxiv.org/abs/quant-ph/0110088) and resolves the transition energies of contact operators as in [Davies generators](https://arxiv.org/abs/1305.5591). The transition filters are an additional engineering assumption.

Write $\Pi_E$ for the spectral projections of $H$. For every contact take the lowering components

```math
F_\omega=\sum_{E'-E=\omega}\Pi_E V\Pi_{E'},\qquad
\omega/g\in\{0,2/n,1-1/n,1+1/n,2\}.
```

Use distinct nonnegative entries. This covers every possible energy difference because $K$ has eigenvalues among $\pm1/n,-1$. Keep the **sum** at each frequency, preserving degeneracies. Define $F_{-\omega}=F_\omega^\dagger$. Vanishing components correspond to idle attempts. No neutral-sector measurement is required. The spectral projectors can be formed on the full active triple and pointer, since $H$ acts there alone. Each filtered contact has support within that block and the sites touched by $V$. Contacts disjoint from the block have only zero frequency.

For a selected contact and nonnegative gap, bring a fresh neutral two-level system of Hamiltonian $\omega|1\rangle\langle1|$ in its Gibbs state $\tau_\omega$. Apply

$$
L=F_\omega\otimes|1\rangle\langle0|
+F_\omega^\dagger\otimes|0\rangle\langle1|,
\qquad U_\omega=e^{-i\theta L},\qquad 0<\theta\le\pi/2 .
$$

Discard the bath bit. At zero gap use a maximally mixed bit and the same formula. Each $L$ commutes with the combined bare energy because the two transitions cancel. It also commutes with the global colour action. Each $F_\omega$ is a contraction, since its input blocks and output blocks are separately orthogonal, so $`\|L\|\le1`$.

With probability one half do nothing. Otherwise choose uniformly among the $M$ contact–gap slots. Let $\Phi$ be the resulting Heisenberg map. We describe the interaction picture. Free evolution between collisions preserves the same equilibrium and commutes with the channel, so it does not affect the norm bound below.

**Detailed balance.** Every collision fixes $\rho$ in the Schrödinger picture because it preserves $\rho\otimes\tau_\omega$. In the inner product $`\langle O,Q\rangle_\rho=\mathrm{Tr}\,\rho O^\dagger Q`$, the adjoint channel uses $U_\omega^\dagger$ in place of $U_\omega$. Conjugating the bath alone by its Pauli $Z$ implements this change and leaves the input bath state and final trace unchanged. Thus $\Phi$ is self-adjoint in this inner product. It is a contraction by the unital Schwarz inequality and stationarity. The half-hold puts its spectrum in $[0,1]$.

The gap menu need not encode the answer. For $`n\in\{2,3,4\}`$ use the union of the three lists, nine slots per contact. For example, each filter has the operator formula

```math
F_\omega=\frac1{49}\sum_{j=0}^{48}e^{i\omega t_j}
e^{iHt_j} V e^{-iHt_j},\qquad t_j=\frac{2\pi\,12j}{49g}.
```

The signed gaps in units $g/12$ are integers from $-24$ to 24, so the discrete Fourier sum has no aliasing. This identity specifies the desired interaction. **A coherent sum of operators is not a random sequence of those gates.** Exact implementation of $L$, the gap scale, fresh thermal bits, random scheduling and switch control must be supplied. The model does not derive that hardware from swaps alone.

## 3. Exactly when a memory survives thermalization

For one slot $\Psi$ the Dirichlet form obeys

```math
\langle O,(I-\Psi)O\rangle_\rho
=\tfrac12\|[U_\omega,O\otimes I]\|_{\rho\otimes\tau_\omega}^2
\ge \tfrac12\sin^2\theta\,\|[L,O\otimes I]\|_{\rho\otimes\tau_\omega}^2.
```

The norm is the weighted Hilbert–Schmidt norm. The equality uses reversibility. To prove the inequality, simultaneously diagonalize $L$ and the joint Gibbs state. For $u,v\in[-1,1]$, the chord $|e^{-i\theta u}-e^{-i\theta v}|$ is at least $`\sin\theta\,|u-v|`$ by concavity of sine on $[0,\theta]$.

All weights are positive. The fixed observables are therefore exactly those commuting with all $F_\omega$ and their adjoints. In particular they commute with $V=\sum_{\omega\ {\rm signed}} F_\omega$ and with $[H,V]$. The pointer contacts force the observable to be $O_m\otimes I$. The commutator $[H,I\otimes X]$ then forces $[O_m,K]=0$. Conversely commuting with all contacts and $H$ suffices. This gives an exact test for all three lists.

**One bridge suffices.** Swaps generate both permutation groups. Conjugating $A$ gives every $P_{i\bar j}$. For any permutation $\pi$, the product $\prod_i P_{i,\overline{\pi(i)}}$ projects onto one normalized matching of all the carriers with their conjugates. It has rank one. Acting on the two sides with independent permutations gives every outer product of two matching vectors. These vectors span the entire neutral space. Indeed identifying the balanced tensor with an endomorphism of $V_{\rm col}^{\otimes N}$ turns the matchings into normalized permutation operators, which span the commutant by [Schur–Weyl duality](https://arxiv.org/pdf/math-ph/0402073#page=2). Linear dependencies for $N>n$ cause no problem. The outer products span the whole matrix algebra. Its commutant consists of scalars. The stationary state is unique and the lazy channel converges from every neutral state.

**The Hamiltonian itself can supply the bridge.** Without any singlet contact the fixed observable still commutes with $K$. By the two permutation groups it commutes with $P_{i\bar j}+P_{k\bar j}$ for any distinct $i,k$. For $N\ge3$ use a third carrier $l$. Adding the sums for $(i,k),(i,l)$ and subtracting the sum for $(k,l)$ isolates $2P_{i\bar j}$. The same full-algebra proof applies. For $N=2$ the two matching vectors are independent, the two row swaps agree on them, and $K=S/n$. The two swap sectors cannot mix. The fixed algebra has dimension two. The decoded pointer can still have the same thermal mean in both sectors, so that mean alone cannot prove equilibration.

**Active contacts alone fail.** Write $D=D_N$, $d=D_{N-1}$. On the $2d$-dimensional code the two noncommuting singlet projections generate the full two-placement algebra tensored with identity on multiplicity $d$. On the remaining $D-2d$ dimensions both vanish. Their joint kernel has no code vector. The fixed algebra therefore has dimension $d^2+(D-2d)^2$. At $n=2,N=4$ this is **41**. Starting inside the code, this bath thermalizes the placement and pointer there while preserving the multiplicity state. It cannot reach the complementary states that cause the sign change.

## 4. A finite guarantee and a sharper one for two colours

Here is a bound on attempted contacts, including idle attempts. It treats all coherences. Let $\Delta=E_{\max}-E_{\min}$ on the neutral system, $\rho_{\min}$ its least Gibbs eigenvalue, and $\mu$ the unweighted gap of the bare contact list,

```math
\tfrac12\sum_V\|[V,O]\|_2^2
\ge\mu\min_c\|O-cI\|_2^2.
```

For the bridge list the channel gap $\gamma$ satisfies

$$
\boxed{\gamma\ge\frac{\sin^2\theta}{4M} e^{-\beta\Delta}\mu.}
$$

**Proof.** Expanding the collision commutator gives the squared commutators with $F_\omega,F_{-\omega}$ weighted by the bath ground and excited probabilities. Each signed term receives at least $\tfrac12\min(1,e^{\beta\omega})$. At zero frequency the two bath probabilities add to one. Including the half-hold gives the bound

```math
\langle O,(I-\Phi)O\rangle_\rho
\ge \frac{\sin^2\theta}{8M}\sum_{V,\omega\ {\rm signed}}
\min(1,e^{\beta\omega})\|[F_\omega,O]\|_\rho^2 .
```

Split $O$ into energy differences $[H,O_\nu]=\nu O_\nu$. The map preserves each difference by energy conservation. For fixed $\nu$ the commutators with different $\omega$ are orthogonal and their unweighted squared norms sum to $`\|[V,O_\nu]\|_2^2`$ for each $V$. A nonzero commutator entry from column energy $E$ ends at $E+\nu-\omega$. Its weight before the factor $1/2$ above is

```math
\frac{\exp[-\beta\max(E,E-\omega)]}{\mathrm{Tr}\,\exp(-\beta H)}
\ge\frac{\exp[-\beta(E_{\max}+\max(0,-\nu))]}{\mathrm{Tr}\,\exp(-\beta H)} .
```

Meanwhile $O_\nu$ has input energies at least $E_{\min}+\max(0,-\nu)$. Its weighted variance is bounded above by the unweighted variance times the corresponding largest Gibbs weight. For $\nu=0$ take the unweighted best scalar in this upper bound. For other differences the mean vanishes. The ratio is at least $e^{-\beta\Delta}$ and the bare gap inequality completes the proof.

**All colour numbers.** A coarse but explicit lower bound on the bridge list is

$$
\mu\ge\frac{1}{(3N^2-2N)^2 n^N\sqrt{N!}}.
$$

To see this, put $m_0=N!$, $G=\sum_\pi |\pi\rangle\langle\pi|$ on the neutral space, writing $|\pi\rangle$ for a normalized matching. Its least eigenvalue is at least $\sqrt{m_0}/n^N$. Indeed the matching columns are vectorized permutation matrices divided by $n^{N/2}$. In a permutation-group irreducible block of size $f$ with multiplicity $r$, an orthonormal operator basis has entries repeated $r$ times with normalization $1/\sqrt r$. The matching coordinates are therefore the irreducible matrix entries times $\sqrt{r/n^N}$. Averaging products of entries over the group gives orthogonal rows of squared norm $m_0r/(f n^N)$ by matrix-element orthogonality. Here $r\ge1$ and $f^2\le m_0$.

Every $M_{\pi\sigma}=|\pi\rangle\langle\sigma|$ is a product of at most $l=3N^2-2N$ contractions from the adjacent swaps and $A$. Moving both endpoints to make projector $P_{i\bar i}$ and undoing costs at most $4(i-1)+1$ factors. The permutations on the two sides cost at most $N(N-1)$ more. Since $[A,O]=[2A-I,O]/2$, Leibniz and the triangle inequality give $`\|[M_{\pi\sigma},O]\|_2^2\le l^2\sum_{V\ {\rm matter}}\|[V,O]\|_2^2`$. Subtract $\mathrm{Tr}(GO)I/m_0$ from the matter observable before summing, so $\mathrm{Tr}(GO)=0$. The sum over all $\pi,\sigma$ on the left is then

```math
m_0\mathrm{Tr}\big[G(O^\dagger O+OO^\dagger)\big]
\ge 2m_0\lambda_{\min}(G)\|O\|_2^2 .
```

Combining the bounds proves the result on matter. The pointer's independent Pauli gap is 2, so taking the tensor product preserves this lower bound.

**Two colours.** At $n=2$ identify each conjugate with a spin half using the invariant alternating tensor. On the bridge $2A-I$ is minus a spin swap. The sign disappears under conjugation. Together with both rows this gives adjacent transpositions on a path of $2N$ spins. The matter Dirichlet operator is the sum of identity minus conjugation by the adjacent swaps. Its gap is at least $2(1-\cos(\pi/(2N)))$, the path case of the [interchange-process gap theorem](https://arxiv.org/abs/0906.1238).

For a direct argument, decompose the conjugation action into irreducible representations of the permutation group on $m$ sites. If restriction to $m-1$ sites has no invariant vector, discard the last positive edge and use induction. Otherwise the orbit of an invariant vector exhibits the irreducible as a quotient of the $m$-point permutation representation. In that representation the sum is the ordinary path Laplacian, with eigenvectors $\cos(\pi k(j-1/2)/m)$ for $k=0,\ldots,m-1$. Its first positive eigenvalue gives the bound and decreases with $m$. The only globally invariant matter operators are scalars by the bridge argument. The two pointer Pauli contacts have gap 2 and add independently. Thus the path lower bound holds for the combined $\mu$.

For every state $\sigma$ in the neutral sector and every observable of operator norm at most one,

$$
|\mathrm{Tr}[(\sigma-\rho)\Phi^k(O)]|
\le \rho_{\min}^{-1/2} e^{-k\gamma}.
$$

Center $O$ at its Gibbs mean. Its weighted norm is at most one and decays by the gap. Convert to unweighted Hilbert–Schmidt norm and use $`\|\sigma\|_2\le1`$.

### Example with a sign margin

Take $s=2\log 3$ with natural logarithm, $\theta=\pi/2$. For $N=2$ the entire neutral matter sector is the code. For $N=4$, $D=14$, $d=5$, and all four complementary states are swap-even. The complement's equilibrium probability is $82/157$, over half. The [thermal trace](Neutral.md) gives the exact readings below.

| $N$ | Gibbs reading | $\rho_{\min}$ | $\exp(-\beta\Delta)$ | Attempts for mean error below .02, five gaps | Same bound, common nine gaps |
|---:|---:|---:|---:|---:|---:|
| 2 | $-4/5$ | $1/20$ | $1/9$ | 9,000 | 16,200 |
| 4 | $20/157$ | $1/628$ | $1/81$ | 710,000 | 1,278,000 |

The [integer certificate](../../collection/Inside-Cycles/mixing.py) takes the path gap above 0.58 and 0.15 respectively. It uses $e^{2k\gamma}\ge(1+k\gamma/256)^{512}$ to check the stated errors with rational arithmetic. These are conservative upper bounds on preparation length. They exclude readout sampling error, hardware noise and the duration of each collision.

## 5. Independent finite calculation and experimental scope

Run **python -B mixing.py** with NumPy. The script forms the matching Gram matrix $`G_{\pi\sigma}=n^{\#\mathrm{cycles}(\pi^{-1}\sigma)-N}`$ and removes its null space. Each singlet projection either fixes a matching or reconnects two pairs with amplitude $1/n$. These rules build the neutral matrices without enumerating all colour configurations. The calculation exponentiates each finite collision by singular values, forms the actual channel on each energy-difference block, and checks weighted self-adjointness, the stationary vector and every fixed-space dimension for $n=2,3,4$ and $N=2,4$.

For the two-colour bridge channel with five gap slots per operator, the [floating-point gaps](../../collection/Inside-Cycles/mixing.txt) are approximately 0.003911 and 0.001820. They suggest 1,384 and 3,920 attempts respectively by the same norm criterion. These estimates do not replace the certified bounds. The script also reports Gibbs predictions for nonmixing contacts to show what those contacts can miss.

An initial product of $N$ singlets is already globally neutral and is in the code when it includes the original pair. Charge-preserving collisions cannot convert an arbitrary charged input into that sector. Preparation from an already neutral input, finite-rate mixing, and the availability of the filtered interactions are separate claims. The reservoir consumes fresh thermal resources and can erase incoming information. Its use belongs **before** an equilibrium measurement, never as a free reset of the [reusable source](Recovery.md). No laboratory realization or Lean proof of the collision dynamics is claimed.
