# The time needed to bring a distributed quantum record home

**R599 · Local control, a late-time estimate for six expanding spacetimes and a causal lower bound**

[Calculations](control.py) · [Transcript](control.txt) · [Supporting Lean](Control.lean) · [R598 construction](../Draft-R598/Many.md) · [Reference score](../Draft-R598/Rate.md)

A record may survive throughout a room without being available to anyone at one point. In this model there is a precise price for bringing it together. The R598 decoder can be implemented by visiting each block once with a moving register. The register must carry a large range of the conserved quantity. Even with ideal storage and gates, **a single local output preserving the Dicke record to order $1/N$ needs proper time of order $N^3$** on the six homogeneous expanding backgrounds. There is enough time if the memory can wait indefinitely. There is no such operation in the passive material law itself.

The lower bound concerns the specified encoding with no environmental access. The upper bound assumes a controlled relay and treats its stress as negligible. These are statements about recovery after the write. Preparing the code before launch is a separate physical requirement.

## 1. How much of the room must be available?

Consider the dense [four-slice blocks](../Draft-R598/Many.md), $M=N/4$, with logical integer $n$ and uniform superposition of all bit strings of weight $k=M/2+n$. Use the [31 nominal populations](../Draft-R595/spectrum.py) $p_n$ including both signs. The reference input is $\sum_n\sqrt{p_n}|n\rangle_R|n\rangle$ before encoding. The goal is to preserve coherence with this reference, including the ideal written phase. Let $L=1-F_e$ be the failure probability of that projection.

Assume only that the write preserves the probabilities of the individual bit strings, as in the register-diagonal interaction of R598. It can add phases or environment records. No controls redistribute the strings while the material writes. Give the receiver any $a$ entire blocks and arbitrary independent ancillas. Discard $b=M-a$ blocks and all other fields. An arbitrary joint operation on what remains is allowed. Predistributed independent entanglement cannot signal from outside the past light cone. We exclude additional registers preloaded with information about the encoded state.

If someone measured the discarded population $\ell$, its law for input $n$ would be
$$
 P_n(\ell)=\binom b\ell\binom a{k-\ell}\big/\binom Mk .
$$
This hypothetical measurement need never be made. In a purification project onto these orthogonal sectors of the discarded system. For each sector the norm after projection of the decoded output onto $|n\rangle$ cannot exceed $\sqrt{P_n(\ell)}$. The triangle inequality after projecting on the ideal reference state therefore gives

```math
 F_e\le\sum_{n,n'}p_np_{n'}\,\mathcal A(n,n'),\qquad
 \mathcal A(n,n')=\sum_\ell\sqrt{P_n(\ell)P_{n'}(\ell)} .
```

This argument allows any local decoder, even one told which gas was used.

Two consequences matter.

* If $|n-n'|>a$ the supports are disjoint. For $a\le28$, even replacing every other affinity by one gives $F_e<0.074$. At one block the ceiling is below $0.04859$.
* Losing even a small fraction of a large register has a calculable cost. Write $\Delta=n-n'$. The means of the two distributions differ by $d=b\Delta/M$ and each variance is at most $ab/[4(M-1)]$. Indeed sampling a fixed binary population without replacement gives covariance $-p(1-p)/(M-1)$ between distinct draws, where $p=k/M$. Center $\ell$ at the midpoint of the two means. Factor the difference of probabilities into the sum and difference of square roots. Cauchy–Schwarz gives

```math
 d^2\le4(1-\mathcal A)\left[\mathrm{Var}_n\ell+
 \mathrm{Var}_{n'}\ell+d^2/2\right].
```

The finite inequality is [checked in Lean](Control.lean). Thus for $b>0$ and $\Delta\ne0$,
$$
 1-\mathcal A\ge
 \frac{b(M-1)\Delta^2}{2M^2 a+2b(M-1)\Delta^2}.
$$
Use $\Delta^2\le400000000$ only in the denominator and average. Since $`\nu=\mathrm{Var}_p n>20000000`$,

```math
 \boxed{L\ge\frac{\nu\, b(M-1)}{M^2 a+400000000\, b(M-1)}.}
```

