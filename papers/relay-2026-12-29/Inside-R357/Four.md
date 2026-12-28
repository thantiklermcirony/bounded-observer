# Four probabilities that a larger hidden room cannot always explain

**R357 · A test for one repeatable coherent step in any dimension**

[Clock identification](Ticks.md) · [Three waiting lengths](Three.md) · [Formal projection](Gram.lean) · [Formal bound](Echo.lean) · [Numerical and exact checks](four.py) · [Output](four.txt) · [Trial design](Test.md)

Three return measurements can look exactly like the work of an unreliable clock and exactly like the work of a perfectly regular clock in a larger room. A single sign change at the launch point separates the explanations in the example below. There is no need to know how many hidden sites the larger room contains.

**The physical distinction is in the launch and the intervention.** The regular model has one pure launch ray, a detector testing exactly that same ray, a sign switch reflecting that ray and the same unitary at every step. If the apparatus can keep an untested clock record even when the detector says yes, the detector is generally a higher-rank projector on the full space. The test below does not exclude that model. This distinction is how a fully reversible [finite apparatus](Finite.md) can produce the effect.

## 1. Four numbers

Take a unit vector $v$, a fixed unitary $U$ and $P=|v\rangle\langle v|$. Allow arbitrary extra dimensions, including an infinite exterior space. In separate runs measure

$$
p_j=|\langle v,U^jv\rangle|^2\quad(j=1,2,3),\qquad
e=|\langle v,U(I-2P)Uv\rangle|^2.
$$

The only intervention is the reversal of the sign at the root after the first step of the fourth run. Define

$$
L=1-p_1,\qquad
\delta=L^2+p_1^2-(p_2+e)/2,\qquad
D=L(1-p_3)-(p_1-p_2)^2.
$$

**Every such system satisfies**

$$
\delta\ge0,\qquad 0\le D\le4\delta .
$$

The constant four cannot be reduced uniformly. Below we give a stronger test that is necessary and sufficient and answers how many dimensions are needed. With a fair random choice of applying or omitting the sign, the return probability is $(p_2+e)/2$. This averaging removes the interference between return and nonreturn at the first step. Thus $\delta$ measures the shortfall of this return from the value obtained with perfect alignment outside the launch.

## 2. A separation for every fluctuating two-phase clock

Suppose instead the launch overlaps exactly two eigenphases of a microscopic unitary with weights $p,1-p$, where $`0<p<1`$. In each interval an independent choice of duration makes the relative phase random with mean $w=a+it$. Its distribution may have more than two possible delays. Let $h=2p(1-p)$. Returns without switches obey

$$
p_k=1-h(1-\Re w^k).
$$

In the two-dimensional active space the direction orthogonal to the launch is unique. Dephasing at the midpoint of a two-step run therefore leaves only two possible populations. The second interval is independent of the first, and its transition probabilities are those of a mixture of two-by-two unitaries. Return from the other site has probability $1-p_1$. Hence $(p_2+e)/2=p_1^2+L^2$ and $\delta=0$.

Nevertheless direct substitution gives

$$
D=h^2(1-a^2-t^2)(1-a+t^2).
$$

This is strictly positive whenever $|w|<1$. Thus **every nonconstant random relative phase in this independent two-phase model violates the regular rank-one bound**, regardless of the number of extra dimensions offered to the regular model. Other causes of lost coherence, an imperfect phase switch, higher-rank detection, variable motion or correlated noise can also defeat that bound. A violation diagnoses a failed set of assumptions. It does not by itself identify the clock.

For a balanced launch and one or two microscopic ticks with double probability $1/4$ and single-tick gap cosine $-4/5$, we obtain

$$
(p_1,p_2,p_3,e)=(0.235,\ 0.6184,\ 0.460621,\ 0.6625),\qquad D=0.265629375.
$$

These are exact decimals. [The trial design](Test.md) addresses sampling. None of these numbers came from a measurement.

## 3. An exact test for any table of four answers

Take inputs in $[0,1]$. If $p_1=1$ then the launch is an eigenray and the other three numbers must also equal one. This is realized in dimension one. Otherwise put $p=p_1$, $a=\sqrt p$ and choose a global phase of $U$ to make its first amplitude $a$. The zero case needs no phase choice. Write $b=\langle v,U^2v\rangle$ and $c=\langle v,U^3v\rangle$. The echo amplitude is $b-2p$. Set $B=b-p$ and $s=(p_2+e)/2-p^2$.

The first test is

$$
0\le s\le L^2,\qquad (p_2-e)^2\le16p^2s.
$$

