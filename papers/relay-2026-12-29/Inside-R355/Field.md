# Can a finite field respond to the energy on its own?

**R355 · A passive response, an exact wave on a star and a controlled approximation on any pinned graph**

[What a count misses](Local.md) · [Finite tests](field.py) · [Output](field.txt)

A moving count can miss the energy carried by a wave. Suppose instead that a second physical system couples to the local energy, including the part carried by hopping. Let it evolve without choosing any observation outcome. Can its readings give an inverse Laplacian, and can the disturbances also travel as waves?

* One spin per vertex suffices for the static law in linear response. Its frequencies scale as the graph eigenvalues $\lambda$.
* Two spins per vertex on a star suffice for both frequencies $\sqrt\lambda$ and static gain $1/\lambda$ on every nonconstant mode. The ground state and the coupling weights matter.
* On any fixed pinned graph a finite number of levels per vertex can approximate both laws to arbitrary accuracy on bounded time intervals and in static susceptibility. We give explicit error tests.

All three constructions **supply** the energy coupling. The calculations distinguish different dynamical consequences of that premise. They do not derive its universality, its physical strength or a spacetime metric.

## 1. Count every outcome

Let a finite material system have Hermitian regional contributions $E_i$ with $\sum_i E_i=H_M$. They need not commute. For example a hopping term may be shared between its endpoints. Locality of the full construction requires these terms themselves to have local support. A field has Hamiltonian $F$, a chosen ground vector $\Omega$ of energy zero and centered local readings $X_i$. Use a real field basis in which these data are real. Material operators may be complex. Take $\hbar=1$ and

$$
H_0=F\otimes I+I\otimes H_M,\qquad
V=\sum_i X_i\otimes E_i,\qquad H_g=H_0+gV .
$$

Prepare $\Omega$ and an independent material state $\rho$. Then use this **one time-independent Hamiltonian**. No signal is selected or discarded. The initial product state is a preparation assumption and need not be a ground state after coupling. Passive here means the field starts in a ground state of its own and no further control is applied. It makes no assertion that the combined initial state minimizes $H_g$.

For $g\ne0$ define $r_i(t)=-\langle X_i(t)\rangle_g/g$. The sign corresponds to the plus sign in $H_g$. Put $`e_j(s)=\mathrm{tr}\,\rho\,e^{isH_M}E_j e^{-isH_M}`$, and let $W$ have columns $X_j\Omega$. The uncoupled material evolution is used only in the leading term. Then

```math
r(t)=r^{(1)}(t)+\mathrm{error},\qquad
r^{(1)}(t)=\int_0^t B(t-s)e(s)\,ds,\qquad
B(u)=2W^\mathsf T\sin(Fu)W .
```

Here and below $r^{(1)}$ comes from the first derivative of the **unscaled** signal. For each site and $t\ge0$,

```math
|r_i(t)-r_i^{(1)}(t)|\le 2|g|t^2\|X_i\|\|V\|^2 .
```

**Proof.** Expand the interaction-picture evolution of the density matrix once in the commutator with $gV(s)$. In the ground state the two orders of the field operators have correlations given by $W^\mathsf T e^{\mp iFu} W$. Their difference yields the sine above. The second-order integral has volume $t^2/2$. Each commutator multiplies the trace norm by at most $`2|g|\|V\|`$, and the unexpanded density matrix has trace norm one. If a symmetry fixes the initial field state, preserves $F$ and negates all $X_i$, the signal is odd in $g$. Expanding once further gives the stronger bound $`4g^2t^3\|X_i\|\|V\|^3/3`$.

For constant $e$ the time mean of the leading response tends to $2W^\mathsf T F^+W e$, by integrating each positive frequency separately. The plus inverts the positive spectrum and vanishes on the kernel. This limit concerns the linear coefficient. The finite-time remainder by itself cannot justify sending time to infinity at fixed coupling.

## 2. A single spin per site

Take a finite connected undirected graph with positive bond weights $w_{ij}$, degrees $d_i=\sum_j w_{ij}$ and Laplacian $L$. Write $A=L+\mu I$ for pinning $\mu\ge0$. At each vertex use $b_i=|0\rangle\langle 1|$, $n_i=b_i^\dagger b_i$ and $X_i=b_i+b_i^\dagger$. The field is

$$
F=\sum_{ij\in E}w_{ij}(b_i-b_j)^\dagger(b_i-b_j)+\mu\sum_i n_i .
$$

