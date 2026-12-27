[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Inbound.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# Inward at the edge, outward past the reader

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC · [Guide](README.md) · Local research edition

[Calculation](../../../papers/relay-2026-12-28/Inside-R308/inbound.py) · [Results](../../../papers/relay-2026-12-28/Inside-R308/inbound.txt)

The third and fourth rows of §4 of the parallel study *Light that falls back* change two things. The third uses a linear dispersion with a cutoff and keeps both directions. The fourth uses a sine dispersion and retains only outward group velocity. Let us hold the dispersion fixed. **There is a band of waves that can pass a falling reader even though the outward filter rejects them all.** Their entropy depends on their state.

## 1 · Which motion?

Use the same local isotropic ray prescription as the fourth row. Set the grain length and low-frequency propagation speed to one. At radius $r=2M+x$ use inward flow speed $v=\sqrt{2M/r}$. Write $k$ for wave number, $`0<k\le\pi`$, and $\mu$ for the cosine to the outward radial direction. With $\Omega(k)=2\sin(k/2)$, stationary frequency $\omega$, radial group velocity $V$ and local relative velocity $V_{\rm rel}$ are

$$
 \omega=\Omega(k)-v k\mu,\qquad V=\mu\cos(k/2)-v,\qquad V_{\rm rel}=V+v .
$$

The outward test is $V>0$. This requires $\mu>0$ and gives

```math
 \omega>\Omega(k)-k\cos(k/2)=\int_0^k \tfrac{t}{2}\sin(t/2)\,dt
 \ge k^3/(6\pi).
```

Thus at $\omega$ of order $1/M$ the outward wave numbers are $O(M^{-1/3})$ or smaller. This does not bound the relative velocity test.

Select $1/2\le k\le1$ and $0\le x\le0.02M$. Throughout this region,

$$
 v\ge 1/\sqrt{1.01}>0.995,\qquad
 \Omega(k)/k\le4\sin(1/4)<0.990,\qquad
 \cos(k/2)\le\cos(1/4)<0.969 .
$$

For any $0<\omega<\Omega(k)$ set $\mu=(\Omega(k)-\omega)/(vk)$. Then $0<\mu<1$ and $`-v<V<0`$. At $M=10^6,x=1,k=0.75,\omega=1/(8\pi M)$ the wave moves inward at about 0.091 while moving outward relative to the falling frame at about 0.909. By continuity a suitably launched nearby packet can cross a falling trajectory. These are local rays. This construction does not trace one from infinity or prove a finite web supplies these modes.

Ingoing high-wave-number branches supplying outgoing modes have precedents. [Corley and Jacobson](https://arxiv.org/abs/hep-th/9709166) analyze a two-dimensional falling lattice with a different global evolution. Our angular count is conditional on the scout's isotropic ray model.

## 2 · How much does the direction filter remove?

For comparison only, keep the parallel study's Bose weight at positive stationary frequency, $s(y)=y/(e^y-1)-\log(1-e^{-y})$, $T=1/(8\pi M)$. Use two polarizations and the phase-space measure $`2r^2 k^2\,dx\,dk\,d\mu/\pi`$. The entire selected positive-frequency, $\mu>0$ band is absent from the outward count. With $a=1/2,b=1$ it would contribute, in nats,

```math
 S_W=\frac{2T}{\pi}\int_0^W \frac{(2M+x)^2}{v}\,dx
 \int_a^b k\left(\int_0^{\Omega(k)/T}s(y)\,dy\right)dk .
```

This is the angular substitution $`d\mu=-T\,dy/(vk)`$. Integrating both positive series in $s$ gives $`\int_0^\infty s(y)\,dy=2\sum_{j\ge1}1/j^2=\pi^2/3`$. The omitted tail at the upper endpoint is exponentially small uniformly on the band. Consequently

$$
 \lim_{M\to\infty} S_1/M=(b^2-a^2)/6=1/8,
$$
$$
 \lim_{M\to\infty} S_{0.02M}/M^2=
 \frac{2(b^2-a^2)}{21}\left[(1.01)^{7/2}-1\right]\simeq0.0025314064 .
$$

The quadratic term uses a shell that widens in proportion to $M$. It must not be attributed to a fixed-width shell. Restricting $y$ to $[1,2]$ instead of approaching zero preserves both powers with smaller positive coefficients. The numerical replay integrates the frequency and shell factors independently.

## 3 · What this does and does not buy

This is an entropy integral in a specified counting prescription. A locally propagating solution need not carry an independently occupied excitation. The same ray with zero occupation gives zero oscillator entropy. Using a Bose weight at the local frequency $\Omega$ and the same numerical temperature $T$ would instead suppress this band exponentially. These choices exhibit the missing state assumption. Neither is selected by the dispersion alone.

There is a further warning. At $\mu=1$ in this band the formula gives negative stationary frequency. A free bosonic oscillator with Hamiltonian $\omega n$ for such an $\omega$ has no finite positive-temperature partition sum. Selecting only positive frequencies for the integral supplies no proof of a global equilibrium. A sound physical calculation needs a stable mode definition, a preparation or incoming boundary condition, the correlations of the returning branch and a detector response along the falling trajectory. Phase space alone supplies no required flash energy, safe mass or horizon entropy.