The same inequality holds for $b=0$ with zero right side. Consequently $L=O(1/N)$ requires a positive fraction of all blocks. For the R598 eventual guarantee $L\le5500000/N$, the limiting inferior of $a/M$ is above **0.9356**. This follows by solving the displayed inequality for $a$ with $N=4M$. The constant is conservative. These are necessary conditions even in the complete absence of spatial noise. They do not bound the easier task of guessing a classical label.

## 2. Turn coverage into a time

Use the [homogeneous background](../Draft-R595/Material.md) and the axial distances of [R597](../Draft-R597/Band.md). One grid step is $\delta=2\pi/1000$, independent of $N$. Let $t$ be comoving proper time from launch. The maximum axial coordinate distance of any causal signal between launch and $t$ is
$$
 \chi(t)=\int_0^t \frac{ds}{a_3(s)} .
$$
This follows from the positive transverse terms in the spatial metric. It holds also for signals taking indirect routes. A single event's past cone on the write-completion slice intersects at most $2+2\chi(t)/(4\delta)$ blocks, capped at $M$. The additive two allows both partially covered end blocks. Using the full launch-to-output distance gives the receiver extra time.

Let $B_i=\dot a_i/a_i$, $C=B_3$, $A=(B_1+B_2)/2$, $d=(B_1-B_2)/2$, $V=a_1a_2a_3$, $s=\sqrt{a_1a_2}$ and $\theta=2A+C$. With $k=2$ the twist, write $u=\frac12\log(a_1/a_2)$ so $\dot u=d$, and set
$$
 U=k^2\sinh^2(2u)/a_3^2,\quad J=d^2+U .
$$
Here $U=(n_1-n_2)^2/4$ in the structure variables of [R594](../Draft-R594/Signal.md). The constraint and the sum of the two transverse equations give
$$
 2AC+A^2=\kappa\rho+J,\qquad
 \dot A=-\tfrac32 A^2-\tfrac12(J+\kappa P_3).
$$
The latter follows by substituting the constraint into $\dot A=-\theta A+\kappa(\rho-P_3)/2$. Thus $A$ stays positive by the constraint and $s\le(1+ht)^{2/3}$ with $h=27/16$. The massive gas and the reader contribute at least $(4+m)/V$ to $\rho$, $m=999/1024$. The expanding constraint gives $\theta^2\ge3\kappa\rho=\rho$ and $\sqrt V\ge1+ct$, $c=\sqrt{4+m}/2$. Consequently
$$
 a_3=V/s^2\ge (1+ct)^2/(1+ht)^{4/3},
 \qquad
 \chi(t)\le\frac{3h}{c^2}\left[(1+ht)^{1/3}-1\right].
$$
For the last step use $1+ct\ge(c/h)(1+ht)$. This already proves the cubic lower bound. It uses the expansion equations without extrapolating a finite-time simulation.

| Slices $N$ | Target reference failure | At least this many accessible blocks | Earliest possible time exceeds |
|---:|---:|---:|---:|
| 1,000,000 | 1% | 249,961 of 250,000 | $2.73\cdot10^8$ |
| 1,000,000 | 25 per million | 250,000 of 250,000 | $2.73\cdot10^8$ |
| 224,000,000,000 | 25 per million | 52,334,735,858 of 56,000,000,000 | $2.50\cdot10^{24}$ |
| $10^{13}$ | 0.544 per million | 2,340,822,348,453 of 2,500,000,000,000 | $2.23\cdot10^{29}$ |

These targets are tests, without a promise of attainability at each finite size. Times are dimensionless model times. The [R595 write](../Draft-R595/fluid.txt) ends before $t=0.404$, with $\chi<0.33754$ for every launch, so even a full write interval reaches at most 28 blocks in the two-sided count. A decoder starting at the end of the write has no such head start.

## 3. There is no future axial horizon on these backgrounds

A lower bound on waiting would be of limited help if one could never finish. We prove for these six backgrounds that

```math
 a_3(t)\sim c_\beta\,t^{2/3},\quad 0<c_\beta<\infty,
 \qquad
 \chi(t)\sim (3/c_\beta)t^{1/3}.
```

