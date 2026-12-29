# A bounded spin field with a fast inverse-Laplacian response

**Daniel John Murray · Bounded Observer · R383 · Mathematical draft for review**

[Calculation](waves.py) · [Output](waves.txt)

A network may have a large static response yet take a time proportional to the wavelength squared to reveal it. Is the faster, wave-like alternative physically possible with bounded local observables and a fixed number of levels per site?

**Yes, in a specific passive quantum model.** At every even side length at least four, a finite antiferromagnet gives nearly the inverse graph Laplacian on the modes below. Its response rises in a time proportional to wavelength for the long modes. A compact source suffices. The proof accounts for the spectral weight seen by the instrument, including excitations outside a putative single wave. It never replaces the spins by harmonic oscillators.

The price includes a prepared ordered state, a staggered field selecting its direction, a particular nonconserved coupling, a supplied cubic geometry and a spatially distributed reading. The construction leaves open why such a mediator would exist, couple to all energy, or define the clocks and rods of our universe. A rise time is not a proof of a causal cone.

## 1. Finite statement

Put a spin of fixed magnitude $S=512$ at each of $N=L^3$ sites of an even periodic cubic graph, $L\ge4$. The large spin is convenient for a conservative proof. No limit in $S$ will be taken. Let $a=S(S+1)$, $\eta_i=(-1)^{i_1+i_2+i_3}$, and write $\mathbf S_i=(X_i,Y_i,Z_i)$ with $[X_i,Y_i]=i Z_i$ and cyclic permutations, in units $\hbar=1$. The two uses of $i$ as site index and imaginary unit will be clear from context. Count each edge once. Define

$$
 H_h=\sum_{\langle i,j\rangle}\mathbf S_i\cdot\mathbf S_j-h\sum_i\eta_i Z_i,\qquad
 h=\frac{2S}{L^{11/2}},\qquad C_i=\eta_i X_i .
$$

The Hilbert space per site has dimension 1,025. Each edge has operator norm at most $a$, by Cauchy-Schwarz applied to the three spin components. Each probe has norm $S$. The total selection term has norm $hNS=2S^2/L^{5/2}$, tending to zero. The initial state is the normalized ground projector of $H_h$. It is passive. Every evolution after turning on a constant drive uses a single time-independent Hamiltonian.

For any real unit eigenvector $f$ of the ordinary positive graph Laplacian $\mathcal L$ with eigenvalue $`0<p<12`$, put

```math
 q=12-p,\quad A=\sum_i f_i C_i,\quad B=\sum_i f_i Y_i,\qquad
 \omega_*=\sqrt{a p q}.
```

Use $H_h-gA$ and read $A$. Let $D_A(t)$ be the derivative at $g=0$, and $\chi_A$ its infinite-time average. All of the following hold in finite volume.

| Quantity | Bound |
|---|---|
| Static response | $0.981 < p\chi_A\le1$ |
| Response at the predicted half period | $`pD_A(\pi/\omega_*)>1.773`$ |
| Response at the predicted return | $`0\le pD_A(2\pi/\omega_*)<0.754`$ |
| First time to half the static response | $`1/\omega_* < t_{1/2}<\pi/\omega_*`$ |

The last row follows below using the sharp time bound of R382. The standing wave with smallest nonzero eigenvalue has $p=4\sin^2(\pi/L)$. For long waves $`\omega_*\sim\sqrt{12a}\sqrt p`$. The inequalities need no claim that $`\omega_*`$ is itself an eigenfrequency or a pole of a limiting measure. In particular the theorem does not prove a zero linewidth.

There is an experimental distinction between driving an entire pattern and introducing a change at one site. Section 5 gives a **one-site drive** at strength $g_L=1/(256L^2)$ for the longest axial mode. Even at that finite setting the unnormalized spatial contrast at the predicted half period is bounded below by $1.76/(1024\pi^2)$ independently of size. Section 6 explains how far one can remove even the small selecting field after preparation.

## 2. A finite equilibrium bound from reflection

