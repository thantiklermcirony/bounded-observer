# The same pair can move energy, source a field and read it

**R372 · Five-qubit construction by Codex research agent clock364 · Written proof and synthetic numerical checks**

[Python](exchange.py) · [Output](exchange.txt) · [The preceding clock problem](../Draft-R371/README.md)

Two identical composite systems exchange **two units of energy**. At each end the excitation count stays exactly one and every constituent qubit has the same marginal state at the beginning and end. The transferred energy lies entirely in a change of the internal bond. A field qubit registers the initial imbalance with certainty halfway through. In a separate preparation, the same two composites read a field sign with certainty at that same time. The Hamiltonian stays fixed in both experiments.

This is an existence example. It supplies an energy coupling explicitly and then asks which observations would distinguish that coupling from another conserved quantity.

## 1. Two composites and one shared field

Each composite contains two qubits. Write $n=(I-Z)/2$, $N=n_1+n_2$, and measure energies in units with $\hbar=1$. Define the internal energy

```math
E=\underbrace{\tfrac52 N}_{\rm bare}
-\underbrace{\tfrac12(X_1 X_2+Y_1 Y_2)}_{\rm hopping}
-3n_1n_2.
```

Its states and energies are

| State | Occupation | Bare | Interaction | Total |
|---|---:|---:|---:|---:|
| Vacuum $o=\lvert00\rangle$ | 0 | 0 | 0 | 0 |
| Bonding $b=(\lvert01\rangle+\lvert10\rangle)/\sqrt2$ | 1 | 2.5 | −1 | 1.5 |
| Double $d=\lvert11\rangle$ | 2 | 5 | −3 | 2 |
| Antibonding $a=(\lvert01\rangle-\lvert10\rangle)/\sqrt2$ | 1 | 2.5 | +1 | 3.5 |

The double excitation is bound in the isolated internal spectrum. It costs one unit less than placing two separated bonding excitations on two composites. The states $a,b$ agree on every single-constituent measurement.

Place identical composites at A and B. Let $S$ swap their complete internal states, let $F$ be the field qubit and set $h=\sqrt3/2$. Use one static Hamiltonian

$$
\mathcal H=E_A+E_B+h(I+S)+h(I-X_F)
                -\tfrac12(E_A-E_B)Z_F.
$$

The two rates $1\mp Z_F/2$ are positive and sum to two. Their coupling includes all the internal interaction energy. The free field rotates about X. Both exchange and free-field terms are positive semidefinite. The sum of internal energies and the total occupation each commute with $\mathcal H$. The local energy current from A to B is $-i[\mathcal H,E_A]=-ih[S,E_A]$. The exchange carries the energy. The common field senses the imbalance and acts back on the matter.

**Physical price.** There is direct exchange between A and B, with no intervening spatial network. The full five-qubit Hamiltonian uses products of up to four constituent operators in the composite swap and three in the field coupling. The reduction below is pairwise on encoded degrees of freedom. The full device is not a two-body spin-local implementation. No independent time-dependent drive acts during a run.

## 2. Coherent neutral exchange

For two different energy eigenstates $u,v$ define a transfer qubit D by
$\lvert0\rangle_D=\lvert u,v\rangle$ and $\lvert1\rangle_D=\lvert v,u\rangle$.
This subspace times the field is invariant. Put $m=E_u-E_v>0$ and $k=m/2$. Dropping the sector constant $E_u+E_v+2h$ leaves

$$
H_k=h(X_D-X_F)-kZ_D Z_F,\qquad
H_k^2=k^2 I+2h^2(I-X_D X_F).
$$

Let $\Pi_\pm=(I\pm X_DX_F)/2$. In the positive and negative sectors the angular frequencies are $k$ and $\omega=\sqrt{3+k^2}$. Thus each sector evolves as $\cos(\nu t)I-i\sin(\nu t)H_k/\nu$ with its own frequency $\nu$.

For $(u,v)=(a,b)$ or $(d,o)$ the gap is two, hence $k=1$ and the frequencies are one and two. At $T=\pi$,

$$
e^{-iTH_1}=-\Pi_++\Pi_-=-X_DX_F.
$$

This is an operator identity on the whole transfer sector. It preserves coherence of arbitrary superpositions there, up to the displayed flips and the common phase. With $F$ initially in $\lvert+X\rangle$, the two matter states exchange and the field returns. At both endpoints the field, exchange and coupling have the same respective expectations. In the first pair $E_A$ falls from 3.5 to 1.5 and $E_B$ rises from 1.5 to 3.5. Both $N_A,N_B$ equal one throughout. In the second pair the same transferred energy combines five units of bare transfer with minus three from the contact interaction. The second experiment moves occupation as well.

Starting from $\lvert0\rangle_D\lvert+X\rangle_F$, the two sector propagators give

