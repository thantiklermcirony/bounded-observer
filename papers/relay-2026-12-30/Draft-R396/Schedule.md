# How many different questions must the same world answer?

**Daniel John Murray · R396 · Written theorem and synthetic checks**

[Original pair experiment](../Draft-R394/Pairs.md) · [Code](schedule.py) · [Output](schedule.txt)

In the short-time experiment of R394 the observer looks at only a fraction of the clocks on each launch. Having a choice of **which** clocks matters. The same competing law must explain all the choices. How many patterns are required?

There is an exact threshold. At unit clock strength, thermal polarization and exposure $a=1/2$, taking all subsets of the optimal size would use about $0.683$ nats of settings per clock. The full leading benefit needs only about $0.0576$ nats per clock. A smaller exponential rate loses power even if every retained design can be read jointly. The count is a constraint on the alternatives the observer can try. Actual randomness between runs is a different resource.

## 1. The list experiment

Use natural logarithms and the [R394 model](../Draft-R394/Pairs.md). The source starts tracial on $n$ qubits. Its reference is $A_0=-G\sum_i Z_{S_i}$ with $G>0$. A rival is any Hermitian $A$ on the same space. Its price is $C(A)=D(U\Vert\tau_A)$ with $U=I/2^n$, $`\tau_A=e^{-A}/\mathrm{Tr}\,e^{-A}`$. There are $n$ matched reader qubits with $B=-G\sum_i Z_{R_i}$. A setting specifies the independent product reader input with each Bloch length at most $p\in[0,1]$ and one fixed interaction $\sum_i K_i$ on disjoint matched pairs with $\sum_i\mathrm{osc}(K_i)/2\le\eta$, $\eta>0$ constant. The same setting is used for the reference and rival. Let $\eta T_n/n\to a$ and $\log(1+T_n)=o(n)$.

Before comparing laws, publish a list of at most $\lfloor e^{nh}\rfloor$ settings, $h\ge0$. Repeated entries are allowed. Each listed setting permits all inspection times up to $T_n$ and arbitrary single-pair measurements. A sequence passes the list if its maximum probability discrepancy tends to zero. One rival must pass the whole list. Changing the coupling pattern or preparation counts as a new setting. The upper bound below even allows arbitrary joint final measurements.

Write $I(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)]$ with $0\log0=0$. For $p>0$, choose a fraction $0\le f\le1$ and angle $0\le\theta\le\pi/2$ with $f\theta\le a$. Set $v=p\sin^2\theta$ and $q=fv$.

**Theorem.** The highest achievable infimum of $\liminf C(A_n)/n$ over passing sequences equals

```math
 \boxed{\displaystyle V(h)=\max_{f,\theta:\ f\theta\le a}
 \Big[Gq-\max\{I(q),\, f I(v)-h\}\Big].}
 \tag{1}
```

It is attained by deterministic lists of partial exchanges, using a common inspection time. It also holds if the allowed log list size is $nh+o(n)$ with at least one setting. For $p=0$ or $a=0$ the value is zero. The maximum over lists is taken before the infimum over rivals. Choosing settings afresh against a known rival would pose a different question.

The term $fI(v)$ measures the loss of source entropy at a known pattern. Forgetting which pattern was used saves at most the log list size, and the resulting source still pays at least $I(q)$ per clock for its mean sign. The proof has to show that these accounting limits are **operationally sharp** for a rival that can couple all the clocks.

**Fixed hardware corollary.** Suppose the reader always starts at polarization $p$ along $Z$, and only subsets of exactly $\lfloor nf\rfloor$ pairs can be selected. Every selected pair exchanges through the same angle tending to $\theta\le\pi/2$ by the deadline, subject to the strength budget. With intermediate inspection times allowed, the exact answer becomes

```math
 V_{f,\theta}(h)=\max_{0\le x\le p\sin^2\theta}
 \{Gfx-\max(I(fx),fI(x)-h)\}.
```

For $f>0$ the threshold for that apparatus is $`fI(x_*)-I(fx_*)`$ where $`x_*=\min(p\sin^2\theta,\tanh G/f)`$. In the converse below every limiting trajectory point has $\mu=fx$, $j=fI(x)$. For achievability stop when the active mean approaches the maximizing $x$ and use that angle in the table calculation. To enforce the exact subset size for $`0<f<1`$, use as many full blocks of length $b$ and weight $\lfloor fb\rfloor$ as fit both the total number of sites and the total number of idle sites. They cover $n-o(n)$ sites since $b\to\infty$ and $b=o(n)$. The active count used is at most $\lfloor nf\rfloor$. Fill the remaining required activations at deterministic positions in the leftover sites. Their log moment and energy contributions are $o(n)$, and they need no seed. At $f=0,1$ only one subset exists.

