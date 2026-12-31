# A loop that reads a relative sign

**R476 · [Guide](README.md) · [Exact checks](loop.py) · [Output](loop.txt)**

Can a travelling system turn a relative phase into the sign of one stationary cell? On a loop of three parallel bonds, a fixed rule can do so with arbitrarily high probability at selected times. The measured parity is conserved. If the sampling tick is entirely unknown over an increasingly long interval, a single pointer loses all contrast on average. Sharing the same unknown tick lets several pointers recover information.

The construction accepts the two ideal record states of [R475](../Draft-R475/Main.md) as inputs. It uses different connectivity. It does not assume that the earlier writing device can be replaced by this reader without a cost.

## 1. Charge, input and apparatus

Use the [R472 tick](../Draft-R472/Walk.md) up to a common phase, with $v=(2,1,1,1,1)^t/\sqrt8$, $R=2vv^\dagger-I$ on the route and $W=(I-iR)(I+iS)/2$. Let the two vertices be $0,1$ and three distinct bonds between them be $a,b,c$. A sign has basis $|+\rangle,|-\rangle$ and $X$ interchanges them. $X_z$ exchanges the vertices. Set

$$
 T_1=X_z X_a,\qquad T_2=X_z X_b,\qquad T_3=X_z X_c,\qquad T_4=I.
$$

These are involutions so each directed transport in the spin formula equals its inverse. In either direction a crossing flips exactly the corresponding sign. The carrier starts at vertex zero in route $v$ and any spin with $\chi=+1$. The spin stays unchanged. In this sector $S=\mathrm{diag}(I,-T_1,-T_2,-T_3,-I)$. All five route components are retained. Initializing the pointer $c$ positive, supply the pair

$$
 |\psi_\eta\rangle=(|+-\rangle+\eta|-+\rangle)/\sqrt2,\qquad \eta=\pm1.
$$

A negative pointer predicts $\eta=+1$. A positive one predicts $\eta=-1$. For [the earlier writer](../Draft-R475/Main.md) the source label is $-\eta$. No intermediate measurements or changes of rule are used.

Let $Z$ have the displayed signs as eigenvalues, with $Z_z$ positive at vertex zero. The vertex constraint $Z_z Z_a Z_b Z_c$ commutes with every transport because the two sign changes cancel. The two components of the input have the same charge. In addition $Q=X_aX_b$ commutes with every transport, and $Q|\psi_\eta\rangle=\eta|\psi_\eta\rangle$. This is the exchange eigenvalue **on the two input states**. $Q$ is not the full swap on arbitrary pair states.

## 2. The phase calculation

Diagonalize the commuting flips with eigenvalues $x,A,B,C=\pm1$ for position and the three bonds. The three transport signs are $xA,xB,xC$. Let $m$ be the number of negatives. At a fixed setting, $h_m=v^\dagger S v=m/4$ and

$$
 \cos\theta_m=(4+m)/8,\qquad C_m=\cos(t\theta_m),\quad
 B_m=\sin(t\theta_m)/\sin\theta_m .
$$

Here $B_m$ denotes a scalar function of time. On the span of $v,Sv$ the determinant of $W$ is one and its trace is $2\cos\theta_m$. Cayley–Hamilton gives

$$
 w(S)= W^t v=C_m v+B_m k(S),\qquad
 k(S)=((h_m-i)v+(i-1)Sv)/2 .
$$

The real part of $\langle v,k(S)\rangle$ vanishes and $`\|k(S)\|=\sin\theta_m`$. When just $xC$ changes, the two $S$ matrices differ on a route of weight $1/8$. Then $\langle Sv,S'v\rangle=3/4$. For counts $m,m+1$, the real overlap of the two evolved vectors is

$$
 r_m=C_m C_{m+1}+\gamma_m B_m B_{m+1},\qquad
 \gamma_m=(5/2-h_m-h_{m+1}-h_m h_{m+1})/4.
$$

A pointer initially positive has equal amplitudes on $C=+1,-1$. Its flip probability is $(1-r_m)/2$ by taking the squared norm of the difference of the two waves divided by four. For $AB=+1$, the initial position makes $xA=xB$ equally likely to be positive or negative. For $AB=-1$, exactly one of the two is negative. Therefore the correct sign probabilities are

$$
 \boxed{p_+(t)=\tfrac12-(r_0+r_2)/4,\qquad
 p_-(t)=\tfrac12+r_1/2.}
$$

The result depends only on $AB$, even for any other input state supported on the same $Q$ eigenspace. Tracing the unobserved signs removes cross terms between orthogonal flip eigenstates. The $x$ label is also traced out. No unknown sector weights remain.

## 3. Preserving one answer and copying it to many places

Write $\Pi_\pm=(I\pm Q)/2$. The limiting target gate on the three bonds, acting as identity on the carrier, is

$$
 F=\Pi_- - X_a X_c\Pi_+ .
$$

