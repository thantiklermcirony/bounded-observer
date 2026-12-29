# What remains between incomplete readings?

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Written theorem**

[Complete histories](History.md) · [Network assumptions](Loops.md) · [Two-clock theorem](../Draft-R402/Route.md) · [Checks](partial.py) · [Results](partial.txt)

Reading all the clocks together at each step allows a classical device to reproduce the record by keeping the current signs and using the next delay. What if one clock is left unread? In the same physical model an unmeasured direction can carry a continuous memory of the measurements made on the other clock.

**Two results.** Two orthonormal real vectors suffice to predict every partial reading after the first complete one. No classical simulator with a fixed finite number of internal states can reproduce all these probabilities, even if supplied with the exact current delays. In one example just two possible times for an intermediate measurement suffice. The proof counts all sources of memory shared between the two halves of a trial. A continuous classical simulation remains available.

## 1. The precise protocol

Use a strongly connected component from [Loops](Loops.md) with $d\ge2$. In one finite quantum system there is a fixed Hamiltonian and a single time unit. The measured signs at equal times commute. Each qualifying directed link reaches full influence and its receiver has the fewest frequencies compatible with the order of onset. The network theorem gives two groups, a common return $C$, the least common positive qualifying time $T$ and a sign $\sigma=C(2T)$. Choose one representative $A,B$ per group. After the first joint reading, the conserved relative signs in each group are known. All later reads within a group reduce to its representative with the corresponding known sign factors.

Condition on any possible initial joint result. Subsequent partial readings use the Lüders projectors of the specified signs. Delays and the choice of signs may depend on earlier results. At equal times the two projective reads commute. An unread result means a measurement occurred and its outcome was discarded. An omitted measurement has no such effect. A different state update inside a degenerate outcome sector requires a separate analysis.

## 2. A pair of directions predicts the record

By [Route](../Draft-R402/Route.md), the orbit of $A$ spans a real inner product space of dimension $N=d+1$. There is a linear map $\gamma$ and unit vectors $x_t$ with
$$
 A(t)=\gamma(x_t),\qquad x_t\cdot x_s=C(t-s),\qquad
 \gamma(u)\gamma(v)+\gamma(v)\gamma(u)=2(u\cdot v)I.
$$
Take $L=B A(T)$. The two-clock theorem gives $L^2=-I$, $L^\dagger=-L$, anticommutation with the entire orbit, and $B(t)=L\gamma(x_{t+T})$. Write $A_z=\gamma(z)$ and $B_z=L\gamma(z)$. Actual measurements of $A$ and $B$ at time $t$ use the axes $x_t$ and $x_{t+T}$ respectively. All times here are relative to the first joint reading. This vector space follows from the algebra of the orbit. Its dimension has no assumed interpretation as a number of spatial dimensions.

For initial results $r,s$ set $v=r x_0$, $w=s x_T$. These form an ordered orthonormal pair. For a read of $A_z$ with outcome $a=\pm1$ use

```math
 \Pr(a)=\frac{1+a\,v\cdot z}{2},\qquad
 v'=az,\qquad
 w'=w-\frac{w\cdot z}{1+a\,v\cdot z}(z+a v). \tag{1}
```

Ignore zero-probability branches. For $B_z$ exchange the roles of the two columns. If an outcome is discarded, average the branches with their probabilities, or sample the outcome internally. Iterating (1) gives the whole law, including adaptive schedules. A classical device can use a fixed orthogonal evolution of the axes from the finite spectrum, or rotate the frame into the current coordinates using each elapsed delay.

**Proof.** Work in the initial time frame. For the conditional quantum state write $v\cdot z=\langle A_z\rangle$, $w\cdot z=\langle B_z\rangle$. Both vectors have norm at most one because each unit axis gives a sign. The two initial expectations along the measured axes are extremal, fixing both vectors as stated, independently of the hidden state. At any later stage with a retained latest result the state is supported in a sign sector. For that state,
$$
 \langle A_z\circ B_y\rangle
  =(v\cdot z)(w\cdot y)-(v\cdot y)(w\cdot z),\qquad
 X\circ Y=(XY+YX)/2 . \tag{2}
