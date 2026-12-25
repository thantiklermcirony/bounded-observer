# Aperture, loss and the cost of accuracy

[Main paper](README.md) · [Scope of checks](Checks.md)

**R147 · Mathematical appendix · Conditional results [D]**

A particle sent farther has more time to radiate. Lowering its momentum reduces that loss and spreads out the packet. How large must the transmitter and receiver be to make both losses small?

In the one-sided band model below, write $\ell=(bT)^{1/3}$ and let $C$ be the smaller aperture length divided by $\ell$. Arbitrarily accurate transfer of one excitation is possible along a sequence of increasing times **if and only if** $C\to\infty$. In the regime $C\to\infty$ with $C\le\ell^2$, the best achievable worst error satisfies

```math
\inf_{\|f\|_2=1}\max(\epsilon_S,\epsilon_R)
=\Theta\left(\left(\frac{\log C}{C}\right)^3\right).
```

The constants are uniform in the two aperture lengths and time in this regime. All logarithms are natural. The condition $C\le\ell^2$ means that the smaller physical length is at most $bT$. The proof below makes no claim about the optimal error rate beyond that range.

## 1. The model and the measurement

Use dimensionless units. For each $`0<p<1`$ the Hamiltonian on the half-line of sites $0,1,\ldots$ is

$$
H(p)=xpI+bpJ_g,\qquad x=4/3,\quad b=1/6,\quad g=p.
$$

Here $J_g$ has zero diagonal, hopping $g$ between sites 0 and 1 and hopping 1 on all subsequent links. Site 0 is the bare particle. Sites $1,2,\ldots$ represent a radiation channel. The half-line coordinate is internal. Physical position is Fourier conjugate to $p$. The coupling from the bare site is $bp^2$. Only the bare site is prepared and read.

Let $f\in L^2(0,1)$ be the initial unit momentum amplitude. The sender interval of length $L_S$ is centred on 0. The receiver interval of length $L_R$ is centred on $xT$ at time $T$. Sender error $\epsilon_S$ is the fraction of the initial norm squared outside the sender. Receiver error $\epsilon_R$ is one minus the **unconditional** probability of detecting the bare particle in the receiver. It includes all radiation loss. The two numbers describe preparation quality and output success on the prepared state. There is no preliminary projective measurement that would disturb this state.

Write $q=\ell p$ and set $G(q)=\ell^{-1/2}f(q/\ell)$ for $`0<q<\ell`$, extending it by zero. The packet has unit norm. In units of $\ell$ let $A=L_S/\ell$, $B=L_R/\ell$, $C=\min(A,B)$ and $I_D=[-D/2,D/2]$. Use the Fourier convention

```math
(\mathcal Fh)(z)=\frac{1}{\sqrt{2\pi}}\int_0^\infty e^{iqz}h(q)\,dq .
```

Translation by $xT$ removes the phase $e^{-ixpT}$. The remaining amplitude multiplier is $m_\ell(q)=\langle0|e^{-ibpTJ_p}|0\rangle$ on the band. Put it equal to zero outside. Thus

```math
\epsilon_S=1-\|1_{I_A}\mathcal FG\|_2^2,\qquad
\epsilon_R=1-\|1_{I_B}\mathcal F(m_\ell G)\|_2^2,\qquad
\eta=\max(\epsilon_S,\epsilon_R).
```

These probabilities use the ordinary spatial projection compressed to the allowed band, a positive operator valued measurement. The model allows nonzero preparation tails. Exact compact localization of a nonzero band-limited state is impossible. The aperture is a length budget. A microscopic apparatus realizing this measurement or creating every trial state is an additional physical requirement.

## 2. Exact survival and uniform bounds

For completeness, let $r(z)$ be the first-site diagonal resolvent of the unit-hopping tail in the convention $(z-J)^{-1}$. Removing the first site leaves an identical tail. A Schur complement gives $r=1/(z-r)$, so

$$
r(z)=\frac{z-\sqrt{z^2-4}}2,\qquad
R_p(z)=\langle0|(z-J_p)^{-1}|0\rangle=\frac{1}{z-p^2r(z)} .
$$

Choose the square root asymptotic to $z$ at infinity. For each fixed $`0<p<1`$ there is no exterior pole because $|r(s)|\le1$ for real $|s|\ge2$. On the open band the imaginary part of the denominator from above is $p^2\sqrt{4-s^2}/2>0$. The denominator stays nonzero at the edges too. The resolvent therefore has continuous upper boundary values on compact real intervals. Stieltjes inversion gives the entire unit spectral mass as the density

$$
\rho_p(s)=\frac{p^2\sqrt{4-s^2}}{2\pi[(1-p^2)s^2+p^4]}
\quad (|s|<2)
$$

and zero elsewhere. Substituting $s=p^2u$ and using $bp^3T=q^3$ yields

