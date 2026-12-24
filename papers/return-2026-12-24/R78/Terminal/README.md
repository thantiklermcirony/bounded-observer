# A finite battery separates two kinds of quantum measurement

**R78 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Formal proof](Terminal.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

A meter can leave a readable bit and get the right final energy statistics, yet destroy the signal needed for a different question tomorrow. **How much does leaving tomorrow's choice open cost?**

For the energy-conserving model below the answer changes at **five battery levels**. The three-level optimum fixes the ratio of two responses at one under a specified equal-priority test. Five levels already force a measurable tradeoff. With more levels the distinction grows sharper in the resources needed for high accuracy.

| Battery levels | Best minimum contrast, bit and final energy | Best minimum contrast, all later operators |
| --- | ---: | ---: |
| 2 | $1/(2\sqrt2)$ | same |
| 3 | $1/2$ | same |
| 4 | 0.5461485 | same |
| 5 | 0.566586576252… | 0.56340995937… |
| At each fixed size above 5 | higher of the two optima | lower of the two optima |
| Shortfall from $1/\sqrt3$ as size grows | exponentially small | of order inverse size squared |

The table compares two tasks at fixed size. Equality of optimum scores allows individual meters to behave differently. These are mathematical predictions for a specified apparatus and objective. There are no laboratory data here.

## 1. What the meter must do

Take a signal with energy 1 or 0 in the $+,-$ basis. Write $X=\mathrm{diag}(1,-1)$, $Z$ for the real exchange matrix and $Y=-iZX$. Supply a battery with energies $0,\ldots,N$ in gap units and a degenerate pointer. The initial apparatus is independent of the signal. Evolution preserves total energy. The final pointer observable is a Hermitian contraction on the degenerate memory. Extra labels, purification and randomized controls are allowed with no extra energy ladder. The output signal remains the same two-level system.

Let $s,t$ be the signs of the pointer and final signal energy. Take the half-difference of mean $s$ on opposite $Z$ eigenstates as $a$, mean $st$ on opposite $Y$ eigenstates as $b$, and mean $t$ on opposite $X$ eigenstates as $v$. Define $r=\sqrt{a^2+b^2}$.

* The **terminal** task scores just these contrasts. Our attaining examples also realize the full effects $(I+saZ+tvX+stbY)/4$.
* The **universal** task additionally requires the signed difference $D$ of the pointer outcome maps to satisfy

```math
D^*(H)=a\{Z,H\}/2-ib[Z,H]/2
```

for every Hermitian signal operator $H$ before any terminal measurement. Equivalently its values on $(I,X,Z,Y)$ must be $(aZ,bY,aI,-bX)$. Checking noncommuting operators later may need further resources.

For each task maximize $q=\min(a,b,v)$. Equal priority and fixed sign conventions are experimental choices. We also solve every terminal support problem $\max(r+\tau v)$ for $\tau\ge0$.

### Reduction to amplitudes

At output battery level $n$, let $x_n,y_n,z_n,w_n$ be the norms of the environment vectors for $+\to+$, $+\to-$, $-\to+$, $-\to-$ respectively. Include any purifying spectator in the environment for upper bounds. With battery input probabilities $p_n$, conservation gives
$$
y_0=z_N=0,\qquad
x_n^2+y_{n+1}^2=w_n^2+z_{n-1}^2=p_n,\qquad \sum_n p_n=1
$$
with zeros outside range. Then
$$
v=\tfrac12\sum_n(x_n^2+w_n^2-y_n^2-z_n^2),\qquad
r\le R=\sum_n(x_nz_n+y_nw_n).
$$
Indeed, if $A,B$ are the two upper off-diagonal pointer overlaps through final $+,-$, respectively, $a+ib=A+\overline B$. Apply the triangle and contraction inequalities level by level. For the universal map, the signed output from input $+$ must have off-diagonal magnitude $r/2$, bounded by $\sum x_ny_n$. The other input gives $\sum z_nw_n$. Hence also
$$
r\le W=\sum_n(x_ny_n+z_nw_n).
$$

Reflect the ladder and interchange $x,w$ and $y,z$. Average each squared amplitude with its reflection and take positive square roots. This preserves the constraints and $v$ and can only increase $R,W$ by concavity of the geometric mean. Thus for optimization take $w_n=x_{N-n}, z_n=y_{N-n}$.

These bounds are attainable at every such symmetric profile. Prepare battery amplitudes $\sqrt{p_n}$ and realize
$$
V|+\rangle=\sum_n (x_n|+,n,0\rangle+e^{i\theta}y_n|-,n,1\rangle),\qquad
V|-\rangle=\sum_n (e^{i\theta}z_n|+,n,1\rangle+w_n|-,n,0\rangle).
$$
In each total-energy sector divide nonzero columns by their input amplitudes. They are orthonormal because the two paths to each final sign have orthogonal pointer labels. Complete them within that sector to a unitary. Read the pointer in the real exchange basis. Direct multiplication gives

```math
(D^*(I),D^*(X),D^*(Z),D^*(Y))=
(R\cos\theta\,Z,R\sin\theta\,Y,W\cos\theta\,I,-W\sin\theta\,X).
```

The unsigned energy output pulls back to $vX$. A random input $X$ phase flip attenuates the two $R$ terms, a random output $X$ phase flip attenuates the two $W$ terms. Neither changes $v$. Thus the universal task can use $\min(R,W)$ and the terminal task can use $R$. Both optimize the smaller of $a,b$ at $\theta=\pi/4$. The finite profile domain is compact, so every maximum is attained.

**Control experiment.** Completely dephase the output in the energy basis. This preserves all four terminal effects and sets both $W$ terms to zero. Even perfect terminal statistics cannot certify the universal equation.

## 2. Exact terminal support on every finite ladder

Set $s_0=\sqrt{1+\tau^2}$ and $m=\lfloor N/2\rfloor$. Use tridiagonal paths with off-diagonal entries $1/2$ and zero diagonal except as stated.

* For $N=2m\ge2$, use sites $0,\dots,2m$ and add $\tau$ at site $m$.
* For $N=2m+1$, use sites $0,\dots,m$ and add $(\tau+s_0)/2$ at site $m$.

**The largest eigenvalue $\mu$ is the exact support $\max(r+\tau v)$.** For $N=0$ there is only $r=0,v=1$.

### Local bound

In sector $k=1,\ldots,N$ take $(x,y,z,w)=(x_{k-1},y_k,z_{k-1},w_k)$. Put $p=x^2+y^2$, $q'=z^2+w^2$, $M=(p+q')/2$, $h=(p-q')/2$. The contributions to $R,v$ are $L=xz+yw$ and $d=(x^2+w^2-y^2-z^2)/2$. Two exact identities give
$$
L^2+(xw-yz)^2=M^2-h^2,\qquad
L^2+(xy-zw)^2=M^2-d^2.
$$
For any $|d|\le M$ the larger allowed $L$ equals $\sqrt{M^2-\max(h^2,d^2)}$. For $|d|\le|h|$, set $x^2,z^2$ to the same fraction $(1+d/h)/2$ of $p,q'$. Otherwise set $x^2,z^2$ to the same fraction $(1+h/d)/2$ of $M+d,M-d$. Complete by the column sums and use fraction $1/2$ when both offsets vanish. This yields

```math
\max(L+\tau d)=
\begin{cases}
s_0M & |h|\le M\tau/s_0,\\
\sqrt{pq'}+\tau |h| & \text{otherwise}.
\end{cases}
```

The isolated end sectors contribute $\tau(p_0+p_N)/2$ in total.

### A certificate that adds up along the path

Use the positive top eigenvector $u$, reflecting the odd half-path into its second half, normalized by $\sum_{i=0}^N u_i^2=1$. A maximizing vector can be made nonnegative by absolute values. A zero then forces zeros along the path by the eigenvector equation. The recurrence from the first site gives uniqueness up to scale, hence symmetry in the even case.

On each side count inward from its end. Write $\rho_0=0$ and $\rho_j=u_{j-1}/u_j$ for $1\le j\le m$ on the left. The ratios on the right are identical. The rows give
$$
1/\rho_j=2\mu-\rho_{j-1}.
$$
Thus the ratios increase strictly. If $m>0$, put $\rho=\rho_m$. In the even case $\mu=\tau+\rho$ implies $1/\rho>2\tau+\rho$. In the odd case $2\mu=\tau+s_0+\rho$ implies $1/\rho>\tau+s_0$. Either way every ratio $l=\rho_j$ satisfies $l(l+2\tau)<1$.

In each side sector name the **inner** input $p$ and the outer $q'$, exchanging $x,w$ and $y,z$ together if needed. This ordering follows the proposed eigenvector even when the profile being bounded has its masses reversed. Put $c=l+2\tau$ and
$$
S=(l+\tau)p+(1/l-\tau)q'-2(L+\tau d).
$$
Then
$$
clS=c(z-lx)^2+l(cy-w)^2+2\tau(1-lc)w^2\ge0.
$$
At $\tau>0$ equality forces $y=w=0$ and $z=lx$. Each side sector then has a deterministic final sign.

On one side the doubled objective including its isolated end is bounded by
$$
2\mu\sum_{i=0}^{m-1}p_i+(\rho_m+\tau)p_m
$$
because the next outer coefficient is $2\mu-\rho_i-\tau$. Add the two sides. In the even case they meet at one site with coefficient $2\mu$. In the odd case add the middle sector bound $s_0(p_m+p_{m+1})$ for the doubled objective. Both central coefficients then equal $2\mu$. This proves the upper bound including $N=1$.

### Attaining the bound

Take $p_i=u_i^2$. In sectors $1,\ldots,m$ always output $-$ and on their reflected partners always output $+$. For odd $N$ set
$$
\alpha=\sqrt{(1+\tau/s_0)/2},\quad \beta=\sqrt{(1-\tau/s_0)/2},\quad
x_m=w_{m+1}=u_m\alpha,\quad y_{m+1}=z_m=u_m\beta.
$$
This reaches every local bound. The resulting scores are

| Parity | $v$ | $R$ |
| --- | --- | --- |
| Even | $u_m^2$ | $`2\sum_{i<m}u_i u_{i+1}`$ |
| Odd | $u_m^2(1+\tau/s_0)$ | $`2\sum_{i<m}u_i u_{i+1}+u_m^2/s_0`$ |

At $\tau>0$ this **symmetric** optimum is unique in squared amplitudes. Equality fixes every side ratio and sign, and the odd central sector must satisfy $d=M\tau/s_0$ with $x=w,y=z$ by symmetry. At $\tau=0$ many final-sign choices survive.

## 3. Where the two tasks separate

Suppose $\tau>0$. Any universal meter matching terminal support would give a symmetric terminal optimizer with $W\ge R$ by the reflection argument. We can decide this on the profile just found.

For even $N$, $W=2u_{m-1}u_m$. It equals $R$ at $N=2$, and misses positive terms for $N\ge4$.

For odd $N$, $W=2(\alpha u_{m-1}u_m+\beta u_m^2)$ with $u_{-1}=0$. Write $\rho=\rho_m$. Then

```math
\frac{R-W}{2u_m^2}=
\sum_{0\le i<m-1}\frac{u_i u_{i+1}}{u_m^2}
 +(1-\alpha)(\rho-\beta).
```

At $N=1$ this is negative. At $N=3$, $\alpha/\beta=s_0+\tau$ gives $\rho(\alpha+\beta\rho)=\beta$. Consequently $(\beta-\rho)(\alpha+\beta^2+\beta\rho)=\alpha\beta(1-\alpha)>0$.

At odd $N\ge5$, set $h_0=\rho_{m-1}$. The sum includes $\rho^2 h_0$, and
$$
h_0\ge \rho_1=\beta/(\alpha+\beta\rho)>\beta/2,\qquad
\rho(\alpha+\beta(\rho-h_0))=\beta.
$$
Hence the difference is strictly positive by
$$
\rho^2 h_0+(1-\alpha)(\rho-\beta)=
\rho^2[h_0-(1-\alpha)\beta]+(1-\alpha)^2\rho+(1-\alpha)\beta\rho h_0>0.
$$

This proves **strict loss for every $N\ge4$ and every $\tau>0$**. At $\tau=0$ both tasks reach $R=\cos(\pi/(N+2))$ using the positive sine profile and splitting each interior column equally between final signs. Indeed $`R=\sum_{i<N}u_i u_{i+1}`$ and $W=2\sum x_i y_i\ge R$ since $x_i=u_i/\sqrt2$ except $x_N=u_N$, and $y_i=u_{i-1}/\sqrt2$ for $i>0$.

For the minimum contrast, $q\le\mu/(\sqrt2+\tau)$. For $N\ge3$ choose $\tau>0$ so $R=\sqrt2 v$ on the terminal optimizer. Such a crossing exists. At zero, $v=u_m^2\le2/(N+2)$ on the chosen branch, below $R/\sqrt2$. As $\tau$ grows, $\mu\ge\tau$ and $R\le1$ force $v\to1$. The eigenvector is continuous by simplicity. At the crossing the bound is attained, so the strict support loss transfers to the minimum contrast. At $N=1,2$ the zero-weight bound already gives the table.

**A different priority can remove the gap.** The strict result for a positive linear weight on retention is distinct from giving that weight inside a minimum. Take five levels and maximize $\min(a,b,10v)$. The sine profile has squared amplitudes $(1,3,4,3,1)/12$. Split the interior columns equally as in the zero-weight construction. Only the two ends contribute to $v$, giving $v=1/12$. Here $W\ge R=\sqrt3/2$, so the same apparatus can meet the universal requirement with $a=b=\sqrt{3/8}$. Since $10/12>\sqrt{3/8}$, both tasks attain that value. The bound $\min(a,b)\le r/\sqrt2\le\sqrt{3/8}$ proves optimality. This is why a physical interpretation of the equal-priority gap must specify what the apparatus is rewarded for retaining.

## 4. What three levels actually fix

Let $(u_0,u_1,u_2)$ now denote square roots of any input probabilities. If all three contrasts are at least $f=1/2-\epsilon>0$, then $\sqrt2 f\le r\le u_1(u_0+u_2)$ and

```math
(u_0-u_2)^2+(u_0+u_2-\sqrt2 u_1)^2
=2-2\sqrt2\,u_1(u_0+u_2)\le4\epsilon.
```

At $\epsilon=0$ this fixes $p=(1/4,1/2,1/4)$ and $a=b=1/2$. Saturating $R$ forces $|d|\le|h|$ in each interior sector. Adding the ends gives $v\le1/2$, so $v=1/2$. Both sectors take the deterministic signs above. This fixes the gains and probabilities while leaving implementation freedom.

Two sharp robustness bounds are
$$
\frac{f}{\sqrt{1/2-f^2}}\le\lambda=\frac ba\le
\frac{\sqrt{1/2-f^2}}f,\qquad
v\le\frac{1+\sqrt{1-4f^2}}2.
$$
The ratio endpoints follow from $a^2+b^2\le1/2$ and are reached by rotating the readout at the optimum profile. The retention bound uses $\mu=(\tau+\sqrt{\tau^2+2})/2$. Minimizing $\mu-\tau v$ gives $r\le\sqrt{2v(1-v)}$ for $1/2\le v\le1$ including the limiting endpoint. The bound is attained at $p_1=v,p_0=p_2=(1-v)/2$ with $a=b=f$ and the same deterministic signs. Both attainments work universally.

A counterexample to unconditional selection follows at once. For any $\theta\in(0,\pi/2)$ maximize $`\min(a/\cos\theta,b/\sin\theta,\sqrt2\,v)`$. The same three-level apparatus reaches $1/\sqrt2$ at angle $\theta$ and the norm bound forbids more. This picks $\lambda=\tan\theta$. The equal-priority criterion has physical content independent of energy conservation.

## 5. A certified five-level number

For $N=4$ at $\tau=1$ the terminal support is the largest root of $(\mu-1)(4\mu^2-1)=2\mu$, about $1.406803251324$. For the equal-priority test let $l=\rho_1$. Then $\rho_2=l/(1-l^2)$ and $\tau=1/(2l)-\rho_2$. Balance $R=\sqrt2 v$ gives

```math
(1-l^2)^2=\sqrt2\,l,\qquad q_T=\frac1{1+2\rho_2^2(1+l^2)}.
```

Rational bisection on $`0.44<l<0.45`$ after squaring brackets the unique positive root in this interval. The resulting $\tau$ is positive.

For the universal score $q_U$, use the symmetric coordinates $U=(x_0,\ldots,x_4,y_1,\ldots,y_4)$, with $y_0=y_5=0$. Then $`\|U\|=1`$, $p_i=x_i^2+y_{i+1}^2=p_{4-i}$,
$$
R=2\sum x_i y_{4-i},\quad W=2\sum x_i y_i,\quad v=\sum(x_i^2-y_i^2).
$$
The calculation gives a feasible witness in integer squared amplitudes over $S=10^{14}$ and rounds every square root down. The upper certificate uses positive integers $A,B,C$ with $\sqrt2(A+B)+C\ge S$, potentials $g=(d,e,0,-e,-d)$ and $H=56340995937200$. It verifies by exact positive leading minors that the quadratic form

```math
H\|U\|^2-AR-BW-Cv+\sum_i g_i p_i
```

is positive definite. The potential sum vanishes by symmetry. Since $R,W\ge\sqrt2 q_U$ and $v\ge q_U$, this gives $`S q_U<H`$. The integers and fraction-free elimination are in [the certificate](check.py).

```math
\begin{aligned}
0.566586576252 &<q_T<0.566586576253,\\
0.563409959370 &<q_U<0.563409959372,\\
0.00317661688 &<q_T-q_U<0.00317661689.
\end{aligned}
```

## 6. Why accuracy costs different amounts

A one-step displacement survives even when most details of the apparatus are forgotten. It gives a second, independent test of the distinction.

**Universal upper bound.** For $N\ge2$ a three-level apparatus embeds, so work at $q_U\ge1/2$. Write $q=q_U$, $k=\sqrt{1-v^2}$, and $`P=x/\|x\|, Q=y/\|y\|`$ for a symmetric maximizing profile. Both norms are positive since $r>0$. Let $F$ reverse the ladder. Then $R/k=P\cdot FQ$ and $W/k=P\cdot Q$. In particular $2q^2+v^2\le1$. Define the two centered mean levels
$$
e=\sum_i(i-N/2)P_i^2,\qquad f=\sum_i(i-N/2)Q_i^2.
$$
Symmetry of $p_i=x_i^2+y_{i+1}^2$ fixes its mean. Since the $y$ contribution shifts one step,
$$
(1+v)e+(1-v)f=1-v.
$$
For unit vectors $P,T$ the centered mean difference is bounded by

```math
(N/2)\|P-T\|\|P+T\|=N\sqrt{1-(P\cdot T)^2}
```

by factoring the difference of squares and applying Cauchy. Apply this to $T=FQ,Q$. Both $e+f$ and $e-f$ are at most $N\delta$, where $\delta=\sqrt{1-2q^2/k^2}$. Consequently $1-v\le(1+v)N\delta$. Since $v\le1/\sqrt2<3/4$ and $k^2\ge1/2$,
$$
1-3q_U^2\ \ge\ k^2\delta^2\ \ge\ \frac1{98N^2}.
$$
The constant is conservative.

**Matching order.** Let $c=\cos(\pi/(N+2))$, $q_0=c/\sqrt{2+c^2}$ and $u_i=\sqrt{2/(N+2)}\sin((i+1)\pi/(N+2))$. Take $`x_i=\sqrt{(1+q_0)/2}\,u_i`$ except $x_N=u_N$, $`y_{i+1}=\sqrt{(1-q_0)/2}\,u_i`$ for $`i<N`$, with $y_0=0$. Reflection supplies $z,w$. This gives $W\ge R=c\sqrt{1-q_0^2}=\sqrt2 q_0$ and $v\ge q_0$. Thus $q_U\ge q_0$ and the universal shortfall is of order $N^{-2}$.

**Terminal construction.** On the first $2m+1$ levels take $u_i$ proportional to $\gamma^{|i-m|}$ with $\gamma=\sqrt{2-\sqrt3}$, and the deterministic signs of the even construction. An extra level may stay unused. Then $v=u_m^2>1/\sqrt3$ and $R=\sqrt2 v(1-\gamma^{2m})$. The terminal support at $\tau=1/\sqrt2$ has $`\mu<s_0`$ by the strict center ratio bound. Therefore, for $N\ge2$,

```math
\frac{1-(2-\sqrt3)^m}{\sqrt3}<q_T<\frac1{\sqrt3}.
```

**Matching exponential rate.** At $\tau=1/\sqrt2$ one has $\gamma=s_0-\tau$. Put $\epsilon=s_0-\mu>0$. The central equation gives $\gamma-\rho_m=\epsilon$ in the even case and $2\epsilon$ in the odd case. Compare the side ratios with the recurrence at $s_0$ in place of $\mu$. Its exact solution is
$$
\widehat\rho_j=\gamma\frac{1-\gamma^{2j}}{1-\gamma^{2j+2}}.
$$
Both sequences start at zero and stay below $\gamma$. Subtracting the recurrences gives
$$
\rho_j-\widehat\rho_j=
\rho_j\widehat\rho_j(\rho_{j-1}-\widehat\rho_{j-1}+2\epsilon)
\le\frac{2\gamma^2\epsilon}{1-\gamma^2}
$$
by induction. Hence $\gamma(1-\gamma^2)\gamma^{2m}\le\gamma-\widehat\rho_m\le2\epsilon/(1-\gamma^2)$. Using $q_T\le\mu/(\sqrt2+\tau)$ yields

```math
\frac{\gamma(1-\gamma^2)^2}{3\sqrt2}\,(2-\sqrt3)^m
\le\frac1{\sqrt3}-q_T<\frac{(2-\sqrt3)^m}{\sqrt3}.
```

To get within $\eta$ of the limit, the terminal task needs $\Theta(\log(1/\eta))$ levels. The universal task needs $\Theta(1/\sqrt\eta)$ levels.

## 7. How to test and audit the claim

At five levels, calibrate the sign axes and battery independently. Estimate $a,b,v$ on the six specified inputs, then test the signed maps for $Z,Y$ on fresh trials by output tomography. The same apparatus must be used before each later choice. A high terminal score alone is compatible with complete output dephasing. Operationally, even the weaker inequalities $R,W\ge\sqrt2 q$ suffice for the upper certificate. They can be tested from the read contrasts and the **sum of the magnitudes of the two signed off-diagonal outputs** on energy eigeninputs, which lower-bounds $W$. Require simultaneous lower confidence limits, including systematic error, above the proposed threshold. A violation would challenge the finite apparatus model or its implementation assumptions. A shortfall could be ordinary noise. No identification of this apparatus with a universal physical source follows.

Run **python -B check.py** with NumPy and assertions enabled. [Results](results.txt) separate floating-point tests of the isometries, support, random profiles and limiting constructions from the rational and integer five-level certificates. The random profiles are consistency checks and carry no inferential weight.

Run **lean -j4 -DwarningAsError=true Terminal.lean** with the project's Mathlib path. [Lean](Terminal.lean) checks the sector identities and support inequalities, strict equality conditions, ratio recurrences, finite telescoping and parity joins, decisive odd-case inequalities, three-level estimates, dual implication and displacement bound algebra. The operator reduction, spectral construction, mapping from sectors to the scalar lemmas, limiting arguments and numerical certificates are presented separately. The compiler report lists the axioms for every theorem.
