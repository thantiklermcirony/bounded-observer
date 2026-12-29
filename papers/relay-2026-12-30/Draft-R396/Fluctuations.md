# One launch, one count, and a square-root boundary

**Daniel John Murray · R396 · Written proof with synthetic checks**

[The matched exchanges](../Draft-R394/Pairs.md) · [Earlier global test](../Draft-R394/Spread.md) · [Calculation](fluctuations.py) · [Output](fluctuations.txt)

A row of memory bits interacts once with a row of clocks. At the deadline count the plus signs on the **memory alone**. No clock on the source side is inspected. No second launch, stored initial count or joint measurement is required. How far can the count distinguish two proposed laws?

For one specific family the answer has three regimes. Put the change of law many standard deviations below the signal that the reference would transfer, and one count identifies the law with vanishing error. Place it many standard deviations above, and even a joint measurement cannot detect the change. Inside the transition a reader count still conveys information, but even the full apparatus cannot make its error vanish. These statements hold for a partial exchange, including the short-deadline angles of [Pairs](../Draft-R394/Pairs.md).

## 1. The fixed experiment

Use the thermal units of R394. Write $S=\sum Z_{S_i}$ and $R=\sum Z_{R_i}$, with $n$ qubits on each side. The source starts tracial, independently of the reader whose initial state is $\omega_p^{\otimes n}$, $\omega_p=(I+p Z)/2$, $`0<p\le1`$. Compare the two generators

```math
 H_0=-G(S+R)+K,\qquad H_1=H_0+V,\qquad
 V=G(|S|-a_n)_+,\qquad 0\le a_n\le n,\quad G>0 .
```

Here $a_n$ is a **sign threshold**, distinct from the exposure variable in Pairs. Choose $k$ pairs in advance and use

```math
 K=j\sum_{i=1}^k O_i,\qquad
 O_i=(X_{S_i}X_{R_i}+Y_{S_i}Y_{R_i})/2,\qquad
 0<kj\le\eta
```

for fixed $\eta>0$. The remaining pairs are idle. Stop at $T_n$ with $jT_n=\theta_n\in(0,\pi/2]$. Suppose $k/n\to f>0$ and $\theta_n\to\theta>0$. A fixed canonical subset suffices since the two candidate laws are symmetric. For the short-deadline allocation in Pairs take $`\tan\theta_*=2\theta_*`$ with $`\theta_*\in(\pi/4,\pi/2)`$, choose $`\theta_n=\theta_*`$ and $`k=\lfloor\eta T_n/\theta_*\rfloor`$ when this lies between one and $n$. Above that exposure take $k=n$ and $\theta_n=\min(\eta T_n/n,\pi/2)$.

Use the actual finite-size transfer and residual

$$
 q_n=\frac{k}{n}p\sin^2\theta_n,\qquad
 b_n=n(p-q_n),\qquad z_n=\frac{a_n-nq_n}{\sqrt n}.
$$

In the reference, $nq_n$ is the mean final source sign and $b_n$ the mean final reader sign. The observed statistic is $R$, equivalently the number $(n+R)/2$ of reader plus signs.

Let $\Delta_{\rm count}$ be the supremum over thresholds $x$ of $\Pr_1(R\ge x)-\Pr_0(R\ge x)$. Let $\Delta_{\rm joint}$ be the trace distance of the final joint states. Total variation of the complete reader histogram lies between them. All concern a **single launch of this fixed design**. The theorem compares two specified generators. It does not price every possible alternative.

**Theorem.** Exclude only the simultaneous limiting endpoint $p=f=1,\theta=\pi/2$. For either contrast above and any contrast between them,

$$
 \boxed{\displaystyle
 \Delta\to0\ \Longleftrightarrow\ z_n\to+\infty,\qquad
 \Delta\to1\ \Longleftrightarrow\ z_n\to-\infty.} \tag{1}
$$

