# What a quantum record can do before anyone reads it

**Daniel John Murray · Bounded Observer R528 · Research draft**  
[Calculations and rational certificates](pure.py) · [Expected output](pure.txt)

A quantum memory can outperform **every** procedure that first reads the memory into a classical message and then uses that message to control a separate instrument. Even so, for conditionally independent memories, the sharp universal error bound for classical records in R527 survives unchanged. This paper proves both claims in the six-edge experiment. No experimental data enter these claims.

## 1. The contract

Let the preparation bit $F$ choose $|00\rangle$ with probability $1-p$ or $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$ with probability $p$. Each reader gets one qubit, plus an auxiliary memory. Given the bit, the memories are in the product state $\rho_F^A\otimes\rho_F^B$, independent of the signal. Each memory may be mixed and of any finite dimension. An accessible common label may also be included by conditioning on it throughout, provided the product condition then holds. A hidden common cause that still correlates the two memories at fixed bit and label falls outside this proof.

For each fresh preparation, choose one uniformly random edge of the cycle $A_0,B_0,A_1,B_1,A_2,B_2,A_0$, independently of everything prepared. Each reader sees only their own question and performs any local binary measurement on memory and qubit, without communication or postselection. The population score $Y$ is the sum of the six sign correlations with the closing edge negated. Equivalent sign conventions preserve the score. The win probability is $1/2+Y/12$.

Define $e$ as one reader's minimum probability of guessing $F$ incorrectly using just their own memory before any question, with the signal unavailable. Let

```math
J(p)=4(1-p)+3\sqrt3\,p,\qquad
\gamma=4+3\sqrt3-2G(1/2)=0.21867358\ldots
```

Here $G$ is the optimum with one informed reader and the other entirely blind to $F$ before receiving the signal, derived below.

**Theorem.** For each reader separately, $J(p)-Y\ge\gamma e$. The constant is sharp. The claim covers strategies that never read the memory separately. At zero deficit, the two preparation states of each local memory with nonzero prior have orthogonal supports.

Fix Bob as the reader of interest. Give Alice $F$ to obtain an upper bound. Since the memories are conditionally independent, her other apparatus reduces to local binary qubit measurements conditional on $F$. The result for Alice follows by reversing the cycle and moving its sign reversal.

## 2. Reducing the optimization

By flipping alternating signs, the objective can be written as a sum of three correlations pairing Bob's settings with $A_0-A_1,A_0-A_2,A_1-A_2$, respectively. Each pair of settings in this expression denotes its contribution to the sum, so no simultaneous measurements are needed. In the product branch Alice can choose deterministic signs as the objective is affine in each response. The nonzero coefficient lists reduce to $(2,2,0)$ by relabelling and sign changes, with the Bell settings relabelled accordingly. The all-zero list is dominated by maximizing the product term for fixed Bob. In the Bell branch one may take Alice's measurements extreme, hence either constant or unit Pauli spins. A constant caps that branch at four by cutting the cycle there. The disagreement probabilities along the path between opposite constants sum to at least one. Such a strategy scores at most four overall.

With Bob blind, the same extreme-point reduction on his side gives a triangle of unit spin directions. When Alice knows $F$ her Bell contribution can reach its perimeter by aligning with the three differences after transposition. Her product contribution is twice the range of their vertical coordinates. For longest chord $2\sin\theta$ with $0\le\theta\le\pi/2$ these are at most $2\sin\theta+4\cos(\theta/2)$ and $4\sin\theta$, respectively. The midpoint has norm $\cos\theta$, so the squared lengths of the other sides sum to at most $4+4\cos\theta$. Use Cauchy–Schwarz. Both bounds are attained by orienting the long chord vertically and putting the third point opposite its midpoint at the optimum. Thus

$$
G(p)=\max_\theta [2(2-p)\sin\theta+4p\cos(\theta/2)].
$$

The maximizing $u=\sin(\theta/2)$ has $(2-p)(1-2u^2)=pu$ and lies in $[1/2,1/\sqrt2]$. This gives $G(0)=4,G(1)=3\sqrt3$ and proves sharpness at $p=1/2$ with Alice informed and Bob blind. Since $G$ is convex, $J(p)-G(p)\ge\gamma\min(p,1-p)$ by the two chords connecting its endpoints to its value at one half. Constant strategies respect the theorem since $e\le p$.

