# Three carriers and one rule for rest

[Illustrated guide](Three-Carriers.pdf) · [Lean](TripleFlight.lean) · [Finite examples](EnergyTransport.py) · [Output](EnergyTransport.txt) · [Electron timing](ElectronFlight.md) · [Local collisions](FiniteShift.md) · [Recoil](RecoilBox.md) · [Source preparation](SourceBox.md)

**21 December 2026.** Send two identical carriers one way and a third back with twice the opposite momentum. Their joint translation phase is trivial. Must their energy stay centred? We use the rate of transport of energy, summed over the carriers. Where there is no wrap this is the time derivative of the first spatial moment of energy. On a ring it counts directed flow including crossings of the seam.

**[P]** On a smooth momentum domain the vanishing of this current for these triples alone fixes the squared energy to a constant plus a quadratic form, provided current is obtained from the energy generator as below. Even one spatial dimension suffices. **[F]** Finite translations and local dynamics force this test. On the contrary, over a complete finite momentum table the test would ban all current. A twelve-site example has equal total momentum and energy in two preparations whose currents have opposite signs.

## 1. What the observer supplies

Assume a homogeneous patch with commuting translations, a common time parameter, freely composable distinguishable lanes, a conserved additive energy with calibrated zero, and an isolated band. Use units with $\hbar=1$. On a local branch of phases, $p$ is a translation covector. It takes a displacement $x$ to a phase $p(x)$. Its differential dual contains velocities. No dot product, preferred directions, number of dimensions or Lorentz transformations are needed in the selection argument. Existence of a smooth real momentum domain, spatial homogeneity and the time parameter are substantial inputs. The [finite trace law](LawPaths.md) alone supplies none of them.

On a translation lattice let $H$ be a time-independent Hermitian Hamiltonian of finite range and $\Pi_x$ the one-particle cell projectors. Take

$$
 h_x=(\Pi_x H+H\Pi_x)/2,\qquad \sum_x h_x=H.
$$

This shares bond energy equally. It need not give a positive observable in each cell. With $X=\sum_x x\Pi_x$ in any one coordinate, the two first moments have rates

$$
 V=i[H,X],\qquad J=i[H,(HX+XH)/2]=i[H^2,X]/2 .
$$

Here $i[H,h_x]=i[H^2,\Pi_x]/2$ gives local source and sink terms of opposite signs on each bond. In the finite periodic version, weight each directed displacement by its signed short lift, including bonds crossing the seam. The range of the products must be below half the period. A global position operator with a jump at the seam would incorrectly subtract the circulating current. In an open patch the displayed moment formulas apply directly. A local change of density by a discrete divergence adds a time derivative to the integrated current and hence has zero diagonal expectation in a stationary eigenstate for a bounded periodic redistribution.

For a plane wave with site coefficients $\exp(i p(x))$ the matrices of the rates are the derivatives of $H(p)$ and $H(p)^2/2$. This follows term by term since the commutator multiplies each hopping by its signed displacement times $i$. Differentiate $H(p)u=E(p)u$ and contract on the left with the normalized eigenvector. The derivatives of $u$ cancel. The same calculation for the square gives

$$
 v(p)=DE(p),\qquad J(p)=E(p)DE(p)=D(E^2/2)(p).
$$

These are instantaneous rates in the band. For a packet confined to it, the mean rates are averages over its spectral weights since both operators commute with translations. A narrow packet gives the central rates to within the variation across its support. On a finite ring the continuous parameter in these derivatives is fixed by the local hopping coefficients, equivalently by continuously twisting the bond phases. It cannot be inferred from an arbitrary interpolation of the finite table alone.

