# A two-rail reference that survives every reading

**R79 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research**

[Run the model](check.py) · [Results](results.txt) · [Lean](Relational.lean) · [Compiler log](Lean-log.txt)

A meter can keep its sense of which way a phase turns, unchanged and independent of its answers, through any preassigned finite number of measurements. A single excitation shared by two equal-energy rails suffices. The device still needs a prepared clock, a tape of blank cells and specific couplings. It will eventually undo its own records if left untouched.

**The cost depends on what a second observer may check.** Suppose the hardware operates by real isometries in the rail basis and the apparatus starts with one pure phase reference $p$. Measure its overlap with its complex conjugate by $z=|\langle p|\bar p\rangle|$. A real state up to phase has $z=1$. Orthogonal orientations have $z=0$. The largest permissible overlap quantifies how little orientation the device can start with.

| Required externally calibrated operation | Largest initial $z$ for one use | For three independent uses |
|---|---:|---:|
| Return the four final probabilities | 0.816496581 | 0.544331054 |
| Also implement the specified four physical routes and isolated copy | 0.748673049 | 0.419639730 |
| Return the original pure reference unchanged for reuse | 0 | 0 |

The first two rows are attained, with the reference spent at the end. The $n$-use entry is the one-use number to power $n$ for the block tasks in section 4. The last row is attained with a reusable reference. These are exact model statements for ideal responses. They depend on the internal symmetry constraint and, in the second row, the physical route specification. The simulated results are not observations of a laboratory device.

## 1. Give the instrument a physical body

Encode a qubit by one excitation in $(|10\rangle,|01\rangle)$ of two modes with equal bare energy. Inside this sector all Pauli axes have the same bare energy. The complex phase between the rails refers to their calibrated couplings. No coherence between different bare energies is needed. A [signal with a physical energy splitting](../Block/README.md) faces an additional constraint. Transferring such an arbitrary input into our degenerate encoding would itself require accounting for the missing energy and coherence.

Use R78's four routes. Write $q=1/\sqrt3$ and assign each group $g=\pm1$ two paths indexed by $j=0,1$. The constants below are rounded from the interval certificates of the [R78 isolated-memory follow-up](../Memory/README.md).

$$
u=0.67806433684426926\ldots,\quad t=3.6120218933171794\ldots,\quad
\eta=0.07580169028808961\ldots .
$$

The paths have settings $z_{g0}=gu,\ z_{g1}=-gt$ and weights $p_{g0}=(1-\eta)/2,\ p_{g1}=\eta/2$. Write

$$
 M_{gj}=\sqrt{p_{gj}/\cosh z_{gj}}\exp[(1+i)z_{gj} Z/2].
$$

Their squared effects sum to identity by reflection. The flag records $(g,j)$ and the remote memory receives $g$ only. On uniformly mixed signal input it guesses $gu$ with success $1-\eta$. On phase trials the meter first reads a sign $s$ from its flag, then $r$ from the signal's $X$ basis. The target probabilities come from the effects

$$
 E_{sr}=[I+q(sZ+rX+srY)]/4.
$$

Here $Z$ is diagonal, $X$ exchanges rails and $Y=-iZX$. Each response is a difference of expectations divided by two. In particular the response $b$ of $sr$ to opposite $Y$ inputs is $q$.

### The actual tape

One trial uses six rail pairs $Q,G,D,M,S,R$ and one read-only mode bit. $Q$ receives the signal. The other five start in logical zero. All operations below are completed to unitaries. The two modes share the same first two operations.

1. Controlled on $Q=b$, load $G,D$ with the four amplitudes $M_{gj}(b)$, the diagonal entries. The first column is normalized. Complete it by orthogonalization.
2. Copy $G$ into $M$ by controlled XOR. This is the only link to the second observer. No later forward gate addresses $M$.
3. In phase mode rotate $D$ within each $G$ block by the matrix $U_g$ given below. In history mode leave the flag alone.
4. In phase mode apply the Hadamard on $Q$. In history mode leave it alone.
5. Copy $D$ into $S$.
6. Copy $Q$ into $R$.

In phase mode $S,R$ give $s,r$. In history mode the first reader checks $G,D$ against the second reader's guess from $M$ alone. The extra $Z$ copy in history mode is ignored. Mode bits may be independently randomized before launch. They have no influence on the common coupling. Choosing in advance does not establish isolation in an untrusted apparatus. Tests must check for leakage.