We include the argument to fix the factors of two. Write $T_i^b=\eta_i S_i^b$ for a Cartesian component $b$. Work initially at inverse temperature $\beta>0$ and any positive selecting field $r$ along the staggered $Z$ axis. For any Hermitian observable $U$, define the equilibrium susceptibility $\mathcal X(U)$ as the derivative of its Gibbs mean with respect to $s$ for $H_r-sU$ at $s=0$. This differs in general from the time average of a dynamical derivative.

For any real site vector $b_i'$ with zero mean and any one component, we claim

```math
 \mathcal X\left(\sum_i b'_i T_i^b\right)\le (b')^\top\mathcal L^+ b'. \tag{1}
```

Indeed, up to a fixed constant, the exchange Hamiltonian equals $\tfrac12\sum_{\langle i,j\rangle,c}(T_i^c-T_j^c)^2$. Shift just component $b$ by $T_i^b\mapsto T_i^b-z_i I$ inside these squares, leaving the selection term unchanged. Denote the partition function by $Z(z)$. Relative to $H_r$, the change is $`-\sum_i(\mathcal Lz)_i T_i^b+\tfrac12 z^\top\mathcal Lz`$.

Here is why $Z(z)\le Z(0)$. Reflect across two parallel planes bisecting bonds and splitting the even torus into equal halves. This reflection interchanges the two sublattices. Combine reflection with antiunitary spin reversal, mapping every $T_i^c$ to $T_{Ri}^c$. For the left and reflected right shift data $l,r'$ the Hamiltonian has the form

