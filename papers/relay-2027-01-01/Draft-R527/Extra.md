# A finite guessing bound with arbitrarily large auxiliary systems

**Bounded Observer R527 · Candidate mathematical extension of R526 · Paper proof for review**  
[Checks](extra.py) · [Results](extra.txt)

How can a reader know that an extra entangled system hidden inside an apparatus could not help it beat the two-qubit cost? A sufficient physical condition is a second readable copy of the starting bit. The proof below allows the hidden systems, their entanglement and the external memory to depend on that bit. It also proves strict convexity of the required cost in the external guessing advantage. The argument needs particular scrutiny at the two ends of the angle interval.

## 1. Result

Use a common normalized source

$$
|\Psi\rangle=|00\rangle|\xi_+\rangle_{A'B'E}+|11\rangle|\xi_-\rangle_{A'B'E}.
$$

The two readers control their own bit and their own extra register. The subnormalized vectors are arbitrary. They may include any shared entanglement. Dimensions are finite with no upper bound. Include any purification in $E$. The physical premise is that the first reader's reference bit has a perfect copy accessible to the second on that same preparation. The copy can be encoded in orthogonal subspaces by local isometries. Only the reference bit needs this property.

Alternate local binary measurements for $L$ edges, even $L\ge4$. The first vertex reads the first bit, and the final vertex is the same read with names reversed. Each edge is measured on a fresh copy with common local measurements on repeated inputs. No communication or discarded outcomes. Put

```math
\rho_\pm=\mathrm{Tr}_{A'B'}|\xi_\pm\rangle\langle\xi_\pm|,\quad
D=\|\rho_+-\rho_-\|_1,\qquad C=\sum_{j=0}^{L-1}\Pr(Y_j\ne Y_{j+1}).
```

The optimal outside guess succeeds with probability $(1+D)/2$, by taking the sign of the operator difference. This includes any initial bias of the bit. Use ordinary quantum probabilities.

**Claim.** For all these sources and measurements,

$$
C\ \ge\ c_L(D)=\tfrac12\min_{\theta_0=0,\ \theta_L=\pi}
\sum_{j=0}^{L-1}\ell_D(\theta_j,\theta_{j+1}),
\qquad
\ell_d(a,b)=1-\cos a\cos b-\sqrt{1-d^2}\sin a\sin b .
$$

Angles are in $[0,\pi]$. This is exactly the binary optimum of R526. It is attainable at every $D$ with no extra resources, including by a fair bit with pure outside tags of overlap $\sqrt{1-D^2}$. Arbitrary independent shared ancillas leave that optimum unchanged since ignoring them achieves it. For general conditional auxiliary states the inequality gives a sharp bound over the family at fixed $D$. Individual devices can do worse.

The law $c_L$ is strictly increasing and strictly convex on $[0,1]$. It can be inverted to give an upper bound on outside guessing. The presence of a perfect second copy, the physical reading of the first copy at the indicated endpoint, and the tensor-product quantum model are substantive assumptions. A generic Bell score alone supplies none of them.

## 2. Reducing extra quantum systems to two probability flows

It suffices to treat reflections. Any binary observable of norm at most one can be written as a compression of a reflection using a private ancilla in a fixed state. For Hermitian $M$, the diagonal blocks $M,-M$ and off-diagonal blocks $\sqrt{I-M^2}$ suffice. The endpoint read is unchanged.

At each vertex write the reflection in blocks for the local label,

```math
M=\begin{pmatrix} Z_+ & X\\ X^\dagger &-Z_-\end{pmatrix}.
```

Then $Z_+X=XZ_-$ and $XX^\dagger=I-Z_+^2$, $X^\dagger X=I-Z_-^2$. Index the eigenvalues of $Z_\pm$ by their angle $a$ so that the eigenvalue is $\cos a$. Missing eigenspaces have zero projector. The off-diagonal operator takes the minus eigenspace at $a$ into the plus eigenspace at the same angle with norm at most $\sin a$.