There is a direct lower bound on retention. For maximally mixed signals, all $4^n$ strings of phase outcomes have positive probability, so perfectly distinguishable notebooks need dimension at least $4^n$. Retaining the $n$ remote group bits too requires at least $8^n$ joint labels since each $w_{gs}$ below is positive. The five blank cells per use in this implementation include work space. No optimality for that count is assumed.

For the rotation let $A_g$ have the two diagonal vectors of $M_{gj}$ as columns. Define $\chi_s$ by $\chi_s\chi_s^\dagger=[I+q(X+sZ-sY)]/2$ with positive first component. The R78 contact equations give

$$
 A_g A_g^\dagger=\sum_s w_{gs}\chi_s\chi_s^\dagger,\qquad
 w_{gs}=(1+s g m/q)/2,\quad
 m=(1-\eta)\tanh u-\eta\tanh t.
$$

Indeed the three Bloch components are $q,-gm,gm$. This uses $(1-\eta)x(u)+\eta x(t)=q$ for $x(z)=\cos z/\cosh z$ and $(1-\eta)d(u)=\eta d(t)$ for $d(z)=(\sinh z-\sin z)/\cosh z$. Set $B_g$ to have columns $\sqrt{w_{gs}}\chi_s$. Since the two paths have different log scales, $A_g$ is invertible. Thus $U_g=(A_g^{-1}B_g)^T$ is unitary. Its rows coherently combine the two paths. The remaining $X$ test produces the full four effects.

## 2. Reuse the orientation

Fix the real matrix $`J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)`$ and the rail state $p=(1,-i)^T/\sqrt2$. Then $Jp=ip$. Replace every circuit gate $U$ by

$$
 \mathcal R(U)=\Re U\otimes I+\Im U\otimes J .
$$

This real orthogonal transformation implements $U$ on a signal with reference $p$ and $\bar U$ with $\bar p$. The respective reference factors out exactly, even for entangled inputs and at every prefix. The same physical pair can serve all trials. A real Hamiltonian conserving bare energy follows in section 5. The prepared $p$ supplies an internal orientation. A real circuit cannot prepare $p$ deterministically from real inputs alone.

### When all probes come from inside

Start that rail in $I/2$, a mixture of the two orientations. Add a preparation gate controlled by a basis program to transform a blank $Q$ into the intended probe. For example use $\mathrm{diag}(1,i)$ after the Hadamard for $+Y$. The same orientation controls the preparation and measurement. In the other branch the entire circuit is conjugated. Since all initial data cells are real and every report is read in a real basis, **the entire classical notebook distribution is identical**. This argument also covers controls conditioned on earlier classical labels. After reading the notebook the orientation has its initial mixture and is independent of those classical reports. Unread quantum work cells can still carry correlations with the orientation. This construction shares the rail across the laboratory.

Send two independent, externally oriented $+Y$ probes instead. Write $L_i=s_i r_i$. With a shared, unknown, equally likely orientation, each $L_i$ has zero mean but

$$
 \mathbb E[L_1L_2]=q^2=1/3 .
$$

Conditioning on the sign gives two means both $q$ or both $-q$. Independently resampling that sign gives the same one-trial statistics and zero product mean. This distinguishes a reference that survives the first use from fresh random signs under the stated independence assumptions. A separate correlated source of drift could also make a product signal.

### A precise limit on real hardware

For any real symmetric static Hamiltonian, real initial apparatus density and real pointer effects, conjugating a $+Y$ input and reversing time gives the same probabilities. A time-symmetric average therefore gives $b=0$ on externally fixed probes. This covers dephasing by a full period in the clock below. A real Hamiltonian alone does not force a real propagator at a chosen positive time. A supplied sampling time can be a resource.

The overlap theorems below assume **real isometries at the circuit cuts**. This is stronger than requiring a real symmetric Hamiltonian. Section 5 realizes those isometries up to common clock phases and states the completion probability separately.

## 3. The cheapest terminal instrument

Assume a real isometry on the signal and apparatus, followed by reading real registers. All initial equipment except the pure program $p$ is real. Take its phase so that $\langle p|\bar p\rangle=z\ge0$. Conjugating the program conjugates the effects. For the same external $+Y$ input, the two probabilities on $(s,r)$ are $(1\pm srq)/4$. The initial overlap is conserved before reading the records. Splitting over the four orthogonal outputs and applying Cauchy–Schwarz within each gives

$$
 z\le\sum_{s,r}\sqrt{P_{sr}^{+}P_{sr}^{-}}=\sqrt{1-q^2}=d_0 .
$$

For $n$ independent target effects use the $n$-fold product probe to obtain $z\le d_0^n$. If the original pure reference must factor out unchanged, the right side already for one trial is $z d_0$, forcing $z=0$.

