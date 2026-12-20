# Do the two waves admit a positive quantum evolution?

[Staggered equation](WAVES.md) · [Exact checker](Quanta.py) · [Recorded checks](Quanta.txt)

**Yes, conditionally.** The two radiative components of this particular geometry give oscillators. Their evolution and a specified symplectic flux fix a unique compatible positive complex structure. Canonical quantization then gives a vacuum and positive unitary evolution. A finite version reproduces low-excitation measurements exactly, but its highest states fail even a locality test. There is also a propagation issue before quantization.

## 1. Exactly which variables are oscillators?

Use a periodic spatial box of $V$ cells and the half-step positions of [section 4](WAVES.md). Evaluate Fourier phases at the actual position of each component. Write

$$
\tau=1/2,\qquad p_i=2\sin(k_i/2),\qquad
\ell=\sum_{i=1}^3 p_i^2,\qquad d_i=\mathrm{i}p_i
$$

for spatial directions. The spatial inner product here is the one **already selected** in that model. For $\ell>0$ remove the spatial divergence of $h_{ij}$ using the three spatial gradients. Their change to the divergence is $-(\ell I+pp^{\mathsf T})\xi$, invertible. Then use the remaining time gradient to remove the spatial divergence of $h_{0i}$, with coefficient $-\ell$. Centered time differences map between the required staggered slices.

With $H=\sum_i h_{ii}$ over space, direct substitution now gives

$$
G_{00}=\ell H,\qquad R_{0i}=\ell h_{0i}-\mathrm{i}p_i d_0 H,
\qquad R_{00}=\ell h_{00}-d_0^2 H.
$$

In vacuum both $G$ and Ricci $R$ vanish. Thus $H=h_{0i}=h_{00}=0$. What remains is a symmetric traceless matrix on the two-plane perpendicular to $p$. Its two independent components each obey $(d_0^2+\ell)h=0$. Conversely every such solution gives zero source. Its measurable electric curvature is $E_{ij}=K_{0i,0j}=-d_0^2 h_{ij}=\ell h_{ij}$. No nonzero amplitude in this sector is pure gauge.

Use a real orthonormal basis in the sum over spatial cells and ordered spatial indices. A pair $k,-k$ contributes four real oscillators. At a self-conjugate frequency the components at half offsets may require imaginary Fourier coefficients. In fact the reality operation there is conjugation followed by $A\mapsto L A L$ with $L_{ii}=-1$ on axes at $\pi$ and $+1$ elsewhere. It preserves the transverse plane since $Lp=-p$. It fixes a real two-dimensional space of polarizations, obtained by multiplying its odd real tensors by $\mathrm{i}$. Thus there are $M=2(V-1)$ real oscillators. We exclude the homogeneous sector, whose vacuum loop vanishes. No statement about global zero-mode data follows.

## 2. Flux and the choice of positive frequency

Let $q_n$ denote one such step coordinate, with an optional transverse traceless source $f_n$. Choose a common positive normalization $\mu$. Its action and equation are

$$
S=\mu\sum_n\left[\frac{(q_{n+1}-q_n)^2}{2\tau}
-\frac{\tau\ell}{2}q_n^2+\tau f_n q_n\right],
\qquad
q_{n+1}-2c q_n+q_{n-1}=\tau^2 f_n,\quad c=1-\tau^2\ell/2.
$$

This is the quadratic form of the reduced geometric equation after summation by parts. For solutions $u,v$ with sources $f,g$, subtract their equations after cross multiplication. The exact time flux satisfies

$$
\Omega_{n+1/2}=\frac{\mu}{\tau}(u_n v_{n+1}-u_{n+1}v_n),\qquad
\Omega_{n+1/2}-\Omega_{n-1/2}=\mu\tau(u_n g_n-f_n v_n).
$$

