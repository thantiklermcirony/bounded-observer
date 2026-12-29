# One local trigger and a record that waits

**Daniel John Murray · Bounded Observer · R386 · 29 December 2026 · Local research draft**

[Field estimates](../Draft-R384/Scale.md) · [Local readout](../Draft-R385/Local.md) · [Synthetic checks](jumps.py) · [Output](jumps.txt)

A single action at one site can start the detector. A signal travels through the apparatus and returns to that site. Its return tells the observer when the record is ready. Nobody has to set a common start time on clocks scattered across the field.

**The price here is an open quantum system.** Local memoryless reservoirs carry away information about the progress of the operation. They must preserve coherence between two possible data words. If they reveal even a little about which word is present at every gate, the distinction eventually disappears as the apparatus grows.

## 1. Claim and premises

Use the two prepared media and observation channels of [R384](../Draft-R384/Scale.md). The graph is the even cubic torus, side $L\ge4$, with $N=L^3$ sites. The fast medium is a spin $S=512$ antiferromagnet with staggered selection $0\le h\le S/(64L^2)$ in its normalized ground projector. Write $a=S(S+1)$. The slow medium uses the exchange preparation in the sector of zero total sign. The local observations $C_i$ are the calibrated staggered transverse spin and normalized sign, respectively. The same apparatus is used in either case. Its design may use $L$ and the fast alternative's $h$.

Define

```math
 \rho=\max\{1,(hN^2/S)^{1/4}\},\qquad
 D=(\rho N)^{1/4},\qquad R=\max\{D,\rho N/m\}.
```

Allow an integer $\rho L^2\le m\le N$ sensing sites. The only coupling of the controller to the medium is $\sum_i C_i\otimes B_i$, with $`\|B_i\|\le\kappa/N`$, where $50<\kappa<94$ as in R384. Charge the support of the entire coupling operator, even when the initial state makes it inactive. Each output is a measurement at the root. A trial has contrast $\Delta=|\sqrt{P_F}-\sqrt{P_S}|$ for one common event, where $F,S$ denote the fast and slow alternatives. R385's target was $0.009$.

Give the **apparatus** local Markov reservoirs with bounded rates independent of $L$. They couple to the apparatus only. Give it bounded local state dimensions, prepared blank registers, an installed routing pattern and a local trigger. No clock is running before the trigger. The law thereafter is time independent.

Under these assumptions the following hold.

* A binary event with $\Delta>0.0109$ is available within time $O(R)$ and before the R384 deadline $\tau L$, where $0.0004<\tau<0.000405$. The event includes completion. Incomplete trials count as zero.
* Alternatively the observer can wait for the local completion flag. Completion occurs almost surely with root mean square waiting time $O(R)$. The completed record is stationary in this model. An individual random waiting time has no deterministic cap.
* For a single local outcome with contrast at least $0.009$, bounded local Markov control still takes time $\Omega(R)$ under the stated access budgets. This applies to a fixed deadline and to the larger of the two mean completion times for a locally latched decision.

The result is conditional on the spin estimates and initial preparations of R383–R384. Time to produce those fields, construct the wiring, or supply the reservoirs is outside the claim.

## 2. An apparatus with no running clock at launch

Use the compact tree from [R385, section 4](../Draft-R385/Local.md). Set

```math
 M=\min\{m,\lceil D^3\rceil\},\quad B=\rho N/M,\quad
 g=10^6,\quad t_0=100B/g,\quad b=18/N,\quad s=0.0018 .
```

Then $bMt_0=s\rho$, $\rho L^2\le M\le m$, and $B\le R\le L$. Since $D\ge64^{1/4}$, $M\le D^3+1\le2D^3$ and $B\ge D/(1+D^{-3})>0.957D>2.70$. Both $m$ and $\lceil D^3\rceil$ are at least $\rho L^2$ because $\rho\le L$.

In a cube of side $k=\lceil M^{1/3}\rceil$ take the first $M$ sites ordered by $x+ky+k^2z$, starting at the origin. Each site has as parent the site obtained by decrementing its last nonzero coordinate in the order $x,y,z$. The parent always exists. The tree has height at most $3(k-1)<3D$ and at most three children per site.