For a finite limit $z$ the contrast is bounded away from both zero and one. With equal prior odds a threshold of contrast $\delta$ identifies the law with probability $(1+\delta)/2$. In particular $a_n=nq_n$ is visible with one count. It does **not** give a reliable verdict from one launch. At the excluded pure, complete swap, a threshold of $n$ makes the two laws identical. A blanket nonzero contrast claim at equality there would be false.

## 2. How the count can reveal an unobserved limit

The total sign $M=S+R$ commutes with both generators. Under the rival, $Q=V+K$ also commutes with the generator. For the proof one may sample an initial sign word, then final source and reader signs. The launch is diagonal, so this gives the actual reader statistics after forgetting all but the terminal reader. Write $S_0,R_0$ for the sampled initial signs. The observer never receives them.

**A tail bound valid at every time.** For $d>0$ and $\kappa=2\eta/G$ put

```math
 L(d)=
 \begin{cases}
 1 & d\le\kappa,\\
 \exp[-d\log(d/\kappa)+d-\kappa] & d>\kappa .
 \end{cases}
```

Conditional on any initial word the rival obeys

```math
 \Pr_1\{|S|>\max(a_n,|S_0|)+d\}\le L(d). \tag{2}
```

Each $O_i$ swaps two opposite signs and annihilates equal signs. It is a partial permutation in the sign basis. A hop changes $V$ by at most $2G$. For real $s\ge0$ this gives $`\|e^{sV}K e^{-sV}\|\le\eta e^{2Gs}`$. The matrix $W(s)=e^{sV}e^{-sQ}$ obeys $W'=-(e^{sV}K e^{-sV})W$. Integration bounds both $`\|W\|`$ and $`\|W^{-1}\|`$ by $\exp[\eta(e^{2Gs}-1)/(2G)]$, the inverse having the corresponding right multiplication equation. For $U=e^{-itH_1}$, $e^{sV}Ue^{-sV}=WUW^{-1}$. Acting on an initial eigenword of $V$ and restricting to an increase above $Gd$ bounds the probability by

$$
 \exp[-2sGd+2\eta(e^{2Gs}-1)/G].
$$

Minimise over $s\ge0$ to obtain (2). This argument needs no approximation of the dynamics at the threshold.

**Reliable discrimination below the transfer.** Let $D=nq_n-a_n>0$. Declare the rival when $R\ge b_n+D/4$. The two error probabilities satisfy

```math
 \begin{aligned}
 \Pr_0(\text{declare rival})&\le e^{-D^2/(32n)},\\
 \Pr_1(\text{declare reference})&\le
 e^{-D^2/(64n)}+2e^{-D^2/(32n)}+L(D/4).
 \end{aligned} \tag{3}
```

Indeed under the reference the $n$ final reader signs are independent. Under the rival, except on the indicated tails, $M\ge np-D/4$, $|S_0|\le a_n+D/4$ and $S\le a_n+D/2$. Thus $R=M-S\ge b_n+D/4$. Apply Hoeffding to the $2n$ initial signs for $M$, to the $n$ tracial signs for $S_0$, and use (2). Both errors vanish whenever $D/\sqrt n\to\infty$.

**At a finite offset.** Write $\bar\Phi$ for the standard normal upper tail. The launch variance of $M$ per site and reference final variance of $R$ per site have limits

$$
 v_M=2-p^2,\qquad
 v_R=(1-f)(1-p^2)+f(1-p^2\cos^4\theta).
$$

An active reader sign has final mean $p\cos^2\theta_n$ in the reference. Here $v_M-v_R=1-fp^2(1-\cos^4\theta)>0$. If $z_n\to z$ finite, $a_n$ is extensive. With probability tending to one, (2) gives $S\le a_n+n^{1/4}$ in the rival, since $|S_0|\le a_n$ with overwhelming probability. Test at $x=b_n+y\sqrt n$. The central limit theorem for independent bounded signs, applied separately to the conserved total at launch and the reference reader at the stop, gives

```math
 \boxed{\displaystyle
 \liminf\Delta_{\rm count}\ge
 \sup_{y\in\mathbb R}
 \left[\bar\Phi\!\left(\frac{y+z}{\sqrt{v_M}}\right)
       -\bar\Phi\!\left(\frac{y}{\sqrt{v_R}}\right)\right]>0 .} \tag{4}
```

