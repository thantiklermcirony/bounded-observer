# Two reversible lines that deliver the same qubit at different speeds

**R168 · An internal receiver with a finite holding time**

[Overview](README.md) · [Checks](Checks.md) · [Replay](carrier.py) · [Results](carrier.txt)

On one line, the receiver can already hold a qubit entangled with a remote partner, with fidelity above 99.9%, at tick 124. On the other, **nothing done at the sender can affect any part of the receiving station before tick 352**. The two lines have the same number of spins at every station, the same counts of contacts in each direction per tick, the same three conserved one-spin sums, the same equilibrium response and an onsite reversal symmetry. Neither receiver needs to know when to switch on.

The difference is how each station routes arrivals to departures. Counting crossings loses the time a message must spend inside a station. This strengthens the first-influence distinction in R167 *Route* to a usable signal, with a cost for recognising it in a filled background.

The model assumes a discrete tick, labelled stations, a fixed local unitary circuit, accurate preparation and final access to the receiver. All motion and storage after preparation follow one repeated rule. The only uncertainty in timing here is a bounded classical offset in the packet's starting position. We do not derive the tick, construct a continuous Hamiltonian clock or claim that the equilibrium is an attractor.

## 1. A line with two possible wirings

Fix a line of stations $0,\ldots,L$ with $L\ge3$. Choose odd integers $`1\le h<k`$. Use $a=h$ for the fast wiring and $a=k$ for the slow one. Make a cyclic list of visits, indexed by $z=0,\ldots,4L-1$. Put

$$
u=\min(z,4L-z),\qquad x_z=\min(u,2L-u).
$$

This goes from $0$ to $L$ and back twice. Each visit occupies several consecutive places in a longer list. Its width is

```math
w_z=
\begin{cases}
k &u=0,L,2L,\\
a &0<u<L,\\
2k-a &L<u<2L .
\end{cases}
```

Let $x(t)$ be the station at place $t$ of that longer list, starting with $t=0$ at the **middle** of the $z=0$ visit. Its period is $M=4kL$ and $x(-t)=x(t)$. Each endpoint has $2k$ places and each interior station $4k$. In either list each edge is crossed twice each way. The number of stays at each station is the number of places there minus the number of outward crossings, also identical.

Choose $r\ge1$ marker pairs and let $b=2r+3$. Make $bM$ moving qubit slots, numbered $j$ modulo $bM$. Slot $j$ is at station $x(j\bmod M)$. A bundle at place $t$ consists of the $b$ slots $j=\ell M+t$ for $\ell=-r-1,\ldots,r+1$. The wiring $P$ advances each slot's content from $j$ to $j+1$ in **one long cycle**. The three extra receiver spins at station zero stay put under $P$. Thus there are $N=bM+3$ spins. All list counts for the moving spins are multiplied by $b$.

This is a local circuit. Across each boundary pair every departing slot with an oppositely departing slot. Simultaneous disjoint SWAPs exchange these contents. An onsite permutation then routes each arrival and each stay to its required slot. Each onsite permutation is a product of two involutions by reflecting each of its cycles twice. This gives the same layer budget for both wirings, with station sizes bounded independently of $L$ for fixed $k,r$. The route is stored in the wiring and the identity of the occupied port. There is no schedule of decisions supplied from outside.

## 2. The receiver

After each shift, the bundle at $t=0$ meets the receiver. Lane $\ell=0$ carries the data qubit. Lanes $\pm1$ carry a flag pair. Each other pair $\pm\ell$ carries a marker. Write $\Pi$ for the projector onto the two-qubit singlet $(|01\rangle-|10\rangle)/\sqrt2$, and $F=\Pi^{\otimes r}$ on the markers. The fixed receiver has a data qubit and a flag pair of its own. Let $S_3$ exchange the two complete triples of data and flag. The local interaction and the full tick are

$$
G=(I-F)\otimes I+F\otimes S_3,\qquad U=GP.
$$

The gate is its own inverse. It swaps the triples exactly when every marker is in the singlet sector. This is a coherent controlled operation, with no measurement in the circuit. It requires a specified local gate on $2r+6$ spins. Increasing $r$ increases the equipment being assumed.

## 3. What is conserved and what reverses

The parts for the R167 *Edge* test are the individual spins. Let $S_\alpha=\sum_i\sigma_\alpha^{(i)}$ for the three Pauli matrices. Each commutes with $P$ and $G$ by permutation and singlet invariance. Hence **every** product $\Omega=\omega^{\otimes N}$ of one common single-qubit state is stationary, by writing a full-rank product as the normalized exponential of a collective sum and taking limits.

These three sums span the entire traceless one-spin additive space conserved even by $U$ alone. To see this, let $O$ be such a conserved sum. Then

$$
GOG-O=POP^\dagger-O.
$$