$$
Indeed $A_z\circ B_y=-L[\gamma(z),\gamma(y)]/2$ is alternating in $z,y$. Suppose the last measured sign was $A_h$ with result $a$. Its sector fixes $v=ah$ and $w\cdot h=0$ by anticommutation. For $z,y$ both perpendicular to $h$ the displayed alternating operator anticommutes with $A_h$, so its compression vanishes. For $z=h$ its expectation is $`a\, w\cdot y`$. Decomposing each vector along and perpendicular to $h$ proves (2). With $B_h$ last, the same argument fixes $w=ah$ and the value at $y=h$ is $`a\,v\cdot z`$.

For the new projector $P_a=(I+a A_z)/2$, the Clifford identity gives
$$
 A_z B_y A_z=B_y-2(z\cdot y)B_z.
$$
Expand $\langle P_a B_y P_a\rangle$ using (2) and divide by $\Pr(a)$. The coefficient of $y$ is exactly $w'$ in (1). The updated sector fixes $v'=az$. Taking the dot product with $z$ gives zero for $w'$, and expanding its squared norm gives one since $`\|z+a v\|^2=2(1+a\,v\cdot z)`$ and $w\cdot v=0$. The analogous conjugation by $B_z$ gives the exchanged update. This proves the recursion by induction. The conditioning allows arbitrary initial preparations and hidden correlations, provided subsequent operations act as specified.

## 3. An intervention that reflects the unseen direction

Set $x=x_0$ and $y=x_T$. Choose the signs of the reported answers relative to the initial ones, so the starting frame can be taken as $(x,y)$. Equivalently, condition on the initial $+,+$ sector when available. Multiplying a column and all its corresponding signed outcomes by the same sign leaves its effect on the other column unchanged in (1).

Use a time interval of length $2T$. Within it make one unread measurement of $A$ at $t_i\in(0,2T)$. At the end read $A$ and require the first column to be $-x$, so the required reported result is $-\sigma$. Define
$$
 z_i=x_{t_i},\qquad
 u_i=\frac{z_i-(x\cdot z_i)x}{\sqrt{1-(x\cdot z_i)^2}},\qquad
 p_i=\frac{1-(x\cdot z_i)^2}{2},\qquad
 R_i=I-2u_i u_i^{\mathsf T}.
$$
Use settings with $|x\cdot z_i|<1$. The required endpoint occurs with probability $p_i$ and the remaining column becomes $w_i=R_i y$. Both branches of the unread measurement give the same update conditional on success.

To see this, let the starting first column be $h=\pm x$ and the intermediate signed axis be $k=\pm z_i$. The two transition probabilities multiply to $(1-(h\cdot k)^2)/4$. For any starting second column $w\perp h$, the intermediate one is $w_1=w-(w\cdot k)(k+h)/(1+h\cdot k)$. In particular $w_1\cdot h=-w\cdot k$. The final first column is $-h$. Applying (1) again gives
$$
 w_2=w-\frac{2(w\cdot k)}{1-(h\cdot k)^2}\big(k-(h\cdot k)h\big)=R_i w .
$$
This also applies in later intervals since $x_{t+2T}=\sigma x_t$. Discarding the intermediate sign leaves the same predictions on the two successful branches.

Now choose the second setting $j$ independently after the midpoint. Make the unread $A$ measurement at $2T+t_j$, require $A=+1$ at $4T$, and read $B$ at the same final time. The total probability of both required first-column flips and the final result $B=-1$ is

```math
 \boxed{\quad P_{ij}=p_i p_j\,\frac{1-w_i\cdot w_j}{2} .\quad} \tag{3}
```

Indeed the second column becomes $R_j R_i y$, whose overlap with the final $B$ axis $y$ is $w_i\cdot w_j$. No measurement of $B$ occurs between the start and the end.