For attainment define $a=(1+q)/2,\ b_0=(1-q)/2$ and $c_+=(a-i b_0)/d_0,\ c_-=(b_0+i a)/d_0$. Use the isometry with four rows

$$
 V_{sr}=e^{-i\arg(c_s)/2}
  \left(\sqrt{(1+s q)/2},\ r e^{-is\pi/4}\sqrt{(1-s q)/2}\right)/\sqrt2 .
$$

Each row gives $E_{sr}$ and direct multiplication gives $V^\dagger\bar V=d_0 I$. The real implementation in section 4 then attains the bound. This instrument need only produce the final effects.

## 4. Why reproducing the physical routes costs more

**Scope of the exact bound.** Require the actual four filters in section 1, up to scalar phases. The history labels $(g,j)$ are orthogonal in a real basis, with the real remote group label $g$ copied before the mode choice. An additional residual apparatus state can depend on the history. The phase readout acts only on the flag and apparatus, leaving the remote copy and signal alone, then uses the specified real $X$ test. Include all discarded degrees in the real isometries. For a block of $n$ require the product filters and copied groups at a common intermediate cut, then the product terminal effects. The proof allows collective flag processing after this cut. The result does not apply to arbitrary adaptive instruments lacking this intermediate structure.

Write $v_{gj}$ for the two entries of $M_{gj}$. In the positive program branch, represent each history by a normalized apparatus vector $f_{gj}$ including its label. Its coefficient on input $b$ is $M_{gj}(b)$. The opposite branch uses $\bar f_{gj}$ and conjugate coefficients. Because the labels are real, the cross Gram matrix $\langle f_{gj}|\bar f_{gk}\rangle$ is diagonal in $j,k$.

Fix $g$. After flag processing call the vectors for each recorded $s$ and signal input $b$ the two columns of a map. The final $r=+$ effect sums their positive Gram matrices over $g$, divided by two. That effect has rank one. Every positive summand must therefore have the same support. Thus the vector for $s,b$ is $\chi_s(b)$ times a single residual vector depending on $g,s$. Isometry preserves the input Gram matrix within $g$, forcing the norms of these residual vectors to be $\sqrt{w_{gs}}$ by the unique two-state decomposition in section 1. Writing the normalized output vectors as $h_{gs}$, the action on $f_{gj}$ must be

```math
 f_{gj}\longmapsto \sum_s (U_g)_{sj}h_{gs}.
```

This follows by inverting $A_g$. The real $s$ labels again make the cross Gram matrix diagonal. Reality of the processing consequently requires

```math
 \mathrm{diag}\,\langle f_{gj}|\bar f_{gj}\rangle
 =U_g^\dagger \mathrm{diag}\,\langle h_{gs}|\bar h_{gs}\rangle\,\bar U_g .
```

Every entry of these two-dimensional $U_g$ is nonzero. For instance the first-row ratio in the positive group is

$$
 R=-\det(v_{+0},\chi_+)/\det(v_{+1},\chi_+),
 \qquad R\simeq -0.15725279+0.07295354 i .
$$

Take $\delta_0=0,\ \delta_1=\arg R$. Removing column phases $\delta_j$ makes the first row real up to one phase, and orthogonality does the same for the second. Group reflection exchanges the rows up to phases since $A_-=X A_+$ and $X\chi_s$ is proportional to $\chi_{-s}$. Hence

$$
 U_g=\mathrm{diag}(e^{i\phi_{gs}})\ O_g\ \mathrm{diag}(e^{i\delta_j})
$$

with $O_g$ real orthogonal for the same $\delta_j$ in both groups. The cross Gram equation now asks for a diagonal matrix that stays diagonal in a basis related by $O_g$. Multiplying through by $O_g$ equates each row and column diagonal entry wherever $`(O_g)_{sj}\ne0`$. Thus every entry is the same scalar and

$$
 \langle f_{gj}|\bar f_{gj}\rangle=c_g e^{-2i\delta_j},\qquad |c_g|\le1.
$$

Take the normalized trace of the input cross Gram matrix $zI$ at the route cut. Group reflection makes the following $C$ independent of $g$.

$$
 C=\tfrac12\sum_{j=0,1} e^{-2i\delta_j}
       \mathrm{Tr}(M_{gj}^\dagger\bar M_{gj}),\qquad
 z=C(c_++c_-),\qquad
 \boxed{z\le 2|C|=\rho=0.74867304921614945395\ldots}.
$$

