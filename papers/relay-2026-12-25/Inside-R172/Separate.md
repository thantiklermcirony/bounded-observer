# An exchange powered by independent finite clocks

**R172 · Local quantum construction** · [Guide](README.md) · [Calculation](separate.py) · [Results](separate.txt)

A clock can sit at each site. It can finish at its initial state, with interactions between neighboring signals active throughout. There is a price. The construction puts a two-state physical record on each edge. One extra bit distinguishes a completed exchange from no exchange when the edge records agree. In the specified architecture the edge information is necessary.

This is a conditional realization of the symmetry used in R171. It assumes the signal already has a common discrete symmetry. It makes no inference that all signals have it.

## 1. Exact joint evolution

Take a connected finite graph of bounded degree with independent quantum systems at its vertices. At vertex $i$ choose a Hermitian unitary involution $M_i$. An example is the three-port reflection $M_{ab}=2/3-\delta_{ab}$ acting on local mode labels. Write $`M_*=\prod_i M_i`$. Let

```math
 H_0=\sum_i h_i+\sum_{ij} h_{ij},\qquad [H_0,M_*]=0.
```

Use finite-dimensional spaces here. We can make each term separately invariant under the product on its support by averaging it with its conjugate, since the summed Hamiltonian is invariant. We may also shift terms by constants for positivity. The terms need not commute with one another. In particular $h_{ij}$ may change when only **one** endpoint is reflected.

On edge $e=ij$ add a qubit with Pauli matrices $X_e,Z_e$. Let $P_{e,\pm}=(I\pm Z_e)/2$. Replace the interaction and define the local involution

$$
 \widehat h_{ij}=P_{e,+}h_{ij}+P_{e,-}M_i h_{ij}M_i,\qquad
 G_i=M_i\prod_{e\ni i}X_e.
$$

Conjugation by $M_j$ gives the same second term as conjugation by $M_i$. Thus every $G_i$ commutes with $\widehat H=\sum h_i+\sum\widehat h_{ij}$. The $G_i$ commute with one another, and their product is $`M_*`$ since each edge flips twice. On the all-zero edge state $\widehat H$ is exactly $H_0$. These qubits are readable physical systems. Imposing $G_i=I$ as a gauge constraint would remove the desired operation.

Use units $\hbar=1$. Give each vertex a separate clock qubit, state $|0\rangle_i$ at rest, and the positive Hamiltonian

```math
 C_i=\frac{\pi}{\tau}\left(\frac32 I-\frac{\sqrt3}{2}X^{\rm clock}_i
                       -|1\rangle\langle1|_i\otimes G_i\right).
```

In the $G_i=+1$ sector the two eigenvalues in units of $\pi/\tau$ are $0,2$. In the $-1$ sector they are $1,3$. Thus $e^{-i\tau C_i}=G_i\otimes I_{\rm clock}$. The contact term annihilates any state with that clock at home. All $C_i$ commute with one another and with $\widehat H$. For $H=\widehat H+\sum_i C_i$,

```math
 \boxed{e^{-i\tau H}=e^{-i\tau\widehat H} M_*\otimes I_{\rm clocks}.}
```

For any input and zero edge bits the signal after one interval is $`M_*e^{-i\tau H_0}|\psi\rangle`$, and all edge bits and clocks return. This is a tensor-product implementation, including the controller Hilbert spaces. The identity holds for **every** initial clock state. Home clocks are useful to turn off the contact at readout. No common rotor coordinate, entangled clock preparation or many-site square of a total generator is used. The clock term at each vertex touches its incident edges together. Bounded spatial range is proved. A decomposition into autonomous two-body terms is a further problem.

**Two different signal tests.** For three independent copies take identical number-conserving bosonic hopping, with every edge acting identically on the three ports. Use the induced reflection on the local Fock space. Restrict to total occupation at most $N$ and allow up to $N$ excitations at each site. The local cutoffs then discard no relevant state. An excitation can hop during the operation. On a fixed odd port polarization, the hopping sign records whether the endpoints have matching reflections.

For a genuinely interacting test take spins, $M_i=X_i$, with terms proportional to $I-Z_iZ_j$ and $I-X_i$. The simulation checks all columns of the 256-dimensional three-site propagator, including two edge qubits and three clocks. A product signal develops first-spin purity about $0.5594$. Deleting the edge compensation and keeping the interactions and clock rates gives joint squared overlap $0.8752$ with the intended result on this input. This spin example exercises the discrete symmetry mechanism. It does not realize three independent nonlinear copies of the scalar field. That stronger demand faces the interaction obstruction in R171.

