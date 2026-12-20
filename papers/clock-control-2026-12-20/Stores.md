# Can a source switch, return and keep its phase?

[Illustrated guide](When-the-Meter-Returns.pdf) · [Positive streams](Actuator.md) · [Six tidal controls](Tides.md) · [Reversible tick and numerical checks](Stores.py) · [Output](Stores.txt)

A store that always sends out the same amount appears to destroy information about what came in. The other stream solves that problem. It carries away the difference as a deficit. After a return trip the centre can reverse the change using the program that initiated it.

**[P] A finite discrete construction.** One fixed reversible tick makes both signs of all six sampled stress patterns of [Actuator, section 4](Actuator.md), with the same gains. No pulse sequence is applied from outside during a run. A central qubit can control the sign coherently. A local device halfway to the end can either retain a perfectly readable record or return to its initial state and give the central qubit a relative phase of $\pi$. We derive the phase from the order in which four packets arrive.

The conclusion concerns a lattice model with specified conserved energy and momentum. All states obey the conservation laws on a periodic line. A compact straight apparatus uses a restricted sector and the stationary tension of Actuator. The clock is supplied and the conserved energy is a charge of the tick. Section 6 explains why it cannot also be the Hamiltonian generating that tick. No gravitational interaction is used to create the phase.

## 1. What each station can do

Let $x=x_c+sw$ with $|w|=1$ or $\sqrt2$. Use $c=1$ for the speed limit. A microtick lasts $\Delta=1/8$, the coordinate speed is $v=1/2$ and a link has coordinate length $d=v\Delta=1/16$. A packet moves one link per microtick, giving physical speed $v|w|<1$. At each vertex the two arriving registers have integer occupations $p,l$ for right and left. Each ranges from 0 to $2N$, where $N=90$. Each quantum carries energy $\varepsilon=1/480$ and spatial momentum $\pm\varepsilon v w$. Its squared mass is $\varepsilon^2(1-v^2|w|^2)>0$. A stationary store labelled $m$ has energy $2\varepsilon m$ and zero momentum, with $0\le m\le 2M$, $M=240$.

Preserving local momentum forces the same change $k$ in both occupations. Energy conservation then forces the map
$$
 (p,l,m)\longmapsto(p+k,l+k,m-k).
$$
All allowed outputs lie on one integer interval
$$
 L=\max(-p,-l,m-2M)\le k\le H=\min(2N-p,2N-l,m).
$$
We use two gates.

* **Outer store.** Take $k=2N-p-l$ if allowed, otherwise zero. When allowed the output packets are $(2N-l,2N-p)$. Applying the same rule again gives the original three inputs. The fallback cannot collide with a changed output because the inverse move there is allowed.
* **Centre.** For an integer instruction $r$, take $k=L+((r-L)\bmod(H-L+1))$. This is cyclic translation by $r$ along the ordered list of all states with the given energy and momentum. Translation by $-r$ is its inverse. There is no wrap on the intended histories.

At a vertex without a store the packets pass through. On the periodic line the tick scatters at the vertices, sends each outgoing register along its link and advances a local clock as described below. All these are permutations. In particular, for arbitrary inputs the total quantities
$$
 E=\varepsilon\sum_{\rm links}(p+l)+2\varepsilon\sum_{\rm stores}m+E_{\rm fixed},
 \qquad P=\varepsilon v w\sum_{\rm links}(p-l)
$$
are conserved. Here the link counts refer to the two packets in transit, one in each direction. The fixed energy includes stationary hardware. On the ring $P$ is the conserved signed longitudinal momentum with the indicated orientation.

Promote the permutations to matrices on orthogonal occupation states. The maps are unitary, commute with the two diagonal charges and have range one link in either time direction. The clock, program, sign and any marker occupy degenerate stationary levels in this accounting. The construction assumes those levels and the collision rules. There is no dissipative test of which packet arrived.

## 2. One initial program

