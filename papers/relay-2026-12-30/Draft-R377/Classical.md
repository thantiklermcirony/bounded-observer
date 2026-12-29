# Can one continuous run test the forecast bound?

**Classical finite-state case. Written proof for review.** [Numerical checks](classical.py) · [Recorded output](classical.txt)

Yes, if the run starts at a typical event and the mechanism below applies. Consecutive predictions may share events. No independent restarts, mixing rate, reversibility or knowledge of the hidden states is needed to **apply** the test. Separate balance for each label is essential.

## 1. The observable test

At event $j$ let $Y_j$ be the unit vector for its label. Before seeing the next waiting time or label, issue a vector $a_j$ of probabilities. Scores use the unhalved multiclass Brier loss. After $n+1$ events compute

```math
 S_n=\sum_{j=1}^n
 \left[\mathbf 1_{\{Y_j\ne Y_{j+1}\}}-\|a_j-Y_{j+1}\|_2^2\right].
```

Positive values favor the predictor. Under the assumptions in Section 2, for every deterministic $n\ge1$ and $`0<t\le1`$,

$$
 \boxed{\Pr(S_n\ge nt)\ \le\ \exp(-nt^2/32).}
 \tag{1}
$$

If the state changes only at counted events, the stronger bound

```math
 \boxed{\Pr(S_n\ge nt)\ \le\ \exp\!\left(-\frac{nt^2}{2(1+t)}\right)}
 \tag{2}
```

holds, including in discrete event time. At $t=1/4$, $1{,}534$ scored transitions suffice for a one-sided level $0.05$ test using (1), or $120$ using (2). These sample sizes say nothing about power against an unspecified alternative.

The bounds hold for any one causal strategy, including online learning. To inspect every prefix, spend $\alpha_n=6\alpha/(\pi^2n^2)$ at prefix $n$ and reject only if the corresponding bound falls at or below $\alpha_n$. The union bound controls the total chance of any false rejection by $\alpha$. Selecting among predictors or starting points after seeing their scores needs additional control. The fixed-$`n`$ bounds alone do not justify optional stopping.

## 2. Physical assumptions and the event chain

Use a finite hidden state space with a strictly positive stationary probability row $\pi$. Kernels act on columns of functions. Between counted events a continuous-time Markov generator $Q$ describes unmarked motion, with $\pi Q=0$. For each label $i$, a nonnegative rate matrix $J_i$ gives the rate of a marked transition $x\to y$, including possible $x=y$. Define

$$
 k_i=J_i\mathbf 1,\quad k=\sum_i k_i,\quad D=\mathrm{diag}(k),
 \quad b=\pi k>0.
$$

Require **separate balance** $\pi J_i=\pi\mathrm{diag}(k_i)$ for every $i$. Each label brings exactly as much stationary flux into each state as it takes out. This puts no pairwise symmetry constraint on the edges. The full generator is $Q+\sum_i J_i-D$. Require eventual occurrence of a counted event from every state, equivalently invertibility of $D-Q$ in this finite setup.

First assume all rates $k(x)>0$. Define the event-state distribution and kernels

$$
 \mu=\pi D/b,\qquad L=D^{-1}Q,\qquad
 H=(I-L)^{-1},\qquad B_i=D^{-1}J_i,\qquad B=\sum_i B_i.
$$

$L$ is a Markov generator with $\mu L=0$. The kernel $`H=\int_0^\infty e^{-s}e^{sL}\,ds`$ is stochastic and preserves $\mu$, as does $B$. The joint transition kernel for the next label $i$ and its post-event state is

```math
 T_i=\int_0^\infty e^{t(Q-D)}J_i\,dt=(D-Q)^{-1}J_i=HB_i.
```

Thus the post-event chain $X_j$ has kernel $T=HB$. In discrete event time one can instead start with stochastic $B=\sum_i B_i$ and $\mu B_i=\mu\mathrm{diag}(B_i\mathbf1)$, setting $Q=L=0$ and $H=I$.

**Zero-rate states.** Let $`A=\{x:k(x)>0\}`$ and $Z$ its complement. Rows of every $J_i$ on $Z$ vanish, and by separate balance and positivity of $\pi$ so do the columns. If $Z$ is nonempty it is transient under $Q$ until hitting $A$, since otherwise a future event could fail to occur. Take the Schur complement on $A$,