## 2. Reading a completed transfer

At the exact return, untouched and completed edge records look identical. Add one physical witness qubit at a root. Include its flip $X_w$ in that vertex's $G_i$. This preserves the commutators and adds one witness flip to the final product. An initially zero witness now reads one after an odd number of periods. A second period restores it. A lasting record and a complete reset of **all** participating degrees of freedom cannot both be claimed for the same run.

More generally allow different local periods $\tau_i$ and read at any time $t$. For each clock the unitary is a sum of an identity term and a $G_i$ term with clock operator coefficients. Let $b_i=0,1$ label those terms. The edge records are $b_i\oplus b_j$ and the witness is $b_{\rm root}$. These identify every bit $b_i$ by path sums on any spanning tree. Distinct branches therefore carry orthogonal records. Starting with home clocks, project onto the records at the end. The **conditional** signal in each branch is exactly

$$
 \left(\prod_i M_i^{b_i}\right)e^{-itH_0}|\psi\rangle .
$$

Indeed, commute the free evolution to the start, expand the product of clock operations and read the computational-basis labels. Each branch has a product of clock factors independent of the signal. This identity holds also for a signal entangled with a reference. Branch probabilities are products. One can recognize a successful exchange without inferring a common clock phase. Recovering every bit needs communication, and interpreting the intervening $H_0$ evolution at a specific desired time still requires a time reference. Intermediate measurements need separate analysis.

### Can a local observer use the signal while the clocks run?

Yes for a class of observables, even without the witness. Let $O$ act on a connected set $S$ and be invariant under $\prod_{i\in S} M_i$. Choose a tree inside $S$. From its link bits recover the vertex labels $b_i$ up to simultaneous reversal. Define $\widehat O$ blockwise on those bits by conjugating $O$ with $\prod_{i\in S}M_i^{b_i}$. The unresolved reversal makes no difference. Each $G_i$ commutes with $\widehat O$ because changing the local labels and reflecting the signal cancel. Thus so does each $C_i$.

Let $J$ append zero links and home clocks. For every $t$,

$$
 J^\dagger e^{itH}\widehat O e^{-itH}J=e^{itH_0}Oe^{-itH_0}.
$$

Move all clock operations through $\widehat O$ and cancel. The remaining evolution keeps zero links fixed. This works also for spectral projectors, so the full measurement distribution agrees. In the spin example, measure $Z_i Z_e Z_j$ on an edge. At five intermediate times the matrix check passes on every input. Measuring only $Z_i Z_j$ reaches operator error one at the midpoint.

There is an exact local limit at the midpoint. Let $S$ be a proper connected subset. Give a receiver all its signals and the readings of its internal links in the record basis, excluding clocks, witness and boundary links. For those measurements controllers outside $S$ cancel. At half a common period each remaining bit $b_i$ is unbiased by the binomial law below. For any fixed internal record the two opposite orientations have equal weights and leave different boundary records, removing their interference. Hence inputs related by $`M_*`$ are indistinguishable to this receiver. On the three-spin chain the check covers all 64 input matrix units with the first two spins and their link reading retained. Coherent operations on internal links or access to clocks require a separate test.

With the root witness even a single odd spin can be decoded, using the witness and a path to that spin. This may require information from far away. Indeed on the reachable record space the map $|\psi\rangle|b\rangle\mapsto M^b|\psi\rangle|\text{edge differences of }b,b_{\rm root}\rangle$ transforms $\widehat H$ into an ordinary signal Hamiltonian in the decoded coordinates, with $G_i$ just flipping label $i$. The physical claim depends on which degrees of freedom the apparatus reads. The original ports undergo a real transformation at return. The decoded signal instead follows $H_0$ throughout.

## 3. More levels suppress timing errors but the clock may fail to return

Use $m\ge2$ levels per clock, $L=2m-1$ and $w_i=\pi t/\tau_i$. In sector $g=\pm1$ of $G_i$ choose a tridiagonal matrix in units of $\pi/\tau_i$. The diagonal is $L/2$ except for the last entry $L/2-gm/2$. The off-diagonal element between $j$ and $j+1$ is $-\sqrt{(j+1)(L-j)}/2$ for $`0\le j<m-1`$.

