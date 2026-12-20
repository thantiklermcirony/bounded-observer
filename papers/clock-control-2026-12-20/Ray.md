# Can a finite filter hide the propagation rule?

[The conserved drive](Relay.md) · [Clock orders and irreducibility](FreeCircuit.md) · [A different four-reading test](Meter.md) · [Exact calculation](Ray.py)

Imagine a row of meters. Each may report a weighted mixture of its own recent readings and those of nearby instruments. The first change could disappear. Can that conceal every trace of the ratio in the pulse calculation?

**[P] Within the stable three-order model there is a finite search.** Specify an outer box for the offsets of the source and meter filters. Their coefficients can be unknown. If the shift is nonzero and neither filter cancels the free field, two readings somewhere on a finite list recover the shift once the speed factors are calibrated. The list can be fixed before seeing the data. In the unshifted model all readings on that list vanish.

This is an exact result about differences of unconditional local readings. The box can be large and the required precision arbitrarily high. A finite list of experimental nulls cannot certify zero shift by this argument.

## 1. The signal and what the meter may do

Use [the stable family](Strip.md) and the compact conserved shear preparation of [the tensor calculation](Relay.md). The electric curvature component here is the tidal entry $E=K_{02,03}$. All addresses below are **full cells** relative to the appropriate parity origin. Write $T^v$ for sampling at the current address plus $v$. Acting on the unit point impulse, this places a coefficient at **minus** $v$. Denote the full unit offsets by $e_i$. Put
$$
 A_i=d_i^2=\alpha_i^2(T^{e_i}+T^{-e_i}-2),\quad S=e_0+e_1+e_2+e_3,\quad
 P_0=t+\gamma(2-T^S-T^{-S}).
$$
The source profile $f$ replaces the single impulse in the generating shear entry. It shifts and superposes the **entire** conserved source. The equation for the response and the measured difference $Y$ is
$$
 L=A_0+P_0\sum_{i=1}^3 A_i/p_i,\qquad
 R=-A_0 A_1/p_1+P_0 A_2 A_3/(p_2p_3),\qquad
 LE=Rf,\qquad LY=RH.
$$
Identify finite profiles with Laurent polynomials acting on the impulse. Here $Y=G E$ and $H=Gf$, with $G$ a fixed scalar finite convolution of the same component. This permits mixed delays and spatial shifts, signed weights and a common unknown gain. The filters are translation invariant. Mixing arbitrary other tensor components, varying the apparatus from site to site or selecting successful trials lies outside this statement.

Assume the support of the response difference has a lower bound in each of the three clock readings. Finite seeds with all three ranks weakly increasing suffice. A finite filter preserves these lower bounds up to constants. Let
$$
 F=L/\alpha_0^2,\qquad q=\frac{\gamma\alpha_1^2}{p_1\alpha_0^2}=\delta b_1 .
$$
For nonzero shift we require $F$ not to divide $H$ in the full space-time Laurent ring. This excludes an exact cancellation. For example taking $G=F$ gives just $Rf/\alpha_0^2$, a compact signal. By [irreducibility](FreeCircuit.md) the exclusion is equivalent to requiring it separately on each factor. Unknown filter coefficients alone cannot guarantee it.

## 2. A list of addresses to check

Use the mean of the second and third rows to order the layers. On a **sample offset** $v$ write
$$
 n=6v_0-5v_1,\qquad u=v_0-v_1,\qquad l=v_3-v_2,\qquad m=v_2 .
$$
These coordinates recover $v=(n-5u,n-6u,m,m+l)$. Increasing $m$ alone moves the reading along $-e_2-e_3$. Both selected clocks hold still along that line. The first clock increases by ten.

From any nonempty finite envelope for the offsets of $H$ take the maxima and minima of these four coordinates. Bounds from the separate filter envelopes add under convolution. Set
$$
 N=n_{\max},\quad a=n_{\max}-n_{\min},\quad b=m_{\max}-m_{\min},\quad B=4a+12b .
$$
For layer $j=0,\ldots,B$ use the following finite list, in order of increasing $j$.

* Take $n=5+N-j$.
* Run $u$ from $u_{\min}-3-4j$ through $u_{\max}+1+4j$ and $l$ from $l_{\min}-2-j$ through $l_{\max}+2+j$.
* For each such pair, take $m=m_{\max}+3+2j$ and the next integer. Measure $Y$ at the two corresponding addresses $-v$.

At the **first** layer with a nonzero pair, every such pair has the form $(c,qc)$ with $c\ne0$. Later layers need not have this property. If $\gamma=0$ the list is all zero. If $\gamma\ne0$ with the stated filter condition, there is a nonzero pair. The directly recovered number is $q$. The speed factor $b_1$ gives $\delta=q/b_1$. Recovering $\gamma$ also needs the overall calibration.

**A way to exclude cancellation before the test.** For nonzero shift the widths of $F$ in $n,m$ are 12 and 4 respectively. In a product of nonzero Laurent polynomials each width adds, since the two leading parts multiply without zero divisors, as do the trailing parts. Thus $F$ cannot divide a nonzero filter with $a<12$ or $b<4$. The same check can be made separately on both factors of $H$. In particular any nonzero finite time-only filter passes regardless of its duration.

