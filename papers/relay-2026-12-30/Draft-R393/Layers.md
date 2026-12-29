# How much of a physical law can a finite observer test?

**Daniel John Murray · Bounded Observer · R393 · 29 December 2026 · Mathematical research draft**

[Summary](README.md) · [The observer's memory](Access.md) · [Bounded interaction order](Local.md) · [Calculations](layers.py) · [Results](layers.txt)

A clock can give the right answer at every scheduled tick and the wrong answer in between. Suppose we demand accuracy throughout a time interval, on arbitrarily many clocks. How much of the energy structure of independent clocks does this actually force?

Here is a sharp answer in the finite calibrated model. The crucial quantity is the **logarithm of the required accuracy per clock**. In the [autonomous comparison](Inside.md) and [physical record](Pointer.md), the same formula appears with **memory per clock** in its place. No spatial geometry, interaction graph, tensor decomposition, spectral cutoff or stationary free evolution is used for the lower bound.

## 1. Observation and cost

Use the [R392 calibration](../Draft-R392/Network.md). On an unknown finite carrier a faithful state $\rho$ is restored on average by each of $n$ pairs of repeatable binary questions $X_i,Z_i$. Distinct pairs commute with each other. Then the questions are Hermitian involutions commuting with $\rho$. Set $\hbar=1$, $U_t=e^{-itH}$, and let $`K_{PQ}(t)=\mathrm{Tr}\,\rho P U_t^\dagger Q U_t`$ be the mean product of the two answers. Assume one Hamiltonian for all waits. Fix a half-frequency $g>0$, inverse temperature $\beta>0$ and duration $T>0$. Let

```math
 F_i(t)=\tfrac12\cos(2gt)(K_{X_iX_i}+K_{Z_iZ_i})
        +\tfrac12\sin(2gt)(K_{X_iZ_i}-K_{Z_iX_i}),\qquad
 \epsilon=\frac{1}{nT}\sum_i\int_0^T (1-F_i(t))\,dt .
```

The four correlations are measured at $t$. This is an average over continuous random waits. An arbitrary finite set of point samples need not give the same information. Define $G=\beta g$, $`\mathcal Z=\mathrm{Tr}\, e^{-\beta H}`$, and measure initial free energy above equilibrium in thermal units,

$$
 C=D(\rho\Vert e^{-\beta H}/\mathcal Z).
$$

The clock that chooses the delay, the preparation of challenges, the memory of past answers and the manufacture of $H$ require separate accounts. See [Reader](Reader.md). Neither equilibration nor minimization by nature is an axiom.

## 2. The sharp law

For $0\le q\le1$ let
$$
 I(q)=\tfrac12[(1+q)\log(1+q)+(1-q)\log(1-q)]
$$
with $0\log0=0$. All unmarked logarithms are natural. For $\alpha\ge0$ put $`q_\alpha=I^{-1}(\min\{\alpha,\log 2\})`$ and

```math
 \boxed{R_G(\alpha)=\max_{0\le q\le q_\alpha}\{Gq-I(q)\}
  =Gq_* - I(q_*),\quad q_*=\min\{q_\alpha,\tanh G\}.}
```

**Theorem.** For any sequence of the preceding devices, with $g,\beta,T$ fixed, if
$\liminf_n -n^{-1}\log\epsilon_n\ge\alpha$
(take $-\log0=+\infty$), then
$\liminf_n C_n/n\ge R_G(\alpha)$.
There are sequences attaining the bound with exact initial rates $A_i'(0)=2g$, where $A_i=(K_{X_iZ_i}-K_{Z_iX_i})/2$, and total energy span at most $2gn$. Their errors obey the same exponent requirement even **uniformly over all delays**. One can require $\epsilon_n\to0$ also at $\alpha=0$.

The derivative of $I$ is $`\mathrm{atanh}\,q`$ in the open interval. Once $\alpha$ reaches $I(\tanh G)$ the price per clock equals $\log\cosh G$, that of independent two-level systems. At any subexponential precision target a vanishing cost **per clock** is possible. Equality of leading prices does not establish uniqueness of a Hamiltonian.

**Intermediate scale.** If $\log n\ll r_n\ll n$ and $\epsilon_n\le e^{-r_n}$, the sharp leading total price is $C_n\sim G\sqrt{2n r_n}$ at the optimum. Polynomial precisions fall outside this last equivalence.

## 3. A proof by comparing adjacent groups of signs

Put $B_i=(X_i+iZ_i)/2$, $Y_i=i[X_i,Z_i]/2$. We have
$B_i^\dagger B_i=(1+Y_i)/2$, $B_i B_i^\dagger=(1-Y_i)/2$ and $`\|B_i\|\le1`$.
The $Y_i$ commute and are contractions. For $z=e^{-2igt}$ let $E_i=U_t B_i-zB_i U_t$. Expanding the squares gives

```math
 \mathrm{Tr}\,\rho E_i^\dagger E_i+
 \mathrm{Tr}\,\rho (U_t B_i^\dagger-\bar z B_i^\dagger U_t)^\dagger
                             (U_t B_i^\dagger-\bar z B_i^\dagger U_t)
 =2(1-F_i(t)).
```

In particular the deficits are nonnegative. Taking **both** squares removes any assumption that the wait preserves $\rho$.

Define $M_y=\prod_{i=1}^n(1+y_iY_i)$ for a word $y_i=\pm1$. The matrices $\rho M_y$ are states. Every nonconstant term in the product has zero trace against $\rho$ by flipping one sign with $X_i$. Their uniform average is $\rho$. Let $p_k=2^{-n}\binom nk$ and let $\rho_k$ be the average of these states over the words with $k$ plus signs. Thus $\rho=\sum_k p_k\rho_k$ and $\rho_k\le\rho/p_k$. No physical access to these groups of words is required.

Use a common eigenbasis $a$ of $\rho$ and all $Y_i$, with $\rho$ eigenvalues $r_a$. Choose an energy eigenbasis $h$ with energies $E_h$. For group $k$ sample the pair $(a,h)$ with weights
$$
 \langle a|\rho_k|a\rangle |\langle a|h\rangle|^2,\qquad
 L=\log r_a+\beta E_h+\log\mathcal Z .
$$
In the mixture with weights $p_k$,
$$
 \mathbb E L=C,\quad \mathbb E e^{-L}=1,\quad
 \mathbb E |L|\le C+2,\qquad
 \mathbb E_k e^{-L}\le p_k^{-1}.
$$
The third follows from $`(-L)_+\le e^{-L}`$. This classical representation of the log likelihood works for noncommuting states. It is the spectral construction used by [Nussbaum and Szkoła](https://arxiv.org/abs/quant-ph/0607216) and [Li](https://arxiv.org/abs/1208.1400). Measuring energy is unnecessary.

Fix any scale $m\ge1$. Write $`\phi_k(u)=\mathbb E_k e^{-iuL/m}=\mathrm{Tr}\,\rho_k D U_t`$ with $D=\rho^{-iu/m}\mathcal Z^{-iu/m}$ and $t=\beta u/m$. For an edge flipping site $i$ keep the remaining signs fixed, writing $M_{-i}$ for their product of factors. The endpoint functions $\phi_\pm$ use the two individual words. Cyclicity and commutation with $B_i$ of $\rho M_{-i}D$ give

```math
 \phi_- -z\phi_+= 2\mathrm{Tr}\,\rho M_{-i}D B_i^\dagger E_i .
```

The modulus is at most $`2(\mathrm{Tr}\,\rho M_{-i}E_i^\dagger E_i)^{1/2}`$ by Cauchy–Schwarz. Average site and word uniformly conditional on $j$ plus signs among the others. The two endpoints are uniform in groups $j,j+1$. Removing the condition costs a factor $1/b_j$ inside the square root, where $b_j=2^{1-n}\binom{n-1}{j}$. Indeed the unconditional average of $M_{-i}$ is the identity. Hence, with $\delta(t)=n^{-1}\sum_i(1-F_i(t))$,

$$
 |\phi_j(u)-e^{-2iGu/m}\phi_{j+1}(u)|
       \le 2\sqrt{2\delta(t)/b_j}. \tag{1}
$$

This is the key step. A test at real elapsed time constrains how the distribution of the thermal log likelihood moves from one group to the next.

## 4. A finite bound, including the time window

Choose $k$ and any nonempty set $`J\subseteq\{0,\ldots,k\}`$ of starting groups, $`j_0=\min J<k`$. Set

```math
 b_*=\min_{j_0\le j<k}b_j,\quad P=\sum_{j\in J}p_j,\quad
 d=2G(k-\max J)/m,\quad
 B=2\sqrt{2}(k-j_0)\sqrt{\frac{2mT\epsilon}{\pi\beta b_*}}
       +\frac{4\beta}{\pi mT}.
```

Then
$$
 \boxed{\quad e^{-(C+2)/m}\le 1-P+e^{-d}p_k^{-1/m}+B.\quad} \tag{2}
$$

To see this, telescope (1) from any $j\in J$ to $k$. Average its real part with weight $2/[\pi(1+u^2)]$ for $u\ge0$. The transform of $\cos(ux)$ is $e^{-|x|}$ by elementary Fourier inversion of $e^{-|x|}$. Up to $u=mT/\beta$, Cauchy–Schwarz and the maximum density $2/\pi$ give the first error term in $B$. Beyond that limit the difference of two characteristic functions has modulus at most two. Thus
$$
 \mathbb E_j e^{-|L|/m}
 \le \mathbb E_k e^{-|L+2G(k-j)|/m}+B
 \le e^{-d}p_k^{-1/m}+B.
$$
The last step uses $e^{-|x|}\le e^{-x}$ and concavity of $x^{1/m}$. Use the trivial upper bound one outside $J$ and Jensen's lower bound in the full mixture to get (2). The estimate may be vacuous at small sizes. It remains valid for arbitrarily large hidden energies.

## 5. Limits and sharpness

For $`0<q<1`$ with $I(q)<\alpha$ set $m=n$, $k$ nearest to $(1+q)n/2$, and take $J$ within $n^{2/3}$ of $n/2$. Then $P\to1$, $d\to Gq$ and $`-\log b_*`$ and $-\log p_k$ both equal $n I(q)+o(n)$ by Stirling's formula and unimodality. Thus $B\to0$. Taking logarithms in (2) yields the lower bound $Gq-I(q)$. Continuity and $C\ge0$ cover endpoints.

For the intermediate scale take $m=\sqrt{2n r_n}$, $2k-n$ nearest of the correct parity to $(1-\eta)m$ at fixed $0<\eta<1$, and $J$ within $`\sqrt n\,r_n^{1/4}`$ of $n/2$. Now $`-\log b_*`$ and $-\log p_k$ equal $(1-\eta)^2 r_n+o(r_n)$ since $I(q)\sim q^2/2$. These are $o(m)$ and the error in (2) tends to zero. Let $\eta\downarrow0$.

**A matching family.** Use tracial Pauli factors, $S=\sum_i Y_i$ and threshold $a\in[0,n]$ of the parity of $n$. Compare

```math
 H_{\rm free}=-gS,\qquad
 \boxed{H_a=-gS+g(|S|-a)_+.}
```

The correction is even, so all half-rates are exactly $g$. Energies rise twice as quickly beyond the negative threshold and become constant beyond the positive threshold. The full range stays $2gn$. A flip on site $i$ sees a gap $2g$ unless the sum $S'$ on the other $n-1$ sites has $|S'|>a$. The two exceptional gaps are zero and $4g$, equally frequent. Therefore the **exact** deficit for every site is
$$
 1-F_i(t)=\Pr(|S'|>a)(1-\cos(2gt)). \tag{3}
$$
Here and below probabilities refer to independent uniform mathematical signs.

If $a/n\to q_\alpha>0$, (3) has the required exponent by binomial counts. For $\alpha=0$ take $a$ near $n^{2/3}$ so even the absolute error tends to zero. For $\alpha\ge\log 2$ take $a=n$. The mean energy in thermal units is $`G\mathbb E(|S|-a)_+\le G\sqrt n`$. The leading log partition sum divided by $n$, with the uniform reference measure, tends to

```math
 \max_{-1\le x\le1}\{Gx-G(|x|-q_\alpha)_+-I(|x|)\}=R_G(\alpha).
```

There are only $n+1$ groups, each with log probability $-nI(|x|)+O(\log(n+1))$ for $x=S/n$. The maximum on the positive side stops growing beyond the threshold. For the intermediate upper bound round $a$ up with correct parity from $\sqrt{2(n-1)(r_n+\log4)}$. The elementary bound $\Pr(|S'|>a)\le2e^{-a^2/[2(n-1)]}$ follows from $\cosh t\le e^{t^2/2}$. Equation (3) gives the target error and $C\le G(a+\sqrt n)$. This completes both limits.

The same upper bound permits any subexponential target, including polynomial accuracy. A small change on a very small fraction of the states can change the thermal price by an amount proportional to the size of the system. [Access](Access.md) asks how an observer can actually reach those states. [Local](Local.md) treats a physical restriction that excludes this particular family of many-body corrections.