To see the mechanism, restrict $\sum_{r=1}^L(I-X_r)/2$ to the permutation-symmetric subspace of $L$ auxiliary spins. The normalized states of Hamming weight $j$ form a path. At angle $\pi$ this propagator complements every bit and sends $j$ to $L-j$. The two reflection sectors with basis $(|j\rangle+g|L-j\rangle)/\sqrt2$ for $`j<m`$ give precisely the two matrices above. The auxiliary spins are a proof device. Only $m$ clock levels are needed at a site. For background on engineered transfer chains see [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0309131).

Launch at level zero. On the unfolded path, the weight is binomial with parameters $L,r_i$ where $r_i=\sin^2(w_i/2)$. The amplitudes at $j$ and $L-j$ are the clock coefficients multiplying identity and $G_i$ respectively. Thus

$$
 f_i=\Pr(b_i=0)=\sum_{j=0}^{m-1}\binom Lj r_i^j(1-r_i)^{L-j},\qquad
 \Pr(\text{clock home})=r_i^L+(1-r_i)^L.
$$

With the witness, success has probability $\prod_i(1-f_i)$. Success **and** every clock at home has probability $\prod_i r_i^L$. On a connected graph with at least three sites, the individual edge error probability $f_i+f_j-2f_i f_j$ also holds without the witness. For that measurement all other controllers cancel by commutation. Histories at the two endpoints with the same edge result and both bits reversed differ on at least one other edge, so do not interfere. The argument need not work on an isolated single edge.

Near the nominal return, put $\epsilon=w_i-\pi$. The miss probability starts at $\binom{2m-1}{m}(\epsilon^2/4)^m$, while the clock's own failure to return starts at $(2m-1)\epsilon^2/4$. At 5% late readout, increasing $m$ from two to four reduces the single-site miss probability from $1.13\times10^{-4}$ to $4.95\times10^{-8}$ but raises the clock reset failure from about $`1.84\%`$ to $`4.23\%`$. This consumes bandwidth $(2m-1)\pi/\tau_i$ and mean initial clock energy half that amount. The three-site detuned calculation at rate factors $0.90,1.07,1.12$ finds overall success probability $0.9941980$, but only $0.8042046$ with all clocks home. Discarded attempts, clock reinitialization and recording are genuine costs.

For a common small timing offset, fixed $m$ and $n$ sites, keeping the probability of a witnessed complete exchange bounded away from zero requires $|\epsilon|=O(n^{-1/(2m)})$. Requiring the clocks back as well tightens this to $O(n^{-1/2})$. Both follow by taking logarithms of the product probabilities. More generally the joint return requires bounded $\sum_i\epsilon_i^2$ for offsets uniformly near zero. Exact evolution over one common period is insensitive to the initial states of the separate clocks. Uncertainty in their rates or the duration of operation is a different physical resource.

### Sharpness for this controller class

Suppose arbitrary $m$-dimensional Hermitian sector generators $A_+,A_-$ satisfy $e^{-i\pi A_\pm}=\pm I$. With the same launch vector $v$ the miss probability at $\pi+\epsilon$ is

```math
 \tfrac14\|(e^{-i\epsilon A_+}-e^{-i\epsilon A_-})v\|^2.
```

It cannot vanish to order greater than $2m$. Otherwise $A_+^jv=A_-^jv$ through $j=m$. The first linear dependence of the powers gives a common nonzero invariant subspace generated by $v$ on which the two matrices agree, contradicting their opposite returns.

If order $2m$ is attained, equality of the powers through $m-1$ gives identical spectral moments at $v$ through $2m-2$ by taking inner products. One spectral measure lives on even integers, the other on odd integers. If together they used at most $2m-1$ distinct levels, polynomial interpolation of degree $2m-2$ would equate the measures, impossible. Hence the joint dimensionless spectral width is at least $2m-1$. The construction attains both bounds.


There is even a uniqueness statement at simultaneous saturation. The $2m$ levels must be consecutive. Shift their lowest integer to zero, exchanging the two labels if necessary. The difference of the spectral measures annihilates all polynomials of degree at most $2m-2$, a one-dimensional nullspace. Finite differences give its entries $(-1)^j\binom{2m-1}{j}/2^{2m-2}$, with normalization fixed by the positive part. These are exactly the signed weights for the folded construction, since the unfolded launch has binomial spectral weights and folding selects parity. Each sign has $m$ occupied levels. Its first $m$ power vectors form a basis, whose Gram matrix is fixed by the moments. This basis is common to both generators. In that basis each generator advances powers and its last column follows from its own characteristic polynomial. Thus one unitary identifies both generators and the launch with the folded construction up to the shift and label exchange. **The full miss and home probability curves are fixed** within this class at optimal order and minimum width.

