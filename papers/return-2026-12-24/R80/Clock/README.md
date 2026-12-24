# How still can a clock be when it says the records are ready?

**Daniel John Murray · Bounded Observer programme · R80 · 24 December 2026 · Local study**

[Compute](check.py) · [Numerical replay](results.txt) · [Lean certificates](Clock.lean) · [Compiler log](Lean-log.txt)

A single static chain can prepare the calibration signals and execute both R79 readings. The reference moves from one meter to the next. **No one has to send a pulse telling the second meter when to start.** The finished notebooks retain the predicted change from 53.8273% to 46.1727% in the second answer.

There is a price for saying when the work is finished. On this chain a test that is exactly invariant under time evolution and never signals at the start cannot signal at all. Even a fully quantum pointer with off-diagonal entries has a sharp minimum rate of change if it must go from certainly off to certainly on. A steady stream of completed records is possible in a different, open model with a fresh tape supply. Its throughput has a sharp bound too.

| Requirement | What works | Physical input still needed |
|---|---|---|
| No external pulses between operations | A static path with gates fixed on its bonds | A starting packet or prepared history |
| No preferred instant for a statistical prediction | A stationary history or a conserved global measurement | Access to correlations across the path |
| A long interval for reading finished records | A long empty exit path | Space, a launch and a finite observation interval |
| An autonomously triggered permanent answer per tape | Directed jumps into a latch or out to storage | A reservoir and capacity to retain or discard records |
| A stationary stream with no special launch time | A circulating open machine | Ongoing supply of fresh inputs and removal of used tapes |

All results below concern specified models. The stationary stream is a nonequilibrium process. The numbers are simulations.

## 1. Put the reference on a path

Use units with $\hbar=1$. Let $E$ be bare data energy. Use sites $0,\ldots,L$, with $m\ge1$ work bonds followed by idle bonds and $n=L-m+1\ge1$ finished sites. Write $N=m+n=L+1$. Every unitary $U_j$ taking site $j$ to $j+1$ commutes with $E$ and equals identity for $j\ge m$. Set $W_0=I$, $W_{j+1}=U_j W_j$, and define

```math
D=\sum_j |j\rangle\langle j|\otimes W_j,\qquad
H=I\otimes E+\gamma\sum_{j<L}\left(|j+1\rangle\langle j|\otimes U_j+\mathrm{h.c.}\right)
=D(\gamma A\otimes I+I\otimes E)D^\dagger .
```

Here $\gamma>0$ and $A$ is unit adjacency on the open path. The last equality follows on each bond by cancellation of the preceding gates. Both the total Hamiltonian and the bare data energy are conserved. A physical interpretation assigns position to a carrier with the two-level reference as an internal state. Position is an additional degree of freedom. The ideal bond operations are supplied, including their phase conventions.

Starting at site zero with arbitrary data $|\psi\rangle$, site $j$ has the unnormalized branch

$$
a_j(t)W_j e^{-itE}|\psi\rangle,\qquad
a_j(t)=\langle j|e^{-i\gamma t A}|0\rangle .
$$

The same result holds with unobserved partners by linearity. A notebook test $P_y$ commuting with $E$ gives on any finished site the same conditional law $\langle\psi|W_m^\dagger P_y W_m|\psi\rangle$. At a fixed time the joint probability of readiness and answer $y$ is this number times $\sum_{j\ge m}|a_j|^2$. Count unfinished trials explicitly. Scoring their signs as zero multiplies every contrast by that readiness probability.

### Check the timing channel

The first and second writers sit on separate bonds. Between them are at least two adjacent sites with the same prefix $W_j$. On that interval the **entire position state**, restricted to the interval at any given time, factors from the data. Its unnormalized matrix is $a_j\bar a_k$ there. In particular the second gate has no access to a relative position phase carrying the first signal. Only the returned reference enters it from the first gate. The second signal and its own notebook are waiting locally. Any sequence of position tests with diagonal clock Kraus operators factors in the transformed basis because those operators commute with $D$. For such monitoring the arrival law can change, but it changes independently of the inputs and completed notebook values. The same factorization holds for clock operators supported wholly within a constant-prefix interval.

