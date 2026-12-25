# What survives on the density half-line?

**Daniel John Murray · The Bounded Observer · R189 · Transfer and obstruction**

[Guide](README.md) · [Scan](Scan.md) · [Half-line scattering](Constraint.md) · [R186 matter law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R186/Main.md)

A ring makes a perfect stationary state easy. The density coordinate $`x=(n_*/n)^{1/3}`$ runs from zero to infinity. In one natural stress class an exact normalizable state is impossible on this domain. A **finite spectral window** retains the separation.

## 1. A pressure obstruction

Use $L^2((0,\infty),dx)$ with finitely many internal components, $\beta>0$, and the Dirichlet or Neumann Laplacian $p^2=-\partial_x^2$ at zero. Set $C=M(x)-\beta p^2$ for bounded differentiable Hermitian $M$ with $xM'$ bounded. In this note $M$ denotes the *rescaled* load after the lapse choice, proportional to $I+2H/A$ in [the reference convention](Constraint.md). For fixed internal state the density and pressure are proportional to $x^{-4}M$ and $x^{-4}(M-xM')/3$, with the same positive factor. Thus strict pressure below density for every internal state means $2M+xM'>0$.

**Claim.** Under this strict inequality there is no nonzero square-integrable zero eigenvector of $C$.

**Proof.** The unitary dilation $V_s\psi(x)=e^{s/2}\psi(e^s x)$ preserves both domains. For a zero eigenvector, $\langle\psi,[C,V_s]\psi\rangle=0$. Pull $V_s$ to the left of the commutator. The remaining operator is

$$
 M(e^{-s}x)-M(x)-\beta(e^{2s}-1)p^2.
$$

Divide by $s$ and take $s\to0$. Strong continuity, bounded logarithmic derivative and dominated convergence suffice. We obtain $0=\langle xM'+2\beta p^2\rangle=\langle xM'+2M\rangle$, which contradicts strict positivity. No eigenvector domain assumption for the dilation generator is needed. $\square$

A fixed wall away from zero or a boundary with its own length need not respect dilation. A physical inner product on generalized solutions is also different. The calculation explains the role of a flux or scattering construction. It does not forbid such records.

## 2. A finite window that survives

Use $k=2^{60}$, $L=2^{22}$, $A=k$, $\beta=1/(2k)$ and set

$$
 a=k+2,\quad c=k+6,\quad
 m_0=a^2/(2k)-1/2,\quad m_1=c^2/(2k)-2,\quad E=m_1+3/4.
$$

Choose $\tau=x$ through $x=L+1$. On the next unit interval take $\tau'=1-3z^2+2z^3$, $z=x-L-1$, and thereafter $\tau'=0$, matching values continuously. Set $U=e^{4i\tau(x)}$ and use $F,Q,P$ from [Budget](Budget.md). Our load and constraint are

```math
 M_t=\begin{pmatrix}m_0&U\\ U^\dagger&m_1\end{pmatrix}+tQ,\qquad C_t=M_t-\beta p^2 .
```

The second column of $M_t-E$ is unchanged in form from the ring. Therefore the entire positive-clock bound in [Scan](Scan.md) applies, with this $E$. The first diagonal distance $E-m_0=13/4+16/k$ is even larger than on the ring. All load eigenvalues lie below $E$. Also $M_t\ge kI/2$ since $m_0-k/2\ge3/2$, $m_1-k/2\ge4$ and the off-diagonal magnitude at zero setting is one. In R186 notation the activation $H=M_t-kI/2$ is positive and bounded independently of large $k$.

Use the real envelope

$$
 g(x)=\sqrt{8/(3L)}\sin^2(\pi(x-1)/L)
$$

on $[1,L+1]$ and zero elsewhere. Its value and first derivative vanish at the endpoints. It lies in both domains, with $`\|g\|=1`$, $`\|g'\|=2\pi/(\sqrt3 L)`$ and $`\|g''\|=4\pi^2/(\sqrt3 L^2)`$. Put $w=g e^{-icx}$, $v=(0,w)$ and $\Psi=(2Uw,w)/\sqrt5$. On this support the two momenta are centered at $-a,-c$. The load cancels the central kinetic energies, and $Q\Psi=0$. Only derivatives of $g$ remain. Therefore

```math
 r=\|C_t\Psi\|\le (c/k)\|g'\|+\|g''\|/(2k)
 <1/10^6 .
```

For the window projection $\Pi$ at zero with $\epsilon=1/4096$, $`\|(I-\Pi)\Psi\|\le r/\epsilon`$ by spectral integration. Thus

```math
 \|\Pi v\|\ \ge\ |\langle\Psi,v\rangle|-r/\epsilon
 > 1/\sqrt5-0.004096,\qquad \|\Pi v\|^2>0.19.
```

The same launch works for all settings. No periodic identification, selected branch, plane-wave normalization or extrapolation from an exact eigenvector on this domain is used.

## 3. The constitutive check

Let $m$ denote any normalized internal expectation of $M_t$ at fixed vector. The phase switch gives $|m'|\le4$, $|m''|\le22$, both zero beyond $X=L+2$. For example, $|U''|\le16+4\max|\tau''|\le22$. Thus $m\ge k/2$, $m-xm'>0$ and $2m+xm'>0$. The squared longitudinal response at fixed internal state is

$$
 \frac{4m-4xm'+x^2m''}{3(4m-xm')}.
$$

The numerator is at least $2k-16X-22X^2>0$, and the denominator exceeds it by at least $4k-4X-22X^2>0$. These are checks on a specified homogeneous constitutive law. They do not prove full perturbative stability or give a microscopic source for the exponential phase pattern.

The large numbers are sufficient mathematical choices. The half-width relative to the common $k/2$ offset is $2^{-71}$, about $4.24\times10^{-22}$. This would be an extreme calibration requirement unless that offset cancels physically. [The arithmetic](budget.py) uses exact rationals before taking differences. The test extracts the kinematic spectral weight of a specified launch around a constraint, which changes under a change of normalization of the constraint unless the resolution is transformed too. A clock-independent realization of **that filter** and a measured budget are still missing. The first-order square root for constant load cannot be substituted for the second-order equation used here. The statement concerns a positive-clock alternative, not the R188 mean trajectory.
