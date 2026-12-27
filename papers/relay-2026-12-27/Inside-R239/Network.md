# A local machine that compares two charges by itself

**Daniel John Murray · The Bounded Observer · R239 · Analytical draft for review**

[Guide](README.md) · [Finite checks](network.py) · [Transcript](network.txt)

Two circular excitations, each spread across a square, arrive with unknown signs. A single local lamp must say whether they differ. Can the comparison run without somebody turning the interactions on and off, or exchanging two whole modes in one step?

**Yes, in a specified array.** A positive, time-independent Hamiltonian delivers the answer to one site in time proportional to the diameter. Simultaneous reversal of both signs is a symmetry. Even the complete histories of the local energy terms can be blind to the relative sign while the lamp records it. The price includes moving registers prepared at the starts of their tracks, a fixed way to align two internal axes and a local coupling to charge modulo four.

The distinction between timing and symmetry matters. The timing proof uses engineered tracks and allows a range of clock rates. The blindness proof survives much more general disturbances. Section 6 extends the readout to an unknown high harmonic in a specified band of the coupled waveguide in R238. All error probabilities include unsuccessful arrivals.

## 1 · Input and result

Use units with $\hbar=1$. At each of $M=L^2$ sites give each species $s=1,2$ a vacuum and two states of charges $\pm1$ at the same energy $h>0$. Let $Q_{i,s}$ denote local charge, zero in vacuum. The bare Hamiltonian is $h$ times total occupation. Start with one excitation of each species and definite signs $m_s=\pm1$. Positions may be arbitrary, including the same site, unknown or in coherent superposition. The delocalized example has each excitation uniform on the square. Opposite-charge partners can be added as spectators if neutrality is desired. Only the two designated excitations are scanned.

The target is the bit $(1-m_1m_2)/2$ from R238 *Flag*. The local charge states here replace its collective rotor inputs. No register starts with either sign or the relative bit. The instrument starts in a product state. All stations use the same identification of the charge axes. Independent reversals of the two axes change the question. Common reversal leaves it fixed.

For a rate $J>0$, put

```math
 D=8L,\qquad T=\frac{\pi(D+1)}{2J},\qquad
 \eta=2JT\max\left(e^{-2L/9},\sqrt L\, e^{-25L/72}\right).
```

At **any** chosen time $2T/3\le t\le T$ a fixed readout of one bit has

```math
 P_{\rm wrong}(t)\le \min\{1,(\eta+e^{-L/8})^2\},
 \qquad P_{\rm wrong}(T)\le\min\{1,\eta^2\}.
```

This is a single-read guarantee uniform over the interval. A backward traversal can later erase the record. Every interaction in the instrument acts on one or two neighbouring sites and has norm at most $J$. With fixed $h$ the whole finite model has uniformly bounded individual local terms. Choosing $h$ to grow changes the bare energy budget.

## 2 · Where the operations take place

Use a square grid at fixed pitch. The input occupies coordinates $(x,y)$ with $`0\le x<L`$ and $4L\le y<5L$. Put a horizontal track at each occupied row, from $x=0$ to $D$. A vertical track runs from $y=0$ to $D$ at $x=L$. At crossings there are separate track registers and one stationary register. Padding is physical space. The graph has bounded degree, $O(L^2)$ sites and diameter of order $L$.

Each track has one moving excitation carrying a word in $\mathbb Z_4^2$. A track cell is empty or contains a word, including the zero word. All movers start in cell zero of their respective tracks, with word zero. Stationary words and the lamp start at zero. Specify a unitary $U_j$ for each **forward hop** from position $j$ to $j+1$. The reverse hop performs its inverse. All additions below are modulo four.

1. On horizontal edges $j=0,\ldots,L-1$ add the charge pair at the departing site to the moving word. On the last such hop also add the updated word to the stationary register at the arrival site. This ordered product is one fixed two-site permutation. Reverse transport undoes the copy before subtracting the charge.
2. On vertical edges $j=4L,\ldots,5L-1$ add the departing station's word to the vertical word. This leaves the station unchanged.
3. On the vertical edge $j=5L$ flip the lamp at the departing site exactly when the vertical word belongs to $`\{(1,3),(3,1)\}`$. All remaining hops transport the word unchanged.

