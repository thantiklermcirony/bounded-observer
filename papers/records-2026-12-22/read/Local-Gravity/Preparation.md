[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Preparation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What it costs to make the sign certain

[Guide](README.md) · [Source assumption](Excess.md) · [Mode construction](Fluctuations.md) · [Numerical illustrations](../../collection/Local-Gravity/prep.py) · [Results](../../collection/Local-Gravity/prep.txt)

**Two units of mean occupation suffice for a perfectly positive limiting record.** At exactly that price the preparation must change the second moments of the level-two number state. Keeping both moments fixed makes a zero error impossible, although the optimum error is numerically about $0.000063$.

## 1. Specify the decision

Use the selected signal oscillator of [Excess §3](Excess.md), $Q=(a+a^\dagger)/\sqrt2$, $[Q,P]=i$, and the reference vacuum. Consider an ideal spectral measurement of the limiting normalized record
$$
 R=Q^2-\tfrac12,\qquad u=\langle R\rangle,\qquad
 N=a^\dagger a=\tfrac12(P^2+Q^2-1).
$$
For positive loading $u>0$, the sign of a nonzero design coefficient times $R$ is correct when $R>0$. Thus $c=1/\sqrt2$, $`\Pi=\mathbf1_{\{|Q|<c\}}`$ and the error is $\epsilon=\langle\Pi\rangle$. Endpoints have probability zero. The budget is $\langle N\rangle\le b$ in this **fixed** pair. It counts neither the full physical field energy nor the preparation device. Changing the mode normalization or reference changes the problem.

The deterministic clock in (1) of Excess responds to expectations. It has no such sampling error. The probabilities here concern a proposed fluctuating record with the displayed limiting law. They do not establish a physical measurement of gravity. If the task is detecting an excitation against vacuum, the same positive rule has false alarm probability $\mathrm{erfc}(c)\simeq0.31731$ in vacuum. Perfect sensitivity alone gives no perfect detection test. With equal prior probabilities the error of this binary rule is $(\epsilon+\mathrm{erfc}(c))/2$.

## 2. A sharp threshold

Any finite-mean-occupation wavefunction belongs to $H^1(\mathbb R)$ with $q\phi\in L^2$. Zero error forces it to vanish on the inner interval and have zero boundary trace on the two exterior half-lines. The level-two oscillator eigenfunction
$$
 h(q)=(2q^2-1)e^{-q^2/2}
$$
is strictly positive on each exterior and vanishes at its finite endpoint. It is the Dirichlet ground state there. Indeed on either exterior the quadratic form of $N-2$ is $\tfrac12\int h^2|(\phi/h)'|^2$ on compactly supported test functions, extending the inequality by form closure. Ground states on each side are simple by the second-order equation with a fixed zero boundary value.

It follows that $\langle N\rangle\ge2$. Equality holds precisely for states on the span of the two exterior restrictions of $h$, extended by zero. This includes mixed states because every positive-weight component must have zero inner probability. The symmetric real choice has zero means. Every minimizer has
$$
 \langle Q^2\rangle\simeq3.10398161,\qquad
 \langle P^2\rangle=5-\langle Q^2\rangle,\qquad u\simeq2.60398161 .
$$
The first value is the ratio of the exterior integrals of $q^2h^2$ and $h^2$. In particular it exceeds $5/2$ strictly, also seen by integrating the oscillator equation against $qh'$ on the right exterior, giving $\langle Q^2-P^2\rangle=c|h'(c)|^2/(2\int_c^\infty h^2)>0$.

The boundary derivative jumps on extension. These minimizers have finite mean occupation and infinite second occupation moment. A finite number-state expansion cannot vanish on an interval unless it vanishes everywhere. Smooth compactly supported exterior approximants retain zero error with mean occupation approaching two from above, by density in the Dirichlet form. Such smooth preparations avoid imposing only two-point regularity on the selected mode.

## 3. The optimum below two

Let $\lambda(t)$ be the ground eigenvalue of $N+t\Pi$, $t>0$. Its normalized eigenfunction $\phi_t$ is even and strictly positive by the one-dimensional ground-state equation. Then
$$
 b(t)=\lambda(t)-t\lambda'(t),\qquad
 \epsilon_{\min}(b(t))=\lambda'(t).
$$
Indeed $\lambda'=\langle\Pi\rangle_t$ by differentiating the simple eigenvalue. Every admissible state obeys $b+t\epsilon\ge\lambda(t)$ with equality at that budget for the ground state. Moreover $\lambda''<0$ since the second derivative is minus twice the positive reduced inverse of $N+t\Pi-\lambda$ applied as a quadratic form to $(\Pi-\lambda')\phi_t\ne0$. Hence $b(t)$ increases strictly from zero. As $t\to\infty$, $\lambda\le2$ by the exterior trial and $\epsilon\le2/t$. Compactness under bounded oscillator energy gives a zero-error limit along subsequences. Lower semicontinuity and §2 force $b(t)\to2$. Dilation of $\phi_t$ at stationarity gives $\langle Q^2-P^2\rangle=2tc|\phi_t(c)|^2$, so the optimum has $u>b(t)>0$.

