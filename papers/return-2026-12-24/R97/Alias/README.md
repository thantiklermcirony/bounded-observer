# One waiting law can imitate either branch

[R97 overview](../README.md) · [R96 Exchange](../../R96/Exchange/README.md) · [R96 Compare](../../R96/Compare/README.md) · [Certificate](check.py) · [Replay](results.txt)

**Even all four click rates together can give the wrong branch.** The trigger can be independent of the prepared state, and even identical across the two proposed devices. A fifth setting can remove this ambiguity by forcing a different exact repetition in each device. It costs independent control of the interaction.

## The four settings

Use the numerical reference in R96 with $\hbar=\Delta=\gamma=1,\ g=1/50$. Start empty and record occupation at a single independent stop $T$. In the order $G,A,B,AB$ the two vectors of strengths $x$ are

$$
R=(1672,1648,1656,1632),\qquad C=(2172,2064,2148,2040).
$$

Write $a_x=x/(625+x)$ and $\omega_x=\sqrt{625+x}/25$. Then

$$
p_x(t)=a_x\sin^2(\omega_xt/2),\quad P_x=\mathbb E p_x(T),\quad
q_x=\frac{x}{2(1250+x)}\quad\text{for }T\sim\mathrm{Exp}(1).
$$

Write $q_U=(q_x:x\in U)$ for $U=R,C$. All results matching raw probabilities also match any common readout of them, including $y=\alpha+\beta P$.

* A single alternative law can give $(P_R,P_C)=(q_R,q_C)$, passing both comparisons to independently inferred ideal splittings despite a non-exponential trigger.
* Another can give $(q_C,q_R)$, swapping the two internal signatures **exactly**. The unchanged external splittings in Compare would flag this swap.
* Two more give $(q_R,q_R)$ and $(q_C,q_C)$. Even specifying the same alternative trigger under both candidate devices leaves them indistinguishable from these bits alone.

## How sparse can the trigger be?

**Theorem.** For either list alone ($m=4$), every vector $`0<P_i<a_i`$ can be attained exactly with three positive atoms. For both lists together ($m=8$), five suffice. These counts are optimal for almost every target vector. They need not be optimal for the particular exponential targets. Times may be chosen arbitrarily late.

**Proof.** The eight integers $625+x$ have different squarefree parts, checked by testing every pairwise product for being a square. Their square roots are rationally independent. Indeed, adjoining square roots of distinct primes gives a basis of products over subsets. Inductively, a rational number with a square root in the current field is a rational square times a product of previously adjoined primes. This excludes the next prime by parity of valuations. In the new quadratic extension, squaring $a+b\sqrt p$ to a rational forces $ab=0$, continuing the induction.

Thus $`(\omega_i t\bmod 2\pi)_i`$ visits every open patch of the phase torus arbitrarily late. Every nonconstant Fourier character has long-time average zero, by direct integration. Approximation by trigonometric polynomials extends equality of time and uniform space averages to continuous functions, including a positive bump supported in the patch.

Density alone would only give approximation. To obtain equality put $L=m/2+1,\ u_i=P_i/a_i$. Design an ideal array of phases $\theta_{ij}$ at $L$ equally weighted atoms. In the first $L$ rows prescribe $\sin^2(\theta_{ij}/2)=u_i$ with sign of $\sin\theta_{ij}$ equal to $1-2\delta_{ij}$. For each remaining row $i=L+r$ prescribe

$$
\sin^2(\theta_{ij}/2)=u_i+\epsilon(\delta_{jr}-\delta_{jL})
$$

for sufficiently small $\epsilon>0$. The means are exact. Perturb each column by $\omega_i s_j$ and transfer a weight $h_r$ from atom $L$ to atom $r$, for $1\le r\le L-2$. At zero perturbation the Jacobian of the normalized means in these $m$ variables is block lower triangular. Its diagonal blocks are

$$
\mathrm{diag}\left(\omega_i\sqrt{u_i(1-u_i)}/L\right)
(\mathbf 1\mathbf 1^\top-2I),\qquad
\epsilon(I+\mathbf 1\mathbf 1^\top).
$$

Both are invertible since $L\ge3$. The implicit function theorem now supplies small corrections for every sufficiently nearby array of phases. Pick well-separated actual times arbitrarily late, one per column, inside that neighborhood by density. The corrections shift those times and weights to exact equality, retaining distinct positive times and positive weights. Finally $L-1$ atoms have only $2(L-1)-1=m-1$ parameters. Their smooth images over countably many compact boxes have zero $m$-dimensional volume. This proves generic optimality.

The construction uses rational independence at the stated tuning. It gives no short-time guarantee. The following certificates locate exact solutions and quantify the tradeoff between sparse support and robustness.

## Explicit laws and conditioning

**Five atoms, with certified locations.** For each ordered pair $UV$ of desired signatures, the check script supplies a rational seed $v_0$ for four times and four weights in millionths. The fifth weight completes the sum to one, and its time is fixed separately. Let $F(v)$ be the vector of eight predicted probabilities minus $(q_U,q_V)$ and $H=F'(v_0)^{-1}$. On the closed infinity-norm ball of radius $r=0.001$ around each seed, all five weights exceed $0.08$, the times remain ordered and positive, and interval evaluation certifies