Each undirected edge occurs once. The empty product state is a ground state. Total excitation number is conserved by $F$ and its parity negates $X_i$. The vectors $X_i\Omega$ are orthonormal one-spin excitations and $F$ restricted to them is exactly $A$. Thus

$$
B(t)=2\sin(At),\qquad
\ddot r^{(1)}+A^2r^{(1)}=2A e(t)
$$

with both initial data zero. The frequency of a mode of $L$ is $\lambda+\mu$. The Laplacian itself generates the one-excitation motion, so the second-order equation contains its square.

If $e(t)=e$ is constant, as for a stationary material state,

```math
r^{(1)}(t)=2A^+(I-\cos(At))e,\qquad
\left\|\overline r^{(1)}_T-2A^+e\right\|_2
\le\frac{2\|e\|_2}{T\gamma^2}.
```

The bar denotes a uniform mean over $[0,T]$ and $\gamma$ is the smallest positive eigenvalue of $A$. This follows from averaging the cosine. Therefore $`A\overline r^{(1)}_\infty=2\Pi e`$, with $\Pi$ the projection onto the positive spectrum. Dividing the readout by two gives unit static gain in this convention. The instantaneous answer oscillates. At $\mu=0$ the uniform component gives zero sine response, and the inverse solves only the centered problem. This degeneracy can spoil long-time weak-coupling control. A pin changes the operator being inverted.

### A finite-coupling check valid at arbitrarily late times

Suppose the initial material state is an energy eigenvector and the joint initial vector is a simple eigenvector of $H_0$ with spectral separation $\Delta>0$. For example take a pinned field and nondegenerate material ground state. Nonresonance is an extra hypothesis. Set

```math
\varepsilon=\min(1,2|g|\|V\|/\Delta).
```

Then for **every** $T>0$,

```math
|(A\overline r_T-2e)_i|
\le\frac{2\varepsilon}{|g|T}
+4(d_i/|g|+\|E_i\|)\varepsilon^2+4\|E_i\|\varepsilon .
```

**Proof.** Write $U_g=e^{-itH_g}$. Since $[H_0,U_g]=-g[V,U_g]$, applying this to the initial eigenvector bounds the norm outside its span by $\varepsilon$ at every time. Hence $\langle n_i\rangle\le\varepsilon^2$ and the change of any material mean is at most $`2\|E_i\|\varepsilon`$ by the pure-state trace distance. Write $\beta_i=\langle b_i\rangle_g$ and $e_i^g=\langle E_i\rangle_g$. The exact lowering equation is

```math
i\dot\beta_i=(A\beta)_i+g e_i^g
-2\sum_{j\ne i}A_{ij}\langle n_i b_j\rangle_g-2g\langle n_i E_i\rangle_g .
```

This uses $[b_i,b_i^\dagger]=1-2n_i$ and $n_i b_i=0$. The first correlation has magnitude at most $\varepsilon^2$ by Cauchy–Schwarz. The second is bounded by $`\varepsilon^2\|E_i\|`$. Integrate, take the real part and use $\beta_i(0)=0$, $|\beta_i(T)|\le\varepsilon$ and $r_i=-2\Re\beta_i/g$. This proves the bound. Mixtures of such eigenstates obey the same estimate with a common lower separation.

For fixed graph and gap this gives an $O(1/T)+O(|g|)$ residual even if the observation time tends to infinity first. An inverse bound for pinned $A$ costs a further factor $1/\mu$ in Euclidean norm. Degeneracies or large graph limits require separate estimates.

## 3. What a wave requires

For the ordinary second-order wave equation $\ddot r+Ar=e$ the desired kernel on each positive mode is

```math
B_\lambda(t)=\sin(\sqrt{\lambda}\,t)/\sqrt{\lambda},
```

where here $\lambda$ denotes an eigenvalue of $A$. The static gain is $1/\lambda$. In a real ground-state field, if $P_\omega$ projects onto a positive field frequency, the weight at that sine frequency is the positive semidefinite matrix $2W^\mathsf T P_\omega W$. Distinct positive sines are linearly independent, for example by the odd derivatives at zero and the Vandermonde determinant. A normalized input mode $v$ with that exact wave response must therefore have

```math
\|P_{\sqrt\lambda}Wv\|^2=1/(2\sqrt\lambda)
```

and zero weight at all other positive frequencies. Its weight at frequency zero is invisible to the sine.

