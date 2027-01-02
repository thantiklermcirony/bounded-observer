# When does the detector need a fourth classical state?

**Research edition · follow-on draft for review · Conditional five-tick records**

[Exact checks](five_memory.py) · [Output](five_memory.txt)

A quantum detector can have exactly the same one-step transition data at every setting and require a different amount of classical memory to reproduce longer strings. For the R574 detector, asking for five ticks already gives a sharp threshold. It can be found without a search over transition probabilities.

Take the repeated triplet monitor of R574, with a click at time zero and retained coherence $0\le z\le1$ after each miss. The full five-tick distribution has 32 words. Allow every finite classical transition-output hidden Markov model with fixed matrices and arbitrary initial distribution. The hidden transitions can be irreversible. Count only the number of hidden states. The machine need only match the distribution through tick five.

Define

$$
 P(z)=198z^4-763z^3+480z^2-3z-4 .
$$

Let $\eta$ be the unique zero of $P$ on $[0,1/3]$. Numerically $\eta=0.103387889388443\ldots$.

**Theorem.** The minimum number of states is

| Retained coherence | Minimum states |
|---|---:|
| $z=0$ | 2 |
| $`0<z\le\eta`$ | 3 |
| $`\eta<z\le1`$ | 4 |

In particular $1/32$ and $1/2$ lie on opposite sides of this threshold. At perfect coherence the finite five-tick problem still costs only four states. The infinite record at that setting has no finite exact realization by R574, Memory, §2. State counts say nothing about the precision needed to specify a transition probability. The result concerns ideal probabilities and makes no hardware claim.

## 1. Which data force the order?

Use the indexing of R574, Memory. Let $s_n$ be the probability of $n$ misses from the port, with $s_0=1$. The $S_n$ of R574, Monitor, equals $s_{n+1}$ here. Starting with $(u,v,w)=(1/2,1/4,-z/2)$ read $s_{n+1}=u+v$ and then update

$$
 (u,v,w)\mapsto(v/2,\ u/2+v/4-w/2,\ z(v-w)/2).
$$

The numbers $s_1,\ldots,s_5$ are all positive. In the instrument a click prepares the same pure port state and the channels use fresh randomness.

A machine on $m$ states has initial probability row $\alpha$ and nonnegative miss and click matrices $A,B$ with $(A+B)\mathbf1=\mathbf1$. Any match requires $s_j=\alpha A^j\mathbf1$ through $j=5$. Conversely, given such a match with $A\mathbf1\le\mathbf1$, choose $B=(\mathbf1-A\mathbf1)\alpha$. Every complete gap of $k$ misses then a click has probability $s_k-s_{k+1}$. A final gap contributes $s_j$. Products give all words through tick five in both processes. The same state minimum therefore holds for the first-return histogram censored at five. A competing machine need not originally reset.

At $z=0$ a two-state match has $\alpha=(1,0)$ and

```math
 A=\begin{pmatrix}1/4&1/2\\1/2&0\end{pmatrix}.
```

One state fails because $s_2\ne s_1^2$. For $z>0$ the shifted Hankel determinant is

```math
 \det(s_{1+i+j})_{i,j=0}^2=-z(1+z)^3/512\ne0 .
```

An $m$-state representation factors this matrix through $m$ columns, so $m\ge3$. It remains to decide whether three suffice.

## 2. The cubic forced by a three-state match

Write $\chi_A(X)=X^3-tX^2+bX+c$. Cayley–Hamilton gives three linear equations

$$
 s_{j+3}-t s_{j+2}+b s_{j+1}+c s_j=0,\qquad j=0,1,2 .
$$

The coefficient matrix in the order $(c,b,-t)$ is $`H=(s_{i+j})_{i,j=0}^2`$. Substitution from the update gives

$$
 \det H=\frac{3z(1+z)(1-3z)}{128}.
$$

Replacing the first column of $H$ by $-(s_3,s_4,s_5)^\top$ gives determinant $z(1+z)^3/512$. Thus $z=1/3$ is inconsistent. For every other $z>0$ put $g=1-3z$ and $a=18z^2-35z+7$. Solving yields