```math
\|HF(v_0)\|_\infty+r\sup_v\|I-HF'(v)\|_\infty+10^{-5}\|H\|_\infty<r .
```

Thus $v\mapsto v-HF(v)$ is a contraction into the ball even with an arbitrary additive target perturbation of norm at most $10^{-5}$. Its unique fixed point **in that ball** defines the exact law. For the swapped signature $CR$ the times are within $0.001$ of $(161.290795,327.423634,706.339953,1074.866897,1143)$, with the last time exact.

**Nine fixed centers, larger perturbations.** Use times $(6,31,215,341,346,508,546,954,1147)$. Let $M$ have columns $`(1,(p_x(t))_{x\in R,C})^\top`$ in the order above. For **each** choice $`U,V\in\{R,C\}`$ take the exact weights

$$
w=M^{-1}(1,q_U,q_V)^\top .
$$

The first row normalizes. Arb interval arithmetic certifies invertibility, $\kappa_\infty(M)<51$, and every weight above $0.016$. Moreover

```math
w_i>0.0028\sum_{j=2}^{9}|(M^{-1})_{ij}|.
```

Thus each of the eight target probabilities may move independently by up to $0.0028$ and positive **retuned** weights still exist. The same certificate holds replacing each atom by a uniform interval of half-width $h=0.01$ centered there, using $a_x[1-\cos(\omega_xt)\mathrm{sinc}(\omega_x h)]/2$ in the columns, with $\mathrm{sinc}(z)=\sin(z)/z$.

**Short waits with the right mean and variance.** Use times $(2,14,28,42,58,72,88,115,126,140,154)/20$. Append rows $t,t^2$ and target moments $1,2$ to the $U=R,V=C$ system. All weights exceed $0.0003$. The last possible stop is $7.7$. This matrix is ill-conditioned in these units, $\kappa_\infty\approx2.38\times10^{12}$, so the exact inverse definition matters. Keeping this law fixed and changing only $g$ to $1/20$ raises the $G$ probability above the corresponding exponential value by over $0.038$ on R and $0.057$ on C. This check separates **this witness**. The density theorem explains why adding more independent frequencies alone can still leave other waiting laws.

## The fifth setting that forces a repeat

Keep the odd channels fixed. Control the **squared** central and spin amplitudes by factors $\eta_t,\eta_x$ as in Exchange. For $\ell=0$ the two formulas reduce to

$$
x_R=528+(288-2k^2)\eta_t+864\eta_x,\qquad
x_C=1056+(288-9k^2)\eta_t+864\eta_x.
$$

Choose one additional setting $`*`$ from the two rows.

| Reuse | $\eta_t$ | $\eta_x$ | R repeats $i$ | C repeats $j$ |
|---|---:|---:|---|---|
| $G$, attenuation only | 1 | $35/36$ | $A$ (1648) | $B$ (2148) |
| $A$, wider contrast in this example | $10/7$ | $227/252$ | $G$ (1672) | $AB$ (2040) |

The first setting drops both $G$ strengths by 24. The second exploits different central coefficients. Under **any** stable common response $y=f(x)$, one gets $`y_*=y_i`$ for R and $`y_*=y_j`$ for C. If $y_i\ne y_j$, this decides the branch without knowing $f$ or its monotonicity. A defined original cross ratio different from one guarantees both reference contrasts are nonzero, by factoring the difference of its numerator and denominator. Only three settings are needed if the reference pair is chosen in advance. A flat contrast gives no decision. This tests branch identity within the two specified models. It cannot certify the trigger or the control calibration.

**Finite trials.** Put $`D=y_i-y_j,\ Z=2y_*-y_i-y_j,\ d=|D|`$. Then $Z=D$ or $-D$. Choose R for $\widehat D\widehat Z>0$, C for negative product, counting ties as failures. Allow fixed systematic errors at most $b$ per setting and $n$ independent Bernoulli trials each. For $d>4b$, a union bound over sign errors and one-sided Hoeffding with squared coefficient sums 2 and 6 gives

$$
\Pr(\mathrm{failure})\le e^{-n(d-2b)^2}+e^{-n(d-4b)^2/3}.
$$

For $b=0,\ y=0.03+0.9q$, the second row needs at most 2,226,602 trials per setting on R or 365,442 on C for this bound to be below 1%. These are illustrative sufficient counts. A prospective guarantee needs a lower bound on the true contrast.

**Mistuning.** For the fifth setting $|\delta x|\le (288-2k^2)|\delta\eta_t|+864|\delta\eta_x|$ on either branch. With $\mathbb ET\le\tau$, $x\ge x_{\min}>0$ throughout the error interval and affine readout, differentiation bounds the resulting bias by

```math
|\beta\,\delta x|\left[\frac{625}{(625+x_{\min})^2}+
\frac{\tau}{100\sqrt{625+x_{\min}}}\right].
```

There is no uniform tolerance over unrestricted waits. At $t=2\pi n/\omega_x$ the probability vanishes while shifting the frequency by a factor $1+1/(2n)$ puts it at its maximum. Arbitrarily small changes of strength can do this for arbitrarily late stops.

Run **python -B check.py** with **python-flint** installed. The checks use 200-bit ball arithmetic for positivity and conditioning and exact fractions for the repeated strengths. Printed decimals are summaries of the certificates.