Each sensor has a data qubit, a mode (dormant, on, stopped or returned), and three bits to record which children have returned. Missing children count as returned. Initially every data qubit is zero and every sensor dormant. A separate path carries a classical signal, initially absent. The local trigger puts the root data qubit in $|+\rangle$, sets its mode to on, and launches the path signal. The following rules are always present. Each enabled transition fires at rate $g$.

1. **Broadcast.** An on or stopped parent with a dormant child applies controlled NOT from parent to child and switches the child on. A stopped parent can still activate an overdue child.
2. **Delay.** The signal makes $K=\lceil100B\rceil$ successive transitions, returning to the root. Its last hop stops the root. The hardware can use $\ell=\lceil B\rceil\le L$ consecutive sites on a coordinate line, with the root at one end. Go to the other end and back. Distribute $K-2(\ell-1)$ extra on-site steps along the outward path, at most 100 per site. This is possible since $`2(\ell-1)<K\le100\ell`$. The location and local step of one moving signal suffice. The line can overlap the sensor tree, using separate registers.
3. **Stop.** When a parent is stopped and its child is on, a transition stops that child. Thus even a very early returning signal waits for a late activation along each edge.
4. **Return.** A stopped child whose children have all returned applies the same controlled NOT from its parent to itself. It switches to returned and sets the corresponding bit in the parent's mask. The root is done when stopped with all its children returned.

The coupling at each selected site is $`-b\,C_i\otimes Z_i^{\rm data}\Pi_i^{\rm on}`$. All $M$ sites are charged throughout a fixed trial. A transition on an edge needs only the registers at its endpoints. The extra path has bounded state dimension at each site regardless of length. It programs a delay through travel and a count of local steps. The common rate $g$ and the geometry of the path are physical standards supplied to the model.

### Why random delays leave the two words coherent

For every allowed local flag transition $p\to q$, take one jump

```math
 J_{qp}=\sqrt g\,|q\rangle\langle p|\otimes U_{qp},
 \qquad
 \mathcal D_J(\omega)=J\omega J^\dagger-\tfrac12\{J^\dagger J,\omega\}.
```

Here $U$ is the whole controlled NOT or the identity. The generator is the Hamiltonian commutator of the field and sensing terms, plus the sum of these dissipators. A guard involving several flag values can use one jump per eligible classical input. Uninvolved registers carry the identity. The number of local rules per site and per edge is bounded. The rate $g$ is per enabled rule, distinct from a bound on the aggregate generator norm.

Since $J^\dagger J=g|p\rangle\langle p|\otimes I$, each flag block loses weight at the sum of its enabled rates. Incoming blocks have their data transformed by the indicated gates. An initially classical flag distribution stays classical, so the dynamics is exactly a mixture of continuous-time jump histories with conditional unitary data and field evolution. The probability of a history is independent of the data and of the field alternative. The memoryless exponential waits can be represented by fresh independent variables as each rule becomes enabled. The rates stay fixed if a different, compatible rule fires first.

At every step, the sites already copied and still awaiting return form a connected subtree containing the root. Within either computational branch all of these qubits have the root's value. A returning child is a leaf of this subtree, so its gate restores it to zero. Sensing is diagonal in the copied value. Consequently, along any completed history, the two field vectors evolve under $H-E_0\mp V(t)$, with

$$
 V(t)=b\sum_{i\ {\rm on\ at}\ t} C_i .
$$

The words reduce to one qubit at the root. For a purification $\Omega$ of the respective preparation, let $\psi_\pm$ be the evolved unit vectors from $\Omega$. The conditional probability of the negative $X$ outcome at the root is $`\|\psi_+-\psi_-\|^2/4`$. This identity holds even if one part of the tree finishes before another part starts. After completion no further jumps are enabled and the sensing Hamiltonian is inactive. The field can continue to evolve freely without changing the reduced root state.