This qualification matters. Two branches with equal position probabilities can encode orthogonal states $(|0\rangle\pm|1\rangle)/\sqrt2$. Interfering paths across different prefixes, changing a hop rate with an input, or letting a meter control the clock are outside this result. The finite Hamiltonian also allows backward passage that undoes a previous gate. It realizes the completed circuit law with a restricted interface. Literal irreversible isolation once a gate fires is obtained in section 5 under different physical assumptions.

## 2. Execute the two readings

Use two signals and a common ladder, each with energies 0 and 1. The two degenerate notebooks each have one blank and four labels $`(s,r)\in\{\pm1\}^2`$. The data dimension is $8\cdot5^2=200$. In the replay $m=4$, with preparation, first writer, idle handoff, second writer and then four more idle bonds. Nine sites give 1,800 amplitudes.

For calibration take each of the 36 ordered pairs of signed $Z,X,Y$ eigenstates. Tensor the pair with the ladder state $|+\rangle$ to get $|\phi\rangle$. With $P_\nu$ the three-qubit energy projections, supply a canonical basis state in sector $\nu$ with probability $`p_\nu=\|P_\nu\phi\|^2`$. The first bond rotates it to $P_\nu|\phi\rangle/\sqrt{p_\nu}$ in every occupied sector. A classical program in an energy-degenerate basis can select these rotations by a direct sum. The replay computes each block separately. No later bond addresses this program. The state after the preparation bond is the global energy average of the intended input. Every notebook probability is unchanged because its effect pulled back through the writers commutes with $E$.

This requires the right preparation weights, relative phases and couplings. The energy average can correlate the source registers. Equivalence holds for the specified invariant observations and does not certify arbitrary independent phase standards. One can instead feed the product probes directly when they are supplied externally. A localized clock launch is itself nonstationary under $H$ even when the data have fixed bare energy.

For completeness set $q=\sqrt{3/32}$, $\alpha=\pi/6$ for writer one and $\pi/4$ for writer two. Put $c=\cos\alpha$, $l=\sin\alpha$, $\mu=q/c^2$ and take

$$
T_{00}=(1,0),\quad T_{01}=(c,l),\quad T_{10}=(l,c),\quad T_{11}=(0,1).
$$

On local signal $i$ and common ladder $j$ the R79 operators are

```math
K_{sr}|i,j\rangle=\sum_{k=0}^1
T_{ij,k}\sqrt{\frac{1+(-1)^ks\mu}{4}}\,(r e^{-is\pi/4})^i |k,i+j-k\rangle .
```

Omit zero terms. Each column preserves energy. Summing over signs normalizes the columns and the sum over $r$ cancels the only possible equal-energy cross term. The isometry $V=\sum_{sr} K_{sr}\otimes|sr\rangle\langle\mathrm{blank}|$ has orthogonal initial and final spaces. Use the unitary $I+V+V^\dagger-V^\dagger V-VV^\dagger$ which swaps those spaces. The other writer's notebook and signal are untouched by this gate.

The replay compares the full sixteen answers for each input pair. On each launch the half-differences of mean $s,sr,r$ on opposite $Z,Y,X$ inputs, averaging the other input independently, all equal $q=0.306186217848\ldots$. With the second signal maximally mixed, the probabilities of $s_2=+1$ for lower and upper first energies are $1/2+q/8$ and $1/2-q/8$. Their difference $q/4$ survives every state-independent completion filter with positive success probability.

## 3. What a stationary observer can read

For $\ell=1,\ldots,N$ the normalized path eigenvectors have coordinates

```math
\phi_\ell(j)=\sqrt{\frac{2}{N+1}}\sin\!\left(\frac{\pi\ell(j+1)}{N+1}\right),
\qquad \lambda_\ell=2\cos\!\left(\frac{\pi\ell}{N+1}\right).
```

With data in bare energy $\nu$, the history $D(|\phi_\ell\rangle\otimes|\psi_\nu\rangle)$ has total energy $\gamma\lambda_\ell+\nu$. Its notebook law given a finished position is exact. It contains correlations between instructions and records. There is no change in a stationary state's unconditional statistics.