This calculation relates a generator to transport. It assumes Hamiltonian evolution and the quantum expectation rule. It gives neither a strict light cone for a continuous-time lattice nor a local real logarithm of its spatial shift. Compare the discrete-time group velocities in [Ahlbrecht et al.](https://arxiv.org/abs/1009.2019) and the [obstruction for additive collision labels](FiniteShift.md).

## 2. One test selects the dispersion

**[H] Rest test.** In the free limit, reads of the current for independent lanes add. In a given chart require

$$
 D_3(p)=2J(p)+J(-2p)=0 .
$$

Test all triples in a neighbourhood of zero, or throughout the claimed domain, including the smaller scales used below. A reproducible nonzero remainder beyond transport, preparation, width and calibration errors loses the exact hypothesis on that range. Ordinary conservation of the labels gives no such equality. In relativistic physics motion of the centre of energy already has a standard conservation law, discussed by [Boyer](https://arxiv.org/abs/physics/0501134). Here this specific free-triple consequence is used as a premise to infer the shell. It contains physical information.

**[P]** Suppose $E^2/2$ is continuously differentiable on an open star-shaped domain containing zero, and $J=D(E^2/2)$ is differentiable at zero. Use an inversion-symmetric domain so the required points lie in it. For every $p$ there, apply the rest test at $-p/2$, and repeat. First $J(0)=0$. With $K=DJ(0)$,

$$
 J(p)=(-2)^n J((-1/2)^n p)=Kp+o(1).
$$

The last error tends to zero. Thus $J(p)=Kp$ exactly. Integration on the segment from zero gives

$$
 E(p)^2=E(0)^2+p(Kp).
$$

Differentiating again shows that $K$ is symmetric in the dual pairing. Positive definiteness requires a nondegenerate minimum of $E^2$ at zero, an additional input. Take the positive energy branch. The usual massive energy surface follows, with the rest energy still free. With $E(0)=0$ the same squared-energy proof works away from a cusp in $E$ if the current extends as specified. A cone at arbitrary momenta requires the hypothesis there. In a bounded ball only the tested patch is determined.

For a second species replace the two forward carriers by the second species and retain the same returning reference. Subtraction fixes equality of their currents. This gives a common $K$ on the overlap where the mixed tests can be made. For an open neighbourhood this fixes the quadratic tensors throughout their individual domains. No species list, rest energies, quantum statistics, interaction amplitudes or physical dimension have been deduced. Shifting a one-particle energy by a constant also shifts the transported current by that constant times velocity. Operational identification of the transported energy remains essential.

[TripleFlight.lean](TripleFlight.lean) checks the commutator, finite bound, scaling argument, scalar calculus along a ray and error recursion. For the ray $t\mapsto tp$ contract the current with $p$. The formal shell result assumes differentiability of $E$ along that ray. The vector argument, cusp extension and physical interpretation are on paper.

**Why differentiability matters.** In one dimension take $J(0)=0$ and otherwise $J(p)=p[1+b\cos(2\pi\log_2 |p|)]$ using fixed momentum units and $`0<b<1`$. This passes every triple. Define $`E^2=m^2+2\int_0^p J(s)\,ds`$ for $m>0$. This is positive and continuously differentiable but $J(p)/p$ oscillates indefinitely. The squared energy is not quadratic. The stronger menu of all triples $p,q,-p-q$ together with $J(0)=0$ would instead force oddness and additivity, and continuity would then suffice.

## 3. What precision buys

If each tested remainder has magnitude at most $\epsilon$ in a component, telescope down $n$ steps. Write $r=(-1/2)^np$.

$$
 |J(p)-Kp|\le (2^n-1)\epsilon+2^n|J(r)-Kr|.
$$

If the last term before amplification is at most $B|r|^2$ in specified measurement units, the second contribution is bounded by $B|p|^2/2^n$. Refine the momentum mesh enough to contain the desired intermediate points. At fixed noise, blindly taking more steps need not help. Letting the number grow with $2^n\epsilon\to0$ and keeping a common $B$ gives convergence for fixed $p$. A bound for every model separately does not suffice.

There is a second readout using only the calibrated energy spectrum. Set

$$
 R(p)=4E(p)^2-E(-2p)^2-3E(0)^2,\qquad DR(p)=4D_3(p).
$$

The triple hypothesis implies $R=0$ on segments where the doubled argument is available. Conversely $R=0$ on an open region implies the differential test there. With per-reading squared-energy error at most $\delta$, an observed $|R|>8\delta$ excludes zero for that triple, taking momentum settings as exact. An isolated zero gives no derivative information. To distinguish two exact predictions differing by one unit with disjoint worst-case intervals requires $16\delta<1$.

## 4. Why a full finite spectrum fails

Let $s$ take any label to its returning partner, for example $s(j)=-2j$ modulo $N$. Choose a component and a label attaining the largest absolute current $M$. At this label

$$
 |2J(j)+J(s(j))|\ge 2M-M=M.
$$

Hence an exact whole-table test admits no nonzero current. There is no need for $s$ to be invertible. This statement even applies to globally bounded currents on a domain closed under $s$, by taking a supremum. The continuum construction allows arbitrarily large energy current while particle speed stays bounded. A patch may instead end before the required outgoing label is reached.

**Finite test for a restricted band.** Suppose the squared band energy in one dimension is an even trigonometric polynomial of degree at most $r\ge1$ in the translation angle $x$. Its current is a sine series of degree at most $r$. Then $2J(x)-J(2x)$ equals $\sin x$ times a polynomial in $\cos x$ of degree at most $2r-1$, by the sine recurrence. Its derivative at zero vanishes, giving an extra polynomial root at 1. Exact zeros at $2r-1$ distinct angles strictly between 0 and $\pi$ thus imply the test everywhere. Boundedness forces zero current, so the band is flat. This counts exact tests with the periodic partner allowed. Finite range of a general matrix Hamiltonian alone does not make each squared band such a polynomial.

## 5. A finite witness and a readout

On a ring of spacing $a$ use the Hermitian two-component nearest-neighbour matrix

```math
 H(p)=\begin{pmatrix}
 m & (1-e^{-iap})/a \\ (1-e^{iap})/a & -m
 \end{pmatrix}.
```

Its square is scalar. On the positive band

$$
 E^2=m^2+4\sin^2(ap/2)/a^2,\quad J(p)=\sin(ap)/a,\quad
 D_3(p)=4\sin^2(ap/2)\sin(ap)/a,\quad R(p)=16\sin^4(ap/2)/a^2 .
$$

Free speed is bounded by one since $J^2\le E^2$. The negative band is present in the finite model. No vacuum dynamics or many-body stability is asserted. At fixed $p$, $D_3(p)=a^2p^3+O(a^4p^5)$. Shrinking $a$ first hides the failure from any fixed momentum range even though the maximum over the whole band is at least $1/a$ when the grid contains $\pi/2$. This resolves the apparent conflict between the finite obstruction and the continuum test.

Take twelve sites and $a=m=1$. The labels $p,p,-2p$ at $p=\pi/3$ and their opposites have zero total lifted momentum with the centred lift. Each preparation has energy $2\sqrt{2}+2$. Their total currents are $\pm\sqrt{3}/2$ and their common squared-energy remainder is one. Thus even keeping the total energy as well as the translation label misses a direction of flow.

Give each carrier a two-state tag. The time-independent Hamiltonian for one tagged carrier is $H\otimes I+J\otimes Z$, with $Z$ a Pauli matrix. The extra hopping is nearest neighbour and commutes with the free energy and translations because this current is scalar in the band indices. Prepare the tags in $(|000\rangle+|111\rangle)/\sqrt2$. The relative phase at time $t$ is $2t\sum J$. The product of the three Pauli readings $Y,X,X$ has mean $\sin(2t\sum J)$. At $t=\pi/(2\sqrt3)$ the two means are exactly $+1$ and $-1$. The [program](EnergyTransport.py) evolves the full one-particle matrices on each leg and contracts the three tag readings. The interaction changes motion while it is on. The observable read out is the current of the free Hamiltonian. Preparation of delocalized states and correlated tags, timing, access to the coupling and collection of the three bits are supplied. There is no claim of a self-preparing measuring device.

## 6. What this closes

An assigned velocity table can be eliminated for free propagation in this model. Vanishing flow in the selected triples can replace moving-frame reversals for the shape of the free shell. These two routes have different costs. [Recoil with an internal store](RecoilBox.md) gives a way to test the reversal premise, [finite shifts](FiniteShift.md) bound the locality of exact momentum conservation, and [source preparation](SourceBox.md) supplies a relevant finite set of matter differences. The latter uses assigned streaming modes.

**Next necessary test.** Derive transport, preparation, the calibration of energy and the matter flux in the same interacting system, or find a counterexample to the proposed common construction. Across a family of increasing periods, give an explicit range of available momenta and a common bound on transport and gradient error. The [flight records](ElectronFlight.md) test one consequence of the free shell. They cannot settle the joint construction.
