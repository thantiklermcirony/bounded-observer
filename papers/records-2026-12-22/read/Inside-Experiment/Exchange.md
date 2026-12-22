[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Experiment/Exchange.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A reply in the same evolving space

[Guide](README.md) · [Field equations](Evolution.md) · [Internal action](Action.md) · [Calculation](../../collection/Inside-Experiment/meeting.py) · [Output](../../collection/Inside-Experiment/meeting.txt)

The initial data contain two energy-bearing pulses and two blank material registers and two blank signal tags. There is no instruction sent from outside once evolution begins. The return pulse is already travelling towards the second station. Whether it can carry the answer depends on when it meets that station.

## 1. Clock, energy and protocol

Use the finite periodic example of [Evolution](Evolution.md). Station A is centered on $z=0$, station B on $z=0.5$. Each controlling density is the normalized bump of halfwidth 0.08. The receiving profile is one on that support and tapers by a squared cosine to zero at distance 0.12. The two beam centers start at $-0.30$ and $1.90$, with halfwidth 0.11. All distances are label coordinates. Physical lengths evolve.

In [the action](Action.md) set the base mass per material label to $0.006$, clock inertia to $0.003$ and initial clock momentum to $0.003\nu$. Thus the clock coordinate is $C=C_0+\nu t$ on the encoded branch. Its contribution to the mass per label is $0.0015\nu^2$. For $\nu=1$ **one fifth of the initial material rest density belongs to the clock**. Changing its rate at fixed inertia changes the gravitational initial data. In the baseline each beam has initial integrated energy 0.001 per coordinate transverse cell. These are freely chosen normalized scales.

The active gate at B is one on $|C-0.81|\le0.27$ and zero for $|C-0.81|\ge0.36$. On the intervening band let $s=(|C-0.81|-0.27)/0.09$ and $x=\sin^2(\pi s/2)$. Use $(1-x)^2(1+2x)$. This is a twice continuously differentiable plateau. The gate is a function of the local clock coordinate in the action. In the code the solved clock trajectory is substituted exactly.

1. A prepares a sign $\xi=\pm1$. The right-going beam crosses A and acquires angle $g\xi$ through the station's write density.
2. B records the beam through its own active clock window. Its angle is retained along that material line. If the complete pulse crosses in the plateau, this angle is $g\sin(g\xi)$.
3. The left-going beam crosses B and takes the current recorded sign. If it comes too early the tag is blank.
4. A records that returning tag in a second register. The original sign remains in a separate register for comparison.

At gain $g=\pi/2$ each complete transfer yields the original sign when the sine of its angle is read. The normalized pulse label counts and station integrals, not equal coordinate flight times, yield this result. The model has continuous prepared classical angles and local conjugate momenta. In the ideal preparation the interaction changes the angle with zero pressure or mass increment from that change. [Action](Action.md) shows how this property can fail. Such a preparation cannot simply be assigned to quantum operators with nonzero commutators.

## 2. One evolution and a competing law

[meeting.py](../../collection/Inside-Experiment/meeting.py) evolves eleven periodic functions. Five specify the metric and its first derivatives, two follow the actual beam labels, and four are the angle transports. The massive and null densities are reconstructed by exact transport identities. The ordinary geometry uses $\kappa=1$, $\Lambda=0$. The comparison uses $m(X)=X+50X^2$. As explained in [Selection](Selection.md), this is a competing reduced response, with no assumed theory beyond this symmetry class.

| Central label crossing in proper time | Einstein | Quadratic mass |
|---|---:|---:|
| Right beam crosses A | 0.302340 | 0.301987 |
| Right beam crosses B | 0.816038 | 0.813655 |
| Left beam crosses B | 1.449127 | 1.441861 |
| Left beam returns to A | 1.990742 | 1.977432 |
| Retained sign at B and A | +1, +1 | +1, +1 |

The times refer to central labels. Loading is complete only after the trailing labels have passed. The Einstein run at time 1.98 has a final angle of only 0.5703, despite the incoming reply having already reached A. By 2.31 the angle is 1.5708 and remains there to the simulated end at 2.64. The system is periodic. Later contacts could modify the records.

## 3. Controls kept in the comparison

- Reversing the sign reversed the four angle fields to numerical accuracy and left every geometry and label value unchanged. Turning the coupling off gave blank records in that very same geometry.
- Moving the return pulse center to 0.95 produced a blank reply despite a correct eventual record at B. Moving it to 1.25 produced a partial answer of about 0.524. This change also changes the required initial expansion.
- Shifting the clock phase by 0.8 gave two blank records at identical gravity. Increasing its rate to 1.5 at fixed inertia, including its extra mass, gave a final sine of about 0.084 and changed the central return time to 2.026.
- Dropping the radial pressure in the Einstein evolution drove a constraint residual above 0.01. Omitting the required mixed term from the quadratic tide gave a residual above 0.00005 at 1,000 grid points. Both altered systems could still return the correct sign. Checking the message alone would miss the error.

The centered periodic derivative is fourth order with a classical four-stage Runge–Kutta step. The initial primitive uses Fourier integration with equal discrete beam masses and the Nyquist mode removed. Three grids have 250, 500 and 1,000 points. The maximum sampled constraint residual dropped from $2.16\times10^{-4}$ to $1.49\times10^{-6}$ for Einstein and from $1.69\times10^{-4}$ to $1.07\times10^{-6}$ for the competitor. No residual was projected away. Events use linear interpolation on a fixed material line. The grid study is evidence of convergence, not a certified enclosure.

## 4. What the exchange does and does not supply

The beam, initial stored energy, working clock, two material registers and reply all coexist in one evolving classical geometry. Their initial configuration and the interactions are part of the law and initial data. This calculation does not create the reply carrier from the receiver's fuel. The [spherical detector](Shell.md) instead spends a rest-mass reserve to create an escaping reply. The [internal quantum experiment](Internal.md) treats a finite Hamiltonian and clock after delivery of an input. Neither calculation can be substituted for a complete quantum version of this exchange.
