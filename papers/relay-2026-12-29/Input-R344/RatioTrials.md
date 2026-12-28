# Locating nonseparability using only input counts

**Daniel John Murray · Bounded Observer · R344 · Proposed finite-sample test**

[Earlier localization argument](../Inside-R343/Locate.md) · [Scan assumptions](../Inside-R343/Depth.md) · [Exact checks](ratio_trials.py) · [Risk report](ratio_trials.txt)

Suppose an observer can recognize just four extreme strings at the input of a device. The observer can identify at least one operator that fails the positive-partial-transpose test without substituting a state, calibrating a phase or using the device's binary reader on these extra launches. This requires a previously established phase response and trusted access to the source. The original laboratory data do not supply the missing count observations.

## 1. A rule using five totals

On **28,800 independent, identically distributed fresh launches**, measure the two banks together in the occupation basis before the reader acts. Record just one of five categories per launch.

| Category | Signal ones | Reference ones |
|---|---:|---:|
| $O$ | 0 | 0 |
| $F$ | 60 | 60 |
| $A$ | 60 | 0 |
| $B$ | 0 | 60 |
| Other | All remaining combinations | |

Predefine an assignment for any unread or lost trial. Include all launches. Require that the observed five-category distribution is within total variation distance 0.0001 of the ideal input distribution, including any source change under this protocol. This is a proposed calibration budget. It has not been established for a physical apparatus.

Let the observed category counts be $n_O,n_F,n_A,n_B,n_{\rm other}$ with total $n$. Check one integer inequality,

$$
200000 n_O n_F-64000 n_A n_B \ \ge\ 273 n(n-1).
$$

* If true, declare that the **yes effect** has negative partial transpose across the banks.
* Otherwise declare that the **input state** has negative partial transpose across the banks.

With the premises below, the probability of an incorrect declaration is **less than 0.00403**. The other operator might also fail the test. This decision makes no claim that either operator is separable.

## 2. The gap in the ideal probabilities

Assume the same one-pass model on 60 signal and 60 reference spins, fixed source $\rho$, independent fixed yes effect $E$ invariant under common rotations, and the three-printed-bar fit to the 122 processed means used in [R343](../Inside-R343/Depth.md). Let $r_i=\rho_{ii}$ in the four extreme strings and $d_i=r_i E_{ii}$. Write

$$
a=\sqrt{r_O r_F},\qquad b=\sqrt{r_A r_B},\qquad
u=\sqrt{d_A d_B},\qquad v=\sqrt{d_O d_F}.
$$

The earlier scan bounds and positivity give, with $c$ the magnitude of the order-60 coefficient,

$$
t=0.06541990\le c=|\rho_{AB} E_{BA}|\le u,\qquad
u+v\le m=0.20191930/2.
$$

Here $m$ bounds **half** the phase mean. Since $|\rho_{AB}|\le b$ and $|E_{BA}|\le1/2$, necessarily $b\ge2t$.

For two independent launches let $x=2a^2$ be the probability of getting $O,F$ in either order, and $y=2b^2$ the corresponding probability for $A,B$. Set

$$
L=((m-t)/t)^2,\qquad H=(t/m)^2,\qquad q=8t^2.
$$

* A **PPT input** satisfies $|\rho_{AB}|\le a$. Therefore $a\ge2t$, and positivity of $E$ gives $cb\le au$. Thus $x\ge q$ and $x\ge Hy$.
* A **PPT effect** satisfies $|E_{BA}|\le\sqrt{E_{OO}E_{FF}}$. Hence $ca\le bv$ and $x\le Ly$.

Here PPT means positive partial transpose on the reference bank. These bounds require only the indicated two-by-two minors. The thresholds are separated, with $L$ about 0.29513 and $H$ about 0.41988. Since $y\ge q>0$, the two PPT hypotheses cannot both hold. A risk bound under each hypothesis therefore gives a worst-case bound by their maximum. If both operators have negative partial transpose, either declaration is true.

## 3. Why counting all pairs is valid