Put stores at indices $-2,0,2$. The flight time to either outer store is two microticks. The initial occupations and stores are $N,M$ everywhere. A stationary program at the centre contains a cyclic word of $K+1$ entries

```math
 (b_0,\ldots,b_{K-1},0),\quad b_j\in\{-1,0,1\}.
```

Use a four-state counter $c$ starting at zero, a sign label $\sigma=\pm1$, and a fixed strength $g$. Set

```math
 u=(7,11,-11,-7),\qquad
 r=\sigma g\,u_c\,(b_{\rm first}+b_{\rm last}).
```

Apply the centre gate controlled by this instruction. Increment $c$ modulo four and rotate the word one place left on the wrap. This rule is the same at every tick. Every control can be read locally, and undoing the rotation and decrementing the counter restores the controls for the inverse gate. A longer program uses more memory. A direct implementation has $K+1$ three-state registers, a four-state counter and one sign qubit at the centre.

For a single axis use $g=2$. For a mixed control take two crossing lines with a common centre. Use $g=1$ on both and opposite signs, controlled locally by the **same** sign register. The two kinds of carriers pass through each other independently.

**Why the program works.** For integer tick $j=4i+c$, define the intended deviation $h_j=\sigma g u_c b_i$, extending the finite word by zeros. Within the cycle the instruction is $r=h_j+h_{j-4}$. If the centre sends $N+h_j$ along both outgoing links, then two ticks later the right store receives $(N+h_j,N)$. It outputs $(N,N-h_j)$, increasing $m$ by $h_j$. The left store does the reflected operation. Neither sends any deviation farther outward. At tick $j+4$ the centre receives $N-h_j$ in **both** inputs. The increment prescribed at this tick gives exactly $N+h_{j+4}$. This proves the claim inductively from the uniform initial condition, including overlapping pulses.

Put $Q_j=\sum_{i\le j}h_i$. Just after collision $j$ the stores read
$$
 m_0=M-Q_j-Q_{j-4},\qquad m_{\pm2}=M+Q_{j-2}.
$$
Indeed the central store changes are $-r$ and each outer change is $h_{j-2}$. The four-entry shape has partial sums $(7,18,7,0)$, so $|h_j|\le22$ and $|Q_j|\le36$. Mobile occupations lie between 68 and 112, the centre between 168 and 312 and the outer stores between 204 and 276. These bounds also justify every move used in the induction.

After $4(K+1)$ ticks, every packet, store, counter and program entry is back in place. The last zero block accommodates the last return. The sign qubit stays available. The source will repeat if allowed to run. An isolated one-shot source would have to leave something different at the end, for instance a stop flag.

## 3. Where the end forces go

Use eight links between indices $-4$ and $4$. Identifying the ends gives the ring above. Alternatively put local reflectors at the two ends of a straight interval. Each reflector sends its arriving occupation back unchanged. These operations are local and reversible on the entire interval Hilbert space.

For **every** prepared branch, each reflector sees the fixed occupation $N$ at every tick. This follows from section 2, independently of the sign and program. Consequently cutting the ring and reflecting instead of continuing through the seam gives identical histories. The span of the prepared cycles, including their time translates, is invariant. No communication across the cut is used.

On this span each end receives an outward impulse of magnitude $2N\varepsilon v|w|$ per tick. The stationary support in [Actuator, section 1](Actuator.md) supplies the balancing inward impulse. Its physical tension is
$$
 S=2N\varepsilon v|w|/\Delta=2Fv^2|w|,\qquad F=N\varepsilon/d=3 .
$$
The support can have positive rest energy per physical length greater than $S$. The momentum balance is local on this sector, including at both ends. Outside this sector a fixed tension need not balance the impacts. Reflectors alone preserve energy but do **not** conserve the momentum of arbitrary incident packets. We have not built microscopic moving walls that absorb a general disturbance.