Before the spatial sum the right side also contains $\tau\sum_j(J_j(x)-J_j(x-e_j))$, where $J_j(x)=\mu(u(x)v(x+e_j)-u(x+e_j)v(x))$ at tick $n$. This holds component by component at its own offset. The spatial terms cancel on the torus. In vacuum the resulting symplectic form on two consecutive slices is nondegenerate. The equations alone would also permit different positive weights per mode. A common flux normalization is an input.

Put $\theta=\arccos c$, $s=\sin\theta$, $\nu=\mu s/\tau$. Here $0<\ell\le12$ ensures $0<\theta<\pi$. Define the momentum $b_n=\mu(cq_n-q_{n-1})/\tau$. Then $\Omega=dq\wedge db$ and the vacuum tick is

$$
U=cI-sJ,\qquad J(q,b)=(-b/\nu,\nu q),\qquad
\Omega(x,Jx)=\nu q^2+b^2/\nu.
$$

**[P]** This $J$ is the unique tick-invariant positive compatible complex structure for the chosen flux, even allowing mixing of degenerate polarizations. On the whole space, $(U+U^{-1})/2$ separates the distinct $c$ sectors. On each, $J=(cI-U)/s$. Any competing $J'$ commuting with the tick therefore commutes with $J$. The product $JJ'$ is an involution. Its positive-one eigenspace would have $J'=-J$, contradicting positivity on any nonzero vector there. Hence $JJ'=-I$.

## 3. What quantization adds

Assume a Hilbert space with canonical commutators $[Q,B]=\mathrm{i}\hbar I$ per oscillator and commuting distinct oscillators. The normalized annihilation operator

$$
a=(\sqrt\nu Q+\mathrm{i}B/\sqrt\nu)/\sqrt{2\hbar}
$$

has $[a,a^\dagger]=I$ and evolves by $a\mapsto e^{-\mathrm{i}\theta}a$. In the number representation take the state killed by every $a$ as vacuum and use the positive generator $\sum_r \hbar\theta_r a_r^\dagger a_r/\tau$. Its evolution over a tick implements the exact update. The vacuum variance of the electric amplitude is $\ell^2\hbar/(2\nu)$. The tick fixes the phase modulo $2\pi$, so even positive generators admit other branches. The conserved quadratic $(B^2+\nu^2 Q^2)/(2\mu)$ would advance phase $s$, not $\theta$. Its principal generating scale needs the factor $\theta/s$.

These steps assume the quantum algebra, representation, state rule and $\hbar$. The choice of $J$ does not derive them. Symmetrized free two-point data alone can also be reproduced with classical random initial amplitudes.

**One check involving a source.** Give the state the kick $\exp(\mathrm{i}\mu\tau f_0 Q_0/\hbar)$ before a vacuum tick. For $n\ge1$, differentiating the mean of $Q_n$ with respect to $f_0$ at zero gives

```math
\mu\tau\,\frac{\mathrm{i}}{\hbar}\langle[Q_n,Q_0]\rangle
=\tau^2\frac{\sin(n\theta)}s .
```

This is exactly the response of the original difference equation to a unit impulse. The electric response after the impulse has an additional factor $\ell$. For $k=(\pi,\pi,0)$ the first electric slope is $2$, and the free quadrature returns after four ticks.

## 4. A finite front, outside the fitted cone

The transverse projection of a general spatial tensor uses division by $\ell$. The electric commutator loses that denominator. Write $R_{ij}=\ell\delta_{ij}-p_i p_j$ here for the transverse polynomial, distinct from Ricci above. Projection on symmetric traceless transverse matrices is

$$
\Pi_{ij,ab}=\frac{R_{ia}R_{jb}+R_{ib}R_{ja}-R_{ij}R_{ab}}{2\ell^2}.
$$

Summing the two polarizations, the spatial Fourier symbol of $(\mathrm{i}/\hbar)[E_{ij}(n),E_{ab}(0)]$ is

```math
\frac{\tau}{\mu}\ell^2\Pi_{ij,ab} C_{n-1}(c)\,I,\qquad
C_0=1,\quad C_1=2c,\quad C_{j+1}=2cC_j-C_{j-1}.
```

