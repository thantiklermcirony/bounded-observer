# Which temperature differences can a reader use?

**Bounded Observer R536 · Finite energy and record accounting**  
[Replay](thermal.py) · [Derived data](thermal.csv) · [Results](thermal.txt) · [Optional trajectory reconstruction](thermal_worlds.py)

A region can be a hundred times hotter than another and contain almost nothing. Even a large temperature difference can be useless to a reader who cannot tell which load is warm. Two quantities matter here. How much energy do the regions contain? What can the reader actually predict about the temperatures before committing its action?

## 1. An exact result for a finite controller model

Consider positive temperatures $T_i$ of noninteracting finite loads with fixed positive heat capacities $c_i$. Use $k_B=1$, $U_i=c_i T_i$ and $S_i=c_i\ln T_i+\mathrm{const}$. Let $C=\sum_i c_i$, $w_i=c_i/C$. The reader gets a finite record $Y$. Based only on this record it chooses entropy increments $s_i(Y)$, with $\sum_i s_i(Y)\ge B\ln 2$. The terminal temperatures are $T_i\exp(s_i/c_i)$. Score the initial minus terminal total load energy as work. Negative scores require energy input. Assume integrable temperatures, ideal access to every such schedule, no volume or other hidden resource change, and no additional losses. These are substantial premises.

