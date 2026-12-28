# A finite battery that prepares the readers and their records

**R359 · Synthetic Hamiltonian and a sharp cost at the preparation stage**

[Simultaneous readers](Batch.md) · [Visible correlations](Joint.md) · [Sequential reuse](Reuse.md) · [Circuit clock](../Inside-R358/Movement.md) · [Calculation](drive.py) · [Output](drive.txt)

Two readers can operate with a population ratio of 33 if their mistakes are allowed to correlate. Independence is possible at 81. Which preparation is cheaper? It depends on what the physical machine has to supply.

Here a battery moves down a ladder and puts its energy into a reservoir. A given reservoir energy can be occupied in several distinguishable ways. This lets the machine concentrate a uniform population into its preferred reader states. **Preparing the ratio-33 example requires at least eleven reservoir directions for the readers alone. The independent ratio-81 example takes nine.** The ordering reverses because the first example places more probability on its most heavily occupied direction. Paying for two fresh signals and two blank answers as well multiplies both numbers by sixteen.

The statements refer to a specific preparation stage. The battery and spent reservoir are isolated from the readers after that stage. We do not infer heat dissipation, a universal thermodynamic price of measurement or the net expenditure after possible recovery.

## 1. The energy shell that pays for the experiment

Use the two simultaneous sign squares in [Batch](Batch.md), with one minority copy in four and required visibility $5/6$. At the preparation stage require a supply $\tau$ of dimension $d$, independent of the later settings. Its largest to smallest population ratio is at most $K$, where $33\le K\le81$. This ratio is defined on the entire **accessible supply**. It does not constrain the program or the spent reservoir. Supplying the readers with the purification or other correlated systems would change the inference.

Start with a uniform $d$-level register for the supply, two uniform signal qubits and two uniform output bits. Require at the end of preparation the state

```math
\tau\otimes |00\rangle\langle00|_{\rm signals}
\otimes |00\rangle\langle00|_{\rm answers}.
```

The sources will rotate their pure signals to the selected states later. The answer bits remain isolated until the sharp reads. One may use arbitrary independent uniform spectators. The initial battery and reservoir occupy one specified pure direction of a fixed total bare energy. At the end the battery must be at one lower, nondegenerate level and the reservoir at one prescribed higher level with $M$ directions. Other pure controls and the clock are in definite states at this boundary. None may serve as extra waste space. All registers used in preparation other than the pure controls, battery and reservoir, are included in the uniform input.

Let $`D_*=16d`$ and let the uniform spectators have dimension $s$. The input density matrix has largest eigenvalue $`1/(D_*s)`$. The final projector onto the most populated accessible direction, with the spent registers left free, has rank $sM$ in the allowed final space. Conservation of spectrum under a unitary therefore requires

```math
M\ \ge\ D_*\lambda_{\max}(\tau).
```

The same proof with $`D_*=d`$ counts the readers alone if signal preparation and blank records are separately supplied. The result allows arbitrary correlations between the prepared supply and the spent systems. They have to be inaccessible in the subsequent experiment.

### An explicit finite construction

For a target diagonal state on $`D_*`$ active directions with probabilities $p_i$, set $`M\ge D_*\max_i p_i`$. On the $`D_* M`$ final directions indexed by $(i,a)$ choose a projection of rank $`D_*`$ whose diagonal is $`D_*p_i/M`$ for each $1\le a\le M$. Such a projection exists by a finite plane-rotation argument. If two requested entries are fractional, replace them by the most unequal pair in $[0,1]$ having the same sum. One becomes zero or one. Continue until all entries are integral, possible because their sum is integral. Start with that diagonal projection and reverse the steps. At each reversal the extreme coordinate has no off-diagonal entries, since its projection length is zero or one. A real plane rotation of the two coordinates therefore restores the two requested diagonal entries, leaving the other entries unchanged.