Indeed its eigenvalue is $1$ for $A\ne B$ and $-AC$ otherwise. Equivalently the four phases for $m=0,1,2,3$ are $(-1,1,1,-1)$. The symmetry of this list makes it independent of $x$. The positive-parity pair can change to $X_a|\psi_+\rangle$. The recorded bit survives even when the individual signs change.

For $L$ copies, supply $L$ distinguishable carriers with private position, route, spin and pointer $c_j$, sharing only $a,b$. Each crosses its own third bond. Each local step is diagonal in the common $X_a,X_b$ basis and acts on its own remaining factors. All steps commute. The preservation and copying identities are

```math
 [Q,W_j]=[W_i,W_j]=0,\qquad
 \prod_{j=1}^L(\Pi_- -X_a X_{c_j}\Pi_+)=
 \Pi_-+(-X_a)^L\!\left(\prod_{j=1}^L X_{c_j}\right)\Pi_+ .
```

The product follows from orthogonality and idempotence of the projectors. At **finite** time, conditioning on $A,B$ factorizes the pointer experiments. Their correct probabilities depend only on $AB=\eta$. Summing over $A,B$ therefore leaves the same product distribution. At a fixed tick, all $L$ give the right answer with probability $p_\eta(t)^L$. The multiple copies cost separate carriers, ready signs, differentiated routes and synchronization. Superpositions of the two values can become entangled with their displays. The rule copies a binary observable.

For a stronger single-carrier check let $z_m=C_m+i(h_m-1)B_m/2=\langle v,w(S)\rangle$. The probabilities of projection onto the ideal **entire output**, including the carrier back in its launch state, are

$$
 \left|(-z_0+z_1+z_2-z_3)/4\right|^2,\qquad
 \left|(z_1+z_2)/2\right|^2 .
$$

These follow by averaging the target sign times the overlap over the four equal choices of $x,C$, separately for the two parities.

| Tick | Correct pointer for $+$ | Correct pointer for $-$ | Full target for $+$ | Full target for $-$ |
|---:|---:|---:|---:|---:|
| 765 | 0.98233 | 0.97149 | 0.96890 | 0.95539 |
| 36,260 | 0.92947 | 0.92899 | 0.52844 | 0.49741 |
| 36,261 | 0.99830 | 0.99905 | 0.99598 | 0.99308 |
| 36,262 | 0.94283 | 0.94598 | 0.61014 | 0.64352 |

The table truncates down. At tick 36,261 all five pointers together are correct with probability above 99.15% for either input. A one-tick displacement can matter. The [integer calculation](loop.py) raises the matrix with rows $(4+m,-4)$ and $(4,0)$ to power $t$, divides by $4^t$ and uses its lower-left entry for $B_m$. Its upper-left entry is $C_m+\cos\theta_m B_m$. This avoids floating-point powers in the bounds. A direct physical simulation separately checks the amplitudes through their probabilities.

## 4. Arbitrarily good readings and an exact obstruction

The three numbers $e^{i\theta_m}$ for $m=1,2,3$ are $(5+\sqrt{-39})/8$, $(3+\sqrt{-7})/4$ and $(7+\sqrt{-15})/8$. None is a root of unity because twice its real part would be a rational algebraic integer and hence an integer. Their quadratic fields admit independent conjugations in the compositum. The square classes are independent by the exclusive prime factors 13, 7 and 5. To see the last field extension explicitly, the first two roots generate a biquadratic field. Any element of it whose square is rational is a simultaneous eigenvector of its two sign changes, hence a rational multiple of one of the four monomials in the two roots. The third root cannot be such a multiple.

If a product of integer powers were a root of unity, conjugating just one root and dividing would make the corresponding doubled power a root of unity. Thus all powers must be zero. It follows that for each residue class of $t$ modulo six the phases $t\theta_1,t\theta_2,t\theta_3$ are jointly uniform in the long-time limit. Every nonconstant Fourier character averages to zero by the geometric sum, and trigonometric approximation gives the result for continuous tests and boxes with null boundary.

Choose $t=3\bmod 6$. Then $C_0=-1$, $B_0=0$. The remaining three angles come arbitrarily close to $0,0,\pi$ modulo $2\pi$. In a sector with phase error bounded by $\delta$, the norm error from the target on the launched vector is at most $2\sin(\delta/2)$ for $0\le\delta\le\pi$. This follows by the real overlap with the intended signed $v$. Orthogonality of the flip sectors gives the same norm bound on any bond input with the prescribed carrier. Arbitrarily high probability at some finite tick follows for any fixed number of pointers. This gives no short waiting-time guarantee.

At positive finite $t$, even $p_-=1$ would require identical waves in the two pointer sectors with counts 1 and 2. The vectors $v,Sv,S'v$ are independent. The two sign matrices disagree only on the pointer component, and have both common signs elsewhere. Equality would therefore force $B_1=B_2=0$, contrary to the root-of-unity test. The same argument excludes opposite waves and thus $p_-=0$. This is an obstruction for this launch and sign read.

