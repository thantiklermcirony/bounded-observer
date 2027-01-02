# How much classical memory can copy the click record?

**R574 · An exact separation for the ideal qutrit monitor**  
[Instrument](monitor.py) · [Rational certificates](memory.py) · [Recorded output](memory.txt)

A click resets the monitor. Between clicks it retains a fraction $z$ of one coherence at each failed detection. For this specific repeated instrument the **entire binary law** has the following classical memory cost, measured in hidden states.

| Retained coherence $z$ | Minimum number of classical states |
| --- | --- |
| $0$ | Exactly 2 |
| $`0<z\le 1/2`$ | Exactly 4 |
| $`1/2<z<1`$ | Finite, at least 5 and unbounded as $z$ approaches 1 |
| $1$ | No finite number suffices |

The comparison allows any time-homogeneous finite hidden Markov model with nonnegative probabilities, including irreversible transitions. At $z=1$, copying only the first $N$ ticks takes between $\max(1,N-2)$ and $N$ states for $N\ge1$. Every finite experiment therefore has a finite classical copy if its state budget can be large enough. Five ticks cannot establish an unlimited memory requirement.

Here survival counts every miss from the start. The first term below is one. Its term at index n + 1 is the quantity at index n in [Monitor](Monitor.md).

## 1. The survival sequence and the classical class

Start at the port. Each tick applies the same qutrit gate, measures port versus complement, and after a miss multiplies the complement's off-diagonal entries by $z\in[0,1]$. A click projects onto the one-dimensional port. Write 0 for a miss and 1 for a click. The real gauge obtained by multiplying the middle basis vector of the symmetric two-qubit representation by $-i$ gives the off-port block and the launched vector

```math
 K=\begin{pmatrix}0&1/\sqrt2\\-1/\sqrt2&1/2\end{pmatrix},
 \qquad b=(1/\sqrt2,-1/2)^\top.
```

Represent a real symmetric matrix by $x=(u,v,w)^\top$ with diagonal $u,v$ and off-diagonal $w/\sqrt2$. Put $t(x)=u+v$ and $\Delta(x)=uv-w^2/2$. The unnormalized first miss is $a=D_z(bb^\top)$, with $D_z$ the dephasing just specified. Each further miss is $T x=D_z(KxK^\top)$ in matrix notation, giving

```math
 a=(1/2,1/4,-z/2)^\top,\qquad
 T=\begin{pmatrix}
 0&1/2&0\\
 1/2&1/4&-1/2\\
 0&z/2&-z/2
 \end{pmatrix},\qquad
 S_0=1,\quad S_n=\Pr(0^n)=t(T^{n-1}a)\quad(n\ge1).
```

Here $K$ is invertible with singular values $1$ and $1/2$. Each positive nonzero input has a positive probability of a miss. The probability of $k$ misses followed by a click is $S_k-S_{k+1}$. Multiply such factors for complete gaps and use $S_j$ for the final $j$ misses. This gives every finite word probability because each click restarts the same experiment. It assumes fresh dephasing at each use and the repeated instrument beyond the five ticks in the example circuit.

A classical machine has a probability row $\alpha$ on $m$ states and two nonnegative $m\times m$ matrices $A,B$ with $(A+B)\mathbf1=\mathbf1$. Their entries give the joint probabilities of the next state and the output 0 or 1. Thus a necessary condition is $S_n=\alpha A^n\mathbf1$. It also suffices for the existence of a machine of this size. Keep $A$ and replace the click matrix by

$$
 B=(\mathbf1-A\mathbf1)\alpha .
$$

This resets the hidden state to $\alpha$ on every click and gives exactly the gap products. We never assume that a competing machine originally resets. State counts here refer to this transition-output convention, which allows more freedom than a prescribed visible port state.

## 2. The obstruction at perfect coherence

The characteristic polynomial of $T$ gives

$$
 T^3=\frac{1-2z}{4}T^2+\frac{2-z}{8}T+\frac z8 I.
\tag{1}
$$

Direct substitution yields

```math
 \det(S_{1+i+j})_{i,j=0}^2=-\frac{z(1+z)^3}{512},\qquad
 \det(S_{i+j})_{i,j=0}^3=\frac{z^2(1+z)^3}{2048}.
\tag{2}
```

For the second formula, continuing (1) backwards would require $S_0=3$ for $z>0$. With that value the larger determinant vanishes. Changing the corner to 1 subtracts twice its cofactor, which is $\det T=z/8$ times the first determinant in (2).