The right side is additive. The left side acts only on the $m=2r+6$ spins of the gate. On those spins $G-I$ has rank $28$, the dimension of the antisymmetric sector of two eight-level systems, since $F$ has rank one. Expanding the difference as $(G-I)OG+O(G-I)$ with only the local terms of $O$ gives rank at most $56$ on those spins. The right side must also be supported there, by taking one-spin partial traces. A nonzero sum of traceless one-spin Hermitian terms on $m$ spins has rank at least $2^{m-1}$. Diagonalize each term separately and fix all eigenvalue signs except one with nonzero coefficient. At least one of that pair of eigenvalues is nonzero. Since $2^{m-1}>56$, both sides vanish.

The single cycle of $P$ forces a common coefficient vector on the moving spins. Subtract that collective sum on **all** spins. What remains is a receiver-only operator commuting with the exchange of the two triples in the trigger sector. It must be scalar by taking a partial trace of $I\otimes O_{\rm rec}=O_{\rm rec}\otimes I$, hence zero by tracelessness. This proof allows no arbitrary multi-spin terms counted as single parts merely because they share a station.

For $D=2^N$ and $\tau=\mathrm{Tr}/D$, a trace-orthonormal pair $A,B$ is a perpendicular pair of collective axes divided by $\sqrt N$. The difference of the means of $B$ under the two normalized exponentials of $\beta A\pm s B$ is

```math
J_{\beta,s}=2\sqrt N\,\tanh\!\left(\frac{\sqrt{\beta^2+s^2}}{\sqrt N}\right)
\frac{s}{\sqrt{\beta^2+s^2}}.
```

At $s=2D\log D$ and $\beta=2sD\sqrt{D-1}$ this is at most $2s\sqrt N/\beta\le1/D$. Both models pass the stable test in every direction. The isotropy concerns the internal spin response.

For reversal, let $J$ relabel moving slots by $j\mapsto-j$ and exchange the two fixed flag spins. It is onsite since $x(-t)=x(t)$. It reverses $P$ and commutes with $G$, exchanging the order of both flag pairs and of each marker pair. Consequently $R=GJ$ is an onsite involution with $RUR=U^{-1}$. In a common single-spin basis diagonalizing $\omega$, the circuit matrices are real. Composing $R$ with complex conjugation gives an antiunitary $\Theta$ reversing $U$ and preserving $\Omega$.

For clarity, the discrete balance identity here uses reversal. With $T(B)=U^\dagger B U$ and $\theta(B)=\Theta B^\dagger\Theta^{-1}$,

```math
\mathrm{Tr}\!\left(\Omega^{1/2}A\Omega^{1/2}T(B)\right)
=\mathrm{Tr}\!\left(\Omega^{1/2}\theta(B)\Omega^{1/2}T(\theta(A))\right).
```

Apply the trace-preserving order reversal $\theta$ to the product, use $\theta T=T^{-1}\theta$, then apply $T$ inside the trace and cycle the factors. For faithful $\Omega$, the adjoint of $T$ under the corresponding weighted inner product is $T^{-1}$. Ordinary self-adjointness would require $U^2$ scalar, impossible since slots far from the gate advance two places. Dropping the directional ports while assuming a memoryless walk would change the experiment.

## 4. The earliest influence and the delivered qubit

Choose a sender at station $`1\le d<L`$. Under autonomous evolution the earliest possible dependence of **any** part of station zero on an intervention at the sender at time zero is

$$
t_{\rm first}=a(d-1)+1.
$$

Before reaching zero, each path follows the shift. It must traverse $d-1$ intermediate visits of width at least $a$ and cross into zero. Equality is achieved by leaving the last slot of visit $z=-d\bmod 4L$ along the short route. The receiving gate is onsite and invertible, so cannot erase the dependence from the entire station. There are no intermediate interventions or outside relays.

The distance from the middle of this departure visit to the middle of visit zero is $c_a=ad+(k-a)/2$, including the half visits at the ends. Allow an unknown integer offset $p$ with $|p|\le p_0\le(h-1)/2$. Put the packet on the $b$ slots

$$
j=\ell M-T_0,\qquad T_0=c_a+p.
$$

They are all at $d$. These starting ports can carry the same physical labels in the two wirings. The packet reaches the trigger gate in its correct lanes exactly at tick $T_0$. The receiver never needs $p$. For fixed widths, the two asymptotic rates in stations per tick are $1/h$ and $1/k$ as $d,L$ grow. Without specified physical stations the abstract shift and gate are identical up to relabelling.

Initialize all spins independently in $\omega$ except for the following local preparations.

* The sender puts an arbitrary data qubit, possibly entangled with an untouched reference $E$, into the packet. Its flag is a singlet and its markers have state $F$.
* The fixed flag starts in the triplet mixture $(I-\Pi)/3$.

Up to and including tick $M$, the gate encounters distinct bundles of initial slots $`\{\ell M-t\}_\ell`$ at ticks $t=1,\ldots,M$. Only the packet is exceptional. For a background bundle the trigger probability is

```math
q=\eta^r,\qquad \eta=\mathrm{Tr}(\Pi\,\omega\otimes\omega)=\det\omega\le\tfrac14.
```

Indeed, the singlet probability is $`(1-\mathrm{Tr}\,\omega^2)/2`$. Upon tracing out the outgoing bundle the two control sectors have no cross term. A fresh background bundle therefore leaves the stored triple untouched with probability $1-q$ and replaces it by $\omega^{\otimes3}$ with probability $q$, independently at each encounter. Any earlier false trigger is overwritten at the true arrival. At $T_0$ the transfer is exact. The previous memory leaves on the outgoing stream.