Every diagonal entry vanishes. Any two distinct directions $w_i,w_j$ give a positive entry. Arbitrarily many such directions exist for every $d\ge2$. At $t=T$, $u(T)=y$ and $w(T)=-y$. Since $C'(T)=0$ by the order of the zero, $`w'(T)=-2x'_T`$ is nonzero, with $`\|x'_T\|^2=-C''(0)>0`$. A scalar projection along this derivative is strictly monotone on a small interval.

## 4. A memory bound with imperfect scores

Allow a classical device to know the current time, receive the current instruction and delay, disturb itself at a reading and use arbitrary stochastic transitions. At the cut after the first endpoint, assume all information available to the future about the past passes through a state taking at most $n$ values. In particular a retained settings log, a correlated seed or a separate timing reference carrying memory of the first setting must be included in that state if available. Choose the suffix setting after the cut with no dependence on the prefix. The suffix receives only its own instructions and the common clock times. In comparing different prefixes the cut occurs at the same time, after the same number of interventions.

Conditional on prefix success, the target matrix is $Q_{ij}=P_{ij}/p_i$. For such a classical model it must factor as
$$
 Q_{ij}=\sum_{k=1}^n U_{ik}V_{kj},\qquad U_{ik}\ge0,\quad
 \sum_k U_{ik}=1,\qquad 0\le V_{kj}\le1.
$$
Here $U_i$ is the distribution of the state after prefix success, and $V_{kj}$ is the chance of the chosen suffix event starting in that state. The same factorization applies to measured conditional probabilities under the stated information assumptions, using each model's own prefix probabilities.

For a zero diagonal and all positive off-diagonal entries, the supports of the rows of $U$ form an antichain. If the support of row $i$ lay inside that of row $j$, the zero $Q_{jj}$ would force $Q_{ij}=0$. For $M$ settings this implies
$$
 M\le {n\choose\lfloor n/2\rfloor}. \tag{4}
$$
For completeness, a uniformly random permutation of the $n$ states has a specified subset of size $k$ as its first $k$ elements with probability $1/\binom nk$. At most one antichain member can be such an initial segment. Summing the probabilities proves (4). As (3) allows arbitrary $M$, no fixed finite state count suffices for the exact family.

**Noise.** Suppose $0<\delta<1$, all $Q_{ii}\le\delta$, and all off-diagonal scores exceed $2\sqrt\delta-\delta$. Take $`S_i=\{k:V_{ki}<\sqrt\delta\}`$. Under $U_i$, the complement has mass at most $\sqrt\delta$. If $S_i\subseteq S_j$, then $Q_{ij}\le\sqrt\delta+(1-\sqrt\delta)\sqrt\delta$, a contradiction. Thus (4) holds under these inequalities too. A finite experiment would need simultaneous confidence bounds for all specified conditional probabilities and adequate numbers of successful prefixes. A finite result can exclude only the corresponding state budgets.

## 5. A two-qubit example

Take $A=Z_1$, $B=Z_2$ and $H=(X_1+Z_1 X_2)/\sqrt2$ with Pauli matrices. This is the $d=2$ realization in Loops, with $C(t)=\cos^2 t$, $T=\pi/2$ and $\sigma=+1$. Use
$$
 x_t=(1,\cos 2t,\sin 2t)/\sqrt2,\qquad
 t_i=\mathrm{atan2}(\sqrt2,\tan\phi_i),\qquad -\pi/2<\phi_i<\pi/2 .
$$
In the plane $x^\perp$ with axes $y$ and $(0,0,1)$, the projection of $x_{t_i}$ has positive first coordinate and the ratio of its second to its first is $\sqrt2\cot t_i=\tan\phi_i$. Thus $u_i$ makes angle $\phi_i$ with $y$. Reflection doubles the angular difference. Direct substitution gives
$$
 p_i=\frac{2\cos^2\phi_i}{(1+\cos^2\phi_i)^2},\qquad
 P_{ij}=p_i p_j\sin^2(\phi_i-\phi_j).
$$
Use seven equally spaced angles from $-\pi/3$ to $\pi/3$. Then $p_i\ge0.32$, and every off-diagonal conditional probability is at least $0.32\sin^2(\pi/9)>0.0374$. With upper bounds $\delta=0.0003$ on the diagonal and lower bounds above $0.03435$ elsewhere, (4) would exclude four classical states since $\binom42=6$. Three angles $0,\pm\pi/3$ already exclude two states in the ideal case, with minimum off-diagonal conditional probability $0.24$.

### Just two intermediate times also suffice

For the same device, fix the two possible unread times within each interval at $t_0=\pi/2$ and $t_1=\pi/4$. Their angles are $0$ and $\phi=\arctan\sqrt2$, with success probabilities $1/2$ and $3/8$. Require a first-column flip at the end of every interval, so successive endpoint results alternate. A pair of intervals with choices $(0,1)$ gives the rotation $R_1R_0$ by $2\phi$ in $x^\perp$. The pair $(1,0)$ gives its inverse and $(0,0)$ gives identity.

The angle $\phi/\pi$ is irrational. Otherwise some positive integer $k$ would have $2\cos(2k\phi)=2$. Starting at $f_0(X)=2$, $f_1(X)=X$, set $f_{j+1}(X)=X f_j(X)-f_{j-1}(X)$. Then $f_k(2\cos(2\phi))=2\cos(2k\phi)$ and $f_k$ is monic over the integers for $k\ge1$. The noninteger rational $2\cos(2\phi)=-2/3$ cannot solve the monic equation $f_k(X)-2=0$, by clearing the denominator in lowest terms.

For settings $`0\le i,j<M`$, give each half of a trial exactly $M-1$ pairs. In the prefix use $i$ forward rotations and fill with identity pairs. In the suffix use $j$ inverse rotations and fill with identity pairs. Read $B$ only at the beginning and the end. The probability of every required endpoint flip and a final change of $B$ is
$$
 (3/16)^{i+j}(1/4)^{2M-2-i-j}\sin^2((i-j)\phi).
$$
This has the same zero diagonal and positive off-diagonal property for arbitrarily large $M$. All delays belong to a fixed finite set. An increasing number of steps and exponentially rare successful branches make this an exact memory argument with demanding sampling costs.

## 6. How many unseen directions can be reached?

In general the closure of the group generated by the reflections $R_i$ of section 3 is the full orthogonal group on the $d$-dimensional space $x^\perp$. In particular, after even numbers of successful flips the first column returns to $x$ while the possible second columns are dense in the unit sphere of $x^\perp$.

Here are details. The directions $u(t)$ for $`0<t<2T`$ span $x^\perp$. A vector there perpendicular to all of them would be perpendicular to $x_t$ on an open interval and hence everywhere by analyticity of the finite frequency expansion. The orbit spans the whole space. Also $|x\cdot x_t|<1$ on this interval, since $2T$ is the least positive signed return in Loops. Thus $u(t)$ is analytic throughout.

At $T$, $u(T)=y$ and $`u'(T)=x'_T\ne0`$. The product $R(T+h)R(T)$ is $I+hK+O(h^2)$ where

```math
 K=2\big(u'(T)y^{\mathsf T}-y\,u'(T)^{\mathsf T}\big).