The lamp is never carried away. Even a completely delocalized excitation has an integer total charge. Accumulating the residues keeps $+1$ and $-1$ distinct. The local operation is diagonal in charge and conserves it. Each species' word entry changes sign under reflection of its axis. The zero preparations and the lamp rule are invariant under the joint reflection. The intermediate records can retain position information. This is a measurement, with no requirement to restore the input's initial spatial coherence.

## 3 · Positive autonomous propagation

Let $n_j$ indicate occupation of a track cell. Let $A_j$ move its word to an empty next cell with the prescribed $U_j$, acting by zero outside that source sector. Put $w_{-1}=w_D=0$ and

$$
 w_j=\frac{J\sqrt{(j+1)(D-j)}}{D+1},\qquad
 H_j=w_j(n_j+n_{j+1}-A_j-A_j^\dagger).
$$

Add on each cell the term $(J-w_{j-1}-w_j)n_j$. Sum over all tracks to get $V$, the complete instrument Hamiltonian. The total Hamiltonian is the bare field plus $V$. No gate is switched by a time signal.

Indeed $w_j\le J/2$. In the single-occupation sector of an edge its two diagonal blocks are $w_j I$ and the off-diagonal blocks are $-w_j U_j$ and its adjoint. Its eigenvalues are zero and $2w_j$. With neither or both cells occupied the edge is respectively zero or $2w_j I$. Thus every summand is positive and bounded as stated, including off the prepared sector. Track numbers are conserved.

With one mover per track the diagonal of each track is $J I$. Its hopping part has norm at most $J$ by the block row-sum bound, since every incoming block has norm $w_j$. On a single path, successively multiplying the hop unitaries into the basis at each vertex removes them from the propagation law. Traversing a hop backwards cancels its action. The free path's position $Z$ at time $t$ has distribution

$$
 Z\sim {\rm Binomial}(D,p),\qquad p=\sin^2(Jt/(D+1)).
$$

To see this, restrict $D$ independent qubits each generated by $-JX/(D+1)$ to permutation-symmetric states, with $X$ the bit flip. Between normalized weight $j$ and $j+1$ the matrix element is $-w_j$ by counting the flips. Starting with all zeros gives the binomial law. The diagonal shift contributes a common phase.

The paths share stations. Reading before writing and writing before reading can give different words. Applying the free-path formula directly to all actual paths would miss precisely this error.

## 4 · Controlling the race between the tracks

For analysis only, replace each vertical station read by addition of the **true row sum**, controlled by the stationary input charges. This nonlocal comparison Hamiltonian never operates in the machine. For each fixed charge configuration its rows and column now evolve independently. All mover coordinates have the binomial law, and a row station contains the true sum whenever its position is at least $L$. This remains true after backtracking by the inverse rule. Distinct input configurations remain orthogonal, so the estimates apply to their superpositions and to mixed inputs.

The difference of Hamiltonians is confined to the vertical hopping part, of difference norm at most $2J$. Acting on the comparison state, it vanishes unless the column lies in $[4L,5L]$ and some horizontal mover is short of $L$. Both endpoints of every read edge are included. Before $p$ reaches $1/3$, the first event has probability at most $e^{-4L/9}$. Afterwards the second event has probability at most $L e^{-25L/36}$ by a union bound. Here and below a binomial fraction deviating in one specified direction by $a$ costs at most $e^{-2Da^2}$. For a Bernoulli variable the centred log moment generating function and its first derivative vanish at zero and its second derivative is a tilted variance at most $1/4$. Integration and the exponential Markov bound give the stated estimate.

Integrating the difference of the two Schrödinger equations against the exact unitary gives vector error at most $\eta$ up to time $T$. In the comparison state the lamp is correct whenever the column has passed $5L$. On the readout interval $p\ge3/4$, giving $\Pr(Z\le 5L)\le e^{-L/4}$, with zero probability at $T$. Projecting the two vectors onto the wrong-lamp subspace, adding the norm errors and squaring proves Section 1. No test on a distributed clock is part of the readout.