There is a reason to specify this restriction. In a closed bounded interval with symmetric conserved stress, zero exterior flux and energy dipole $`D=\int xT^{00}\,dx`$, one has $D(t)-D(0)=tP$. A bounded $D$ and constant $P$ force $P=0$. Thus free choice of nonzero total momentum over all states would be incompatible with these conditions. The prepared straight histories have zero total momentum. The position on the periodic line does not define a single-valued dipole with the same identity.

## 4. What stress is reported?

The cell tick specifies packet counts. To compare with a continuum stress one must also say where the energy is within a link. Use the following **additional interpolation rule** on each basis history.

* A slot carrying $n$ contributes a uniform packet of coordinate length $d$ and line energy density $n\varepsilon/d$, moving at speed $\pm v$ along $s$. Its front leaves the vertex at the start of the tick and its tail one tick later. At fraction $z$ along a link the right-moving density changes from the old slot to the new one at time $z\Delta$ within the tick. The left-moving change occurs at $(1-z)\Delta$.
* A store changes linearly between its before and after energies during the same tick. The moving components of stress are the energy density times $(1,\pm vw_i,v^2 w_iw_j)$ for $(00,0i,ij)$. The support is stationary.

For a change $k$, the outward minus inward energy rate is $2k\varepsilon/\Delta$ and the store rate is its negative. The two momentum changes cancel. The flux through either end is constant and balanced by section 3. This gives a conserved positive material stress on each prepared history, with future causal energy flux. It specifies a reporting map from the discrete histories. It does not specify a quantum evolution continuously within a tick.

For one positive axial pulse define $q$ by $q(0)=0$ and $q'=\varepsilon h_j/\Delta$ on slot $j$. The values at the five successive knots from zero to $\tau=4\Delta=1/2$ are
$$
 (0,7,18,7,0)/240 .
$$
Outside that interval $q=0$. The transfer formulas of [Actuator, sections 2 and 3](Actuator.md) now follow from the packet delays, with $T=2\Delta$ and $a=2d$. A continuous piecewise linear command suffices because its weak first derivative is the slot rate. The signed change about the reference has the exact form
$$
 \delta T^{00}=\partial_i\partial_j f_{ij},\qquad
 \delta T^{0i}=-\partial_t\partial_j f_{ij},\qquad
 \delta T^{ij}=\partial_t^2 f_{ij}.
$$
Here $f$ is the line distribution of $w_iw_j\psi$ with

```math
 \psi(s,t)=v\int_{|s|/v}^{2T-|s|/v}q(t-u)\,du
 \quad (|s|\le a)
```

and zero beyond. Differentiating the moving endpoints of the integral gives the packet densities, currents and stresses. The jumps of $\partial_s\psi$ give exactly the three store changes. Total energy, momentum, angular momentum and energy dipole changes vanish.

**How the four integers were chosen.** Only two weighted integrals of the command enter the sampled columns. In units $x=t/\tau$, a piecewise linear shape with knots $(0,A,B,A,0)$ at quarter intervals has

```math
 \int_0^1 q(\tau x)\,dx=(2A+B)/4,
 \qquad \int_0^1\min(x,1-x)q(\tau x)\,dx=A/8+5B/48 .
```

Equate these to $1/30$ and $11/960$ for the smooth command of Actuator. This gives $A=7/240$ and $B=18/240$. The program uses their differences in packet units. This is deliberate calibration. Higher time moments need not match.

In the [sampling windows of Actuator](Actuator.md), the axial line through an integer site contributes only the centre value $\psi(0,\tau)=v\tau/30=1/120$. At the half-offset between axes $i,j$ cross $w=e_i+e_j$ and $w=e_i-e_j$ with commands $q/2,-q/2$. The two mixed contributions add to

```math
 \int\psi(s,\tau)\,ds=2v^2\tau^2(11/960)=11/7680 .
```

The diagonal point windows miss both mixed lines. All other time samples of the single-pulse potential vanish. Thus with the same sampling convention all six source columns are those of [Tides, section 2](Tides.md), multiplied by the corresponding gain. The checker integrates the actual packets and stores against each stress window before comparing with the independent discrete derivatives. The time and space windows are part of the claim. A matching coarse source does not imply equality of the full continuously resolved fields.