Resolve the outside sign measurement into outcomes $e=\pm1$ before evaluating the table. It commutes with the readers and is used only in the proof. For a given edge and $e$, let $f_\pm(a,b,e)$ be the squared norm of the projection of $\xi_\pm$ onto that outside outcome and the two local branch-specific angle spaces. These are unnormalized. For each sign and $e$, summing over one endpoint gives the same remaining distribution whichever adjacent edge was used. Set

$$
m=f_++f_-,\qquad d=e(f_+-f_-)/m
$$

on positive cells. On each edge $\sum m=1$ and $\sum m d=D$ by the optimal outside measurement. The diagonal products contribute $m\cos a\cos b$ to the correlation. By the block identities, the two off-diagonal terms together contribute at most $2\sqrt{f_+ f_-}\sin a\sin b$. Thus twice the edge mismatch is at least $\sum m\ell_d(a,b)$. This calculation never treats the two original quantum branches as an incoherent mixture.

The ordinary angle measures of weight $m$ glue into a probability law on paths by sampling conditionally along the chain. The signed measures of weight $md$ have consistent one-vertex marginals as well. This does **not** require $d$ to stay fixed along any path. The endpoint angles are zero and $\pi$.

For $L=4$, condition at the middle angle $a$. On the first two edges the first contributes $1-\cos b$ for intermediate angle $b$, and by consistency it can be charged to the joint cells of the next edge. The sum is at least

$$
2-\sqrt{(1+\cos a)^2+(1-d^2)\sin^2a}.
$$

This is convex in $d$ so one can replace $d$ by its conditional mean at $a$. The other two edges give the same estimate with $-\cos a$ and the same conditional mean. The function $\sqrt{2+2x-d^2(1-x^2)}$ is concave in $x$ by two derivatives (or continuity at a zero). Averaging at $x=\pm\cos a$ and applying Jensen again in $d$ gives $C\ge2-\sqrt{2-D^2}$. The four-edge angles $0,\arctan\sqrt{1-D^2},\pi/2,\pi-\arctan\sqrt{1-D^2},\pi$ attain this.

## 3. A comparison valid at fixed length

Take $L\ge6$, $0\le D<1$, $V=\sqrt{1-D^2}$. Choose $`0<t<\pi/2`$, $\tau=\sin t$, by

$$
H_d(u)=\sqrt{\tau^2+d^2(\sin^2u-\tau^2)},\qquad
F(a)=\int_0^a\frac{du}{H_D(u)},\qquad L F(t)=F(\pi).
$$

The root is unique. As $t$ increases the right side decreases from infinity, while the step increases, by substituting $\sin u=\sin t\sin w$ to obtain

```math
F(t)=\int_0^{\pi/2}\frac{\cos w\,dw}
{\sqrt{V^2+D^2\sin^2w}\sqrt{1-\tau^2\sin^2w}}.
```

At $t=\pi/2$ the step is half the total.

Here are angle identities used below. For any $|d|<1$, write $v=\sqrt{1-d^2}$ and $K(a,b)=\sin a\sin b+v\cos a\cos b$. For $0\le a\le\pi-t$ the forward root $b>a$ of $K=v\cos t$ is unique. Indeed $K(a,a)>v\cos t$ and $K(a,\pi)\le v\cos t$, with one maximum in between or to the left. The two partial derivatives at the forward root are $H_d(b),-H_d(a)$ by squaring and checking the signs. Thus $db/da=H_d(b)/H_d(a)$. The integral of $1/H_d$ from $a$ to $b$ is constant and equals the integral from zero to $t$. Also

$$
\ell_d(a,b)=1-\cos t-\int_0^t H_d(u)du+\int_a^b H_d(u)du
$$

on this root. The two partial derivatives of the left side there are $-H_d(a),H_d(b)$, yielding the identity by starting at $a=0$.

In particular the angles $F(\theta_j)=jF(t)$ at $d=D$ attain

$$
2C=L(1-\cos t)+\int_0^\pi H_D-L\int_0^t H_D .
$$