The [interval calculation](check.py) uses $\bar R/R$ directly. For the block task, the all-positive final $X$ string still gives a rank-one effect for each sign string. The product $\chi_s$ form a basis, so the corresponding projectors remain linearly independent. The Gram argument uses tensor products of the same $U_g$. Every entry of the tensor of $O_g$ is nonzero. Each group string contributes at most $|C|^n$ to the normalized trace, giving $z\le\rho^n$.

### Attainment with one rail pair

Rephase each filter by $e^{i(\delta_j+\arg C/2)}$. This leaves all path effects unchanged. The readout can now use $O_g$, because the remaining per-sign phases cancel in probabilities. Call the resulting isometry to the signal and path labels $V$. Reflection equates the two diagonal entries of $V^\dagger\bar V$ and its off-diagonal entries vanish. The trace gives $V^\dagger\bar V=\rho I$. The copy of $g$ is a real operation.

For either task put $d=\rho$ or $d=d_0$ as appropriate. With $k$ trials left, prepare or retain

$$
 p_k=\left(\sqrt{(1+d^k)/2},-i\sqrt{(1-d^k)/2}\right)^T .
$$

There is one real isometry realizing both maps for every signal $\psi$,

$$
 p_k\otimes\psi\mapsto p_{k-1}\otimes V\psi,\qquad
 \bar p_k\otimes\psi\mapsto \bar p_{k-1}\otimes\bar V\psi.
$$

Indeed the cross Gram matrix of the right sides is $d^{k-1}V^\dagger\bar V=d^k I$, exactly that of the inputs. The conjugate input pairs span the program and signal space for $k\ge1$. The isometry commutes with conjugation on a basis, so it is real and admits a real orthogonal completion using blank cells. The remaining reference factors out. Applying this in sequence spends the initial overlap budget exactly, ending at the real $p_0$. For the block route task perform all path loads and copies before the flag rotations. This schedule implements every requested history or phase mode. The coupling depends on $k$ and can be prewired into the clock edges. The fully oriented reusable program in section 2 uses identical gates each trial.

This second row distinguishes an implementation from its statistics. For example a pure program with $z=0.78$ can supply the one-shot terminal measurement by spending more orientation than its minimum. To see this, replace $V$ by $V\otimes a$ with a normalized auxiliary vector satisfying $\langle a|\bar a\rangle=0.78/d_0$. The same program fails for the specified four routes. The gap does not exclude other hidden realizations of those probabilities.

## 5. One static Hamiltonian, with the clock counted

Let $m_c=6n$ work steps for $n$ external signals and pad to $L\ge m_c$ with identity steps. For internal probes add one preparation step per signal and use $m_c=7n$. The register for each trial has the six rail pairs above and a read-only mode pair. Internal preparation can use three more read-only pairs for the six basis states. A single extra orientation pair serves the whole tape. A clock is one excitation in $L+1$ positions, initially localized at 0. All modes have the same bare gap. At fixed program the real orthogonal gates are $B_j$ on the data and reference, including any idle steps. With $\hbar=1$ take

$$
 H_{\rm hop}=\lambda\sum_{j=0}^{L-1}\sqrt{(j+1)(L-j)}
 \left(|j+1\rangle\langle j|\otimes B_j+
 |j\rangle\langle j+1|\otimes B_j^T\right).
$$

The complete Hamiltonian is the sum with the bare energy, block diagonal on program bits. It is real symmetric under spinless time reversal by conjugation and commutes with bare excitation number. For external probes the encoded assembly has $7n+2$ excitations. Internal preparation as counted above uses $10n+2$. These are supplied populations. A localized clock has variance $\lambda^2 L$ in $H_{\rm hop}$ at launch. This state is not stationary under the full Hamiltonian. The setup assumes engineered, sometimes many-body couplings, a low-entropy start and the ability to read occupations. It does not derive these ingredients from observer axioms.

Let $W_0=I,\ W_{j+1}=B_j W_j$. Conjugating the plain hopping chain by $\sum_j |j\rangle\langle j|\otimes W_j$ gives this Hamiltonian up to the constant bare energy. The plain chain is $\lambda\sum_{i=1}^{L}X_i$ on the symmetric subspace of $L$ auxiliary spins, in the basis with $j$ excitations. Expanding the product evolution gives amplitudes

$$
 a_j(t)=\sqrt{\binom Lj}\cos^{L-j}(\lambda t)(-i\sin(\lambda t))^j .
$$

At clock site $j$ the data have undergone exactly $W_j$. Occupation probabilities are independent of all inputs, modes and histories. The state reaches $L$ with unit probability at $T=\pi/(2\lambda)$ and returns to the initial state up to phase at $2T$ without intervention. At fixed maximum edge strength the time to cross grows with $L$.

