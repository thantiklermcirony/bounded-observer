# How much does changing the launch change the answer?

**R578 · A route from two repeated observations to common pulse gain**  
[Calculation](recall.py) · [Output](recall.txt)

Perform the same random motion twice. Before the second trial, first scramble the initial state by an independent motion. If the two signed return amplitudes remain sufficiently correlated, either the motion uses a particularly small algebra or the apparatus contains an additional persistent structure. The cutoff is one half in the limit of complete scrambling. A finite experiment needs a correction.

This comparison replaces the global gain calibration in the R577 sign argument in a different setting. It starts with finite reversible operations. No generator, input ruler, uniform initial mixture, number of hidden states or speed condition is specified. The conclusion concerns the algebra of available actions. Relating this algebra to motion in physical space is a further question.

## 1. Access and result

Take a finite list of orthogonal actions with a positive distribution closed under inverses with equal weights. Give the identity at least half the probability, or more generally impose the positive-channel condition below. A finite-dimensional complex quantum system with unitary pulses fits by taking real inner products $`u\cdot v=\mathrm{Re}\,\langle u,v\rangle`$. Use the real span $H$ of the states reachable from one unit launch $g$ by words in the pulses. Write $r=\dim_{\mathbb R}H$. All conclusions refer to this space. Assume a measured order difference, so some two words fail to commute on $H$. For instance their two ordered outputs can differ on $g$.

Use two independent words $U,V$ of $n$ steps each. For the **same** $U$ in the two readings define

$$
 a=g\cdot Ug,\qquad b=Vg\cdot UVg,\qquad p_n=\mathbb E[a^2],\qquad q_n=\mathbb E[ab].
$$

The experiment needs signed real interference against an unchanged arm and a consistent lift of phases. On a given word, two independent readings with outcomes $\pm1$ and mean $a$ give a product estimating $a^2$. A product on fresh launches with respective means $a,b$ estimates $ab$. The word must be repeatable. No preparation of an arbitrary hidden state is required.

Choose $`0<t<1`$ and set $\eta=t^n$. If

$$
 \boxed{\quad q_n>\eta+(1-\eta)p_n/2,\quad}
$$

then at least one of the following holds.

1. **Quaternion motion.** $r=4$. The real linear span of the actions consists of multiplication by quaternions on one quaternion coordinate. For every real combination $K$ and every $z\in H$,
   $$
      \|Kz\|^2=\|Kg\|^2\|z\|^2 .
   $$
   The combinations skew under transpose form exactly three independent directions.
2. **An additional exact record.** A nonscalar real symmetric matrix on $H$ is preserved by every pulse. Its spectral projections give an invariant splitting.
3. **An additional slow correlation.** The scramble on real matrices has a nonstationary eigencomponent with eigenvalue above $t$. The measured test vectors give this band total weight at least
   $$
    w\ge\frac{q_n-\eta-(1-\eta)p_n/2}{1-\eta}.
   $$

The third case can be a skew matrix. It need not be a directly readable yes-or-no record. A relaxation bound on all nonstationary correlations together with absence of a nonscalar symmetric invariant rules out cases 2 and 3. A relaxation bound measured only on the launch population is insufficient.

For simultaneous lower and upper bounds on $q_n,p_n$ use the lower bound for $q_n$ and upper bound for $p_n$. For example independent bounded products give both required one-sided bounds with radius $\sqrt{2\log(2/\alpha)/N}$ from $N$ trials per score by Hoeffding and a union bound. Trial length, interference error, preparation and phase control are separate resources.

## 2. The algebra behind the gap

Define $`D(Z)=\mathbb E_s\,s Zs^\top`$ for a single pulse $s$. Use the real Hilbert–Schmidt inner product on matrices. Inverse pairing gives a self-adjoint contraction. A half chance of idling makes $D$ positive semidefinite, the only spectral condition used. All fixed matrices form the commutant $F$ of the actions, since

```math
 \mathbb E_s\|sZ-Zs\|_{\rm HS}^2=2\langle Z,(I-D)Z\rangle_{\rm HS}.
```

