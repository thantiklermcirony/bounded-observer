# The price of a finite phase reference

[Overview](../README.md) · [R89 event protocol](../../R89/Witness/README.md) · [Check](check.py) · [Replay output](results.txt)

**Two adjacent energy levels suffice for a high-power event test when both arms use the same finite reference.** They do so partly because the raw measurement loses information. To compare the detector against a separately supplied *ideal* raw measurement under the same conservative calibration rule, three consecutive available levels suffice and two fail. These are event tests. Neither guarantees a correct conditional histogram.

For a fixed benchmark the cost of removing the external phase standard has an exact leading term. With $L$ consecutive reference levels the best contrast against the ideal benchmark is

$$
0.318515585615\ldots-\frac{28.05761894\ldots}{L^2}+o(L^{-2}).
$$

The formula below specifies the constants exactly. The expansion concerns large $L$. For small $L$ use the finite certificates.

## 1. What is physically supplied

Take the R89 depth-16 pure clock and settings $0,1/8$. In energy units of one step the probe has levels $j=0,\dots,16$ with probabilities $b_j=2^{-16}\binom{16}{j}$. Choose phases so the first probe has positive amplitudes. The second multiplies them by

$$
e_j=\exp(i(j-8)\delta),\qquad
\delta=2\arctan(1/8),\qquad
\exp(i\delta)=(63+16i)/65 .
$$

Conjugation and overall phase are immaterial. The characteristic function $P(t)=\sum_j b_j\exp(i(j-8)t)=\cos^{16}(t/2)$ gives

$$
F=P(\delta)=(64/65)^8,\qquad r=F^2.
$$

Supply a fresh setting-independent reference with levels $\ell=0,\dots,L-1$ in the same units, initialized with amplitudes $\sqrt{p_\ell}$. A common unknown time offset acts on the product. The probe has evolved relative to the reference. If the setting only advances the two together, every allowed detector is blind to it. Independent random phases would also destroy the resource.

Allow any binary effect commuting with **total** energy. This assumes arbitrary control within each degenerate sector. Reference phases can be absorbed into that control. A mixture cannot improve the maximum of a fixed linear contrast, by decomposing into pure preparations and bounding each term. No preparation mechanism, phase locking cost, repeatable reuse or gate accuracy follows from this assumption.

## 2. Exact reduction and finite certificates

For total energy $N$ write

$$
q_N=\sum_j b_jp_{N-j},\quad a_N=\sum_j b_j p_{N-j}e_j,\quad z_N=a_N/q_N .
$$

Use zero extension for $p$, and omit empty sectors. Discarding inter-sector coherence leaves two subnormalized pure states per sector. Each has mass $q_N$ and their normalized overlap is $z_N$. Let $Z_i$ be the unconditional chance of the designated detector event at setting $i$.

Fix $`0<c<1`$ before optimizing the reference. The ideal benchmark is $c=r$. Define

$$
R(z)=\sqrt{(1+c)^2-4c|z|^2},\qquad
f(z)=\frac{R(z)+c-1}{2}.
$$

For each pair of normalized sector projectors $\rho_0,\rho_1$, take the positive eigenspace of $c\rho_0-\rho_1$, choosing zero on its kernel. Its trace difference is $c-1$ and the determinant on a two-dimensional span is $-c(1-|z_N|^2)$. Diagonalizing gives

$$
D(c,p)=\max_{\rm effect}(cZ_0-Z_1)=\sum_N q_N f(z_N).
$$

The maximizing event has

$$
Z_0=\sum_N\frac{q_N}{2}\left(1+\frac{1+c-2|z_N|^2}{R(z_N)}\right),\quad
Z_1=cZ_0-D(c,p).
$$

Indeed $Z_0$ is the derivative with respect to $c$ by optimality of the effect and differentiability of the displayed maximum. Collinear sectors contribute zero to both rates.

The function $f$ is strictly concave on the complex unit disk, seen as a real disk, since it composes a strictly concave quadratic with an increasing concave square root. Its perspective $q f(a/q)$ extends continuously to $(0,0)$ on $|a|\le q$. Thus $D$ is concave in $p$. Reversal conjugates overlaps while reversing the sector order, so some maximizer is symmetric.

Here is a checkable upper bound for **every** $L$. At any trial $p$, extend $z_N=0$ in empty sectors and set

