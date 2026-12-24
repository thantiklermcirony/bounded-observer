[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Deposit/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The two absorbers remember what their final energy records forget

**Daniel John Murray · Bounded Observer R123 · Research draft**

[Gravitating shells and the matching theorem](Matching.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R123/Deposit/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R123/Deposit/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean) · [Dependency report](../../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit-log.txt)

Send two kinds of radiation in alternate portions of one pulse. Reverse the names of the two kinds throughout the pulse. Can every gravitating body pay or receive exactly the same amount **of each kind** either way and still tell which came first?

**Yes, for a finite chain of matched classical shells carrying local quantum probes.** The spacetime, powers, supporting pressures and shell masses agree at every time. Even the final separate energy accounts agree. At each receiver a pair of initially blank qubits ends in a product state in one case and an orthogonal entangled state in the other. A second setting responds to a small change in the gravitational redshift during the pulse.

There is a necessary cost hidden by the two endpoint experiments. In this class of probes the two selected histories can exert exactly zero generalized force on the energy accounts, including zero force variance. The same immunity cannot hold on every intermediate history. A sharp lower bound on the integrated standard deviation is $\pi/2$ for orthogonal outputs in the units below. The example attains it even though the **mean** force stays zero on every interpolation.

## What is quantum here?

The source and the two kinds of null radiation are classical. Their exact stress and the massive absorbers solve a spherical Einstein model. The internal probes undergo finite-dimensional unitary evolution along material paths. We specify a geometric coupling, include its variation with respect to those paths and identify a sector in which its addition leaves the gravitating solution intact. This is a hybrid model of a classical broadcast with quantum receivers. It does not transport an arbitrary unknown qubit between observers. It does not quantize the geometry.

Use $\hbar=c=1$. All numbers are synthetic. The word *matched* refers to the relation of a receiver's transmission fraction to its gravitational lapses in [the derivation](Matching.md).

## 1. Two indistinguishable energy ledgers

The source radius is 8, with massive receivers at radii 12 and 18. The inner receiver transmits 90% of incident local energy, identically for both species. The last one absorbs everything. The coupling is $G=1$. A pulse costs the source 1.5 units. The energy profile has smooth turn-on and turn-off over 50 units of source proper time.

At the following cumulative source expenditures, switch the emitted species. The two messages are $ABAB$ and $BABA$.

| Boundary | Cumulative expenditure | Cumulative deposit at 12 | Cumulative deposit at 18 |
|---|---:|---:|---:|
| First | 0.207451571 | 0.018634371 | 0.150784309 |
| Second | 0.725059531 | 0.066337751 | 0.542408707 |
| Third | 1.267607960 | 0.117999807 | 0.975104130 |
| End | 1.500000000 | 0.140592856 | 1.166959465 |

The sum of the first and third **increments** is exactly half of the last row in every column at the mathematical cuts. Printed values are rounded. Thus the two final species deposits agree at each site. The total stress history agrees even during the pulse because the labels have identical gravity and transmission. The intermediate species records differ. A transient ordinary species detector could read the order too.

For $n$ distinct locations including the source, [the matching theorem](Matching.md) proves that exactly $n$ switches suffice and fewer cannot work under its hypotheses. It also shows how the gravitational coupling can be recovered from a balanced two-site schedule. The cuts depend on the transfer physics and require calibration. **Infinitely many distinct transfer curves would determine the label history almost everywhere** from exact final deposits alone. The ability to hide order from the final energy accounts depends on the finite set of records available.

## 2. A local quantum probe driven by the deposits

At one receiving material element let $U,V$ be its cumulative deposits of species $A,B$. Scale local energy per comoving solid angle by $4\pi$ for the numerical values. This calibration uses spherical symmetry. No sensor needs to query a distant point on the sphere. Start a degenerate pair of qubits at $|o\rangle=|00\rangle$. Define
$$
 |b\rangle=(|01\rangle+|10\rangle)/\sqrt2,\qquad
 |h\rangle=(|o\rangle-|b\rangle)/\sqrt2,\qquad
 C=|h\rangle\langle h|-\tfrac12 I .
$$
The operator satisfies $C^2=I/4$ and $C|o\rangle=-|b\rangle/2$. Define $S(z)$ to be zero for $z\le0$, one for $z\ge1$ and $10z^3-15z^4+6z^5$ between. With a positive local energy width $w$ put
$$
 f(U)=S'(U/w-1)/w,\qquad g(V)=S(V/w-1).
$$
Thus $f$ has integral one, is supported on $[w,2w]$ and has maximum $15/(8w)$. Postulate the Hermitian connection and evolution

```math
 \mathcal A=\pi C f(U)g(V)\,dU,\qquad
 i\,d\psi=\mathcal A\,\psi .
```

The two-qubit interaction is local at that receiver. A dimensionful action would multiply the connection by $\hbar$. This is a direct first-order coupling. [Geometric quantum gates](https://arxiv.org/abs/quant-ph/9904011) are useful context, but this construction assumes the connection directly, with no adiabatic approximation. It has no explicit time trigger.

Let $D_1$ be the first cumulative deposit at the site. Take $`4w<D_1`$. Use $w=0.004$ at 12 and $w=0.035$ at 18. The angle $\theta=\pi\int f(U)g(V)dU$ is zero for $A$ first, since the entire active range of $U$ passes before $V$ rises. It is $\pi$ for $B$ first, since $V$ passes its own threshold first and $U$ eventually reaches half the total deposit. Hence
$$
 |\psi_{\rm end}\rangle=\cos(\theta/2)|o\rangle+i\sin(\theta/2)|b\rangle.
$$
Both receivers record the same bit by local even or odd computational parity. The odd probability and pure-state concurrence both equal $\sin^2(\theta/2)$, directly from the two-by-two amplitude matrix. An independent entanglement check uses the fidelity with $|b\rangle$. Every product state has squared overlap at most $1/2$ by Cauchy–Schwarz and the same bound holds for mixtures. A parity measurement alone does not certify entanglement. The local pair is co-located, so this is not a Bell nonlocality test.

If each nominal angle errs by at most $\epsilon$, the probability of either reader making a wrong decision is at most $2\sin^2(\epsilon/2)$ for $0\le\epsilon\le\pi$, without assuming independent errors. The rotations are unchanged by positive reparametrization of the histories. The registers remain fixed after the deposition in this model.

## 3. Why the force audit matters

Treat $U,V$ as scalar coordinates carried by the material. Use the local action along its path parameter $\lambda$
$$
 \int\left[\tfrac i2(\psi^\dagger\dot\psi-\dot\psi^\dagger\psi)
             -\langle\psi,\mathcal A_i(q)\psi\rangle\dot q^i\right]d\lambda,
 \qquad q=(U,V).
$$
Normalization is preserved by the linear evolution. No metric or lapse occurs explicitly. The qubits' common rest mass belongs to the existing shell mass. If the counters must be introduced separately, append

```math
 \int \big[\mu_U(dU-\mathcal L_A\,d\tau)+\mu_V(dV-\mathcal L_B\,d\tau)\big],
```

where $\mathcal L_{A,B}$ are the local absorbed powers in the two channels. The counters duplicate the mass balances of the tagged reservoirs. They do not add another copy of the deposited energy. For the two histories the zero multiplier solution is consistent as shown below. The model assumes that the underlying absorption and supporting pressure laws can be realized.

Vary the scalar path at fixed endpoints and use the spin equation. The generalized reaction, up to the orientation of force, is the expectation of
$$
 \mathcal F_{ij}\dot q^j,\qquad
 \mathcal F_{ij}=\partial_i\mathcal A_j-\partial_j\mathcal A_i+i[\mathcal A_i,\mathcal A_j].
$$
For this gate the curvature two-form is $`\pi C f(U)g'(V)\,dV\wedge dU`$. Its support is the small square $w\le U,V\le 2w$. The two paths go around this square. When both coordinates can be positive on either selected history the sum already exceeds $4w$. Thus the generalized reaction vanishes **as an operator**, including its variance, all along those histories. The multiplier equations admit $\mu_U=\mu_V=0$, with no extra metric or fluid variation. In particular no unaccounted force has been discarded at the corners. A regularized switch can leave the square unvisited if made after the first threshold with a margin.

The readout is physically relative to an assumed common preparation and measurement basis. One can change the internal frame to cancel the connection along either open path. Both open paths have the same endpoints. The overlap of their two outputs in a common frame is invariant under such changes. The nontrivial relative transport therefore survives a change of coordinates.

**Time and stress.** If $\mathcal L_A\le L_{\max}$ then $`\|\mathcal A_\tau\|\le15\pi L_{\max}/(16w)`$ in proper time. A full rotation requires at least $w/L_{\max}$ to traverse the active interval. The time integral of the standard deviation of the proper-time generator on the active history is exactly $\pi/2$. This variance is not a fluctuating rest mass. The term is homogeneous of degree one in velocities. Its contribution to the canonical energy cancels in the Legendre expression, with a shift of the counter momentum. It is the metric and path variations that test stress and force. A microscopic apparatus would have to realize this first-order law, and the duration bound does not account for preparing or resetting the probes.

## 4. A sharp lower bound for any continuous family of such readers

The two selected paths might suggest the probe can always remain mechanically invisible. Consider **any** smooth finite-dimensional Hermitian connection of this type and a family of counter histories $q(s,t)$ with common initial and final coordinates, where $s,t\in[0,1]$. The two endpoint histories are at $s=0,1$. Demand a common normalized initial state. Pull back the connection and curvature to the square. Let $\psi_s(t)$ be the evolving state and write $\Delta_\psi$ for standard deviation in that state. Then

```math
 \boxed{\displaystyle
 \int_0^1\!\!\int_0^1
    \Delta_{\psi_s(t)}\mathcal F_{st}\,dt\,ds
 \ \ge\ \arccos|\langle\psi_0(1),\psi_1(1)\rangle| .} \tag{1}
```

The contraction $\mathcal F_{st}=\partial_s q^i\mathcal F_{ij}\partial_t q^j$ pairs the instantaneous generalized force with the variation of the control path. This measures an integrated reaction in action units across a family of possible histories. It is not a lower bound on energy spent in one experiment.

**Proof.** Let $W(s,t)$ be the unitary propagation with $W(s,0)=I$ and let $\nabla_i=\partial_i+i\mathcal A_i$. Differentiate $W^\dagger\nabla_s W$ in $t$. Since $\nabla_t W=0$, the derivative is $-iW^\dagger\mathcal F_{st}W$. The endpoint $s$-components of the connection vanish because both endpoints are common. Therefore the Hermitian generator of the final state curve, transported to the initial frame, is

```math
 i W(s,1)^\dagger\partial_s W(s,1)
   =\int_0^1 W(s,t)^\dagger\mathcal F_{st}W(s,t)\,dt .
```

Project its action on the initial state perpendicular to that state. The norm is the speed in projective Hilbert space. The triangle inequality bounds it by the inner integral in (1). Integrate in $s$. Path length is at least the angle between rays. Indeed, choose a parallel phase along the final-state curve and bound the derivative of the absolute overlap with a fixed initial ray by the speed times the square root of one minus the squared overlap. This gives the angle bound by integration. Compare the usual [geometry of quantum evolution](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.65.1697). The argument also holds for piecewise smooth histories by subdivision.

**Imperfect decisions.** If a common binary measurement distinguishes the two outputs with equal-prior average error at most $e\le1/2$, the right side of (1) is at least $\arcsin(1-2e)$. Indeed the effect for the first answer has expectations differing by at least $1-2e$. The difference of the two pure density matrices has nonzero eigenvalues $\pm\sqrt{1-|\langle\psi_0(1),\psi_1(1)\rangle|^2}$ when the states are distinct as rays, by its trace and the trace of its square in their two-dimensional span. An effect bounded between zero and identity cannot separate their expectations by more than the positive eigenvalue. The coincident case gives zero separation. Thus the cost survives imperfect readout.

**Equality for the matched shells.** Interpolate by replacing each portion's two compositions with fractions $1-s,s$ of the original and the reversed assignments. Both species gravitate identically. The matched endpoint doses are independent of $s$. Use the total local deposit $t'=U+V$ as parameter. On the first portion,
$$
 U=(1-s)t',\qquad V=s t',\qquad
 \left|\frac{\partial(U,V)}{\partial(s,t')}\right|=t'.
$$
The swept triangle covers the entire active square once because $D_1>4w$. The rest of every path has $U+V>4w$ and contributes nothing. The state always has $\langle C\rangle=0$ and $\Delta C=1/2$ as $C$ commutes with the propagation. Thus the left side of (1) equals

```math
 \frac{\pi}{2}\int f(U)\,dU\int g'(V)\,dV=\frac{\pi}{2},
```

which is the output angle between rays. The mean reaction is zero even across the interpolation, yet its standard deviation cannot be zero throughout. For any probe in this class that perfectly distinguishes the histories, the left side must be at least this large. If the force operator vanished along every interpolating history the two outputs would coincide as rays.

The intermediate paths are a comparison of controlled histories. In a mean-force treatment the centered generator is compatible with all of them. Fully quantum counters with finite widths that sample the region of nonzero curvature could become entangled with the probe. The vanishing mean does not justify neglecting that effect. This is a concrete place where a microscopic completion must do more work.

## 5. A gravity-sensitive setting

At the far receiver the first portion deposits $0.150784309\ldots$. An endpoint-matched linear transfer would predict $0.161391716\ldots$ for the same source cutoff. This includes the possibility of an unknown constant gain adjusted to the observed final total. Place a second, independent probe at that receiver. For this probe replace $g$ by

```math
 g_{\rm test}(V)=g(V)\left[1-S\!\left((V-0.153)/0.006\right)\right].
```

For the $B$-first signal, $V$ has finished its first rise before $U$ traverses $[0.035,0.07]$. The true $V$ lies inside the unit plateau and the linear rival lies above the veto threshold. Both predicted paths avoid the extra curvature strip too. For $A$ first, the rotation happened to be disabled by $V=0$ in both models.

| Source order | Ordinary parity at 12 and 18 | Extra far parity, full gap law | Extra far parity, linear gain |
|---|---|---|---|
| $ABAB$ | Even | Even | Even |
| $BABA$ | Odd | Odd | Even |

At the tested first boundary an absolute error of 0.0019 in the far deposit leaves the opposing plateaus intact. The ordinary detectors furnish the independent order check. A mismatched drift of the gain, species conversion, a changing support or threshold distortion could imitate a discrepancy. The terminal ledger equality was designed for the nonlinear transfer. The linear rival can already fail that equality. This contrast is a separate local read of the drift, not an independent statistical data set or a distinction from Einstein gravity.

A useful test would vary pulse duration at fixed fluence cuts, then change only the temporal order or the first boundary. Measure parity along with coherence in a complementary basis. In the interpolation at $s=1/2$ both species arrive equally throughout, and the ordinary gate rotates by $`\pi\int S\,dS=\pi/2`$. Its odd probability is one half, with a specific relative phase. A classical randomized alternation of the two endpoint outcomes also gives that probability but loses the coherence between $|o\rangle$ and $|b\rangle$.

## 6. Scope and verification

The model gives a gravitationally sensitive quantum observable on two physically separated gravitating absorbers. The power, mass, label and pressure changes travel in a classical solution. The order-to-qubit conversion is quantum, with a specified material connection and prescribed readout. The path dependence is compatible with an unaltered macroscopic trajectory on both chosen histories. A closed positive-energy autonomous quantum field realization remains open.

There is a specific obstruction to demanding **exact** storage by a closed time-independent system. Suppose $H$ is self-adjoint and bounded below, $Q$ is a fixed projection onto the initial record and $Q\psi\ne0$. If $Qe^{-itH}\psi$ vanished throughout any open interval, so would the scalar amplitude $\langle Q\psi,e^{-itH}\psi\rangle$. Shift the lower spectral bound to zero. The spectral integral then defines a holomorphic function in the lower half-plane, continuous to the real axis. Zero values on the interval permit Schwarz reflection and force the function to vanish identically, contradicting its value $`\|Q\psi\|^2`$ at zero. This excludes exact finite-time conversion followed by an interval of strictly zero return probability under those hypotheses. It does not exclude arbitrarily reliable finite storage. The present probe evolves along a classical material history.

[The companion derivation](Matching.md) includes the pressure and transfer laws, the schedule proof, the explicit inversion and the numerical certification. [The replay](../../../../papers/records-2026-12-25/Inside-R123/Deposit/check.txt) checks the equal ledgers, pressure, calibration, finite gate and force comparison. [Lean](../../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean) covers 12 selected implications. The field model, quantum variation, matching theorem for general $n$ and continuum inequality (1) are written arguments. There is no experimental confirmation, statement about an individual outcome or priority claim.
