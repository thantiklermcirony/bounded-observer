# How to use one more particle without a permanent tag

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md) · [Packet estimates and hypotheses](Reference.md) · [Reconstruction](Reconstruction.md)

We need an internal direction for the measurement of a two-body partial wave. A third particle can supply it, provided its own interactions do not change the result in the limit. Here we derive the required **matrix-element** limit by locality. The incoming and outgoing active clusters may have different particle counts. The proof works at the level of the wave operators, without an assumption about smooth connected scattering kernels.

## 1 · Statement

Use [the local scalar theory and conventions](Reference.md). Temporarily distinguish the last momentum $k$ as a coordinate. The first $n\ge2$ identical particles are called the cluster, with total $Q$, mass $w=\sqrt{Q^2}$, and total including the last particle $P=Q+k$, $W=\sqrt{P^2}$. Define on a cluster packet times one additional particle

```math
 I_{n,T}f=\sqrt{n+1}\,\mathrm{Sym}_{n+1}\big(e^{iTw} f\big),
 \qquad f\in\mathcal H_n\otimes\mathcal H_1.
```

Here the free spaces $\mathcal H_j$ are symmetric. The symmetrization is a projection, so the map has norm at most $\sqrt{n+1}$. Its output has **no** permanently marked particle. The rapid phase is scalar. Both symmetrization and modulation intertwine the common Poincaré action.

Fix central masses $w_0>\max(n,b)m$, $W_0>w_0+m$ and work in a sufficiently small open window of $w,W$ about them and of the total velocity about rest. The size may depend on the central point. For $f,g$ square-integrable, supported in this window on the incoming $n$ and outgoing $b$ sides respectively, $n,b\ge2$, we claim

$$
 \lim_{T\to\infty}
 \langle I_{b,T} g,\ S_{b+1,n+1}I_{n,T} f\rangle
 =\langle g,(S_{bn}\otimes 1) f\rangle .
$$

Also $`\|I_{n,T} f\|\to\|f\|`$. A small support of total velocity is just a choice of normalizable center-of-mass envelope. It singles out no direction in the internal problem. A common boost moves the window. No infinite-volume rest eigenvector is used.

## 2 · Geometry of the separating shells

At the central point and in the total rest frame, $Q=(E,\mathbf q)$ and $k=(e,-\mathbf q)$, where $q=|\mathbf q|>0$, $E=\sqrt{w_0^2+q^2}$, $e=\sqrt{m^2+q^2}$. Write $\gamma=E/w_0$, $V=\mathbf Q/Q^0$ and $v_s=\mathbf k/k^0$. Below, $Q$ and $k$ in packet formulas vary. Differentiating the scalar $w$ in cluster momenta gives the spatial centers from [Reference §2](Reference.md),

```math
 X_i=\mathbf Q\,T/w+v_i(t-T Q^0/w),\qquad X_s=v_s t .
```

At $t=\gamma T$ and at the central momenta, the cluster lies on radius $qT/w_0$. The spectator radius is $\gamma q T/e$. There is a strict radial margin

$$
 d=\frac{q}{w_0}\left(\frac E e-1\right)>0.
$$

This holds across different orientations, including different bra and ket directions. Choose $\epsilon>0$ with $\epsilon<\min(\gamma/4,d/16)$ and compare the incoming packet at $t_-=(\gamma-\epsilon)T$ and the outgoing one at $t_+=(\gamma+\epsilon)T$. On either time slice each radius changes by at most $\epsilon T$ at central kinematics. By continuity, choose the window so that both changes stay below $2\epsilon T$ for every allowed direction and $|Q^0/w-\gamma|<\epsilon/2$. The velocity bound one suffices for every cluster particle. The radial gap now exceeds the time separation $2\epsilon T$ by a fixed positive multiple of $T$, including between slices. Small additional neighborhoods of these shells retain this property. Thus a spectator creator or its adjoint is spacelike separated from all cluster creators and adjoints on the two slices, up to rapidly decreasing tails.

## 3 · Why these finite slices approximate the true in and out states

First work with smooth compact joint envelopes and the special creators of [Reference §2](Reference.md). Remove small neighborhoods of coincident velocities within the cluster and of configurations where $v_s-v_i$ and $v_s-V$ are parallel for some $i$. These exceptional sets have measure zero. For fixed cluster momenta with $v_i\ne V$, the excluded spectator velocities are confined to a line. The equality $v_i=V$ is itself null, for instance by varying one other cluster momentum. Only at the end do we approximate general packets by these test packets.

On $t\le t_-$ for the incoming state or $t\ge t_+$ for the outgoing state, $|t-T Q^0/w|$ is bounded below by a positive constant times $T+|t|$. Each cluster pair is therefore separated by this order on the chosen compact supports. For every cluster particle,

