# A moving clock, a necessary memory and two unequal signal speeds under one law

**Bounded Observer R590 · A constructive counterexample on a finite line**  
[Calculations](matter.py) · [Transcript](matter.txt) · [Earlier moving races](../Draft-R589/Common.md) · [Earlier memory test](../Draft-R589/Record.md)

Can a material observer carry a clock, exchange a quantum record, require the memory of another moving observer, and still find that two kinds of signals have different limiting speeds? **Yes** under the assumptions below. The clock rate comes from the probability of finding two bound constituents together. A co-moving observer can detect the speed disagreement by one phase comparison on its own returning instrument.

Here are bounds in one explicitly specified, extremely large finite lattice. They come from an error proof for the six-particle protocol.

* An unknown memory bit makes a round trip between two moving assemblies with probability above **99.95%** of a correct answer. The transfer also preserves coherence with a reference.
* If a local channel eliminates the distinction on the receiving assembly's memory halfway through the relay, **no later decoder of the entire remaining system can exceed 56%**. The source and the interactions can continue. There is no fresh copy of the bit in the law.
* Exchanging the speed assignments of the outward and return carriers gives opposite clock phases, distinguishable with success above **99.95%**. The clock on each material body has the usual time dilation factor to controlled accuracy.

The clocks and packets are prepared. The bodies do not have to be kept on trajectories by an external force or actuated by time switches. The result assumes an ordered one-dimensional line, a Hamiltonian, distinguishable carriers, a high mass and a particular contact interaction. It does not demonstrate the birth of an observer, construction of the initial apparatus, the dimension of space, or a unique cone from boundedness.

**When can equal speeds be forced?** Sections 6 and 7 give a separate selection theorem. If every species can be used to make a clock that stops when its constituents separate, agreement of the clock spreads at sufficiently many matched drifts forces equal carrier speeds in the stated limiting family. Remove the separated-constituent condition and even complete agreement of gaps can fail to distinguish different speeds.

## 1. Why a moving bound pair can tell time

