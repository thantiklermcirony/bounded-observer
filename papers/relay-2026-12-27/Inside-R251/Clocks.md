# Identical ground states, different clocks

**R251 · An obstruction to deriving dynamics from equilibrium charge tests**

[Guide](README.md) · [Spectral bound](Balance.md) · [Current](Matter.md) · [Free calculation](twins.py) · [Occupation basis](dressed.py)

Two laboratories agree on every observation of their ground states. They can choose an arbitrary phase independently at every site and agree on the mean energy cost of every such kick. The laboratories can still disagree on how quickly a disturbance moves in either direction.

## 1 · The smallest example

Use even $L\ge6$, antiperiodic fermions, and momenta $p=2\pi(j+1/2)/L$ in $(-\pi,\pi)$. Take the number-conserving quadratic Hamiltonian with dispersion

```math
 E_\lambda(p)=\sin p\,(1+\lambda\cos p)
              =\sin p+\tfrac{\lambda}{2}\sin(2p),\qquad 0\le\lambda\le1.
```

The model has first- and second-neighbour hops. The half-step shift avoids both zeros of $\sin p$ at every finite size. All negative modes and only those with $p<0$ are filled in the unique ground state for every $\lambda$. Thus the entire ground-state density matrix is independent of $\lambda$.

The ground expectation of a hop over any even distance $d$ with $`0<d<L`$ vanishes. The one-body density matrix entry is, up to a seam sign, the sum of $L/2$ consecutive powers of $e^{2\pi i d/L}$ divided by $L$, with a common phase. The ratio is nontrivial and its $L/2$ power is one. The sum vanishes.

Apply an arbitrary charge twist $U_\phi=\exp(i\sum_x\phi_x n_x)$. Every hop acquires a phase. Zero even-hop expectations stay zero. Thus **the full function of mean kick energy over all site phases is identical** across the family, as is the initial ground energy. This statement leaves the distribution of measured energy and time-dependent responses free to differ.

## 2 · What the very first wave measures

Take $A=\sum_x e^{2\pi ix/L} n_x$ and write $x_0=\pi/L$. Acting on the filled sea, $A$ can move just one particle across zero and $A^\dagger$ just one across the seam at $\pi$. All other moves are blocked. Each allowed transition has unit weight. Their excitation energies are

$$
 \omega_\pm=2\sin x_0(1\pm\lambda\cos x_0).
$$

The net imbalance is zero. The sum of the gaps, also the first moment, is always $4\sin x_0$. Yet the scaled frequencies $v_\pm=\omega_\pm/(2x_0)$ converge to $1\pm\lambda$. At $\lambda=1$ the slower gap is of order $L^{-3}$ even though there is no ground-state degeneracy.

| $L=64$ | $v_+$ | $v_-$ | Inverse moment $X$ |
|---|---:|---:|---:|
| $\lambda=0$ | 0.999598 | 0.999598 | 2.001 |
| $\lambda=1/2$ | 1.498796 | 0.500401 | 2.666 |
| $\lambda=1$ | 1.997993 | 0.001204 | 831.024 |

A measurement that searches only a fixed interval of strictly positive scaled frequencies can see a single travelling lane in the limit. The missing unit of response is still present below that interval. Either the two individual line positions or the inverse moment exposes it. In this family

$$
 1-S^2/(MX)=\lambda^2\cos^2 x_0,\qquad
 \frac{\omega_+^2-\omega_-^2}{(\omega_++\omega_-)^2}=\lambda\cos x_0 .
$$

These recover the splitting even when the total weight and first moment agree. A measurement that resolves the smaller gap may itself need a long observation time.

## 3 · The effect survives arbitrary fixed odd orders

For any fixed positive integer $h$ set

```math
 g_h(t)=\frac{\int_0^t(1-u^2)^{h-1}\,du}{\int_0^1(1-u^2)^{h-1}\,du},
 \qquad E_{\lambda,h}(p)=\sin p\,[1+\lambda g_h(\cos p)].
```

The odd polynomial has degree $2h-1$, rises strictly on the open interval and equals one at one. The correction is invariant under $p\mapsto p+\pi$, so it contains only even harmonics up to $2h$. Take $L>4h$ to avoid aliasing. The same ground and arbitrary-twist proofs apply. In the line formulas replace $\lambda\cos x_0$ by $\lambda g_h(\cos x_0)$.

At $\lambda=1$, $1-g_h(\cos x_0)$ is the integral of $(1-u^2)^{h-1}$ from $\cos x_0$ to one divided by a fixed positive normalisation. It scales as $x_0^{2h}$. The smaller gap scales as $L^{-(2h+1)}$ and $X$ grows as $L^{2h}$. The order can be chosen as high as desired by choosing the range before taking the large-ring limit. We have not obtained arbitrary order at a single fixed hopping range. [Numerical check](twins.txt).

## 4 · Interactions and the choice of frame

Conjugate the entire family by the same finite-depth local phase $D=\exp(i\gamma\sum_x n_x n_{x+1})$. This turns hopping into occupation-dependent hopping. It leaves every density and site twist unchanged under conjugation. The new common ground state is the dressed sea and all the charge responses above remain identical to their undressed values. [Direct diagonalisation](dressed.txt) in three fixed-particle sectors verifies the construction. These interacting Hamiltonians are unitarily equivalent to free ones. The example does not establish typical behaviour under generic scattering.

A single pair of unequal directional speeds could reflect a choice of moving coordinates. Put two species with different values of $\lambda$ on the **same** ring and use the same clock. Their signed long-wave slopes are $\lambda_i+1$ and $\lambda_i-1$. A common change of frame cannot make two distinct sets of rays identical because it is invertible on rays. Taking mirror copies with opposite drift also permits a symmetry exchanging species under reflection. A common density-dependent dressing can couple the descriptions while preserving this spectrum. Integrability remains.

These examples separate a common ground, equilibrium charge balance and a common dispersion. They say nothing by themselves about the fastest causal front of an interacting relativistic theory. They rule out a specific inference from the listed static data alone.

## 5 · A separate failure at exactly zero energy

Take a single particle on a ring with $E_j=-2\cos(2\pi(j-1/2)/L)$ and local occupation counts. The pure momentum-zero state is a passive ground state, degenerate with state one. The positive Fourier step reaches state one at zero energy. Its reverse reaches state minus one at a positive gap. Counting only strictly positive energies gives imbalance minus one. The zero-energy term contributes plus one. Any proposed proof dropping the elastic term for every passive state fails already here.