## 2. A formula for the exact threshold

Let $`\tan\theta_*=2\theta_*`$ with $`\theta_*\in(\pi/4,\pi/2)`$ and use the R394 concave envelope

```math
 F(a)=
 \begin{cases}
 a\sin^2\theta_*/\theta_* & a\le\theta_* ,\\
 \sin^2(\min(a,\pi/2)) & a>\theta_* .
 \end{cases}
```

Set $`q_*=\min(\tanh G,pF(a))`$, $q_0=p\sin^2(\min(a,\pi/2))$. For any $0\le q\le pF(a)$ define $J(q)$ as follows.

* For $q\le q_0$ take $J(q)=I(q)$. All pairs can receive the same angle.
* For $q>q_0$ we necessarily have $`0<a<\theta_*`$. Solve $q=ap\sin^2\theta/\theta$ on $`a<\theta\le\theta_*`$. Then $J(q)=(a/\theta)I(p\sin^2\theta)$.

The smallest list exponent preserving the full R394 price is

```math
 \boxed{h_{\rm full}=J(q_*)-I(q_*).} \tag{2}
```

It is strictly positive precisely when $`q_*>q_0`$. In particular, for short exposure before the price saturates, $`f=a/\theta_*`$ and $`v=p\sin^2\theta_*`$. Here $h_{\rm full}=fI(v)-I(fv)$, the mutual information between a Bernoulli-$`f`$ activation flag and a sign that is fair if inactive and has mean $v$ if active. This quantity can be substantially smaller than the entropy of the flag itself.

**Why no other allocation does better.** The angle needed for a sign magnitude $x$ is at least $c(x)=\arcsin\sqrt{x/p}$. Over probability laws of $x\in[0,p]$ with mean $q$ and $\mathbb E c(x)\le a$, the minimum of $\mathbb E I(x)$ is exactly $J(q)$. The same lower bound holds for signed means using their absolute value $q$. One may replace magnitudes by a common contraction to reach that mean, decreasing both costs. Feasibility gives $q\le pF(a)$ by the envelope bound. Jensen proves the uniform case.

In the other case put $v=p\sin^2\theta$. The function $\sin^2\theta/\theta$ is strictly increasing up to $`\theta_*`$, yielding the unique stated angle. For $`\theta<\theta_*`$ take
$$
 \lambda=\frac{vI'(v)-I(v)}{c(v)-v c'(v)}>0,\qquad L(x)=I(x)+\lambda c(x).
$$
Then $L(x)/x$ has its minimum at $v$. Indeed the derivative has the sign of $xL'(x)-L(x)$, whose derivative is $xL''(x)$. Here $I''=1/(1-x^2)$ and $c''=(2x-p)/(4[x(p-x)]^{3/2})$. The latter increases from minus infinity to zero on $(0,p/2]$ and is positive afterwards. Thus $L''$ changes sign once from negative to positive. The numerator is negative close to zero and vanishes at $v$ by construction. Averaging the supporting line through zero gives
$$
 \mathbb E I(x)\ge q L(v)/v-\lambda a=(q/v)I(v).
$$
The distribution on $0,v$ with active weight $q/v$ attains it. At $`\theta=\theta_*`$ equality in $`x\le c(x)p\sin^2\theta_*/\theta_*`$ forces the same two values. This also proves continuity of $J$ at the endpoints. Hence (1) is the maximum of $Gq-\max(I(q),J(q)-h)$ over feasible $q$. The unique maximizer of $Gq-I(q)$ there is $`q_*`$, proving (2).

## 3. Converse for an arbitrary published list

For a given setting and time, measuring the source signs on the reference gives a product law of means $x_i(t)$. The pair transition bound of [R394, section 2](../Draft-R394/Pairs.md) gives $|x_i(t)|\le p\sin^2(\min(tc_i,\pi/2))$ with $c_i=\mathrm{osc}(K_i)/2$. Thus $\sum c(|x_i|)\le\eta T_n$. Also $|\dot x_i|\le2c_i$ by the commutator with the centered interaction, since the free terms commute with the source sign.

Here is a construction of one cheap rival that passes **every** design in the list. Set
$$
 H_n=\log(n+1)+\log(1+T_n),\qquad \delta=(H_n/n)^{1/8}.