This explains the difficulty with the simple product vacuum. Its single bright transition per mode has constant weight one, even if one changes the hopping dispersion. Choosing $\sqrt\lambda$ in that case gives a static response proportional to $1/\sqrt\lambda$. A common calibration cannot fix two different positive eigenvalues. More generally, for independent centered onsite readings of norm at most $C$ in a product ground state, $`\|Wv\|^2\le C^2`$. Unit-normalized wave response is impossible once $\lambda<1/(4C^4)$. Correlations in the field ground state can change this bound.

## 4. A finite local field that does both exactly in linear response

Use an unweighted star with $n\ge3$ sites, hub $0$ and $m=n-1$ leaves. Its Laplacian $L$ has three orthogonal subspaces. Constant vectors have eigenvalue zero, leaf contrasts with zero hub component and zero sum have eigenvalue one, and the remaining hub-against-leaves vector has eigenvalue $n$. Denote the projections by $P_0,P_1,P_n$.

Place two independent copies of a spin field on this star. In each copy set

```math
p=1/\sqrt n,\qquad q=(1-p)/m,\qquad
\Omega=\sqrt p\,|0_{\rm hub}\rangle+\sqrt q\sum_{\ell=1}^m|\ell\rangle .
```

Here the kets indicate a **single occupied site**, including the ket for occupation at the hub. On each hub-leaf bond add the outer product of

```math
|0,1\rangle-\sqrt{q/p}\,|1,0\rangle
```

with itself, with hub first. This two-site term acts as zero on neither or both sites occupied. Every term is positive and annihilates $\Omega$. Use the sum over both copies as $F$ and the product of the two $\Omega$ states as initial field state. Other number sectors may contain further ground states. The coupling below preserves the one-particle sector of each copy.

Let $D_i^{(s)}$ be occupancy in copy $s$ minus its initial expectation, either $p$ at the hub or $q$ at a leaf. The common symbol $X_i$ now denotes the local reading

```math
X_i=\alpha D_i^{(1)}+\beta c_iD_i^{(2)},\qquad
\alpha^2=\frac{1}{2nq},\quad \beta=\sqrt m\,\alpha,\quad
c_0=-1/m,\quad c_\ell=1.
```

These coefficients and the choice of ground state specify the device. In particular the hub in the second copy has a reversed coupling.

**Claim.** For arbitrary initial material data in Section 1,

```math
B(t)=P_1\sin t+(P_n+P_0)\frac{\sin(\sqrt n\,t)}{\sqrt n}.
```

Thus on discarding the uniform output, the response $y=(I-P_0)r^{(1)}$ satisfies exactly

$$
\ddot y+L y=(I-P_0)e(t),\qquad y(0)=\dot y(0)=0.
$$

For stationary input the time mean tends to $L^+e$. All forcing can be applied locally without knowing the spatial mean. The common mode has been given frequency $\sqrt n$ and can be ignored by taking differences. This is one way of handling the zero mode. It does not realize a freely accelerating uniform coordinate.

**Proof.** In one copy the field Hamiltonian on the occupied sector is the sum of the outer products of $|\ell\rangle-\sqrt{q/p}|0_{\rm hub}\rangle$. Leaf contrasts have frequency one. The other positive eigenvector and its frequency are

```math
\eta=\sqrt{1-p}\,|0_{\rm hub}\rangle
-\sqrt{p/m}\sum_{\ell=1}^m|\ell\rangle,\qquad
1+mq/p=\sqrt n .
```

For a real vector $v$ of inputs let $\overline v_{\rm leaf}$ be the mean over the leaves. The component of $\sum_i v_i X_i$ acting on the ground state with the first copy excited along $\eta$ equals $\alpha\sqrt{p(1-p)}(v_0-\overline v_{\rm leaf})$. With the second copy excited along $\eta$ it equals $\beta\sqrt{p(1-p)}(-v_0/m-\overline v_{\rm leaf})$. The two excited states are orthogonal. The first functional lies along the hub-against-leaves mode and the second along the constant. Each has squared norm $\alpha^2 n p q=1/(2\sqrt n)$. On leaf contrasts the combined squared weight per unit vector is $q(\alpha^2+\beta^2)=1/2$. The readings can excite just one copy at a time in this first-order calculation. Substitution into Section 1 proves the claim.

This example has genuine propagation between nonadjacent leaves, but diameter only two. Even the large stars have just two positive graph eigenvalues. The construction exhibits compatibility. It offers no evidence of a relativistic continuum or a universal coupling independent of size and topology.

## 5. Arbitrary pinned graphs with finite local dimension

Here is a separate approximation for every fixed $A=L+\mu I$ with $\mu>0$. The target is $h^{-1}\sin(ht)$ with $h=\sqrt A$, and static susceptibility $A^{-1}$. Start from the familiar coupled oscillator Hamiltonian on coordinates $x_i$ with momenta $p_i$,