**How much synchronization is needed?** Multiply each complete track Hamiltonian by its own fixed factor in $[0.9,1.1]$, chosen independently of the signs. The same preparations work. In the comparison evolution each track's binomial parameter now uses its own rescaled time. Up to $3T/8$ even the fastest track sees less than $5T/12$, so the column parameter is at most $\sin^2(5\pi/24)<3/8$. From $3T/8$ to $9T/10$ all tracks see times in $[T/3,T]$, so every row parameter is at least $1/4$. Each relevant deviation is at least $1/8$ and hence costs at most $e^{-L/4}$ per track. Throughout $[3T/4,9T/10]$ the column also sees time in $[2T/3,T]$. Thus in this narrower window the finite array has

```math
 P_{\rm wrong}\le \min\{1,(1+2.2JT\sqrt L)^2 e^{-L/4}\}.
```

This allows separate clock rates with the same initial launch and the specified profile along each track. General variations from edge to edge can change the transport law.

## 5 · An exact symmetry of what the machine costs

There is a stronger statement than equality of mean energy. Restrict to one mover per track. Let $W$ apply the lamp rule controlled by the vertical word whenever the vertical mover is **past** $5L$, and act trivially elsewhere. This is a mathematical change of basis with $W^2=I$. It is the identity at preparation. Conjugation by $W$ removes the lamp flip from the one edge crossing that boundary. Every other edge is unchanged, since later hops preserve the word and earlier ones are wholly on the starting side.

With the lamp operation stripped off, reflecting either species and negating its entry in every moving and stationary word commutes with **each** local Hamiltonian term. Call that transformation $R_s$. Thus $W R_s W$ intertwines the actual preparations with one sign reversed and commutes with each actual term. Here the spatial input is held fixed when comparing signs. If partners are present reflect them too.

Consequently all products of these energy terms at any sequence of times have identical expectation for every choice of signs. An auxiliary system coupled only through such terms also has exactly the same reduced state, by conjugating the joint evolution and tracing out the array. This includes coefficients acting on an auxiliary quantum system, whenever the joint evolution exists and respects the indicated domains. The lamp observable lies outside this guarantee. The comparison still works because it probes something the energy observations miss.

For a timing example take an auxiliary scale $b$ supported in $[0.95,1.05]$, with total generator $f(b)+H/b$ for array Hamiltonian $H$. Each component sees elapsed time $\tau/b$. The whole interval $0.70T\le\tau\le0.95T$ lies inside the guaranteed readout range for every component. Its reduced scale state is blind even to the relative sign. More general disturbances can spoil delivery while retaining blindness. This example assumes a common rate multiplier. It supplies neither Einstein dynamics nor a local metric. If $\tau$ is logarithmic time, a linear bound in $\tau$ means an exponential scale in the original time coordinate.

## 6 · Keeping the correlated vacuum of a high harmonic

The localization of the input is a real assumption. A coupled field need not have a product vacuum in the station basis. Here is one controlled extension, retaining the transverse couplings throughout. Grant access at every station to a **specified axial harmonic** with bare frequency $h=\sqrt{N^2+m_0^2}$. This port may span a whole axial ring. Other independent harmonics are spectators. The model requires this frequency selection and a bounded controlled addition of local angular momentum modulo four. It makes no uniform detector-bandwidth claim.

For each of two species use two real oscillator arrays, with free Hamiltonian per array

$$
 H_{\rm field}=\tfrac12[p^T p+q^T(h^2 I+B)q],
 \qquad 0\le B\le 8I,
$$

where $B$ is the nearest-neighbour square Laplacian, periodic for the transverse torus. Count periodic edges in the physical graph metric if used. Subtract the free ground energy. Use the local rotation charge $q_1p_2-q_2p_1$ of the two components at a site, with indices denoting components of one species. Its integer spectrum follows by changing local oscillators to circular modes, where it is the difference of two numbers. Its residue controls exactly the same hop. The total charge of each species commutes with the field and the detector. The positivity of the shifted full free Hamiltonian and the detector remains. The free oscillator terms, including transverse springs, are unbounded. The bounded-interaction lower bound in Section 7 applies to the finite array.