$$
 X_s-X_i=(v_s-v_i)(t-T Q^0/w)+(v_s-V)T Q^0/w .
$$

The two vectors have full column rank on these supports. This gives separation of the same order for all times. The uniform derivative estimate of Reference §2 integrated on the relevant half-line now replaces the exact wave-operator vectors by the two slice approximants with norm errors $O(T^{-N})$ for every $N$. For each fixed $T$ the Haag–Ruelle limits at infinity are taken first. This fixes the order of limits without estimating how long it takes to build the experiment.

## 4 · Contracting the outer particle

Keep the spectator slot first in each product of creators. Almost locality and §2 allow the two spectator operators in the inner product, one adjoint and one creator, to move together to the right through the incoming cluster. The errors decrease faster than each inverse power of $T$. The kernels have at most polynomial $L^1$ costs and rapidly decreasing tails away from their joint centers. The shell argument uses only separate radial bounds, so it still works when the two kernels have independent momentum variables.

Choose spectator transfers close enough to their compact positive mass-shell patches that the difference of the two transfer sets meets the spectrum only possibly at zero. Such a choice exists. Differences of points on the same positive massive shell are spacelike or zero, and on compact patches these differences have positive distance from the closed nonvacuum spectrum in ordinary coordinate topology. Transfer and vacuum uniqueness now give

```math
 B_{s,+}^*(t_+,\mathbf y) B_{s,-}(t_-,\mathbf x)\Omega
 =\langle B_{s,+}(t_+,\mathbf y)\Omega,B_{s,-}(t_-,\mathbf x)\Omega\rangle\,\Omega .
```

The spectator operators here denote creators before taking the indicated adjoint. This identity applies on the full integration domain after commuting, including tails. See [the transfer rule of Dybalski and Gérard, Eq. 2.4](https://arxiv.org/pdf/1308.5187#page=7). The isolated shell in this scalar setting has no other zero-cost states.

For clarity, Fourier integration of the scalar on the right inserts the same spectator momentum $k$ in the two joint envelopes. Its factors $e^{i k^0 t_\pm}$ in the ket and conjugate bra cancel the two free time phases. What remains is the integral in the one-particle measure $d\mu(k)$ of the cluster inner products at slices $t_+,t_-$ with that spectator momentum held as parameter. Equivalently, apply the one-slot identity of Reference §2 first to the spectator position in each kernel while fixing all the cluster positions. The resulting one-particle vectors have wave functions equal to their envelope evaluated at $k$ times the corresponding one-particle creator wave functions. Take their inner product. This argument allows nonseparable envelopes.

The cluster-only approximants can now be replaced by $W_b^+ e^{iTw}g_k$ and $W_n^- e^{iTw} f_k$. The same half-line estimate applies to the cluster pairs. For smooth envelopes it is uniform in the remaining compact parameter $k$ before multiplication by the spectator vacuum wave functions, whose product is integrable by Cauchy–Schwarz. In the symmetric Fock convention the product of $n$ creators has factor $\sqrt{n!}$ and that of $n+1$ has factor $\sqrt{(n+1)!}$. Their ratio gives exactly the prefactor in $I_{n,T}$. There is a single surviving outer contraction, with no additional permutation factor.

The final expression up to a vanishing error is

```math
 \int d\mu(k)\,\langle W_b^+ e^{iTw}g_k,\ W_n^- e^{iTw}f_k\rangle .
```

The wave operators intertwine translations. Thus the two phases are functions of the **same physical mass operator** and cancel. The result is §1. Taking the same time sign on both sides and the same particle count gives the norm statement by isometry. In particular symmetrization does not discard an asymptotically finite fraction of the input.

## 5 · Extension and limitations

The special packets are dense in each open window by the shell approximation and smooth cutoffs of Reference §3. Small velocity exclusions and restrictions away from the window boundary can be removed in norm. The bounds on $I_{n,T}$ and the wave operators are uniform in $T$, so density extends both limits. No angular differentiability of an unknown scattering amplitude was needed. The rapid errors for special packets do not imply rates uniform over the full unit ball.

This is a weak scattering limit tested between two controlled packets. It does not imply that every outgoing state has the spectator in the prescribed packet. Loss from the desired channel is allowed. The inference uses the complex matrix element obtained in [Reconstruction](Reconstruction.md). A detector attempting to identify a spectator by watching a single momentum without the preceding interference argument would require its own justification.

The two time slices and the centers used in the proof belong to one inertial chart. The actual input changes only by the invariant mass phase followed by bosonic symmetrization. In one spatial dimension the nonparallel condition of §3 fails. At the cluster-spectator threshold $q=0$ the shell margin disappears. The theorem asserts neither endpoint. It needs a local field theory with isolated massive particles, not merely a formal covariant matrix on a Fock space.
