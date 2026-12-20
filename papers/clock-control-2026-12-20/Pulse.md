# Can one local pulse replace a fourth clock?

[Illustrated account](One-Local-Pulse.pdf) · [Three-order classification](Strip.md) · [The short shift](Shift.md) · [Lean algebra](Pulse.lean) · [Exact checks](Pulse.py) · [First reading](Plane.py) · [Circuit proof](FreeCircuit.md) · [Four readings](Meter.md)

A local equation can require an update that reaches the whole system. This distinction removes the extra coefficient found in the three-clock calculation **if a single localized free signal can continue to have finite support in the designated ticks**. We only count affected records. No metric radius or speed bound is used in this criterion.

## 1. What this adds

Start with the [stable three-order family](Strip.md), including its assumptions of a finite linear rule, reciprocal work, free input variation, translations, symmetry, conservation and stability for all spatial frequencies. The four constant coefficients are $t,p_1,p_2,p_3$ and the surviving short shift has strength $\gamma$. In full cells let $X,Y,Z$ sample one step ahead in each spatial direction and $U$ sample the next tick. The spatial contraction carries
$$
 P_0=t+\gamma(2-UXYZ-(UXYZ)^{-1}).
$$
All $p_i$ are nonzero, with sign opposite to $t$. A curvature component on its own parity has one real field per cell. In an interval of vacuum it obeys
$$
 A f_{n+2}+B f_{n+1}+C f_n=0,\qquad
 D=\sum_{i=1}^3\frac{\alpha_i^2}{\alpha_0^2p_i}(X_i+X_i^{-1}-2),\quad (X_1,X_2,X_3)=(X,Y,Z),
$$
$$
 A=1-\gamma XYZD,\quad B=-2+(t+2\gamma)D,\quad C=1-\gamma(XYZ)^{-1}D .
$$
This is the scalar curvature equation in the classification, multiplied by $U/\alpha_0^2$. Count ticks only where the homogeneous equation holds, allowing any required buffer after the drive. For two preparations with identical subsequent forcing one may take their difference.

**[P] Finite duration.** Suppose a component differs from zero somewhere in the first pair of slices $f_0,f_1$, both finitely supported. Choose any coordinate axis. Let $r$ be the difference of the greatest and least cell addresses occupied along that axis in the union of the two slices. A single plane has $r=0$. If every slice through $f_{r+4}$ has finite support, then $\gamma=0$. The nonzero component can be either electric or spatial curvature. The conclusion needs neither compactness of a gauge representative nor the ability to prepare an arbitrary source.

Thus three specified orders imply the fourth order's support within this class, given the pulse premise. The four unspecialized constants still require calibration. The assertion is exact, and concerns the number of sites with changed readings. It never identifies absence of a measurable change with mathematical zero.

## 2. Proof using a finite interval

Use the first axis for the chosen span, with a permutation if needed. Encode a finite slice by a real Laurent polynomial with coefficient of $X^aY^bZ^c$ at spatial position $(-a,-b,-c)$ relative to its parity origin. Products represent translated sums. Translate all slices together so that the first two involve only powers of $X$ between 0 and $r$.

Suppose $\gamma\ne0$. Set $Y=y,Z=z$ at generic **real** values close to $-1,-1$, retaining $X$ as the only variable. These are evaluations of finite polynomial identities. They need not be physical Fourier phases. Choose the values so that the first pair does not vanish identically. The forbidden choices cannot fill any open set, since at least one coefficient is a nonzero Laurent polynomial in $y,z$.

* The degree of $A$ is exactly two. Its leading coefficient is $-\gamma yz\alpha_1^2/(\alpha_0^2p_1)$ and we avoid the exceptional values where its constant term vanishes.
* At $(X,Y,Z)=(\pm1,-1,-1)$ the two temporal roots are distinct, nonreal and on the unit circle. Indeed the spatial frequency is nonzero, the coefficients are real there, $A=C$, and the [strict stability test](Strip.md) gives $B^2-4AC<0$. In particular $A$ is nonzero at both points. For nearby $y,z$ it remains nonzero at $X=\pm1/(yz)$.
* $A$ and $c=X^2 C$ are coprime. Their combination $A-(yz)^2 c=1-(Xyz)^2$ leaves only those two possible shared roots. Also $A$ is coprime to $X$.

Define the pair form
$$
 Q_j=A f_{j+1}^2+B f_j f_{j+1}+C f_j^2 .
$$
The recurrence gives $A Q_{j+1}=C Q_j$ by multiplication. At a real $X$ near $-1$ the discriminant is still negative. Avoid the finitely many common zeros of the first pair there. The form is definite at that evaluation, so $Q_0$ is a nonzero Laurent polynomial.