We also give a finite upper bound on $a_3$ below. For earlier Bianchi VII$`_0`$ work see the [perfect-fluid analysis](https://arxiv.org/abs/gr-qc/9812010) and [collisionless analysis](https://arxiv.org/abs/1701.07900). We use the following direct estimate for the particular massive quartets, axial beams and post-cutoff dust. Nothing here asserts decay of Hubble-normalized Weyl curvature.

### Entry into a controlled regime

On the regular homogeneous solution of [R595](../Draft-R595/Material.md), $V$ increases and the pressure cutoff is irreversible. The equation for $C$ has nonnegative forcing in $\dot C+\theta C$ since $-r_3=2U$ and the pressure-plus-trace term is positive. Hence $C>0$. The expansion and principal rates are bounded on finite intervals by Raychaudhuri and the constraint. The scale factors remain positive and finite and the stream equations continue. After cutoff the reader contributes rest energy $m/V$ and zero pressure.

Write
$$
 r=C/A,\quad Y=VA^2,\quad F=(1+2r)Y=V(J+\kappa\rho),\quad
 E=F-F_0,\quad F_0=\kappa(4+m),\quad K=V(J+\kappa P_3).
$$
The excess $E$ is nonnegative. For a unit-mass stream with energy $e\ge1$, summed pressure per particle is $e-1/e$ between $e-1$ and $2(e-1)$. The axial radiation has pressure sum equal to its energy. Therefore $K\le2E$ and $V[J+\kappa\sum_i P_i]\ge E$ after cutoff.

At $`t_*=t_f+15`$, the [enclosures](control.txt) for every preparation give

```math
 .53<Y<.55,\quad E<.14,\quad A a_3<.36,\quad
 .20<z=a_3/s^2<.24,\quad 1/a_3>.10.
```

The [check](control.py) uses the R595 polynomial equations through the first density crossing. The order-17 Taylor method encloses coefficients through degree 16 at the initial box and degree 17 on a box containing the trajectory over the whole step. First-exit containment is tested at every step with outward integer arithmetic at scale $10^{32}$. The active side is extended just to bracket the cutoff, which is located by two directed bisections. From the threshold substitute fixed rest mass $999/1024$, freeze the recorded action and continue with 64 steps at each of $1/64,1/32,1/16,1/8$. This adds 15 proper-time units. The constraints are checked at each endpoint.

### A decaying corrected energy

Take $`\eta=\log(s/s_*)`$, with prime denoting $d/d\eta$. Direct substitution yields
$$
 Y'=(F-3Y)/2-K,\qquad (\log z)'=r-2,\qquad
 E'=(2-r)VJ-4Vd^2-\kappa V(P_1+P_2+rP_3).
$$
For the last identity use matter conservation $\dot{(\rho V)}=-V\sum B_iP_i$, $\dot u=d$ and
$$
 \dot d=-\theta d-k^2\sinh(4u)/a_3^2+\kappa(P_1-P_2)/2 .
$$
The pressure difference cancels when differentiating $F$. Spatial curvature energy alone can grow. Use instead
$$
 W=E+2AVdu,\qquad p=Aa_3/(2k).
$$
The inequalities $|u|\le a_3\sqrt U/(2k)$ and $2|d|\sqrt U\le J$ give $|W-E|\le pVJ$. Differentiating the added term gives
$$
 2V[d^2-uk^2\sinh(4u)/a_3^2+\kappa u(P_1-P_2)/2+(\dot A/A)du].
$$
Since $u\sinh(4u)\ge\sinh^2(2u)$, the first two terms combine with $E'$ to give at most $-rVJ$ before pressures and the last term. Also $K\le F$ since $P_3\le\rho$. Thus $-\dot A/A^2=3/2+K/(2Y)\le2+r$, giving
$$
 W'\le -[r-p(2+r)]VJ-\kappa V[(1-|u|)(P_1+P_2)+rP_3].
$$

Consider the open bounds $`.37<Y<.62`$, $E<.18$, $A a_3<.45$. Inside, $`.83<r<2`$, $p<.1125$, $|u|\le p\sqrt{E/Y}<.1125$, and $r-p(2+r)>1/2$. Hence $W'\le-E/2\le-.44 W$. The bounds cannot fail at a first contact.

1. The $Y'$ formula points strictly inward at both ends, using $K\le2E$ at the lower end.
2. Since $z$ decreases, $(A a_3)^2=Yz<.62\cdot.24<.45^2$.
3. $E\le W/(1-.1125)\le1.09\cdot.14/(1-.1125)<.18$.

These inequalities continue for all later times. As $(1/A)^\cdot=3/2+K/(2Y)$ is bounded, $\eta\to\infty$. Exponential decay of $E$ in $\eta$ gives $K\to0$, $Y\to F_0/3$, $A\sim2/(3t)$ and $V/t^2\to3F_0/4$.

For $Z=a_3/s$ use the exact identity
$$
 (\log(Z/Y))'=K/Y .
$$
Its integral is finite. Thus $Z$ tends to a finite positive limit, and $a_3^3=V Z^2$ gives the claim. This also shows why treating the axial ruler as fixed during a very long recovery would give the wrong exponent.

For an explicit bound, the integral of $K/Y$ is below $2(1.09)(.14)/[(1-.1125)(.44)(.37)]<2.12$. At entry, $`Z_*^2=z_* a_{3,*}<2.4`$ and $`V_* = a_{3,*}^2/z_*<500`$. Hence $Z<1.55(.62/.53)\exp(2.12)<16$. Also $(\sqrt V)^\cdot=(2+r)\sqrt Y/2<1.6$, so $\sqrt V<1.6t$ after entry. Therefore $a_3(t)<9t^{2/3}$ for all $t\ge16$.

## 4. A decoder with one visit per block

The [Schur transform](https://arxiv.org/abs/quant-ph/0407082) and [Dicke-state preparation](https://arxiv.org/abs/1904.07358) are established tools. We need the action of the R598 polar decoder even on states that have left the symmetric subspace. Here is a way to obtain that exact channel with no dependence on the gas, the phase or the spatial covariance.

### A charge-preserving recursion

Use zero-based indexing and measure the conserved level in units $`h_*=17.56406/3200000`$. In block $i$ let the blank bit be $s_i^0=i\bmod 2$. By [the four-slice words](../Draft-R598/Many.md), the blanks alternate between $A$ and $-A$ and the excess over blank is $s_i-s_i^0$. After visiting $i$ blocks with $k_i$ ones, the moving register has doubled total spin $j$, doubled magnetic number $w=2k_i-i$ and excess charge
$$
 q=k_i-\lfloor i/2\rfloor=(w+(i\bmod2))/2.
$$
Only $j,q$ need storage in this register. Both start at zero. Spin is a representation label for the two words in each block.

For bit $s$ in the next block put $v=w+2s-1$ and $q'=q+s-s_i^0$. At fixed old $j$ and new $v$, order the input columns by $s=1,0$ with $w=v-2s+1$. Order the output rows by $j'=j+1,j-1$. Write a neutral flag $+,-$ at the site for the increment. Leave the block blank. The amplitudes are

```math
 C(j,v)=\begin{pmatrix} a&b\\-b&a\end{pmatrix},\qquad
 a=\sqrt{\frac{j+1+v}{2(j+1)}},\quad b=\sqrt{\frac{j+1-v}{2(j+1)}} .
```

At $|v|=j+1$ only the admissible column and first row remain, with coefficient one. This is an isometry on the allowed input with the flag initialized. Different $j$ are still distinguished by $j'$ and the flag. Different $v$ give distinct $q'$. Both inputs to each rotation carry equal total charge. An orthonormal completion in each charge sector extends it to a unitary. No intermediate sector is measured.

### Equality with the polar decoder

Let $T(j,w)=\sqrt{(j-w)(j+w+2)}/2$ be zero at the top weight. In the new basis the sum of bit-raising operators has coefficient $T(j,w)$ from $w$ to $w+2$, preserving every path of increments. This follows by induction starting from the empty path. With $c_{\lambda,s}(j,v)$ the matrix entry for increment $\lambda=\pm1$, the induction identity is
$$
 T(j,w)c_{\lambda,s}(j,v+2)
 +(1-s)c_{\lambda,1}(j,v+2)
 =c_{\lambda,s}(j,v)T(j+\lambda,v).
$$
The two terms raise the old spins and the new bit respectively. Invalid entries are zero. For a direct check put $x=j+1+v$, $y=j+1-v$. Multiply both sides by $2\sqrt{2(j+1)}$. For the admissible columns $1,0$, the first row gives $\sqrt{x y(x+2)}$ and $y\sqrt{x+2}$. The second gives $-\sqrt{x y(y-2)}$ and $x\sqrt{y-2}$ when $y\ge2$. At the top $y=0$ the incoming bit is one and both sides vanish.

Moving a negative magnetic number upward toward zero has strictly positive coefficient on every allowed path. So does lowering a positive number toward zero. The positive factor $2/M$ in R598 changes no polar map. Thus each required polar step simply keeps the path and changes the weight. Extensions on padded dimensions never enter. For even $M$ every final path exists at the central weight and determines its own $j$. Discarding the path flags and $j$, retaining the coherent charge $q=n$, gives exactly the same channel as first moving every residual to the center and then discarding it. The assertion includes coherences between different weights and arbitrary references.

Reversing the sweep with every path increment positive, $j=M$ and $q=n$ prepares the required code from any logical superposition. Indeed the top state on this path is the all-one string, and repeated collective lowering gives the uniform Dicke rows. All input blanks and path choices are independent of the logical amplitudes. The [small-array replay](control.txt) checks the uniform rows, the charge shifts and all 35 sectors at even sizes through ten against polar products from direct singular-value decompositions, with tolerance $10^{-12}$.

## 5. Why the number of memory bits understates the physical cost

The register needs at most $2\lceil\log_2(M+1)\rceil$ qubits in dimension, plus one stationary neutral path flag per block. Its **charge spectrum** is a different resource. Here we require conservation of the summed centered level, a stronger constraint than energy conservation after the material freezes. We count charged register cells separately from neutral labels and the constant number of cells used to pick up a block.

Consider a one-way readout that resets each visited block to its specified blank, leaves only neutral flags behind and has no other charge reservoir. The moving register starts at known charge zero. At the cut after $i$ blocks its charge is forced to be $q_i=k_i-\lfloor i/2\rfloor$, independently of how it computes. This follows by conserving charge separately on each input prefix sector.

**Exact reset.** At $i=M/2$ even the $n=0$ state has nonzero weight on every prefix count between $0$ and $M/2$. The carrier must span at least $M/2$ units. An R595 charged cell spans 20000 units. Hence at least $\lceil M/40000\rceil$ such cells are necessary. This concerns the specified reset discipline. A circuit retaining charge along its path has a different budget.

The cost is sharp to an additive constant. For any allowed input, the first $i$ bits and remaining $M-i$ bits give
$$
 |q_i|\le\min(i/2+1/2,(M-i)/2+10000+1/2)\le M/4+5001.
$$
For any integer charge with $|q|\le R$ use $\lfloor R/10000\rfloor$ cells for its signed quotient in units of 10000, filling unused positions with zero. **Six more cells suffice for every remainder.** Starting from $`\{0\}`$, form all sums by adding one of the 31 allowed integers at each step. The [finite check](control.py) covers $[-9999,9999]$ at step six, with a gap still present at step five. Fix one representation per charge. They are automatically orthogonal. With arbitrary charge-preserving local rotations on the resulting register this is a valid basis for section 4.

**Allow rare overflow.** For the same reset architecture the minimum required charge span falls to
$$
 \boxed{\Theta(\sqrt{M\log M})}
$$
if reset failure probability $O(1/M)$ is allowed. This also suffices to keep total reference infidelity of order $1/M$ under the R598 hypotheses.

For the upper bound, at every visit check coherently whether $|q'|\le R$. On overflow leave the charge in place, signal failure with a neutral flag and stop. A failure branch can be discarded. The test comes before the two-column rotation and has the same result on both columns. On all strings staying inside the cap the unitary agrees with the ideal one. The squared norm of the discarded input component is the classical probability $P$ that some prefix exceeds the cap, since prefix counts commute and the write preserves their law.

At fixed $n$, $k_i$ is a sample sum without replacement with mean $i(1/2+n/M)$. Its centered moment generating function is at most $\exp(i\lambda^2/8)$, where $i$ denotes the number of draws. Indeed the mean product of $i$ distinct factors $e^{\lambda s}$ is bounded by the $`i`$th power of their mean. Pairwise averaging at fixed sum increases the elementary symmetric polynomial, and repeated averaging of extremes converges to equality of the factors. For a single draw the log moment generating function has second derivative at most $1/4$, its tilted Bernoulli variance. Applying the exponential bound to both tails and summing over prefixes gives
$$
 P\le 2M\exp[-2(R-10001)^2/M],\quad R>10001 .
$$
Take $R\ge10001+\sqrt{M\log M}$. Then $P\le2/M$. After embedding both operations into isometries with common flags, the output vector differs from the unlimited one by at most $2\sqrt P$. Thus the new reference failure is at most $(\sqrt{L_{\rm ideal}}+2\sqrt P)^2$, uniformly in gas label. The bound allows interference between strings.

For necessity put $D=M/2$ even. Conditional on $n=0$, at this cut the probability at charge $q$ is
$$
 p(q)=\binom{D}{D/2+q}^2/\binom{2D}D .
$$
The central mode is at least $1/(D+1)$. For $0\le q\le D/8$,
$$
 \frac{p(q)}{p(0)}=\prod_{r=1}^q
 \left(\frac{1-2(r-1)/D}{1+2r/D}\right)^2
 \ge \exp[-6q(q+1)/D]
$$
by the elementary logarithm bounds on $[0,1/4]$. A register with span $W$ omits at least one of $q,-q$ for every $q>W/2$. If $W\le\sqrt{D\log D}/4$, the first $\lfloor\sqrt D\rfloor$ integers above $W/2$ all satisfy $6q(q+1)/D\le(\log D)/4$ for sufficiently large $D$. Their omitted probability is at least $\lfloor\sqrt D\rfloor D^{-1/4}/(D+1)$, too large for $O(1/M)$. The fixed positive nominal weight of $n=0$ preserves this obstruction. On an omitted prefix sector no successful reset is possible by charge conservation.

| Slices | Moving register dimension in qubits | Exact charged cells, lower to upper | Charged cells sufficient with rare overflow |
|---:|---:|---:|---:|
| $10^6$ | 36 | 7 to 12 | 7 |
| $2.24\cdot10^{11}$ | 72 | 1,400,000 to 1,400,006 | 125 |
| $10^{13}$ | 84 | 62,500,000 to 62,500,006 | 858 |

The [table](control.txt) uses an integer upper bound for the logarithm from $e>2.71$. These are counts of levels and cells, with no allowance for their mass or the cost of controlling them. The capped construction is a decoder guarantee. Inverting a branch that can abort does not by itself give deterministic preparation.

## 6. Matching time, with an explicit control assumption

The [R595 Hamiltonian](../Draft-R595/Material.md) is diagonal in the internal level and scalar after cutoff. It commutes with every local level projector. It cannot change a blank into the required distribution, move charge between cells or mix two input columns. The spatial interaction used here is also diagonal. Thus a preparation and a decoder require extra dynamics. This is an exact obstruction for the specified passive law.

For an upper bound grant a localized mobile register with the charge and neutral storage above, controllable co-located charge-preserving unitaries, negligible added stress and fixed travel speed $`0<v_0<1`$ relative to the local comoving frame. Assume the record freezes ideally at completion and all storage and transport retain coherence. Treat each effective slice register as accessible at a port at its center. The transverse uniformity of the source in R597 does not itself supply such a port. We also grant local scheduling, including a start signal at the first station. An observer can wait until $t=16$ and proceed as follows.

1. Carry two trays of four cells, one initialized to $A$ and one to $-A$. At each slice swap the record cell into the matching tray, leaving the correct blank. The other tray stays idle. Each swap is local and charge preserving.
2. At the last slice of a block the tray contains the entire word. Apply the section 4 unitary there, return the tray to its initial state and leave the neutral flag at the station. Both trays are then ready for reuse. The whole trip fits within coordinate length $N\delta$, ending at the receiver.
3. A single charge-sector unitary can be generated over duration $\tau$ by a Hermitian logarithm of norm at most $\pi\hbar/\tau$. This bounds the strength of the *extra interaction* under arbitrary local control. It gives no estimate of the base energy, addressability or mass of the apparatus. Alternatively, the action on the relevant rows can be synthesized with $O(M^2)$ addressable two-state operations per block. There are at most $(M+1)^2$ input register labels, two input words each and disjoint output pairs distinguished by the new charge, spin and flag. First permute the input basis into the output positions within each charge, then rotate each pair. The partial basis assignment extends to a permutation on the union of the input and output sets by closing paths. Overflow can terminate the run. This operation count assumes direct addressability of pairs of **register states**. It is no bound on gates involving only two elementary cells.

Let $G$ be the total comoving time spent stationary for the gates. With fixed durations it is $O(N)$ for direct block unitaries and at most $O(N^3)$ even for the latter synthesis. Since $a_3$ increases, placing all stops before travel removes the most available coordinate distance. For $T\ge16+G$ the distance available by $T$ is at least
$$
 v_0\int_{16+G}^T\frac{dt}{a_3(t)}
 \ge\frac{v_0}{3}\big[T^{1/3}-(16+G)^{1/3}\big].
$$
Thus one may finish by
$$
 T=\big[(16+G)^{1/3}+3N\delta/v_0\big]^3 .
$$
Together with sections 1–2 this gives **$\Theta(N^3)$ comoving proper time** for this task under these assumptions. The lower bound allows parallel operations and arbitrary local controls. The upper bound uses a single sweep. The geometry throughout is the prescribed homogeneous background, including in the causal estimate. Allowing the relay or fluctuations to gravitate would require a new calculation.

Exact decoding achieves the [R598 rate](../Draft-R598/Rate.md) under the same projected model and homogeneous estimates. Rare overflow enlarges the constant while retaining the exponent. If there are $B$ gates with coherent operator-norm error at most $\epsilon$ each, telescoping adds at most $B\epsilon$ to the square root of failure. Thus $B\epsilon=O(N^{-1/2})$ suffices to retain the exponent. The same norm budget would have to include unintended storage and transport errors. No mechanism here achieves this precision or lifetime.

**Preparation.** Reversing the exact circuit, including the swaps, requires a suitable history before the write. For a localized unknown logical input even the marginal probability $1/2+n/M$ of a bit of the ideal encoding depends on that input. Hence every block must lie in the causal future of the input event. Initially independent entanglement does not change this condition. A circle of circumference $N\delta$ requires at least $N\delta/2-O(\delta)$ of axial conformal travel to reach all the blocks. The short write interval cannot supply it. Using a prearranged Dicke state as initial data leaves its origin as an input.

## 7. Replay and scope

Run the following beside this file with Python, NumPy and a sibling R595 folder containing the original [fluid solver](../Draft-R595/fluid.py), [fluid output](../Draft-R595/fluid.txt) and [spectrum](../Draft-R595/spectrum.py).

~~~text
python -B control.py
~~~

The [transcript](control.txt) separates outward interval and rational checks from the small floating-point polar comparisons. [Nine Lean results](Control.lean) check the finite affinity inequality, coverage rearrangement, a charge identity, norm preservation and selected dynamical identities and inequalities. Their [axiom trace](Control-log.txt) is included. The full spacetime estimate, quantum channel argument, timing and charge-width theorems are mathematical arguments here on paper.

The takeaway is that increasing the size of a record can improve its fidelity and still delay access to it dramatically. The example specifies how much of the array is needed, how fast signals can cross it and what extra operations could suffice. A self-contained material observer able to implement, power and preserve those operations remains open.