### Pure quantum memory

Suppose Bob receives $|f_j\rangle$ given $F=j$, and put $t=|\langle f_0|f_1\rangle|^2$. Take $`0<p<1`$ as the endpoints are immediate. Write $a,b,c$ for Alice's three Bell spins, $v_1=a-b,v_2=a-c$, $`b_i=\|v_i\|/2`$ and $h_i=z\cdot v_i/2$, with $z$ the direction of $|0\rangle$. Define $r=(1-p)/p$. For each of the first two terms Bob maximizes the expectation against the Hermitian coefficient

$$
H_i=2r|0,f_0\rangle\langle0,f_0|
 +\tfrac12(v_i\cdot\sigma)^T\otimes|f_1\rangle\langle f_1|
$$

in units of $p$. Choosing its matrix sign attains $`\|H_i\|_1=2r+2x_i`$, where $-x_i$ is its only possible negative eigenvalue and $x_i=0$ when none exists. The rank-one positive term ensures $0\le x_i\le b_i$. The third coefficient has norm $`\|b-c\|`$ in the same units. Therefore the exact optimum is the maximum over three unit directions of

```math
4(1-p)+p[2x_1+2x_2+\|b-c\|]. \tag{1}
```

Indeed the available blind strategy attains at least four. The negative eigenvalue is obtained from the largest nonnegative root of

$$
(b_i^2-x_i^2)(x_i+2r)=2rt(b_i^2-h_i x_i). \tag{2}
$$

When $b_i=0$ set $x_i=0$. To check the cubic, diagonalize the spin term on its support. The squared overlaps of $|0,f_0\rangle$ with its two eigenvectors are $t(1\pm h_i/b_i)/2$. Its remaining squared norm is $1-t$. The determinant on those three directions after adding $xI$ is $(x+2r)(x^2-b_i^2)+2rt(b_i^2-h_i x)$. Unused dimensions contribute zeros.

One may reduce (1) to three angles in a single vertical plane. Move the affine plane of the three points through the centre and rescale its circle to the unit circle. The original differences are then the new ones times a common factor in $[0,1]$. The objective is convex in this factor by the trace norm, and its value at zero is only $4(1-p)$. Next move the projection of $z$ on the plane to its boundary while increasing both $h_i$ weakly, along a common nonnegative direction for both dot products. Such a direction exists even for opposite vectors. At fixed $b_i$ increasing $h_i$ increases the largest nonnegative root weakly since it lowers the determinant at every $x\ge0$. The degenerate case of three identical points contributes only $4(1-p)$. This reduction assumes no symmetry between the sides.

## 3. Linear error certificate for pure memories

The optimal error for discriminating two states with weighted densities $A,B$ is $`(1-\|A-B\|_1)/2`$ for unit total weight. To see this, choose the positive eigenspace of $A-B$ to guess the first state, maximizing the gain over always guessing the second. In the pure case, diagonalizing the two-dimensional difference gives

$$
e=\frac{1-\sqrt{1-4p(1-p)t}}2,\quad
\alpha=e/p,\quad 0\le\alpha\le\min(1,r),\quad rt=\alpha(1+r-\alpha).
$$

We will show $`S=2x_1+2x_2+\|b-c\|\le3\sqrt3-\gamma\alpha`$. From (2),

$$
b_i^2-x_i^2=\frac{\alpha(1+r-\alpha)}{r+x_i/2}(b_i^2-h_i x_i).
\tag{3}
$$

The last factor is nonnegative. The fraction as a function of $r\ge\alpha$ is monotone or constant. For $\alpha>0$ its infimum is $\min(\alpha,\alpha/(\alpha+x_i/2))$. The case $\alpha=0$ follows from the ordinary triangle perimeter bound.

Write $d=(b+c)/2$, $n=(b-c)/2$, and $`s=\|d\|`$. Thus $d\perp n$, $`\|n\|=\sqrt{1-s^2}`$ and

$$
\sum_i b_i^2=1-a\cdot d\le1+s,\qquad
\sum_i h_i=z\cdot(a-d)\le1+s.
$$

**Small errors, $0<\alpha\le1/2$.** The fraction is at least $\alpha$. Since $2(b_i^2-h_i x_i)\ge(b_i+x_i)(b_i-h_i)$, equation (3) implies $2(b_i-x_i)\ge\alpha(b_i-h_i)$, including zero lengths. Cauchy–Schwarz now gives