```math
g_\ell=\sum_{j=0}^{16} b_j
\left[\frac{c-1}{2}+
\frac{(1+c)^2-4c\mathrm{Re}(\overline{z}_{j+\ell}e_j)}
{2R(z_{j+\ell})}\right].
```

The tangent of $f$ at $z_N$, multiplied by the new sector mass, yields $`D(c,p')\le \sum_\ell g_\ell p'_\ell`$ for every $p'$, with equality at $p$. Consequently

$$
D(c,p)\le D_L(c):=\max_{p'}D(c,p')\le\max_\ell g_\ell.
$$

Run `python -B check.py` with NumPy. A numerical Newton search proposes symmetric weights. The certificate separately rounds them to integers, normalizes, and encloses every square root by integer square roots at scale $10^{21}$. All other certificate operations use rational arithmetic. The tangent numerator is nonnegative, so the lower root bounds its quotient from above. The search trajectory has no role in validity. Selected enclosing intervals for $D_L(r)$ are

| $L$ | Lower | Upper |
| ---: | ---: | ---: |
| 1 | 0 | 0 exactly |
| 2 | 0.0429743029 | 0.0429743030 |
| 3 | 0.1118362523 | 0.1118362524 |
| 4 | 0.1591928302 | 0.1591928303 |
| 8 | 0.2276959539 | 0.2276959540 |
| 16 | 0.2763853045 | 0.2763853046 |
| 32 | 0.3025650089 | 0.3025650090 |
| 64 | 0.3133924030 | 0.3133924031 |

At $L=1$ all sectors are collinear. For $L=2$ symmetry forces the equal mixture of energy probabilities to be optimal, meaning a pure equal-amplitude reference. For $c=r$ and $L=3,4$, equal probability on the two endpoints with nothing in between is exactly optimal. In both cases the code verifies every interior tangent lies strictly below the achieved value. The endpoint tangents are equal by reversal and average to that value. Here $L$ counts **available consecutive levels**, including any holes. Two occupied levels separated by two steps use span three.

### Each extra available step helps, and the optimum is unique

For every fixed $`0<c<1`$, $D_{L+1}(c)>D_L(c)$. Embed an optimal distribution for $L$ levels in $L+1$ levels and average it with its one-step translate. Each alone has the same contrast. If the original lowest occupied level is $s$, sector $s+1$ has positive mass in both. Its overlap for the translate is $e_0$, whereas the original includes a positive contribution from $e_1\ne e_0$. A convex combination of unit phases containing $e_1$ cannot equal $e_0$. Hence the perspective inequality is strict there.

It follows that every optimal distribution uses both endpoints. Moreover, successive occupied levels have distance at most 16. A larger separation splits the sectors into disjoint groups, so the value would be a weighted average of contrasts on strictly shorter spans.

Suppose $p,p'$ both maximize. In each sector with positive masses for both, the overlaps must coincide by strict concavity of $f$ applied to their midpoint. Set $`\lambda=p'_0/p_0`$. If $d$ is the first level with $`p'_d\ne\lambda p_d`$, sector $d$ receives a positive contribution from earlier levels by the distance bound for whichever distribution occupies $d$. Those earlier contributions are proportional and their common normalized overlap differs from $e_0$ because $e_j\ne e_0$ for $1\le j\le16$. Adding different relative weights of $e_0$ then gives distinct overlaps at $d$, a contradiction. Thus $p'=\lambda p$ and normalization fixes $\lambda=1$. This proves uniqueness of the energy probabilities of the pure optimum and, by reversal, symmetry. Detector actions on unused subspaces and reference phases are not unique.

## 3. Sharp cost for large references

The unrestricted maximum is $D_\infty(c)=f(F)$, either by the same two-state calculation or by combining Jensen's upper bound with the construction below. Put $`R_*=R(F)`$ and let $T=j-8$ have the centered binomial law. Its weighted first moment is

$$
\mu=\mathbb E[T\sin(T\delta)]=-P'(\delta)=8\tan(\delta/2)F=F .
$$

For each fixed $`0<c<1`$,

```math
\lim_{L\to\infty}L^2[D_\infty(c)-D_L(c)]
=\frac{4\pi^2 c\mu^2}{R_*}.
```

**A bound applying to any reference.** For $d=|z|^2-F^2$, direct rationalization gives

```math
f(F)-f(z)=\frac c{R_*}d+
\frac{4c^2d^2}{R_*[R_*+R(z)]^2}.
```