$$
 D(l)\otimes I+I\otimes\overline{D(r')}
 -\sum_\alpha C_\alpha(l)\otimes\overline{C_\alpha(r')}.
$$

Choose corresponding bases by the antiunitary map. Each crossing square splits into two half-squares in the $D$ terms and the negative product of the two shifted components. The indices $\alpha$ specify a crossing edge and a component. The staggered field belongs to the half Hamiltonians.

Expand the Gibbs exponential by ordered insertions of the crossing products between free half evolutions. Each trace is the left trace of a word times the conjugate right trace of the corresponding word, with the same insertion times and indices. All sums and integrals converge absolutely for finite matrices. Cauchy-Schwarz gives $Z(l,r')^2\le Z(l,l)Z(r',r')$. A maximizer modulo constant shifts exists since the quadratic scalar dominates the linear perturbation at large norm on the zero-mean space. Among maximizers minimize the number of edges with unequal shifts. If any edge has unequal shifts, choose the reflecting cut through it. Both reflected copies must also maximize. Their average count of unequal edges is the original count minus all unequal crossing edges, since the new crossing shifts agree. This is impossible by minimality. Thus a constant shift maximizes.

Differentiate the partition function inequality twice at $z=s\mathcal L^+ b'$ to obtain (1). The derivative of the log partition function divided by $\beta$ is the Gibbs mean with the scalar shift included. In particular $\mathcal X(A)\le1/p$. Since $\eta f$ is a unit eigenvector at $q$, we also have $\mathcal X(B)\le1/q$. This simultaneous bound, including the uniform-spin side of the comparison, is crucial.

For reference, write $F_U=\langle[U,[H_r,U]]\rangle$. With eigenstate probabilities $P_j$ and gaps $\Delta=E_k-E_j>0$, the pair contributes $2(P_j-P_k)|U_{kj}|^2/\Delta$ to $\mathcal X(U)$ and $2(P_j-P_k)\Delta|U_{kj}|^2$ to $F_U$. The component within equal energies contributes $\beta$ times its centered variance to $\mathcal X$ and zero to $F_U$. These formulas follow by differentiating the matrix exponential under the trace. For positive gaps use $\coth(\beta\Delta/2)\le 1+2/(\beta\Delta)$ and sum by Cauchy-Schwarz. Thus

$$
 \mathrm{Var}(U)\le\mathcal X(U)/\beta+
 \tfrac12\sqrt{\mathcal X(U) F_U}. \tag{2}
$$

For $U=\sum_i u_i S_i^b$ with $\sum u_i^2=1$ the double commutator on a bond equals minus $(u_i-u_j)^2$ times the dot product of the two spins in the perpendicular components. Its expectation is bounded in magnitude by $a(u_i-u_j)^2$. The selection term contributes at most $rS$. In particular

$$
 F_A\le a q+rS,\qquad F_B\le a p+rS . \tag{3}
$$

## 3. Why the ground state is sufficiently ordered

Let $m_\beta(r)=N^{-1}\langle\sum_i T_i^z\rangle$. It is nonnegative and nondecreasing for $r>0$ by spin reversal and convexity of the log partition function. By rotations about $Z$ and translations combined with a half turn about $Y$ when necessary, each staggered vector has mean $(0,0,m_\beta(r))$. For any real orthonormal eigenbasis of $\mathcal L$, the sum of variances of all its normalized staggered spin modes in all three components, divided by $N$, is exactly $a-m_\beta(r)^2$ by the on-site Casimir identity.

Consider $h/2\le r\le h$ and put $M=12a+hS$. For each nonconstant mode (1)–(3) bound its contribution for each component by $1/(\beta p)+\sqrt{M/p}/2$. For our graph,

$$
 \frac1N\sum_{p>0}\frac1p\le\frac34+\frac{\pi^2}{48L}<1,\qquad
 \frac1N\sum_{p>0}\frac1{\sqrt p}<1.
$$

For the first, use centered Fourier indices with $p\ge16|k|^2/L^2$ and at most $24j^2+2$ indices of maximum absolute component $j$ for $1\le j\le L/2$. The second follows by Cauchy-Schwarz.

For the normalized constant mode of the staggered spins, the transverse susceptibilities are each $m_\beta(r)/r$ by global rotational symmetry of the exchange energy. The longitudinal one is $m_\beta'(r)$. With a uniform average over $[h/2,h]$ all three have mean at most $2S/h$, using $m_\beta\le S$ and monotonicity. Average (2) over that interval and use concavity of the square root. The left side $a-m_\beta(h)^2$ is at most the average of $a-m_\beta(r)^2$. Sending $\beta$ to infinity at fixed $L$ gives the normalized ground projector, with staggered mean $m$, and

$$
 a-m^2\le\frac32\sqrt M\left(1+\frac{\sqrt{2S/h}}{N}\right).
$$

Here $\sqrt{2S/h}/N=L^{-1/4}\le1/\sqrt2$ and $M\le13a$. Consequently

```math
 m^2/a\ge b_*:=1-\tfrac32\sqrt{13/a}\left(1+1/\sqrt2\right)
 >0.98198 . \tag{4}
```

No rotating classical spin or ansatz for its ground state has been used. The proof does require the specific antiferromagnetic exchange and the chosen sequence of fields.

## 4. From order to a timed reading

The ground-state dynamical average $\chi_A$ is bounded by $1/p$ because it keeps the positive-gap terms of $\lim_{\beta\to\infty}\mathcal X(A)$ and drops any equal-energy term. Likewise $\chi_B\le1/q$. Index the following complex vectors by ground states $j$ and excited states $k$. Let $P_j$ be the uniform ground weight, $\omega=E_k-E_j>0$ and $W$ the diagonal matrix of $`w=\omega/\omega_*`$. Set

```math
 x_{kj}=\sqrt{2pP_j/\omega}\,A_{kj},\qquad
 y_{kj}=\sqrt{2qP_j/\omega}\,B_{kj}.
```

Then $`\|x\|^2=p\chi_A\le1`$ and $`\|y\|^2=q\chi_B\le1`$. By (3),

```math
 \|Wx\|^2=\frac{F_A}{a q}\le1+\epsilon,\qquad
 \|Wy\|^2=\frac{F_B}{a p}\le1+\epsilon,\qquad
 \epsilon=\frac1{1024}.
```

Indeed both $p,q$ are at least $16/L^2$, so $hS/(a\min(p,q))\le1/(8 L^{7/2})$. And

$$
 \mathrm{Im}(x^\dagger W y)
 =\frac{\langle[A,B]\rangle}{i\sqrt a}=\frac{m}{\sqrt a}.
$$

The trace of the ground-to-ground commutator vanishes within the normalized ground projector. In the last equality use $[A,B]=i\sum f_i^2 T_i^z$. Hence $`p\chi_A\ge b_*/(1+\epsilon)>0.981`$ by Cauchy-Schwarz. For the frequency spread write

```math
 \begin{aligned}
 \sum (w-1)^2(|x|^2+|y|^2)
 &\le \|Wx\|^2+\|Wy\|^2+\|x\|^2+\|y\|^2
       -4\,\mathrm{Im}(x^\dagger W y)\\
 &\le E_*:=4(1-\sqrt{b_*})+2\epsilon<0.0382.
 \end{aligned}
```

The first line follows term by term from $2|\bar x y|\le |x|^2+|y|^2$. This controls all excited-state contributions in the stated weights. For $`u=\omega_*t`$,

$$
 p D_A(t)=\sum |x|^2(1-\cos(uw)).
$$

At $u=\pi$, $1-\cos(\pi w)\ge 2-\pi^2(w-1)^2/2$. At $u=2\pi$ the same expression with $2\pi$ instead of $\pi$ is bounded above by $2\pi^2(w-1)^2$. This gives the table, using $`2b_* /(1+\epsilon)-\pi^2 E_*/2`$ and $`2\pi^2 E_*`$. The response is continuous and starts at zero. The R382 inequality $t_{1/2}\ge(\pi/3)\sqrt{\chi_A/F_A}$ yields $`t_{1/2}\omega_*\ge(\pi/3)\sqrt{b_*}/(1+\epsilon)>1`$.

The two transverse patterns play different physical roles. The nearly uniform $Y$ rotation costs little. The nearly staggered $X$ probe couples strongly precisely because its total is not conserved. In fact $`\|Wx\|^2\ge b_*`$ from the same commutator, so $`F_A\ge b_* a q`$. This supplies a large curvature where a mere global clock rescaling has zero. No conclusion is asserted for $p=0$ or $p=12$.

## 5. A compact change and a finite reading

Take $f$ proportional to $c_i=\cos(2\pi i_1/L)$ and $p=4\sin^2(\pi/L)$. Write $A_c=\sum c_i C_i$ without normalizing. Turn on $H_h-gC_0$ at the origin, where $C_0$ is the single site probe, and read $A_c$. The linear derivative of that reading equals $D_A(t)$ exactly. The matrix of derivatives from all $C_j$ to all $C_i$ is translation invariant because a one-site translation combined with a spin half turn about $Y$ preserves $H_h$, the initial state and the definitions of the $C_i$ at translated sites. Inversion also preserves them. Thus the real cosine is an eigenvector on both sides of the response matrix, and $c_0=1$. No spatial subtraction is required of the source. A static source can also be represented by a local two-level degree of freedom with conserved sign, coupled as $-gZ_{\rm source}C_0$ and initialized in its positive state.

A half turn about $Z$ reverses the drive and the reading, so the reading is odd in $g$. Expand the density matrix to second order in the interaction picture, leaving the exact state under the third integral. The trace norm of each commutator costs at most $2S$ and the measurement norm is at most $NS$. Thus for $g\ne0$ and time $t$,

$$
 \left|p\frac{\langle A_c\rangle_g(t)}{g}-pD_A(t)\right|
 \le \frac43 p |g|^2 t^3 N S^4. \tag{5}
$$

With $g=g_L=1/(256 L^2)$ at $`t=\pi/\omega_*`$ the right side is at most $\pi^3 S/(3\cdot6^{3/2}\cdot256^2)<0.0055$ using $p\ge16/L^2$ and $q\ge6$. At twice the time multiply by eight. Therefore

```math
 \frac p{g_L}\langle A_c\rangle_{g_L}(\pi/\omega_*)>1.76,\qquad
 \left|\frac p{g_L}\langle A_c\rangle_{g_L}(2\pi/\omega_*)\right|<0.80.
```

Since $p\le4\pi^2/L^2$, the first **raw mean** exceeds $1.76/(1024\pi^2)$. This is a spatial sum, not an order-one signal at any chosen site. All the local $X_i$ readings commute and can be aggregated. The drive shrinks and the noise can grow. For $n$ independent preparations at a given time, the probability that the sample mean misses its expectation by at least $\delta$ is bounded by $N^2 S^2/(n\delta^2)$ from the range alone. This conservative cost can be enormous. Neither preparation nor the clock and detector are derived here.

## 6. Removing the selecting field after preparation

One may use the same bare exchange Hamiltonian $H_0$ at every size during the observation, initially in the above ground mixture of $H_h$. This **changes** the claim. The preparation now has energy above the ground of $H_0$ at most $2\Delta$, where $`\Delta=\|H_h-H_0\|=2S^2 L^{-5/2}`$. The variational bound follows by testing both energies on the two ground states. We do not require or assert exact passivity after the change.

For the normalized longest cosine $A$ denote the step derivative with the bare dynamics by $D_0(t)$. In its commutator integral use $i\int_0^t\langle[A_0(t),A_0(s)]\rangle ds$ because the initial state may move. Purify the common preparation as $\psi$. Under the pinned dynamics, $`\|A_h(s)\psi\|=\sigma`$ is constant with $\sigma=O(L^{1/2})$, by the ground limit of (2), $\mathcal X(A)\le1/p$ and (3). The mean is zero. Uniformly for $0\le s\le t$,

```math
 \|(A_0(s)-A_h(s))\psi\|\le 2t\Delta\|A\|=:e.
```

This follows by integrating the difference of the two free propagators. Each two-time inner product changes by at most $2\sigma e+e^2$. Hence

```math
 p|D_0(t)-D_A(t)|\le 2pt(2\sigma e+e^2)=O(L^{-1/2})
 \qquad (0\le t\le2\pi/\omega_*).
```

Indeed $`\|A\|\le S\sqrt N`$, $t=O(L)$ and $e=O(1)$. Translation, inversion and oddness remain valid with this initial state under bare exchange. The finite-drive estimate (5) holds with $D_0$ in place of $D_A$. The separated readings therefore survive asymptotically with no selecting term during the run. The conservative constants can be large. This argument supplies neither an infinite-time mean for the derivative of a nonequilibrium preparation nor an interchange of long-time and large-volume limits.

## 7. What has been tested and what is inherited

The underlying physics of antiferromagnetic spin waves and the reflection method have a substantial history. See [Dyson, Lieb and Simon on quantum spin ordering](https://doi.org/10.1007/BF01106729), [Stringari on spin excitation sum rules](https://arxiv.org/abs/cond-mat/9311020) and especially [Koma, Dispersion Relations of Nambu-Goldstone Modes](https://arxiv.org/abs/2105.04970), which proves linear low-momentum dispersion in a symmetry-broken infinite-volume setting using susceptibility bounds. Here the aim is a finite-volume gain and response-time certificate for the particular instrument of R382, with a local finite perturbation and a separate estimate for removal of the pin. No claim to priority is made.

R355 gave a finite star construction and cutoff approximations on fixed pinned graphs. R381 exposed the dependence of static fields on compensation and screening. R382 identified a slow compensated model and a necessary uniform absorption test. This case demonstrates a different source and different physical cost. It uses a specific ordered state of interacting spins on a supplied graph and does not show that a mass or clock reading must have this coupling.

Run **python -B waves.py** with NumPy. The program diagonalizes seven small systems, checking 114 thermal modes, 24 paired transition spectra and 21 time-dependent local responses. The size-two directions have parallel bonds. These are small-spin checks of identities and inequalities only. The large-spin rows evaluate the analytical bounds above. There is no diagonalization of a 1,025-level-per-site cube, Lean verification of the whole proof, outside referee report or empirical trial.
