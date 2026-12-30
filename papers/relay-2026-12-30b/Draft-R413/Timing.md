# How far can one short phase test predict?

**Daniel John Murray · Bounded Observer R413 · 30 December 2026 · Mathematical draft for review**

[Earlier depth theorem](../Draft-R412/Depth.md) · [Checks](timing.py) · [Output](timing.txt)

Suppose each experiment can run for at most eight ticks. Can observations at those ages say anything reliable about tick 256? For a repeated unitary and a specified phase prediction, the answer is yes. There is an exact worst case for a binary test at eight ticks. A small change to the sampling rule covers **every integer tick** through 256. The result changes sharply depending on whether a phase bias can hide in the observations.

The physical assumptions about repetition and phase control are essential. This note also computes the minimum dimension of a reversible controller that announces the answer to a scalar phase experiment on time and holds it for a prescribed number of ticks.

## 1. The experiment

A single letter applies the same unitary $U$ at every use. Its reversal is $U^\dagger$. The target return is a known phase $e^{ij\theta}$ at tick $j$. Remove it by a reference phase, writing
$$
 V=e^{-i\theta}U,\qquad m_j=\mathrm{Tr}(\rho V^j),\qquad m_0=1 .
$$
The fixed launch $\rho$ need have no rank bound. Purifying the launch gives $m_j=\langle x,V^j x\rangle$ with $x$ a unit vector and the reference untouched. The normalized trace account uses $\rho=I/N$ and $m_j=e^{-ij\theta}W(U^j)/N$. The error considered below is the **complex** number's distance $|1-m_j|$. Multiple eigenphases in the target would require a different comparison.

Prepare an equal superposition of two paths. Apply the identity on one arm and $V^j$ on the other. The path qubit alone has state

```math
 \frac12\begin{pmatrix}1&\overline{m_j}\\m_j&1\end{pmatrix}.
```