The load $B\ge0$ is a required entropy deposit in bits. One interpretation is an independent fair memory of that size restored to a pure state with degenerate energy levels and no other entropy sink. This is a specified load. A seven-bit controller does not automatically have to deposit seven bits. Side information, used correlations and physical implementation matter. R528 and R529 bound archived correlations under their own assumptions. Those state bounds alone do not account for a reset. See [Reeb and Wolf](https://arxiv.org/abs/1306.4352) on the additional finite-bath terms.

Put $t_i(y)=\mathbb E[T_i\mid Y=y]$, $A(y)=\sum_i w_i t_i(y)$ and $G(y)=\prod_i t_i(y)^{w_i}$. **The best expected work in this class is**

```math
W^*(B;Y)= C\left(\mathbb E A(Y)-2^{B/C}\mathbb E G(Y)\right).
```

It is positive exactly when $`B<C\log_2(\mathbb E A/\mathbb E G)`$. This concerns an expectation. Some individual decisions can cost energy. If energy borrowing is forbidden or the reader can see further outcomes during the action the optimization changes.

**Proof.** Conditional on the record, the weighted geometric mean of the terminal mean temperatures is $G(y)\exp(\sum_i s_i/C)$. Their arithmetic mean is at least this much. Equality at the smallest allowed deposit is attained by $s_i=c_i\ln(2^{B/C}G(y)/t_i(y))$. The achieved **conditional mean** temperatures agree. Individual temperatures need not. With full temperature information and zero deposit this gives the usual reversible finite-source work formula. See [Johal on two finite reservoirs](https://arxiv.org/abs/1404.2896). Attainability in this calculation means that the entropy schedule is allowed by definition. A microscopic machine implementing that schedule has not been derived.

**Which details may the record forget?** A coarser record gives the same optimum as full information precisely if on each of its occupied values the temperature vectors lie on a single positive ray, up to null events. The full-information optimizer is unique by equality in the arithmetic and geometric mean inequality. A conditional optimizer can attain it almost surely exactly when all ratios $T_i/G(T)$ are already determined by the record. Thus a common scale is dispensable for choosing the schedule. The scale still sets its energy yield. This conclusion uses constant capacities and this particular action class.

For two equal loads $c$ with temperatures $A\pm\Delta$ in random order and a symmetric sign error $p$, the zero-work limit in entropy bits is
$$
-c\log_2(1-(1-2p)^2\Delta^2/A^2).
$$
For temperatures 4 and 1, $c=10$, the limit falls from 6.44 bits at perfect identification to 1.36 bits at one wrong identification in four, to zero for a random guess. Conversely at ratio 100 with *fixed total energy one*, changing the hot share of heat capacity from 50% to 0.1% cuts ideal full-information work from 0.802 to 0.086.

## 2. A prediction test on an expanding toy system

A project simulation used the ratio of the hottest eighth of local neighbourhoods to the coldest eighth. These overlap. Summing their energies would count some bodies repeatedly. The following calculation uses a disjoint, held-out alternative. The model starts with coordinates, a step size and a gravitational law. None follows from the One Law.

The independent reconstruction starts 32 clouds per spatial dimension $D=3,4,5$. Each has 64 equal masses in a unit ball. Velocities have common translational and scalar expansion modes removed. Kinetic energy is 64 and softened pair potential energy is −64. Each pair contributes $-g(r^2+e^2)^{-(D-2)/2}$ in the potential, with $e=0.1,0.2,0.3$ respectively. A radial wall contributes $`50(r-1.2)_+^2`$ per body. Velocity Verlet steps are 0.01, 0.01 and 0.005. The first eight initial states in each dimension were cross-checked against the earlier simulation through the last confined step. Positions and velocities matched at time 32. Here the wall is removed **after** finishing that step. The earlier convention removed its last half kick. Chaotic later trajectories and medians need not agree.

Keep the clouds confined through time 32. Measure there, then compare four continuations to time 96 on the same initial clouds.

- **Release** removes the wall and keeps mutual attraction. Switching off the wall removes its stored potential. This energy is logged separately and never counted as reader work.
- **Closed** retains both wall and attraction.
- **Coast** free-streams from time 32. This changes the Hamiltonian and serves only as a kinematic control.
- **Restored** removes the wall and rescales speeds to restore its potential as kinetic energy. This is an artificial control for the switch.

At each observation choose the tightest eight-body neighbourhood by minimum radius to the eighth member including the centre, remove it and repeat until all 64 are assigned. Use only positions to group, and split each octet into two fours by immutable body index. In each four remove mean velocity and the best scalar expansion along the centred positions. Its residual kinetic energy is $E$. The number of remaining quadratic modes is $3D-1$. Assign a hypothetical positive-capacity load $c=(3D-1)/2$ and $T=E/c$.

Rank the octets by one four's energy. On the **other** four sum the energies in the top and bottom halves, giving $H,L$. The action chooses the top four octets, one of 70 possibilities. Multiply these load temperatures by $a/1.5$ and the others by $1.5a$, with $a=2^{B/(8c)}$. The deposit is exactly $B\ln2$. The score is

$$
W_B=H+L-a(H/1.5+1.5L).
$$

Report the average of the two mirrored splits per cloud. These are alternate trials, never two revenue streams. Results at $B=0,7$ include the losses. Seven is a stress load suggested by the size of the mask. It is neither a measured reset cost nor an accounting of the position-dependent routing. The held-out bodies prevent directly selecting lucky large kinetic samples and then cashing out those very samples. Motion and positions can still be correlated.

**Fixed membership** uses exactly the released endpoint but keeps time-32 octets and split assignments. It recomputes their local flow and ranking at time 96. This distinguishes access to newly close neighbours from carrying the same material contacts along. Neither comparison prices finding, transporting or reconnecting the loads.

## 3. What survived and what failed

Medians over 32 matched initial clouds per spatial dimension follow. Scores are energy units on the scale where the initial kinetic energy is 64. These are numerical diagnostics under the stated positive-capacity substitution.

| At the final time | $D=3$ | $D=4$ | $D=5$ |
|---|---:|---:|---:|
| Old hot/cold ratio after release | 19.79 | 376.66 | 579.97 |
| $W_7$ after release | 0.06466 | 2.54267 | 8.21718 |
| $W_7$ closed | −4.75122 | −9.18229 | −14.62625 |
| $W_7$ coasting | −0.00048 | −0.00037 | −0.00012 |
| $W_7$ released, fixed membership | −0.78271 | −0.87976 | −0.07081 |
| $W_7$ after restoring the switch energy | 0.09975 | 2.34972 | 8.10610 |
| Positive $W_7$ on release | 21/32 | 32/32 | 32/32 |
| Positive $W_7$ with fixed membership | 0/32 | 8/32 | 16/32 |

**The same released worlds can give opposite answers.** In each dimension the mean and median scores change sign under fixed membership, while every old temperature ratio is identical. At zero imposed load the fixed-membership medians are −0.207, 0.143 and 2.333. The sign change at seven bits must not be extrapolated to all controller costs. The moving groups outperform the fixed ones on 96/96 primary matched clouds. This is evidence of spatially accessible velocity structure in this model, conditional on the permitted grouping.

Release beat confinement on all 96 paired clouds with these interventions. This does not establish that confinement precludes useful work, or that expansion suffices. The three-dimensional advantage is fragile. Its median is smaller than the largest absolute energy residual (0.082) and far below the median switched potential of 1.592. Those are scale comparisons, not error bars. Restoring the switch energy keeps the median positive. Test choices are exploratory, with no formal significance claim.

An early seed-label transcription used 426 instead of 436. We retained the resulting [separate sensitivity set](thermal_other.csv). Its three release medians are 0.126, 2.292 and 8.127, and its fixed medians are −0.789, −0.596 and −0.822. The moving membership advantage holds on 94/96 of these matched clouds. This is a sensitivity check within the same model.

A warning about hindsight is visible even before release. In three spatial dimensions, treating all instantaneous temperature estimates as exact gives a median zero-work load of 5.40 bits. The common two-class rule fitted to the two held-out group means gives only 0.027 bits. After opening those numbers are 48.27 and 9.71 bits. The first comparison treats each noisy sample as a known reservoir. The second uses the same multiplier for every top half and its reciprocal for the bottom half.

## 4. Which part is physically realizable?

There is a simple finite reversible realization of the **zero-deposit score** with energy levels supplied separately. Let two systems have levels $3a$ and $2b$ with integers $0\le a,b\le K$. Let a battery have levels $q=0,\ldots,2K$. Exchange $a,b$ and set $q'=q+a-b$ if that level is allowed. Otherwise leave the state alone. This map preserves energy, and applying it twice returns the exact initial state, including at both boundaries. Its permutation matrix is unitary. With battery level initially $K$ the change in battery energy is
$$
a-b=H/3-L/2=W_0,\qquad H=3a,\quad L=2b .
$$

The script checks 15,742 basis states for sizes 1 through 12. This example is in the family of [swap engines](https://arxiv.org/abs/quant-ph/0502019). For fixed input levels this is deterministic energy transfer. For mixed inputs the battery may acquire entropy and correlations, so its mean energy increase is not automatically reusable work. The level spacings and choice of systems are given. Converting the cloud velocities into those levels with the desired routing has not been demonstrated. Neither have seven-bit reset operations been implemented on the cloud.

A finite whole can therefore contain a battery that charges on one part of its round and loses the charge later. Adding every positive pulse and forgetting the remaining ones gives a false work budget. For the positive-capacity model without replenishment and with initial loads known, repeated mandatory entropy deposits add. At zero or positive total work they cannot exceed $C\log_2(A/G)$ bits in total. Exact return of all load temperatures permits no strictly positive net deposit into those loads. A record recreated from the same correlated inputs need not incur the same entropy bill. These assertions do not prove cosmological expansion or an arrow of time.

Residual kinetic energy after flow subtraction may still include organized or correlated motion. Local thermodynamic equilibrium, positive heat capacity and independent reservoirs have not been established for the attracting masses. In particular, gravitational binding can give [negative specific heat](https://arxiv.org/abs/cond-mat/9812172). A functioning reader would need actual contacts, working time, routing and a complete cycle with the wall switch, memory and battery counted. The two energy scores in the table are conditional diagnostics, not measurements of thermodynamic work from gravity.

## Reproduce

Run `python -B thermal.py` beside the two CSV files, using Python 3.11. This recomputes the [transcript](thermal.txt) without rerunning trajectories. Each CSV stores 576 condition rows from 96 initial clouds. Columns after the dimension, identifier and condition give the maximum sampled energy residual divided by 64, switched potential, overlapping contrast, then the two disjoint energy samples for each octet. The drift is taken over the before, released, closed and restored endpoints with the switch accounted for. Each split tests a different load set, and the paired summary uses one observation per cloud.

The optional [trajectory script](thermal_worlds.py) uses NumPy 2.3.3 and three processes. Redirect its standard output to a fresh CSV for the main replay. Add `--other` for the separate seed stream. Changing numerical libraries or hardware can alter chaotic trajectories. Streams are NumPy default generators indexed by 61000, the stream label, $D$ and batch number 0 through 3 with eight clouds per batch.

In the transcript, ratio, reset*, best7*, net7 and no-load are medians. The starred reset and best7 columns use full knowledge of the held-out energies under Section 1. The pay column counts positive $W_7$. Mean7 is the sample mean. Trained* and bits* use the two sample means $\bar H,\bar L$ in the restricted multiplier class. Minimizing $\bar H/r+r\bar L$ gives $r=\sqrt{\bar H/\bar L}$, trained* equals $\bar H+\bar L-2^{1+7/C}\sqrt{\bar H\bar L}$ and bits* equals $C\log_2((\bar H+\bar L)/(2\sqrt{\bar H\bar L}))$. Those last two fields are fitted scores and do not estimate out-of-sample optimal performance.