After $n$ updates, $A^n Q_n=C^n Q_0$. If all slices are finite, this forces $A^n$ to divide $X^2 Q_0$ as ordinary polynomials. To see this, clear all negative powers by a sufficiently large common power of $X$. Neither $X$ nor $X^2 C$ has a common factor with $A$. Thus no factor of $A^n$ can be paid for by those terms. But $X^2 Q_0$ has degree at most $2r+4$, while $A^n$ has degree $2n$. Hence
$$
 n\le r+2 .
$$
The pair ending at tick $r+4$ requires $n=r+3$ updates. This proves the claim. No bound on the positions, number of sites or amplitudes of the later finite slices was imposed.

[Pulse.lean](Pulse.lean) checks the pair identity and its iteration, definiteness at one real evaluation, degree bound and finite-duration implication after polynomial clearing. Its coefficients are $a=X^2A,b=X^2B,c=X^2C$. A single further power $X^m$ applied to every slice makes them ordinary polynomials. The original first two are the theorem's $u,v$. Specialization, coprimality and the tensor reduction are written arguments. [The exact replay](Pulse.txt) checks examples of the obstruction.

## 3. What if a wave has tiny tails everywhere?

There is a stronger route that never assumes any exactly compact slice. At each finite tick require the absolute spatial sum to remain finite after weighting by $\exp(\mu(|i|+|j|+|k|))$ for **every** finite $\mu>0$. This counts full address changes, without assigning an angle or physical distance. Constants may grow arbitrarily with the tick and the weight. Ordinary exponential decay at one rate does not suffice.

**[P]** If even one real free response is nonzero and all its subsequent slices satisfy this condition for arbitrarily many ticks on the same history, then $\gamma=0$.

The spatial generating series now converges absolutely and uniformly on compact subsets of $(\mathbb C^\times)^3$. Each slice is holomorphic there. Repeat the real specialization from section 2. If the nonzero initial pair vanished for every real triple in the chosen open box, the one-variable identity theorem applied in turn to each coordinate would make both fields zero everywhere. Thus we can still choose a real pair $y,z$ with $Q_0$ not identically zero as a function of $X$. A nonzero root of $A$ exists and $C$ is nonzero there. The identity $A^n Q_n=C^n Q_0$ makes $Q_0$ vanish to order at least $n$ there for every $n$. A holomorphic function cannot have such a zero without vanishing identically. This contradiction proves the claim.