$$
S\le (2-\alpha)\sqrt{2(1+s)}+\alpha(1+s)+2\sqrt{1-s^2}.
$$

At zero the right side is at most $3\sqrt3$ by maximizing at $s=1/2$. At $\alpha=1/2$ it is concave in $s$, and its tangent at $5593/10000$ over $[0,1]$ gives an upper bound below $3\sqrt3-0.1095$. Linear interpolation proves the claim as $\gamma<0.219$. All decimal inequalities here use outward rational square-root bounds in [pure.py](pure.py).

**Large errors, $4/5\le\alpha\le1$.** If either $x_i<2/5$, then $S<4.8$ and we are done. Otherwise $x_i\ge 2(1-\alpha)$, so the fraction in (3) is at least $\alpha/(\alpha+x_i/2)$. Expanding and cancelling $x_i>0$ gives

$$
x_i^2+2\alpha x_i\le b_i^2+2\alpha h_i.
$$

This is exactly the bound for identical programmes at the fictitious prior $p'=1/(1+\alpha)$, i.e. $r'=\alpha,t'=1$. Indeed the quadratic gives $x_i\le\sqrt{\alpha^2+b_i^2+2\alpha h_i}-\alpha$, and that positive root is attained for the same directions by (2) at this prior. Hence $4(1-p')+p'S\le G(p')$. The blind chord bound and $1-p'=\alpha p'\le p'$ give $S\le3\sqrt3-\gamma\alpha$.

**Middle errors.** Use the following finite table. For an interval starting at $\alpha_0$ put $m=\alpha_0/(\alpha_0+1/2)$. Since $x_i\le1$, (3) implies $x_i^2\le(1-m)b_i^2+m h_i x_i$. Thus $2x_i\le m h_i+\sqrt{m^2h_i^2+4(1-m)b_i^2}$.

Observe that

$$
2\sum_i h_i^2=[z\cdot(a-d)]^2+(z\cdot n)^2
\le(1+su)^2+(1-s^2)(1-u^2)
\le\max(9/4,(1+s)^2),
$$

where $u$ is the absolute component of $z$ along $d$ (take zero if $d=0$). For $s\ge1/2$ the quadratic in $u$ is increasing on $[0,1]$ because its derivative is nonnegative at both ends. For $s\le1/2$ its maximum is bounded by $2-s^2+s^2/(1-2s^2)\le9/4$ by completing the square. Summing the two roots by Cauchy–Schwarz yields

$$
S\le Q_m(s)=m(1+s)+\sqrt{m^2\max(9/4,(1+s)^2)+8(1-m)(1+s)}
+2\sqrt{1-s^2}.
$$

| $\alpha$ interval | $m$ | Tangency point | Lower bound for $3\sqrt3-Q_m$ |
|---|---|---|---|
| $[.50,.60]$ | $1/2$ | $.5761$ | $.141$ |
| $[.60,.70]$ | $6/11$ | $.5851$ | $.157$ |
| $[.70,.75]$ | $7/12$ | $.5928$ | $.171$ |
| $[.75,.80]$ | $3/5$ | $.5963$ | $.178$ |

On $[0,1/2]$ the bound is concave with positive left derivative at $1/2$ for every row. On $[1/2,1]$ it is concave too, since $\sqrt{Ax^2+Bx}$ is concave for $A,B\ge0,x>0$. The listed tangent therefore controls the entire maximum. [The exact checks](pure.py) bound both endpoints of each tangent and the left derivative using integer square roots. Every margin exceeds $.219$ times the interval's upper endpoint. This proves the pure bound over the full range.

## 4. Why mixing the two memory states preserves the proof

Here is a useful decomposition that keeps the **optimal error** intact. Let $A=(1-p)\rho_0^B$, $B=p\rho_1^B$. Write $A-B=D_+-D_-$ for the orthogonal positive and negative parts, and set $H=A+D_-=B+D_+$. On its support $P=H^{-1/2}D_+H^{-1/2}$ and $Q=H^{-1/2}D_-H^{-1/2}$ are positive contractions. They need not commute.

Dilate both contractions to projections on the same doubled space. For $P$ use the block matrix with diagonal $P,I-P$ and both off-diagonal entries $\sqrt{P(I-P)}$. Its square equals itself. Use the same construction for $Q$. Denote the projections by $U,V$, and take $L=(H^{1/2},0)$. Then