One can also demand a measurement that itself commutes with the full $H$. Start with the ordinary terminal effect $\Pi\otimes P_y$ where $\Pi$ projects onto $j\ge m$ and the $P_y$ sum to identity including blanks. In the transformed basis the effect is $\Pi\otimes Q_y$, with $Q_y=W_m^\dagger P_yW_m$. Since $[E,Q_y]=0$ and the path spectrum is simple, the infinite time average in the Heisenberg picture is

```math
\overline F_y=D(S\otimes Q_y)D^\dagger,\qquad
S=\sum_\ell \|\Pi\phi_\ell\|^2|\phi_\ell\rangle\langle\phi_\ell|.
```

Add the residual effect $I-D(S\otimes I)D^\dagger$. At site zero the averaged success probability is $(n+1/2)/(N+1)$. Indeed $\sum_\ell|\phi_\ell(0)\phi_\ell(j)|^2$ equals $3/[2(N+1)]$ at either endpoint and $1/(N+1)$ in the interior, by expanding the two sine squares and summing roots of unity. Exactly one endpoint is finished. Each eigenvector is nonzero at the last site so $S$ is invertible. In the transformed basis normalize by $S^{-1/2}\otimes I$ on both sides. The resulting unit-efficiency effects $D(I\otimes Q_y)D^\dagger$ commute with $H$ and already measure $Q_y$ on the input site. This is a global measurement requiring access to the earlier stages.

**No strictly terminal invariant reader.** Suppose $F$ commutes with $H$ and vanishes on every initial data vector at site zero. Positivity suffices to infer annihilation from zero expectation. For each bare eigenket $v$ of energy $\nu$, set $x_j=D(|j\rangle\otimes v)$ and $B=(H-\nu I)/\gamma$. Then $Bx_0=x_1$ and $Bx_j=x_{j-1}+x_{j+1}$ at interior sites. Commuting $F$ through this recurrence gives $Fx_j=0$ for all $j$. Vary $v$ in a basis to conclude $F=0$. Thus no invariant positive test with a nonzero response can stay entirely downstream on this chain.

## 4. The exact price of requiring a real ready flag

**Theorem.** Allow every effect $0\le F\le I$, including coherent tests of position and data. Require zero response on all unfinished sites and unit response on the last site for all data. Intermediate finished sites are unrestricted. With $a=\lceil(n+1)/2\rceil$ and $b=\lfloor(n+1)/2\rfloor$,

```math
\boxed{\min_F\|[H,F]\|_{\mathrm{op}}=\frac{\gamma}{\sqrt{ab}}.}
```

The norm equals the maximum over states of the absolute instantaneous slope of the ready probability, since $i[H,F]$ is Hermitian. For $n=16$ the sharp minimum is $`0.117851130\ldots\,\gamma`$. The usual sharp step at entry costs $\gamma$. The optimizing effect gives partial readiness on some finished sites. The result does not prescribe an arrival-time uncertainty.

**Lower bound.** Transform by $D^\dagger$ and compress to sites $m-1,\ldots,L$ with one fixed bare eigenket. In the compressed commutator the bare energy cancels. The only omitted hopping term touches a site on which the effect vanishes, so the result equals $\gamma[A_{\rm tail},G]$ where $G$ is the compressed effect. In local coordinates $0,\ldots,n$ it kills the first basis vector and fixes the last. These row and column conditions follow from positivity of $G$ and $I-G$.

Set $e_{2j}=(-1)^j$, $o_{2j+1}=(-1)^j$ and all other components to zero. Interior neighbors cancel. For odd $n=2k-1$, $A_{\rm tail}e=(-1)^{k-1}|n\rangle$ and $A_{\rm tail}o=|0\rangle$. For even $n=2k$, $A_{\rm tail}e=0$ and $A_{\rm tail}o=|0\rangle+(-1)^{k-1}|n\rangle$. In either case

$$
e^\dagger[A_{\rm tail},G]o=1 .
$$