```math
m_\ell(q)=\int_{\mathbb R}e^{-iq^3u}h_p(u)\,du,\qquad
h_p(u)=\frac{\sqrt{(4-p^4u^2)_+}}{2\pi[1+(1-p^2)u^2]}.
```

Here $`(v)_+=\max(v,0)`$. The density is even, decreases away from zero and has height $1/\pi$. Its total variation is $2/\pi$. Integration by parts against the oscillation gives

$$
|m_\ell(q)|\le\min\left(1,\frac{2}{\pi q^3}\right).
$$

The unit Cauchy density $h_0(u)=1/[\pi(1+u^2)]$ has Fourier integral $e^{-|t|}$ at frequency $t$, by the residue at the enclosed pole $i$ or $-i$. Since $h_p\le h_0/(1-p^2)$ and both integrate to one, the positive part of $h_p-h_0$ has integral at most $p^2/(1-p^2)$. Twice this bounds their $L^1$ distance. In particular,

```math
|m_\ell(q)-e^{-q^3}|\le \frac{2p^2}{1-p^2}\qquad(0<q<\ell).
```

For $\ell\ge2$ and $16/\ell^2\le q<\ell$ these bounds imply

$$
1-|m_\ell(q)|^2\ge\frac14\min(q^3,1). \tag{1}
$$

Indeed, at $q\ge1$ the loss is at least $1-4/\pi^2$. At $q\le1$ we have $p\le1/2$ and the Cauchy approximation error is at most $4q^2/\ell^2\le q^3/4$. Convexity gives $e^{-q^3}\le1-(1-e^{-1})q^3$. Together these imply $1-|m_\ell|\ge q^3/4$, which also bounds the loss from below.

## 3. The localization inequality that gives the logarithm

Take any $h$ supported on $(0,\ell)$ with $`\|h\|_2\le1`$. Write $F=\mathcal Fh$. If $\int_{\mathbb R\setminus I_C}|F|^2\le\eta$, then

```math
\int_0^\ell e^{-Cq}|h(q)|^2\,dq\le2\sqrt{\eta}. \tag{2}
```

To see this, positive frequencies make $F$ bounded and analytic in the upper half-plane. Boundedness follows from the finite band and $|e^{iq(z+iy)}|\le1$ for $y\ge0$ and real $z$. At height $y=C/2$ the Poisson kernel is $P_y(t)=y/[\pi(t^2+y^2)]$. At any real $z$ define

```math
w=(P_y*1_{I_C})(z),\quad u=(P_y*|F|^2)(z),\quad
v=(P_y*(1_{\mathbb R\setminus I_C}|F|^2))(z).
```

The weight $w$ is maximized at the interval centre, where it equals $2\arctan(C/(2y))/\pi=1/2$. The analytic mean inequality gives, for $`0<r<2`$,

```math
|F(z+iy)|^r\le(P_y*|F|^r)(z)
\le w\left(\frac{u-v}{w}\right)^{r/2}
+(1-w)\left(\frac{v}{1-w}\right)^{r/2}.
```

For the first inequality apply the subharmonic mean inequality to $|F|^r$ after the disk map $\zeta\mapsto z+iy(1+\zeta)/(1-\zeta)$. Increase the disk radius to one. Boundedness allows dominated convergence, and uniform angular measure becomes the Poisson weight on the line. The second inequality uses concavity on each piece. Taking the power $2/r$ and letting $r$ decrease to zero gives

$$
|F(z+iy)|^2\le
\left(\frac{u-v}{w}\right)^w
\left(\frac{v}{1-w}\right)^{1-w}\le2\sqrt{uv}.
$$

The last step uses $w^{-w}(1-w)^{-(1-w)}\le2$, $v\le u$ and $w\le1/2$. Zero integrals follow by a limit. Integrating over $z$ and applying Cauchy–Schwarz gives at most $2\sqrt\eta$, since $\int u\le1$ and $\int v\le\eta$. Plancherel at height $y$ gives the left side of (2).

This use of a one-sided band matters. If negative momenta also contribute freely, the upper half-plane exponential can grow on those modes and the argument does not establish (2).

## 4. Necessary aperture

Choose $h=G$ when the sender is smaller and $h=m_\ell G$ when the receiver is smaller. In both cases its squared norm is at least $1-\eta$, its outside probability is at most $\eta$ and $|h|\le|G|$. Equation (2) bounds the mass of $h$ below any $a>0$ by $2e^{Ca}\sqrt\eta$. Hence

```math
\int_a^\infty|G(q)|^2\,dq\ge 1-\eta-2e^{Ca}\sqrt\eta .
```

All lost bare norm contributes to receiver error. By (1), for $\ell\ge2$ and $a\ge16/\ell^2$,

