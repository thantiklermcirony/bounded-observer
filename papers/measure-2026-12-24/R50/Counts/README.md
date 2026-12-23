# Two signs at the center before time π

**R50 · A finite communication budget after a pair of records has frozen**  
[Exact checks and packet replay](check.py) · [Results](results.txt)

A receiver can collect two spatially extended records with **22,209 local channels**. The example finishes before $s=3.14011$ when both records are available by $s=2.6$ and the signal speed is one. A terminal reads a weighted cell average. It never evaluates the field at a point.

| Bits per cell per record | Bits carried for both records | Sum of both absolute errors, without overflow | Probability of any sign error, tie or overflow |
|---:|---:|---:|---:|
| 30 | 1,332,540 | $<5.423/R^2$ | $<2.61\cdot10^{-9}$ |
| 37 | 1,643,466 | $<0.043/R^2$ | $<1.92\cdot10^{-9}$ |

These are conditional upper bounds. The construction assumes access to commuting frozen fields, calibrated local amplifiers, enough parallel channels and a stated bound on processing latency. It gives no microscopic implementation or energy cost for those devices.

## 1. Inputs

Work on $[-\pi,\pi]^3$ with measure $d\mu=d^3x/(2\pi)^3$ and $`0<R\le1/2`$. Condition on each fixed preparation of the incoming signal for all means, variances, Gaussian laws and tail estimates. The decoder does not receive the preparation label. Since the same failure bound holds for every allowed label, it also holds after averaging over the labels.

In each slot let $X(h)$ be a real linear Gaussian record on real $H^2$ tests. Suppose all requested readings in both slots commute and have joint statistics, with

```math
 |\mathbb E X(h)|\le(1200/R^2)\int |h|\,d\mu,\qquad
 \mathrm{Var}\,X(h)\le\sqrt{S_0 S_1}+8\nu S_0+
   \frac{S_0+2S_1/L^2+S_2/L^4}{4\nu I^2}.
```

Here $`(S_0,S_1,S_2)=(\|h\|_2^2,\|\nabla h\|_2^2,\|\Delta h\|_2^2)`$, $\nu=1/(2R)$, $L=6/R$ and $I=0.32R$. Define

```math
 f(x)=cR^{-3}(1-|x|^2/R^2)_+^3,\qquad c=315\pi^2/8.
```

The two means of $X(f)$ have the desired opposite signs and magnitudes above $330/R^2$ by hypothesis. The decoder reports the two sums and their signs. It does not assume the signs when decoding.

Radial integration uses $\int_0^1 u^2(1-u^2)^3du=16/315$, so $`\int f\,d\mu=1`$. The first two derivatives join continuously to zero at the boundary. With $u=|x|/R$, the radial Laplacian inside is $cR^{-5}(-18+60u^2-42u^4)$. Integrating the squares gives
$$
 (R^3 S_0,R^5 S_1,R^7 S_2)(f)
 =c(64/143,864/143,1440/11).
$$
Substitution bounds the standard deviation of **the entire scaled sum** $R^2X(f)$ by $54.90$. No independence between cells or slots is needed.

## 2. Compact local tests

Take $n=16$, $a=R/n$. Let $B(t)=\exp[-1/(t(1-t))]$ on $(0,1)$ and zero otherwise. Let $D(t)=\int_{-\infty}^t B/\int_{\mathbb R}B$ and $\phi(t)=1-D(|t|)$. This smooth tent vanishes for $|t|\ge1$. Symmetry gives $\phi(t)+\phi(1-t)=1$ on $[0,1]$. Set
$$
 w_j(x)=\prod_{i=1}^3\phi(x_i/a-j_i),\qquad h_j=f w_j.
$$
Keep the integer triples satisfying $`\sum_i\max(|j_i|-1,0)^2<n^2`$. This is exactly the intersection test between the open support cube and open ball. The script counts $M=22209$ such triples. At most eight weights are positive at any one position. They sum to one on the ball, so $\sum_j X(h_j)=X(f)$ as random variables. A local reading preserves the **unnormalized** weight of its cell, even for a narrow intersection near the boundary.

