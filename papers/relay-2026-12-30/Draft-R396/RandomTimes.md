# Timing a fast impostor

**Daniel John Murray · Bounded Observer R396 · A statistical alternative to two exact intervals**

[Timing theorem](Fringes.md) · [Numerical checks](random_times.py) · [Log](random_times.txt)

A finite menu of exact times can characterize an unbounded frequency in exact arithmetic. With even a small tolerance there is no uniform guarantee. For example, multiply a visible matching family of Pauli controls by the same positive odd integer $q$. For any finite list of phases $\theta_j$ there are arbitrarily large such integers for which $(q-1)\theta_j$ is simultaneously close to zero modulo $2\pi$. To see this, divide the unit cube into small cubes and apply the pigeonhole principle to the fractional parts of $k(\theta_1/\pi,\ldots,\theta_p/\pi)$. Take $q=1+2(k-l)$ for a collision with $k>l$. Improving precision gives unbounded differences or an exact period, whose multiples also work. All of the finitely many uninterrupted and interrupted correlations then converge to the target by continuity. This argument covers any fixed finite set of additional test times for the same ideal device with zero drift.

## 1. A bounded random experiment

There is a way around this particular obstruction with an **ideal continuous random clock**. Retain the tracial preparation of [the timing experiment](Fringes.md). For one row let $\omega=2$ for singles or separate pairs, $2\sqrt2$ for links. A constant row can use any positive $\omega$. Write $T=2\pi/\omega$. Draw two independent uniform numbers in $[0,T]$ and use their absolute difference $t$ as the waiting time. Record the product $Y=\pm1$ of the two answers. Use one of the symmetric integer sets

| Target | $J$ | Score $L=1-Y\sum_{k\in J}\cos(k\omega t)$ |
|---|---|---|
| Constant | $`\{0\}`$ | $1-Y$ |
| Single frequency | $`\{-1,1\}`$ | $1-2Y\cos(\omega t)$ |
| Linked | $`\{-1,0,1\}`$ | $1-Y(1+2\cos(\omega t))$ |

Let $\mu$ be the question's probability distribution of signed energy differences $x$ as in the spectral proof. The expected score is

```math
 \ell=\int R_J(x/\omega)\,d\mu(x),\qquad
 R_J(y)=1-\sum_{k\in J}\mathrm{sinc}^2(\pi(y-k)),
 \quad\mathrm{sinc}(u)=\sin(u)/u.
```

Use the continuous value one at zero. The triangular time law gives the squared modulus of the uniform characteristic function. The cosine product identity and symmetry of $J$ give the displayed sum. There is no requirement that individual scores be nonnegative.

The exponentials $e^{2\pi iku}$ for distinct integer $k$ are orthonormal on $[0,1]$. The subtracted terms are the squares of the overlaps with $e^{2\pi iyu}$. By orthogonal projection $0\le R_J\le1$. In fact,

```math
 \boxed{R_J(y)\ \ge\ \pi^{-2}\min\{1,\mathrm{dist}(y,J)^2\}.} \tag{1}
```

For a nearest integer outside $J$, the omitted squared overlap alone is at least $4/\pi^2$. Otherwise put $h=\mathrm{dist}(y,J)\le1/2$. There is an omitted integer $l$ with $|y-l|\le2$ (choose the second integer on the side of $y$ away from zero, or the nearer absent neighbor). The omitted overlap has modulus $|\sin(\pi h)|/(\pi|y-l|)\ge h/\pi$. Each omitted overlap squared is a lower bound for the projection residual. This proves (1), including ties.

Thus zero expected score is equivalent to the required spectral support. For a link also require $f_a(H,\pi/\omega)=0$ to set the weights to halves. Together with the unchanged zero-time and midpoint tests these scores replace the harmonic grids in the exact theorem. A different realization with the same data remains possible on inaccessible components.

## 2. What survives a nonzero score

* The fraction of spectral weight at distance at least $\omega\Delta$ from $\omega J$, $0<\Delta\le1$, is at most $\pi^2\ell/\Delta^2$. The fraction outside all half-width $\omega/2$ neighborhoods is at most $\pi^2\ell/4$ by the nearest-integer argument (strictly outside).
* In the eigenbasis of $H$ replace each visible frequency by a nearest allowed frequency to form a matrix path $\widetilde Q(t)$. The tracial root-mean-square difference is at most $\pi\max(2,\omega|t|)\sqrt\ell$. Indeed the squared phase error is at most $\min(4,(\omega t)^2\mathrm{dist}(x/\omega,J)^2)$ entry by entry. This bound concerns one question trajectory. The rounded path need not be a sign or arise from one common Hamiltonian.
* There is no consequent bound on the root-mean-square **generator** error without further control of the tails. In a tracial direct sum let a fraction $1/N$ of the space run at odd speed $2N+1$ and the rest at speed one. All signed correlations change by at most $2/N$. The single-frequency score is $1/N$, while the root-mean-square difference in control strength is $2\sqrt N$. An accurate curve for a question has a weaker meaning than an accurate generator.

## 3. A predeclared discrimination example

Compare one ordinary single-control row with the same row run at an integer multiple $q\ge2$ of its frequency. Their expected scores are exactly zero and one. The score lies in $[-1,3]$. With 256 independent launches reject the target when the sample average reaches $1/2$. If each mean can shift by at most 0.05 from its stated value, the probability of either type of error, separately, is at most
$$
 \exp[-2\cdot256\cdot0.45^2/4^2]<0.00154
$$
by the bounded independent sum inequality. This test distinguishes the two stated alternatives. It does not certify a complete graph from 256 trials. The numerical file checks the formulas with synthetic examples only.

The assumed timing distribution matters. Digitizing a continuous clock onto a fixed finite grid restores the first obstruction for sufficiently fast alternatives. The error allowance above concerns the score mean. A small error in a nominal time by itself cannot ensure a small error in the mean for unrestricted frequencies. The argument identifies a resource that a physical theory of the observer would have to supply or replace.
