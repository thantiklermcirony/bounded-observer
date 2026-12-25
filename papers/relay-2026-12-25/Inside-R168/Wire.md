# A wire that remembers phase

**R168 · A five-site decision, a distance law and a noise threshold**

[Overview](README.md) · [Interactive figure](index.html) · [Two-tick inference](Memory.md) · [All-time bound](Filter.md) · [Checks](Checks.md)

What if every unused site is already carrying a completely random bit? We give two laws with the same full one-tick statistics for occupation preparations and readouts. The same distant bit first becomes detectable at the same tick. With time the advantage changes sides.

| Ticks | Keep phase between contacts | Fully erase phase |
| ---: | ---: | ---: |
| 1–3 | 50% | 50% |
| 4 | 50.00024618% | 50.00024618% |
| 128 | 52.94004616% | 58.33254905% |
| 1,024 | 63.34667682% | 59.99999996% |

These are equal-prior chances of correctly reading a bit at the other end of five sites. [Exact rational propagation](five.py) verifies that erasure wins at ticks 5 through 437, then phase retention wins from tick 438 through 1,400. The tail argument below proves it stays ahead forever. **A receiver which observes only one step can choose the wrong law for its own records.**

We also solve a scaling question. For a family of longer wires the best single-site contrast remains bounded away from zero exactly when the independent phase erasure probability per site per layer is at most of order one over distance squared. This is specific to the mechanism below. It is not a universal noise law.

## 1. Physical specification

Take sites $0,\ldots,d$ with $d\ge2$. Each has states empty and occupied. Set

```math
z_0=z_d=1,\quad z_i=z=\frac{1}{4(d-1)}\ (0<i<d),\quad Z=\sum_i z_i=\frac94 .
```

These numbers set contact angles. The stationary reference on the physical sites is **uniform**. At the beginning write the equiprobable bit into site zero, leaving every other site independently uniform. At the end read only the occupation of site $d$ and use it as the guess.

Use the [isolated edge proposals](Reader.md) each tick. Independently on each selected edge, apply either idle or the following gate with equal probability. With $e_i$ the one-particle coordinate vectors define

$$
v_i=\frac{\sqrt{z_{i+1}}e_i-\sqrt{z_i}e_{i+1}}{\sqrt{z_i+z_{i+1}}},
\qquad R_i=I-2v_i v_i^\top .
$$

On the two occupied possibilities $10,01$ of **one particle**, use the corresponding two-dimensional block of $R_i$. On $00$ act as $+1$ and on $11$ as $-1$. This is an ordinary two-qubit gate and a Hermitian involution. Every selected matching after averaging its gate coins is a product of commuting orthogonal projections on observables. Hence the mean channel is self-adjoint, has spectrum in $[0,1]$, and can grow support by at most one edge per tick.

Before and after the layer, each site independently erases phase with probability $r$ by measuring occupation and forgetting the outcome. Otherwise that site is left alone. At $r=0$ the contact choices are still random. At $r=1$ all surviving data between ticks are occupation probabilities. Both models have exactly the same one-tick occupation transition matrix for **every diagonal input**, because the added dephasing leaves input and measured output probabilities unchanged. This also applies when measurement and re-preparation in that basis occur after every tick. Coherent inputs or other observables need not agree.