Any $y$ with $`(y+z)/\sqrt{v_M}<y/\sqrt{v_R}`$ suffices. At $z=0$ the largest bound uses $y^2=v_Mv_R\log(v_M/v_R)/(v_M-v_R)$ and $y>0$. The observable effect comes from the **wider initial total fluctuations**. If too much initial sign arrived, the capped source cannot accommodate it. The excess must still be on the reader. No expectation of a joint energy operator is needed.

## 3. Why even a joint test can fail

A direct perturbation estimate proportional to $T_n$ times a small tail can lose the square-root scale. Instead compare the rival with a **smoothly truncated reference path**. Only the current through the truncation enters, and it slows near complete exchange.

Condition on one initial sign word. In angle time $u=jt$ drop the common field, which commutes with both remaining generators. Write $H=\sum_{i=1}^k O_i$, $\psi(u)=e^{-iuH}\psi(0)$, and $\mu(u)=\langle S\rangle_{\psi(u)}$. In this product over pairs,

$$
 \mu(u)= S_0+\sin^2 u\sum_{i=1}^k (R_{0i}-S_{0i}).
$$

It is monotone along $0\le u\le\theta_n$, in either direction. Suppose both endpoints are in the interval $[-a_n+C\sqrt n,a_n-C\sqrt n]$ with $C\ge4$. We claim that the conditional joint trace distance is at most $h(C)$ for a function independent of $n\ge4$, time, $j$ and $G$, with $h(C)\to0$. A sufficient loose bound, with $y=C-2$, is

```math
 h(C)=\min\left\{1,
 \left[4+\pi\left(\pi e^4(1+y)+\pi^2\right)\right]e^{-y^2/4}
       +\pi\int_y^\infty e^{-v^2/4}\,dv\right\}. \tag{5}
```

**Proof of the claim.** Set $w=\sqrt n$. Take a scalar mask $F(x)$ equal to one for $|x|\le a_n-w$, zero for $|x|\ge a_n$, and $(1+\cos(\pi(|x|-a_n+w)/w))/2$ between. Its derivative has norm at most $\pi/(2w)$ and Lipschitz constant $\pi^2/(2w^2)$. Since $VF(S)=0$, variation of constants comparing the actual rival path with $F(S)\psi(u)$ bounds the vector difference at the stop by

```math
 \sum_{u=0,\theta_n}\|(1-F(S))\psi(u)\|
 +\int_0^{\theta_n}\|[H,F(S)]\psi(u)\|\,du. \tag{6}
```

Here the sum means the two endpoints. This bounds pure-state trace distance as well. There is no factor $1/j$ in (6).

For each sign $\epsilon=\pm1$ put $x_\epsilon=(a_n-w-2-\epsilon\mu)/\sqrt n\ge y$ and $`P_\epsilon=1_{\{\epsilon S\ge a_n-w-2\}}`$. Hoeffding gives $`\|P_\epsilon\psi\|\le e^{-x_\epsilon^2/4}`$. These tails cover the two endpoint losses. Taylor expansion at the output word of each hop gives

```math
 [H,F(S)]=F'(S)[H,S]+E,\qquad
 \|E\psi\|\le\pi^2\sum_\epsilon\|P_\epsilon\psi\|.
```

Indeed a hop changes $S$ by two, so each Taylor remainder has magnitude at most $\pi^2/w^2$, is zero on input words farther inside than $a_n-w-2$, and acts along a partial permutation. Sum over at most $n$ bonds.

For the derivative term put $J=i[H,S]$, $\langle J\rangle=\mu'$ and $D=J-\mu' I$. On the reference product state,

```math
 \|P_\epsilon D\psi\|\le
 2\sqrt n(e^2+e^4 x_\epsilon)e^{-x_\epsilon^2/4}. \tag{7}
```

