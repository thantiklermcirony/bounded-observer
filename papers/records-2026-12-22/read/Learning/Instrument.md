[All studies](../../ORDER.md) · [Original source](../../collection/Learning/Instrument.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Put the reader in the equations

[Overview](README.md) · [The threshold](Threshold.md) · [Data and methods](Checks.md)

## The system

Keep the [two-site quantum spin field](../Clock-Test/Field.md) at charge 2, thermal length 3, spin degree cutoff $n$, the calibrated coupling $F=2.6e^y-x/r$, $K=0.65$ and the same two candidate transports. This field is separate from the new magnetic reference. Write $V=2e^{x+y}$ for the physical volume of a cell.

A homogeneous longitudinal magnetic field has conserved transverse flux. In a comoving orthonormal frame let $B=B_0 e^{-y}$ and $u=B^2/2$. This supplies a local scalar $y=-\log(|B|/|B_0|)$ relative to a specified launch reference. Its energy per cell is $Vu$. Taking minus the derivatives with respect to $x,y$ divided by $V$ gives pressures $-u,+u$. Set $u_0=0.001$. A conserved pressureless mass $2s$ per cell represents the support and ballast, with density $s e^{-x-y}$. Its rest energy is independent of the two lengths. A perfectly comoving field reference, flux conservation, the launch calibration, the pressureless approximation and sharp sensitivity to the field are inputs. The local scalar does not make the collective coupling below spatially local.

### Clocks

Use fresh copies of the [relative rotor pair](../Clock-Test/Memory.md). Each pair has two branches $P=11k,9k$ with opposite momenta $(P/2,-P/2)$ on its two rotors. An even integer $k$ gives integer momenta. Each has inertia $\kappa NV$ for the effective coordinate with $\kappa=4K$, $N=12k$. The energy is $P^2/(2\kappa NV)$. Share the homogeneous metric across all pairs. Count $N$ matter cells per pair and scale the gravitational action by the same total number of cells. The mean speed $W=10/(24\kappa)$ at launch and relative momentum variance $0.01$ are independent of $k$. Thus the mean kinetic density and both pressures are $2K(1.01)W^2 e^{-2(x+y)}$.

The prior is one uniform phase $\phi$ shared by all pairs. The conditional initial state is a product of equal-amplitude superpositions with that relative phase. At time $y$ the fresh probe's relative phase is $\theta=\phi+2k\chi(y)$ with $\dot\chi=W e^{-x-y}$. The internal readout axes are fixed. No absolute value of $\phi$, rate of rotation, density index, transport label, phase winding or future outcome enters the update. Preparing a shared offset across the bank is a major resource. Independent uniform offsets on every probe would destroy prediction completely.

[Birth](../../collection/Learning/birth.py) starts with equal initial expansion rates. [World](../../collection/Learning/world.py) uses a second preparation later in this note. The geometry evolves with the mean field, clock, support and flux stresses. The field evolves unitarily on the changing geometry. Measurements are represented by correlated quantum registers. There is no collapse of the gravitational source on a selected record.

## A finite reader

The primary calculation takes four events $`y_j=j\,10^{-4}`$ and $k=10^{11}$. At each of the first three events give $m=63$ probes a fixed $X$ readout and another $m$ a fixed $Y$ readout. Record the two plus counts $i,j$ and use the nearest of 256 directions to the vector $(2i-m,2j-m)$. An odd $m$ removes the zero vector. The 4,096 possible count pairs suffice to specify a fixed table. Rounding is half up. Record the direction indices $A,B,C$ in that order.

1. Before receiving $C$, write the prediction $P=2B-A$ in an eight-bit register.
2. On receiving $C$, write $E=C-P$. Every operation here is modulo 256.
3. Write $F=2C-B+E$ and the predicted plus bit for $-64\le F<64$ using signed representatives. The minus bit is the complement.
4. At the fourth event read the sign of a fresh probe along $X$. Its orientation is fixed even if the forecast is changed.

Flip the high bit of $E$ before step 3. The prediction changes sign for every input. A second flip restores the uncorrupted forecast. These are interventions on the record alone. They expose its causal role by design. Learning consists of estimating the missed change in rate from data. The device has a preassigned rule and cannot discover a new update law or repair arbitrary damage.

### How to implement the controls in this model

The following is an added interaction in the homogeneous action. It specifies when the operations fire and accounts for their mean effect. An external laboratory implementation has yet to be supplied.

Use an initially blank degenerate qubit $|0\rangle$ as pointer. At an event $t$ with half-width $b$, prescribe
$$
 H_{\rm add}=\dot y f(y)G,\qquad
 f(y)=\frac{\pi}{4b}\cos^2\big(\pi(y-t)/(2b)\big)
$$
on $|y-t|\le b$ and zero elsewhere. For a probe contact, $G=X\otimes Y_{\rm ptr}$ or $Y\otimes Y_{\rm ptr}$. The integrated rotation is $\pi/4$ in the absence of free precession during contact. The pointer's $X$ readout then copies the chosen sign. The coupling uses the rate of the magnetic scalar. It is an ideal velocity-dependent interaction, distinct from the previous pulse calibrated to a proper duration.

In the homogeneous action the added term is $`-\int f(y)\langle G\rangle\,dy`$. It shifts the canonical momentum of $y$ by $-f\langle G\rangle$ and has no explicit lapse term. Variation in $y$ leaves a source proportional to $`f\,d\langle G\rangle/d\tau`$. During each contact the free Hamiltonian is a scalar plus $kwZ$. The three expectations of $Z\otimes I,X\otimes Y,Y\otimes Y$ start at zero and close under commutation with the Hamiltonian. They stay zero, even for a conditional starting phase. Thus neither the mean kinetic pressure nor the mean geometric source changes during a write. This argument concerns the stipulated semiclassical dynamics. Fluctuations and metric perturbations are uncontrolled.

Store the pointer signs in their $X$ basis. Compute each desired new bit in a fresh degenerate target by replacing $G$ by $2\Pi\otimes Y_{\rm new}$, where $\Pi$ projects onto older records requiring that bit to be one. The pulse gives a controlled $\pi/2$ rotation. Old controls are retained. The interaction commutes with its own generator and the already isolated records. Its mean source is again zero. Different target bits in a layer can be written together. Schedule count, angle, prediction, error and decision layers on disjoint subintervals between the specified contacts. The optional bit flip is the same rotation with an unconditional projector, applied before the register is used. Its branch sign has no effect on the record probabilities.

These projectors specify a reversible embedding on the initially blank inputs. They can be extremely nonlocal. No locality, minimum cost, mechanism for realizing the projectors or bound on signal speed is inferred. Because all controlling registers are kept and only their joint diagonal probabilities are used, sums over classical record strings reproduce the output probabilities of this circuit. No external calculation of the phases enters the gates.

The example uses 379 probes including the target, **454,800,000,000,000 matter cells**, and 464 explicit bits including pointers, counts, three phase estimates, three intermediate or final directions and one predicted sign. It excludes the fabrication and description cost of the gates. It consumes blank memory and does not reset. A mathematical construction with this resource scaling is far from a design for a localized organism.

### Time resolution

The main table uses instantaneous readout. For nonzero width compare the interaction-picture gate to one frozen at its central axis. At any point the angle of that axis moves by at most $2kb\sup|\chi'|$. Integrate the operator-norm difference against $f$. The unitary difference per probe is at most $(\pi/2)kb\sup|\chi'|$ by variation of constants. This also bounds the change in any event probability for a normalized input. Sum the bounds for all contacts. If $\sup|\chi'|\le1$ on the windows, $b=10^{-17}$ costs less than 0.000596 in probability across 379 contacts. This is a conditional sensitivity estimate. The [limit proof](Threshold.md) allows $kb\to0$. Neither statement establishes that nature provides such switches. A finite-width competitor who can extract the time profile is outside the instantaneous upper bound.

## A change in the reader that the world can see

At fixed flux and clock density choose two ballast levels and impose the initial constraint with $H=h$ in each release. The phase of the first prediction error is $\theta_3-2\theta_2+\theta_1$. The uniform launch offset cancels. For repeated preparations its complex exponential is measurable by multiplying independent estimates of $e^{i\theta_3}, e^{-i\theta_2}, e^{-i\theta_2}, e^{i\theta_1}$, using independent copies for both middle factors. Each complex estimate can be obtained as an $X$ sample plus $i$ times a separate $Y$ sample, conjugated when required. Reusing one noisy middle factor twice would introduce bias.

At cutoff 8 in the left transport, the initial stress formula gives $-4.96734$ and $-8.09282$ radians to leading order for $s=0.001$ and $0.033$. Direct evolution gives $-4.96415$ and $-8.09058$. Their circular difference is $-3.12643$ radians. Both transports at cutoffs 8 and 9 give a cosine of the difference below $-0.9998$. [Measured in the model](../../collection/Learning/change.txt)

The load settings were selected after exploring the response. The initial expansion rate also changes through the constraint. This is a comparison of preparations. It is not the instantaneous addition of mass to an otherwise fixed spacetime. A physical test would need independently calibrated dimensionless units, a realizable source and reader, and an alternative model's response to the same intervention. A programmed oscillator can be made to copy this response as well. This is a test of a specified coupling and offers no exclusive prediction against Einstein gravity, which was used in deriving it.

## A second experiment with finite contacts

Take $h_0=W$, set $H_0$ by the constraint, and take $s=0.001$. Use equal prior weights for four fractions $0,1/3,2/3,1$ of matter sectors evolving under transport R, the others under L, all sharing one geometry. These are chosen preparations. Use $k=6,520,000$, $b=10^{-8}$ and events $y=0.11850,0.11925,0.12000,0.12075$. The [full probe and pointer amplitudes](../../collection/Learning/contact.py) evolve across each finite contact. The mean action argument above makes it possible to compute them on the already solved geometry.

| Change at cutoff 8 | Ignore error | Use error |
|---|---:|---:|
| Baseline | 23.27% | 78.44% |
| Double flux energy | 21.18% | 78.16% |
| Delay the fourth reading by 0.0000005 in $y$ | 77.78% | 21.72% |
| Broaden every contact to $10^{-6}$ | 50.00% | 50.00% |
| Reduce $k$ by a factor of 100, adjusting inertia with it | 80.95% | 78.22% |

These use [400,000 simulated training records per row](../../collection/Learning/test.txt) and the conditional probabilities of the independent fourth sign. The nominal standard error is at most 0.08 percentage points for each average. A failure of the steady rule here says little about the best possible two-time reader. The primary experiment's upper bounds concern its own ensemble alone.

The slow case illustrates why a history is valuable only in relation to the question and the reader's noise. If the true correction is small, amplifying the noise from the third estimate can be worse than discarding that correction.