Map the input directions isometrically onto that projection's range and extend to a unitary within the common total energy shell. The density matrix on the range is the projection divided by $`D_*`$. Average independent sign patterns on the active directions using a fresh uniform control to remove off-diagonal entries. For example, label the directions with distinct binary words and take their sign from the parity of the dot product with a uniform binary word. Isolate the control and reservoir. The active marginal is the requested state. This suffices even when the populations are irrational. Zeros on unoccupied active directions are exact. An arbitrary supply eigenbasis can be restored by a final active rotation.

This is exact for the stated preparation model. It does not prepare a high-purity reservoir autonomously from a thermal state. The initially unique joint direction of the charged battery and reservoir is a resource.

## 2. The price imposed by the two readers

Feed the two channels maximally mixed probes in the mathematical test of [Batch](Batch.md). This tests the channels implemented after preparation. The signal blanks, output bits and programs cannot be drawn upon as spare ordered resources in the link. In particular the link treats the two signals as unknown inputs and does not consult their button labels. On the two forced minority routes the favourable events have probabilities $s_1,s_2\ge3/4$. Write $h$ for the probability of both and $n=1-s_1-s_2+h$ for neither. Their rank fractions are $1/16$ and $9/16$. The upper population ratio and the top eigenvalue give

$$
9h\le K n,\qquad h\le d\lambda_{\max}(\tau)/16.
$$

Indeed uniform inputs and uniform controls replicate the supply spectrum, and a unitary preserves the population bounds in every basis. Combining $n\le h-1/2$ with the first inequality gives

$$
h\ge\frac{K}{2(K-9)},\qquad
d\lambda_{\max}(\tau)\ge\frac{8K}{K-9}.
$$

The sixteen directions of [Batch, section 4](Batch.md) attain both inequalities simultaneously. For real $K$ in this range set $h=K/[2(K-9)]$. Put probability $h$ on label pair $(0,0)$, $(3/4-h)/3$ on each of the six pairs with one zero, and $(h-1/2)/9$ on each remaining pair. Each local label is zero with probability $3/4$. The value $h$ is the largest individual probability. Consequently the exact least integer multiplicity is

$$
M_{\rm readers}=\left\lceil\frac{8K}{K-9}\right\rceil,\qquad
M_{\rm prepared}=\left\lceil\frac{128K}{K-9}\right\rceil .
$$

The second ceiling applies to the whole cost before rounding. In this table the entries happen to be integral before rounding.

| Ratio cap $K$ | Per-direction populations in units of $1/144$ for both, one, neither | $M_{\rm readers}$ | $M_{\rm prepared}$ | Absolute answer covariance in this design |
|---|---|---:|---:|---:|
| 33 | 99, 3, 3 | 11 | 176 | $1/216$ |
| 45 | 90, 6, 2 | 10 | 160 | $1/432$ |
| 81 | 81, 9, 1 | 9 | 144 | 0 |

At 81 the attaining state is a product. The lower bound at 81 uses the stated cap. Independence of the two favourable flags itself implies $h\ge9/16$ even without a cap. Independence of visible answers alone is a different condition. [Ceiling](Ceiling.md) treats the larger-ratio case where that difference matters.

**The three preparations as permutations.** For each pair start from $256$ uniform active directions and a uniform seed of size nine, giving 2,304 inputs. For every label pair in the table assign sixteen times its listed integer weight to distinct output directions carrying that pair, zero signal and answer bits, one of nine spent seed values and one of $M_{\rm prepared}$ reservoir directions. The largest group needs $16\cdot99=1,584=9\cdot176$ slots at $K=33$, and likewise saturates the bound at the other two choices. The initial and final battery levels are distinct. Exchange each input coordinate with its assigned output coordinate and leave other coordinates unchanged. This is a reversible energy-preserving permutation. The uniform seed joins the spent systems.

## 3. A battery with a specified energy scale

Let the battery have nondegenerate rungs $0,\ldots,r$ at energies $j\Delta$ and the reservoir have $2^j$ orthogonal directions at energy $j\Delta$, for $0\le j\le r$ and $\Delta>0$. Launch the battery at $r$, the reservoir at its unique ground direction. The prepared state uses the battery at zero and the reservoir at $r$. The least transferred energy in this architecture is $\Delta$ times the smallest integer $r$ with $`2^r\ge D_*\lambda_{\max}(\tau)`$. An alternative reservoir could have a different multiplicity at the same energy. The ratios 33 and 81 concern the prepared populations and are not being interpreted as Boltzmann weights for these battery rungs.

