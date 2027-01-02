# A finite clock for a contact record

This is a conditional bound for a static Hamiltonian. It includes the clock's response to the pairs. The binomial law applies to a comparison clock only. A cancellation improves a bound of order $N^{-1/2}$ on the state error to order $N^{-1}$ on the readout probabilities.

## 1. What is timed

Use the two-particle folded Hamiltonian $H$ of R556 with hopping 1, making $0.45\le m\le0.55$, zero potential and zero size price. The graph is uncapped or capped at 60. Let $P$ project onto all adjacent pairs. One pair controls a blank memory bit through $G_1=(I-P)\otimes I+P\otimes X$, where $X$ flips the bit. For $r$ independent pairs write $H_r=\sum_i H_i$ with identity on memories, $G=\prod_i G_i$, and $D=GH_rG-H_r$.

The clock starts at $j=0$. Its $N+1$ levels are the symmetric subspace of $N$ two-level systems, $N\ge201$ odd. The flip Hamiltonian $K=g\sum X_i$, $g=\pi/40$, gives links $g\sqrt{(j+1)(N-j)}$ by counting flips in the two directions. Split the levels at $N/2$ into left and right projections $L,R$. In the physical Hamiltonian include $H_r$ everywhere and multiply the central clock link in both directions by $G$. The central strength is $g(N+1)/2$. A shared clock requires the simultaneous product gate there. This is a substantial interaction assumption.

Conjugating by $W=L\otimes I+R\otimes G$ gives $K+H_r+R\otimes D$. The initial state is unchanged. Compare with $`K+H_r+1_{\{s\ge10\}}D`$. Denote its pair and memory propagator by $S(s)$. In the right half, undoing the conjugation in this reference gives
$$
G S(t)=e^{-i(t-10)H_r}G e^{-10iH_r},\qquad t\ge10 .
$$
Thus an ideal memory measurement reads the contacts at 10 even if the actual read is later. All estimates below are for a single terminal read at any fixed $15\le t\le25$. They do not certify first passage, repeated monitoring, or retention beyond this window.

## 2. A dimension-explicit integral

For the free clock $e^{-isK}|0\rangle$ the distribution is $\mathrm{Bin}(N,\sin^2(gs))$ by the product evolution. Write $q(s)$ for its right probability before 10 and its left probability thereafter. Then for every $10\le t\le25$,

```math
I_t=\int_0^t\sqrt{q(s)}\,ds\le \frac{12}{\sqrt N},\qquad
M=\int_0^{20}|s-10|q(s)\,ds\le\frac{21}{N}.
```

Also $\sqrt{q(s)}\le\rho=N^{-4}$ throughout $[15,25]$.

To prove these, put $\omega=\pi/20$. On $0\le s\le20$ let $z=\omega|s-10|$. On $20\le s\le25$ use $z=\omega(30-s)$. In both cases $q(s)=f(z)$, the upper majority tail with success probability $(1-\sin z)/2$. Differentiating the binomial sum telescopes to a negative constant times $\cos^N z$. Since $f(0)=1/2$ and $f(\pi/2)=0$, it is half the survival function of the normalized density proportional to $\cos^N z$ on $[0,\pi/2]$. Its ratio to the half-normal density proportional to $e^{-Nz^2/2}$ on $[0,\infty)$ decreases, since $\tan z\ge z$, and vanishes past the endpoint. The normalized densities therefore cross once, giving

```math
q(s)\le Q(\sqrt N z),\qquad Q(u)=\Pr\{\mathcal N(0,1)\ge u\}.
```

For $z\ge\pi/4$, the normal exponential bound yields $\sqrt q\le e^{-N\pi^2/64}\le N^{-4}$. The last comparison holds at 201 and improves thereafter. Integrating $uQ(u)$ by exchanging integrals gives $1/4$, hence $M\le 1/(2N\omega^2)$.

For the other integral, use Cauchy–Schwarz with factors $\sqrt{Q(u)e^{cu^2}}$ and $e^{-cu^2/2}$. For $v=\sqrt{2c}=4/5$,

```math
\left(\int_0^\infty\sqrt{Q(u)}\,du\right)^2
\le\frac{\mathrm{atanh}(v)}{2v^2}
=\frac{25\log 3}{32}.
```

Indeed $\int_0^\infty Q(u)e^{cu^2}du=(2\pi)^{-1/2}\int_0^1(1-v^2y^2)^{-1}dy$ by writing $u=yx$ under the normal tail integral over $x\ge u$. The other integral is $\sqrt{\pi}/(2\sqrt c)$. Thus $I_t\le 2\sqrt{25\log 3/32}/(\omega\sqrt N)+5\rho$.

## 3. The contact coupling

For one pair the difference is $A\otimes(X-I)$, where $A=PH(I-P)+(I-P)HP$. We can take $`\|H\|\le5.1`$ from the directed counts in R556 and $`\|A\|\le3.03`$. To see the latter, let $B=PH(I-P)$ with columns at separation two and circumference $n\ge4$. Column 4 has entries $2\sqrt2$ in row 4 and $\sqrt2 m$ in row 3. Later columns have 2 in row $n$ and $m$ in row $n-1$. All other columns vanish. For $`B^*B`$ take positive weights $`w_4=1,\ w_n=\sqrt2\,4^{4-n}`$ for $n>4$. The weighted row sums $`(B^*Bw)_n/w_n`$ are bounded by
$$
\max(8+2m^2+m,\ 4+m^2+2m(4+1/4))\le3.03^2 .
$$
The symmetric row bound follows by weighted arithmetic–geometric mean on finitely supported vectors. Truncation can only lower these sums.