$$
Take a time mesh of step at most $\delta^2/(1+2\eta)$, using $\exp(o(n))$ points per setting. At a mesh point put $\mu=n^{-1}\sum x_i$, $j=n^{-1}\sum I(x_i)$. Define $Q$ as the product sign law of means $(1-\delta)x_i$. Keep the words $y$ satisfying
$$
 \left|\frac1n\sum_i y_i-\mu\right|\le 2\delta,\qquad
 \frac1n\log[Q(y)/U(y)]\ge j-4\delta .
 \tag{3}
$$

At any actual time within one mesh step each true mean differs by at most $\delta^2$. The expected log ratio per site at the mesh point is at least $j+\log(1-\delta)$ because the regularized one-bit law dominates $1-\delta$ times the unregularized one. Moving to the true time costs at most $\delta^2\log(2/\delta)$ more per site. Each log term has range at most $\log(2/\delta)$. Hoeffding therefore bounds the missed probability by $4\exp[-c_0 n\delta^2/\log^2(2/\delta)]$ for an absolute $c_0>0$ and large $n$. Its square root times $nT_n$ tends to zero. No union bound over settings is needed for this probability.

Let $\mathcal T$ be the union of all retained sets and $S(y)=\sum_i y_i$. Keep $A_0$ on $\mathcal T$ and replace its negative energies elsewhere by zero. The correction is at most $Gn$ times the missed projection. On a purification of the reference state, integrating the unitary difference bounds every final trace distance by $GnT_n$ times the square root of the missed probability. The tracial mean of the correction is at most $G\sqrt n$.

To count $\mathcal T$, bin the mesh points jointly in $\mu,j$ at width $\delta$. Each bin has at most $\exp[n(h+o(1))]$ sets. The tracial fraction of each set is at most $\exp[-n(j-4\delta)]$ by (3). All words in a bin also lie in a common sign band with tracial fraction at most $\exp[-n(I(\mu)-o(1))]$ by the binomial bound and continuity. Thus a bin contributes at most

```math
 \exp\{n[G\mu-\max(I(\mu),j-h)+o(1)]\}
```

to the normalized partition function, taking any representative mesh point in it. There are subexponentially many bins and the modified complement contributes at most one. Along any convergent subsequence of maximizing bins the empirical sign-mean laws have a weakly convergent subsequence on $[-p,p]$. The limit obeys the angle constraint by continuity for finite $a$, automatically for infinite $a$. Section 2 gives $j\ge J(|\mu|)$ in the limit. This proves the upper bound in (1), including for settings that use unequal angles, other pair Hamiltonians or different product preparations.

## 4. A small, deterministic table of patterns

Fix $f,\theta$ in (1) with positive $f\theta$ and $a>0$. Use the exchange generator on each active pair
$$
 K_i=\frac{\theta_n}{T_n}\frac{X_{S_i}X_{R_i}+Y_{S_i}Y_{R_i}}{2},
 \qquad \theta_n=\min(\theta,\eta T_n/(nf)).
$$
Other pairs are idle. Then $\theta_n\to\theta$. Divide the pairs into blocks of length $b\to\infty$ with $b=o(n)$, leaving fewer than $b$ idle. In each full block activate $k=\lfloor fb\rfloor$ sites. This meets the total strength bound. Choose one of $M=2^{\lfloor bh/\log 2\rfloor}$ patterns independently and uniformly per block from the **same** table. Its Cartesian product gives a deterministic list with at most $e^{nh}$ entries. The uniform seed uses exactly $\log_2 M$ bits per block. If the available exponential rate approaches $h$ from below, reduce the table rate accordingly.

For a reader input $\omega_r^{\otimes n}$ with $\omega_r=(I+rZ)/2$, at the stop the reference source law on a block with active pattern $X$ is $W_X$. Its $k$ active signs have mean $v_r=r\sin^2\theta_n$ and the others are fair. Let $\bar W$ average all $k$-subsets and $P$ be the table average. Let $U_b$ be uniform. Put

```math
 D_s(P)=\sum_y U_b(y)[P(y)/U_b(y)]^{1+s},\quad
 A_s(x)=\tfrac12[(1+x)^{1+s}+(1-x)^{1+s}],\quad 0<s\le1 .
```