The normalizer $\int B$ is at least $e^{-4.5}/3$ by integrating over $[1/3,2/3]$. Also $|B'|\le16 e^{-4}$ since $r^2e^{-r}$ decreases for $r=1/[t(1-t)]\ge4$. Thus $|\phi'|\le5$, $|\phi''|\le80$. The product rule and cube volume give
$$
 (R^3 S_0,R^5 S_1,R^7 S_2)(h_j)
 \le U(1,D_1^2,D_2^2),
$$
componentwise, where

```math
 U=\frac{315^2\pi}{64n^3},\quad D_1=6+5\sqrt3\,n,\quad
 D_2=18+60\sqrt3\,n+240n^2 .
```

Indeed the corresponding suprema for $f,R\nabla f,R^2\Delta f$ are at most $cR^{-3}$ times $1,6,18$, respectively. The normalized cube volume is $a^3/\pi^3$. Inserting these bounds into the variance envelope gives standard deviation below $4300$ for each scaled terminal value $u_j=R^2 X(h_j)$, with $|\mathbb E u_j|\le1200$.

## 3. Finite amplification and packet format

Assume one amplifier per test and slot returns $u_j$ within half a code step up to the indicated range, and signals saturation outside the range. More precisely, the converter acts as if it adds an error of magnitude at most $\Delta/2$, rounds to the nearest multiple $k\Delta$, then flags $|k|\ge2^{b-1}$. Take $b=30$ or 37 and $\Delta=2^{17-b}$. A receiver that saturates early or adds larger noise requires another calculation. All deterministic errors may align.

Transmit $k+2^{b-1}$ in $b$ bits. Reserve zero for overflow. The center subtracts the offsets and adds the integers exactly with 52 signed bits per slot since $M<2^{15}$. On any overflow report failure. Otherwise reconstruct $\Delta\sum k/R^2$ for each record. Its absolute error is at most $M\Delta/R^2$.

An overflow needs $|u_j|\ge65536-\Delta$, more than 14 standard deviations from its mean. The two-sided Gaussian bound and a union over both slots give probability $\le4M e^{-98}<3\cdot10^{-38}$. A wrong sign or tie without overflow requires a one-sided excursion in the original aggregate of at least $(330-M\Delta)/54.90$ standard deviations. This exceeds $5.96$ or $6.01$, respectively. For threshold $t>0$, integrating the Gaussian tail with the factor $x/t\ge1$ gives the one-sided bound $e^{-t^2/2}/(t\sqrt{2\pi})$. Sum the two tails and the overflow probability to obtain the table.

## 4. Routing the last cell

Place each terminal at $c_j=\alpha a j$, $\alpha=7/8$, a little inward from the cube center. Every point of its support lies within $(1-\alpha)R+\alpha\sqrt3 a<0.22R$ of the terminal. The actual route to the center has a better bound than adding two worst-case distances separately. Weighted Cauchy–Schwarz gives
$$
 (|x-c_j|+|c_j|)^2
 \le\frac{|x-c_j|^2}{1-\alpha}+\frac{|c_j|^2}{\alpha}
 = |x|^2+\frac{\alpha}{1-\alpha}|x-aj|^2
 \le R^2(1+21/256).
$$
Thus the longest path from a contributing region through its terminal to the center is shorter than $0.520104$. This includes the propagation delay **inside** the extended cell.

The physical input is a joint cell transducer for the two frozen tests. It can use their finite support, with data available at its terminal after the farthest-support delay plus at most $0.006$ for amplification and conversion. This is a locality and accuracy premise about an extended coupling. No collection of samples of a distribution at individual points is used. Wait until $s=2.6$ to start both slots. Allow one dedicated path per terminal transmitting at 12,500 bits per unit $s$, so even 74 bits need less than $0.006$. Channel identity gives the address. Assume synchronized, error-free delivery and straight paths at unit speed.

At the center a depth-15 balanced tree combines both sums and overflow flags in parallel. Budget $0.0005$ per level including internal routing and one more such interval for the decision. The aggregate processing budget is $0.008$. Hence all decisions arrive by
$$
 2.6+0.520104+0.006+0.006+0.008=3.140104<\pi.
$$
The [replay](results.txt) checks support counts, norm and tail bounds, timing, an adversarial rounding pattern and packed integer addition. It uses synthetic packets to test the transport logic. The Gaussian error estimate follows from the stated record bounds. The finite digital budget does not guarantee that an actual field amplifier or network can meet the assumed bandwidth, gain and latency simultaneously.