Indeed $s=|B|^2$, $p_2-e=4p\Re B$, and $|B|\le L$ by projecting the first and third vectors off the middle one in the triple $v,Uv,U^2v$. Conversely choose any $B$ with that length and real part, taking any phase when $p=0$ and $p_2=e$. Then $b=p+B$ gives the exact required probabilities.

The last test is an interval. Put

$$
r=\delta/L,\qquad C=a(p+2B-B^2/L),\qquad
m=|C|=\sqrt{(1-r)^2-(p-p_2)^2/L}.
$$

The right side is real under the first test. The full criterion is

$$
\boxed{\quad\max(0,m-r)\le\sqrt{p_3}\le m+r.\quad}
$$

It is independent of any choice made for $B$. If the tests pass, the **minimum dimension** is two when $r=0$. When $r>0$ it is three if $\sqrt{p_3}\ge |m-r|$ and four otherwise. Enlarging the room further permits no new four-number tables.

**Proof.** Form the four vectors $v_j=U^jv$ with inner product conjugate-linear in its first argument. The middle pair has Gram matrix $G$ with unit diagonal and off-diagonal $a$, of determinant $L>0$. Project $v_0,v_3$ off that pair. Each residual has squared norm

$$
1-(a,b)G^{-1}(a,\bar b)^\mathsf T
=L-|B|^2/L=r .
$$

For $v_3$ the same expression follows by reversal and conjugation. The inner product of the projected parts is

$$
(a,b)G^{-1}(b,a)^\mathsf T=C.
$$

Thus the residual inner product is $c-C$ and $|c-C|\le r$. Conversely for any $c$ in this disk, two residuals of squared norm $r$ and inner product $c-C$ exist in at most two extra directions. This constructs all four vectors with their prescribed translation-invariant Gram matrix. Sending the first three vectors to the last three preserves that Gram matrix. It defines an isometry on their span even when they are dependent, and extends by orthonormal completion to a unitary on the span of all four. The disk gives precisely the displayed interval of magnitudes. A point on its boundary uses one additional residual direction when $r>0$, an interior point two. The possible boundary magnitudes range from $|m-r|$ to $m+r$, proving the dimension claim.

To check the expression for $m$, expand

$$
L^2|C|^2+L(p-p_2)^2=(L-\delta)^2 .
$$

The [formal algebra](Echo.lean) verifies this identity. Since $|c-C|\le r$, the two real vectors $(\Re c,\Im c,(p-p_2)/\sqrt L)$ and $(\Re C,\Im C,(p-p_2)/\sqrt L)$ are within distance $r$. The second has norm $1-r$. The first therefore has norm between $\max(0,1-2r)$ and one. Its squared norm is $1-D/L$. Consequently

$$
0\le D\le L[1-\max(0,1-2r)^2]\le4\delta.
$$

For sharpness choose $p=p_2=1/4$, and take $b$ of modulus $1/2$ with phase tending to $\pi$ but different from it. Then $|B|\to3/4=L$ from below, $r\downarrow0$, $m=1-r$. Choose the boundary amplitude of magnitude $1-2r$ for small $r>0$. The construction realizes these data with $D/\delta=4(1-r)$.

## 4. The extra reading is doing real work

Keep the first three probabilities from Section 2 but drop the fourth. Choose $b=\sqrt{0.6184}$ positive. Now $r$ lies between 0.367 and 0.369 and $m$ between 0.454 and 0.457 by direct squaring. The required $\sqrt{0.460621}$ lies strictly between $|m-r|$ and $m+r$. A point on the boundary realizes **exactly the first three answers with a three-dimensional unitary**. The echo it predicts is about 0.10010. The fluctuating two-phase model predicts 0.66250. The inequality rules out every choice of dimension and phases for a regular rank-one model of all four answers.

The first three readings identify a system parameter and a clock parameter under the [two-phase promise](Three.md). They do not establish that promise against a coherent extra level. The switched reading addresses that competitor. More general alternatives with hidden records survive. In particular a model that records its random choices reversibly has a rank-one **visible site** tensored with untested memory, so the total return subspace can be large.

[Gram](Gram.lean) and [Echo](Echo.lean) prove the necessary projection bound and $0\le D\le4\delta$ for a linear isometry in the real first-amplitude convention with $L>0$. They also check the exact numerical violation and the scalar separation formula. [Compare](Compare.lean) removes the phase restriction and joins the four-probability obstruction directly to the contracted-mode predictions, including the independent one-or-two-tick formula. The independence mechanism, sufficiency construction, minimum dimension and sharpness argument are written here. The earlier [phase-controlled return study](../Inside-R349/Port.md) addresses identification of a fixed step with an oriented phase available. This test needs only a single sign.


[One hidden bit](Bit.md) shows that rank two at the detector suffices to reproduce the four numbers. Two follow-up settings test the mechanism used there.
