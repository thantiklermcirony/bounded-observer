# Three return settings are enough, and two cannot suffice

**Daniel John Murray · The Bounded Observer · R244 · A finite dimension test**

[Guide](README.md) · [Certificate](short.py) · [Replay](short.txt)

A detector can test a seven-direction phase law without tracing out a continuous curve or knowing the spectrum of its drive. The surprise is which settings to use. Powers **1, 4 and 6** give all six positive differences once the identity is included. Each difference supplies information about the same prepared record.

Take one finite-dimensional complex Hilbert space, a density matrix $\rho$ and unitaries $U,V$. Set $z=\exp(2\pi i/7)$ and measure

```math
 r=|{\rm Tr}(\rho V)|,\qquad
 c_k={\rm Re}\big[z^{-k}{\rm Tr}(\rho\, U^{-k}VU^k V^*)\big].
```

Here $c_0=1$ identically. The lower bounds below must hold simultaneously after accounting for measurement, preparation, implementation and phase-reference errors.

| Test | Nonzero powers measured | Lower bound on each $c_k$ | Lower bound on $r$ | Result |
|---|---|---|---|---|
| Fewer settings | 1, 4, 6 | 0.9999995 | 0.90 | $d\ge7$ |
| Larger error allowance | 1, 2, 3, 4, 5, 6 | 0.99803 | 0.90 | $d\ge7$ |

Seven dimensions suffice for exact agreement. Three is the **minimum number of distinct nonzero integer powers** that can force this conclusion using just $r$ and these prepared single-step loops at the ideal target. Any two, however large, admit a four-dimensional replica with the same visibility and exact complex returns. The error thresholds in the table are sufficient bounds. No optimal noise threshold is claimed.

The comparison with R243 Finite is direct. The previous robust test used a predetermined spectral filter out to power 240. Here a different polynomial is allowed for each hypothetical small rival. It is used only in the proof. The measurement schedule and pass conditions are fixed in advance.

## 1 · One missing point in seven

Suppose $d\le6$. Choose a monic polynomial $P(t)=\sum_{k=0}^6 a_k t^k$ annihilating $U$, with all six roots on the unit circle. The characteristic polynomial padded with unit roots works, including at repeated eigenvalues. Put $W=\sum_k|a_k|^2$, $X=\sqrt\rho$, $`Y=V^*X`$. With indices modulo seven define

```math
 A_j=\frac{P(z^j U)X}{\sqrt{7W}},\qquad
 B_j=\frac{P(z^j U)Y}{\sqrt{7W}},\qquad
 p_j=\|A_j\|_2^2,\quad q_j=\|B_j\|_2^2 .
```

The norm is Hilbert–Schmidt, with inner product $`\mathrm{Tr}(A^*B)`$. The seven-point identity $\sum_{j=0}^6 z^{j(k-l)}=7\mathbf 1_{k=l}$ for $0\le k,l\le6$ gives

$$
 \sum_j p_j=\sum_j q_j=1,\qquad
 \sum_j\langle A_j,B_j\rangle=\langle X,Y\rangle .
$$

Crucially $A_0=B_0=0$ by construction. No spacing or nondegeneracy of eigenphases was used. Write $x_j=\sqrt{p_j}$ and $y_j=\sqrt{q_j}$ for $j=1,\ldots,6$. These are nonnegative unit vectors. Let $S$ be the lower shift on six sites, $`(Sy)_1=0`$ and $`(Sy)_{j+1}=y_j`$. Then

$$
 r\le x^{\mathsf T}y,\qquad
 L:=\sum_{j=0}^6\sqrt{q_jp_{j+1}}=x^{\mathsf T}S y .
$$

This converts the circular experiment to a path without imposing a cyclic spectrum on the rival. An impossibility result will follow if the data force $L\ge0.99803$.

### The six-by-six inequality

For $M=I+8S$, Cauchy–Schwarz gives $`r+8L\le\|M\|`$. The two proposed bounds would give $r+8L\ge l=8.88424$. In fact $`\|M\|<l`$. The leading determinants of $l^2I-MM^{\mathsf T}$ satisfy