```math
A=L(I-V)L^*,\quad B=L(I-U)L^*,\quad
D_+=LUL^*,\quad D_-=LVL^* .
```

Two projections split into common invariant blocks of dimension one or two. For completeness, diagonalize $UVU$ on the range of $U$. An orthonormal eigenvector $w$ with eigenvalue $\lambda$ strictly between zero and one pairs with $(Vw-\lambda w)/\sqrt{\lambda(1-\lambda)}$. This lies in the kernel of $U$, and the pairs are orthonormal and invariant under both projections by $V^2=V$. Eigenvalues zero and one already give common eigenvectors. Diagonalize $V$ on the remaining part of the kernel. Both projections have rank one in each two-dimensional block.

Splitting the formulas block by block gives $A=\sum_j A_j$, $B=\sum_j B_j$, with each summand of rank at most one. Moreover $A_j-B_j=D_{+,j}-D_{-,j}$ with the two parts supported on the **same global sign spaces** as $D_+,D_-$. This follows from $0\le D_{\pm,j}\le D_\pm$. Therefore

```math
\sum_j\|A_j-B_j\|_1=\|A-B\|_1.
```

Normalize each nonzero block pair by $w_j=\mathrm{Tr}(A_j+B_j)$ and assign its own prior $p_j=\mathrm{Tr}(B_j)/w_j$. The sum of the weighted optimal errors is exactly $e$. For fixed instruments the actual score splits linearly over these pairs because Alice has the same conditional operation on every term at fixed $F$. Apply the pure bound to each pair, even allowing Alice to know the block. Averaging uses $\sum_jw_jJ(p_j)=J(p)$ and proves the theorem. The block index is a proof device. Bob never receives it. With a genuine common classical label available to both readers, condition first and average the corresponding local errors.

The conditional independence assumption matters here. If Alice can use a separate tag correlated with Bob's decomposition at fixed $F$, substituting this new decomposition of his marginal may change the correlations and score.

## 5. A strict advantage over reading the memory first

Set $p=1/2$ and supply Bob with pure states of squared overlap $t=1/4$, for instance $|0\rangle$ and $(|0\rangle+\sqrt3|1\rangle)/2$. Alice knows the bit. Consider **any** fixed measurement of the programme alone before the question that leaves just a classical outcome. Grant Alice the outcome as well. At posterior $v$ the score is at most $G(v)$. We show

$$
J(v)-G(v)\ge \kappa v(1-v),\qquad
\kappa=3\sqrt3-2-2\sqrt2.
$$

Indeed, differentiating the optimum in section 2 at prior $v$ gives $G'(0)=2\sqrt2-2$ and

$$
G''(v)=\frac{2(1+u-2u^2)^3}{\sqrt{1-u^2}(1+2u^2)}.
$$

This increases with $v$ because $u$ decreases with $v$, and the logarithmic derivative in $u$ is $3(1-4u)/(1+u-2u^2)+u/(1-u^2)-4u/(1+2u^2)<0$ throughout the stated interval. In the integral Taylor remainder $`v^2\int_0^1(1-s)G''(sv)\,ds`$ replace $G''(sv)$ by $G''(s)$. The resulting upper bound on $G$ gives the displayed inequality.

If the two outcome laws are $q_0,q_1$, positivity of each measurement effect $E_j$ gives $|\langle f_0|E_j|f_1\rangle|\le\sqrt{q_0(j)q_1(j)}$. Sum and apply the triangle inequality. Hence $2\mathbb E\sqrt{v(1-v)}=\sum_j\sqrt{q_0(j)q_1(j)}\ge\sqrt t$. Cauchy–Schwarz gives $\mathbb E[v(1-v)]\ge t/4$. The same proof uses densities relative to the sum measure for continuous outcomes. Thus the entire class of classical pre-readings has

$$
Y\le J(1/2)-\kappa/16=4.5750933802\ldots
$$

For direct joint use, choose the equilateral triangle with $a=z$, $b,c$ at height $-1/2$ and opposite horizontal components. Choose Bob's matrix signs from section 2. In unscaled score units $X=p x_i$ is the positive root of

$$
(1+X)(X^2-3/16)+(3/16-3X/8)/4=0 .
$$