$$
 t=\frac{a}{12g},\qquad
 b=\frac{11z^2-17z-4}{24g},\qquad
 c=\frac{(1+z)^2}{12g},\qquad
 288g^2(c+tb)=P(z).
$$

The last expression detects a collision in spectral magnitudes. For $b<0$,

$$
 \chi_A(X)=(X-t)(X^2+b)+(c+tb).
$$

At $P=0$ the roots include $\pm\sqrt{-b}$. A negative root can reach the same radius as the positive one in a nonnegative matrix. A negative root strictly outside all positive ones is impossible.

## 3. Exclusion above the threshold

The polynomial $P$ is negative through $1/10$ since it is convex there and negative at both endpoints. On $[1/10,1/3]$ its derivative is at least $-3+197z>0$. Also $P(11/100)>0$. Hence $1/10<\eta<11/100$ and the stated root is unique.

**First range, $`\eta<z<1/3`$.** We have $b<0$ and $c+tb>0$. A negative trace is impossible. Otherwise $t<\sqrt{-b}$. This follows at $1/10$ by substitution, and thereafter $t$ decreases and $-b$ increases. Their derivatives have respective numerators $-14+36z-54z^2$ and $29-22z+33z^2$ over positive denominators. Consequently $\chi_A(-\sqrt{-b})>0$, so a negative root lies below $-\sqrt{-b}$. The factored expression shows $\chi_A(X)>0$ for all $X\ge\sqrt{-b}$. This contradicts the Perron property of a nonnegative matrix.

**Second range, $`1/3<z\le1`$.** Put $h=3z-1\in(0,2]$. A nonnegative substochastic three-state matrix satisfies

$$
 t\le3,\qquad t^2-2b=\mathrm{tr}(A^2)\ge\sum_i A_{ii}^2\ge t^2/3 .
$$

In particular $3b\le t^2$. But

$$
 t=\frac{8+23h-6h^2}{36h},\qquad
 1296h^2(3b-t^2)=-64+1000h+89h^2+78h^3-36h^4 .
$$

For $h\le2/25$, $8-85h-6h^2>0$ gives $t>3$. For $h>2/25$ the polynomial on the right is positive since $78-36h\ge6$. Both possibilities are excluded.

## 4. The three-state machine below and at the threshold

For $`0<z\le\eta`$ take $\alpha=(1,0,0)$ and

```math
 A=\begin{pmatrix}0&x&0\\q&0&y\\0&v&t\end{pmatrix},
 \quad x=\frac34,\quad q=\frac c{xt},\quad
 y=\frac{7+4z}{12}-q,\quad v=\frac{-b-xq}{y}.
```

It has exactly the cubic of §2. Its first two survivals are $x=s_1$ and $x(q+y)=s_2$, which together with $s_0=1$ and the three equations force the match through $s_5$.

For completeness all entries and row sums are admissible. We have $a,g,t,c>0$ and $q+y=(7+4z)/12<1$. Further,

$$
 12a y=33-249z-30z^2+72z^3>0
$$

for $0\le z\le11/100$. Since $c+tb\le0$, $v\ge0$, with equality at $\eta$. Finally

$$
 144gay(1-t-v)=141-1296z+2385z^2+294z^3+1656z^4-1296z^5>0 .
$$

The quadratic prefix decreases on this interval and is positive at $11/100$. The remaining terms have a nonnegative sum. At the threshold the last state can no longer send a miss to the middle one. Above it any three-state realization is excluded by §3, independent of the chosen transition pattern.

## 5. Four states always suffice for the prefix

Let $r_i=s_i/s_{i-1}$ for $1\le i\le5$. The last conditional miss probability is a convex combination of two earlier ones. Indeed

$$
 2048(s_5s_3-s_4^2)=4+14z+27z^2+4z^3-13z^4>0
$$

gives $r_5>r_4$. For $z\le1/2$,

$$
 512(s_5-s_4s_1)=-9-18z+28z^2+24z^3-16z^4\le-9+2z<0 .
$$

For $z\ge1/2$,

$$
 512(s_5s_1-s_4s_2)=(1-z)(20z^3-18z^2-33z+5)\le0 ,
$$