To verify this even though $D$ need not commute with $S$, write $D=\sum d_i$ in centred pair terms. Each has second moment at most four since the uncentred local current has norm at most two. Put $w_i=e^{\epsilon\lambda Z_{S_i}}$, $0\le\lambda\le2$. In the expansion of $\langle D e^{\epsilon\lambda S}D\rangle/\langle e^{\epsilon\lambda S}\rangle$, diagonal terms are bounded by $4e^{2\lambda}$ each. For off-diagonal terms the two factors each have magnitude at most

$$
 \frac{|\langle d_i(w_i-I)\rangle|}{\langle w_i\rangle}
 \le 2 e^\lambda(e^\lambda-1)\le2 e^4\lambda
$$

by centring and Cauchy–Schwarz. The reversed order is the complex conjugate. Thus the ratio is at most $4ne^4+4n^2e^8\lambda^2$. The independent-sign exponential bound is $\langle e^{\epsilon\lambda(S-\mu)}\rangle\le e^{n\lambda^2/2}$. Use $P_\epsilon\le e^{\lambda(\epsilon(S-\mu)-\sqrt n x_\epsilon)}$ in the quadratic form with $D\psi$ and choose $\lambda=x_\epsilon/\sqrt n$. This is at most two since $a_n\le n$ and $|\mu|\le n$. Taking square roots proves (7).

It remains to integrate. The mean part for each side is bounded by

```math
 \int_0^{\theta_n}\frac{\pi|\mu'|}{2\sqrt n}
        e^{-x_\epsilon^2/4}\,du
 \le \frac\pi2\int_y^\infty e^{-v^2/4}\,dv
```

by monotonicity of $\mu$. This is the step that also works when the transfer speed tends to zero at the deadline. The centred part from (7) costs at most $\pi e^4(1+y)e^{-y^2/4}$ per side per unit angle, because $(1+x)e^{-x^2/4}$ decreases for $x\ge2$. The remainder costs at most $\pi^2e^{-y^2/4}$ per side per unit angle. There are two sides and at most $\pi/2$ units of angle. This proves (5).

## 4. Averaging over the unknown launch word

At the terminal angle the conditional mean is a classical random variable

$$
 W_n=\sum_{i>k} S_{0i}+
      \sum_{i\le k}(S_{0i}\cos^2\theta_n+R_{0i}\sin^2\theta_n).
$$

Its expectation is $nq_n$ and variance per site tends to

$$
 v_W=1-f+f[\cos^4\theta+(1-p^2)\sin^4\theta]>0 .
$$

By convexity of trace distance the conditional claim gives, for each $C\ge4$,

```math
 \Delta_{\rm joint}\le1-(1-h(C))
 \Pr\{|S_0|\le a_n-C\sqrt n,\ |W_n|\le a_n-C\sqrt n\}. \tag{8}
```

When $z_n\to+\infty$, both endpoint conditions hold with probability tending to one for every fixed $C$. Then send $C$ to infinity. For a finite limit $z$, the first condition and the negative side of the second fail with vanishing probability since $q_n$ has a positive limit. The central limit theorem gives

```math
 \limsup\Delta_{\rm joint}
 \le 1-(1-h(C))\,\Phi((z-C)/\sqrt{v_W})<1
```

for any fixed $C$ with $h(C)<1$. This bound proves separation from one and can be numerically loose. Together with (3) and (4) it proves (1), since every sequence of offsets has a subsequence converging in the extended real line.

**Stronger upper bound at exact swap.** When $\theta_n=\pi/2$ and $z_n\to z$ finite,

```math
 \limsup\Delta_{\rm joint}\le
 \bar\Phi\!\left(z/\sqrt{1-fp^2}\right). \tag{9}
```

In particular the contrast is at most one half in the limit at equality. To prove this, fix $\delta>0$ and keep initial words with $|S_0|\le a_n/2$, $W_n\le a_n-\delta\sqrt n$ and $B=\sum_{i\le k}(R_{0i}-S_{0i})\ge cn$ for any fixed $`0<c<fp`$. Only the middle condition has a nonvanishing cost. For each such word,