Here $D_s$ denotes a moment, without a logarithm. We want the upper tail of the likelihood to remain controlled even for a rival whose discrepancy tends to zero arbitrarily slowly. Related channel approximation methods are called soft covering. For prior work on constant-composition codes see [Yagli and Cuff](https://arxiv.org/abs/1801.00714). The finite table bound needed here follows directly.

**Table lemma.** One table works for every $s=1/i$ and $r=pj/(j+1)$ with $1\le i,j\le b$. For these $b^2$ choices it obeys
$$
 D_s(P)\le b^2\left[
 (b+1)^{1+s} A_s(kv_r/b)^b +4M^{-s} A_s(v_r)^k\right].
 \tag{4}
$$

First, $\bar W$ is bounded pointwise by $b+1$ times the independent sign law of mean $kv_r/b$. This follows by conditioning independent activations at probability $k/b$ on exactly $k$ active sites, an event of probability at least $1/(b+1)$. Hence the first term inside the bracket bounds $D_s(\bar W)$.

Fill the table one entry at a time. After $l$ entries are fixed use the provisional law
$$
 P_l=M^{-1}\left[\sum_{d=1}^l W_{X_d}+(M-l)\bar W\right].
$$
If the next pattern is a uniformly random $k$-subset, the conditional mean increment is zero. For $u,u+z\ge0$,
$$
 (u+z)^{1+s}\le u^{1+s}+(1+s)u^s z+|z|^{1+s}.
$$
This follows by integrating the $s$-Hölder bound on the power $u^s$. Thus the expected increase of $D_s(P_l)$ is at most $4 M^{-1-s} A_s(v_r)^k$. Indeed $|W_X-\bar W|^{1+s}\le 2^s(W_X^{1+s}+\bar W^{1+s})$, convexity bounds the term involving the mean law by averaging the other term, and $D_s(W_X)=A_s(v_r)^k$ for every pattern.

Normalize each of the $b^2$ moments by its own bracket in (4) and sum. At each step choose the pattern minimizing this sum, breaking ties in lexicographic order. The increase is at most the corresponding sum of expected bounds. Telescoping from $P_0=\bar W$ gives total normalized sum at most $b^2$, proving (4). Choosing within $1/M$ of the minimum at each step increases this factor by at most one. No random search or unknown rival is needed to produce a table. For $b=O(\log n)$ brute enumeration of the patterns, words, entries and grid uses polynomially many real arithmetic operations. Calibrating the real parameters to a specified precision is an additional resource.

Let $P_{n,r}$ be the resulting averaged reference source law across all blocks. Moments multiply across blocks. Uniformly over $0\le x\le1$,
$\log A_s(x)\le s I(x)+C s^2$ for an absolute constant $C$. Taylor's theorem applies since $z^{1+s}\log^2 z$ is bounded on $0\le z\le2$, $0\le s\le1$ with its continuous value at zero, and $A_s\ge1$. Hence for each fixed pair of grid indices $i,j$,

```math
 \limsup_n \frac{1}{ns}\log
 \sum_y U(y)[P_{n,r}(y)/U(y)]^{1+s}
 \le \max\{I(fw_r), fI(w_r)-h\}+C s,
 \qquad w_r=r\sin^2\theta .
 \tag{5}
```

The overhead per clock is $O(\log b/(b s))$ at fixed $s$. This is why even slowly growing block sizes suffice.

## 5. Why matching local observations forces the price

Use **actual** reader polarization $p$, including $p=1$. For each full-list setting $X$ write $\rho_X$ for the actual rival joint output, $\sigma_{X,r}$ for the reference output with polarization $r$ and $\bar\rho$ for the source marginal averaged over the list. The lower polarizations in (4) are mathematical comparisons only. No extra preparations are counted.

Put $L_{Xi}=U_{Xi} Z_{R_i} U_{Xi}^\dagger$ where $U_{Xi}$ is the ideal reference evolution on pair $i$. Up to a scalar the joint reference log density is $\mathrm{atanh}(r)\sum_i L_{Xi}$. The actual reference and rival have identical joint entropy at each setting. Thus with $\Delta$ denoting rival minus actual reference expectations,
$$
 \frac1n\mathbb E_X D(\rho_X\Vert \sigma_{X,r})
 =D(\omega_p\Vert\omega_r)
 -\frac{\mathrm{atanh}(r)}n\mathbb E_X\Delta\langle\sum_i L_{Xi}\rangle .
$$
Passing all one-pair tests makes the last term $o(1)$ for each fixed $r<1$. By data processing, $D(\bar\rho\Vert P_{n,r})$ is at most the averaged joint relative entropy. Identify classical laws with diagonal densities in the sign basis.

For any full-support $P$ the nonnegative relative entropy to the normalized density proportional to $P^{1+s}U^{-s}$ gives

```math
 D(\bar\rho\Vert U)
 \le (1+1/s)D(\bar\rho\Vert P)
 +s^{-1}\log\mathrm{Tr}\, P^{1+s}U^{-s}.
```

This works even when $\bar\rho$ has coherences. Apply it with (5), take $n\to\infty$ first, then $j\to\infty$ so $r\uparrow p$, then $i\to\infty$ so $s\downarrow0$. We obtain

```math
 \limsup D(\bar\rho\Vert U)/n\le\max\{I(q), f I(v)-h\}.
```

Energy conservation and passing the local $Z_{R_i}$ tests force the average source energy drop per clock to tend to $Gq$. The interaction energy changes by at most $2\eta$ overall. The same $A$ is installed for every pattern, so
$$
 C(A)=D(\bar\rho\Vert\tau_A)
 +\mathrm{Tr}(U-\bar\rho)A-D(\bar\rho\Vert U).
$$
This proves the lower bound of (1). The needed averages can be inspected by choosing a uniform pair at the end and measuring either $L_{Xi}$ or $Z_{R_i}$, retaining the choice of observable. The proof also works with an average over uniform settings of the per-setting discrepancies tending to zero. A single reader-only observable has not been assumed.

## 6. What must physically be supplied?

**An autonomous seed in an enlarged machine.** Give each block an independent tracial register of $\log_2 M$ bits with zero generator. Control that block's exchange Hamiltonian by the computational-basis label of the register. The total interaction is block diagonal in the seed labels and each branch has norm at most $\eta$. Keep the seed unchanged and read the inspected pair with its indicated setting at the end. Each register costs zero initial relative entropy at its bare thermal reference. The total addition to the full initial price differs from the bare sum by at most $2\eta$. Equivalently one may use a final observable controlled by the seed. The output is exactly the classical mixture used above. With $b=O(\log n)$, each controlled pair interaction needs at most two pair sites and $O(\log n)$ seed bits. The seed sites are shared inside a block. This relaxes strictly disjoint two-site hardware. It also leaves physical construction, reuse and erasure of correlations between launches to be paid separately.

Within this conserved classical control model a seed with only $L$ accessible labels supplies at most $L$ schedules. For the support criterion (2) therefore lower-bounds its log dimension per clock. No bound for arbitrary coherent programmable dynamics follows from this argument.

**The role of randomness.** Maximum discrepancy over a list does not constrain its sampling probabilities. The observer can enumerate the list deterministically. It can have immense support and arbitrarily low sampling entropy. The converse in section 3 counts the designs that must be matched. It imposes no lower bound on fresh random bits per run.

For the alternative criterion of **mean per-setting discrepancy** under a prescribed distribution, a further distinction is sharp when $h_{\rm full}>0$.

* Entropy $o(n)$ cannot recover the full value. For any fixed $\varepsilon>0$, settings of probability at least $e^{-n\varepsilon}$ have total mass tending to one by Markov's inequality applied to surprise. At most $e^{n\varepsilon}$ of them exist. Section 3 supplies a rival of limiting upper price at most $V(\varepsilon)$ on that list, passing in the mean even if all discarded settings fail. Take $`\varepsilon<h_{\rm full}`$.
* Any positive linear entropy allowance suffices if enough distinct settings are available. Give the full witnessing list a small **fixed** total weight $\alpha>0$ uniformly, and the remaining weight to an idle setting. The resulting entropy is at most the binary entropy of $\alpha$ plus $\alpha n h_{\rm full}$. Passing in mean still forces the uniform-list discrepancies to vanish because $\alpha$ stays positive. One can also use a listed entry in place of the idle setting to avoid increasing the support.

Thus the threshold for the number of addressable settings has a different meaning from the Shannon cost of sampling. None of these asymptotic comparisons supplies a finite sample complexity or an experimental result.

## 7. Finite checks

The [script](schedule.py) searches 100,001 angles for the example above. With one schedule the best price is about $0.19678$ per clock. The full price $0.23736$ is reached at the threshold $0.05761349$ nats of addresses per clock. The table example uses six sites, three exchanges, four entries, full transfer and pure initial reader bits. It verifies 36 moment bounds by enumerating every output word. Its source entropy deficit per site falls from $0.34657$ for one pattern to $0.20217$ for the four-entry table. All 20 subsets give $0.14025$, still above the independent-sign lower bound of $0.13081$. The asymptotic theorem does not predict exact saturation by a six-site table.