Since $\sum q_N z_N=F$, the weighted first term sums to $`(c/R_*)\sum q_N|z_N-F|^2`$. Write $n=N-8$, $`I_n=\mathrm{Im}\,a_{n+8}`$ and $Q_n=q_{n+8}$. Dropping positive terms leaves a lower bound $`(c/R_*)\sum I_n^2/Q_n`$, with zero at empty sectors.

Take any $m>8$, $M=L-1+2m$, $\alpha=\pi/M$, $C=(m/(m-8))^2$, and $K=2\mu/C$. Let $u(x)=-K\alpha\cot(\alpha(x+m))$ over $-8\le x\le L-1+8$. Completing the square bounds the sum below by

$$
\sum_n(2I_nu(n)-Q_nu(n)^2)
=\sum_\ell p_\ell\mathbb E[2\sin(T\delta)u(\ell+T)-u(\ell+T)^2].
$$

Fix $\ell$ and put $X=\ell+m$. The derivative $u'$ is a positive multiple of $\csc^2$, convex between the poles, so $u(\ell+t)-u(\ell-t)\ge2t u'(\ell)$ for $0\le t\le 8$. Symmetry and $\sin(t\delta)\ge0$ in this interval give $\mathbb E[\sin(T\delta)u(\ell+T)]\ge\mu K\alpha^2\csc^2(\alpha X)$. Concavity of sine between its zeros and $\min(X,M-X)\ge m$ give $\sin(\alpha(X+T))\ge(1-8/m)\sin(\alpha X)$. Hence

$$
\mathbb E[u(\ell+T)^2]\le K^2\alpha^2[C\csc^2(\alpha X)-1].
$$

The $\csc^2$ terms cancel. The deficit is at least $`(c/R_*)K^2\alpha^2`$ for every $m>8$. Taking $m=9+\sqrt L$ proves the requisite lower limit.

**Matching construction.** Let $H=L+1$, $\beta=\pi/H$ and $p_\ell=2\sin^2(\beta(\ell+1))/H$. The finitely many edge sectors outside $8\le n\le L-9$ carry $O(\beta^3)$ mass in total, so even their full contribution to the rationalized identity is $O(\beta^3)$. Inside, put $x=\beta(n+1)$ and $P_\pm=P(\delta\pm2\beta)$. Expanding the finite convolution gives

$$
H Q_n=1-P(2\beta)\cos(2x),\quad
H I_n=-\frac{P_--P_+}{2}\sin(2x),
$$

$$
H\mathrm{Re}(a_{n+8}-FQ_n)=
\left[FP(2\beta)-\frac{P_-+P_+}{2}\right]\cos(2x).
$$

Uniformly inside, $H Q_n=2\sin^2x+O(\beta^2)$ is comparable to $\sin^2x$, since $P(2\beta)$ tends to one and $\sin x$ is bounded below by a constant times $\beta$. The coefficient of $-\sin(2x)$ is $2\mu\beta+O(\beta^3)$, and the last bracket is $O(\beta^2)$. Therefore

$$
I_n^2/Q_n=\frac{8\mu^2\beta^2\cos^2x+O(\beta^4/\sin^2x)}{H}.
$$

Both $`Q_n(\mathrm{Re}\, z_{n+8}-F)^2`$ and $Q_n(|z_{n+8}|^2-F^2)^2$ are $O(\beta^4/(H\sin^2x))$, using $`|\mathrm{Im}\, z_{n+8}|=O(\beta/\sin x)`$. The error sums are $O(\beta^3)$ by $\sum\csc^2x=O(\beta^{-2})$, from the linear lower bound for sine at either end. The sum of $\cos^2x$ inside is $H/2+O(1)$. Inserting these estimates gives the sine reference deficit $`4c\mu^2\beta^2/R_*+O(\beta^3)`$, matching the lower limit. This proves leading-order optimality only.

## 4. What two levels can demonstrate

Define the raw measurement carefully. A fixed count-only channel receives a raw outcome, applies the same stochastic rule in either setting, and has no side information. If $r_i$ is the probability of raw zero and $k$ the channel response at zero, then $Z_0\le r_0 k+1-r_0$ and $Z_1\ge r_1 k$. In particular, $r_0=1$ implies $Z_1\ge r_1 Z_0$. The following tests use exactly this event implication. They do not demand the R89 target for accepted counts or the R89 acceptance rate.