| Budget | Minimum sign error | Loading at optimum |
|---|---|---|
| 0.5 | 0.253860 | 0.95206 |
| 1 | 0.091241 | 1.51804 |
| 1.5 | 0.013234 | 2.04389 |
| 1.8 | 0.000838 | 2.37989 |
| 2 | 0 | 2.60398 |

For comparison, levels one and two both give $\mathrm{erf}(c)-2ce^{-1/2}/\sqrt\pi\simeq0.198748$ by integrating their densities. At occupation two a real coherent state with mean $Q=2$ and a centred pure squeezed state with $Q$ variance $5/2+\sqrt6$ give errors $0.033678$ and $0.249392$. These examples have different loadings. At fixed $u=2$, a real coherent state of mean $\sqrt2$ and a centred Gaussian of variance $5/2$ give errors $0.157305$ and $0.345279$. Every finite Gaussian with nonzero quadrature variance has positive error.

## 4. Keep the entire level-two quadratic source

Minimize the error under the two caps $\langle Q^2\rangle,\langle P^2\rangle\le5/2$. An optimum exists by trace-norm compactness of states with bounded occupation, obtained by projecting onto the first $k$ levels with omitted weight at most $2/k$. The error is continuous and the moment caps are closed. Its minimum is strictly positive by §2.

The optimum is the ground state of
$$
 \tfrac12(P^2+\omega^2 Q^2)+t\Pi
$$
for suitable $\omega,t>0$. To see this, separate the convex set of achievable triples of the two moments and error, extended upwards coordinatewise, from the open box below the two caps and optimal error. The supporting coefficients are nonnegative. The error coefficient is positive by strict feasibility of the vacuum. Both moment coefficients must be positive too. With only a position penalty one can approach the boundary from outside with arbitrarily narrow packets, giving zero error at position cost below the cap. With only a momentum penalty one can use broad exterior packets with arbitrarily small momentum cost. Either would contradict the supporting inequality. Thus both caps bind, and rescaling the supporting operator gives the claimed oscillator.

The unique real even ground state has zero means and zero symmetrized cross moment. It therefore has **exactly the same full second moments as level two**. Keeping the idle mode in vacuum and the same independent complement preserves the entire excess two-point source and the initial gravitational data of Excess. The numerical solution gives $\omega\simeq1.33014$, $t\simeq618.379$, $\epsilon\simeq0.0000626892$. This is also the optimum for exact loading two and occupation at most two. In that problem $\langle Q^2\rangle=5/2$ already enforces the other cap.

The calculator matches the even interior solution $`e^{-\omega q^2/2}\,{}_1F_1((t/\omega-\nu)/2;1/2;\omega q^2)`$ to the decaying exterior parabolic cylinder function $`D_\nu(\sqrt{2\omega}\,q)`$ at $c$. The energy is $\omega(\nu+1/2)$. It checks the position moment from dilation against quadrature. The decimals use floating point and numerical integration through $q=12$ with SciPy. The threshold and variational statements above are analytic.

## 5. Buy a margin at fixed loading

For $u=2$ take the real even wavefunction proportional to $z^2e^{-kz}$ with $`z=(|q|-d)_+`$ and $d=\sqrt{5/8}$. Under its squared density $z$ has gamma shape five and rate $2k$. Choose the positive root
$$
 \tfrac18+5d/k+15/(2k^2)=2 .
$$
Then $k\simeq3.31487$, $\langle P^2\rangle=k^2/3$ by integrating the squared derivative, and $\langle N\rangle\simeq2.58139$. It has a finite fourth momentum moment and $R\ge1/8$ with probability one. The signal position loading is unchanged. Its larger partner momentum changes the remote initial stress unless compensated, so this preparation is outside the matched test of §4.

Even for a noncommuting bounded self-adjoint additive error $D$ with $`\|D\|\le\delta`$, the wrong-sign probability of $R+D$ is at most $\min(1,64\delta^2)$. Put $P_-=\mathbf1_{(-\infty,0]}(R+D)$ and $P_+=\mathbf1_{[1/8,\infty)}(R)$. Differentiate $P_-e^{s(R+D)}e^{-sR}P_+$ from zero to infinity on the operator domain. The derivative norm is at most $\delta e^{-s/8}$, and the product tends to zero. Integrating gives $`\|P_-P_+\|\le8\delta`$. This criterion requires an actual operator bound. Convergence of a mean or a small classical loading alone supplies none.