Consequently for $z>0$ the shifted sequence needs all three dimensions of (1). Its minimal recurrence polynomial is the characteristic polynomial of $T$. The full sequence including $S_0$ needs the extra factor $X$ in its minimal polynomial, by (2) and the recurrence starting at $n=1$. Any machine's characteristic polynomial for $A$ must be a multiple, by Cayley–Hamilton and division by the minimal recurrence. In particular at least four states are needed. For $z>1/2$ exactly four would give $`\mathrm{tr}\,A=(1-2z)/4<0`$, impossible with nonnegative diagonal entries.

At $z=1$ the eigenvalues of $K$ are $2^{-1/2}e^{\pm i\theta}$ with $\cos\theta=1/(2\sqrt2)$. Acting on symmetric matrices takes pairwise products, so the three observable eigenvalues are

$$
 \frac12,\qquad \frac12 e^{\pm 2i\theta},\qquad \cos(2\theta)=-\frac34.
$$

The phase $e^{2i\theta}$ cannot be a root of unity. Otherwise its sum with its inverse would be a rational algebraic integer, while $-3/2$ is nonintegral.

**Why unused classical states cannot hide the phase.** Keep only states reachable from $\alpha$ by misses. The spectral radius of this nonnegative $A$ equals $\limsup S_n^{1/n}$. The upper bound follows from matrix powers. For the lower bound reach a state of an irreducible block of maximal radius with positive probability. Staying inside that block contributes at least a positive constant times its radius to the power of the remaining steps, by comparison with its positive Perron eigenvector. The observed sequence here has growth rate $1/2$, since (1) bounds it above and (2) retains the real mode and the conjugate pair. Thus the irrational phase would be peripheral in $A$. Perron–Frobenius requires every peripheral phase of a finite nonnegative matrix to be a root of unity, by applying the irreducible theorem to its diagonal blocks. This proves impossibility.

## 3. An exact finite machine whenever $z<1$

**Small coherence.** At $z=0$ take $\alpha=(0,1)$ and

```math
 A=\begin{pmatrix}0&1/2\\1/2&1/4\end{pmatrix}.
```

The first row-vector update has the required launch probabilities and subsequent updates agree with $T$ on diagonals. One state fails since $S_2\ne S_1^2$. For $`0<z\le1/2`$ all coefficients of (1) are nonnegative. Take one port state and the three normalized post-miss states proportional to $a,Ta,T^2a$. The next miss from the third is a nonnegative combination of the three, by (1). Use the following rule throughout. If the unnormalized next miss from state $j$ is $\sum_k p_{jk}x_k$ in trace-one generators $x_k$ with $p_{jk}\ge0$, assign those probabilities to the miss transitions. Their sum is the miss probability by trace. Send the complement to the port on a click. From the port use $a$ for a miss and $1/4$ for a click. Induction on words proves exactness. Equation (2) proves minimality.

**All remaining $z<1$.** The trace-one positive matrices form a disk in coordinates $(u-v,\sqrt2 w)$ with squared radius from the center $1-4\Delta(x)$. A miss can preserve a pure state under dephasing only if its image before dephasing is a coordinate axis. The first axis maps to the second under $K$, and the second maps off both axes. Full rank persists once reached. Thus $T^3$ sends every nonzero positive input to full rank. The launch is full rank too.

For an explicit bound let $x_j=T^jx$ and $r_j=v_j-w_j$. Direct calculation gives

$$
 \Delta(x_3)=\frac{\Delta(x)}{64}
 +\frac{1-z^2}{8}\left(\frac{r_0^2}{16}+\frac{r_1^2}{4}+r_2^2\right),\qquad
 t(x_3)=\frac z8 r_0+\frac{2+z}{8}r_1+\frac34 r_2 .
$$

The determinant identity follows by iterating $\Delta(Tx)=\Delta(x)/4+(1-z^2)(v-w)^2/8$. Weighted Cauchy–Schwarz in the trace formula gives

$$
 \frac{\Delta(x_3)}{t(x_3)^2}\ \ge\
 \frac{2(1-z^2)}{5z^2+4z+13}.
$$

The launch has normalized determinant $2(1-z^2)/9$, also sufficient. Choose an inscribed regular $h$-gon, $h\ge3$, with

$$
 \sin^2(\pi/h)\le \frac{8(1-z^2)}{5z^2+4z+13}.
$$

Its inradius $\cos(\pi/h)$ contains the normalized launch and every normalized third miss. If $P$ is the cone generated by its vertices then $a\in P$ and $T^3P\subseteq P$. Therefore $P+TP+T^2P$ is a finitely generated invariant cone of positive matrices. Normalize its generators and apply the transition rule above. Including the port gives at most $3h+1$ states, an upper bound of order $(1-z)^{-1/2}$ as $z$ tends to 1. This estimate need not be tight.