Every memory $X_i$ is conserved. In a sector of $j$ minus eigenvalues,

```math
\|D\|\le d j,\qquad \|[H_r,D]\|\le 10.2\,d j,\qquad d=6.06 .
```

Cross-copy commutators vanish. The blank memories give sector weights $J\sim\mathrm{Bin}(r,1/2)$. This is an orthogonal norm decomposition. The final readout can mix these sectors.

## 4. The probability error

In the interaction picture of the reference, put $`D_s=S(s)^*DS(s)`$. The perturbation is $V_s=B_s\otimes D_s$ with

```math
B_s=e^{isK}(R-1_{\{s\ge10\}}I)e^{-isK}.
```

For $\Pi=|0\rangle\langle0|\otimes I$ one has $`\|B_s|0\rangle\|=\sqrt{q(s)}`$, and the clock expectation is $+q(s)$ before the switch and $-q(s)$ after. Let $\Omega$ be the initial state and $\delta=(U(t,0)-I)\Omega$ for the interaction propagator $U$. Ordinary Duhamel gives $`\|\delta\|\le d I_t\sqrt{\mathbb E J^2}=a_t`$. In particular the **actual** probability of a left clock at readout is at most $(\rho+a_t)^2$.

For the sharper estimate use the exact identity

```math
\delta=-i\int_0^t V_s\Omega\,ds
-\int_{0<u<s<t}V_s U(s,u)V_u\Omega\,du\,ds.
```

Project the left end onto $\Pi$. In sector $j$ the second integral has norm at most $(dj)^2 I_t^2/2$ per unit input, by the two factors $\sqrt{q(s)q(u)}$ and unitarity. In the first integral the constant $D_{10}$ cancels exactly over $[0,20]$ by reflection. The remaining variation is bounded by $10.2dj|s-10|$ because $[H_r+D,D]=[H_r,D]$. Trimming or extending the integral from 20 to $t$ costs at most $5dj\rho^2$ using $D_s$ itself. Combining sector norms gives

```math
\|\Pi\delta\|\le d(10.2M+5\rho^2)\sqrt{\mathbb E J^2}
+\tfrac12d^2 I_t^2\sqrt{\mathbb E J^4}=b_t .
```

Allow any binary readout of the memories on the right and any binary fallback on the left. Compare to the ideal right-hand readout. In the interaction picture the effect is $F=I\otimes F_R+e^{itK}Le^{-itK}\otimes(F_L-F_R)$ for effects $F_L,F_R$ including the change of basis. Its reference expectation differs from the ideal by at most $\rho^2$. Expand the actual expectation using $F-I/2$, of norm at most $1/2$. The cross term from $F_R-I/2$ costs at most $b_t$, the left correction at most $2\rho a_t$, and the quadratic term at most $a_t^2/2$. Thus
$$
|\Pr_{\rm actual}-\Pr_{\rm ideal}|
\le \rho^2+b_t+2\rho a_t+a_t^2/2 .
$$
One may set $F_L=I$ when the event is “wrong or unready”. There is no independence assumption about the clock and pairs at readout.

## 5. Certified choices

The [integer and rational check](clockbound.py) verifies these outward bounds for every odd $N\ge201$. Run with Python 3.10 or later. The [transcript](clockbound.txt) gives the individual decision bounds rounded upwards to nine decimal places.

| Pairs on one clock | Readout probability error | Actual unreadiness |
|---:|---:|---:|
| 1 | $4120/N$ | $2645/N$ |
| 600 | $478000000/N$ | $477000000/N$ |

Use the R556 contact certificate $p_{35}<0.19435,\ p_{36}>0.30682$. At $N=1{,}000{,}001$ the probability of recording contact on a single blank bit is below 0.20 for size 35 and above 0.30 for size 36. A reliable decision uses repeated preparations.

Give each of 600 copies its own blank bit and prepare all copies at the same unknown size. Decide 36 on at least 150 ones. Define $`T_{35}(p)=\Pr\{\mathrm{Bin}(600,p)\ge150\}`$ and $`T_{36}(p)=\Pr\{\mathrm{Bin}(600,p)<150\}`$. Their ideal upper bounds are $0.000491$ and $0.000916$. The following are sufficient sizes, with error bounded separately for each true size.

| Clock use | Odd $N$ per clock | What counts as failure | Error below |
|---|---:|---|---:|
| Independent | 165,001 | Wrong vote, with a fallback bit for each unready clock | 4.1% |
| Independent | 1,000,001 | Same rule | 0.3% |
| Independent | 40,000,001 | Wrong vote or any unready clock | 4.1% |
| One shared | 10,000,000,001 | Wrong vote or shared clock unready | 4.88% |

For independent trials bound the two tails at $0.19435+4120/N$ and $0.30682-4120/N$. This works even for varying calibrated parameters by monotone coupling. For the stricter third row add $600\cdot2645/N$ by a union bound. For a shared clock use the **ideal** tails and add $478000000/N$ once for the entire error event. The actual 600 bits may be correlated. No conditioning on successful readiness is used.

The resource is either $N$ physical flips restricted to symmetric states or an engineered $N+1$ level chain. The latter still needs the specified weighted links. Fresh independent trials require fresh preparations or a justified reset. These estimates assume exact rates, blank memories, the stated gate and a terminal observation within the window. They supply no implementation of those controls and no optimality claim for the sizes.