Fix $\beta=0.32$, threshold $h=0.00273$ and a per-launch total variation bound $\epsilon$. Give a pair score $J$ equal to 1 on $O,F$ in either order, $-\beta$ on $A,B$ in either order, and zero otherwise. The displayed decision rule is exactly that the mean score over all unordered pairs is at least $h$. These pair scores share observations and are highly dependent.

To bound the tails, randomly partition the launches into disjoint groups of six, independently of the data. In each group form the mean score $Z$ of its 15 pairs. Conditional on the whole data set, the expectation over partitions of the average group score is exactly the all-pairs score. By convexity of the exponential, for either sign of the exponent the exponential moment of the all-pairs score is at most that of the average group score. For each fixed partition the groups are independent. Thus we can use the exponential bound for $n/6$ independent groups without asserting independence of overlapping pairs. No partition needs to be generated during the actual test.

Use primes for the observed-law probabilities and put $\mu=x'-\beta y'=\mathbb E Z$. The two-launch distribution changes by total variation at most $2\epsilon$, by coupling each observation separately. Hence

$$
|\mu-(x-\beta y)|\le B=2\epsilon(1+\beta),\qquad
x'\le x+2\epsilon,\quad y'\le y+2\epsilon.
$$

Write $`s_O=r'_O+r'_F`$, $`s_A=r'_A+r'_B`$. Since $b\ge2t$, one has $s_A\ge s=4t-\epsilon$ and $s_O+s_A\le1$.

## 4. Variance and bounded tails

Given the first observation $C$, put $g(C)=\mathbb E[J\mid C]$. Direct enumeration gives

$$
\mathbb E J^2=x'+\beta^2y',\qquad
\mathbb E g^2=(x's_O+\beta^2 y's_A)/2 .
$$

Disjoint pairs have zero covariance. Two different pairs sharing one observation have covariance $\mathrm{Var}(g)$. Every pair in a group of $k=6$ overlaps $2(k-2)$ other pairs. Thus

$$
\mathrm{Var}(Z)=\frac{2}{k(k-1)}
  \big(\mathrm{Var}(J)+2(k-2)\mathrm{Var}(g)\big).
$$

Replacing the variances by second moments and then $x',y'$ by their upper bounds incurs an additive allowance

$$
C_0=\frac{4\epsilon}{k(k-1)}(k-1+\beta^2).
$$

For $R=L$ or $H$ put

$$
V(R)=\frac2{k(k-1)}
 [R+\beta^2+(k-2)(R(1-s)+\beta^2 s)].
$$

Under the PPT effect hypothesis, replace $x$ by $Ly$ in the upper bound. Under the PPT input hypothesis, replace $y$ by $x/H$. In either case $R>\beta^2$, so the largest permitted value of $R s_O+\beta^2s_A$ is at most $R(1-s)+\beta^2s$. Thus the variance is at most $C_0+V(L)y$ for a PPT effect, and $C_0+V(H)x/H$ for a PPT input.


At most nine of the 15 unordered pairs can have positive score, attained by three copies each of $O,F$. Likewise at most nine have negative score. Thus $-0.6\beta\le Z\le0.6$. Also $-\beta/2\le\mu\le1/2$, since $x',y'\le1/2$.

For any centered $Y\le M$ with $M>0$, and $\lambda>0$, one has

$$
\log \mathbb E e^{\lambda Y}
\le G(\lambda,M)\mathbb E Y^2,\qquad
G(\lambda,M)=\frac{e^{\lambda M}-1-\lambda M}{M^2}.
$$

Indeed the second-order remainder after the linear term is
$`\lambda^2 Y^2\int_0^1(1-w)e^{w\lambda Y}\,dw\le G(\lambda,M)Y^2`$.
Take expectations and use $\log(1+z)\le z$.

Set $\lambda=0.47$, $\nu=0.43$, $G_+=G(\lambda,0.6+\beta/2)$ and $G_-=G(\nu,0.6\beta+1/2)$. Apply the bound to $Z-\mu$ and $\mu-Z$, respectively. For a PPT effect the upper tail satisfies

