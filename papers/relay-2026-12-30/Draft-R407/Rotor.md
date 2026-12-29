# A rotating question replaces a list of clock positions

**Daniel John Murray · Bounded Observer R407 · 30 December 2026 · Written theorem for review**

[Main problem](Hierarchy.md) · [Clocks](Clock.md) · [Numerical construction](rotor.py) · [Report](rotor.txt) · [Timing costs](Costs.md)

A device can exhibit a separation of order $k$ without having one internal position for every reading. We give three resource bounds. Use the channel and classical-record definitions of [Hierarchy](Hierarchy.md), and $n=k-1\ge2$.

* **Finite and closed.** On $[0,\pi]$, both the required environment dimension and Hamiltonian spectral width are $O(\log n)$. The Hamiltonian is fixed during a launch.
* **Finite and dissipative.** On $[0,\infty)$, at most 80 environment states outside the visible qubit, with two Markovian decays, suffice at every order. We count Hilbert dimension of the finite auxiliary system. The reservoir is external to that count.
* **Closed with continuous spectrum.** On $[0,\infty)$ a bounded Hamiltonian works at every order with the same upper bound on spectral width. The environment is infinite-dimensional.

Each order has its own calibrated parameters. Larger orders cost contrast resolution and, depending on implementation, long waits or small spectral scales. These are existence results. There is no claim of a universal lower bound on a quantum memory's dimension as a function of observed order.

## 1. A continuum of directions

Put $c_m=1/[m\sin(\pi/(2m))]$ for $m\ge1$ and
$$
 \eta=\tfrac12(c_n+c_{n-1}),\qquad g=\eta-c_n>0 .
$$
These thresholds decrease since the sinc function decreases from zero argument to $\pi/2$. Here $\eta\le(1+1/\sqrt2)/2 <\sqrt3/2$ and $g\sim\pi/(12n^3)$ by expansion of $c_m=2/\pi+\pi/(12m^2)+O(m^{-4})$. This visibility is slightly lower than in the discrete construction.

**Every list of at most $n-1$ equatorial questions at this strength has a common parent.** Order the distinct unoriented axes in a half turn, with gaps $\gamma_i$ summing to $\pi$ including the last gap back to the first antipode. With $m$ distinct axes the perimeter of their signed hull at radius $\eta$ is
$$
 4\eta\sum_{i=1}^m\sin(\gamma_i/2)
 \le 4\eta m\sin(\pi/(2m))\le4.
$$
This is Jensen's inequality followed by $`\eta<c_{n-1}\le c_m`$. Use [the planar parent proof](Hierarchy.md). Empty lists need no parent. Reversing an axis just exchanges its signs.

Let $R$ reset the qubit to zero. Let $E_\phi$ measure the equatorial direction $u(\phi)=(\cos\phi,\sin\phi,0)$ with visibility $\eta$ and prepare the two $Z$ eigenstates according to the result. Consider

```math
 {\cal E}_t=x(t)\mathrm{id}+(1-x(t))\{z(t)R+(1-z(t))E_{\phi(t)}\}. \tag{1}
```

The weights lie in $[0,1]$. Provided $x$ is nonincreasing on the observation interval, every selection of at most $n$ times is classically reproducible. Use the same random activation and first-unitary reversal as in [Hierarchy, section 4](Hierarchy.md). Only the questions **after** the first active time need a joint measurement. At most $n-1$ remain. Neither $z$ nor $\phi$ needs to be monotone.

Put $e=g^2/64$. At a reset time $t_0>0$ require $x(t_0)\le e$ and $1-z(t_0)\le e$. At later times $t_{j+1}$ require $z(t_{j+1})\le e$ and $\phi(t_{j+1})=j\pi/n$ modulo $2\pi$. Then the first output on $I/2$ has probability $\epsilon=[1-(1-x(t_0))z(t_0)]/2\le e$ of reading one. The signed later contrast satisfies $W\ge\eta(1-e)^2$. Hence
$$
 W-c_n-2\sqrt\epsilon\ \ge\ g-2e-g/4\ \ge\ 23g/32>0 ,
$$
using $g\le1$. This excludes a common classical tree. The construction has positive margin even with both switches imperfect.

## 2. A five-level phase reference

Use a register with basis $|l\rangle$, $l=0,\ldots,4$ and state
$$
 |p_\phi\rangle=\sum_{l=0}^4 b_l e^{-il\phi}|l\rangle,\qquad
 b_l=\sin((l+1)\pi/6)/\sqrt3 .
$$
These coefficients have squared sum one and $\sum_{l=0}^3 b_lb_{l+1}=\cos(\pi/6)$ by the sine addition rule with zero boundary values. On qubit and register the fixed Hermitian operator
$$
 D=\frac{\eta}{\cos(\pi/6)}\sum_{l=0}^3
 \big(|0,l\rangle\langle1,l+1|+|1,l+1\rangle\langle0,l|\big)