$$
 \widehat Q=Q_{AA}+Q_{AZ}(-Q_{ZZ})^{-1}Q_{ZA}.
$$

The inverse is nonnegative by integration of the killed semigroup. Hence $\widehat Q$ has nonnegative off-diagonal entries. Eliminating the $Z$ blocks in $Q\mathbf1=0$ and $\pi Q=0$ gives $\widehat Q\mathbf1=0$ and $\pi_A\widehat Q=0$. Eliminating the same blocks in $(D-Q)T_i=J_i$ gives the stated event kernels on $A$ with $\widehat Q$ and the restricted rate matrices. This reduction preserves the event law. It need not preserve the waiting times, which can still be used in forecasts from the actual past.

**Sampling and information.** Start in the stationary law at an event, with $(X_1,Y_1)$ distributed as a typical post-event state and its incoming label. A time chosen uniformly on a clock followed by the first event need not have that law. For $f_i=B_i\mathbf1=k_i/k$ set $r_i=Hf_i$. Write $f(x),r(x)$ for the resulting probability vectors. Stationarity and separate balance give

```math
 \Pr(Y_j=e_i,X_j=x)=(\mu T_i)_x=\mu_x f_i(x),
 \qquad \mathbb E[Y_{j+1}\mid X_j]=r(X_j).
 \tag{3}
```

Take $\mathcal F_j$ to contain the entire physical past through the post-event state $X_j$, including past waiting times and any independent forecasting randomness. Each $a_j$ is $\mathcal F_j$-measurable. Conditional on $X_j$, subsequent physical events follow the same kernel regardless of this past and of any forecasts. No intervention or access to future randomness is allowed.

For the reverse argument take $\mathcal G_j=\sigma(X_j,Y_{j+1},X_{j+1},Y_{j+2},X_{j+2},\ldots)$. It deliberately excludes $Y_j$, past records and forecasts. By (3) and the Markov property,

$$
 \mathbb E[Y_{j+1}\mid\mathcal F_j]=r(X_j),
 \qquad \mathbb E[Y_j\mid\mathcal G_j]=f(X_j).
 \tag{4}
$$

Neither the observer nor the predictor needs access to either full filtration. These are devices for proving the probability bound.

## 3. Separating the two directions of time