```math
 a_n-\mu(u)\ge\delta\sqrt n+cn\cos^2 u,\qquad
 {\rm Var}_{\psi(u)} S\le 4n\cos^2 u.
```

The variance follows by a binary swap on each opposite pair. The negative edge is at least $a_n/2$ from the mean. Replace the smooth mask in (6) by the projector $`1_{\{|S|\le a_n\}}`$. Its commutator has norm on $\psi$ at most $2k$ times the norm on the tail $|S|\ge a_n-2$, since all hops have size two. This tail has probability at most $2e^{-c_\delta\sqrt n}$ uniformly for some $c_\delta>0$. Indeed for an upward deviation $d=a_n-2-\mu(u)$, Bernstein's inequality for the independent signs gives $`\exp[-d^2/(2({\rm Var}\,S+2d/3))]`$. For large $n$, $d\ge\delta\sqrt n/2+cn\cos^2u$ so the variance is $O(d)$. The negative tail is exponentially small in $n$ by Hoeffding. Thus (6) vanishes uniformly on the retained words. Average, apply the central limit theorem for $W_n$, then send $\delta$ to zero. This proves (9) without charging a long physical waiting time in the error bound.

## 5. Checks and interpretation

[The Python script](fluctuations.py) uses NumPy and SciPy. [The output](fluctuations.txt) includes 28 full matrix checks through four pairs, terminal distributions through 24 pairs, the Gaussian lower bounds and a finite error calculation. All are synthetic.

* For 24 active pairs, $p=0.6$, $\theta_n=1.16556$, $G=\eta=1$ and $j=1/24$, the threshold at $a_n=nq_n$ gives reader count contrast about $0.16748$. At the same fixed angle the asymptotic lower bound at equality is $0.06059$.
* At full swap with $p=0.6$ and all pairs active, the asymptotic equality contrast is bounded below by $0.05954$ and above by $0.5$. The upper bound allows any terminal joint measurement. Neither bound is claimed optimal.
* For $16,384$ active pairs at the partial angle above, $p=0.6$, $G=\eta=1$, $D=0.2n$, equation (3) bounds the two errors by $1.28\times10^{-9}$ and $3.58\times10^{-5}$ respectively. This is an analytic design calculation. No large device was simulated or operated.

**How the finite calculation reduces.** Among active pairs the number $m$ with opposite initial signs is binomial with parameter $1/2$. The other pairs freeze. Conditional on being opposite, a pair has source plus with probability $(1-p)/2$ and reader plus otherwise. Its exchange acts as a flip on this binary choice. Let $B$ now denote the frozen source sign including the idle sites. In each block indexed by $\ell=0,\ldots,\lfloor m/2\rfloor$, put $d=m-2\ell$. For $x=0,\ldots,d$ the source sign is $B+2x-d$, the number of source plus signs among opposite pairs is $\ell+x$, and the off-diagonal hopping from $x$ to $x+1$ is $j\sqrt{(x+1)(d-x)}$. The multiplicity is $\binom m\ell-\binom m{\ell-1}$ with negative index interpreted as zero.

For completeness, let $U$ add one plus sign in all possible ways and $D=U^\dagger$ remove one. On words of weight $w$, $DU-UD=(m-2w)I$ by cancellation of the distinct-site terms. This makes $U$ injective below the middle weight. At weight $\ell\le m/2$ the kernel of $D$ therefore has the displayed dimension. From a unit vector $v$ in that kernel, $DU^xv=x(d-x+1)U^{x-1}v$ by induction. Normalising these vectors gives the hopping coefficients, with termination at $x=d+1$. The strings from orthogonal kernel vectors are orthogonal by moving powers of $U$ to the other side as $D$. The multiplicities telescope to the full dimension at each weight. Both the potential and the initial diagonal weights are constant at each weight, justifying the block calculation.

The sharp conclusion is the scale and the two reliability limits for this fixed experiment. The exact limiting histogram at finite offset, the excluded pure endpoint and robustness to imperfect exchange are separate questions. A law depending on the total sign is a many-body alternative supplied for this comparison. This calculation gives no evidence that such a law describes nature.