**One physical setting giving the tail condition.** Consider a bounded finite-range quantum spin dynamics on the registered web. Here are the exact extra premises. In finite volume write $H=\sum_Z H_Z$, with each term acting on a bounded number of sites and of uniformly bounded norm. At most a bounded number of terms touch a site. A single term spans at most a fixed number of address changes. Use a local unitary input and the difference of unconditional expectations of bounded observables near each site, at the same finite time, with uniform bounds on sizes of supports and operator norms. In an infinite system assume the finite-volume expectations converge. We use the path iteration of the [Lieb–Robinson estimate of Nachtergaele, Ogata and Sims, section 2.1](https://arxiv.org/pdf/math-ph/0603064#page=2). The following argument specifies why every exponential weight works here.

Write $\tau_s$ for Heisenberg evolution in units $\hbar=1$, $V$ for the local unitary and $C_V(X,s)$ for the supremum of $`\|[\tau_s(O),V]\|/\|O\|`$ on nonzero observables supported in $X$. Conjugating a state by $V$ changes a readout by at most this commutator norm. Differentiate the commutator and expand using the Jacobi identity. The term commuting the commutator itself with the time-evolved sum of terms touching $X$ generates a norm-preserving unitary conjugation. Bounding the remaining term and integrating gives

```math
 C_V(X,s)\le C_V(X,0)+2\sum_{Z\cap X\ne\varnothing}\|H_Z\|\int_0^{|s|}C_V(Z,u)\,du
```

for positive time, and the same argument with $-H$ for negative time. Iteration reaches the initial commutator only along chains of intersecting terms ending at the input. An $m$-term chain contributes at most a constant times $(2J|s|)^m/m!$ for a uniform norm bound $J$. The remainder tends to zero since the number of chains from any one support grows at most exponentially and commutators of normalized operators are bounded by two.

Count in reverse from the local input. The number of chains of length $m$ including possible terminal readout sites is bounded by $K L^m$ for constants $K,L$. The address weight adds at most $e^{\mu(c+Rm)}$ with fixed support offset $c$ and range $R$. The weighted absolute sum is bounded by a constant times $\sum_m (2JL|s|e^{\mu R})^m/m!$, finite for every fixed $\mu,s$. The estimate is uniform in volume. It passes to limits on finite sets of output sites and hence to the full sum. A finite linear combination of local readouts at fixed offsets has the same property.

The link to gravity still needs a nonzero free curvature difference among these readouts, or an exact closed equation for them. Unbounded local terms, long links of unbounded address span, global decoding and conditioning on a remote outcome are outside this particular argument. The result does not identify the actual microscopic universe with a spin system.

## 4. A separate test using only the first reading

Here assume a specific compact signed source can be prepared. The earlier vacuum proof does not need it. Put $E_{ij}=K_{0i,0j}$ and $F=K_{12,13}$. From the complementary signs and commuting differences,
$$
 W^{23}=-p_1 E_{23}-P_0 F,\qquad
 d_0^2F=d_1^2 E_{23}-d_1d_3E_{21}-d_2d_1E_{13}+d_2d_3E_{11}.
$$
[Plane.py](Plane.py) expands every term. Take zero curvature for negative ticks. The second identity at tick $-1$ gives $F_0=0$. If all electric entries at tick zero have finite support, that same identity gives finite $F_1$. Sum at native parities over the last two spatial coordinates. Writing a bar for these sums,
$$
 \alpha_0^2\bar F_1=\alpha_1^2(X+X^{-1}-2)\bar E_{23,0}.
$$

Drive $W^{ij}=J^{ij}=H_{i0,j0}(h^\star)$, with $h^\star_{23}=h^\star_{32}$ a single unit impulse at tick zero. This uses a dummy step to specify a **material** source. It is spatial, symmetric, compact and conserved. The calibrated instance has 15 nonzero symmetric entries. Its projected mixed entry is $\alpha_1^2(X+X^{-1}-2)$ acting on an axial point impulse. Let $e=\bar E_{23,0}$, $q=\gamma\alpha_1^2/(p_1\alpha_0^2)$ and $h=\alpha_1^2/p_1$. Represent the point by 1. Eliminating $\bar F_1$ gives
$$
 [1-q(X-1)^2] X e=-h(X-1)^2.
$$

For $q\ne0$ the bracket has a nonzero root distinct from 1. The two roots sum to 2, so one even has modulus greater than one. A finite Laurent response cannot solve this identity at that root. This argument uses only curvature. A global choice of gauge cannot remove the obstruction.

**Example.** At the [stable short shift](Shift.md) $\gamma=-1/24$, $p_i=1$ and $\alpha=(2,1,1,1)$, the absolutely summable solution for the plane sums is
$$
 e=-96X^{-1}(X-1)^2/(X^2-2X+97).
$$
It exists as the projection of a full retarded solution. Set the temporal step entries to zero. The spatial equation at the new time layer is a fixed map of $E$ plus $(\gamma/4)$ times a spatial translate of $H_{i0,j0}(E)$, with previous data on the right. At the given coefficients the fixed map is $`E\mapsto I\,\mathrm{tr}E-E`$, with inverse $`J\mapsto I\,\mathrm{tr}J/2-J`$. In the maximum of the component absolute sums its inverse norm is at most $3/2$. Four terms each with two spatial differences give norm at most 16 for the loop. After applying the inverse the remaining operator has norm at most $1/4$. The geometric inverse series converges at every finite update. The time equations follow by conservation and the zero past.

The first four plane sums at addresses $1,0,-1,-2$ are $-96/97,18432/9409,-857088/912673,-3502080/88529281$. To see the tail, rewrite $e=X^{-1}(-96+96^2/(X^2-2X+97))$. The inverse series coefficients are $c_j/97^{j+1}$ with $c_0=1,c_1=2,c_{j+2}=2c_{j+1}-97c_j$. Modulo 97 these numerators are $2^j$, never zero. The projected signal thus reaches every plane in one direction, however small it becomes.

For a trial response vanishing beyond axial address magnitude $R\ge1$, let $L=[1+(X-1)^2/96]e+X^{-1}(X-1)^2$ be its projected equation error. At $X=1+\mathrm i\sqrt{96}$ the first term vanishes. The absolute coefficient sum of $L$ must be at least $96/97^{(R+3)/2}$ since the highest exponent is at most $R+2$. An apparent zero below a detector threshold cannot establish exact compactness.

**Converse.** At $\gamma=0$, the spatial equation in the same temporal gauge solves at each site for the electric field. Its mixed coefficients are $-p_k$ on the complementary pairs. On the diagonal the map is $E_{ii}\mapsto p_j E_{kk}+p_k E_{jj}$ in row $i$ for distinct $i,j,k$. Its determinant is $2p_1p_2p_3$. All other spatial terms are known from the current layer. Use $h_{ij,n+1}=2h_{ij,n}-h_{ij,n-1}-E_{ij,n}/\alpha_0^2$. Conservation and the zero past propagate the time equations, first the mixed time entries and then the time diagonal. Every compact conserved drive gives finite support on each finite slice. For this pulse, $\bar F_1$ is a nonzero multiple of $(X+X^{-1}-2)^2$, and the projected spatial curvature obeys the homogeneous recurrence after the pulse. Thus the surviving law admits nonzero finite free signals. It still [fails the exact speed-one cone](Quanta.md).

**A false shortcut.** A compulsory filter can change the first reading. The [check](Plane.txt) replaces the bare $J$ by another compact conserved source selected to give a compact first electric field even at nonzero shift. Testing the pulse therefore requires the independently registered source. The [four-reading test](Meter.md) addresses a different problem, a finite filter at the output.

## 5. Finite webs and the price in output channels

A ring of $N\ge3$ axial cells avoids any appeal to an infinite observed volume. Take the same source on a spatial torus with transverse periods large enough for the intended preparation. The projected equation holds in the quotient $X^N=1$. Set $V=1-(q/h)Xe$, where 1 is the point impulse. Then
$$
 [1-q(X-1)^2]V=1 .
$$
The coefficients obey a second-order cyclic recurrence forced at just one site. If $q\ne0,1$, both extreme coefficients are nonzero. Two consecutive zeros propagate in both directions through unforced rows and imply that the entire ring vanishes, contradicting the forced row. In detail, label entries by powers of $X$ from 0 to $N-1$. Rows 2 through $N-1$ propagate any ordinary consecutive zero pair across this list. A pair across the seam also forces entry 1 to vanish by row 1. At $q=1$ remove the overall $X$ and the same conclusion follows from the first-order equation $2-X$.

Every adjacent pair therefore contains a nonzero $V$. Each nonzero entry covers two pairs, so $V$ has at least $\lceil N/2\rceil$ nonzero entries. Since $V$ is a shifted multiple of $e$ plus one impulse, the first electric reading must change on at least
$$
 \lceil N/2\rceil-1
$$
different axial planes. No spatial norm enters this count. At the calibrated negative shift the exact check finds every plane changed for each $N=3,\ldots,96$. The universal bound is weaker than this sample. [Pulse.lean](Pulse.lean) also checks the shift eliminations, propagation of a zero pair on an unforced interval and the final capacity inequality. The ring argument and endpoint case are written proofs.

Suppose a choice between the two inputs first affects at most $m$ records. Each layer spreads a change to at most $d$ outputs per affected input including any copies that persist. After $L$ layers at most $md^L$ spatially registered readings can differ. The induction is simple. Take the union of the successor sets of all changed records. For gates with shared randomness use the same initial randomness for both inputs. For local quantum gates compare **unconditional local expectations**. An observable outside the forward circuit cone has a backward support disjoint from the changed input. A trace-preserving local intervention has a unital adjoint and leaves that observable unchanged, even with initial entanglement. A spatially duplicated report must count every copy or identify the actual global readout as a different experiment.

When $N>2(md^L+1)$ the bare response cannot be implemented by this circuit at nonzero shift. The first observable curvature can require a fixed number of ticks of look-ahead. Include every preparatory, transmission and reporting step up to that deadline in $L$. Shared postselection, a clock that waits longer on larger rings, a global decoding step or a prearranged difference throughout the initial environment can evade the premise. A finite sensor alone supplies no bound on all of these operations.

## 6. Which clock does the circuit use?

A [separate algebraic proof](FreeCircuit.md) shows that an explicit finite linear wave circuit with finite state per cell cannot even reproduce a visible branch at infinitely many axial frequencies in the designated time if $\gamma\ne0$. The same note proves that a single nonzero localized response suffices along any one of the three remaining strict clocks. Advancing only their average can evade this obstruction. A circuit evaluated along one time direction need not be finite in layers of another.

The common conclusion is conditional. A nontrivial localized response, the clock used for its preparation and the map from local records to curvature all matter. The three orders alone allow the shift. The pulse tests and the finite-state circuit argument supply independent ways to remove it. The [meter calculation](Meter.md) explains what an experiment could estimate even before committing to one of those physical premises.

**Further test.** [The return route](Relay.md) constructs the driven tensor solution and compares closed paths with unknown station delays. [Finite filters](Ray.md) and [a moving array](Array.md) address two ways the signal could be misread.