In one term suppress $j$ and write $Y=Y_j$, $Y'=Y_{j+1}$, $a=a_j$, $f=f(X_j)$ and $r=r(X_j)$. The score is $`(2a-Y)\cdot Y'-\|a\|^2`$. Since $r-f=Lr$ componentwise, define $g(x)=r(x)\cdot (Lr)(x)$. Exact expansion gives

```math
 S_j-S_{j-1}
 =\underbrace{(2a-Y)\cdot(Y'-r)}_{U_j}
 -\|a-r\|^2
 +\underbrace{r\cdot(f-Y)}_{V_j}
 +g(X_j).
 \tag{5}
```

By (4), $U_j$ is centered given $\mathcal F_j$ and measurable in $\mathcal F_{j+1}$. Its conditional range has width at most $3$ since each component of $2a-Y$ lies in $[-1,2]$. Likewise $V_j$ is centered given $\mathcal G_j$ and measurable in $\mathcal G_{j-1}$, with width at most $1$. For $j=1$ one may take $\mathcal G_0=\sigma(Y_1,\mathcal G_1)$. Conditional Hoeffding's lemma bounds the log moment of a centered term of width $d$ by $\theta^2 d^2/8$. Iterating from the final event for $U$ and from the first event for $V$ yields

$$
 \log\mathbb E e^{\theta\sum U_j}\le9n\theta^2/8,\qquad
 \log\mathbb E e^{\theta\sum V_j}\le n\theta^2/8.
 \tag{6}
$$

We do not assume these sums independent. The remaining term $g$ can be positive in a particular hidden state. Its nonpositive stationary mean alone would give no finite-sample concentration.

## 4. Why arbitrarily slow hidden motion is allowed

Use the real weighted inner product $\langle u,v\rangle_\mu=\sum_x\mu_xu_xv_x$, with Euclidean dot products for vector functions. For each ordered edge $x\to y$ write $\Delta h=h_y-h_x$ and abbreviate

```math
 \mathcal E(h)=\sum_{x\ne y}\mu_x L_{xy}\|\Delta h\|^2
             =-2\langle h,Lh\rangle_\mu .
```

The equality follows by expanding the square, using both $L\mathbf1=0$ and $\mu L=0$. In particular $\mathbb E_\mu g=-\mathcal E(r)/2$. For any real scalar function $v$ put $w=Hv$, so $v=w-Lw$. Then

```math
 \|v\|_\mu^2=\|w\|_\mu^2+\mathcal E(w)+\|Lw\|_\mu^2 .
 \tag{7}
```

To control the multiplication by $g$, on each edge expand

```math
 \begin{aligned}
 w_x^2 r_x\cdot\Delta r + w_x\|r_x\|^2\Delta w
 &= w_xr_x\cdot\Delta(wr)-w_x r_x\cdot\Delta r\,\Delta w\\
 &= w_xr_x\cdot\Delta(wr)-r_x\cdot\Delta(wr)\,\Delta w
    +(r_x\cdot r_y)(\Delta w)^2 .
 \end{aligned}
```

The second equality uses $w_x\Delta r=\Delta(wr)-r_y\Delta w$. After summing with weights $\mu_xL_{xy}$ the first term on the right is $-\mathcal E(wr)/2$. The second term is bounded above on each edge by $`(\|\Delta(wr)\|^2+(\Delta w)^2)/2`$ since $`\|r_x\|\le1`$. The last term is at most $(\Delta w)^2$. This proves

```math
 \begin{aligned}
 \langle g,w^2\rangle_\mu
 &\le -\langle w\|r\|^2,Lw\rangle_\mu+\tfrac32\mathcal E(w)\\
 &\le \|w\|_\mu\|Lw\|_\mu+\tfrac32\mathcal E(w).
 \end{aligned}
 \tag{8}
```

Here $`\|r\|^2`$ in the inner product is the pointwise squared norm. No symmetry of $L$ entered.

Write $M_h$ for multiplication by $h$. Since $g=r\cdot(r-f)$ lies in $[-1,1]$, for $0\le\theta\le1/3$ we have $e^{2\theta g}\le1+2\theta g+3\theta^2$. Indeed the power-series remainder is bounded by $9\theta^2(e^{2/3}-1-2/3)<3\theta^2$. Using (8), $2\theta uv\le\theta^2u^2+v^2$, and (7) gives

```math
 \begin{aligned}
 \|M_{e^{\theta g}}Hv\|_\mu^2
 &\le(1+3\theta^2)\|w\|_\mu^2
       +2\theta\|w\|_\mu\|Lw\|_\mu+3\theta\mathcal E(w)\\
 &\le(1+4\theta^2)\|w\|_\mu^2+\|Lw\|_\mu^2+\mathcal E(w)\\
 &\le(1+4\theta^2)\|v\|_\mu^2.
 \end{aligned}
```

As $B$ is stochastic with $\mu B=\mu$, Jensen gives $`\|Bv\|_\mu\le\|v\|_\mu`$. The stationary path expansion, followed by the operator norm bound, yields

$$
 \mathbb E e^{\theta\sum_{j=1}^n g(X_j)}
 =\langle\mathbf1,(M_{e^{\theta g}}HB)^n\mathbf1\rangle_\mu
 \le (1+4\theta^2)^{n/2}\le e^{2n\theta^2}.
 \tag{9}
$$

The same kernel $H$ that produces the signed term $g$ also controls its fluctuations. This is the step that would fail for an arbitrary bounded function with nonpositive mean on a slowly mixing chain.

Drop the nonpositive penalty in (5). Apply Hölder to the exponentials for $U,V,g$ with weights $3/8,1/8,1/2$ respectively, evaluating each log moment at $\theta$ divided by its weight. Equations (6) and (9) give

$$
 \log\mathbb E e^{\theta S_n}
 \le n\theta^2\left(\frac{9/8}{3/8}+\frac{1/8}{1/8}+\frac{2}{1/2}\right)
 =8n\theta^2,\qquad 0\le\theta\le1/6.
$$

Markov's inequality with $\theta=t/16$ proves (1).

## 5. Sharper result when there is no unmarked motion

With $H=I$ we have $r=f$. A different splitting retains the forecast penalty,

```math
 S_j-S_{j-1}=
 \underbrace{2(a-r)\cdot(Y'-r)-\|a-r\|^2}_{A_j}
 +\underbrace{r\cdot(Y'-r)}_{C_j}
 +\underbrace{(r-Y)\cdot Y'}_{D_j}.
```

Given $\mathcal F_j$, the centered random part of $A_j$ has width at most $`2\sqrt2\|a-r\|`$, by taking differences between pairs of unit vectors. Conditional Hoeffding at parameter one gives $\mathbb E[e^{A_j}\mid\mathcal F_j]\le1$ and thus $\mathbb E e^{\sum A_j}\le1$. The term $C_j$ is forward centered and $D_j$ is reverse centered because $Y'$ is already in $\mathcal G_j$. Both have conditional width at most one. For $0<\theta<1$, Hölder weights $\theta,(1-\theta)/2,(1-\theta)/2$ give

$$
 \log\mathbb E e^{\theta S_n}
 \le \frac{n\theta^2}{2(1-\theta)}.
$$

Set $\theta=t/(1+t)$ in Markov's inequality to obtain (2).

An optimized choice $t_{\rm tilt}=1-(1+2t)^{-1/2}$ gives exponent $n(\sqrt{1+2t}-1)^2/2$ in (2). [The path comparison](Path.md) uses this optimization on a reference process even with unmarked motion.

## 6. Scope, sharpness and failure cases

- **The mean ceiling is attainable.** For $a_j=r(X_j)$ the mean score is $-\mathcal E(r)/2$ by (5). With no unmarked motion this is zero. Even a one-state device emitting independent fair bits reaches zero with the constant fair forecast. In that case $S_n$ equals the number of label changes minus $n/2$. The initial bit and the $n$ change indicators are in bijection with $n+1$ independent fair bits. Hence $S_n$ has variance $n/4$. Fluctuations of order $\sqrt n$ cannot generally be removed. Neither exponential constant is claimed optimal.
- **Choosing a rare start can defeat the test.** On sites $0,\ldots,n$ move right with probability $p=1-1/(2n)$ and left with $q=1-p$, reflecting an outward move by staying put. Give the edge from $i$ to $i+1$ the binary label $i\bmod 2$ in both directions, including the two boundary holds as exterior edges. The stationary weights are proportional to $(p/q)^i$. Each edge balances separately. Start instead at site $0$ just after its left hold and always predict a change with certainty. With probability $p^n\ge1/2$ all $n$ moves go right and $S_n=n$. This is conditioning on an exceptional incoming event. Neither bound promises validity conditional on every observed past.
- **Aggregate balance alone fails.** Advance around four slots in uniform phase with labels $+,+,-,-$ on arrival. The last two labels determine the next perfectly and the change fraction is $1/2$ over full periods. The aggregate transition preserves uniform weights, while each label separately violates balance.
- **What rejection means.** A sustained excess tests the joint assumptions on dynamics, recording, causal forecasts and sampling. It does not identify which one failed. A passing result does not identify a unique mechanism. State functions and scalar kernels were used throughout, so this argument applies to classical states. See [the separate quantum proof](Stream.md) for different coefficients.

## 7. Reproduce the checks

Run `python classical.py` with Python 3.10 or newer and NumPy. Compare the text with [classical.txt](classical.txt). The script checks the algebra, weighted operator estimate and silent-state elimination in 300 seeded examples. In 143 of them the hidden term $g$ is positive at some site, despite its nonpositive average. The script also counts all score outcomes for 20 successive predictions on a three-site chain with and without unmarked motion. It uses integer weights and rational scores for these distributions, then tests the exponential bounds in floating point. Both a forecaster given the hidden state and a forecaster using just two recorded bits are checked, along with the failure examples. These are mathematical checks on specified models. No physical data or machine verification of this written proof is claimed.