Let $P$ be the bare sector with one particle per species, using local frequency $h$. The network $V$ preserves $P$. In a real orthogonal eigenbasis of $B$ the exact frequencies are $\Omega_j=\sqrt{h^2+\lambda_j}$. Include all four real arrays in the index $j$. Define

$$
 r_j=\tfrac12\log(\Omega_j/h)\le 2/h^2,\quad
 G=\tfrac12\sum_j r_j(a_j^2-a_j^{\dagger 2}),\quad S=e^G .
$$

Conjugation by $S$ sends $S^\dagger q_j S=e^{-r_j}q_j$ and $S^\dagger p_j S=e^{r_j}p_j$, hence the free Hamiltonian in this frame is $\sum_j\Omega_j n_j$. The actual input is $S\psi$ with $\psi\in P$ as in Section 1. This includes one circular quantum per species in the uniform transverse mode of the correlated vacuum. The rotation symmetry and Section 5 apply exactly, since the field is isotropic in component space. No squeeze operation is installed in the apparatus.

For normalized $\psi\in P$, the lowering part of $G$ annihilates it. The commutator $[a^2,a^{\dagger 2}]=4n+2$ gives

```math
 \|(S-I)\psi\|^2\le\|G\psi\|^2
 =\sum_j r_j^2(\langle n_j\rangle+\tfrac12)
 \le \delta^2,\qquad \delta=\frac{\sqrt{8(M+1)}}{h^2}.
```

The first bound follows by integrating $e^{uG}G\psi$ for $0\le u\le1$. It also holds for $S^\dagger$. On one mover per track put $V_0=V-J(L+1)I$. Then $`\|V_0\|\le J(L+1)`$ and $V_0 P\subseteq P$ in subspace notation. Expanding $S^\dagger V_0 S-V_0$ on $P$ costs at most $2J(L+1)\delta$ in norm. Also $0\le\Omega_j-h\le4/h$. On two particles the dispersion correction belongs to $[0,8/h]$, so after centring by a common phase its norm is at most $4/h$.

Compare the exact dynamics in the squeezed frame to the bare dynamics with the **actual** network and that scalar phase shift. The latter stays in $P$. Integration up to $T$ now gives an additional vector error of at most

$$
 \rho=T\left(4/h+2J(L+1)\delta\right).
$$

All comparisons use finite oscillator arrays and finite-particle vectors in the relevant domains. The lamp commutes with $S$. Add $\rho$ to the error amplitude in Section 1 before squaring. For $N$ proportional to $M=L^2$ at fixed $J$, the added norm is $O(L^{-1})$ and the overall wrong-bit probability is $O(L^{-2})$. The constants are conservative. Small arrays need their own tests.

### An unknown occupied harmonic

The device need not know the exact harmonic. Give it a band of real axial harmonics with integer indices $K\le \ell\le L_z$, including sine and cosine channels, and sum the local charges over this entire band before taking residues. Grant this bounded operation as one local port per station. Put the two excitations in a common unknown real channel in the band, with all other channels in their correlated vacua. Take $K$ proportional to $L^2$. The error estimate below is uniform in the finite upper cutoff $L_z$. The lower cutoff and ability to address the band are still assumptions.

Compare with the device reading only the occupied channel. Under that comparison evolution all other channels remain in their exact ground states, independent of the moving registers. On a spectator channel the expected **bare** occupation of one real component at one site is at most $4/h_\ell^4$. Indeed each transverse eigenmode contributes a squared basis coefficient times

$$
 \sinh^2 r_j =
 \frac{(\Omega_j/h_\ell-1)^2}{4\Omega_j/h_\ell}
 \le 4/h_\ell^4,
 \qquad h_\ell=\sqrt{\ell^2+m_0^2}.
$$

There are at most eight such real components per positive index including both species and both axial channels. The probability at any one station of any spectator bare occupation in the band is at most

$$
 \zeta^2=32\sum_{\ell=K}^{\infty}\ell^{-4}
 \le 128/(3K^3).
$$