The list is deliberately conservative. For a bare input and direct meter, the first layer already contains the exact line of [the tensor calculation](Relay.md). This recipe starts farther along that line so that the same reasoning applies to whole boxes of possible filters.

## 3. Why an infinite layer must start soon enough

Represent $T^v$ by $s^{-n}x^u z^l w^m$. The inverse above makes this an invertible change of Laurent variables. Normalize
$$
 p=s^6 x^{-1}F,\qquad r=s^{11}R/\alpha_0^2,\qquad h=s^N H,\qquad y=s^{5+N}xY .
$$
Then $p y=h r$. The exponent of $s$ on the left now counts layer $j$ in the list. The factor $x$ on $Y$ increases its $u$ index by one. Direct inspection gives
$$
 p(0)=1-qw,\qquad r(0)=-\alpha_1^2 x^2/p_1 .
$$
Indeed the leading offsets of $F$ are $e_0$ and, for nonzero shift, $S-e_1$. The unique leading offset of $R$ is $e_0-e_1$. We have $\deg_s p=12$ and all $w$ exponents of $p$ lie between $-2$ and $2$.

The layer indices of $y$ are bounded below by assumption. For fixed $j,u,l$ its coefficients along $m$ are also bounded below in support, because the first clock on the reading address grows as $10m$ plus a constant. Any earliest negative layer would solve $(1-qw)y_j=0$ on each such line. Starting below the support and stepping forward makes it zero. Thus there are no negative layers. This argument also gives uniqueness for the forced solution under these lower bounds.

Now let $q\ne0$. In the following algebra the coefficient field is $\mathbb C(x,z)$. Multiplying $p$ by $w^2$ gives a polynomial $P$ of $w$ degree four with no factor $w$ or $s$. The two extreme $w$ terms come from $\pm(S+e_2)$ and have nonzero coefficients. [Section 3 of the circuit proof](FreeCircuit.md) proves irreducibility of $F$ in the Laurent ring. It persists under this coordinate change and passage to the field of fractions of the other variables. Indeed $P$ has positive $w$ width, so it cannot divide a nonzero denominator independent of $w$. Removing monomials yields an irreducible polynomial over $\mathbb C(x,z,s)$ in $w$.

Put $h'=w^{-m_{\min}}h$. It has $s$ degree at most $a$ and $w$ degree at most $b$. By the filter condition $P$ and $h'$ have no common factor over that field. Otherwise clearing the denominators and using primality in the original Laurent ring would give $F\mid H$. Their resultant $D(s)$ in $w$ is therefore nonzero. In the Sylvester determinant each term uses $\deg_w h'$ coefficients of $P$ and four coefficients of $h'$, so
$$
 \deg_s D\le12b+4a=B.
$$
The same determinant gives $D=A P+C h'$ with polynomial coefficients in $s,w$ over $\mathbb C(x,z)$, by the adjugate matrix. This includes a nonzero constant in $w$ as the second polynomial, in which case the resultant is its fourth power.

The simple root $w=1/q$ of $p(0)$ lifts to a formal series $w(s)$ solving $p(s,w(s))=0$. At each order the new coefficient has multiplier $-q$, so it is determined by earlier orders. The constant term is nonzero, allowing negative powers of $w(s)$. If layers $0$ through $B$ of $y$ all had finite support, truncating $py=hr$ modulo $s^{B+1}$ would give a Laurent polynomial identity to that order. Substitute $w(s)$ in this **finite** truncation. Since $r(0)$ is a unit in the coefficient field, $h'(s,w(s))$ must vanish modulo $s^{B+1}$. The adjugate identity gives the same vanishing for $D(s)$, impossible for its degree.

Thus some layer through $B$ has infinite support. No substitution was made into an infinite spatial profile.

## 4. Why two finite addresses on that layer suffice

Write $p_i^\star$ for the coefficient of $s^i$ in $p$. Until and including the first infinite layer, the right side of

```math
 (1-qw)y_j=C_j,\qquad
 C_j=(hr)_j-\sum_{i=1}^{12} p_i^\star y_{j-i}
```

is finite. Negative subscripts give zero. In $r$, the $m,u,l$ magnitudes are each at most two. In $p$ they are bounded by $2,4,1$ respectively. If $y_j$ is finite, dividing $C_j$ by $1-qw$ on each line cannot extend its finite support interval in $m$. The other coordinates do not mix. Induction therefore places $C_j$ within
$$
 m\le m_{\max}+2+2j,\qquad
 u_{\min}-2-4j\le u\le u_{\max}+2+4j,\qquad
 l_{\min}-2-j\le l\le l_{\max}+2+j .
$$
At the first infinite layer some line has an infinite tail, since only finitely many lines have any forcing. Beyond the displayed $m$ bound the next value is exactly $q$ times the present one. If the first entry beyond the bound were zero, the whole later tail there would vanish. This proves the list rule after undoing the extra $x$ on $y$. At $q=0$, $y_j=C_j$ is finite at every layer and the same box excludes both sampled positions.

## 5. A finite test without identifying the earliest change