$$
F_\infty=(p^\mathsf T p+x^\mathsf T A x)/2.
$$

For background on general harmonic lattices see [Cramer and Eisert](https://arxiv.org/abs/quant-ph/0509167). Use the oscillators as a reference for constructing a **finite** system. Let $P_d$ keep the lowest $d$ unit-frequency oscillator levels at every site. On that tensor product take the compression $F_d=P_d F_\infty P_d$ and the compressed coordinates as $X_i$. Center the readings at the finite ground state. Every interaction still acts on a site or an edge. For the onsite squares of position and momentum, compression adds $(d/2)|d-1\rangle\langle d-1|$ to the square of the compressed operator, because one path to level $d$ and back would otherwise be lost.

### A check on any proposed finite field

Let $D$ denote its Hamiltonian above the ground energy on the positive subspace, with gap $\delta>0$. Project the columns $X_i\Omega$ there and write the matrix as $W$. For real matrices use operator norms and define

```math
\rho_*=\|2W^\mathsf T W-h^{-1}\|,\qquad
\eta_*=\|DW-Wh\|.
```

Then

```math
\begin{aligned}
\|B(t)-h^{-1}\sin(ht)\|&\le \rho_*+2t\|W\|\eta_*,\\
\|2W^\mathsf T D^{-1}W-A^{-1}\|
&\le\|h^{-1}\|(\rho_*+2\|W\|\eta_*/\delta).
\end{aligned}
```

For the first estimate differentiate $e^{iD(t-s)}We^{ihs}$ and integrate to bound the difference between the two sine evolutions applied through $W$. For the second use $D^{-1}W-Wh^{-1}=-D^{-1}(DW-Wh)h^{-1}$. For bounded forcing the first error can be integrated against $`\|e(s)\|_2`$ in the convolution. Add the separate finite-coupling error of Section 1. These tests measure both spectral weight and dynamics.

### Why increasing the cutoff works

An orthogonal change of variables gives independent oscillators of frequencies equal to the eigenvalues of $h$. Hence the infinite reference has a simple Gaussian ground state $\Omega_\infty$ of energy $E_\infty=\mathrm{tr}(h)/2$, gap $\sqrt\mu$ and centered coordinate columns $`W_\infty=(x_i\Omega_\infty)_i`$. The one-quantum transitions give

$$
2W_\infty^\mathsf T W_\infty=h^{-1},\qquad
(F_\infty-E_\infty)W_\infty=W_\infty h .
$$

For completeness let $N$ be the sum of unit-frequency level numbers. The Gaussian and each of the columns above are polynomials times a decaying Gaussian after any finite number of applications of $N+1$. Thus their norms after applying $(N+1)^s$ are finite for every integer $s$. On the discarded states $N\ge d$, so their discarded tails, even after any fixed power of $N+1$, decay faster than every inverse power of $d$. The ladder formulas give $`\|F_\infty v\|\le C\|(N+1)v\|`$ for a graph-dependent constant, since each quadratic ladder monomial has this bound.

Use normalized $P_d\Omega_\infty$ as a trial state. The tails imply the finite ground energy $E_d$ differs from $E_\infty$ by less than any inverse power asymptotically. The second finite eigenvalue is at least $E_\infty+\sqrt\mu$ by the variational principle. Thus eventually the finite ground is simple. Choosing its phase, its distance to $\Omega_\infty$ is at most $\sqrt{2(E_d-E_\infty)/\sqrt\mu}$. It has even parity, since the compression preserves parity and the overlap with the even infinite ground is nonzero.

The finite coordinate norms grow at most as $O(\sqrt d)$, and $`\|F_d\|=O(d)`$ for fixed graph. Consequently $W_d-P_dW_\infty$ still decays faster than any inverse power, by the ground-vector estimate and the tails. Applying $F_d-E_d$ preserves that convergence. The extra term from discarding columns before applying $F_\infty$ is bounded by $`\|P_d F_\infty(I-P_d)W_\infty\|`$, which tends to zero by the same tail estimate. It follows that both residuals vanish and the finite gap stays bounded away from zero.

This is convergence of the linear kernels on fixed time windows and of the static susceptibilities. The necessary cutoff and coupling can depend on the graph, pinning, duration and tolerance. This argument gives no exchange of all those limits.

## 6. Response to the actual energy, including feedback

There is another late-time estimate that applies to **all three fields**. It even allows the initial material state to be a superposition. Work in an invariant field sector with a unique ground state and positive gap $\delta$. For the star take one particle per copy. Suppose first that $\delta$ exceeds the spectral width of $H_M$ by $\sigma>0$. Define

```math
P=|\Omega\rangle\langle\Omega|\otimes I,\qquad Q=I-P,\qquad
\varepsilon=\min(1,2|g|\|V\|/\sigma).
```

The field leakage satisfies $`\|QU_g(t)P\|\le\varepsilon`$ for every time. Indeed with $Y=QU_gP$, $D_1=QH_0Q$ and $D_0=PH_0P$ on their respective ranges,

$$
D_1Y-YD_0=-gQ[V,U_g]P .
$$

The minimum eigenvalue of $D_1$ exceeds the maximum of $D_0$ by $\sigma$. Multiply the equation on the left by $e^{-sD_1}$, on the right by $e^{sD_0}$, and integrate from zero to infinity. The left integrates to $Y$ by differentiation. The right has norm bounded by $`2|g|\|V\|/\sigma`$.

Let $S=2W^\mathsf T F^+W$ be the static susceptibility and let $e^g(t)$ be the **actual** material expectations under $H_g$. Set $R_i=|\Omega\rangle\langle X_i\Omega|F^+$, acting on the field. Then

```math
\left|\left(\overline r_T-S\overline e^g_T\right)_i\right|
\le \frac{2\|R_i\|\varepsilon}{|g|T}
+\frac{\|X_i\|\varepsilon^2}{|g|}
+8\|R_i\|\|V\|(\varepsilon+\varepsilon^2).
```

**Proof.** Suppress identity factors. Since $X_i$ is centered, $[R_i,F]=PX_i$ and $X_i=PX_i+X_iP+QX_iQ$. For $C_i=[R_i,V]$ one has $PC_iP=P\sum_j S_{ij}E_j/2$. In a state with probability at most $\varepsilon^2$ in $Q$, the difference between $\langle C_i\rangle$ and $\sum_j S_{ij}e_j^g/2$ is at most $`(2\varepsilon+2\varepsilon^2)\|C_i\|`$. The two cross terms cost at most $`2\varepsilon\|C_i\|`$, and the two remaining excited-sector terms at most $`2\varepsilon^2\|C_i\|`$. Now integrate

```math
i\,\frac{d}{dt}\langle R_i\rangle=\langle PX_i\rangle+g\langle C_i\rangle .
```

The initial expectation is zero, the final one has magnitude at most $`\varepsilon\|R_i\|`$, and $`\|C_i\|\le2\|R_i\|\|V\|`$. Taking real parts gives the estimate, including the separate $QX_iQ$ term.

Only the leakage bound used the bandwidth hypothesis. If the initial material state is supported at a single energy with distance $\sigma>0$ to the spectrum of $D_1$, apply the commutator directly to the initial vector and invert $D_1$ minus that energy. The same estimate holds, even for a degenerate initial material level. In either case the comparison is with the coupled material. It allows significant changes **within** its energy levels.

This gives an $O(1/T)+O(|g|)$ error at fixed scales. For the star, projecting away the common mode therefore compares the actual averaged reading to $L^+\overline e^g_T$ without discarding trajectories. The frequency and gap requirements are physical costs. The bound can lose force if a soft mode approaches a material resonance.

## 7. Reproduction and remaining question

Run `python field.py` with NumPy. The [replay](field.txt) checks the star weights with exact fractions for 19 square sizes. It also computes the propagator from the bond Hamiltonians numerically for every size from three to thirteen. On a pinned path with three sites, a material qubit with noncommuting regional terms tests the full coupled evolution. The mean over 10,000 time units is integrated by the spectral formula. The analytical uniform bound is conservative.

For a four-site star coupled to a material superposition, the field gap in the preserved sector is one and the material width is $0.3$. After 10,000 time units at $g=0.005$, the norm of the difference between the centered mean reading and the inverse Laplacian of the actual mean material energy is about $0.000617$.

On the path with $\mu=1$, increasing the oscillator cutoff from two to eight levels per site reduces the numerical static operator error from about $0.383$ to $0.0000902$. At eight levels the dynamical kernel error at time two is about $0.000871$. These are floating-point demonstrations of the models. The estimates and convergence argument are written proofs.

The open question is what selects the interaction $V$ and the field state. A Laplacian in a static measurement can arise with very different frequencies and different demands on preparation. Measuring the time dependence would distinguish them. Nothing here shows that nature chooses one of these fields or that the reading itself changes a physical distance.