### Reading without a synchronized external pulse

Read one clock position and the notebooks. Report every early launch as unfinished. For any age distribution independent of the apparatus data, conditional on $j\ge m_c$ the complete answer is exact. Under uniform sampling over a return period, equivalent to averaging this initial state over the evolution, the ready probability is

$$
 P(j\ge m_c)=4^{-L}\sum_{j=m_c}^L
 \binom{2j}{j}\binom{2(L-j)}{L-j}.
$$

This follows by integrating $|a_j(t)|^2$. The average is a specified sampling model. The ready projector does not commute with the total Hamiltonian. The model grants an occupation read at an unspecified age. It does not provide a wholly stationary writer and reader that operate without an initial condition. At a precisely selected transfer time all launches finish. Unknown-age experiments must keep the unfinished outcome.

| Work steps | Clock edges | Uniform-age ready fraction | Largest miss in $[T/2,3T/2]$ |
|---:|---:|---:|---:|
| 6 | 24 | 0.6779093 | 0.00330538 |
| 12 | 48 | 0.6723493 | 0.00011113 |
| 18 | 72 | 0.6704686 | 0.00000408 |
| 6 | 96 | 0.8429408 | below $10^{-21}$ |

The middle window uses $\sin^2(\lambda t)\ge1/2$ and the binomial tail. Ready conditioning does not bias the outcomes. An all-launch comparison must still use the unconditional numbers.

### How long does a written answer last?

Require a buffer of $k$ sites, so an accepted reading starts at $j\ge m_c+k$. All gates on the last part of the line are identities. The clock must cross at least $k+1$ edges to reach any site preceding the last writer. In the plain hopping chain the matrix block from the protected sites to $`j<m_c`$ vanishes for every power through degree $k$. The Taylor formula with integral remainder for unitary evolution and $`\|H_{\rm hop}\|=L|\lambda|`$ gives

$$
 P(\text{outside the completed sector at delay }\tau)
 \le\left(\frac{(L|\lambda||\tau|)^{k+1}}{(k+1)!}\right)^2 .
$$

Within the completed sector $W_j$ is constant. The same expression bounds a change of the stored labels at that delay, even after a record read that leaves the clock in the protected sites. This bound concerns individual delays in free evolution. Continuous monitoring would change the dynamics. At $L=24,m_c=6,k=6$ the uniform-age acceptance is 0.5129895. Over delays through $2/(L|\lambda|)$ the error is below 0.000645. With $L=96,m_c=6,k=12$ the acceptance is 0.7178041 and the analogous error through $4/(L|\lambda|)$ is below 0.000117.

A permanent readable change in an isolated finite apparatus faces recurrence. In this example the undisturbed circuit exactly uncomputes. A pointer commuting with the full Hamiltonian would already have constant probabilities from launch. Unbounded retention needs a different storage or transfer mechanism. Reusing an orientation does not reset the clock or supply new blank cells.

## 6. Reproduction, evidence and prior work

Run **python -B check.py** with NumPy, SciPy and python-flint. [Saved results](results.txt) report the direct sparse propagator on 3,200 amplitudes per program sector, all prefix amplitudes at three times, conjugate probe tests, exact clock fractions, protected transport and both real program constructions. The full-route number uses 200-bit Arb intervals with outwardly rounded R78 contacts. The bound on the norm of a neglected block uses the written integral remainder. Finite calculations provide regression checks.

Run **lean -DwarningAsError=true Relational.lean** with Mathlib. [The 14 statements](Lean-log.txt) cover the local real action, time reversal of paired amplitudes, finite report products, the nonzero matrix entry argument, the normalized trace estimate, the exact return obstruction, clock propagation through finite powers and the numerical buffer inequality. The physical reduction, rank-one decomposition, Gram construction, continuous dynamics and duration bounds also require the arguments above.

The use of an auxiliary real representation builds on [McKague, Mosca and Gisin](https://arxiv.org/abs/0810.1923). The conjugate-overlap resource is part of the existing [resource theory of imaginarity](https://arxiv.org/abs/1801.05123), with further [state conversion results](https://arxiv.org/abs/2103.01805). The clock uses [engineered perfect transfer](https://arxiv.org/abs/quant-ph/0309131) and the circuit propagation principle discussed by [Childs](https://arxiv.org/abs/0806.1972). This study applies those ingredients to a specified pair of measurement tasks. No experimental validation or priority claim is made.