$$
 D_0=1,\quad D_1=l^2-1,\qquad
 D_n=(l^2-65)D_{n-1}-64D_{n-2}\quad(2\le n\le6).
$$

All are positive by exact rational substitution. The successive ratios are about 77.92972, 13.10847, 9.04738, 6.85585, 4.59463 and 0.000404. Thus the symmetric matrix is positive definite. [The script](short.py) tests the signs before converting to display decimals.

## 2 · Six measurements tolerate more error

Put $\omega_k=|a_k|^2/W$. A second seven-point summation gives

```math
 \sum_{k=0}^6\omega_k c_k
 ={\rm Re}\sum_{j=0}^6\langle V^* A_{j+1},B_j\rangle
 \le L .
```

In the expansion the factor $z^{j(k-l)}$ selects equal powers and the additional conjugated shift supplies $z^{-k}$. Thus uniform lower bounds on the returns apply to every rival's polynomial. In particular the six-power row of the table gives the required contradiction.

Unequal errors can also be used. All roots of $P$ have unit modulus, so reversing and conjugating its coefficients changes $P$ by a unit scalar. Consequently $\omega_k=\omega_{6-k}$. Given lower bounds $b_k$ with $b_0=1$, a valid lower bound on $L$ is

```math
 L_{\rm dense}=\min\left\{\tfrac{1+b_6}{2},\tfrac{b_1+b_5}{2},
 \tfrac{b_2+b_4}{2},b_3\right\}.
```

For example the last power may fall to 0.99606 if the other five still reach 0.99803. Each term in this minimum is computable directly.

## 3 · Three measurements using differences

The data at one power control a vector difference even for a mixed preparation. Put $e_k=\sqrt{2(1-b_k)}$, with $e_0=0$. For every measured power,

```math
 \|U^kY-V^*(zU)^kX\|_2^2=2(1-c_k)\le e_k^2.
```

For an integer $h$ define the difference of two ordinary drive moments

$$
 m_h=\langle Y,U^hY\rangle-z^h\langle X,U^hX\rangle .
$$

For two measured powers $`k<l`$, compare the inner products of their two vector pairs in the preceding norm bound. Each vector has norm one and the common $`V^*`$ cancels. Subtracting one factor at a time gives

$$
 |m_{l-k}|\le e_k+e_l .
$$

Also $m_0=0$, $m_{-h}=\overline{m_h}$. The marks $0,1,4,6$ give the following six bounds.

| Difference | Marks | Bound when $e_1,e_4,e_6\le e$ |
|---|---|---|
| 1 | 0, 1 | $e$ |
| 2 | 4, 6 | $2e$ |
| 3 | 1, 4 | $2e$ |
| 4 | 0, 4 | $e$ |
| 5 | 1, 6 | $2e$ |
| 6 | 0, 6 | $e$ |

No missing loop expectation was filled in. The derived bounds are for **moments** of $U$ in two preparations. Those moments are enough.

### Transfer to the shifted distributions

Let $\Delta_j=q_j-p_{j+1}$. Direct expansion gives

```math
 \Delta_j=\frac17\sum_{h=0}^6 z^{jh}G_h,\qquad
 G_h=\frac1W\sum_{l-k\equiv h\pmod7}\overline{a_k}a_l\,m_{l-k},
 \quad 0\le k,l\le6 .
```

In particular $G_0=0$. For each residue $h\ne0$, the signed differences in the sum are $h$ and $h-7$. Each $k$ occurs once with $l$ its cyclic translate. Thus $\sum|\overline{a_k}a_l|\le W$ by Cauchy–Schwarz and

```math
 |G_h|\le\max\{|m_h|,|m_{7-h}|\}.
```

The table bounds the six moduli by $(1,2,2,2,2,1)e$. This already suffices for the slightly stricter lower reading 0.9999996 by the estimate below. We can improve the middle two entries to $13/8$.

In residue 3 the weights multiplying $|a_i a_j|$ in units of $e$ are $w_{ij}=2$ for distance 3 and $w_{ij}=1$ for distance 4. These are the edges $j=i+3$ modulo seven, each unordered edge occurring once. Take