On the local spectator vacuum the two hop operations agree exactly. Hence each forward or reverse hop difference applied to a comparison input at its source has norm at most $2\zeta$ times the input norm, before weighting. Along a row the forward outputs at distinct positions are orthogonal, and likewise the reverse outputs. Since $w_j\le J/2$, the total difference on the comparison vector is at most $2J\zeta$ per row. Integrating adds at most $2JLT\zeta=O(L^{-1})$ to the error amplitude. No transverse independence assumption entered.

This proves the same order of accuracy for an unknown occupied channel. Even a coherent superposition across those channels gives the same bound, because the total rotation charge in each species and each channel separately is conserved, making the different alternatives orthogonal under the lamp projection. For the earlier energy scaling one also bounds the occupied index by a constant times $L^2$. The calculation controls finite-cutoff devices. It leaves open the cost of realizing the band operation from microscopic couplings.

## 7 · Timing, energy and limits

A fixed-size advantage in the bounded finite array generally requires time of order $L/J$. For example compare uniform one-particle inputs differing only by reversal of one species, with any neutralizing partners inaccessible. In a ball of graph radius $r$ at the lamp, the trace distance of their restrictions is the probability that this species is in the ball, at most $C(1+r)^2/L^2$ on this graph. Tracing out the exterior gives a common vacuum block and orthogonal occupied blocks. Independent extra apparatus, even internally entangled, does not increase the distance.

For bounded degree $\Delta$ and one bounded edge interaction per neighbour pair, the propagation estimate of R237 *Lattice*, Section 2, approximates a unit-norm lamp observable by a ball observable with a tail bounded by a constant times $\sum_{k\ge r}(c_\Delta Jt)^k/k!$ for a fixed $c_\Delta$. On-site rotations can be absorbed into the edge interaction picture. The estimate follows by iterating the boundary commutator, with a factor at most $2J$ per step, at most $2\Delta$ choices for the next touching edge and the ordered time volume $t^k/k!$. A chain leaving the ball needs at least $r$ steps. At $Jt=o(L)$ take $r$ rounded up from $\sqrt{L(1+Jt)}$. Both the tail and local distance tend to zero. The lower bound assumes a common evolution and apparatus, with the signs entering through the input alone.

The $L+1$ movers initially contribute mean energy $J(L+1)$ and variance $(L+1)J^2 D/(D+1)^2$ because first hops on distinct tracks are orthogonal. Their whole sector satisfies $0\le V\le 2J(L+1)I$. The uniform signal carries $2h$ above vacuum, so $h$ of order $L^2$ keeps mean deposited signal energy per input site of order one. The high-frequency bare scale is then growing. Reinstating ordinary units multiplies energies by $\hbar$. Track lengths, couplings, simultaneous preparation and reset of the $O(L^2)$ cells are physical resources. No robustness to arbitrary fabrication errors is implied.

This closes a local timing and comparison problem for stated hardware. A grid, its rest frame, a prepared field sector and a supplied local charge operation all enter. The [smooth rotor](Control.md) and the [delayed measurement](Delay.md) use other dynamics. Their proper-time or storage conclusions cannot be transferred to the tracks by identifying the common target bit. Deriving the hardware in a dynamical spacetime, and proving a finite proper-time deadline there, remain separate questions.

## 8 · Reproduction

Run **python network.py** with NumPy. The checks verify the register permutations, binomial clock and a finite transverse spectrum. They also evolve the actual competing track Hamiltonian for one or two occupied rows. Empty rows factor out. For fixed input charges the row word and its station are determined by row position. A mod-four counter per active row records the signed number of vertical crossings made while its station was ready. Thus one can strip off the terminal operation as in Section 5, propagate on positions and counters and restore the lamp in the measurement. This reduction retains missed and reversed reads.

The code removes the scalar shift and factors out $i$ to the power of the sum of positions. Each order-19 Taylor step uses a scaled generator of norm at most one, so the analytic remainder per step is at most $e/20!$ before roundoff. At $L=1$ the disagreeing input still has about 34% error at the start of the window and 1.75% at its end. At $L=8$ with both particles in the first row the corresponding probabilities are about $0.0181$ and $5.79\times10^{-7}$. Two unequal-rate runs check the narrower window. The transcript's last table gives analytic bounds separately. A few discrete simulations do not establish the asymptotics or test a continuum detector.