Measuring $X$ gives a minus click with probability $`p_j=(1-\mathrm{Re}\,m_j)/2`$. A separate $Y$ reading has mean $`\mathrm{Im}\,m_j`$. Each shot uses a fresh launch with no transfer of quantum information between trials. For a related controlled trace experiment see [Lanyon et al.](https://arxiv.org/abs/0807.0668).

We assume a protected bypass and a known relative phase. The channels of $U$ and $e^{i\delta}U$ with just one path are identical. Probabilities of returning to the launch state also coincide. No number of such data can identify this phase. [Araújo et al.](https://arxiv.org/abs/1309.7976) explain the obstruction to constructing coherent control of a completely unknown black box.

## 2. Sharp propagation of a complex return

For unit vectors define
$$
 D(x,y)=\arccos\big(1-|1-\langle x,y\rangle|\big).
$$
This is a metric on the unit sphere **with the phase retained**. It equals the usual angle of the underlying real inner product exactly when the overlap is real. A proof appears in Section 5.

**Product bound.** Let $T_1,\ldots,T_n$ be any contractions on the same Hilbert space, and assume $|1-\langle x,T_i x\rangle|\le\delta_i\le2$ on one common unit launch. Then

```math
 \boxed{\left|1-\left\langle x,T_1\cdots T_n x\right\rangle\right|
 \le 1-\cos\left(\min\left\{\pi,\sum_i\arccos(1-\delta_i)\right\}\right).} \tag{1}
```

Indeed simultaneous isometric lifts on the direct sum of countably many copies are
$$
 A_i(y_0,y_1,\ldots)=
 \big(T_i y_0,(I-T_i^\dagger T_i)^{1/2}y_0,y_1,\ldots\big).
$$
Starting at $\tilde x=(x,0,\ldots)$ take successive points $A_1\cdots A_j\tilde x$. Their adjacent overlaps are the given single-step returns after canceling a common isometry. Their endpoint overlap with $\tilde x$ is the desired product return. Apply the triangle inequality. The bound is attained by real plane rotations through the allowed angles in the same direction, shortening them to total $\pi$ if necessary. This argument uses the common launch and a reference action of identity after phase correction.

For $q$ identical blocks of $h$ ticks, (1) gives the exact worst case

```math
 \sup_{|1-m_h|\le\delta}|1-m_{qh}|
 =1-\cos\big(\min\{\pi,q\arccos(1-\delta)\}\big)
 \le q^2\delta . \tag{2}
```

Take a per-tick rotation through $\min(\pi/q,\arccos(1-\delta))/h$. The last inequality follows from $|\sin(qw)|\le q|\sin w|$ until saturation and monotonicity thereafter. Equal weights on two opposite eigenphases give the same real moments, even for a normalized trace.

**Why bias matters.** Knowing only $p_h$ gives a different bound. In the underlying real Hilbert space the angle between $x$ and $V^h x$ is $2\arcsin\sqrt{p_h}$. Add the angles of $q$ equal steps and use $`|1-m_{qh}|\le\|x-V^{qh}x\|`$. For an upper limit $p_h\le p$ the sharp result is

```math
 \sup |1-m_{qh}|=2\sin\big(\min\{\pi/2,q\arcsin\sqrt p\}\big).
 \tag{3}
```

A single eigenphase attains it. When $`\mathrm{Im}\,m_h=0`$ is actually known, (2) with $\delta=2p$ gives the sharper $`2\sin^2(\min\{\pi/2,q\arcsin\sqrt p\})`$. One detuned phase and an equal mixture of both detunings give **the same $X$ probabilities at every age**. Their complex returns can differ already at the first tick. Centering is an additional premise.

One can also use a measured phase. If $m_h=r e^{i\phi}$, then $|m_{qh}-e^{iq\phi}|$ is bounded by (2) with $\delta=1-r$, by rotating the block. A certified phase offset at most $\eta$ from the chosen prediction adds at most $\min(2,q\eta)$ by the triangle inequality. These two contributions separate dispersion from a common phase error. A statistical interval for $\phi$ must be paid for if it was inferred.

## 3. Exact binary decision at a remote tick

Fix integers $h,q\ge1$ and $0<\epsilon<2$. The perfect reference has $m_j=1$ for all $j$. A bad alternative means $|1-m_{qh}|\ge\epsilon$. Let

```math
 \beta=
 \begin{cases}
 \arcsin(\epsilon/2) & \text{unrestricted phase},\\
 \arcsin\sqrt{\epsilon/2} & \text{known }\mathrm{Im}\,m_h=0,
 \end{cases}
 \qquad p_*=\sin^2(\beta/q).
```

For $n$ fresh launches of maximum depth $h$, the minimum worst-case miss probability among tests **never rejecting the perfect reference** is

```math
 \boxed{(1-p_*)^n .} \tag{4}
```

The interface supplies one path qubit as in Section 1 per launch. Its age may be chosen using earlier classical answers. Any binary measurement of that qubit is allowed, with no quantum carry between launches. Coherent accumulation across launches or access to the hidden state would be different resources.

**Upper bound.** Always choose age $h$. Reject if any minus click occurs. Equations (2) and (3) imply $`p_h\ge p_*`$ on the respective alternatives. Equality is attained.

**Lower bound.** Use the phase $2\beta/(qh)$ per tick for the unrestricted case and a balanced pair of opposite such phases for the centered case. Both hit the required endpoint error exactly. At every allowed age $j$ the path qubit's overlap probability with the perfect plus state is $`\cos^2(j\beta/(qh))\ge1-p_*`$. At a record still possible under the reference, the sum of the measurement effects for outcomes impossible under the reference annihilates the plus state. It is thus at most the minus projection. The probability of staying on reference-possible records for another step is at least $`1-p_*`$. Iteration proves (4) because rejection on any such record would violate zero false rejection. Randomized protocols obey the same argument conditional on their seed, outside a set of seeds of probability zero. Early stopping can be padded with ignored observations.

A miss budget $\alpha$ therefore takes exactly $`\lceil\log\alpha/\log(1-p_*)\rceil`$ launches. At small $\epsilon$ the leading costs are $4q^2\log(1/\alpha)/\epsilon^2$ and $2q^2\log(1/\alpha)/\epsilon$, respectively. The guarantee controls falsely certifying a bad device. A device close to the target can still produce clicks. Rejection of the perfect reference alone does not prove that the later error exceeds the threshold.

## 4. Predicting all the ticks with almost the same test

Checking just $h$ can lose every intervening phase. For even $h$, an eigenphase $2\pi/h$ has $m_h=1$ and $m_{h/2}=-1$. Instead, on each fresh launch choose age $h$ with probability $(q-1)/(q+2)$ and otherwise a uniformly random integer from $1$ through $h$. If **any** integer tick through $qh$ has complex error at least $\epsilon$, the minus-click probability satisfies

```math
 \boxed{p_{\rm mix}\ge \frac{q}{q+2}\,p_* .} \tag{5}
```

For the centered version require real $m_j$ for every $1\le j\le h$. The cost in inverse click probability is at most $1+2/q$ times that of the optimal endpoint test. This argument does not use a union bound over the horizon.

**A discrete short-delay lemma.** Write $\bar p=h^{-1}\sum_{j=1}^h p_j$. Then $\max_{1\le j\le h}p_j\le3\bar p$. By spectral averaging it suffices to check a single eigenangle $0\le u\le\pi$ with $p_j=\sin^2(ju/2)$. If $hu\le\pi$, concavity of sine gives $p_j\ge(j/h)^2 p_h$ and $p_h$ is maximal. The mean of $(j/h)^2$ exceeds $1/3$. If $hu>\pi$, summing the cosines gives
$$
 \bar p=\frac{2h+1-\sin((h+1/2)u)/\sin(u/2)}{4h}.
$$
Through $(h+1/2)u=2\pi$ the numerator sine is nonpositive. Above that point the quotient is at most $\pi/u<(h+1/2)/2$ since $\sin(u/2)\ge u/\pi$. In either case $\bar p>1/3$. The factor three is approached for $h\to\infty$ and $hu\to0$ through positive angles. Compare the [continuous-delay bound in R409](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R409/Random.md).

**Combining the tests.** Put $a=\arcsin\sqrt{p_h}$ and $b=\max_{j\le h}\arcsin\sqrt{p_j}$ for positive $j$. Every tick of interest is the sum of at most $q-1$ full blocks and one block of length at most $h$. For a bad tick, the real-angle argument in (3), or (1) under centering, forces $(q-1)a+b\ge\beta$. Any $q$ nonnegative angles with total at least $\beta$ have sum of squared sines at least $q\sin^2(\beta/q)$ when each lies in $[0,\pi/2]$. First decrease to total $\beta\le\pi/2$. Equalizing any pair cannot increase the sum since
$$
 \sin^2 u+\sin^2 v-2\sin^2((u+v)/2)=\cos(u+v)(1-\cos(u-v))\ge0 .
$$
Iteratively equalizing the extremes converges to the mean by decreasing the variance. Thus $`(q-1)p_h+3\bar p\ge q p_*`$. This is (5).

### A numerical design and a calibration limit

For $h=8$, $q=32$, $\epsilon=0.1$, $\alpha=0.01$, the endpoint is tick 256. The [calculation](timing.py) gives the following numbers of **independent launches**.

| Phase premise | Endpoint, exact optimum (4) | Entire integer prefix, sufficient (5) | Prefix with $10^{-7}$ click-rate bias |
| --- | ---: | ---: | ---: |
| Unrestricted | 1,884,705 | 2,002,499 | 15,150,759 |
| Centered as specified | 92,726 | 98,521 | 646,630 |

The endpoint numbers each cost eight controlled uses per launch. The randomized design uses at most eight, plus the means of choosing and executing the age. For the final column let $`P=q p_* /(q+2)`$ and suppose the actual conditional click rate differs by at most $`\nu=10^{-7}<P/2`$. Reject if the empirical rate exceeds $P/2$. Under the reference the actual rate is at most $\nu$, and under bad alternatives it is at least $P-\nu$. With independent trials each corresponding tail is at most $e^{-n B}$ where

```math
 B=\min\{\mathrm{kl}(P/2\Vert\nu),\mathrm{kl}(P/2\Vert P-\nu)\},\qquad
 \mathrm{kl}(x\Vert y)=x\log(x/y)+(1-x)\log((1-x)/(1-y)).
```

Apply exponential Markov to the count using the Bernoulli generating function $1-y+y e^\lambda$ and optimize at $\lambda=\log[x(1-y)/(y(1-x))]$. The last column allows each error probability up to $0.01$. The exact zero-false-rejection guarantee required unbiased operation. If unknown independent setting biases can shift a click probability by $`p_*/2`$, the perfect reference and the hard rival of Section 3 can be made to match in every short $X$ reading by moving both to their midpoint.

These are prospective counts. They omit reset, isolation and calibration costs. No finite integer schedule here bounds arbitrary real-time motion, since frequencies differing by a whole turn per tick coincide at every integer. The [R410 timing study](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R410/Interval.md) uses a different experiment to address continuous ages.

## 5. Proof of the complex angle inequality

Let $x,y,z$ be unit vectors. Write $P=\langle x,y\rangle$, $Q=\langle y,z\rangle$, and define
$$
 u=D(x,y),\quad v=D(y,z),\quad
 a=1-\cos u,\quad b=1-\cos v,\quad s=\sin u,\quad t=\sin v .
$$
If either angle is zero the corresponding vectors coincide. If $u+v\ge\pi$ the assertion is automatic. Assume both are positive and $u+v<\pi$. Project orthogonally away from $y$ and apply Cauchy–Schwarz to obtain
$$
 |1-\langle x,z\rangle|
 \le |1-PQ|+\sqrt{(1-|P|^2)(1-|Q|^2)}. \tag{6}
$$
Put $1-P=a e^{i\alpha}$, $1-Q=b e^{i\gamma}$, $X=\sqrt{1-\cos\alpha}$ and $Y=\sqrt{1-\cos\gamma}$. Set $A=a+b-ab=1-\cos u\cos v>0$. We have
$$
 |1-PQ|^2=A^2+2ab\big[bX^2+aY^2-(1-\cos(\alpha-\gamma))\big] .
$$
The reverse triangle inequality on the two chords from 1 gives $1-\cos(\alpha-\gamma)\ge(X-Y)^2$. Taking the tangent bound for the square root at $A^2$ yields
$$
 |1-PQ|\le A+\frac{ab}{A}\big[(b-1)X^2+(a-1)Y^2+2XY\big].
$$
Also $1-|P|^2=s^2-2aX^2$ and $1-|Q|^2=t^2-2bY^2$. The geometric mean of these quantities is at most $st-(at/s)X^2-(bs/t)Y^2$ by the arithmetic mean inequality after division by $s^2,t^2$ respectively.

The two bounds sum to at most $A+st$. Indeed the difference from $A+st$, with $r=at/(bs)$, is
$$
 \frac{ab}{A}
 \left[\left(\sqrt r X-Y/\sqrt r\right)^2+
 \sin(u+v)\left(\frac{X^2}{s}+\frac{Y^2}{t}\right)\right]\ge0 .
$$
For the first diagonal coefficient use $At/(bs)+1-b=r+\sin(u+v)/s$ and interchange the letters for the second. Since $A+st=1-\cos(u+v)$, (6) proves $D(x,z)\le u+v$. Symmetry and separation are immediate. A real great circle attains equality.

**What geometry is this?** The related chord quantity $\sqrt{|1-\langle x,y\rangle|}$ is familiar in [analysis of the complex ball](https://www.impan.pl/shop/publication/transaction/download/product/84939#page=6). There is also a direct boundary interpretation. Any pair spans at most two complex dimensions. In the complex hyperbolic ball with [Grossi's normalization, Section 2.1](https://arxiv.org/pdf/0707.3628#page=2), radial points $rx,ry$ satisfy

```math
 \cosh(d_H(rx,ry)/2)=\frac{|1-r^2\langle x,y\rangle|}{1-r^2},
 \qquad d_H(0,rx)=2\mathrm{atanh}\, r .
```

For distinct endpoints define $G=\lim_{r\uparrow1}(d_H(0,rx)-d_H(rx,ry)/2)$. Using $`\mathrm{arcosh}\, w=\log(2w)+o(1)`$ gives $G=\log(2/|1-\langle x,y\rangle|)$ and
$$
 D(x,y)=2\arcsin e^{-G/2}.
$$
This identifies a geometry of complex return amplitudes. It makes no inference about the curvature of physical space. The proof of (1) requires no background spacetime geometry.

## 6. How long must an internal clock hold the answer?

Here the unknown operation is the scalar phase $z$, $|z|=1$. A closed device has a pure launch $x$, fixed unitary $U$ and fixed projection $Q$. Each tick is $V(z)=U(I-Q+zQ)$. The same phase is applied on every tick, including while the answer is held. At any chosen time a fixed measurement has three outcomes, busy, ready-plus and ready-minus, represented by orthogonal projections summing to identity. We require

* busy with certainty at ticks $0,\ldots,h-1$,
* ready with certainty at each tick $h,\ldots,h+m-1$, with minus probability $`(1-\mathrm{Re}\,z^h)/2`$ at **each** such tick, for every phase.

Each check is on a separate launch. There is no intervening measurement or irreversible latch. For integers $h,m\ge1$ the exact minimum dimension is
$$
 \boxed{2(h+m)-1.} \tag{7}
$$
The case $m=1$ is the timed-answer result of [R342](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-29/Inside-R342/Clock.md). The holding interval adds two directions per extra tick.

**Lower bound.** Put $A=U(I-Q)$, $B=UQ$. In the polynomial $V(z)^j x$, the extreme coefficient vectors are $a_j=A^j x$ and $b_j=B^j x$ for $j\ge1$. The nonzero frequency-$`h`$ coefficient of the minus probability requires the minus projection of both $a_h,b_h$ to be nonzero. At earlier ticks all coefficient vectors are busy by polynomial uniqueness. The $h-1$ vectors $a_1,\ldots,a_{h-1}$ are independent. Given a nontrivial relation ending at index $i$, apply $A^{h-i}$ and project onto ready-minus. Only the last term survives. Likewise for the $b_j$. The two spans are orthogonal by their ranges. For $1\le j\le h$,
$$
 \langle x,V(z)^j x\rangle=\langle V(z)^{h-j}x,V(z)^h x\rangle=0
$$
for all phases, so $x$ is orthogonal to the two lists. This costs $2h-1$ busy directions.

At each fixed $z$, all $m$ held states are mutually orthogonal. For any positive lag $`l<m`$, ticks $h-1$ and $h-1+l$ differ in readiness. By unitarity any pair of ticks with this lag has zero overlap. At $z=1$ every held vector lies in ready-plus, and at $z=e^{i\pi/h}$ every held vector lies in ready-minus. This costs $2m$ additional directions. No finite such unitary clock can hold the answer indefinitely.

**Attainment.** Set $K=h+m-1$. Choose an orthonormal basis $x,e_1,f_1,\ldots,e_K,f_K$. Let $p=(x+e_K)/\sqrt2$, $q=(x-e_K)/\sqrt2$ and let $Q$ project onto the span of $q,f_1,\ldots,f_{h-1}$. Define $U$ by sending $p,q$ to $e_1,f_1$, sending $e_j,f_j$ to $e_{j+1},f_{j+1}$ for $`1\le j<K`$, and sending $f_K$ to $x$. It maps one orthonormal basis to another. At tick $1\le j\le K$ the state is
$$
 (e_j+z^{\min(j,h)}f_j)/\sqrt2 .
$$
Use $(e_j\pm f_j)/\sqrt2$ for $j\ge h$ as the ready-plus and ready-minus basis lists. Their complement is busy. This attains (7) and keeps the probabilities fixed even though the physical state continues moving. In particular $h=8,m=3$ takes 21 complex directions.

The construction supplies a controller for the scalar case with one repeated tick already available. It does not supply that tick from continuous dynamics, the phase standard, a stream of fresh launches or a way of keeping all earlier results. The minimum dimension in (7) concerns a single device under these particular timing conditions. The launch budgets in Section 4 count another resource. The [synthetic checks](timing.txt) verify selected inequalities and constructions. No priority claim, laboratory result or formal verification of this note is implied.