Set $\hbar=1$. Positions are integer multiples of $h$. One particle hops in either direction with matrix element $-1/(2h)$. Its energy is $-\cos(kh)/h$, with maximum group speed one. Let two such constituents have the extra site energy $m>0$ only when they occupy the same site. This is the familiar repulsively bound lattice pair of [Valiente and Petrosyan](https://arxiv.org/abs/0805.1812). The physical observation of repulsively bound pairs by [Winkler and colleagues](https://arxiv.org/abs/cond-mat/0605196) is background. Their experiment did not test the clock or relay here.

For now use the infinite line. Write the two site indices as $j,k$, and resolve total momentum by the phase $\exp(i(\pi+hp)(j+k)/2)$. The relative index $r=j-k$ then hops with matrix element $b/2$, where $b=2\sin(hp/2)/h$. There is one positive bound energy above the relative band. The normalized state, its contact probability and the speed of its centre are

```math
 E=\sqrt{m^2+b^2},\qquad
 \phi_m(r;p)=\sqrt C\, z^{|r|},\qquad
 z=\frac{b}{m+E},\qquad C=\frac mE,\qquad v=\frac{b\cos(hp/2)}E .
```

Indeed the free recurrence gives $2E=b(z+1/z)$, the contact equation gives $E=m+bz$, and summing squares fixes $C$. For $b=0$ the pair sits at relative zero. Distinct momenta are orthogonal by summing over common translations. A momentum patch crossing the zone edge uses the displayed continuous phase convention. On any interval of width smaller than $2\pi/h$ the resulting fibre transformation is isometric with the usual Fourier normalization.

Put a finite internal Hamiltonian $K$ on the head of this object. Make it operate **only at contact**, replacing $m$ by $mI+K$ there. The energy derivative $\partial_m E=C$ is also the occupancy of that contact. Consequently a weak splitting ticks at fraction $C$ of its rate at rest. Section 3 proves the dynamical version for arbitrary states. No relativistic clock postulate is used. The special square root results from the one-dimensional bound-state equation.

**A failure worth retaining.** At finite $h$,

$$
 v^2=(1-C^2)\cos^2(hp/2),\qquad
 (1+a)C^4-(1+2a-v^2)C^2+a=0,\qquad a=(mh/2)^2.
$$

The maximum speed of the pair is $\sqrt{1+a}-\sqrt a$ by maximizing over $C$. Below it there are generally two rates at the same speed. At $m=1,h=0.2,v=0.6$ the two are **0.79871473 and 0.12457980**. The first tends to $\sqrt{1-v^2}$ as $mh\to0$ at fixed speed, the other to zero. Merely measuring the speed or even the single-particle front cannot identify which clock was prepared. We use the branch with $hp\to0$.

## 2. Building a relay from local hops

Take two copies of the pair, O and A, whose heads each carry two kinds of internal register. The first stays with the head. The second can be exchanged, and consists of a clock qubit and a payload qubit. Two other particles carry exchangeable registers of the same type. Denote the outward and inward particles by F and R. Their hoppings are $-u/(2h)$ and $-w/(2h)$, with $u,w$ either 1 or $1/2$. For the mixed comparison one species of each hopping is present throughout. The choice of which travels out is made in the launch. The mates in the bound pairs have no exchangeable registers.

**Crossing rule.** Sort the four register carriers from left to right, with a fixed species order at coincidences. When one hops, its hopping term permutes the exchangeable registers so that their left-to-right list stays fixed. Coming back applies the inverse. This is a Hermitian nearest-neighbour Hamiltonian. Only carriers on the two sites of the hop can change order, even in a multiple coincidence. There is no distant sorting operation in the device. A site can be represented by one occupancy and internal-state space per named species, in the sector with one particle of each species in total. There are no other interactions except the two pair contacts.

On a contact of either pair choose the same internal generator

$$
 K=\tfrac12 n_{\rm fast}+\Omega(n_{\rm retained}+n_{\rm exchangeable}),
 \qquad n=|1\rangle\langle1|.
$$

The fast clock and retained slow qubit travel with the head. The exchangeable clock runs only while attached to a head in contact with its mate. The payload is degenerate. The fast clock can be launched in the positive X state to register many ticks. Its inclusion ensures the motion estimate covers order-one internal generators. We use $0\le\Omega\le 2/L$.

In the proof only, change basis at each configuration to store the exchangeable registers in sorted slots. Hops become ordinary scalar hops. Contact clock terms now use the slot occupied by that head. Thus the bare propagators for positions are separable, and all dependence on the order of the moving bodies sits in the bounded clock terms. In particular, the ordered payload slots are exact constants of this transformed evolution.

**Itinerary.** Let $L\ge100$ be an integer. The heads are launched with centres on $x_O=vt$, $x_A=L+vt$ at $v=1/4$. F travels at $u$ with centre crossing O at $t_1=L$. R travels at $-w$ with centre crossing A at $t_3$ below. These are initial momentum and centre settings of wave packets. There are no maintained moving walls.

$$
 t_2=t_1+\frac L{u-v},\qquad t_3=t_2+1,\qquad
 t_4=t_3+\frac L{w+v}.
$$

In the comparison trajectories the second slot starts on O. It passes to F at $t_1$, A at $t_2$, R at $t_3$, and O at $t_4$. F and R cross each other strictly between $t_2$ and $t_3$, exchanging unrelated slots. For an implementation with one fixed fast and one fixed slow messenger, the two mixed runs exchange which particle is launched on which ray. The tie convention remains fixed by physical species in both runs. The return carrier has been sent toward the meeting place in advance. Its blank state acquires the payload only through the local exchange at A. No derivation of a reflex that creates a new return particle is claimed.

## 3. A finite-mass error bound

This section controls wave-packet spreading, contact back-reaction, order uncertainty and the cost of replacing an infinite line by a finite one. Use

```math
 h=L^{-8},\qquad m=L^6,\qquad p_*=\frac{mv}{\sqrt{1-v^2}},\qquad C_*=\sqrt{1-v^2}.
```

Each bare pair starts in the bound band. Its momentum envelope is $`L^{-1/2}\cos(\pi(p-p_*)/(2L))`$ on $`|p-p_*|\le L`$, zero outside. Multiply by the spatial translation phase for the initial centre. Use this envelope shape also for each free messenger, around $kh=\pi/2$ or $-\pi/2$ as required. The carrier energies, resolution and resources therefore scale with $L$. None of the error estimates licenses fixed-cost motion arbitrarily close to the limiting clock law.

### The bare packets follow the intended rays

Over the interval $[0,7L]$ the root mean square distance of each constituent from its specified centre is at most $3/L$ in bare evolution. Here and below errors in vectors use Hilbert norm. For the pair let the contact parameter temporarily vary by $|\lambda|\le2$. On the momentum support $|p|<0.3m$, $|z|<1/2$. The vector $z^{|r|}$ has norm at least one and derivative in $z$ of norm bounded by $\sqrt{2\sum_{r\ge1}r^2(1/4)^{r-1}}<3$. Normalizing projects the derivative orthogonally and divides by the norm. From the formula for $z$ one gets

```math
 \|\partial_m\phi\|,\ \|\partial_p\phi\|\le4/m,\qquad
 \|r\phi\|<3 .
```

The bounds on both derivatives follow also from $|\partial_m z|=|z|/E$ and $\partial_b z=(m+\lambda)/(E(E+m+\lambda))$, with $E$ evaluated at $m+\lambda$.

With the unshifted $m$, the bare group speed differs from $v$ by at most $3/L^4$ and $`|C-C_*|\le 2/L^4`$. Indeed both $b/E$ and $m/E$ are Lipschitz in $b$ with constant at most $1/m$, $|b-p|\le h^2|p|^3/24$, and $1-\cos(hp/2)\le h^2p^2/8$. The unbound messenger velocity error is at most $(hL)^2/2$.

Position of the pair centre acts by $i\partial_p$ in the given fibre convention. After subtracting the centre ray, the derivative on the envelope costs $\pi/(2L)$, the derivative on the relative state at most $4/m$, and the propagation phase costs at most $7L\cdot 3/L^4$. Each constituent adds at most $3h/2$. These sum to less than $3/L$. The unbound messenger estimate omits the relative-state terms.

### Constant internal registers

First suppose the identities of the slots attached to the heads are prescribed by the **centre** order. This time-dependent evolution is used only for comparison. Between consecutive changes of order diagonalize each attached $K$, with eigenvalues $|\lambda|\le2$. On the ideal incoming product of bare packets and internal state, replace $\phi_m$ by $\phi_{m+\lambda}$ for that branch. This costs at most $8/m$ and makes the packet an exact bound-band superposition for the shifted evolution. After a time $t$ undo the replacement for the same cost. The remaining phase error is bounded by

```math
 t\,|E_{m+\lambda}-E_m-\lambda C_*|\le 5t/L^4.
```

Use the bound on $`C-C_*`$ and $|\partial_m^2 E|\le1/(m-2)$ in Taylor's formula. Orthogonality of the internal sectors gives the same norm estimate on superpositions and states entangled with a spectator. Thus, in each interval, the ideal internal evolution is generated by $`C_*K`$ and the bare spatial packet continues. There are at most six intervals and two contacts operating in parallel. Telescoping unitary errors gives a uniform bound

$$
 D_L=1000/L^3
$$

on replacing the prescribed-order propagator applied to the launch by that product approximation. At a switching instant the comparison simply changes which internal generator acts. No assumption of commuting successive operators is needed.

### Actual order of crossings

In the sorted basis compare the actual time-independent dynamics with the prescribed-order evolution by Duhamel's integral. The difference of the generators is supported where some carrier pair is ordered differently from its centres. Its norm is at most $4\Omega\le8/L$, because only two exchangeable clock terms can change. The comparison state's norm on this exceptional region is at most $D_L$ plus the sum of the six pair bounds

$$
 \min\left(1,\frac{6/L}{|x_i(t)-x_j(t)|}\right).
$$

This follows by applying the root mean square estimate to the difference of positions. No assumption of independent successive collisions or classical paths enters. For the two parallel heads the time integral is at most $42/L$. Each other pair has relative speed at least $1/4$. Integrate $\min(1,24/(L|t-t_{\rm cross}|))$ on both sides to obtain at most $48(1+2\log L)/L$ per pair. An upper bound on the total error from using centre order is therefore

$$
 B_L=\frac8L\left[\frac{240(1+2\log L)+42}{L}+7L D_L\right].
$$

### Preparation, finite box and decoding

The initial six individual packets can be restricted jointly to positions within $L/10$ of their respective centres, then normalized. The lost vector norm is at most $6\cdot30/L^2$, and normalization at most doubles this error. Projection is on positions alone, independent of the payload. The order of the four carriers on this support is definite. Use the same conventional slot assignment for the untruncated comparison in the sorted basis. The total cost is at most $360/L^2$.

Use a finite chain with open boundaries at $-200L$ and $200L$ in position units. All truncated initial positions lie within $10L$. In the interaction picture of the site-diagonal part (including the internal terms), the hopping has norm at most $6/h$ and still moves a single particle by just one site per application. Through order $180L/h-1$ the time-ordered expansions on the open interval and the infinite line coincide on the truncated initial state. The norm of their difference is at most

```math
 2\sum_{n\ge180L/h}\frac{(42L/h)^n}{n!}<L^{-3}.
```

For the first term use $n!\ge(n/e)^n$ and then a geometric tail with ratio at most $42/180$. The finite lattice can be extraordinarily large. This estimate proves finite existence and is deliberately conservative.

For every terminal time in $[6.9L,7L]$ the nominal order is R, O, A, F with all pairwise gaps at least $L/4$. Returning to the physical assignment instead of the ideal terminal permutation costs at most twice the exceptional norm, hence $288/L^2$. At $L=10,000$, using $\log L<10$, the combined norm error satisfies

$$
 D_L+B_L+360/L^2+L^{-3}+288/L^2 <0.00042 .
$$

This also bounds the trace distance on any accessible registers from the ideal outputs, by purification, the pure-state trace distance inequality and contraction under partial trace. It covers every payload input including entangled inputs. Missing arrivals are part of the bound. It does not assume postselection.

## 4. What an internal observer can read

Prepare at O the retained and exchangeable slow qubits in $(|10\rangle+|01\rangle)/\sqrt2$, with zero elsewhere on those qubits. This is a relative clock on a single assembly, with no phase preparation shared between O and A. Put an independent test bit or arbitrary unknown qubit on O's exchangeable payload. In the ordered comparison the payload remains in slot two, so it comes back to O. The retained slow excitation runs at rate $`\Omega C_*`$ throughout. The exchangeable excitation runs at that rate at O and A, and stops on F and R. Their **phase difference stops changing after the return**. The ideal relative state, up to a global phase, becomes

```math
 (|10\rangle+e^{i\Phi}|01\rangle)/\sqrt2,\qquad
 \Phi=\Omega C_* L\left[\frac1{u-v}+\frac1{w+v}\right].
```

The dwell at A has disappeared from the phase. Both qubits measure the same rate during the dwell, even though they are in different locations. The formula requires the two bodies to have the same drift and contact clock calibration. It requires a matched relay direction and a collision that transfers the active internal state. Each comparison is read locally at O at the end. No distant clock offset or count of ticks at A is supplied.

Take $u=1,w=1/2$ and then exchange their roles. The two bracketed quantities are $8/3$ and $24/5$, reproducing the [R589 mixed-race example](../Draft-R589/Common.md) along one axis. Set $`\Omega=\pi/(L C_* (32/15))`$. This is below $2/L$ and the two ideal relative states are orthogonal. A fixed two-outcome projection distinguishes the alternatives with error below 0.00042 throughout the terminal interval. The readout is a measurement of two registers on the same head, summed over all positions. A position-sensitive implementation is allowed to report the head location as well. No terminal position is selected. The proof grants this one readout in the interval and does not supply an automatic clock latch. The value of the tuning uses the nominated alternatives. A single uncalibrated phase cannot exclude arbitrary other speeds because of winding.

The same calculation at rest gives equal phases for swapped carriers. If $u=w=1$, locally measured half-flight time in the moving apparatus is $L/\sqrt{1-v^2}$, after dividing phase by $2\Omega$ and resolving winding. The number $L$ was the separation in the lattice coordinates. This is a **radar length** inferred in the moving frame. No argument here tells how a solid ruler of the same composition reacts to acceleration.

## 5. The record is necessary even if the dynamics keep running

Use a fair hidden payload $b=0,1$, with no external copy available to any decoder. All other states, the Hamiltonian, launches and return program are identical for the two inputs. Let $`t_*=(t_2+t_3)/2`$. At that time slot two is nominally on the moving head A, before the message returns. Its distances from O, F and R are at least $1/8$ in position units, for every tested assignment. Other carriers may even be crossing each other.

At $`t_*`$ the error before undoing sorting is bounded by

```math
 E_*=D_L+B_L+360/L^2+L^{-3}.
```

The bare comparison vector has norm at most $3\cdot48/L$ on configurations where A is not second, using only the three pair bounds involving A. Replace the permutation on this exceptional set by any that puts A second, leaving other configurations unchanged. This costs at most $288/L$. The resulting vector has **exactly** the payload $b$ on the payload qubit of A and the same remainder for either input. Sorting of the other registers may be in coherent superposition. It is independent of $b$. Thus both actual states are within trace distance $\delta=0.03$ of the corresponding ideal product states. The comparison can be made in the infinite position space by embedding the finite apparatus and extending the decoder, which does not affect the estimate.

Let any common local channel act on the payload qubit of A, independent of the answer. Count every retained output of that channel as the new memory. Its two local outputs have trace distance $\eta$. On the ideal inputs the processed global distance equals the processed local distance, because the remainder is identical and independent. The latter distance is at most $\eta+2\delta$. Comparing to the actual global states costs at most another $2\delta$, exactly as in [the earlier memory argument](../Draft-R589/Record.md). Every subsequent common evolution including all further collisions contracts trace distance. Even the best final global decision therefore satisfies

$$
 Q_{\rm processed}\le\min(1,(1+\eta+4\delta)/2).
$$

Perfect local erasure leaves at most **56%**. To achieve 90% requires $\eta\ge0.68$. In the intact experiment the local payload alone at O exceeds **99.95%**. The memory is a logical degree of freedom carried by A. The analysis assumes a channel addressing that degree and no uncounted environment side record. Additional access to the sender's original preparation record would invalidate the test. This establishes a required record for a successful communication task. A survival criterion must still be specified if loss of the answer is to terminate the machine.

## 6. Can the observed rate select the binding interaction?

So far the assumption that the clock runs at contact has been supplied. It can be tested against a larger family of microscopic clocks. Let any fixed finite-dimensional Hermitian generator $A$ run continuously and let the head also feel bounded internal fields $K_j$ when the relative separation in sites is $j$, $|j|\le R$. Take $R$ fixed as the lattice is refined. The matrices need not commute. Traces of internal generators are unobservable in the isolated internal test and may be removed from its answer. This section concerns one isolated pair with the same bare hopping and binding, in a separate calibration run.

**Finite-speed criterion in the scaling limit.** Write $\mathrm{var}(B)$ for the variance of the eigenvalues with equal multiplicity weights, and assume a nonzero rest spread. If this variance at each of **$2R+2$ distinct positive speeds** below $1/2$ equals $1-v^2$ times its resting value in the limit, then

* $A$ is scalar,
* every $K_j+K_{-j}$ for $1\le j\le R$ is scalar,
* the whole observable internal generator at speed $v$ is $\sqrt{1-v^2}$ times the traceless part of $K_0$.

Conversely these conditions suffice. The result refers to exact limiting measurements. It cannot exclude equal and opposite fields on opposite sides of the contact. For fields symmetric under exchange of the constituents it identifies the **only** relative separation at which a leading nontrivial clock interaction can act. No spatial metric beyond the common line and the speed calibration of the unbound carrier is needed for this calculation.

### Why the compression works even without commutation

At each momentum let $V$ insert the normalized bound vector into the relative coordinate with all internal amplitudes untouched. Let $Q=I-VV^\dagger$, $H_0$ the bare relative generator and $W=I\otimes A+\sum_j |j\rangle\langle j|\otimes K_j$. Its norm is uniformly bounded. The positive eigenvalue $E$ of the bare pair lies above the remaining spectrum by at least $E-|b|$ of order $m$ on the chosen packets. Indeed a positive rank-one perturbation can have at most one eigenvalue above the bare upper edge in each identical internal sector. Define the resolvent on the orthogonal complement only,

```math
 B=V^\dagger W V,\qquad D=(E-QH_0Q)^{-1}_{Q} Q W V .
```

Then
$$
 (H_0+W)(V+D)-(V+D)(EI+B)=WD-DB .
$$

Thus $`\|D\|\le\|W\|/(E-|b|)`$ and the difference of evolutions with undressed input and output $V$ costs at most $`2(1+|t|\|W\|)\|D\|`$ by integrating this residual. There is no adiabatic switching premise. On the packet in section 3, with the central momentum adjusted for the tested $v$, the compressed operator approaches

$$
 B(C)=A+C\sum_{j=0}^R x^j S_j,\qquad C=\sqrt{1-v^2},\quad
 x=\frac{1-C}{1+C},\quad S_0=K_0,\quad S_j=K_j+K_{-j}\quad (j>0).
$$

This follows from $|\phi_m(j)|^2=C(p) z(p)^{2|j|}$, $z(p)^2=(1-C(p))/(1+C(p))$, and $C(p)=C+O(L^{-4})$ uniformly on the support. The resulting phase error is $O(L^{-3})$ for times of order $L$. Fixed norm and fixed range matter here. The error estimate in section 3 uses the simpler exact contact solution, without relying on this generalization.

### The polynomial test

Use a tilde for traceless part and Hilbert–Schmidt norm normalized by internal dimension so that $`\|\widetilde B\|^2=\mathrm{var}(B)`$. Multiply the traceless compressed operator by $1+x$ to form the matrix polynomial

$$
 P(x)=(1+x)\widetilde A+(1-x)\sum_{j=0}^R x^j\widetilde S_j .
$$

The rate tests give $`\|P(x)\|^2=(1-x)^2\|P(0)\|^2`$ at those $2R+2$ points and automatically at rest. The difference is a real polynomial of degree at most $2R+2$, so it vanishes identically. At $x=1$ this forces $\widetilde A=0$. Divide by $(1-x)^2$. A polynomial vector of constant norm must be constant, since a highest nonzero positive degree coefficient contributes its strictly positive squared norm to twice that degree. This gives all conclusions.

At $R=0$, two speeds and rest suffice. One can be fooled by a clock with $K_0=Z$ and $A=-8Z/9$. Its gap passes at $C=0.8$ but fails at $C=0.6$. A more elementary countermodel is the freely ticking spectator $A=Z, K_j=0$ on the identical moving constituents. Its internal rate is independent of speed. Signal propagation and a functioning relay do not imply the clock law.

A quantitative caution follows already at $R=0$. Write $d(C)=\mathrm{var}(B(C))-C^2\mathrm{var}(B(1))$. At distinct $p,q$ in $(0,1)$,

```math
 \mathrm{var}(A)=
 \frac{q\,d(p)/(1-p)-p\,d(q)/(1-q)}{q-p}.
```

This is exact cancellation of the cross term and admits ordinary absolute error bounds. Comparing very similar speeds or speeds near rest is ill-conditioned. The higher-degree ideal test can be much worse.

## 7. When clock agreement actually forces equal speeds

Now allow two carrier species with positive hopping speeds $c_1,c_2$ and binding interactions of the same class. Either can also form a pair of its own kind. Replacing $b$ by $2c_i\sin(hp/2)/h$ and centering the packet at $`p_*=mv/(c_i^2\sqrt{1-v^2/c_i^2})`$ gives the same limiting argument with $C_i=\sqrt{1-v^2/c_i^2}$. Work at fixed common drifts $`0<v<\min(c_1,c_2)/2`$ and include rest. The assertion compares the two **normalized spectral variances** at matched drifts, without specifying what value the moving clock must show.

**Theorem.** Suppose that separating the constituents beyond their finite interaction range switches off each clock's internal splitting, so both $A_i$ are scalar. Each has nonzero rest spread. If their normalized variances agree at **$4(R_1+R_2)+4$ distinct positive speeds**, their unbound carrier speeds must be equal. The count is sufficient, with no optimality claim. This tests a stronger hypothesis than merely carrying working memories. It requires each selectable messenger species to support its own calibrated material clock of the stated type. The unequal-speed relay of sections 2–5 has both bodies of the fast kind.

Here is also a characterization of the loophole if the $A_i$ need not be scalar. Set $s=v^2$. Normalize the variance by its value at rest and write it as $F_i(C_i)=n_i(C_i)/(1+C_i)^{2R_i}$ using section 6. The numerator is a real polynomial of degree at most $2R_i+2$. The cleared difference
$$
 D(C_1,C_2)=n_1(C_1)(1+C_2)^{2R_2}-n_2(C_2)(1+C_1)^{2R_1}
$$
has total degree at most $2(R_1+R_2)+2$. Multiply $D$ over the four choices of radical signs. The product is even in each radical, so substitution leaves a polynomial in $s$ of degree at most $4(R_1+R_2)+4$. The tested values and rest force it to vanish identically.

Assume $c_1\ne c_2$. The two distinct linear polynomials $1-s/c_i^2$ and their product are nonsquares among real rational functions of $s$, by their simple zeros. Their square roots admit independent sign changes. Indeed if the second root were $a+b C_1$ with rational functions $a,b$, squaring would force $ab=0$ and one of those nonsquares to be a square. Thus adjoining both roots gives a field with the four sign choices as automorphisms. A product zero in a field forces a factor zero, hence all four vanish by applying the sign changes. Both $F_i$ are even rational functions of their own argument.

Each can have a finite pole only at $C_i=-1$, excluded by evenness and regularity at $+1$. A pole of the traceless matrix $B_i$ there would force one in its squared norm by positivity of the leading squared coefficient on the real line. Therefore each traceless matrix is polynomial, hence linear at most by its growth at infinity. The fractional expression in section 6 then forces all $\widetilde S_j=0$ for $j>0$ (the largest such $j$ would give a pole). Evenness additionally gives $\mathrm{tr}(\widetilde A_i\widetilde K_{0i})=0$. Thus the only common variance profile at unequal speeds is
$$
 1-\gamma s,\qquad
 \gamma=\frac{\mathrm{var}(K_{0i})}
 {c_i^2(\mathrm{var}(A_i)+\mathrm{var}(K_{0i}))}
$$
with the same $\gamma$ for both. If both autonomous splittings vanish this contradicts unequal speeds. Conversely exactly this loophole is realizable at any $0\le\gamma\le\min_i c_i^{-2}$ by $`A_i=\sqrt{1-\gamma c_i^2}\,X`$ and $`K_{0i}=c_i\sqrt\gamma\, Z`$. Even every normalized gap of these two-level clocks agrees. Comparing gaps alone then misses a change of internal axis.

This is an exact conditional selection result within one family of microscopic laws. It still needs matched drifts, verified ambient hopping and binding type, access to the unbound modes and the separated-constituent control. It is independent of the triangular arrival symmetry used in [R589](../Draft-R589/Common.md).

**A finite-tolerance case.** With pure contact clocks ($R_i=0$, $\widetilde A_i=0$), one positive speed actually suffices. Then $F_i=1-v^2/c_i^2$ exactly in the limit. If the difference of the normalized variances, including conversion from finite data to the limiting prediction, is at most $\epsilon$, then
$$
 |c_1^{-2}-c_2^{-2}|\le\epsilon/v^2 .
$$
Thus a material rate comparison can test a speed difference even without racing both carriers. For larger unknown profiles the exact polynomial criterion is not a noise bound.

**Which speed is at stake?** The free single-particle channel of each species has a threshold front at its stated hopping speed $c_i$ in the ballistic limit. Indeed conjugating the free hopping propagator by the position weight $\exp(\lambda x)$ bounds its norm by $\exp(t c_i\sinh(\lambda h)/h)$ for $\lambda>0$, by the norm of the imaginary part of the weighted generator. This follows first on a finite box from the two shifted hopping coefficients. Transfer from $x\le0$ to $x\ge d$ therefore has norm at most $\exp(-\lambda d+t c_i\sinh(\lambda h)/h)$. For $d/t>c_i$ bounded away from $c_i$, a fixed sufficiently small $\lambda$ gives exponential decay as $t$ grows. The free packets in section 3 attain the edge with sublinear windows. This statement concerns separately selectable carriers on a specified leg. The fastest possible network with all conversions allowed can hide the slower species.

## 8. Evidence and limits

[The replay](matter.py) uses Python with NumPy and SciPy. It diagonalizes 45 relative-coordinate matrices, checks both speed branches and compares a clock's full relative spectral evolution to its predicted phase. It constructs a separate **54,000-dimensional open-line collision** between a moving bound pair and one unbound messenger in the one-label sector. The matrix is assembled in physical position order with explicit exchange on crossing. The code checks exact block separation to numerical precision after sorting. With the displayed packet settings the transfer probability is 0.9663560 and the coherence magnitude relative to a vacuum branch is 0.9148764. This small demonstration has different parameters from the six-body bound.

The remaining checks cover ray order, time integrals, the analytic error budget, a noncommuting odd contact profile, inversion from two spreads, unequal-speed counterexamples and an exact rational example of the signed-product degree bound. [Complete transcript](matter.txt). The six-body theorem is a written estimate. No large six-body array was simulated. No Lean verification of this paper or experimental validation is claimed.

[Smith and Ahmadi](https://arxiv.org/abs/1904.12390) study quantum clocks using relativistic particles. Here the question is what a specified microscopic binding law and transport protocol can produce, and what a rate comparison can infer inside that model. The earlier [R578 clock criterion](../Draft-R578/Rates.md) starts with a first-order wave pencil. Here the material pair arises under nearest-neighbour hopping with contact energy. The price includes prepared species, a special momentum sector, a sequence of changing masses and bandwidths, an initial return schedule and a terminal measurement. For $L=10,000$ even the number of sites alone is $400L^9+1$. The bound demonstrates finite existence. It would be impractical to build that laboratory. The remaining task is to explain the common calibration, assembly, stability and availability of the carriers from a more basic law.