## 5. A branch record or a phase

Use one positive word entry followed by the zero block on an axial device. Start the sign register in $\alpha|+\rangle+\beta|-\rangle$, where the labels denote the two commands. With no marker the bare permutations introduce no phases. During the two-way trip the rest of the apparatus contains which-command information. At tick eight the mechanical states coincide exactly and the initial superposition is restored, including its coherence with any untouched reference.

Now put a stationary degenerate marker at the **right outer store**. In each tick before scattering, let the deviation $x=p-N$ of its arriving right-moving packet control a unitary on the marker. This does not alter the occupation. The rule is local, invertible and independent of the clock and sign. In ticks 2 through 5 the two input sequences there are

```math
 \begin{array}{c|rrrr}
 +&14&22&-22&-14\\
 -&-14&-22&22&14
 \end{array}
```

and the other deviations there are zero.

**Keeping a mark.** Start a three-state memory in 0. For $x=14$ swap 0 and 1. For $x=22$ swap 1 and 2. Otherwise do nothing. The positive branch leaves the memory in 2, the negative in 1. At the end the reduced sign has zero off-diagonal entry. The mechanics returning did not erase this record.

**Returning the marker.** Use a qubit with Pauli matrices $X,Z$. Choose the fixed rule
$$
 U_{14}=X,\quad U_{22}=Z,\quad U_{-22}=ZX,\quad U_{\rm other}=I .
$$
The time-ordered products, with earliest on the right, are
$$
 U_+=(ZX)ZX=-I,\qquad U_-=XZ(ZX)=I .
$$
Every initial marker state returns, even a state entangled with a spectator. The sign becomes $-\alpha|+\rangle+\beta|-\rangle$. The phase comes from noncommuting operations in different orders. No device at the outer store reads the sign directly. At each integer tick 1 through 7 the branches have distinct packet occupations, so tracing the carriers removes the off-diagonal entry of the central sign until the return.

For equal positive amplitudes, measuring the original superposition projector at tick eight has probability 1 for no marker, $1/2$ with the retained mark, and 0 for the returning marker. These are three choices of hardware fixed before the run. More generally for a pure initial environment the coherence factor is the overlap of the final conditional environment states. Restoring the actuators alone says nothing about any additional record in an emitted field.

## 6. The cost of the clock

The tick is autonomous in the discrete sense. Initial timing, a cyclic program, packet synchronization, the degenerate control levels and a calibrated collision table are supplied. The local clock cycles even when no source is active. No auxiliary bit is thrown away to reset the device.

There is a sharp limit to this construction. Write $H_0$ for the sum of the assigned energy charges. The tick $U$ satisfies $[U,H_0]=0$. If one also demanded $U=\exp(-i\Delta H_0/\hbar)$, every state in any one energy eigenspace would acquire only a common phase. Neither moving a packet nor advancing this clock inside the eigenspace would be possible. A physical Hamiltonian implementation would need extra dynamics and an account of their contribution to the stress. The construction has not supplied them.

The phase example is a controlled material experiment within a model. It assumes the local marker interaction, and the carriers themselves travel to the marker and back. It cannot establish communication through gravity. Reaction from a dynamical field, radiation losses, preparation and physical readout remain separate questions.

**Verification.** Run [Stores.py](Stores.py) beside [Tides.py](Tides.py) using Python 3. It checks 14,014 inverse moves on small sectors, every six-entry ternary program at both strengths, the two branch records and both echo signs, and all six coarse stress columns in rational arithmetic. The column calculation uses exact time integrals on either side of each packet front and an interior three-point spatial rule exact on quadratics. [Transcript](Stores.txt).

[Two local clocks](Drive.md) generates the pulses autonomously and accounts for both supplies in a finite-time effective model. The internal pointers still need a material realization.