The gates, contact angles, discarded outcomes, tick and independent randomness are supplied. Order matters. Intermediate invasive occupation measurements can change the very quantity under test. The possibility of transport assistance by dephasing is well established in other settings, including [Plenio and Huelga](https://arxiv.org/abs/0807.4902). The predictions here concern this particular discrete experiment.

## 2. Exact reduction of a many-body signal

A sample of the contact gates is the fermionic lift of the corresponding product $U$ of one-particle reflections. This can also be checked by acting on ordered occupied subsets. The amplitude on a subset is an exterior product. An adjacent two-site block acts by its ordinary block when one site is occupied, by its determinant when both are occupied and by one on the empty pair. That is precisely the prescribed gate. A local phase erasure can be sampled by applying a random sign to the occupied state. This gives the same channel after forgetting the sign and is also a one-particle operation.

At half filling the unencoded reference is unchanged by every sample. In one-particle notation the matrix of occupation correlations starts as $I/2+(b-1/2)E_{00}$ for input $b=0,1$. Under a sampled product its evolved value is $I/2+(b-1/2)U E_{00} U^\dagger$. This follows by applying $U$ to each occupied orbital and averaging the independent original occupations. Number conservation leaves the one-site output diagonal. Thus the sample contrast is $|U_{d0}|^2$. It is always nonnegative, so averaging these contrasts also gives the optimal single-site trace distance.

Let $G$ be the average map $X\mapsto U X U^\top$ for **one contact layer without phase erasure**, on the $(d+1)$-dimensional one-body space. Let $D$ retain the diagonal of a matrix. Independent erasure on a layer multiplies each off-diagonal entry by the probability that neither endpoint is erased. Thus

```math
K=D+(1-r)^2(I-D),\qquad W=KGK,\qquad
\eta_{d,t}(r)=(W^t E_{00})_{dd}.
```

Here $\eta$ is the contrast, and bit success is $(1+\eta)/2$. $W$ is positive semidefinite and contractive for the Frobenius inner product. It also preserves positivity and trace as a matrix channel. We use both facts.

[wire.py](wire.py) compares the reduction with 120 full many-body products, then averages small matching networks exactly in the sense of summing every possible branch, using floating point. [noise.py](noise.py) computes the noisy law with a separate recurrence over proposal masks.

## 3. Why finite contrast is possible from a uniform background

Let $H$ be the mean one-particle amplitude for the contact layer. On an active pair the mean is $(I+R_i)/2$, the projection along $(\sqrt{z_i},\sqrt{z_{i+1}})$. Therefore $H$ is exactly the symmetric birth–death matrix in [Reader](Reader.md) with these $z_i$. Independence gives $\mathbb E U=H^t$ for $t$ contact layers. With no erasure,

$$
\eta_{d,t}(0)=\mathbb E |U_{d0}|^2\ge |H^t_{d0}|^2.
$$

The normalized vector $w_i=\sqrt{z_i/Z}$ is fixed, and the gap from one is at least $1/[36d(d-1)]$ by the path estimate in [Reader](Reader.md). In particular at every integer time

$$
t\ge t_d=\left\lceil36d(d-1)\log(45/2)\right\rceil
$$

the mean amplitude is at least $4/9-2/45=0.4$. Thus one-site success is at least 58%. The [transcript](wire.txt) uses twice the unrounded time bound before taking the ceiling. Repeating independently a fixed number of times suffices for any fixed target error above zero, with majority voting. Each repetition needs a newly prepared signal and independent contacts.

Conversely [Front](Front.md) with $p=1/2$ and $K=C=1$ in that paper's notation yields

$$
\eta_{d,t}(r)\le\exp[-d^2/(2t)]\qquad(t>0).
\tag{1}
$$

The full channel including erasure still has nonnegative spectrum by the sandwich form, and the physical input differs at one site only. This proves a matching **order** of travel time for fixed contrast at zero erasure, without a polarized corridor. The contact angles at the two ends depend on $d$ and approach weak mixing. That calibration, the reversible two-site phases and the repeated random gates are part of the model.

## 4. What remains forever

Every reflection appears alone with positive probability. The fixed points of $G$ are exactly the matrices commuting with all $R_i$. Indeed equality in the contraction of a convex mixture of isometries containing idle forces all images identical. Commuting with $v_i v_i^\top$ makes the normal $v_i$ a left and right eigenvector with the same eigenvalue. Neighboring normals overlap, equating those eigenvalues. The normals span $w^\perp$ since their joint orthogonal complement is the one line with the prescribed successive component ratios.

Consequently the fixed matrices are scalar on $w^\perp$ and separately scalar on $w$. Because $G$ is a positive semidefinite contraction, its powers converge to the orthogonal projection onto this space. Applied to $E_{00}$ this gives

$$
\lim_{t\to\infty}\eta_{d,t}(0)
=w_0^2 w_d^2+\frac{(1-w_0^2)(1-w_d^2)}d
=\frac{16+25/d}{81}.
$$

For any $r>0$ the first $K$ already contracts every nonzero off-diagonal component strictly. A fixed matrix must be diagonal and commute with every reflection, so it is scalar. The limit becomes $1/(d+1)$. These different long-time limits warn against interchanging the weak-noise and long-time limits. They alone cannot rule out a strong transient signal.

## 5. Exact noise scale even when the reader chooses the time

Let $a_d=\sup_{t\ge0}\eta_{d,t}(r_d)$ over integer times. Then

```math
\begin{aligned}
\liminf_{d\to\infty} a_d>0
&\quad\Longleftrightarrow\quad r_d d^2=O(1),\\
a_d\longrightarrow0
&\quad\Longleftrightarrow\quad r_d d^2\longrightarrow\infty .
\end{aligned}
\tag{2}
```

For the positive direction write $K=(1-r)^2I+[1-(1-r)^2]D$. All terms of the channel expansion are positive maps. Retain the branch using the identity term at each appearance of $K$. Then

$$
\eta_{d,t}(r)\ge (1-r)^{4t}\eta_{d,t}(0).
$$

The factor here is a weight in the **reduced matrix channel**. The probability of no physical erasure anywhere would be $(1-r)^{2(d+1)t}$. At $t_d=O(d^2)$ the reduced bound stays strictly positive along any subsequence with bounded $r_d d^2$. Its constant may be very small.

For the converse, put $\gamma=1-(1-r)^4$ and $\mathcal E(X)=\langle X,(I-W)X\rangle$ for the Frobenius inner product. We prove a terminal-row estimate for every positive semidefinite trace-one matrix $X$ and every integer $1\le h\le d-1$, when $\gamma>0$,

$$
X_{dd}\le\frac2d+B\sqrt{\mathcal E(X)},\qquad
B=4\left(4\sqrt d+\sqrt{1+1/z}+\sqrt{2(h-1)/z}\right)
+\frac{1}{\sqrt{hz\gamma}}.
\tag{3}
$$

### Energy of the contact constraints

Write $\mathcal E_G(X)=\langle X,(I-G)X\rangle$. Then

```math
\mathcal E(X)=\gamma\|X-DX\|_F^2+\mathcal E_G(KX),
\qquad\mathcal E_G(X)\le2\mathcal E(X).
```

For the second inequality split $X=KX+(I-K)X$, use the squared triangle bound for the seminorm defined by $I-G$, and note that $`\|(I-K)X\|_F^2\le\gamma\|X-DX\|_F^2`$.

Let $\lambda_i=v_i^\dagger X v_i$, $e_i'=Xv_i-\lambda_i v_i$, and $`\epsilon^2=\sum_i\|e_i'\|^2`$. For a single reflection the averaged conjugation $\Pi_i$ projects away the two off-diagonal blocks between the normal and its orthogonal complement. Thus $`\|(I-\Pi_i)X\|_F^2=2\|e_i'\|^2`$. In a matching the normals are orthogonal. In a basis extending them each matrix unit is killed by at most two of these commuting projections. Hence, in the order of quadratic forms,

$$
I-\prod_{i\ {\rm selected}}\Pi_i\ \ge\
\tfrac12\sum_{i\ {\rm selected}}(I-\Pi_i).
$$

Each edge is selected with probability at least $1/8$. Average to get $\epsilon^2\le8\mathcal E_G(X)\le16\mathcal E(X)$.

### The last row cannot change abruptly at low energy

The even and odd normals separately form orthonormal sets. Thus $\sum_i\lambda_i\le2$. Neighbors overlap in absolute value by at least $1/2$, directly from the $z_i$. Expanding $v_{i+1}^\dagger X v_i$ in two ways gives

```math
|\lambda_i-\lambda_{i+1}|\le2(\|e_i'\|+\|e_{i+1}'\|).
```

From the smallest $\lambda_i$ to the last yields $`\lambda_{d-1}\le 2/d+4\sqrt d\,\epsilon`$.

Write $u_i=X_{di}/\sqrt z$ for the interior indices. The last entry of $e_{d-1}'$ gives

```math
|X_{dd}-\lambda_{d-1}-u_{d-1}|\le\sqrt{1+1/z}\,\epsilon .
```

For consecutive interior indices the last entry of $e_i'$ is $\sqrt{z/2}(u_i-u_{i+1})$. Thus the difference between $u_{d-1}$ and any of the last $h$ interior entries is bounded by $`\sqrt{2(h-1)/z}\,\epsilon`$ using Cauchy–Schwarz. At least one such entry has magnitude at most $`\|X-DX\|_F/\sqrt{hz}`$. Combine the bounds to obtain (3).

### Use the estimate at the time of the best reading

For $X=W^t E_{00}$ the spectral theorem gives $\mathcal E(X)\le\max_{0\le x\le1}x^{2t}(1-x)\le1/(2t+1)$. If $r_d d^2\to\infty$, then $d\sqrt\gamma\to\infty$. Choose $h=\lceil\gamma^{-1/2}\rceil\le d-1$ eventually. Equation (3) has $B^2=O(d/\sqrt\gamma)$. For any fixed $c>0$ it makes every reading after $c d^2$ tend uniformly to zero. By (1) earlier readings are at most $e^{-1/(2c)}$. Taking $c$ small proves uniform vanishing. Applying both implications to subsequences proves (2), including oscillating noise schedules.

[The spectral filter argument](Filter.md) sharpens this to $a_d\le C/(d\sqrt\gamma)$ for an absolute constant. Together with Section 4 this gives exact order $1/d$ at each fixed positive erasure probability. [The noise replay](noise.txt) checks the inequalities in finite examples. Neither the theorem nor the program asserts that other communication protocols have this threshold.

## 6. A finite experiment with a prediction at a later time

Use $d=4$ and $z_i$ in ratios $12,1,1,1,12$. The [two-tick return test](Memory.md) at site zero can estimate the single unknown $r$ if the model family and gate angles are trusted. Fix that fit before examining the distant outcome. For the two extreme laws the signs of the comparison at 128 and 1,024 ticks reverse, as tabulated above. The experiment must use independent preparations at each deadline.

An alternative decision without fitting $r$ is to test just the two ideal laws. At 128 ticks a success frequency below 0.55 favors keeping phase. At 1,024 ticks a frequency above 0.615 favors keeping phase. Reverse both comparisons for the erased law. Classify only if the two decisions agree. Report a disagreement as a failed joint prediction or inadequate precision and examine the controls.

The [integer check](five.txt) proves both thresholds have margin at least 0.015 under either ideal law. With a separately justified systematic success-probability error at most 0.005, there remains margin 0.01. Independent trials of the protocol with fair input bits give a probability of at least one wrong threshold decision bounded by $2\exp[-2N(0.01)^2]$, below 1% at 27,000 trials **per time**. No such systematic error or experimental precision has been established here. Intermediate $r$ values, correlated phase noise, altered gate angles or drift can violate a two-model classification.

### Why the lead never changes back

The direct check in [five.py](five.py) covers only a finite interval. There is a separate certificate for the infinite tail. In the five-site wire take $u_\pm=(E_{00}\pm E_{44})/\sqrt 2$ and $m_\pm(t)=\langle u_\pm,W^t u_\pm\rangle$. Both are nonnegative and nonincreasing because the spectrum lies in $[0,1]$. The contrast is $(m_+(t)-m_-(t))/2$ by self-adjointness. For retention the limit of that contrast is $89/324$, so $m_+(\infty)/2\ge89/324$. Thus at every $t\ge1024$,

$$
\eta_{\rm keep}(t)\ge89/324-m_{-,{\rm keep}}(1024)/2>0.26,\qquad
\eta_{\rm erase}(t)\le m_{+,{\rm erase}}(1024)/2<0.201.
$$

[Exact integer propagation](five.txt) verifies the strict inequalities at the endpoints of these estimates. Together the tests prove a unique reversal of the strict lead between ticks 437 and 438 for all integer times. The [forecast proof](Forecast.md) asks how much of this conclusion follows from early endpoint data alone.

### Why the finite calculation is exact

Let $S=\mathrm{diag}(\sqrt{z_i})$. Transform each sampled reflection into $S^{-1}R_i S$. On the pair its entries are $2z_b/(z_i+z_{i+1})-\delta_{ab}$ for row $a$, column $b$. All are rational. Conjugate the one-body update by the change of variables $X\mapsto S^{-1}XS^{-1}$, so the same transformed matrix acts on the left and its transpose on the right. Both endpoints have the same scale, and $D$ commutes with the change. The rational matrix in [five.py](five.py) sums every proposal mask and every coin branch. Its diagonal compression gives the erased update. Integer matrix powers after clearing denominators certify both success predictions and outward enclosures for each tick. For the animated graph the [interactive figure](index.html) uses floating point, checked against these integer calculations.