$$
\log \mathbb E e^{\lambda(Z-h)}
\le -\lambda(h-B)+G_+ C_0+
 [\lambda(L-\beta)+G_+ V(L)]y.
$$

The bracket is negative. The right side is at most $-r_E$, where $r_E=\lambda(h-B)-G_+ C_0$.

For a PPT input the lower tail satisfies

$$
\log \mathbb E e^{\nu(h-Z)}
\le \nu(h+B)+G_- C_0-
 [\nu(1-\beta/H)-G_- V(H)/H]x .
$$

The bracket is positive. Since $x\ge q$, the right side is at most $-r_S$, where

$$
r_S=q[\nu(1-\beta/H)-G_- V(H)/H]-\nu(h+B)-G_- C_0.
$$

Using the partition argument and Markov's inequality gives risks at most $e^{-nr_E/6}$ and $e^{-nr_S/6}$. The [calculation](ratio_trials.py) verifies both bracket signs and gives the following upper bounds rounded up. Each row is a separate design with the same count rule.

| Launches | Per-launch total variation budget | Wrong under PPT effect | Wrong under PPT input |
|---:|---:|---:|---:|
| 26,400 | 0 | 0.00353289 | 0.00345631 |
| 28,800 | 0.00010 | 0.00399577 | 0.00368262 |
| 36,000 | 0.00025 | 0.00331275 | 0.00268471 |
| 54,000 | 0.00050 | 0.00376490 | 0.00209579 |

## 5. Alternative if independence is known only between pairs

Take **18,000 independent pairs**, 36,000 launches. Require each pair's joint law to be within total variation $\delta=0.0002$ of the ideal product law. This budget must also cover any dependence within the pair. Count $X$ pairs of type $O,F$ in either order and $Y$ pairs of type $A,B$ in either order. Declare the yes effect has negative partial transpose if

$$
1000X-323Y\ge 46080,
$$

and otherwise declare the input has negative partial transpose. This scores each fixed pair with $\beta=0.323$ and compares the mean with $h=0.00256$.

Put $\lambda=0.135$, $a_\pm=e^{\pm\lambda}-1$, $b_\pm=e^{\mp\lambda\beta}-1$. Under a PPT effect,

$$
\mathbb E e^{\lambda J}\le
1+(L a_++b_+)y+\delta(a_++\lambda\beta).
$$

Under a PPT input,

$$
\mathbb E e^{-\lambda J}\le
1+(a_-+b_-/H)x+\delta(b_-+\lambda).
$$

The final terms bound the calibration error by total variation times the range of the exponential, using $\exp(z)\ge1+z$ at its lower endpoint. Both coefficients of the ideal probabilities are negative. Drop the $y$ term in the first bound and replace $x$ with $q$ in the second. Using $1+z\le\exp(z)$ and Markov's inequality gives

```math
\begin{aligned}
P_E(\text{error})&\le\exp\{-18000[\lambda h-\delta(a_++\lambda\beta)]\}\le0.00391285,\\
P_S(\text{error})&\le\exp\{-18000[-\lambda h-q(a_-+b_-/H)-\delta(b_-+\lambda)]\}\le0.00391944 .
\end{aligned}
```

## 6. What this establishes

The [standard-library script](ratio_trials.py) checks the constants with rational arithmetic. For $|z|\le1$ it bounds $\exp(z)$ from above by the degree-20 Taylor sum plus $22/(21\cdot21!)$. For a final tail $\exp(-z)$ with $z>0$ it takes the reciprocal of the positive degree-40 sum for $\exp(z)$. Run `python ratio_trials.py` with assertions enabled to reproduce [the report](ratio_trials.txt).

Choose one design, budget and sample size before collecting data. Do not stop early or select a rule after seeing the counts. Preserve the raw counts, calibration evidence and any departures. These are sufficient trial counts. Optimality is open. The risk bounds are conditional on the scan premises, including the model and the true curve satisfying the fit. They do not account for uncertainty in establishing those premises or the calibration, and they exclude the launches needed to establish them. No such experiment is reported here.