$$
is a contraction by its disjoint two-state blocks. The effects $(I\pm D)/2$ compressed to $p_\phi$ are precisely $`(I\pm\eta\,u(\phi)\cdot\sigma)/2`$. Prepare the qubit's $Z$ outputs accordingly. This requires no readout of a continuous classical axis during operation.

The channel from the ten-dimensional joint input to the qubit can be realized unitarily with a four-level blank in addition to the five-level register. Its Kraus rank is at most twenty, and the five-by-four output environment supplies exactly twenty dimensions. Extend the dilation isometry to a unitary. A reset conditional on the same registers is implemented by another unitary with the same capacity.

## 3. The finite closed device

For $r=\lceil\log(e)/\log(\cos^2(\pi/8))\rceil$, choose
$$
 x(t)=\cos^{2r}(t/2),\qquad z(t)=\cos^{2r}((t-\pi/2)/2),\qquad
 \phi(t)=4(t-3\pi/4).
$$
Use $t_0=\pi/2$ and $t_{j+1}=3\pi/4+j\pi/(4n)$, $`0\le j<n`$. All the inequalities in section 1 hold because $x$ decreases on the full interval, $z(t_0)=1$ and thereafter $z$ decreases to at most $e$ by the first binary reading.

Both scalar probabilities are obtained using separate generators with energies $0,\ldots,r$. Start each in the superposition of amplitudes $\sqrt{\binom rl/2^r}$. Project the first onto its initial state, the second onto its freely evolved state at $\pi/2$. The binomial theorem gives the two displayed probabilities. The phase register evolves with energies $4l$ and the prescribed initial phase. The blank has zero energy.

Use a fixed unitary $V$ controlled by the two orthogonal projector decompositions. If the first projects onto its initial state, do nothing. Otherwise use the reset unitary when the second projects onto its selected state and the binary unitary on the complement. These controls leave the two switch subspaces invariant. With $G$ the sum of free generators, take $H=VGV^\dagger$. The inverse fixes every launch vector, so free evolution followed by $V$ gives the full solution. Orthogonal controls disappear on tracing out the environment. This proves (1) throughout the interval. The spectral width is at most $2r+16$.

**Compressing the finite device.** The tensor construction uses $20(r+1)^2$ environment levels. There are only $2r+17$ possible total energies. For each energy projection $P_h$ of $H$ and each of two basis inputs $a$, expand $P_h(|a\rangle\otimes|\mathrm{blank\ launch}\rangle)$ along the two qubit output coordinates. The resulting environment vectors span a space $S$ of dimension at most $4(2r+17)$. It contains the launch environment by summing over energies. The span of the unexpanded projected vectors is a reducing subspace of $H$ inside $\mathbb C^2\otimes S$. Use the old restriction on this span and energy zero on its orthogonal complement within the smaller product. This preserves all launch trajectories, including superpositions and references. Thus dimension and energy width grow at most logarithmically. The [cost bounds](Costs.md) clarify the scope of this scaling.

## 4. Two whole-half-line devices

In each case let $\phi(t)=t$, choose $t_0$ as given below and start the later binary readings at any sufficiently late multiple of $2\pi$. Add $j\pi/n$ for successive directions. The channel is again (1).

**Open realization.** Use two two-level flags initially zero with independent jumps $|1\rangle\langle0|$ at rates one and $\lambda=e/t_0$, respectively. Put $t_0=\log(1/e)$. Thus $x(t)=\exp(-t)$ and $z(t)=\exp(-\lambda t)$. At $t_0$, $1-z(t_0)\le e$ and $x(t_0)=e$. At $t\ge t_0/\lambda$, $z(t)\le e$. Use the controls of section 3 with zero as the selected flag value for each switch. Conjugate the free Hamiltonian and both jump operators by the same $V$ as in [Clock, section 4](Clock.md). The finite environment has dimension $2\cdot2\cdot5\cdot4=80$. The rate ratio depends on $n$ and the Markovian reservoirs remain inputs.

**Closed continuous realization.** Use two copies of the one-sided continuous switch in [Clock, section 3](Clock.md). Write $a(t)$ for its survival probability. Set $x(t)=a(t)$, $z(t)=a(\lambda t)$, $t_0=4/\sqrt e$ and $\lambda=\sqrt e/t_0$. For the first switch $x(t_0)\le e$. For the second, with $X,Y$ independent draws from the one-sided density,
$$
 1-a(v)=\mathbb E[1-\cos(v(X-Y))]\le v^2/2 ,
$$
so $1-z(t_0)\le e/2$. For $t\ge t_0/\lambda$, $z(t)\le e$. Use the selected initial vectors for the controls. The total conjugated Hamiltonian has width at most $4+1+\lambda\le6$. There are infinitely many spectral values, and the slow switch now involves arbitrarily small energy scales as the order increases.

A finite window cannot distinguish the existence of these unobserved reservoirs from all sufficiently good finite approximations simply by assuming they are present. One should state which switch dynamics and time scales are independently justified in a proposed experiment. The [recurrence theorem](Recurrence.md) gives a separate observable limitation.