Suppose case 2 fails. Every symmetric part of a matrix in $F$ is scalar and $R^\top R$ is scalar for every $R\in F$. Thus a nonzero member is a scalar multiple of an orthogonal operator and is invertible in $F$. This is the elementary real Schur argument. The following dimension calculation is the associative division-algebra case of the familiar [normed algebra classification](https://math.ucr.edu/home/baez/octonions/node2.html). Here is its short proof.

Use the normalized inner product $\mathrm{tr}(R^\top S)/r$. The orthogonal complement of $I$ in $F$ consists of skew matrices. Each unit skew member squares to $-I$. Perpendicular skew members anticommute by polarization. Two perpendicular unit members $i,j$ generate a third $k=ij$, skew, unit and perpendicular to both by transposition and cyclic trace. Any further perpendicular member would anticommute with $k$ but commute with $ij$, impossible by invertibility. Hence $f=\dim_{\mathbb R}F$ is 1, 2 or 4.

For every unit $v$, the map $R\mapsto Rv$ is isometric in this normalization. Its image is invariant under $F$ and so is the orthogonal complement because $F$ is closed under transpose. Repeating gives $r=mf$ for a positive integer $m$. If $m=1$, identify $H$ with $F$ by $R\mapsto Rg$. Each pulse commutes with $F$ and therefore acts by right multiplication with its value at the identity. The real span of the pulse words then supplies every right multiplier because $g$ is cyclic by construction. If $f=1,2$ the algebra would be commutative. Thus the order difference selects $f=4$. The norm identity and the three skew directions follow. This proves case 1.

The gain statement also holds on the complex span of the orbit when starting with complex unitaries. For each real word combination $K$, its real transpose on $H$ equals the restriction of the complex adjoint, since inverse words preserve $H$. Thus $K^\dagger K$ is scalar on $H$ and hence on its complex span. Writing the three skew combinations as $J(u)$, the Hermitian pencil $L(u)=-iJ(u)$ satisfies $`L(u)^2=\|L(u)g\|^2 I`$. This obtains the calibrated inequality as an equality. The complex dimension need not be four because the real frame need not remain independent over the complex numbers. The additional zero complex means of the three Hermitian axes suffice for complex orthogonality of the four launch vectors by quaternion multiplication. Only with that further condition does the full four-mode Bell representation follow.

### When do all three controls become available?

Suppose the **same** closed action group on the reachable space also arises as the closure of products of reversible one-parameter pulse families. This is a substantive control hypothesis. It can hold if the finite list used for the scramble generates a dense subgroup of the physically allowed motions. Then in the quaternion alternative there are exactly three independent generators attainable in the ideal limit of pulse sequences.

Indeed the derivative at identity of each continuous exponential lies in the real span of the actions, which is closed in finite dimensions, and is skew. At least two derivatives $A,B$ are independent and noncommuting, since otherwise all the pulse families would commute. Their bracket $AB-BA$ is nonzero and perpendicular to each under normalized trace by cyclicity. The commutator sequence $e^{hA}e^{hB}e^{-hA}e^{-hB}=I+h^2[A,B]+O(h^3)$ repeated $N$ times with $h=\sqrt{\tau/N}$ converges to $e^{\tau[A,B]}$ for $\tau>0$. Reverse the order for the other sign. Products of short pulses similarly approximate the exponential of any real sum, by expanding each product through first order before taking powers. These three skew generators span the full skew part. This concerns controllability with unbounded sequence length. It specifies neither a finite cost nor the dimension of the original panel of knobs. The finite eight-element quaternion group itself supplies a counterexample if continuous access is omitted.

## 3. How two return scores detect $m$

Let $P=gg^\top$, $M=D^n(P)=\mathbb E_V[Vg(Vg)^\top]$ and use unnormalized Hilbert–Schmidt inner products below. Then

$$
 p_n=\langle P,D^nP\rangle,\qquad
 q_n=\mathbb E_{v=Vg}\langle gv^\top,D^n(gv^\top)\rangle .
$$

In the second equation the two factors of each term are exactly $a,b$. These formulas require only the real overlap. Each test matrix $gv^\top$ has squared norm one.

Let $R_1,\dots,R_f$ be a normalized orthogonal basis of $F$ with the section 2 normalization. The average squared projection of $gv^\top$ onto $F$ is

```math
 w_0=\frac1r\sum_{j=1}^f (R_j^\top g)^\top M(R_j^\top g)
     \le \frac fr\, p_n .
```

Indeed put $P_j=R_j^\top P R_j$. Conjugation by $R_j$ commutes with $D$, hence $\langle P_j,D^n P_j\rangle=p_n$. Cauchy–Schwarz for the positive form $D^n$ gives $\langle P_j,D^nP\rangle\le p_n$. No mixing estimate has entered.

Let $w$ be the average squared projection of the same test matrices onto eigenvalues in $(t,1)$. Then

$$
 q_n\le w_0+w+\eta(1-w_0-w).
$$

If $m\ge2$, the previous bound gives $w_0\le p_n/2$, which proves case 3 and its weight. For a suitable $v$ let $Z$ be the projection of $gv^\top$ onto that band with squared norm at least $w$. It obeys $`\langle gv^\top,Z\rangle=\|Z\|_{\rm HS}^2`$ and

```math
 \mathbb E_s\|sZ-Zs\|_{\rm HS}^2\le 2(1-t)\|Z\|_{\rm HS}^2,\qquad
 \langle Z,D^\ell Z\rangle\ge t^\ell\|Z\|_{\rm HS}^2 .
```

At infinite word length $D^n$ converges to the fixed projection. When case 2 fails, $M$ converges to $I/r$ since it is symmetric with trace one. Consequently

$$
 p_\infty=1/r,\qquad q_\infty=f/r^2,\qquad q_\infty/p_\infty=1/m .
$$

This explains the gap. The limit ratio can equal one or be at most one half. For quaternion motion the stronger identity $a=b$ holds word by word. Right multiplication by a given quaternion has the same real diagonal expectation on every unit vector. An observed spread $\mathbb E[(a-b)^2]>0$ therefore rules out the exact quaternion alternative even at finite time. Phase drift and sampling fluctuations have to be excluded before applying that test.

## 4. A genuinely misleading short experiment

Use two real quaternion coordinates and launch in the first. On each tick independently left-multiply each coordinate by a uniformly random member of $`\{\pm1,\pm i,\pm j,\pm k\}`$ and then exchange the two blocks with probability $\epsilon\in(0,1/2]$. The independent random signs kill off-diagonal matrices in the channel. Inside each block averaging projects onto the right quaternion algebra. Exchange mixes the two resulting blocks. Thus the channel is positive with fixed algebra the common right quaternion, with four more eigenvalues $1-2\epsilon$, and all remaining eigenvalues zero. In particular there is no nontrivial fixed symmetric record.

Set $h=(1-2\epsilon)^n$. A word ends in its starting block with probability $(1+h)/2$. Conditional on this event each left multiplier is uniform, and the real part has variance $1/4$. In the cross score the re-prepared launch must also occupy the first block to correlate the two means. Thus

$$
 p_n=(1+h)/8,\qquad q_n=(1+h)^2/16,\qquad q_n/p_n=(1+h)/2.
$$

For $\epsilon=1/2$ the ratio equals exactly one half, proving the limiting cutoff is sharp. At $\epsilon=0.001$ and $n=20$ the ratio is about 0.9804 despite the eight-dimensional orbit. The block difference is the nearly preserved record. At zero exchange with an initial launch in just one block, the reachable space changes, so this limit cannot be interchanged with the infinite-time inference.

[The script](recall.py) also tests the real, complex and quaternion finite examples, the gain identity, direct channel powers and the finite bounds on random inverse-paired distributions. The decision is conditional on the operations and tested phase convention. With only a finite collection of reversible actions, the quaternionic real span need not describe an available continuous motion. A claim about physical directions requires evidence that those combinations are realisable as generators and that their labels exhaust motion. This result states what persistent information or restricted algebra can account for the observed correlation. It does not by itself identify either with a spatial dimension.