For $b$ fresh pairs with a **product** supply across pairs, a joint preparation can use one reservoir and one battery. The largest eigenvalues multiply, yielding the exact transfer

```math
E_{\rm transfer}=\Delta\left\lceil b\log_2\!\left(\frac{128K}{K-9}\right)\right\rceil .
```

For the table entries one can simply concatenate the input words and group their outputs by label string, using the whole spent shell. For one pair all three designs use eight rungs. For three independent pairs the costs are 23, 22 and 22 rungs respectively. The limiting difference between 33 and 81 is $\Delta\log_2(11/9)$ per pair. Correlations across the prepared pairs, borrowing the signal preparation apparatus, allowing the battery to finish at several levels, keeping a nontrivial record in the clock, or reclaiming the reservoir during readout changes the resource question.

## 4. One finite motion through the snapshots

The following model exhibits the table entries in a single static Hamiltonian with a program selected at launch. Use one excitation distributed over the modes of each finite register, with one mode per computational value. On each pair there are two four-valued reader labels, two signal qubits, two answer bits, a nine-valued seed, two independent four-valued uniform noise controls, and for each laboratory a button, route and question register. The last six registers have $4,4,3$ possible values per laboratory. This is fifteen occupied registers per pair. Add a clock, the battery, the reservoir and a three-valued preparation program. Thus $Q=15b+4$ excitations are present. The initial resource includes the chosen program and clock state, the charged battery and the low-energy reservoir. The initially uniform registers, many empty modes and the interactions themselves also require physical provision.

Take one pair with $r=8$ to compare all three choices in the very same apparatus. For larger batches provision the desired maximum and, for the comparisons at equal charge, keep the same discharge even if a smaller one would suffice. A program value selects the preparation permutation. The four forward operations are as follows.

1. **Prepare.** Perform the permutation just described. It consults no settings. At tick one the desired reader labels, fresh signal qubits and blank answers are ready. Neither seed nor reservoir is used in the next three operations.
2. **Set the inputs.** Each source uses its own button to rotate its signal from zero to the corresponding pure tetrahedral state with Bloch coordinates $(s_1,s_2,s_3)/\sqrt3$ from [the square](../Inside-R358/Square.md). The two source states are products. The link has no access to these button registers.
3. **Deliver.** Label zero is designated. For a reversed link leave the four labels unchanged. For an ordinary link exchange zero and one. Only physical copy zero has its first axis reversed. The originally designated label always reaches a favourable copy and passes the signal exactly. All other labels implement the required response at visibility $1/3$. In a favourable copy use isotropic depolarization at $1/3$. In an unfavourable copy use depolarization at $-1/3$ followed by conjugation by $X$. The [four-unitary mixture](Supply.md) implements both channels with each local uniform control. Each operation is conditional only on its route, label and noise control. At tick three both receivers are ready, and neither question has entered their dynamics.
4. **Keep the results.** In each receiver use its selected fixed sharp question and copy its two eigenspaces onto the corresponding blank via $P_+\otimes I+P_-\otimes X$. These are local operations. At tick four every pair has two retained records. The states need not be diagonal until the record basis is read.

In particular, the difference in conditional match probabilities between designated and other labels is $1/(3\sqrt3)$ on every cell. The mean visibility is $5/6$. The covariance of matches is $(h-9/16)/27$, giving the table. Both the designated labels and the additional uniform controls are physically present. The samples in distinct pairs use different prepared supplies and controls.

### A clock giving exact intermediate states

Following the transported-basis idea of [R358](../Inside-R358/Movement.md), change the clock to a cycle so that the prepared, delivered and recorded stages each occur at definite times without an outside gate. Put $L=8+2p$, with $p$ a nonnegative integer. Use the four forward operations, $2p$ idle operations, then their four inverses in reverse order. Denote the successive data unitaries by $G_j$, $j=0,\ldots,L-1$. Define $W_0=I$, $W_{j+1}=G_j W_j$, so $W_L=I$. They conserve the bare energy