**Equilibrium initialization.** The minimum size is the same for the unconditioned stationary record starting at $I_3/3$. One direction follows by conditioning a stationary machine on a click, which prepares the port law with the same state budget. For the other, the hidden off-port identity satisfies $I_2=a+T I_2$ in matrix notation. Also $T^n I_2\to0$. At $z=1$ this follows from the eigenvalues. For $z<1$ the fourth miss strictly loses trace on every normalized input by the full-rank result and the singular values of $K$. Compactness makes this contraction uniform. Thus $I_2=\sum_{j\ge0}T^j a$ and $\sum_{j\ge0}S_j=3$. For any classical copy with the reset matrix above use initial row $\sum_{j\ge0}\alpha A^j/3$. It has mass one, is stationary, and gives the same mixture of gaps already in progress as the decomposition of $I_3/3$ into the port and $I_2/3$.

## 4. A finite horizon for each classical state budget

For a specified budget $m$, matching $S_1,\ldots,S_{m+3}$ is equivalent to the existence of some $m$-state machine for every word. Indeed for $n\ge1$ the difference of the two survival sequences has a matrix representation of dimension $m+3$ with blocks $A$ and $T$. Its first $m+3$ zero values force all later values to vanish by Cayley–Hamilton. The reset construction then supplies every word. This equivalence is about existence. Another machine with the same survivals could have different correlations after a click.

At $z=1$, any exact match through tick $N$ therefore requires $m\ge N-2$. Conversely keep a counter of the number $k$ of consecutive misses since the last click, initially zero. For $N\ge1$ use ages zero through $N-1$. At age $k$ emit a miss with probability $S_{k+1}/S_k$ and advance modulo $N$. A click always resets to zero. The wrap to zero on a miss first becomes possible on the last allowed tick, so the copy is exact through tick $N$ with $N$ states.

**An exact five-tick cost at $z=1$.** The six survivals including tick zero are $1,3/4,11/16,19/64,27/256,99/1024$. If a machine has at most three states, pad unused states with zero miss rows if needed. Cayley–Hamilton requires a monic cubic recurrence. Solving the three equations gives the unique polynomial

$$
 X^3-\frac5{12}X^2+\frac5{24}X-\frac16.
$$

The coefficient matrix is the invertible three by three Hankel matrix of the first five survivals up to column order. Hence $\mathrm{tr}(A^2)=(5/12)^2-2(5/24)=-35/144$, impossible for a nonnegative matrix. Conversely, start at age zero. On a miss send ages $0,1,2,3$ respectively to $1,2,3,1$ with probabilities $3/4,11/12,19/44,27/76$. Otherwise click and reset to zero. The fifth conditional miss probability repeats $11/12$ and clicks restart the law. This copies all 32 words with **exactly four states**, allowing irreversible transitions. The construction has no claim beyond this horizon.

In fact, through horizons one to five at $z=1$ the minima are $1,2,3,3,4$. The age counter suffices through two. A single state fails at two since $S_2\ne S_1^2$. Through three ticks a two-state machine would require the polynomial $X^2+(7/4)X-2$ by the first two recurrence equations, forcing negative trace. Through four ticks the following miss matrix works, starting at the first state and resetting there on every click.

```math
 A=\begin{pmatrix}0&3/4&0\\0&1/4&2/3\\0&0&1/4\end{pmatrix}.
```

**The lower bound is attained infinitely often.** Set $p_j=(S_{j+1}/S_j,S_{j+2}/S_j)$. Direct evaluation gives $107p_6=32p_0+42p_1+33p_2$, strictly inside the nondegenerate triangle with these three vertices. At horizon eight, use ages zero through five. On a miss from age five send the process to ages zero, one and two with joint miss and destination probabilities $8/99,7/66,1/12$. Their sum is $S_6/S_5$. The triangle identity matches survival for the remaining two ticks, which suffices since clicks reset. This realizes all 256 words with six states.

For $j\ge1$, the three spectral modes above express $2^j S_j$ as a constant plus a sine and cosine of $2j\theta$ with fixed coefficients. Hence $p_j$ is a continuous function of that phase near the phase for $j=6$, where the denominator is positive. Irrational rotation revisits that neighborhood infinitely often. Each time $p_j$ lies inside the same triangle, take $j$ ages and, on a miss from age $j-1$, mix the first three ages with its barycentric weights. For all such $j\ge4$ the construction matches through $N=j+2$ ticks, giving the exact minimum $N-2$.