They give an explicit construction on two qubits using $`\cos\theta_j\, Z+\sin\theta_j\,X`$. At $L=6$ the middle angle is $\pi/2$. If the preceding angle is $b$, then $K(b,\pi/2)=K(t,b)=V\cos t$ implies $\sin b=V\cos t$ and $\cos b=1-\tau$. Therefore $\tau=V^2/(1+\sqrt{1-D^2 V^2})$ at six edges. For longer chains $t$ only decreases. We will use $\tau\le1/2$ (the six-edge equation gives $2\tau-\tau^2=V^2(1-\tau^2)$) and $\tau^2\le0.30 V^4$.

### A linear comparison that can be summed across different cells

Write $H=H_D$, $x=\sin u$ and set

$$
p_d(u)=\frac{\tau^2+dD(x^2-\tau^2)}{H(u)},\quad
k_d=1-\cos t-\int_0^t p_d,\quad
R_d(a,b)=\ell_d(a,b)-k_d-\int_a^b p_d .
$$

Both $p_d,k_d$ are affine in $d$. Hence summing their contributions with weights $m$ telescopes by the two consistent flows of section 2, giving precisely $L k_D+\int_0^\pi H$. To prove optimality it suffices to show

$$
\sum_j R_{d_j}(\theta_j,\theta_{j+1})\ge0
$$

on every path from zero to $\pi$, for **arbitrary** $d_j\in[-1,1]$. Indeed one can use the glued probability law and conditionally draw the original edge cell given its two angles. An individual residual can be negative, which is why a path argument is needed.

## 4. Only a jump across both tails can need compensation

We call $[0,t]$ and $[\pi-t,\pi]$ the tails. First observe

$$
H_d^2-p_d^2=(d-D)^2\tau^2(x^2-\tau^2)/H^2 .
$$

Thus $p_d\ge H_d\ge x$ on the tails and $p_d\le H_d\le x$ in the middle. In particular $k_d\le0$. Also $p_d\ge0$ for $d\ge0$, and $p_d\ge d x$ for $d<0$ because $D(x^2-\tau^2)/H\le x$. On a backward step $a\ge b$ this gives $R_d\ge0$, using $`\ell_d(a,b)\ge |d|\,|\cos a-\cos b|`$ by Cauchy–Schwarz and $(1-\cos a\cos b)^2=(\cos a-\cos b)^2+\sin^2a\sin^2b$.

For a forward step that meets at most one tail, replacing $p_d$ by $H_d$ in both integrals defining the residual can only decrease it. Indeed the full excess on the initial tail offsets the excess on any one partial tail by symmetry. By reflection assume $a\ge t$. At fixed $a$, the resulting expression as a function of $b\in[a,\pi]$ is nonnegative.

* At $b=a$ this follows from $\ell_d\ge0$ and $H_d\ge\sin u$ on the initial tail.
* At $b=\pi$ the derivative with respect to $a$ is $H_d(a)-\sin a$ so the minimum on $[t,\pi]$ occurs at $a=\pi-t$ and is zero.
* At a stationary interior $b$, $\partial_b\ell_d=H_d(b)>0$. The identity $(\partial_b\ell_d)^2-H_d(b)^2=v^2\cos^2 t-K(a,b)^2$ gives $K=\pm v\cos t$. At the negative root $`a<\pi/2<b`$, so $\partial_bK<0$ and the derivative of the residual crosses from positive to negative. This is a local maximum. The positive root gives zero by the forward identity in section 3.

Here and below the cases $|d|=1$ follow by continuity when needed. In particular the change from $p_d$ to $H_d$ is controlled by $\int_0^t(p_d-H_d)-\int_a^b(p_d-H_d)\ge0$ when the edge meets at most one tail. Thus only edges $(a,\pi-b)$ with $a,b\in[0,t]$ need further attention.

## 5. Paying for a jump using its neighbours

For $a\in[0,t]$ let $P(a)=R_1(0,a)=\int_a^t(p_1-\sin u)du$. Every edge ending at $a$ has $R_d(y,a)\ge P(a)$. To see this, the derivative in $y$ is

$$
\sin y\cos a-v\cos y\sin a+p_d(y).
$$

For $x=\sin y\le\tau$, use $p_d\ge H_d\ge v\tau$. For $x\ge\tau$, Cauchy–Schwarz shows that it suffices to check