$$
H_0=\omega Q+\Delta(N_{\rm battery}+N_{\rm reservoir}).
$$

The initial exchange is between states of equal total energy even though the individual battery and reservoir energies change. All logical operations can be extended by identity outside the chosen occupation sectors. With $\hbar=1$ and tick time $T>0$ define

```math
F_{jk}=\frac{e^{2\pi i jk/L}}{\sqrt L},\qquad
H_c=F\,\mathrm{diag}\left(\frac{2\pi k}{LT}\right)_{k=0}^{L-1}F^\dagger,\qquad
U=\sum_j |j\rangle\langle j|\otimes W_j ,
```

$$
H=H_0+U(H_c\otimes I)U^\dagger .
$$

The interaction commutes with $H_0$ and has width less than $2\pi/T$. The clock generator advances by one cyclic position per tick. Therefore the launch at clock zero evolves at integer tick $j$ to $|j\rangle W_j\psi$ up to the bare phase, for any input in the specified energy sector. This uses long-range matrix couplings between clock positions and can involve many registers at once. In particular, intermediate times need not behave like a sequence of localized gates. The exact access restrictions hold for the snapshot maps at the stated ticks. They do not follow from a relativistic separation of devices.

During the record window the logical data agree at every tick from $4$ through $L-4$. At intermediate times tracing out the clock gives a mixture over the corresponding history states with weights $|\langle j|e^{-itH_c}|0\rangle|^2$. For $|t/T-L/2|\le1/2$, each of the seven positions outside the record window is at circular distance at least $p+1/2$ from $t/T$. Summing the finite Fourier series bounds their total probability by

$$
\epsilon_{\rm clock}\le \frac{7}{L^2\sin^2(\pi(p+1/2)/L)} .
$$

At $p=64$ this is less than $0.000381$. Each event probability changes by at most this bound. A binary covariance changes by at most three times the bound, since each of its three probabilities can change. Twice this worst-case shift is below the $1/216$ difference between the endpoint examples. This is a timing bound on model probabilities, without finite sampling or other hardware errors. At time $LT$ the isolated evolution has unwritten the tape and returned the battery energy. Keeping an outside copy or intervening before this recurrence has extra costs.

## 5. What an energy reading misses

For one pair and $r=8$ the same Hamiltonian, in different degenerate program states, has exactly the same total energy distribution for all three preparations. Indeed $U^\dagger$ is identity on the clock-zero launch. The clock has equal spectral weights $1/L$ at $2\pi k/(LT)$, offset by the common $\omega Q+8\Delta$. Even the battery and reservoir **energy-level populations at every time** are the same. Only clock position zero has the charged battery. Every other history position has transferred the same eight units of energy. Tracing out the clock removes cross terms for these populations.

The outputs nevertheless have different correlations. The difference lives in the assignment of directions inside degenerate energy levels and their correlations with the spent registers. This is another case in which an energy average cannot stand in for the state of the apparatus. [R356](../Inside-R356/Self.md) found a different obstruction involving transition amplitudes in a proposed self-coupled source. The present calculation does not model a gravitational field or repair that law.

The proof prices a **prepared snapshot with inaccessible spent systems**. It does not bound what a device could recover by accessing those systems after reading, compressing the records, using feedback, or preparing a correlated later batch. The reservoir initially available, a clock launch, controls, physical couplings and a way of reading in time have all been assumed. The construction does not produce an indefinitely self-renewing observer.

## Checks

[The NumPy calculation](drive.py) constructs the three exact shell permutations at minimum integer capacity and at eight rungs. It checks all 2,304 combinations of visible settings for each, three intermediate nonrational ratios by rotations and dephasing, and the exact clock distribution. Direct diagonalization uses a 272-state conversion block with one charged input and its spent partner. It checks energy conservation, clock transfer, variance and return in that block. The complete many-register claim uses the unitary factorization above. The code does not diagonalize the full apparatus. [Recorded results](drive.txt) are synthetic and contain no laboratory measurements.