Their norms are $\sqrt a,\sqrt b$. Compression cannot enlarge the operator norm, proving the bound even for a nondiagonal pointer.

**Attainment.** Use a diagonal position effect, zero on unfinished sites, with successive increments $d_j=f_{j+1}-f_j$ in the local coordinates above. For $j=0,\ldots,k-1$ take

* $n=2k-1$ gives $d_{2j}=1/k$ and all existing odd increments zero.
* $n=2k$ gives $d_{2j}=(k-j)/(k(k+1))$ and $d_{2j+1}=(j+1)/(k(k+1))$.

Each ramp is nondecreasing with total increment one. Multiplying the commutator by $i$ and using diagonal phases gives, up to sign, the symmetric weighted path with edge weights $d_j$ times $\gamma$. The weights incident to each even vertex sum to $1/a$, and at each odd vertex to $1/b$. For a vector with component moduli $x_i$ on even and $y_j$ on odd sites, sum $`2\sqrt{ab}\,x_i y_j\le a x_i^2+b y_j^2`$ against those edge weights. The quadratic form is bounded in absolute value by the squared norm divided by $\sqrt{ab}$. This attains the lower bound.

## 5. Completion in time

### A closed walk with room to escape

On the half-line after the work bonds append only idle gates. Write $u=\gamma t>0$. The reflected infinite-line solution with zero amplitude at site $-1$ gives

$$
a_j=(-i)^j[J_j(2u)+J_{j+2}(2u)]
=(-i)^j\frac{j+1}{u}J_{j+1}(2u).
$$

The first expression follows by subtracting a source at $-2$ from a source at zero in the Fourier kernel for $e^{-2iu\cos\theta}$. The second uses the Bessel recurrence. Parseval for this unit-modulus function and the symmetry of squared coefficients give $\sum_{k\ge1}J_k(2u)^2\le1/2$. Consequently

```math
\Pr(j<m)\le\frac{m^2}{2u^2}.
```

A long finite path has a controlled error. The powers of the path adjacency applied to site zero coincide through degree $L$ with those for the half-line, embedding the finite path by zeros. Both adjacencies have norm at most two. The integral Taylor remainder for unitary propagation gives a state distance at most $2(2u)^{L+1}/(L+1)!$. The same upper bound applies to the absolute change in any event probability for these pure states. With $m=4$ and 1,025 sites, throughout $35\le u\le120$ the finite correction is below $10^{-180}$ and the miss probability is below 0.006531. A finite closed system can recur. The half-line bound trades unbounded space for the long-time guarantee.

### A one-way open latch

Keep the same gates. Use bare Hamiltonian $I\otimes E$ and time-independent Lindblad jumps

```math
L_j=\sqrt{r_j}|j+1\rangle\langle j|\otimes U_j,\qquad 0\le j<m .
```

Each commutes with bare energy and $L_j^\dagger L_j=r_j|j\rangle\langle j|\otimes I$. The rates depend only on position. In a trajectory a completed jump applies exactly its prescribed gate. The conditional waiting law and every joint sequence of waiting times are independent of the data and the notebook values. There is no backward coupling. A discharge into a fresh degenerate notebook on the last jump can mark completion internally. For equal rates $r$, starting at zero, independent exponential waiting times give

$$
\Pr(\mathrm{ready})=1-e^{-rt}\sum_{k=0}^{m-1}\frac{(rt)^k}{k!}.
$$

For four jumps at $rt=16$ this is 0.999906858387. After arrival the notebook is stable in the model. The assumption of a directed reservoir is consequential. Exact positive initial escape rate is impossible for a bounded closed Hamiltonian from a state supported at the starting site, whose escape probability begins at order $t^2$. A stationary distribution of the one-way finite chain has mass only at the latch, by successive zero-current balances.

### A machine in steady operation

Can we dispense with the special launch instant even for a process that produces records? Add a final reset jump at rate $r_m$ which sends a completed tape to storage and swaps in an independent fresh tape at site zero. Use the classical position process above. A swap of identical tape Hamiltonians preserves combined bare energy. The machine alone can exchange energy with its supply. If $\rho_0$ is the fresh tape density, stationary under bare energy, the steady state is block diagonal with blocks