At $t=T_0+m\le M$ write $\lambda=(1-q)^m$. For input $\rho_{EQ}$, with $Q$ labelling the data qubit, the exact state of the reference and the fixed receiver is

```math
\lambda\,\rho_{EQ}\otimes\Pi+
(1-\lambda)\,\rho_E\otimes\omega^{\otimes3}.
```

This follows by iterating the replacement channel. For any pure input the overlap with the intended data and reference is at least $\lambda$. In the uniform background the replacement term has overlap $\mathrm{Tr}(\rho_E^2)/2\ge1/4$ with the input by Schmidt decomposition. The worst squared fidelity is therefore $\lambda+(1-\lambda)/4$, attained by a Bell input. Including the desired flag gives $\lambda+(1-\lambda)/16$ for that input.

The probability of seeing a singlet flag is $\lambda+(1-\lambda)\eta$. If one optionally checks that flag nondestructively at each tick before arrival, the probability of **any** premature indication is

$$
1-(1-q\eta)^{T_0-1}\le(T_0-1)q\eta.
$$

Conditioned on no indication so far, only a replacement by a triple with singlet flag can give a new indication. The background flag state commutes with the singlet projector. Actual repeated polling and its record would require extra equipment. Neither polling nor a timed switch is needed to store the signal. The bounds hold uniformly over the specified offsets, including input-independent classical mixtures. No indefinite storage or independence after recirculation is assumed.

## 5. A finite comparison and its price

Take $L=64$, $d=40$, $h=3$, $k=9$, $p_0=1$, $r=9$ and $\omega=I/2$. Each model uses $M=2304$ bundles and $48{,}387$ spins.

| Wiring | Earliest station influence | Packet arrival | Read at any tick | Worst Bell squared fidelity | Early flag probability at most |
|---|---:|---:|---:|---:|---:|
| Fast | 118 | 122–124 | 124–200 | 0.999776873 | 0.000117296 |
| Slow | 352 | 359–361 | 361–437 | 0.999776873 | 0.000343264 |

Fidelities are rounded. Each read window allows up to 78 ticks after the earliest arrival. The entire fast window ends before the first possible slow influence. This compares physical delivery, without postselection on the flag.

For a faithful background the marker preparation has relative entropy

$$
D(F\Vert\omega^{\otimes2r})=-\log q .
$$

The singlet is an eigenvector of $\omega\otimes\omega$ with eigenvalue $\det\omega$. Any marker state accepted with certainty by a test that accepts the background with probability $q$ costs at least this relative entropy by applying the binary test and using data processing. Here equality holds. For uniform background the markers cost $r\log4$, the sent flag $\log4$ and the blank flag $\log(4/3)$ in nats. These figures exclude the supplied data, the hardware and the final reading. Converting this measure of preparation to energy requires a physical model.

For $m\ge1$ and $0<\epsilon<1$, survival at least $1-\epsilon$ in this uniform independent-background construction requires and suffices that

```math
r\ge\left\lceil-\log_4\!\left(1-(1-\epsilon)^{1/m}\right)\right\rceil.
```

Nine pairs are minimal for 99.9% survival over 78 ticks. A fixed holding window needs fixed marker size. Keeping the probability of **any** early flag small under continuous polling on increasingly long routes requires increasing $r$ logarithmically in the travel time in this design. A finite reversible receiver can be useful without being a permanent sink.

## 6. Scope and checks

Shift and interaction models have precedents in [Meyer's quantum lattice gases](https://arxiv.org/abs/quant-ph/9604003) and [Schumacher and Werner's reversible cellular automata](https://arxiv.org/abs/quant-ph/0405174). For information flow in one-dimensional walks see [Gross and collaborators](https://arxiv.org/abs/0910.3675). [Christandl and collaborators](https://arxiv.org/abs/quant-ph/0309131) studied perfect transfer with fixed couplings. [Autonomous transfer by engineered dissipation](https://arxiv.org/abs/1809.03571) uses an open system. The balance convention above has a [continuous-time counterpart with reversal](https://www.impan.pl/en/publishing-house/banach-center-publications/all/96/0/86044/quantum-detailed-balance-conditions-with-time-reversal-the-finite-dimensional-case). The discrete identity here follows directly from the circuit.

The [replay](carrier.py) checks the one-pair gate by full matrices, including Bell transfer and two background replacement laws. It checks reversal on three vectors and conserved-sum nullity on one axis in a 13-spin miniature, with rotation symmetry supplying the other axes. It tests 216 pairs of routes and evaluates the large example with exact rational survival probabilities. The large example uses the proved recurrence rather than a simulation of $2^{48387}$ amplitudes. These are synthetic checks.

The example rules out a unique usable propagation speed inferred from the specified equilibrium, reversal and contact counts alone. Both models still obey a common upper bound of one station per tick. Distinguishing a universal limiting cone from the speeds of particular carriers requires further physical assumptions.