## 5. What survives an unknown tick?

Suppose the common sampling tick is uniform from $0$ through $T-1$ with $T$ tending to infinity. Angular averages give $\mathbb E r_m=0$. Each lone pointer gives an asymptotic fair coin for either input. Several pointers share **one** random tick, so conditional independence no longer implies unconditional independence.

Write $u_j=t\theta_j$ and $g_m=\gamma_m/(\sin\theta_m\sin\theta_{m+1})$. Then
$$
 r_m=\cos u_m\cos u_{m+1}+g_m\sin u_m\sin u_{m+1},\qquad
 (g_0^2,g_1^2,g_2^2)=(9/13,13/21,7/15).
$$
The first angle has six equally likely values independent of the other three. Its sine and cosine have the same second moments as on the continuous circle. Hence $\mathbb E r_m^2=(1+g_m^2)/4$ and $\mathbb E r_0r_2=0$. For two pointers the agreement probabilities are $467/780$ for positive parity and $59/84$ for negative parity. With equal priors the optimal guess from these two signs is negative on agreement, positive on disagreement. Its probability of success is **$3013/5460$**, about 55.18%. Within each of those two classes the two possible outputs have equal probabilities because each marginal is fair.

A separate way to remove precise timing uses two calibrating devices. Launch $L$ pointers each on the unknown pair, a known positive pair and a known negative pair, all at the same unknown tick and with the same parameters. Use the known pairs to estimate the two conditional frequencies of negative signs. Assign the unknown pair to the nearer frequency. In the long-time limit the two true frequencies differ almost surely. Indeed their difference is $-(r_0-2r_1+r_2)/4$. Conditional on the first three angles, $r_2$ is a sinusoid of the last angle with amplitude at least $g_2>0$. Equality occurs on a set of measure zero.

More explicitly, for $0<\varepsilon\le g_2/4$ the probability that the frequency separation is at most $\varepsilon$ is bounded by
$$
 \arccos(1-8\varepsilon/g_2)/\pi .
$$
For a cosine of a uniform angle the most probable interval of length $s\le2$ in $[-1,1]$ touches an endpoint, by the density $1/(\pi\sqrt{1-x^2})$. Here the interval length is at most $8\varepsilon/g_2$. Outside that event all three empirical frequencies within $\varepsilon/4$ of their conditional means guarantee a correct comparison. The conditional variances are at most $1/(4L)$, so a union bound adds at most $12/(L\varepsilon^2)$ to the error. Taking $\varepsilon=L^{-1/4}$ for large $L$ proves convergence to perfect accuracy in the ordered limits $T\to\infty$ then $L\to\infty$. This construction needs common timing, two known input pairs, replicated pointer hardware and a final count. It gives no protection against an adversarial choice of the moment, different times for the groups or differing clocks.

## 6. Which changes to the device mattered?

**Minimal ring.** The [R474](../Draft-R474/Main.md) step itself can read some contrast on a two-site ring containing just the two signs, including the closing bond. Take $T_1=T_2=I$, the original moving $T_3$, and the original phase $T_4$ with cosine $2/3$. Use the positive second-spin sector of [the transfer representation](../Draft-R474/Resonance.md), $\chi=-1$, route $v$ and position zero. Position one at tick 69 predicts positive parity. Success exceeds 86.5% for either input. The [calculation](loop.py) acts on all 80 physical amplitudes in that sector with integer coefficients of $1,i,\sqrt5,i\sqrt5$ after scaling each step by 24. It bounds $\sqrt5$ by integer square roots. The input has no other occupied links. Negating both signs on such a ring is a complete cycle. The record with a separate source and mirror on the original long ring has different charge constraints.

**Two parallel routes.** Retain just $a,b$ in the parallel apparatus and park the third transport. Read position instead of a sign. The two values of $x$ now reverse both moving signs and $\langle Sv,S'v\rangle=1/2$. In the overlap formula replace $5/2$ by $2$ and use counts $(0,2)$ for positive parity and $(1,1)$ for negative. The correct probabilities are one half times one minus and one plus the respective real overlaps. Both exceed 99.99% at tick 1,617. The third bond above turns the outcome into a stationary sign with a different timing law.

**Scope and antecedents.** This is a model of transport with reversible sign updates. It assumes available parallel paths, an initial record, a carrier, a final sign read and, when relevant, calibrated clocks or extra reference preparations. There is no free initialization or promise of a permanent latch. The older [plaquette comparison](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/records-2026-12-22/collection/Inside-Matter/Plaquette.md) and [moving gauge field](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/records-2026-12-22/collection/Inside-Matter/Dynamic.md) test a different question about colour through singlet returns. Parity meters and matter coupled to binary gauge links have physical precedents, including [Ristè and colleagues](https://arxiv.org/abs/1306.4002) and [the digital gauge simulation](https://arxiv.org/abs/2203.08905). Those experiments do not verify the timing predictions of this walk.