$$
w_j W_j\rho_0 W_j^\dagger,\qquad
w_j=J/r_j,\qquad J=\left(\sum_{j=0}^{m}1/r_j\right)^{-1}.
$$

Indeed every block loses flux $J$ and receives the same flux with the correct data, including the reset at zero. Trigger readout on discharge. Every discharged tape is complete, the point process of discharges carries no data-dependent timing, and the current of each answer is $J\Pr(y\mid\mathrm{ready})$. The stationary population at the ready site is $P=w_m$. If every work rate is at most $R$, then

$$
\boxed{mJ\le R(1-P)}
$$

by summing $J=r_jw_j\le Rw_j$ over unfinished sites. Equality holds with all work rates $R$. Four unit-rate operations followed by a reset rate 0.01 give $P=0.961538462$ and $J=0.009615385$ per time unit. Slower discharge increases the chance of finding the machine ready at a random instant and lowers record throughput. The model requires a stream of prepared tapes, storage or erasure, and a physical source of directed jumps. It is stationary at the machine, with ongoing transfer to its surroundings.

### A reversible control

For comparison use a finite line with positive forward rates and reverse jumps applying the inverse gates. In a detailed-balance state, write the normalized site weights as $x_i$ before completion and $y_j$ afterwards. A reverse jump across the cut has positive flux whenever the adjacent finished site has positive weight. If $y_j\le Bx_i$ for every pair across the cut, summation gives

$$
mP\le Bn(1-P),\qquad P=\sum_j y_j\le\frac{Bn}{m+Bn}.
$$

Step weights proportional to 1 and $B$ attain this bound by choosing the reverse rates to enforce detailed balance. A high ready fraction is compatible with undoing records. It cannot by itself establish a permanent latch.

## 6. What to try to break

1. Vary the hidden inputs and sort the completed notebooks by arrival bin. With calibrated rates, every populated bin must reproduce the same answer law for each input pair. A label-dependent waiting rate can counterfeit a contrast after selection.
2. Check coherence inside the handoff interval, or in a separate control open an interferometer spanning an active gate. Equality of arrival histograms alone is too weak to certify isolation across an active bond.
3. With a finite path, search for recovery of blank notebooks after reflection. A permanent answer in spite of verified backward propagation would require a different memory mechanism.
4. For the open loop measure both the fraction ready and the discharge current. At fixed work-rate cap and operation count their inequality is a direct rejection test for the proposed sequential architecture.

The distinction is operational. A conserved global reader can infer the answer from the beginning. A local handoff can start the next physical operation with no outside pulse. Stable production needs further resources. Deriving the directed reservoir, prepared supply or physical gate couplings from bounded observation remains open.

## Scope and replay

The static construction belongs to the quantum-walk approach to computation. [Childs, Universal computation by quantum walk](https://arxiv.org/abs/0806.1972). Related questions about conditioning on clocks appear in [Relational Dynamics with Periodic Clocks](https://arxiv.org/abs/2409.06479). Dissipative computation with engineered reservoirs has a substantial precedent in [Verstraete, Wolf and Cirac](https://arxiv.org/abs/0803.1447). For autonomous clock resources see [Erker and colleagues](https://arxiv.org/abs/1609.06704). The exact pointer and current results above are derived for the stated models. No claim of historical priority or general thermodynamic cost is made.

Run **python check.py** with NumPy and SciPy and assertions enabled. It tests all 36 preparations and the full notebook distributions, four history eigenstates and twelve propagations for one input pair across four sectors, 36 path sizes and coherent pointer witnesses, 20 directed runs, 36 reversible weights, 36 steady loops and a long-path comparison. Run **lean -DwarningAsError=true Clock.lean** with the project Mathlib available. The 21 checked statements include matrix cancellation and recurrence, the two parity witnesses under their endpoint identities, weighted norm and ramp algebra, conditional statistics, current bounds and the finite tail inequality. The choice of vectors, analytic propagators, infinite sums, spectral arguments and mapping to the physical device are paper proofs. The Lean certificates do not formalize the entire experiment.