Indeed $C_{n-1}=\sin(n\theta)/s$. The product extends by zero at $k=0$. It is a polynomial in the half shifts, supported within $n+1$ spatial steps in the sum of absolute displacements, with the actual offsets understood. For $ij=ab=22$, $\ell^2\Pi_{22,22}=(p_1^2+p_3^2)^2/2$. Before any torus wrap, at displacement $(n+1,0,0)$ the commutator coefficient is exactly $4^{-n}/\mu$. The outer term of $2c$ contributes $1/4$ per step.

**[F] Exact propagation inside the speed-one cone.** There is also a direct classical signal. At tick zero apply the spatial source with symbol $F_{ij}=2R_{i2}R_{j2}-R_{ij}R_{22}$ to a point pulse. Set all time entries to zero. It is symmetric, transverse and traceless since $R^2=\ell R$ and $\mathrm{tr}R=2\ell$. It is supported within two spatial steps. With zero past the solution is $h_{ij}(n)=\tau^2 C_{n-1}F_{ij}$. The outer coefficient of $F_{22}$ along axis one is one. Multiplication by $\ell$ adds an outer coefficient of minus one. Hence

$$
K_{02,02}\big(n,(n+2,0,0)\big)=-4^{-n},\qquad n\ge1 .
$$

That site is at least $n$ units beyond the source in elapsed time $n/2$. This concerns the exact proposed grid rule with an allowed signed source. The front decays rapidly and the long-wave cone is unchanged. There is no demonstration that such a source or grid exists in nature.

## 5. A controlled finite candidate and its failure at capacity

Keep total occupation at most $L$, giving $\binom{M+L}{L}$ states. Compress the ladder operators and keep the same diagonal number evolution. The exact free recurrence survives. For states initially supported at occupation at most $b$, every product of at most $m$ free linear readings has the original expectation if $b+m\le L$. No intermediate state can touch an excluded level. This guarantee does not extend to arbitrary finite kicks.

**[F] Canonical response at every occupation.** A matrix commutator has trace zero. Direct multiplication with the top-shell projector $P_L$ gives

$$
[a_i,a_j^\dagger]=\delta_{ij} I-P_L(\delta_{ij}I+a_j^\dagger a_i)P_L .
$$

For just the two oscillators at $(\pi,\pi,0)$ and $L=2$ the six states $00,10,01,20,11,02$ give first electric slopes for the first mode of $2,2,2,-4,-2,0$ respectively. Populating only the other polarization can eliminate the response.

Even the finite spatial support can fail at capacity. On an $8\times2\times2$ torus with $\mu=1,L=2$ there are 62 oscillators and 2,016 retained states. Compare $E_{22}$ at the origin and at $(3,0,0)$ one tick later. The uncut commutator coefficient vanishes by section 4. Put both excitations in the plus mode at $(\pi,\pi,0)$ with Fourier tensor proportional to $u u^{\mathsf T}-2 e_3e_3^{\mathsf T}$, $u=(1,-1,0)$. Its normalized 22 profile is $(-1)^{x_1+x_2}/\sqrt{6V}$. On this number state the mean ladder commutator vanishes for every empty mode and equals $-2$ for the occupied one. Thus the expectation of $(\mathrm{i}/\hbar)[E_{22}(1,3e_1),E_{22}(0,0)]$ is $`(-2)\tau\,8^2(-1)/(6V)=1/3`$.

The finite global cutoff is a model of limited storage. Its upper shell cannot represent a universally local field law. The [checker](Quanta.py) tests the two polarization patterns and compact source with the original staggered impulse routine, checks flux identities and evaluates the finite ladder example exactly. The general projection and uniqueness arguments are on paper. None of these calculations selects a coupling to matter or proves that spacetime is quantized.

**A test with the drive switched off.** [Quiet detectors](Quiet.md) compares this calibrated response with the response of a finite quantum walk. Two different initial states agree on the specified impulse derivatives and disagree on the fluctuations before the first impulse.