$$
(x\cos t+\tau^2/H)^2\ge(1-x^2)\tau^2+D^2(x^2-\tau^2)^2/H^2 .
$$

This follows by expansion and $H^2\ge D^2(x^2-\tau^2)$. Thus the minimum is at $y=0$, where $R_d(0,a)=\int_a^t(p_d-\sin u)du\ge P(a)$. Reflection gives the analogous bound for each edge starting at $\pi-b$.

A backward edge from the right tail to the left can have to pay both neighbours. In the middle interval, $p_d\ge\tau^2/H$ for $d\ge0$, and $p_d-d\sin u\ge\tau^2/H$ for $d<0$. The backward argument therefore leaves at least $(\pi-2t)\tau^2$ in addition to $-k_d$. On the tail $p_1\le\tau$, by squaring or convexity of the resulting quadratic in $x^2$ and checking the endpoints. Thus $P(a)+P(b)\le 2\tau t\le(2\pi/3)\tau^2$, using $t\le\pi/6$ and $t/\sin t\le\pi/3$ there. This covers both charges.

### The jump inequality

Write $g(u)=D(\sin^2u-\tau^2)/H(u)$, the coefficient of $d$ in $p_d$. For $a,b\le t$ let

$$
G=\int_a^{\pi-b}g-\int_0^t g,\qquad
B=\int_0^t(p_1-\sin u)du+\int_t^{\pi-t}(\sin u-p_1)du .
$$

By substitution,

$$
P(a)+R_d(a,\pi-b)+P(b)=
B+(1-\cos a)(1-\cos b)+(1-d)G-v\sin a\sin b .
$$

We will show $B\ge(1-D)^2\tau^2$ and $G\ge0.70D$. These bounds suffice because

$$
\frac{B^2+2BG}{\tau^4}
\ \ge\ (1-D)^4+\frac{1.4D}{0.30(1+D)^2}\ \ge\ 1.
$$

The last inequality uses $(1+D)(2-D)\le9/4$ and $(1+D)[1+(1-D)^2]\le2$. Hence $B+G\ge\sqrt{G^2+\tau^4}\ge dG+v\sin a\sin b$.

For $G$, the smallest integral includes both tails in full since $g\le0$ there. Put $h=\log\cot(t/2)$. Bounding $H\le\sin u$ in the middle and $H\ge V\tau$ in the tails gives

$$
G\ge D(2\cos t-2\tau^2 h-t\tau/V)\ge0.70D .
$$

Indeed $\tau^2h$ increases up to $t=\pi/6$ by differentiation, so it is at most $\log(2+\sqrt3)/4$. Also $\tau/V\le\sqrt{0.30}$.

For $B$, the identity
$$
x^2H^2-[D x^2+(1-D)\tau^2]^2=(1-D)^2\tau^2(x^2-\tau^2)
$$
bounds $|x-p_1|$ below by $(1-D)^2\tau^2|x^2-\tau^2|/[2\max(x,\tau)^3]$. Integrate the tail with $du\ge dx$ and the middle using the integrals of $\csc u$ and $\csc^3u$. This yields

$$
B\ge(1-D)^2\tau^2\left[\tfrac13+(1-\tau^2/2)h-\tfrac12\cos t\right].
$$

The bracket decreases up to $t=\pi/6$ (its derivative is $`-\tau\cos t\,h-1/\tau+\tau`$), where it exceeds one.

If the jump is the very first edge, $a=0$ and the incoming charge is unavailable. Then $G\ge0$ implies $R_d(0,\pi-b)\ge R_1(0,\pi-b)$. Adding just $P(b)$ gives $\int_t^{\pi-t}(\sin u-p_1)du\ge0$. The last edge is the reflection of this case. Consecutive forward jumps are impossible, and any twice-used neighbour is a backward edge already covered above. This proves nonnegativity along the whole path and establishes the dimension-independent bound. At $D=1$ the ordinary triangle inequality conditioned on the outside guess gives $C\ge1$, attained by one reversal.

## 6. Why mixing cannot improve the bound

