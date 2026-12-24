[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Reader/Device.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A finite reader that writes the answer in one pass

[R107](../README.md) · [Question and decision rule](README.md) · [Energy and expansion](Gravity.md) · [Arithmetic](../../../../papers/observation-2026-12-24/Inside-R107/Reader/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R107/Reader/results.txt)

**Claim.** The apparatus below stores the correct family label in one bit with probability above 0.999 on each of the two specified bands of histories, uniformly in the allowed epoch, field amplitude and observation time in the final interval. It uses the same Hamiltonian and initial internal state in both families. The geometry includes the expectation of the apparatus energy in a homogeneous reduction. The clock, switch, probe and memory have finite Hilbert spaces. All included transverse field modes evolve. There is no limit of infinitely many independent copies in this comparison.

The example is deliberately large. It assumes extremely slow expansion relative to the fundamental units, a prepared electric flux, calibrated material interactions and a spatially smeared device. The extended interaction is an effective model, with no microscopic dynamics for propagating controls within its support. The spatial gravitational constraints and quantum fluctuations of the metric are not solved. The volume law and the units are specified in [the inverse problem](README.md).

## 1. Sizes and registers

Use proper time divided by $A=10^{60}$, written $t$. Our horizon of calculation is $t_i=-1/16$ through $3$. The clock runs continuously throughout, including a quiet interval after its write operation. The clock's own time coordinate $c$ has period 4. A specified constant angular velocity is physical input. Set
$$
\kappa=10^{-5},\quad d=b\kappa/A,\quad 1\le b\le2,\quad
N=2^{24},\quad K=10^{28},\quad r=10^{43}.
$$
The comoving torus has period $32A$ on all three axes. The scale $R$ is dimensionless. The apparatus occupies a cube of half-width $r$ in these coordinates. Its physical size is tiny compared with a pulse duration but huge in fundamental units. The period and initial spatial chart fix no measured variable in the decision rule. A fixed homogeneous positive displacement $d$ is present in each of three independent orthogonal Maxwell fields. This is supplied as a flux sector or prescribed classical harmonic data. The proof works for any allowed sector in the band. It does not assume that the observer can prepare or access the flux by a global operation.

Use three $N$-level pointer registers with number operators $J_i$ labelled $0,\ldots,N-1$, $i=0,1,2$. Their initial states are identical,

```math
v_j=\sqrt{2/(N+1)}\sin(\pi(j+1)/(N+1)),\qquad 0\le j<N .
```

A fourth register is a degenerate memory qubit initially zero. The other quantum degrees of freedom start in the clock packet given below and the free electromagnetic vacuum above the flux, independently.

Use the periodic nonnegative pulse

```math
f(x)=\frac4{3w}\cos^4\!\left(\frac{\pi x}{2w}\right),\quad |x|\le w=10^{-4}
```

in each period and zero elsewhere. Its integral in one period is one. Define

```math
\Gamma(c)=\frac{\pi}{8\kappa}\sum_{i=0}^2 J_i f(c-i),\qquad
G(c)=\pi f(c-c_*)\,\Pi_B\otimes(I-X)/2,\qquad c_*=2+1/32 .
```

Here $X$ flips the memory, and $\Pi_B$ is the pointer projector onto Fourier-bin triples assigned B by [the decision rule](README.md). The basis vector for bin $l$ is $N^{-1/2}\sum_j e^{-2\pi i jl/N}|j\rangle$. Interpret it as reading $16l/N$. The projector exists in finite dimensions and uses rational bin comparisons. Its implementation as one interaction is assumed. The gate swaps zero and one precisely on the selected subspace after an integrated angle $\pi$. No irreversible reset is built in.

## 2. Full model in the chosen reduction

Set $\rho(\mathbf x)=r^{-3}\prod_j h(x_j/r)$ for $h(y)=15(1-y^2)^2/16$ on $[-1,1]$ and zero outside. Then $\int\rho=1$. Let $E_\rho$ be the free comoving electric momentum of the first field, in the first direction, smeared by $\rho$ and excluding the uniform mode. Normalize each transverse oscillator of wave number $k$ so its vacuum momentum variance is $k/2$. Write $H_\gamma=\sum k a^\dagger a$ for the comoving free excitation energy of all three fields. The vacuum constant is subtracted as a choice of model. Use any finite momentum and excitation cutoffs containing the vacuum, for example all integer wave vectors with $`0<\|\mathbf n\|_\infty\le 10^{20}`$, both polarizations, and total photon number through $10^6$. All estimates below are independent of these cutoffs. This is a bound on a family of finite models. It does not establish existence of the full gravitational quantum field limit.

Take a clock translation generator $P=-i\partial_c$ on the circle. Keep the modes $-K\le n\le K$, with frequencies $\pi n/2$. With $S=10^{13}$ the dimensionless generator in $t$ is the joint compression of

```math
\mathcal H(R)=P+\pi K/2+S+G(c)+\frac A R H_\gamma
 +\frac{A\Gamma(c)}{R^2}(d+E_\rho)
 +\frac{A\Gamma(c)^2}{2R^3}\|\rho\|_2^2.
```

Products such as $\Gamma^2$ are formed before compression. Proper apparatus energy is $\langle\mathcal H\rangle/A$. The uniform flux energy of all three background fields is accounted for separately in [Gravity](Gravity.md). The inverse powers of $R$ follow from shifting one conformal electric momentum by $+\Gamma\rho/R$ before squaring and dividing by $R$. The whole polarization square is retained, including its longitudinal part. Equivalently a prescribed polarization couples to the proper electric component averaged with the comoving profile, with sign chosen for a positive energy cross term. This is the constitutive law being tested. The clock carries positive stored energy and interacts through its position. The generator contains no schedule controlled by an external experimenter. Scale evolution changes the energy through metric work.

For any $1/2\le R\le3$ the vacuum estimates are

```math
\|\rho\|_2^2\le r^{-3},\quad \|\nabla\rho\|_2^2\le 9r^{-5},\qquad
\|E_\rho|0\rangle\|^2\le\tfrac12\langle\rho,\sqrt{-\Delta}\rho\rangle\le 2r^{-4}.
```

These follow from the polarization projection, Parseval and Cauchy–Schwarz. The two one-dimensional squared norms of $h,h'$ are $5/7,15/7$. Compression can only lower the vacuum estimate. All coefficients are smeared within the cube, whose diameter in proper units is below $11r$, compared with the pulse half-width $10^{56}$. A signal can traverse the device during the window. That necessary condition does not construct a causal internal relay.

## 3. Follow the clock before truncation

Use the actual $R(t)$ from [Gravity](Gravity.md) as a fixed curve in the following comparison. On the untruncated circle drop only the coupling to electric fluctuations and the polarization square. The field stays in vacuum. Up to constants the generator is
$$
P+U(t,c),\qquad U=G(c)+\frac{\pi b}{8R(t)^2}\sum_i J_i f(c-i).
$$
On the characteristic $c=t+y$, the register generator is $U(t,t+y)$. Start with a normalized envelope proportional to $\cos^4(\pi y/(2\delta))$ on $|y|\le\delta=1/20000$, zero elsewhere. Use its normalized band projection for the actual finite device.

On every reference characteristic the three exposures and gate finish before $t=2+1/16$. No further gates occur through $t=3$. Each pointer acquires phases $e^{-2\pi i j\bar m_i/16}$ with

```math
\bar m_i=\int bR(t)^{-2} f(t+y-i)\,dt .
```

The absolute log slope of the template field is at most 4. The log scale error from [Gravity](Gravity.md) is below $10^{-5}$. By positivity and normalization $|\log(\bar m_i/m_i)|\le4(w+\delta)+2\cdot10^{-5}=0.00062$ relative to the template at the nominal mark, hence relative error below 0.0007. Template readings are between $1/9$ and 8.

## 4. Bound the probability of a wrong bit

For phase fraction $x=\bar m_i/16$ and bin $l$,

```math
\mathbb E\,4\sin^2(\pi(l/N-x))\le
2(1-\cos(\pi/(N+1)))+2v_0v_{N-1}<12/N^2 .
```

The first Fourier moment of bin probabilities sums adjacent coefficient products with a wrap pair. The sine vector is a normalized eigenvector of the open chain with adjacent entries $1/2$, so the open sum is $\cos(\pi/(N+1))$. The wrap term costs at most the product of endpoint amplitudes. Since $|\sin(\pi y)|\ge2\mathrm{dist}(y,\mathbb Z)$, the chance of error at least $10^{-4}$ in field units is at most
$$
\frac{12}{16 N^2(10^{-4}/16)^2}.
$$
The input is well inside a period, so circular closeness implies ordinary closeness at this tolerance. The union bound is below 0.00021. Otherwise each relative error is below $0.0007+9\cdot10^{-4}<0.003$, so the gate records the correct answer. Its projector acts coherently, without an intermediate measurement. The uniform bound survives integration over the clock envelope.

## 5. Return to finite positive energy

On the full interval use

```math
\|U\|\le10^{12},\qquad\|U_c\|\le10^{17},\qquad \|U_{cc}\|\le10^{22}.
```

The supports are disjoint and supremum bounds for pulse derivatives follow by multiplying the peak by $(2\pi/w)^j$ for order $j=1,2$ in the cosine expansion. The initial envelope has first and second derivative norms bounded by $2\cdot10^5$ and its square, by the same Fourier expansion on its support with vanishing edge derivatives. Differentiate the equation in $y$ and use unitarity. The derivative norms for duration below 4 are at most
$$
D_1=2\cdot10^5+4\cdot10^{17},\qquad
D_2=(2\cdot10^5)^2+4(2\cdot10^{17}D_1+10^{22}).
$$
By Parseval the norm outside the clock band is at most $\xi=D_2/K^2$. Projecting the transport equation, only $U$ couples to the discarded sector. The vector error is at most $(2+4\cdot10^{12})\xi$ by integrated source norm, including one initial normalization and one final tail.

Now compare the band-limited vacuum reference with the full compressed generator. Its two additional terms acting on the reference have integrated norm bounded by
$$
4\left[4 A\Gamma_{\max}\frac{2}{r^2}+4 A\Gamma_{\max}^2 r^{-3}\right],\qquad \Gamma_{\max}=10^{16}.
$$
The field factors from the entangled registers in the comparison state only. Variation of constants uses the exact unitary for subsequent propagation. Both vector errors together are below $10^{-6}$. Pure-state trace distance bounds any event probability change by this norm. Section 4 gives the claim for the memory qubit at any time $2+1/16\le t\le3$ in one pass. This is finite retention. Keeping the bit forever or resetting it would require another mechanism.

## 6. What paid for the improvement?

The field amplitude is of order $1/A$. Its phase integrated for a time of order $A$ can stay fixed. Vacuum fluctuations of the spatial average have norm of order $1/r^2$. With $r=A^\alpha$, $2/3<\alpha<1$, the disturbance bound falls as $A^{1-2\alpha}$ and the polarization square as $A^{1-3\alpha}$ at fixed pointer and clock tolerances. The apparatus energy bound scales as $1/A$ while the reference matter energy in the support scales as $r^3/A^2$. This is a physical change of scale in fixed gravitational and quantum units. It makes no prediction that nature realizes a low-density turn or that the stipulated couplings are available. The success rate does not transfer to a fixed microscopic turn.
