# A clock relation restores two kinds of coherence

**R480 · [Guide](README.md) · [R479 launch](../Draft-R479/Main.md) · [Timing criterion](../Draft-R478/Clock.md) · [Check](relation.py) · [Output](relation.txt) · [Selected inequalities](Relation.lean)**

With two synchronized probes the surviving source coherence rises from $0.25$ to about $0.286225$. A display measurement and a phase correction on the source raise this further to $0.286273$. The extra gain is small, but it separates two operations. Discarding the displays and reading them in a suitable basis have different effects even when the readout carries no information about the source label. Exact recovery, when one is allowed to announce failure, still succeeds at most one time in four.

## 1. What survives

Use a coherent qubit source with a fixed reference $+1$, no intervening rotation and the balanced product launch of [R479](../Draft-R479/Main.md). Each probe starts at vertex zero in route $v$ with spin $u$ of positive $K$ eigenvalue, $Z_a=+1$, $X_b=+1$. Let $L,R$ denote $X_a=-1,+1$ respectively. These labels are conserved. All preparations are independent initially. Conditional on a basis source, the probe evolutions factor. No relative delays are added.

Trace out all carriers and average over the hidden times. For the input matrix unit $|+\rangle\langle-|$ define $C$ by the output $|+\rangle\langle-|\otimes C$. Define $D_+,D_-$ analogously for the two diagonal matrix units. The source alone retains the multiplier $`\mathrm{Tr}\,C`$. We first compute the whole display operator.

Each of $n$ probes has elapsed count $r_j\cdot T$ with nonzero nonnegative integer rows, one per actual replica. Take independent uniform counters on consecutive nonnegative windows with all lengths increasing without bound. Suppose there is a relation

$$
 \sum_j d_j r_j=0,\qquad d_j=\pm1
$$

and **no nonempty proper subset** has a relation with coefficients $\pm1$. The sole nonzero relations with coefficients in $`\{-1,0,1\}`$ are then $\pm d$, by taking half the difference of two inequivalent choices. Let $a,b$ count the two signs of $d$, both positive. Put $p_0=2^{-n}$.

**Result.** In the ordered pair $L^n,R^n$ the entire cross operator is

```math
 C=p_0\begin{pmatrix}1&y\\x&z\end{pmatrix},
 \qquad C=0\ \text{on all remaining rows and columns}.
```

Here $x,y,z$ depend only on $a,b$ up to interchange. Section 2 gives the finite sums and Section 3 proves $`0<x<y`$ and $\Delta=z-xy>0$. Consequently

```math
 \mathrm{Tr}\,C=p_0(1+z),\qquad
 \|C\|_1=p_0\sqrt{(1+z)^2+(y-x)^2}>\mathrm{Tr}\,C>p_0 .
```

Indeed the square of the sum of the two singular values is the squared Frobenius norm plus twice the absolute determinant. For a row list with distinct subset sums the only surviving entry is the top left, so both quantities equal $p_0$.

| Elapsed counts | $x$ | $y$ | $z$ | Trace | Trace norm |
| --- | ---: | ---: | ---: | ---: | ---: |
| $T,T$ | .130392327479 | .151306676243 | .144900036686 | .286225009172 | .286272761539 |
| $T,U,T+U$ | .026429374413 | .033594284494 | .030035803271 | .128754475409 | .128757590308 |
| $T,2T,3T$ | .026429374413 | .033594284494 | .030035803271 | .128754475409 | .128757590308 |

Values are rounded. [Outward bounds](relation.txt) enclose each number in an interval of width $10^{-15}$. The two triples agree exactly in the limit. Arbitrary larger arrays with overlapping relations need a different sum.

## 2. Three lists of frequencies

Write $l(t)$ for the carrier on $L$ and $r_\pm(t)$ for the carrier on $R$ at each source. The two left vectors agree. The compressed generator has no hopping there, so its launched functions remain at vertex zero. In the [plane formula](../Draft-R477/Main.md), $V$ and $SV$ applied at zero involve only the reference phase. Thus the single-probe cross operator at a known tick is

```math
 \frac12\begin{pmatrix}1&\overline{Y(t)}\\X(t)&Z(t)\end{pmatrix},
\qquad X=\langle l|r_+\rangle,\quad Y=\langle l|r_-\rangle,\quad Z=\langle r_-|r_+\rangle .
```

The letters $X,Y,Z$ here name overlaps. For $B=X,Y,Z$ write $B(t)=\sum_k c^B_k\exp(i t k\cdot\theta)$. The three frequency supports are disjoint and individually invariant under negation. The left angle belongs to $\sqrt6$. The positive right angles belong to $\lambda=\pm\sqrt{10-28\delta/3}$, $\delta=\pm1$. The negative right angles belong to $\nu=\sqrt6-2\tau$, $\tau=\pm1$. In each case $\cos\theta_\gamma=(8+\gamma)/16$.