The previous argument gives a supporting line at every $D<1$. Keeping $t$ and $p_d$ from that proof fixed but changing the actual outside distinguishability to $D'$ gives $2C\ge Lk_{D'}+\int_0^\pi p_{D'}$. Equality at the original $D$ proves convexity. The following derivative check gives strictness independently of the probability-flow proof.

For $L\ge6$ put $q=V\sin t$. Use $J[f]=\int_0^\pi f-L\int_0^t f$ and

$$
W(q,D)=L(1-\cos t)+J[H],\quad
H(u)=\sqrt{q^2+D^2\sin^2u},\quad t=\arcsin(q/V).
$$

Then $W=2c_L$ at the root. Boundary derivatives cancel since $H(t)=\sin t$, so $W_q=qJ[1/H]=0$ there and $W_D=D J[\sin^2 u/H]$. The root equation decreases strictly with $q$ with strictly negative derivative by section 3, hence $W_{qq}<0$. Define $K_2=J[\sin^2u/H^3]>0$. Indeed the weight $1/H$ balances the two integrals and $\sin^2u/H^2$ increases strictly toward the midpoint, making its weighted average on the whole interval larger than on the initial tail.

Using $J[1/H]=0$, the Hessian in $(q,D)$ at the root is

$$
K_2\binom{D}{-q}(D,-q)
-\frac{L}{\cos t}\binom{1}{D\tau/V}(1,D\tau/V).
$$

The two generating vectors are linearly independent, giving strictly negative determinant. Therefore $2c_L''=\det(\nabla^2 W)/W_{qq}>0$. The first derivative vanishes at zero. For four edges these properties follow by direct differentiation. Endpoints extend continuously by the minimum of a continuous function over a compact angle cube. Thus the optimum increases strictly and a public mixture of genuinely different outside advantages costs strictly more than the optimum at their mean.

## 7. What this result leaves open

* **The same outside information can coexist with a worse device.** Let the first branch carry one product state with mass $1/2$ and the second a maximally entangled state of rank two with mass $1/2$. Keep $E$ trivial. The three nonzero Schmidt weights are $1/2,1/4,1/4$. The physical labels are perfectly copied and $D=0$. For $L=4$ the optimum score with that fixed endpoint is $(\sqrt{17}+1)/2$, below $2\sqrt2$. Indeed two Alice projective settings split into blocks of size at most two by diagonalizing the second projector compressed to the first. On the occupied three-dimensional support the plus space is one dimensional, so only one block can mix the labels, coupling weights $1/2,1/4$. Compression to this support gives binary effects whose extrema are projections. Revealing the block to Bob can only help, and he can actually identify it since the minus Schmidt weights coincide. The four-edge formula gives $\sqrt{17}/2$ from the mixed block and the deterministic remainder contributes $1/2$.
* **Testing the wrong register can conceal a perfect outside copy.** Suppose the nominal bit is copied to the environment, while a fresh Bell pair supplies all the recorded outputs, including the endpoint. The observed chain achieves $c_L(0)$ yet the nominal bit is perfectly identifiable. This changes which bit is read. A physical link to the reference record is essential.
* **Imperfect copying.** If the two projective label reads would disagree with probability $\epsilon<1$, project the global pure state onto their matching subspace and normalize. Its trace distance from the original is $\sqrt\epsilon$. Any fixed event probability changes by at most this amount, and the optimal guessing probability changes by at most this amount as well. Thus the original table obeys $C\ge c_L(\max(0,D-2\sqrt\epsilon))-L\sqrt\epsilon$. This is an elementary stability bound, possibly loose. It requires that both test settings refer to the same state and actual apparatus.

This proof uses finite-dimensional quantum mechanics. It does not establish an analogous statement for arbitrary no-signalling tables, or derive the physical presence of a second accessible label. The previous literature on chained inequalities and conditional guessing supplies important context, including [Colbeck and Renner, supplement S.15–17](https://arxiv.org/pdf/1005.5173), [Portmann, Branciard and Gisin](https://arxiv.org/pdf/1204.2982) and [the four-edge guessing bound](https://arxiv.org/abs/1009.1567). No priority claim. The calculations are synthetic checks of the paper argument and await external review.