$$
 u=(80,52,57,100,57,52,80).
$$

For each edge use $2|a_i a_j|\le (u_j/u_i)|a_i|^2+(u_i/u_j)|a_j|^2$. The coefficient on $|a_i|^2$ after summing the weighted products is at most

$$
 \frac{\sum_{j=i\pm3\bmod7}w_{ij}u_j}{2u_i}\le \frac{13}8 .
$$

The seven numerators are $257,166,184,320,184,166,257$. Division by $W$ proves the bound for $G_3$ and conjugation gives it for $G_4$. For unequal input bounds the same proof works using the smallest supplied $e_k+e_l$ for each difference, capped at two.

Parseval and Cauchy–Schwarz on **all seven** entries give

$$
 {\rm TV}^2=\left(\frac12\sum_j|\Delta_j|\right)^2
 \le\frac74\sum_j|\Delta_j|^2
 =\frac14\sum_{h=1}^6 |G_h|^2
 \le \left[5+(13/8)^2\right]\epsilon,
 \qquad e^2=2\epsilon .
$$

The term $\Delta_0=-p_1$ generally does not vanish. Finally, $\sqrt{ab}\ge\min(a,b)$ for nonnegative $a,b$, so $L\ge1-{\rm TV}$. At $\epsilon=0.0000005$ the last upper bound on $\mathrm{TV}^2$ is strictly below $0.00197^2$. This proves the three-power row. A simpler bound using the unrefined six moduli is $\mathrm{TV}^2\le9\epsilon$.

## 4 · What fewer settings can hide

### Any two nonzero powers can be reproduced exactly

Take distinct nonzero integers $a,b$. Divide $|a|,|b|,|a-b|$ by their largest common power of two $t$. Exactly two quotients are odd. This holds because the signed differences sum to zero with appropriate signs and the quotients cannot all be even. Let $u$ be the original number corresponding to the even quotient.

On four basis vectors indexed by $`j,l\in\{0,1\}`$ take $U$ diagonal with entries $\exp(\pi i(j/t+l/u))$. Let $x$ have four equal components $1/2$. Then

$$
 \langle x,U^h x\rangle=
 \tfrac14(1+e^{\pi i h/t})(1+e^{\pi i h/u}).
$$

The first factor vanishes for the two odd quotients. The second vanishes for $h=\pm u$. Thus $x,U^a x,U^b x$ are orthonormal. Assign a unitary $T$ with eigenvalues $z^{-k}$ on $U^k x$ for $k=0,a,b$, equal to the identity on the complement. Let $D$ be diagonal with two phases $e^{i\alpha}$ and two $e^{-i\alpha}$, with $\cos\alpha=r$. Put $`V^*=DT`$. Then $`V^*x=Dx`$, $|\langle x,Vx\rangle|=r$ and

```math
 U^k V^*x=D U^kx=z^k V^* U^k x,\qquad k=0,a,b .
```

The pure state $|x\rangle\langle x|$ has the prescribed visibility and the exact complex returns. This is a lower bound on the number of settings for this measurement family. Additional observables, stronger control assumptions or joint measurements are different tests.

### Even five consecutive powers can be fooled

In six dimensions give $U$ all sixth roots of unity, take the uniform vector and use the same construction for the orthonormal family $U^k x$, $0\le k\le5$, with three phases of either sign in $D$. The first five powers pass exactly. The sixth power has $U^6=I$, so its aligned reading is $\cos(2\pi/7)\simeq0.62349$. This explains why *which* three powers one checks matters.

### A seven-dimensional realization

On seven sites use $U|j\rangle=z^j|j\rangle$ and $`V^*|j\rangle=|j+1\bmod7\rangle`$. The target commutation holds on the whole space. Mix the uniform pure vector with weight $r$ and one basis state with weight $1-r$. The visibility is $r$ and every aligned return is one. This establishes sharpness of the seven-dimensional conclusion at the ideal target.

## 5 · Extending the test to longer journeys