Picking the first pair that exceeds an instrument threshold can return the wrong ratio. Instead specify a few more addresses. Keep the three speed factors $b_i$ fixed at independently calibrated values. Write $p(q)=p^{(0)}+q p^{(1)}$ using $\delta=q/b_1$. At the **second** position of every listed pair, read all the inputs needed by both stencils. More precisely, for the list entry with original index $u$ and first coordinate along the line $m$, the target in the normalized $y$ coordinates is $a=(j,u+1,l,m+1)$. For each offset $v$ in either stencil take $y(a-v)$. Convert it to the physical address exactly as in section 2 after subtracting one from its normalized $u$ index. Include all of these positions in the experimental design.

Every such target is beyond the $m$ support of $hr$, so all targets obey

```math
 U_a+q V_a=0,\qquad
 U_a=(p^{(0)}y)_a,\qquad V_a=(p^{(1)}y)_a .
```

At the first infinite layer select a pair $(c,qc)$ with $c\ne0$. At its second position, even the lowest $m$ index sampled from earlier layers is at least $m_{\max}+2+2j$. Their finite support reaches at most $m_{\max}+2+2(j-1)$. Hence all earlier contributions vanish for both stencils, leaving $U_a=qc$ and $V_a=-c$. **At least one equation has a nonzero slope**, so the full list has a unique exact solution for a nonzero shift under the filter condition. This test does not need to find the first hit. At zero shift the same support argument makes both coefficients zero on this whole list. The residuals alone then leave every candidate possible.

If the absolute error of every reading is at most $\epsilon$ simultaneously, keep only candidate values $q'$ satisfying all the inequalities

```math
 |\widehat U_a+q'\widehat V_a|
 \le \epsilon\sum_v |p^{(0)}_v+q'p^{(1)}_v|+\lambda_a .
```

Here $\lambda_a$ is a justified bound on the absolute residual of the true signal, zero in the ideal calculation. This follows by the triangle inequality on the measured stencil. Model error or imperfect source localization needs its own bound. Uncertainty in the speed factors requires varying them too. If no candidate passes, some joint premise fails. Large uncertainties can leave multiple candidates.

For the calibrated bare drive at $q=-1/96$ or $1/64$, the next layer after the first gives a pair with ratio $7q/6$ when sampled at $m=5,6$ on the same normalized line $u=2,l=0$. This is a check beyond the bare drive's required list. The full residual still vanishes there. The calculation adds errors of magnitude at most $10^{-12}$ with signs chosen to attain the bound at one target at a time. This is an illustrative precision assumption.

## 6. What bounded individual records can still do

An exact geometric tail of **means** need not require a real-valued memory in each reader. On one chain carry a sign $`b\in\{-1,1\}`$. At each link use a fresh independent label $r$ and the reversible map

```math
 (b,r)\longmapsto (b\,\sigma(r),r).
```

At $q=-1/96$ take 192 equiprobable labels, 95 with positive sign and 97 with negative sign. The map is its own inverse. The expected sign at step $m$ is $q^m$ times the initial sign. Each sign and label is finite. Arbitrarily many steps use arbitrarily many available labels, and a link may leave two clock readings fixed. This realizes the statistics of one line only. It gives no implementation of the entire gravitational field.

[The exact checks](Ray.py) use the calibrated tensor numerator and a range of finite filters. At both $q=-1/96$ and $q=1/64$, the filters $(1-qw)^k$ with $k=1,2,3,4$ postpone the first hit to layer $k$. Adding a single delayed tap to the full equation filter gives a first hit at layer 15 with a bound of 108. The checks also include full cancellation and an unshifted control. The general degree bound is a written proof. A tiny common gain or a filter close to full cancellation can make every discriminating pair too small to resolve. The test still needs a physical source, a fixed meter, a timing convention and a separate error budget.

## 7. Could a single record hold the same answer?

The distinction between an outcome and its mean can be made exact with repeated inputs. Feed binary values into the ideal scalar chain with the calibrated gain $-1/96$. Each step replaces the score by the latest input minus the previous score divided by 96. Start at zero. Independent injections along this line are a further assumption. The argument concerns a channel with this recurrence, without requiring such injections to be available in a gravity experiment.

For $m$ bits there are exactly $2^m$ possible scores. Their minimum separation is $96^{1-m}$ for $m\ge1$. Multiply through by $96^{m-1}$. At the first differing bit starting from the newest, its power of $-96$ dominates the sum of all lower powers, so the integer difference is nonzero. Changing just the oldest bit attains equality. If an exact one-shot report must be readable from the terminal state alone, at least $2^m$ distinguishable states are required. Keeping a separate transcript changes the premise.

A statistical implementation needs just one stored bit and fresh randomness. Initially take probability $1/97$ of one. At each step copy the latest input with probability $95/96$, and otherwise complement the stored bit. Its new probability is $p'=(95/96)x+(1-p)/96$. Then $(p-1/97)/(95/96)$ follows the score exactly. The [five Lean results](BitRecord.lean) check the separation, the extremal pair and this probability construction. There is no procedure here for estimating an arbitrarily small probability difference from a bounded number of trials.