The polynomial is negative at $X=.4274$, so the attainable score is

$$
Y=2+\sqrt3/2+4X=4.5759356619\ldots>4.5756.
$$

This separation concerns a fixed early read that discards all residual quantum memory. The score does not exclude question-dependent separate measurements or prove that the displayed joint strategy is optimal. The win-rate separation guaranteed by these two values is only about $0.0000702$. Extra programme information, drift in source states, shared auxiliary correlations or a mismatch in timing could readily overwhelm it. The experiment is a mathematical proposal.

A readable record can therefore be necessary for very high performance while reading it early costs performance at intermediate overlap. The two claims answer different operational questions. This analysis assumes quantum mechanics, a calibrated source and the stated access rules. It does not derive those physical inputs.

## 6. A different sharp bound when the decisive pair stays fixed

There is an intermediate condition that tolerates hidden classical correlations on the product branch and even additional entanglement on the Bell branch. Sign Bob's settings $B_1,B_2,B_3$ so Alice answers their three pair differences. Suppose the auxiliary state on the product branch has a separable decomposition in which the **same unordered pair**, say $1,2$, achieves the full range of Bob's three means on every component. The ordering of the two ends may vary. Independence on the product branch suffices by keeping Bob's mixed state intact as one factor. Alice may know the order. The preparation signals are still the two stipulated pure states.

Then for Bob's programme error,

```math
J(p)-Y\ \ge\ [4+3\sqrt3/2-(3/2)G(1/3)]\,e
=0.1371680620\ldots\,e.
```

**Proof.** Dilate every local contraction $M$ to a reflection using the two-by-two block formula from section 4 with diagonal $M,-M$ and off-diagonal $\sqrt{I-M^2}$. A fresh ancilla in its first basis state preserves the original correlations. Put $D=B_1-B_2$, $T=B_1+B_2$ and $d=|D|$. On the product branch the score is bounded by $2\langle d\rangle_0$ by the common-pair assumption and $|\langle D\rangle|\le\langle|D|\rangle$ on each component.

On the Bell branch, write Alice's three signed reflections as $A_{12},A_{13},A_{23}$ and put $R=(A_{13}+A_{23})/2$, $S=(A_{13}-A_{23})/2$. The score operator satisfies

$$
A_{12}D+R(T-2B_3)+S D
\le d+|R|(\sqrt{4I-d^2}+2I)+|S|d
\le f(d),
$$
$$
f(d)=d+2\sqrt{2I+\sqrt{4I-d^2}} .
$$

The first inequality bounds each tensor product separately by its absolute value, using $T^2=4I-D^2$. The second uses $|R|^2+|S|^2=I$ and ordinary Cauchy–Schwarz on the commuting operators $|R|,|S|,d$. The scalar function $f$ is at most $3\sqrt3$ by section 2.

Measure $d$ on Bob's programme with a fresh signal $|0\rangle$ and fresh dilation ancilla, calling the outcome probabilities $q_0,q_1$ for the two memories. This is a test available from the programme alone. The actual Bell-branch local state has signal $I/2$, so the expectation of the nonnegative $3\sqrt3 I-f(d)$ on that branch is at least half its expectation in this test. Consequently

$$
J(p)-Y\ge\sum_d \min((1-p)q_0(d),p q_1(d))
\big[4-2d+(3\sqrt3-f(d))/2\big].
$$

The sum of the minima is at least $e$. The minimum bracket is the stated coefficient by the substitution $d=2\sin\theta$ in section 2.

**Sharpness.** At $p=1/2$ provide a second pair of qubits as the programme. On the product branch it is an equal mixture of $|00\rangle,|11\rangle$. On the Bell branch it is another $|\Phi^+\rangle$. The local programme states coincide and $e=1/2$. Both readers control their instruments on the signal's computational basis. At signal zero Bob uses the triangle attaining $G(1/3)$ on the programme qubit with the distinguished chord vertical. Alice, given the branch, answers by optimal signs for the product mixture using the common computational bit, and by aligned spins on Bell trials. At signal one both use the optimal equilateral Bell strategy. Thus $Y=(3/4)G(1/3)+(1/4)3\sqrt3$ and equality holds. The illustrative branch label given to Alice can be included in her programme. This saturation uses correlations absent from sections 1–5. The fixed-pair hypothesis must be checked for the reader whose error is bounded.