```

Taking $h=s/n$ and raising to the $`n`$th power gives $\exp(sK)$ in the limit. Thus the closure contains all rotations on the plane spanned by $y,u'(T)$, acting as identity on its perpendicular complement.

Suppose it contains all rotations on a proper subspace $P$ of dimension at least two obtained this way. Some $u$ from the curve has both nonzero projection into $P$ and nonzero perpendicular component. Indeed the curve contains $y\in P$ and spans $x^\perp$, so use continuity. Conjugating the rotations by $R_u$ gives all rotations on $P'=R_u P$. The spaces intersect in the hyperplane of $P$ perpendicular to $u$. Choose a unit $e$ in the intersection and units $p,p'$ in the respective spaces perpendicular to the intersection. The rotation generators in the planes $(e,p)$ and $(e,p')$ give every linear combination in the closure at the level of exponentials, since $(e^{F/n}e^{G/n})^n\to e^{F+G}$. In particular they give the plane $(e,q)$ with $q$ the unit component of $p'$ perpendicular to $P$. Conjugating by rotations in $P$ gives all planes spanned by $q$ and a unit vector in $P$. Together these generate all rotations of $P+\mathbb R q$ by successive plane rotations eliminating coordinates. Induction reaches the full space. One reflection provides the other determinant sign. Since determinant is continuous, limits of rotations here can be taken using even numbers of flips.

Every finite reflection word has positive success probability. This geometric conclusion concerns attainable conditional states. It gives no lower bound on their prevalence. Two different remaining columns give different predictions for some subsequent $B$ read because its available axes span the orbit space.

## 7. What the comparison establishes

The finite-state obstruction applies even if a simulator can access the exact time of each current operation. An unbounded log of timing choices supplied again in the future would violate the information boundary at the midpoint. Other classical systems, including one keeping the continuous vectors in (1), can reproduce the process. A finite-dimensional quantum system also has a continuum of possible prepared states. The comparison measures the cost of a particular kind of classical memory. No conclusion about all classical dynamics, the physical origin of time, or the dynamics of nature follows from these synthetic examples.

The [numerical script](partial.py) checks (1) against direct matrix evolution with hidden multiplicities, tests (3) including odd signed returns, and verifies the two-qubit probabilities and repeated two-setting experiment. Run it beside [loops.py](loops.py) with Python and NumPy, with assertions enabled. The proofs above are written arguments. All results are model calculations.