For fixed $m$, probability rows $\alpha$ and substochastic matrices $A$ form a compact set. Their first $m+3$ survivals have compact image, separated by a strictly positive distance from the endpoint vector. Continuity in $z$ excludes this budget throughout a neighborhood of 1. This proves divergence of the required state count, without assuming monotonicity. It supplies no uniform finite-shot discrimination. Long strings of misses can be rare.

## 5. Checkable bounds close to perfect coherence

The general polygon construction is deliberately simple. For sharper **upper bounds**, take one port and $n$ generators proportional to $a,Ta,\ldots,T^{n-1}a$. Find three whose nonnegative span contains $T^n a$. The last miss can now be implemented using those three. The [script](memory.py) verifies the decomposition by exact determinants and checks the unnormalized miss vector on every generator. This proves an exact machine at those parameter values for all word lengths.

For **lower bounds**, let $\rho$ be the positive root of the characteristic polynomial from (1). For the cases below there is a conjugate pair $\rho\xi,\rho\bar\xi$ with

```math
 x=\Re\xi=\frac{1-2z}{8\rho}-\frac12,\qquad
 b=|\xi|^2=\frac z{8\rho^3},\qquad x^2<b<1.
```

The shifted determinant in (2) forces all these eigenvalues. The accessible spectral radius is $\rho$ by the same growth argument as before. For any positive integer $k$, a necessary condition on $m\ge3$ is

```math
 1-\Re(\xi^k)\ \ge\ \tan(\pi/m)\,|\Im(\xi^k)|.
\tag{3}
```

Here is a direct proof. Choose the irreducible block carrying $\rho\xi$. Divide by that block's Perron root and conjugate by its positive right eigenvector to get a stochastic matrix $R$. The power $R^k$ has a positive stationary law $\nu$ and the corresponding powered eigenvalue $\eta$. For an eigenvector $f$,

```math
 \eta=\frac{\sum_{ij}\nu_i (R^k)_{ij}\bar f_i f_j}
            {\sum_i\nu_i|f_i|^2}.
```

Decompose the balanced flow in the numerator into positive multiples of simple directed cycles by successively removing the smallest weight along a cycle. The denominator decomposes with the same flow. Each nonzero cycle quotient is a convex combination of roots of unity of its cycle length, by diagonalizing the cyclic permutation. The full quotient is their weighted average. The length is at most $m$, so every such root satisfies (3). Multiplying by the ratio of the block radius to $\rho$, raised to $k$, moves the point toward zero and preserves the inequality. This gives (3) for $\xi^k$.

The code isolates $\rho$ by rational bisection, encloses $\Re(\xi^k)$ by the recurrence $C_0=1,C_1=x,C_{j+2}=2xC_{j+1}-bC_j$, and uses $|\Im(\xi^k)|^2=b^k-C_k^2$. The weaker bound $\tan(\pi/m)>\pi/m>3.14/m$ suffices. The table includes the rank and trace restrictions from §2.

| $z$ | States required at least | Exact copy with | Power $k$ |
| --- | ---: | ---: | ---: |
| $0.9$ | 5 | 6 | 3 |
| $0.99$ | 10 | 14 | 5 |
| $0.999$ | 13 | 14 | 5 |
| $0.9999$ | 68 | 149 | 13 |
| $0.99999$ | 177 | 201 | 13 |
| $0.999999$ | 211 | 214 | 13 |

These intervals bound the minimum number of hidden states. They give no experimental evidence or measurement of runtime, bit count or gate cost. The endpoint impossibility concerns an indefinitely repeated ideal instrument. A classical simulator with a continuous internal variable, an unbounded counter or a time-dependent rule is outside the comparison.

## Prior work and scope

The distinction between finite linear and finite positive realizations is classical. See [Farina on positive realizations](https://doi.org/10.1016/0167-6911(96)00033-3) and [Monràs and Winter on completely positive realizations](https://arxiv.org/abs/1412.3634). The closest precedent is [Fanizza, Lumbreras and Winter, §2.3, Theorems 5–6](https://arxiv.org/pdf/2209.11225), which treats the Fox–Rubin–Dharmadhikari–Nadkarni family, qutrit realizations, the irrational peripheral phase obstruction, and memory bounds for a different noisy qubit construction. For the broader stochastic eigenvalue problem see [Johnson and Paparella on the Karpelevič theorem](https://arxiv.org/abs/1611.06970). The calculations here specialize this line of work to the stated port measurement and dephasing channel. They leave open the exact optimum at general intermediate coherence.

Run **python memory.py** with the Python standard library and assertions enabled. The calculation also checks all 256 eight-tick words at selected parameter values and the finite counter at perfect coherence.