## 4. How much information do the edges have to carry?

Suppose every independent local flip has the product form $G_i=M_i\otimes V_i$ with $V_i$ on an auxiliary space of dimension $d$. Assume commuting involutions $G_i$ and $[\widehat H,G_i]=0$. For a normalized blank auxiliary state $a_0$ require

```math
 \|\widehat H(\psi\otimes a_0)-(H_0\psi)\otimes a_0\|
 \le \delta\|\psi\|
```

for every signal vector. This controls the generator including leakage. It is stronger than fitting selected readouts. With $M^b=\prod_i M_i^{b_i}$, the auxiliary state $a_b=\prod_i V_i^{b_i}a_0$ now implements $H_b=M^bH_0 M^b$ to the same accuracy. At $\delta=0$ Hermiticity gives $\langle a_b|a_c\rangle(H_b-H_c)=0$ by taking matrix elements between the two sectors. Distinct generators require **orthogonal** records.

For the three-port hopping example, set $v=(1,-1,0)/\sqrt2$ and write $|i,v\rangle$ for one excitation there. On each edge $e=ij$ of a spanning tree let the real hopping $J_e$ be nonzero. Since $Mv=-v$,

$$
 \langle i,v|H_b|j,v\rangle=s_e J_e,\qquad s_e=(-1)^{b_i+b_j}.
$$

All $2^{n-1}$ tree sign strings occur on $n$ sites. Thus $d\ge 2^{n-1}$ exactly, attained on a tree by the edge construction. Extra edges on a graph with loops keep couplings local, though records reachable from zero obey even parity on each loop. Resolving the remaining global flip with a readable witness requires an additional bit for $2^n$ distinguishable choices.

### A bound stable under small generator errors

Let $B_e$ be the Hermitian part of $\langle i,v|\widehat H|j,v\rangle/J_e$ acting on the auxiliary space. The two oriented matrix elements give $`\|(B_e-s_e I)a_b\|\le\delta/|J_e|`$. Measuring the sign $S_e$ of $B_e$ with ties assigned positive thus recovers the edge bit with error at most $p=(\delta/\min_e |J_e|)^2$, since the wrong subspace contributes at least its probability to the squared residual. For $p<1/2$, writing $k=n-1$ and $h_2$ for binary entropy in bits,

$$
 \log_2 d\ \ge\ k[1-h_2(p)].
$$

Here is a direct proof related to [Nayak's random access bound](https://arxiv.org/abs/quant-ph/9904093). For every sign string $s$ the top eigenvalue of $A_s=\sum_e s_e S_e$ is at least $k(1-2p)$ by testing its auxiliary state. For uniform independent signs and $t>0$,

```math
 e^{tk(1-2p)}\le\mathbb E_s\mathrm{Tr}\, e^{tA_s}\le d(\cosh t)^k.
```

Expand the exponential. Every word with an odd occurrence of a sign disappears. Each remaining word has absolute trace at most $d$. Counting the surviving words is the scalar expansion with all $S_e=1$, giving the upper bound even for noncommuting measurements. Take $t=\tfrac12\log((1-p)/p)$ with natural log, or the limit at zero error. At $\delta=0.1\min_e |J_e|$ the bound still requires at least $0.9192$ bits per tree edge on average.

**Scope.** This price is for independently commuting product flips preserving an active signal. A single timed final symmetry can be cheaper. For example, if a sum of on-site rotation generators commutes with the hopping Hamiltonian and implements $`M_*`$ at a calibrated time, it needs no such records. The construction supplies finite local controllers, a test of their completion and an information bound under stated hypotheses. It assumes the graph, signal, quantum dynamics and calibrated couplings. No universal interaction or physical origin of those inputs follows.

Run `python separate.py` with NumPy and assertions enabled in this folder. The script checks rational port identities and tree signs, integer moment cancellations, finite-clock spectra and time evolution, full interacting propagation, detuning, witness readout and the uncompensated control.
