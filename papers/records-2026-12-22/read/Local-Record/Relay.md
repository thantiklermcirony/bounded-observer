[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Relay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A positive receiver that can make a second record

[Guide](README.md) · [Noise and local comparison](Reading.md) · [Reproduction](Checks.md) · [Calculation](../../collection/Local-Record/relay.py) · [Results](../../collection/Local-Record/relay.txt)

The receiver in [chapter 25](../Return-Law/Meter.md) left a displacement. Reading it at late times required a long filter or a subtraction with increasing precision. Here the bit resides in a persistent oscillation. A second interaction takes a copy from the first receiver after the original source has disconnected. Both receiving fields retain a readable bit at **every** later phase. Every stage is local in the reduced spacetime. The settings, propagation of the fields, and equations for gravity come from one action.

The construction demonstrates formation of two physical records in a chosen model. It does not yet supply a self-powered observer that interprets those records and makes decisions. It uses a marked geometry, prepared states, tuned material functions and an expanding solution. Fixed coordinate size or duration costs more in proper units as the room expands.

## 1. Matter and clock

Use the marked interval $0\le x\le\pi$ of [Room](../Area-Detector/Room.md) with homogeneous Neumann ends, transverse area $R$, base metric $\gamma$ of signature $(-,+)$, and positive gravitational coefficient $K$. The action is
$$
 S=\int\sqrt{-\gamma}\left[
 K\left(R\mathcal R_\gamma+\frac{(\nabla R)^2}{2R}\right)
 -\frac12\gamma^{ab}\partial_a\Phi^T M(R)\partial_b\Phi
 \right]d^2x .
$$
There are two identical sets of fields, labelled $+$ and $-$. The bit chooses one. Each set has two independent components, numbered 1 and 2, of three fields $X,Y,Z$ (twelve real scalars in total). $X$ is the input, $Y$ the first memory and $Z$ the copy. $M$ is block diagonal in the two labels and the two components. In each three-field block take the identity except for these two intervals.

| Area interval | Active pair | Local variable $v$ | Strength $\epsilon$ |
|---|---|---|---:|
| $[1,1+\pi]$ | $X,Y$ | $R-1$ | 0.10 |
| $[1+\pi,1+2\pi]$ | $Y,Z$ | $R-1-\pi$ | 0.06 |

On each active pair let $S_{12}$ interchange the two entries. Set $M=\exp(2 f S_{12})$, $f=\epsilon\sin^2v$, on that pair. Thus the sum and difference have weights $e^{2f},e^{-2f}$. The law and first derivative join continuously, with piecewise smooth higher derivatives. The kinetic form is positive and returns to the identity with zero slope after each stage. Reset of the material excludes the steadily advancing area. There is never a direct interaction between $X$ and $Z$.

Base trace vanishes, so $\Box_\gamma R=0$. In the branch with timelike area gradient set $t=R$ and choose the harmonic conjugate $x$ of period $2\pi$ on the cover, $\gamma=e^{2\sigma}(-dt^2+dx^2)$. The equations are
$$
 \partial_t(M\Phi_t)=M\Phi_{xx},\quad
 E=\tfrac12(\Phi_t^T M\Phi_t+\Phi_x^TM\Phi_x),\quad
 J=\Phi_t^TM\Phi_x,\quad
 \sigma_t=E/(2K)-1/(4t),\quad \sigma_x=J/(2K).
$$
In particular $J_t=E_x$. The metric is reconstructed from the total stress. The area itself is harmonic because the base matter is trace free. This restricted form of back reaction is important. The matter changes proper time but cannot detune its own schedule in the chosen area coordinate.

All classical characteristics have the same base null cone. The normalized logarithmic area derivative has operator norm $2t|f'|$, at most $0.2(1+\pi)<1$ in the first interval and $0.12(1+2\pi)<1$ in the second. Thus [the dominant energy test](../Area-Detector/Transfer.md) holds for every gradient in this reduced class. The positive canonical Hamiltonian is $`\int E\,dx`$. Its explicit area dependence exchanges energy with the geometry. For one freely evolving solution

```math
 \partial_t E-\partial_x J=\tfrac12(\Phi_x^TM'\Phi_x-\Phi_t^TM'\Phi_t),
 \qquad \int E(t)\,dx\le e^{0.64}\int E(1)\,dx .
```

The exponent is twice the sum of variations $2\epsilon$ of the two $f$ profiles. These bounds give classical control for all finite times also after spatial differentiation. After the switches the fields are free. The estimate $\sigma_t-|\sigma_x|\ge -1/(4t)$ also gives the future completeness argument in [Lift §5](../Area-Detector/Lift.md).

## 2. An initially local bit

Put $g(x)=1+\cos(2x)$ for $0\le x\le\pi/2$ and zero elsewhere. At $t=1$ in the selected set of fields prescribe
$$
 X_{1,t}=A g,\qquad X_2=A g ,
$$
with all other initial field values and velocities zero. Take $A>0$. Each component has either zero velocity or zero gradient, so the initial $J$ is zero. The initial excess energy is

```math
 \mathcal E_0=\tfrac12 A^2 \int(g^2+(g')^2)\,dx=7\pi A^2/8 .
```

This profile is $C^1$ and in spatial $H^2$. The two choices have identical stress, including during writing, by interchange symmetry. At every point outside the source interval all matter data agree. Neither sign was initially present in the receiving fields. The receiver at $x>\pi/2$ cannot distinguish the choice before $t-1\ge x-\pi/2$. The wave equation gives this statement by finite propagation speed, including reflected paths. The prepared *bit* is localized. The available matter and the area-dependent laws fill the interval. This is a distributed receiver.

For quantization use the independent launch Gaussians of [Records §1](../Area-Detector/Records.md) with $\hbar=1$ and a coherent translation by the displayed data. The signs are classical alternatives. All initially displaced operators belong to the source region. The spectral distributions of all metric readings constructed from the symmetric stress are identical under exchange of the labels. They cannot tell the signs apart. The initial supply of labels and the ability to distinguish the receiving species are assumptions.

## 3. The frequency selected by the clock

For any positive spatial frequency $n$ use ordinary cosine coefficients. In one eigenchannel of the active pair with weight $e^{2F}$, $F=\pm f$, put
$$
 p=e^F\phi_{n,t},\quad q=n e^F \phi_n,\quad
 w=e^{-in(t-1)}(p+i q).
$$
Direct differentiation gives
$$
 p'=-nq-F'p,\qquad q'=np+F'q,\qquad
 w'=-F'e^{-2in(t-1)}\bar w .
$$
In the original active basis the last equation has $S_{12}$ on the conjugate vector and $f'$ in place of $F'$. At either end $w$ agrees with the ordinary free rotating quadrature. A free interval leaves it unchanged.

Each insertion of the generator in the ordered series conjugates the complex amplitude and interchanges the fields. Consequently the exact endpoint map has the form
$$
 (w_1,w_2)\longmapsto
 (a_n w_1+b_n\bar w_2,\ a_n w_2+b_n\bar w_1),\qquad |a_n|^2-|b_n|^2=1 .
$$
The identity follows from conservation of $|w_1|^2-|w_2|^2$. The even and odd ordered integrals are bounded by the corresponding terms of the series with $L=\int |f'|=2\epsilon$. The first odd term is

```math
 -\epsilon\int_0^\pi \sin(2v)e^{-2inv}dv
   =i\pi\epsilon\,{\bf1}_{n=1}/2 .
```

This step uses the selected period. Hence

```math
 |a_n|\le\cosh L,\qquad
 |b_n-i d\,{\bf1}_{n=1}|\le r,\quad
 d=\pi\epsilon/2,\quad r=\sinh(2\epsilon)-2\epsilon .
```

No frequency cutoff is used. There is also no net rotation of a direct leading front. Each eigenchannel transports the front by $e^{-F}$ and returns it to its initial amplitude. The record is made by interaction with the oscillating field over a finite time.

Write $a_{jn},b_{jn}$ for stage $j$. The mean final quadratures at $t\ge1+2\pi$ are
$$
 Y:\quad a_{2n} b_{1n}\overline{w_X},\qquad
 Z:\quad b_{2n}\overline{b_{1n}} w_X .
$$
Removing either coupling makes the second output identically zero in the mean. The first sign survives the second interaction. This process can change energies, and the quantum fields share noise. There is no cloning of arbitrary quantum states. For $n=0$ all canonical momenta are separately conserved on the Neumann interval. The output zero velocities are zero in the mean at the end and free quantum constants thereafter. Any position drift is immaterial to the derivative measurements below.

## 4. A lower bound everywhere at every late time

For $F=Y,Z$ use the two-component current $j_F=F_t+F_x$. Its mean in the active set is a real function of $u=t-1+x$. The other null derivative has the same waveform at $t-1-x$. For a cosine mode the first current is the real part of $w e^{inu}$. At launch the two-component input has $w_X=A c_n(1,in)$, where
$$
 c_1=\frac8{3\pi},\qquad c_2=\frac12,\qquad
 c_n=\frac{8\sin(n\pi/2)}{\pi n(4-n^2)}\quad(n\ne2).
$$
These are $2/\pi$ times the cosine integrals of $g$. In particular
$$
 \sum_{n\ge1}n|c_n|=1+\frac{16}{3\pi}<2.7,\qquad
 \sum_{n\ge1} n^4 c_n^2=8.
$$
For the first sum telescope $1/(n^2-4)$ on odd $n\ge3$. For the second integrate $(g'')^2$.

The $n=1$ mean is a vector of constant length as it rotates, since the two components are a quarter cycle apart. For $Y$ that length in units of $A$ lies in $[m_Y,M_Y]$, for $Z$ in $[m_Z,M_Z]$, with

```math
 \begin{aligned}
 m_Y&=c_1(d_1-r_1),& M_Y&=c_1\cosh L_2(d_1+r_1),\\
 m_Z&=c_1(d_1-r_1)(d_2-r_2),& M_Z&=c_1(d_1+r_1)(d_2+r_2).
 \end{aligned}
```

All higher modes together have vector magnitude at most $A\delta_F$, where

```math
 k_Y=\cosh L_2\,r_1,\qquad k_Z=r_1r_2,\qquad \delta_F=1.86\sqrt2\, k_F .
```

Here $\sum_{n\ge2}n|c_n|<1.86$ after removing the fundamental. The second write multiplies the unwanted amplitudes by another small factor. The triangle inequality gives at **every** $u$
$$
 0.126A<|\langle j_Y\rangle|<0.140A,\qquad
 0.0123A<|\langle j_Z\rangle|<0.014A .
$$
Thus a single event has a classical local energy contrast even at a node of one component. After the reset the energy density of the pair is one quarter the sum of the squared lengths of the two null currents. The sign is the label of the more energetic pair. The unexcited set has vanishing classical fields. Total gravity sees the same stress for either bit. This statement concerns means and classical stress. A quantum field at an unsmeared event is outside the reading claim.

For use with a finite aperture let $B_Y=0.14A$, $B_Z=0.014A$. Each component $\mu$ of a mean current satisfies $\sup|\mu|\le B_F$ and $`\|\mu'\|_{L^2(0,2\pi)}\le2 B_F`$ by Parseval, since $`\sqrt\pi A (M_F+\sqrt8\, k_F)\le2 B_F`$. For the nonnegative profile $\rho(z)=1-\cos(2\pi z)$ on $0\le z\le1$, zero elsewhere, $\int\rho=1$. Averaging the fundamental keeps at least $\cos(1/2)$ of its vector length by projection onto the central direction. Averaging the remainder cannot increase its bound. The resulting lower limits are $0.110A$ and $0.0108A$ respectively. These constants apply to a unit spatial interval at one time or a unit interval in area time at a fixed point. [Reading](Reading.md) treats both measurements and their quantum fluctuations.