### A calibration possible with the very same reference

Use separate launches for calibration. In each total-energy sector project onto the normalized first probe-reference vector. Report only whether this projector clicked, calling a click raw zero. Erase $N$ before any counted channel can see it. This invariant measurement has

$$
r_0=1,\qquad r_1=a:=\sum_N q_N|z_N|^2
=r+\sum_N q_N |z_N-F|^2>r.
$$

The strict inequality follows because the lowest occupied sector has unit overlap modulus while $F<1$. Every invariant effect with $r_0=1$ must act as identity on this whole support, since its complement is positive and has zero expectation there. Thus $a$ is the smallest attainable $r_1$ at $r_0=1$ for this pure reference. Using $r$ in the contrast against this particular counted channel is conservative. An ideal raw arm with $r_1=r$ would require a different resource. Revealing the sector label, preserving a residual quantum state, or providing any other setting information changes the counted model.

Use the [R89 conservative rule](../../R89/Witness/README.md) with $n=12000$ trials in each of four independent arms, $e=0.02$, stable Bernoulli rates, hidden settings, a prespecified event, and every launch recorded. The null false rejection bound is $4\exp(-2ne^2)<0.000271$. Under the model alternatives $\hat r_0=1$ exactly. Rejection is then equivalent to

$$
X=(\hat r_1-e)(\hat Z_0-2e)-\hat Z_1-e>0 .
$$

Clipping makes no difference here. Two negative factors produce at most $`2e^2<e`$, and a clipped upper bound of one cannot be beaten.

Take $L=2$, $p=(1/2,1/2)$. Design the detector at fixed $c=a-e$ computed **before** data collection. This maximizes the expected value of $X$ for this reference. The predicted rates are

| Raw $a$ | Detector $Z_0$ | Detector $Z_1$ |
| ---: | ---: | ---: |
| 0.9855203620 | 0.4881307627 | 0.3691724165 |

Independence gives $\mathbb E X=D(a-e,p)-2e(a-e)-e>0.043$. Flipping a single trial changes $X$ by at most $0.96/n$, $0.98/n$, or $1/n$ in the respective random arms. Expose the independent trials successively. The resulting change in conditional expectation is centered with conditional range at most the corresponding bound. The Bernoulli centered exponential-moment argument in R89, rescaled to that range and iterated, yields

$$
\Pr(X\le0)\le
\exp\left(-\frac{2n(0.043)^2}{0.96^2+0.98^2+1}\right)<2.1\times10^{-7}.
$$

At $L=1$ the joint invariant states are identical. A channel ignoring the raw input reproduces any such binary detector. Two is therefore the minimum consecutive span for high power under this calibration. The coefficient $a-e$ depends on the prescribed reference. The fixed-$`c`$ global optimization in Sections 2 and 3 does not assert that the same reference optimizes a variable-coefficient objective.

### If the comparison arm is instead ideal

For comparison only, suppose independent calibration launches with $r_0=1,r_1=r$ are physically supplied. Retain the same offsets, sample sizes and rule. With at most two adjacent levels, for every allowed detector,

$$
\mathbb E X\le D_2(r-e)-2e(r-e)-e<-0.011.
$$

Independence gives $`\mathrm{Var}\,X\le v=3/(4n)+1/(16n^2)`$ by expanding the product variance and bounding each mean factor by one in modulus. The one-sided variance bound gives $\Pr(X>0)\le v/(v+0.011^2)<0.341$. This follows by applying Markov's inequality to $(X-\mathbb E X+v/0.011)^2$.

At $L=3$, $p=(1/2,0,1/2)$ and $c=r$, the rates are approximately $Z_0=0.3548237442$, $Z_1=0.1650354378$. On the event that $\hat r_1,\hat Z_0$ are each no more than $e$ below expectation and $\hat Z_1$ is no more than $e$ above,

$$
X\ge (r-2e)(Z_0-3e)-Z_1-2e>0.013.
$$

The probability of rejection is at least $1-3\exp(-2ne^2)>0.99979$. Three levels are therefore the minimum span for power above 0.99 **under this particular ideal-arm calibrated rule**. A different test, exact known calibration in place of measured frequencies, or different trial counts can change that minimum.

These are prospective calculations under ideal quantum operations. No data were collected. A positive result would distinguish the specified classical record from a retained coherent degree of freedom, with an explicit resource budget. It would not by itself distinguish physical theories.