Use left and right eigenvalue indices $\gamma,\gamma'$ for the bra and ket in the overlap. The choices are $(\sqrt6,\lambda)$ for $X$, $(\sqrt6,\nu)$ for $Y$ and $(\nu,\lambda)$ for $Z$. For each $\epsilon,\eta=\pm1$ put

$$
 k=-\epsilon e_\gamma+\eta e_{\gamma'},\quad
 h=\gamma/8,\quad g=\gamma'/8,\quad
 P=\sqrt{1-(1+h)^2/4},\quad Q=\sqrt{1-(1+g)^2/4}.
$$

Then all coefficients are real and equal to

$$
 c_k=D\left(\frac12+\frac{\epsilon(h-1)}{4P}\right)
       \left(\frac12+\frac{\eta(g-1)}{4Q}\right)
       +\frac{\epsilon\eta}{8PQ}(E-hgD).
$$

To verify this, project the launch $u|0\rangle$ onto the respective compressed eigenspaces. Let $D$ be the inner product of those two projected vectors, and $E$ the same inner product with $V^\dagger S_{\rm bra} S_{\rm ket}V$ inserted. A signed plane coefficient acts by $fV+jSV$, where $j=\epsilon(1+i)/(4P)$ and $f=1/2-\epsilon(1+ih)/(4P)$. Contract the two plane coefficients, using $f+hj=1/2+\epsilon(h-1)/(4P)$ and the corresponding expression on the ket side. This gives the displayed formula.

For explicit scalars set $\xi=7/(3\sqrt6)$, $\beta=\sqrt{5/54}$ and

$$
 w=\frac{1+(\sqrt6-2\delta\xi)/\lambda}{4},\qquad
 \rho=\frac{\xi+(\sqrt6\xi-2\delta)/\lambda}{4},\qquad
 \zeta=\frac{\beta(1+\sqrt6/\lambda)}{4}.
$$

* For $X$, use $D=w,E=3w/4$.
* For $Y$, use $D=1/2,E=3/8$.
* For $Z$, use $D=(w+\tau\delta\rho)/2$ and $E=D-\tau\delta(5\rho/36+\sqrt5\zeta/18)/2$.

Indeed in the active spin sector $\chi,\alpha_4$ are the real Pauli matrices with $K=(7\chi+\sqrt5\alpha_4)/3$. The positive right projected vector is $u'(|0\rangle+\delta|1\rangle)$ with $u'=(I+(K-2\delta\chi)/\lambda)u/4$. The three scalar contractions of $u'$ against $u,\chi u,\alpha_4 u$ are $w,\rho,\zeta$. The negative right projected vector is $(u|0\rangle+\tau\chi u|1\rangle)/2$. With one left branch, on the launch bra the route contraction contributes $3/4$ because only route 1 changes sign there. For two right branches the route contraction is

```math
 V^\dagger S_{R,-}S_{R,+} V =
 I-|1\rangle\langle1|_z\left(5I/36+\sqrt5\,\chi\alpha_4/18\right) .
```

This follows by multiplying the two fourth-route involutions at vertex one. It is the extra term that enters $Z$.

By the [phase independence proof](../Draft-R477/Angles.md) a tuple survives precisely when $\sum_j r_j\otimes k_j=0$. Projecting onto any one angle gives a relation with entries $0,\pm1$. Thus every surviving tuple has $k_j=d_j k$ for one common $k$, including zero. Disjoint supports force all factors in a nonconstant term to come from the same overlap. Only the all-left diagonal uses zero in every factor. Define

$$
 M_B(a,b)=\sum_k (c^B_k)^a(c^B_{-k})^b .
$$

Reversal of every frequency interchanges $a,b$ and leaves the sum unchanged. Therefore $x=M_X(a,b),y=M_Y(a,b),z=M_Z(a,b)$, including the conjugation of $Y$.

## 3. Strict inequalities at every order

Take $a\ge b\ge1$, $t=b-1$ and $r=a-b$. A pair of opposite frequencies with coefficients $f,g$ contributes $fg(fg)^t(f^r+g^r)$. The [integer calculation](relation.py) certifies the following strict upper bounds using outward rounding on a $2^{-192}$ grid. Each pair is counted once.

| List | Largest coefficient magnitude | Largest product magnitude | Sum of product magnitudes |
| --- | ---: | ---: | ---: |
| $X$ | .322 | .039 | .066 |
| $Y$ | .355 | .039 | .076 |
| $Z$ | .320 | .047 | .073 |

For each list separate its two largest pairs by product magnitude, ordering each pair by decreasing coefficient. Both coefficients in each of those pairs are positive. In the coordinates $(\sqrt6,\lambda_1,\ldots,\lambda_4,\nu_1,\nu_2)$ numbered from zero, the leading pairs use axes $(0,3),(0,1)$ for $X$, $(0,6),(0,5)$ for $Y$, and $(6,3),(5,1)$ for $Z$. Take $\delta$ then the sign of $\lambda$ in order $+,-$ in each index, and $\tau$ in the same order.

* The first $X$ pair alone contributes above $.038(.038)^t(.321)^r$. Its tail beyond the first two pairs has total absolute product below $.002$ and coefficient magnitudes below $.062$. Thus $x>0$.
* Each coefficient of the first $Y$ pair exceeds its $X$ counterpart. The second $Y$ pair contributes above $.035(.035)^t(.354^r+.101^r)$. This exceeds the bound $.027(.025)^t(.293^r+.086^r)$ for the second $X$ pair plus its entire tail. All $Y$ coefficients are positive. Hence $y>x$.
* The first $Z$ pair contributes above $.046(.046)^t(.319)^r$. Beyond its first two pairs the sum of absolute products is below $.004$, with coefficient magnitudes below $.088$. Therefore $z>.038(.046)^t(.319)^r$.

The table gives $x<.132(.039)^t(.322)^r$ and $y<.152(.039)^t(.355)^r$. Multiplication proves $`xy<z`$ since $.132\cdot.152<.038$, $.039^2<.046$ and $.322\cdot.355<.319$. Also $z<.146$. [Lean](Relation.lean) checks this determinant implication and selected inequalities below, conditional on their stated inputs.

## 4. Reading the basis and helping the phase

Let $P$ project onto the two display words $L^n,R^n$. For either basis source the display density is a direct sum over pairs of complementary words. All diagonal entries are $p_0$. In an off-diagonal entry each transition from $L$ to $R$ selects the overlap $X$ for a positive source or $Y$ for a negative source. Reversal selects its conjugate. The same frequency argument forces transitions on all devices or none. For a pair whose transition directions agree with $j$ signs of $d$, the two respective off-diagonal entries are $p_0 M_X(j,n-j)$ and $p_0 M_Y(j,n-j)$. They are real. In particular

```math
 PD_+P=p_0\begin{pmatrix}1&x\\x&1\end{pmatrix},\qquad
 PD_-P=p_0\begin{pmatrix}1&y\\y&1\end{pmatrix}.
```

Every pair block is positive definite. For $B=X,Y$ the coefficient absolute sum is less than $1.002$ by the integer check, so $|M_B(j,n-j)|\le1.002(.355)^{n-1}<1$. The largest possible total variation between the two outcome laws of a display measurement is consequently

```math
 V_{\rm all}=\tfrac12\|D_+-D_-\|_1=
 \frac{p_0}{2}\sum_{j=0}^n {n\choose j}|M_X(j,n-j)-M_Y(j,n-j)|.
```

Measuring in the symmetric and antisymmetric word pairs attains this directly. The share from $P$ is $p_0(y-x)$. Denote the rest by $V_\perp$.

**A local way to attain the trace norm.** For display effects $E_l$, record the result and undo the phase of $\mathrm{Tr}(E_l C)$ on the source. The restored coherence multiplier is $q=\sum_l|\mathrm{Tr}(E_l C)|$. Use transverse Pauli $Y$ on the first display and $X$ on all other displays, in their ordered $L,R$ bases. Keep only the product of the $n$ outcomes. On $P$ the product observable is Pauli $Y$. The two traces are $p_0[(1+z)\pm i(y-x)]/2$ up to their ordering. Thus $`q=\|C\|_1`$. Every full list of local outcomes is uniform for either basis source, since each complementary-word cross term in $D_\pm$ is real and the measurement gives it an imaginary phase. The recovery uses a single parity bit.

**Sharp information cost.** Restrict here to display measurements followed by outcome-dependent source phase corrections. Among the measurements reaching $`q=\|C\|_1`$, the best available total variation is exactly $V_\perp$. Conversely the measurements reaching $V_{\rm all}$ have at best $`q=\mathrm{Tr}\,C`$.

To prove this, compress each effect to $P$ and write it as $\alpha(I+vX+wY+uZ)$ in that pair. Omit zero compressions. Here $\alpha>0$, $v^2+w^2+u^2\le1$, the weights sum to one and the weighted vectors sum to zero. Define

```math
 s=1+z,\quad d_*=y-x,\quad A=x+y,\quad B=1-z,\quad
 N^2=s^2+d_*^2=A^2+B^2+4\Delta,\qquad N>0 .
```

With $L=Av+Bu$, the contribution to $q$ is $p_0\alpha m$ where $`m^2=(s+L)^2+d_*^2w^2`$. The following identity gives a supporting bound for every effect.

```math
 (N^2+sL)^2-N^2m^2
 =d_*^2\big(N^2(1-w^2)-L^2\big)
 \ \ge\ 4\Delta d_*^2(1-w^2).
```

The inequality follows from Cauchy and the ball bound. Since $`|L|<N`$, $`0<N^2+sL\le2N^2`$. Hence $Nm\le N^2+sL$, with equality precisely at $w=\pm1$. Summing proves the trace-norm bound, and equality forces $v=0$ on every effect, losing the entire $P$ contribution to basis discrimination. The remaining contribution cannot exceed $V_\perp$ by the triangle inequality. Measure $Y$ within $P$ and the symmetric and antisymmetric pairs outside it to attain both bounds. In the other direction full basis discrimination requires $\sum\alpha|v|=1$, hence every compressed effect lies along $X$ and $m=s+L$ since $s>A$. Summation gives only the trace.

For any intermediate measured variation $V$, factoring the left side of the displayed inequality gives $`N^2+sL-Nm\ge \Delta d_*^2 v^2/N^2`$. Use $\sum\alpha v^2\ge(\sum\alpha |v|)^2$ and $`V\le V_\perp+p_0d_*\sum\alpha|v|`$ to obtain

```math
 \|C\|_1-q\ \ge\
 \frac{\Delta}{p_0 N^3}\max(0,V-V_\perp)^2 .
```

| Counts | $V_{\rm all}$ | $V_\perp$ at full phase recovery | Loss |
| --- | ---: | ---: | ---: |
| $T,T$ | .015352979726 | .010124392535 | .005228587191 |
| Either triple | .005208858342 | .004313244582 | .000895613760 |

These are total variations. Equal-prior accuracy is $(1+V)/2$. Full phase recovery in this table means reaching the optimal retained multiplier, which is strictly below one.

## 5. Exact recovery with a failure flag

Allow an arbitrary successful branch of a quantum operation on source and displays. Require that on success it recover any input, including a qubit entangled with a passive external reference. The largest success probability is still $p_0$.

Test with a normalized Bell pair. Write $|++\rangle,|--\rangle$ for the matching reference-source labels, and $e=L^n,f=R^n$. Set $v_+=e+xf$, $v_-=e+yf$. After suppressing the common factor $p_0/2$, the part supported in $P$ is a sum of three positive parts.

1. The outer product of $|++\rangle v_+ + |--\rangle v_-$ with itself.
2. $\Delta$ times the outer product of $(|++\rangle+|--\rangle)f$ with itself.
3. The two product projectors on $|++\rangle f,|--\rangle f$ weighted by $1-x^2-\Delta,1-y^2-\Delta$ respectively.

Both last weights are strictly positive by Section 3. Outside $P$ the state is diagonal on the reference-source labels with positive definite display blocks. A successful operation restoring a pure Bell pair must kill every positive product component. A product input across the reference cut stays separable under the operation, and a positive summand of a pure Bell output has support only in that Bell line. Thus every successful Kraus operator kills both source labels on $f$ and the entire complementary display subspace. This also kills term 2. Only $e$ can contribute, so success has probability at most $p_0$. Selecting the all-left display word attains it exactly. The extra coherence from a minimal clock relation increases deterministic fidelity while leaving this exact heralded probability unchanged.

## 6. Check against the motion

[relation.py](relation.py) uses only integer intervals for the limiting bounds and coefficient inequalities. A separate NumPy calculation propagates all 20 carrier components on each of the four active source and display branches. It compares all entries of the single-device cross matrix at ticks 0 through 256. Next it averages products of those matrices for windows of length 65,536 starting at zero. For the two-counter sum it uses a zero-padded linear convolution over $T+U$. An independent finite spectral sum agrees entrywise within $4\cdot10^{-11}$ in all three tests.

| Counts | Finite trace | Finite trace norm | Trace norm of the difference from the limit |
| --- | --- | ---: | ---: |
| $T,T$ | $.2868540224-.0003788861i$ | .2869940135 | .0008589761 |
| $T,U,T+U$ | $.1291539477-.0001809103i$ | .1292022479 | .0004665950 |
| $T,2T,3T$ | $.1289171731-.0000068149i$ | .1291056844 | .0005442047 |

The finite traces differ visibly from their limits. Their residuals exceed the small assistance gains in Section 1. A direct average at this window size alone cannot certify those gains. The interval proof uses the exact limiting frequencies. All these results concern the given controlled walk and the specified access to its displays.
