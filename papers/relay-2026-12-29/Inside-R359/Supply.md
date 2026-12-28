# What must be ready before the observer chooses?

**R359 working derivation · A common supply for the entire experiment**

[Network and entropy theorem](../Inside-R358/Sector.md) · [Exact examples](supply.py) · [Output](supply.txt) · [Unitary construction](slots.py) · [Check](slots.txt)

The largest entropy deficit among an apparatus's possible outputs need not tell us how ordered its input must be. A single supply prepared before the route is chosen has to cover several different concentrations. For one small network every individual task needs at most 0.41504 bits. The least single supply has exactly half a bit. For another network there is no single least spectrum even though the entropy optimum exists.

## 1. A physical restriction

Take a finite network in the enlarged-reader model of R358. Study its signed volumes or the full scaled orthogonal tables $E_e=q_e O_e S/\sqrt3$. Reader $j$ has $n_j$ qubit copies. Its minority fraction is $0<\delta_j\le1/2$, with $n_j\delta_j$ integral. Input preparations and receiver axes are design variables shared across links. Within this study take trace-preserving links with **no rejection or filtering**.

For each use, supply the same density matrix $\tau$ independent of the signal and of the later route. No other nonuniform register may enter the link. It may append independent maximally mixed registers, perform a fixed unitary for that link and discard registers. A classical selector can choose which coupling is used. It may not donate a clean register or transmit a message to the reader. Count the resource for a single call including what can be discarded. A new call gets a new copy. The preparations, selection apparatus, measurement and their energetic costs are separate inputs. This is a degenerate-energy model. Neither a thermal bath at arbitrary energies nor access to a pure clock is implicit.