since $20z^3-18z^2\le2z^2$. Use $j=1$ in the first range and $j=2$ in the second. With $p=(r_5-r_4)/(r_j-r_4)\in[0,1]$, take four states numbered $0$ through $3$. Start at zero. For each $i=0,1,2$ send a miss to $i+1$ with probability $r_{i+1}$. From state 3 a miss occurs with probability $r_4$ and sends the state to $j-1$ with conditional probability $p$, otherwise back to 3. Every click resets to zero. Thus the first four successive miss probabilities are correct, and the fifth is exactly $p r_j+(1-p)r_4=r_5$. This construction need not agree at later times.

## 6. Finite gaps for the two stronger settings

A finite classical state bound can be tested with finite precision. On the six bins of first return at ticks one through five, or no return through five, every machine with at most three hidden states has total variation distance **strictly above $1/64$ at $z=1$ and above $1/150$ at $z=1/2$** from the corresponding ideal law. Coarsening words to bins can only decrease TV, so these bounds also apply to the full word distributions. They need not be optimal.

For an arbitrary candidate law form the same Hankel matrix $H$ and put $D=\det H$. In separate copies of $H$ replace column two and column three by $-(s_3,s_4,s_5)^\top$. Call the resulting determinants $B_2,B_3$. By multilinearity, any three-state realization satisfies $B_2=bD$ and $B_3=-tD$ even if $H$ is singular. Smaller machines can be padded with unused states. The trace inequality in §3 forces

$$
 F=3DB_2-B_3^2\le0 .
$$

For an exact arithmetic certificate, let $f_1,\ldots,f_6$ be the six ideal bin probabilities and write $s_i=\sum_{k>i}f_k$. Expand $F(s+e)$ in the five tail perturbations $e_1,\ldots,e_5$ with $e_0=0$. A TV perturbation of size $r$ bounds every $|e_i|$ by $r$. For each degree $j\ge2$ let $c_j$ be minus the sum of absolute coefficients of the consolidated degree-$`j`$ terms. For the linear term write $g_i=\partial F/\partial s_i$ evaluated at the ideal law. Perturbing bin $k$ contributes coefficient $`\sum_{1\le i<k}g_i`$. Let $c_1$ be minus the range length of these six coefficients. Moving mass $r$ changes this linear term by at most $-r c_1$ in magnitude. Taking $c_0=F(s)$ gives the lower bound $\sum_{j=0}^6 c_j r^j$. It decreases for $r\ge0$.

The [script](five_memory.py) expands the six determinant permutations and collects equal monomials. The resulting vectors $2^{24}(c_0,\ldots,c_6)$ are

| Degree | $z=1$ | $z=1/2$ |
|---:|---:|---:|
| 0 | 66560 | 1863 |
| 1 | −2121728 | −86400 |
| 2 | −89544384 | −16952688 |
| 3 | −751233088 | −316109808 |
| 4 | −3029978832 | −2452087760 |
| 5 | −3232563200 | −3090481152 |
| 6 | −805306368 | −805306368 |

At the two stated radii the lower bounds are respectively greater than $0.0005$ and $0.000025$. Both are positive, excluding the entire three-state class in each ball.

**A finite-shot consequence.** For a prespecified ideal law at $z=1$, take 72,000 independent trials, each starting from the same initial distribution. Reject the class of machines with at most three hidden states when empirical TV from the ideal law is at most $1/128$. Under any law in that class a rejection requires empirical TV from the true law to exceed $1/128$. Under the ideal law a failure to reject also requires such a deviation. On six bins, TV is the maximum one-sided probability discrepancy over 62 nontrivial subsets. By the one-sided Hoeffding bound for each subset and a union bound, either error probability is at most

```math
 62\exp\!\big(-2\cdot72000/128^2\big)<0.01 .
```

These guarantees require independent repetitions of one fixed law with calibrated preparation and readout. They give no corresponding guarantee for a drifting device or arbitrary shot-to-shot mixtures of different three-state machines. There is an exact four-state alternative even at this setting. No hardware data have been used.

## Checks and status

Run **python five_memory.py** with the standard library and assertions enabled. The calculation uses exact rational arithmetic, brackets the threshold by bisection, checks the lower-bound conditions and transition matrices on a grid, and verifies all 32 word probabilities at selected settings. The interval arguments are written mathematics. Independent review and formal verification are open. No priority claim is made.