For an auxiliary test of several step sizes, choose a target dimension $D+1$, reset $z=\exp(2\pi i/(D+1))$ and use powers $1,\ldots,D$. For each requested shift $j$ measure the aligned returns

$$
 {\rm Re}\big[z^{jk}{\rm Tr}(\rho U^{-k}V^{-j}U^kV^j)\big]\ge b_j\ge0 .
$$

Take the same visibility lower bound $r_0=0.90$ and include $j=-1$. The following choices suffice.

| Required dimension | Shifts | Common lower bound $b_j$ | Nonzero loop settings |
|---|---|---|---|
| 8 | $-1,+1$ | 0.9991 | 14 |
| 10 | $-2,-1,+2$ | 0.9995 | 27 |

For a rival of dimension at most $D$, use a degree $D$ annihilator and the same $D+1$ point construction from §1. Keep $x$ from the preparation. For each step $j$ replace $Y$ by $V^jX$ to obtain a new $B_l^{(j)}$ with the same missing site zero. The aligned average is at most

```math
 \sum_l \|A_{l-j}\|_2\|B_l^{(j)}\|_2\le\sqrt{1-x_{-j}^2}
```

by Cauchy–Schwarz, where $-j$ is taken modulo $D+1$. At $j=-1$ retain the stronger joint bound from §1,

```math
 r_0+t b_{-1}\le\|(I+t S)^{\mathsf T}x\|.
```

For each other tested step add a diagonal penalty $\tau$ at site $-j$ to a diagonal matrix $E$ initially zero. Define

$$
 c=(r_0+t b_{-1})^2-\tau\sum_{j\ne -1}(1-b_j^2).
$$

Positive definiteness of $cI-(I+tS)(I+tS)^{\mathsf T}+E$ contradicts the two bounds by evaluating on $x$. Use $(t,\tau)=(12,66)$ at $D=7$ and $(13,96)$ at $D=9$. The tridiagonal leading determinant check in [short.py](short.py) verifies both by exact rationals. No assumption on the omitted shift $+1$ in the second row is required for the dimension conclusion. Accuracy of that unmeasured loop remains a separate question.

## 6 · Settings versus repetitions

A smaller menu of controls can be much more expensive in repetitions. For an illustration suppose every calibrated aligned readout is independently either $+1$ or $-1$ with the required expectation. With only $+1$ readings at a given power, the probability of that record if the true expectation were below $1-\epsilon$ is at most $(1-\epsilon/2)^n\le e^{-n\epsilon/2}$. For a predeclared test, the counts below suffice to limit the probability of any false lower certificate across the listed loop settings to less than 1% by the union bound.

| Design | Trials per power with all outcomes positive | Total loop trials |
|---|---|---|
| Six settings | 7,107 | 42,642 |
| Three settings | 24,000,000 | 72,000,000 |

This example assumes separately guaranteed visibility and calibration. It makes no claim about protection from systematic errors, correlated runs or changes of preparation. Fewer settings may be preferable if switching is costly. The six-power test permits much more noise.

### Using the verifier

Run the supplied checks or pass one CSV containing simultaneous calibrated lower bounds. Enter the visibility on the first data row only. The identity requires no row.

~~~console
python -B short.py
python -B short.py data.csv
~~~

~~~csv
n,aligned_lower,visibility_lower
1,0.9999995,0.90
4,0.9999995,
6,0.9999995,
~~~

The CSV interface accepts nonzero powers in 1 through 6 for the seven-dimensional test. It uses the direct criterion when all six readings are present and the differences criterion when all six differences are present. It tests the actual supplied lower visibility with the same multiplier eight. Fractions and upward-rounded rational square roots protect the decisions against rounding. Reported matrix experiments are separate numerical checks. All included examples are synthetic.

The claim counts the common Hilbert space used coherently in these trials. A drive that is replaced between powers, a reversal that acts on additional memory, or electronics that supply the requested phase outside that space can change the meaning of the test. These observations do not identify a microscopic law or determine the dimension of the universe.

[Calculation log](short.txt) · [Guide](README.md)