Write $L_\tau(x)$ for the sum of the largest fraction $x$ of eigenvalues of $\tau$, interpolating linearly between ranks. Use the descending convention, so the graph is concave and lies above the diagonal. This is the Lorenz curve of [informational nonequilibrium](https://arxiv.org/abs/1309.6586). We give the direct proof needed here.

## 2. One spectral test

Give each source and reader an endpoint sign as in R358. For a link with visibility $q_e=|v_e|^{1/3}$ set

```math
w_e=\max(0,(3q_e-1)/2),\qquad
g_e=\begin{cases}
1-\delta_j & \text{if the signs match the link},\\
\delta_j & \text{otherwise}.
\end{cases}
```

The good sector is the collection of copies for which the desired orthogonal part is proper. Zero links may use either convention.

**The supply can implement the network exactly if and only if there is a sign choice with $L_\tau(g_e)\ge w_e$ on every link.** Equivalently, check the majority inequality for every link. Keep only those edges failing the minority inequality and require no negative cycle on those edges. The [R358 graph proof](../Inside-R358/Price.lean) gives this equivalence, since $L_\tau$ increases. For general tables beyond the scaled orthogonal family the test on volumes remains necessary.

**Necessity.** Feed the link a maximally mixed qubit. This input is a test of the linear operation and need not be one of the buttons. In the conventions fixed by any realization, R358's two Bell estimates give $3q_e\le1+2p_e$ where $p_e$ is the probability of the good sector. At the output, pull the projector for that sector and the identity on the discarded registers back through the unitary. It is a projector of rank fraction $g_e$. In the input eigenbasis its diagonal entries are between zero and one and sum to that rank. Moving weight to the largest eigenvalues first maximizes its expectation. Tensoring with uniform registers replicates and divides the eigenvalues evenly, leaving the interpolated curve unchanged. Thus $w_e\le p_e\le L_\tau(g_e)$.

**Sufficiency in finite dimensions.** Diagonalize $\tau$ of dimension $d$. Append a uniform register of size $n_j$. The $dn_j$ labels now have exactly $dn_jg_e$ good slots. Permute the highest-weight labels into those slots. Interpreting them as a reader copy and a spectator of size $d$ makes the mass exactly $L_\tau(g_e)$. This operation acts independently of the qubit. No measurement of the route or state was used.

On each good copy, deliver the target rotation with unit visibility. On each other copy deliver the desired improper orthogonal response at visibility $1/3$ by R358's negative depolarization. With the fixed reader convention these give the same requested pattern. Mixing over the labels gives visibility $p_e+(1-p_e)/3$, at least $q_e$. Apply additional isotropic noise to bring the answer down to exactly $q_e$. Use the same tetrahedral states and fixed axes across links, with the chosen endpoint signs. The extra noise and improper approximation need no hidden nonuniform resource.

For the last assertion, a Pauli mixture with probabilities $p_0,p_1,p_2,p_3$ is an equal mixture of four unitaries,

```math
V_k=\sqrt{p_0}I+i\sum_{j=1}^3 S_{jk}\sqrt{p_j}\,\sigma_j .
```

The Pauli anticommutators give $V_k^\dagger V_k=I$. On averaging, all cross terms vanish since the rows of the sign table are orthogonal and centered. One uniform four-state control, a controlled unitary and a partial trace implement this exactly even for irrational weights. The link can also make the output uniform within each sector by a random cyclic permutation with a uniform control. The entire procedure admits a unitary extension under the stated resources. It does not recover the supplied state for free.

## 3. Least supply at one common minority fraction

Fix an endpoint sign choice. Take the upper concave hull of the points $(0,0),(1,1)$ and every $(g_e,w_e)$. This is the pointwise smallest feasible curve for those signs. All horizontal coordinates are rational. Use a common denominator $D$ and take successive increments at the grid $j/D$. They form nonnegative decreasing eigenvalues summing to one, so the hull itself is physically attainable. Maximizing the entropy of the supply relative to uniform size is equivalent to minimizing the deficit $\log_2 D-S(\tau)$. For slopes $r_i$ over lengths $\ell_i$, the deficit is $\sum_i\ell_i r_i\log_2 r_i$ with the continuous value at zero. A curve lying everywhere higher has no smaller deficit. Indeed split two curves on a common grid. Partial sums of the first spectrum dominate those of the second, which implies the inequality for every sum of positive parts $`(p-u)_+`$ by taking the largest shifted prefix sum. Convex functions follow by piecewise linear interpolation at the finitely many eigenvalues.

When all readers share fraction $\delta$, the choice of signs can be eliminated altogether. Write $M=\max_e w_e$ and

$$
R=\max_{\text{negative cycles }C}\min_{e\in C} w_e,
$$

with zero for no such cycle. The least common supply is the upper concave hull of

$$
(0,0),\quad(\delta,R),\quad(1-\delta,M),\quad(1,1).
$$

Indeed $L_\tau(1-\delta)\ge M$ is necessary even for matched links. The links with $w_e>L_\tau(\delta)$ are precisely those that cannot afford a reversal. They are simultaneously consistent exactly when $L_\tau(\delta)\ge R$. The two inequalities suffice for the same sign choice.

Take a square with one negative sign, three perfect links and the remaining visibility $2/3$. Set $\delta=1/4$. We get $M=1$ and $R=1/2$. The least spectrum is $(1/2,1/4,1/4,0)$ with deficit $1/2$ bit. By comparison, if each link can be supplied separately, the largest required output deficit is $\max(\log_2(4/3),d(1/2\Vert1/4))=\log_2(4/3)$. The same two-block states suffice separately as inputs by the controlled construction. The extra cost is forced by having to be ready for either route.

## 4. A network without one least spectrum

Use two senders with two readers. The minority fractions are $1/8$ and $1/4$. The first sender has a perfect link to both readers. The second sender uses visibility $2/3$ to the first and $5/6$ to the second. Set one sign negative. The two best ways of spending the required reversal give distinct minimal curves.

* Reverse on the weaker first-reader link. The hull has interior points $(1/8,1/2)$ and $(3/4,1)$. Its spectrum in eight slots is $(1/2,1/10,1/10,1/10,1/10,1/10,0,0)$.
* Reverse on the weaker second-reader link. Use $(1/4,3/4)$ and $(3/4,1)$. The spectrum is $(3/8,3/8,1/16,1/16,1/16,1/16,0,0)$.

The first has less entropy deficit. The second has smaller top eigenvalue. Neither dominates. Every feasible curve must be at least one of the two, since paying for a perfect reversed edge also covers its weaker companion. A curve below both reaches neither $1/2$ at $1/8$ nor $3/4$ at $1/4$, which would leave a negative cycle. Hence no least feasible supply exists in the operational ordering. A single scalar entropy comparison does not settle what this observer can do. For example the full-rank supply $(0.97,0.01,0.01,0.01)$ has more than a bit of deficit, but it cannot reach unit mass on three quarters of its directions. It fails both examples with perfect links.

## 5. The spectral width needed by a prepared register

Let $\tau$ initially be a Gibbs state at inverse temperature $\beta>0$ with finite energy span $\Delta$. Its largest eigenvalue divided by its smallest is $K=\exp(\beta\Delta)$. The mass in a fraction $g$ cannot exceed $Kg/(Kg+1-g)$, by bounding the ratio of the two average populations by $K$. A two-level register with the top fraction of states at the lower energy attains it for rational $g$. Thus a finite-width supply cannot concentrate unit mass into a proper subspace under these deterministic operations.

For the common minority fraction, allowing a choice of finite dimension, degeneracies and energy levels, the exact least ratio is

$$
K_{\min}=\frac{\max(1,R/\delta,M/(1-\delta))}
{\min(1,(1-R)/(1-\delta),(1-M)/\delta)}.
$$

Use infinity if the denominator is zero. These are the first and last slopes of the common concave hull. Every larger curve has at least that initial slope and at most that terminal slope. For finite ratio the optimum spectrum is Gibbs for energies $-\log p_i/\beta$ up to an additive constant. This is a preparation constraint. The subsequent operations in this model can change the register energy. A Gibbs preparation used this way is distinct from the [common equilibrium restriction](Record.md) where all interactions conserve the total bare energy.

## 6. Missing dynamics

This answers which prepared resource suffices in one restricted finite laboratory. It leaves open what prepares it and how much must be renewed when readers keep records. [Simultaneous readers](Batch.md) gives an exact answer for several outputs that survive together. Sequential use with recovery changes that problem. An interacting Gibbs background is a separate extension. The construction uses established majorization ideas. No conclusion about an ultimate universal law, experimental confirmation or priority is asserted.