$$
\eta\ge\epsilon_R\ge\frac14\min(a^3,1)
\left(1-\eta-2e^{Ca}\sqrt\eta\right). \tag{3}
$$

Taking $a=1$ rules out $\eta\to0$ on any subsequence with bounded $C$. Now let $C\to\infty$ with $C\le\ell^2$ and choose $a=\log C/C$. Eventually $16/\ell^2\le a\le1$. If $\eta\le a^3/16$ then $2e^{Ca}\sqrt\eta\le(\log C)^{3/2}/(2\sqrt C)\to0$. Eventually the bracket in (3) is at least $1/2$, forcing $\eta\ge a^3/8$, a contradiction. This proves the lower order bound.

## 5. A matching packet

For large $C\le\ell^2$, set $n=\lceil3\log C\rceil$. Take $G$ proportional to the $n$-fold convolution of $1_{[0,8/C]}$ with itself and normalize in $L^2$. Its momentum support ends at $Q=8n/C$, eventually below 1 and inside the allowed band. Its spatial intensity is proportional to $\mathrm{sinc}^{2n}(4z/C)$, where $\mathrm{sinc}(t)=\sin(t)/t$ with value 1 at zero.

The fraction $\delta$ outside $I_C$ obeys

$$
\delta\le\frac{2}{2n-1}\left(\frac35\right)^{2n}\le2C^{-3}.
$$

Indeed the numerator in the intensity ratio is at most $`2\int_2^\infty t^{-2n}\,dt`$, while the denominator is at least $2(5/6)^{2n}$ from $|t|\le1$. The last inequality uses $6\log(5/3)>3$. This bounds $\epsilon_S$ and also bounds the freely translated packet's outside probability at the receiver.

On the support of $G$ the uniform amplitude error satisfies

```math
E=\sup_{0<q\le Q}|1-m_\ell(q)|\le Q^3+4Q^2/\ell^2\le5Q^3
```

eventually, since $1/\ell^2\le1/C\le Q$. The missing bare norm squared is at most $2E$, by $1-|m_\ell|^2\le2|1-m_\ell|$. The outside amplitude norm after propagation is at most $\sqrt\delta+E$ by the triangle inequality and Plancherel. It follows that

$$
\epsilon_R\le2E+(\sqrt\delta+E)^2=O\left((\log C/C)^3\right).
$$

This gives the upper bound. If $C>\ell^2$, perform the same construction with $\min(C,\ell^2)$ in place of $C$. Both actual apertures contain these smaller intervals, so sufficiency holds whenever $C\to\infty$ and $T\to\infty$.

## 6. At the critical width

There is a stronger failure if the sender alone must become perfectly confined. Suppose $A$ stays bounded and $\epsilon_S\to0$. Applying (2) with $A$ gives, for every fixed $a>0$,

```math
\|m_\ell G\|_2^2\le2e^{Aa}\sqrt{\epsilon_S}+\frac{4}{\pi^2 a^6}.
```

First take the upper limit in time, then let $a\to\infty$. Even total bare survival tends to zero, irrespective of receiver size.

If finite leakage is allowed and $A,B>0$ are fixed, the optimal worst success $1-\inf\eta$ converges instead to

```math
\sup_{\substack{G\in L^2(0,\infty)\\\|G\|_2=1}}
\min\left(\|1_{I_A}\mathcal FG\|_2^2,\,
\|1_{I_B}\mathcal F(e^{-q^3}G)\|_2^2\right).
```

For fixed bounded $q$ the Cauchy approximation is uniform as $\ell\to\infty$. The total variation bound controls the remaining tail uniformly. Thus the extension of $m_\ell$ by zero converges in supremum norm to $e^{-q^3}$ on the positive half-line. This changes either trial success by at most twice the multiplier error. The unit vectors truncated to $(0,\ell)$ and renormalized approximate any fixed trial vector, proving the limit of the suprema.

The limiting value is strictly between zero and one. A positive constant packet on a finite frequency interval, normalized, gives positive intensity near both spatial centres. The limiting receiver operator has squared Hilbert–Schmidt norm $B\int_0^\infty e^{-2q^3}dq/(2\pi)<\infty$, so it is compact and attains its norm. Multiplication by $e^{-q^3}$ strictly reduces the norm of every nonzero vector, which makes that maximum strictly below one.

## 7. What the result decides

This architecture permits a spatially well-confined, high-probability signal despite eventual decay at every fixed positive momentum. It requires increasing physical resources. For example, sublinear lengths $L_S=L_R=\ell\log\ell$ suffice. The logarithmic penalty in the error bound follows from the joint requirements of a one-sided spectrum, small tails and small radiative loss. The calculation treats a single excitation, a single observation time and a bare-channel spatial measurement. Collecting emitted radiation, introducing a second momentum direction, deploying multiple probes or integrating over time changes the optimization problem. No microscopic speed selection or universal apparatus bound follows from this example.