For context, [Verstraete, Wolf and Cirac](https://arxiv.org/abs/0803.1447) study computation using local time-independent coupling to memoryless environments. The calculation here concerns the timing, access and readout of the specified two-field test.

## 3. Bounding the random exposure without a shared phase

Assign independent exponential waits of rate $g$ to the broadcast, stop and return on each edge. Let $X,Y,Z$ be the respective maxima of sums of these waits along a root-to-leaf path, with the return sum taken in reverse order. Let $W$ be the independent time of the delay signal. The last activation occurs by $X$. With late activations allowed, the last stop occurs by $W+X+Y$ and the last return by $W+X+Y+Z$. Indeed one can upper bound all stop times by delaying the start of every stop until the root is stopped and every activation has occurred, then propagating down. The same argument from the leaves bounds the return times.

For one path of $p<3D$ edges the exponential moment at $g/2$ of its total wait is $2^p$. A union bound over at most $M$ leaves therefore gives

$$
 \Pr(gX>u)\le 2D^3\exp(3D\log 2-u/2)
$$

and the same for $Y,Z$. At $u=12D$ denote this bound by $q_D$. It decreases for $D\ge64^{1/4}$, with $3q_D<0.00208$. Also $12D/g<0.13t_0$.

The variable $gW$ is a sum of $K$ independent unit-rate exponentials. For either tail at fraction $x$ of its mean, the corresponding Chernoff bound is $\exp[-K(x-1-\log x)]$, using the moment generating function $(1-z)^{-K}$ at $z=1-1/x$. Here $100B>270$ and $100B\le K<100B+1$. We can use $x=0.85$ on the low side and $x=1.15(270/271)$ on the high side, and replace $K$ by 270 in the exponent. Thus

$$
 \Pr(W\notin[0.85,1.15]t_0)<0.108 .
$$

Call a path good if $W$ lies in this interval and $X,Y,Z\le12D/g$. Its probability exceeds $0.88$. This event is used only in the proof. The detector never selects or rejects a history by its duration.

On a good path the signal returns after all activations, so all stops occur by $W+Y$ and all returns by $W+Y+Z<1.41t_0$. Let $n(t)$ count the sites then on, $T$ be the time of the last stop, and

```math
 A=\frac{1}{Mt_0}\int_0^T n(t)\,dt .
```

Each site is on for at least $W-X$ and at most $W+Y$. In particular

$$
 0.72\le A\le1.28,\qquad T/t_0\le A+0.26 .
$$

The last inequality follows from $T\le W+Y$ and $At_0\ge W-X$. The timing cost depends on the aggregate exposure. The observer need never reconstruct each arrival time.

For the slow-side error we need a bound even on atypical paths. Integrating the preceding tail bound above $12D$ gives

$$
 \mathbb E[(gX)^2]\le(12D)^2+4(12D+2)q_D<(12.01D)^2.
$$

The final inequality follows with $q_D<0.000694$ and $D\ge64^{1/4}$. Thus each of $X,Y,Z$ has root mean square below $0.126t_0$. Also $`\|W\|_2/t_0=\sqrt{K(K+1)}/(100B)<1.006`$. By the triangle inequality in mean square, $T$ has root mean square below $1.258t_0$ and the completion time below $1.384t_0$. There are finitely many enabled transitions in a run and every required transition eventually fires with probability one.

## 4. A changing set of contacts

This step extends the fixed drive in [R384, sections 4–5](../Draft-R384/Scale.md) to a different subset of the apparatus at each time. Work conditionally on the classical history and let $H_0=H-E_0\ge0$ on the relevant field space. Use the fast medium. Its collective transverse variable is $X_s=\sum_i C_i/\sqrt N$. Define

```math
 \lambda(t)=bn(t)/\sqrt N,\qquad
 \theta(t)=\int_0^t\lambda(u)\,du,\qquad
 z_\pm(t)=e^{\pm i\theta(t)X_s}\Omega .
```

At the last stop $\theta(T)=s\rho A/\sqrt N$. Write $W_0(t)=V(t)-\lambda(t)X_s$. Its coefficients sum to zero and have Euclidean norm at most $b\sqrt{n(t)}$. It commutes with $X_s$, so the bound on nonconstant spatial modes gives

```math
 \|W_0(t)z_\pm(t)\|\le w(t)=b\sqrt{231L n(t)} .
```

For completeness, the energy inequality only requires an instantaneous double commutator bound. In state $\psi$ of energy $E=\langle H_0\rangle_\psi$, the energy after rotation by $V$ is nonnegative and has second derivative bounded by $`C=\|[V,[H_0,V]]\|`$. The upper Taylor quadratic at zero must be nonnegative at all real angles. Hence the absolute first derivative is at most $\sqrt{2CE}$. This also bounds the rate of energy change under $H_0\mp V$. On each interval between jumps, R384 gives $C\le13ab^2 M$. Field vectors are continuous at each flag change, so integration from zero yields

$$
 \langle H_0\rangle_{\psi_\pm(t)}\le13ab^2 M t^2/2 .
$$

One may integrate the derivative of $\sqrt{E+\epsilon}$ first and let $\epsilon$ decrease to zero. For the collective trial rotation the corresponding double commutator with $X_s$ has norm at most $13a$, giving $\langle H_0\rangle_{z_\pm(t)}\le13a\theta(t)^2/2$ by the same Taylor estimate about the ground vector.

Let $`d(t)=\|\psi_\pm(t)-z_\pm(t)\|`$. Differentiating the real part of the overlap leaves the $H_0$ term and the residual drive $W_0$. For the first use Cauchy–Schwarz with $H_0^{1/2}$. For the second subtract the real trial expectation $\langle z_\pm,W_0 z_\pm\rangle$ before taking the imaginary part. Since $\theta(t)\le bMt/\sqrt N$,

$$
 \tfrac12(d^2)' \le c(t)+w(t)d,\qquad
 c(t)=\frac{13a b^2 M^{3/2}}{2\sqrt N}t^2 .
$$

Consequently $d(T)\le\int_0^T w+\sqrt{2\int_0^T c}$. To see this, on each interval where $f=d-\int_0^t w$ is positive one has $ff'\le c$, and the interval starts at $f=0$. Continuity bridges the jumps. Cauchy–Schwarz in the integral of $\sqrt{n(t)}$ now gives

```math
 d(T)\le bt_0\sqrt{231 L M}\sqrt{A T/t_0}
     +\sqrt{13a/3}\,bM^{3/4}N^{-1/4}T^{3/2}.
```

Set $y=\rho/L$. Use $M\ge\rho L^2$, $t_0=\rho N/(10000M)$, $bMt_0=s\rho$ and the good-path inequalities. In particular $\sqrt{A(A+0.26)}\le A+0.13$. The error in either branch, and hence in their half-distance, is at most

```math
 E_y(A)=s\sqrt{231y}\,(A+0.13)
 +s\sqrt{13a/30000}\,y^{3/4}(A+0.26)^{3/2}.
```

### Fast field

Write $`r=\|z_+(T)-z_-(T)\|/2`$. Use the orientation estimates of R384 with the new integrated angle.

* For $hN^2/S\le1$, $\rho=1$, $y\le1/4$ and $`\|X_s\Omega\|/(S\sqrt N)\ge0.05`$. Since $`\theta(T)\|X_s\|\le sSA\le1.18`$, the chord bound from concavity of sine on $[0,sSA]$ gives $`r=\|\sin(\theta(T)X_s)\Omega\|\ge0.05\sin(sSA)`$.
* For $hN^2/S\ge1$, $y\le64^{-1/4}$. The staggered magnetization per site is at least $0.98S$ and the uniform transverse standard deviation in R384's normalization is below $8.61\rho/\sqrt N$. The two opposite rotations have opposite uniform transverse means. The mean and second moment bound in [Turn](../Draft-R383/Turn.md) gives
  $$
   r\ge \frac{0.98\,(0.99)S s A}
                  {2\sqrt{8.61^2+(1.28 S s)^2}} .
  $$
  Here $\sin(\theta(T)/\sqrt N)\ge0.99\theta(T)/\sqrt N$ since $s\rho A/N\le1.28s/L^2$.

For each case the stated lower bound on $r$ minus $E_y(A)$ at the corresponding upper limit of $y$ is concave in $A$. The endpoints suffice. The following values are rounded down.

| Regime | $A=0.72$ | $A=1.28$ |
|---|---:|---:|
| Weak or zero selection | 0.012582 | 0.013961 |
| Stronger selection | 0.014670 | 0.026084 |

Thus each good history gives a conditional square root probability above $0.01258$ on the fast medium.

### Slow field and the local decision

For any history the slow preparation has Gram matrix bounded by $I/2$. Duhamel comparison of each branch with the undriven vector gives a conditional negative-outcome square root probability at most $`b\sqrt{M/2}\,T`$. The same upper bound applies if an incomplete run scores zero. Average **probabilities** over histories and then take square roots. For the event “done and negative” at any fixed time in $[1.42t_0,4t_0]$, or on waiting for completion,

```math
 \sqrt{P_F}>\sqrt{0.88}\,(0.01258),\qquad
 \sqrt{P_S}\le1.258s\rho/\sqrt{2M}
 \le1.258s/\sqrt8<0.000801 .
```

The contrast exceeds $0.0109$. The latest fixed read time is $4t_0=0.0004B\le0.0004R<\tau L$. Even charging all sensing sites for this entire period uses $4Mt_0=0.0004\rho N$ site-time units. The optional wait-until-done procedure has the mean square guarantee above, with no fixed upper bound on the last jump.

For example, after 60,000 independent fresh trials call the field fast if at least two trials give the event. With $`p=0.000139<P_F`$, the fast miss probability is bounded by $(1+60000p/(1-p))e^{-60000p}<0.0023$. With $P_S<6.42\cdot10^{-7}$ the slow false alarm probability is below $(60000\cdot6.42\cdot10^{-7})^2/2<0.00075$ by the pair union bound. These are theoretical risks under the stated preparations and independence assumptions. The time theorem refers to one trial.

## 5. Why bounded local jumps do not beat the time exponent

We allow time-dependent piecewise continuous Markov control on the apparatus alone, common to both media and independent of their initial states. Initial entanglement within the apparatus is allowed. Feedback must be physically registered and transmitted by the local dynamics. The only field contacts remain the on-site Hamiltonian terms of section 1. Treat each site as its local field and apparatus together, on the full tensor product even if the initial field is in an invariant sector. Assume a size-independent bound $j$ on each edge generator in completely bounded operator norm, assigning on-site generators to incident edges. Each term generates unital completely positive evolution in the Heisenberg picture. The upper construction has a fixed such bound since its local dimensions, rules and rates are bounded.

The following is a nearest-neighbour version of a [Markovian locality estimate](https://arxiv.org/abs/1111.4210). Propagate the root effect backwards for elapsed time $u$ as $E(u)$ with $0\le E(0)\le I$. For a set $X$ define $F_X(u)$ as the supremum of $`\|\mathcal K_X E(u)\|`$ over maps supported on $X$, annihilating the identity and of completely bounded norm at most one. In the equation for $\mathcal K_X E$, edge terms disjoint from $X$ commute with $\mathcal K_X$ and generate a contraction. Every edge term meeting $X$ contributes at most $jF_e(u)$ since its generator annihilates the identity. Variation of constants yields

```math
 F_X(u)\le \mathbf 1_{\{\mathrm{root}\in X\}}
             +j\sum_{e\cap X\ne\varnothing}\int_0^u F_e(v)\,dv .
```

Start at one site $i$ at distance $d$ from the root. There are at most six choices for the first edge and twelve at each subsequent step. Since $F_X\le1$, iteration has vanishing remainder, giving $`F_{\{i\}}(u)\le\sum_{n\ge d}(12ju)^n/n!\le\exp(vu-d)`$ with $v=12ej$ and $e$ here Euler's number.

At time $t$ remove only sensing terms at distance greater than $(v+1)(T_f-t)+60$ from the root for a deadline $T_f$. Variation of constants compares the effects in operator norm. The total norm of the removed commutator maps before spatial suppression is at most $2S\kappa$. The error in each outcome probability is therefore at most $2S\kappa e^{-60}\int_0^{T_f}e^{-u}du$. The two square root errors sum to less than $2\cdot10^{-8}$ using $|\sqrt p-\sqrt q|\le\sqrt{|p-q|}$. This argument propagates the effect itself because a general Markov evolution need not preserve squares.

On retained contacts put $`w_i=N\|B_i(t)\|/\kappa`$ and set removed weights to zero. Define $`Q=\int_0^{T_f}\sum_i w_i(t)\,dt`$, $q=Q/(\rho N)$. The free-state comparison used in [R385, section 3](../Draft-R385/Local.md) still applies. To see this, split each short step into free field evolution, an apparatus channel and a sensing unitary. Dilate each apparatus channel with a fresh ancilla, retaining all old ancillas for the comparison. On the uncoupled trajectory the purified field remains the ground vector and the free controller state is common. Telescoping against the coupled trajectory, the norm difference at a sensing step of length $dt$ is bounded by the norm of the contact Hamiltonian on that free vector times $dt$. Take the time-step limit at each fixed size by the finite-dimensional product formula. No dilation is used for signal propagation in the preceding locality argument.

Summed over both alternatives, the free-vector bounds are $`16\sqrt L(\sum_i\|B_i\|^2)^{1/2}`$ from the nonconstant fast modes and the slow modes, and $`S\sum_i\|B_i\|/\rho`$ from the constant mode. Applying the square root of the final effect to the compared vectors bounds the square root probability differences. Since $w_i^2\le w_i$ and $T_f\le\tau L$,

$$
 \Delta\le2\cdot10^{-8}+\kappa\left(16\sqrt{L T_f Q}/N+S Q/(\rho N)\right)
 \le2\cdot10^{-8}+18\sqrt q+48128q .
$$

At contrast $0.009$ this forces $q>5\cdot10^{-8}$. Also $\Delta\le2S\kappa T_f$ by the direct free comparison without deleting contacts, whence $T_f>9\cdot10^{-8}$. A ball of radius $r$ contains at most $(2r+1)^3$ sites. Thus $Q\le\min(mT_f,C^3T_f^4)$ with $C=2v+2+1.4\cdot10^9$. Substitution gives $T_f=\Omega(R)$ as claimed.

For an eventual latched bit let $t$ be the larger mean completion time under the two alternatives, assuming it is finite. Take $T_f=10^6t$. If $T_f>\tau L$ the mean lower bound already follows from $R\le L$. Otherwise the probability of not finishing by $T_f$ is at most $10^{-6}$ per alternative. Truncating the latched event loses at most $0.002$ contrast. At the remaining $0.007$ the same argument works with $q>4\cdot10^{-8}$, $T_f>7\cdot10^{-8}$ and $C=2v+2+1.8\cdot10^9$. This proves the mean-time statement. No rare successful subset may be postselected in either bound.

## 6. A way to break the detector

The timing record and the data record play different roles. Suppose that each controlled NOT also leaves a fresh unobserved environment state whose overlap between the two data branches has modulus at most $\eta\le1$. Assume the gate otherwise acts as before and leaves all flag rates unchanged. Every completed history has $2(M-1)$ such gates. The off-diagonal block of its final root density matrix picks up the product of the overlaps. The two diagonal probabilities remain equal. The contribution to the difference of the negative-outcome probabilities between the fields is therefore bounded by $\eta^{2(M-1)}$. The same bound survives averaging over histories because the timing law is common and incomplete histories contribute zero. Consequently

$$
 \Delta\le\eta^{M-1}.
$$

In particular, splitting each gate into two jumps that separately identify the copied data value destroys the signal completely for $M>1$. The wait statistics can remain exactly the same. Every fixed $\eta<1$ eventually fails at fixed contrast without some other protection. The open construction needs a reservoir that distinguishes transitions while leaving the two data branches indistinguishable.

An exact indefinitely stable output also distinguishes this model from a closed finite apparatus and field under a time-independent Hamiltonian. The two finite unitaries return simultaneously arbitrarily close to the identity along unbounded times. For example take a convergent subsequence of the integer powers of their direct sum and choose pairs of late terms with increasingly large index gaps. Their quotients approach the identity. With a common initial blank output the contrast therefore returns arbitrarily close to zero. This argument permits long finite observation windows and leaves open how efficiently a finite reservoir can approximate the jump process for such a window.

The construction assumes prepared matter, calibrated observation axes, a common local rate, ideal gates, a routing pattern and a continuing Markov environment. It gives no derivation of these resources from the observer alone. The [synthetic verifier](jumps.py) checks the constants, examples of the routing and asynchronous control, and the effect of branch leakage. It does not simulate the full spin medium or demonstrate that such reservoirs occur in nature.