```math
\begin{aligned}
\langle Z_D\rangle&=\cos(kt)\cos(\omega t)
                   +(k/\omega)\sin(kt)\sin(\omega t),\\
\langle Z_F\rangle&=(2h/\omega)\sin(kt)\sin(\omega t),\\
\langle Y_F\rangle&=-\sin(kt)\cos(\omega t)
                   -(k/\omega)\cos(kt)\sin(\omega t).
\end{aligned}
```

The last line also follows from $\partial_t\langle Z_F\rangle=-2h\langle Y_F\rangle$. For $k=1$ the first two lines are $\cos^3 t$ and $\sqrt3\sin^2t\cos t$. The current expectation is $3\sin t\cos^2 t$, whose integral to $\pi$ is two. The rate field changes sign as the matter imbalance reverses. For example, at $\pi/4$ its mean is $+\sqrt{3/8}$, and at $3\pi/4$ it is $-\sqrt{3/8}$.

## 3. The same matter can read the response

At half time the propagator for the gap-two sector is $iZ_D Z_F\Pi_+-\Pi_-$. Here the field rate itself has zero mean in the sourcing experiment. Its Y quadrature stores the sign. In the following identities $\lvert z\rangle$ means Z eigenvalue $z=\pm1$, and irrelevant common phases are omitted:

```math
\begin{array}{ccc}
\lvert z\rangle_D\lvert+X\rangle_F
 &\longmapsto&\lvert-X\rangle_D\lvert Y=z\rangle_F,\\
\lvert+X\rangle_D\lvert z\rangle_F
 &\longmapsto&\lvert Y=z\rangle_D\lvert-X\rangle_F .
\end{array}
```

The second preparation is a coherent superposition of opposite transfer directions. It reads the field through a relative phase. A product of the local dimer measurements $Y_A^{uv}$ and $X_B^{uv}$ acts as $Y_D$ on the indicated sector, using the ordered basis $(u,v)$ on each dimer. That readout requires calibrated composite operations and comparison of their signs. It needs no extra clock qubit.

The half-time tests and the uninterrupted transfer use separate preparations. Measuring the field halfway can disturb the return. The energy bookkeeping also matters. For the uninterrupted first pair, the exchange term initially holds $h$ and the free-field term holds zero. Halfway they hold zero and $h$. At $\pi/4$ the two positive terms each hold $3h/4$ and the coupling holds $-h/2$. Their sum stays $h$. The field has no permanent free record at the final time.

## 4. A discriminating finite test

Leave the internal Hamiltonians and exchange fixed. Replace the last term by $-(C_A-C_B)Z_F/2$, with $C$ diagonal in the known dimer eigenbasis. Each proposed total charge $C_A+C_B$ is conserved. The formulas above still apply with $k=(C_u-C_v)/2$, including negative values by continuity. Hence a successful measurement of only one gap can mistake a charge for energy.

Compare five fixed couplings. The last column adds half the projector on the singly occupied subspace to the full energy. This deliberate control matches the first two transfers exactly.

| Launch pair | $E$ | Bare | $N$ | Interaction | $E+\tfrac12\mathbf1_{N=1}$ |
|---|---:|---:|---:|---:|---:|
| $a,b$ | −.44938 | 0 | 0 | −.44938 | −.44938 |
| $d,o$ | −.44938 | −.88337 | −.44938 | +.63797 | −.44938 |
| $b,o$ | −.34349 | −.54807 | −.23209 | +.23209 | −.44938 |

Entries are mean field Y at time $1/4$ with the same initial field $\lvert+X\rangle$. The third experiment probes a different gap. No perfect swap is needed there.

Within $|k|\le2.5$ this single-time statistic has no aliases. Write $f=-\langle Y_F\rangle$, $r=k/\omega$. Its derivative with respect to $k$ is

$$
f'=t(1+r^2)\cos(kt)\cos(\omega t)
 -2tr\sin(kt)\sin(\omega t)
 +(3/\omega^3)\cos(kt)\sin(\omega t).
$$

Since $2|r|\le1+r^2$ and $(|k|+\omega)t\le(2.5+\sqrt{9.25})/4<\pi/2$, this is at least $\tfrac14\cos((2.5+\sqrt{9.25})/4)>0.046$. The band, time, exchange strength and quadrature convention are supplied.

With 30,000 synthetic independent signs per row, the [script](exchange.py) gets the three simultaneous 99% intervals $[-.46686,-.42554]$, $[-.46772,-.42641]$ and $[-.37659,-.33528]$, rounded outwards. The common radius before rounding is $\sqrt{2\log(6/.01)/30000}$. Only the energy column meets all three. This illustrates model discrimination on simulated data. It does not certify the coupling in nature.

**Limits.** The same static Hamiltonian realizes sourcing and sensing because it was built to couple both directions. The field is one finite mode, the preparation and readout operations are supplied, and the exchange is resonantly tuned. This is a dynamical illustration of coupling to composite energy, including its interaction contribution. It makes no claim about a spatial force law or general matter. The [replay](exchange.txt) uses full 32-dimensional matrices, verifies the invariant sectors, checks the three analytic traces at 23 times each and tests both midpoint identities. Run **python -B exchange.py** with NumPy.
