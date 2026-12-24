[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R118/Geometry.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When does access to a record constrain the propagation cone?

[Main paper](README.md) · [Transport](Transport/README.md) · [Local access](Access/README.md) · [Counterexample](Collision/README.md)

A requirement to return a quantum state has to refer to an actual location and an actual time. Here is a sufficient condition for a common characteristic cone that does not require exact recovery, perfect instruments or initially knowing the speed difference. It does require a particular kind of free probe.

## 1. A finite split bound from success above baseline

Launch two free packets from one region. Let $a$ be a specified spatial covector. Work with the coordinate $a\cdot X$, with no identification of covectors and velocities by a spatial metric. Let $L_i$ bound each initial root mean square width along this coordinate relative to the common launch point. Let $\eta_i$ bound the root mean square deviation of the group velocity component from $a\cdot u_i$ for the selected bands. The packet may change with the planned flight duration $T$. Assume the label assignments have identical motional states, and either exterior carrier separately identifies the assignment. In a reported branch the desired internal state has known overlap $0\le\lambda<1$ with the damaged one.

Use one recovery region of projected diameter $D_a(T)$, without help from outside it. Let $F_T$ denote its probability of restoring the complete specified pure signal on this branch. The calibration and contractions must refer to the same motional state. From [the spatial result](Access/README.md) and [transport inequality (7)](Transport/README.md), whenever $F_T>\lambda^2$ we have
$$
 \boxed{|a\cdot(u_1-u_2)|\le \frac{D_a(T)}{T}+
 \left[\frac{L_1+L_2}{T}+\eta_1+\eta_2\right]
 \sqrt{\frac{1-\lambda}{\sqrt{F_T}-\lambda}} .}
$$
Indeed the probability that both packets are in the region is at least $(\sqrt{F_T}-\lambda)/(1-\lambda)$. On that joint event the displacement error from relative free motion must be at least $`[T|a\cdot(u_1-u_2)|-D_a(T)]_+`$. Squaring, averaging and using the launch and dispersion bounds proves the assertion. It uses a lower bound on actual fidelity, not an assumption that an optimal gate has been built.

For $\lambda=\cos(\pi/12)$, the baseline $\lambda^2$ is about 0.933013. A guaranteed fidelity of 0.99 forces access probability at least 0.85289. For example $D_a/T=0.01$ and $(L_1+L_2)/T+\eta_1+\eta_2=0.02$ give a speed split below 0.0317 in these units. Real measurements need a simultaneous lower confidence bound on $F_T$ and upper bounds on every nuisance term. Equality of speeds cannot be established by a finite error bar.

For a sequence of flights, the decisive requirement is merely that the right hand side tend to zero. In particular a fixed positive margin over baseline is enough if the projected launch and laboratory sizes are $o(T)$ and the velocity spread goes to zero. The margin may even shrink if $\sqrt{F_T}-\lambda$ dominates the square of the total spread term, for fixed nontrivial contrast. If a device receives extra copies, manipulates the outside rail or binds the particles into a single object, this inference need not apply.

## 2. From velocity to a wave cone

For a radial momentum $p e$, take the projection covector $a=e$. Then $e\cdot u_i=\partial_p E_i(pe)$ in units $\hbar=1$. Suppose each positive traveling branch on a selected sign of the frozen problem is **homogeneous of degree one**, so $E_i(pe)=p v_i(e)$ for $p>0$. The bound then applies to the separation of the phase speeds $v_i$. No assertion is made that an arbitrary lattice band is homogeneous. On a dispersive interval a bound $\delta(p)$ on the radial derivative difference gives only

```math
  |(E_1-E_2)(p e)-(E_1-E_2)(p_0 e)|
       \le \left|\int_{p_0}^p\delta(s)\,ds\right| .
```

A single independent energy comparison is needed to fix the integration constant. The [transport examples](Transport/README.md) illustrate the failure of replacing this by a homogeneous formula. The continuum free-wave analogue of the packet derivative estimate follows from the same Fourier differentiation as on the lattice for smooth packets away from singular momenta.

At a frozen background let the longitudinal Hamiltonian for $n$ unconstrained scalar fields be

```math
 K(e)=\begin{pmatrix}C(e)&B(e)^\top\\ B(e)&A\end{pmatrix}>0,\qquad
 M(e)=\begin{pmatrix}B(e)&A\\C(e)&B(e)^\top\end{pmatrix}.
```

Assume $A$ is fixed, $B$ linear, $C$ quadratic, and the traveling energies are given by the positive magnitudes of the signed characteristic eigenvalues times $p$. These are added physical assumptions. $M$ is similar to the symmetric matrix obtained by sandwiching the block exchange with $K^{1/2}$, so it has $n$ roots of each sign and is diagonalizable.

Apply the success condition in Section 1 on a covector basis and its pairwise sums in three dimensions. Compare enough pairs of polarizations to connect each sign group, for example one reference branch against all others. Do this for both signs with regular packet branches. When the split bounds tend to zero the magnitudes must coincide within each sign on these six rays. Denote

```math
 u=\mathrm{tr}\,M/(2n),\qquad g=\mathrm{tr}((M-uI)^2)/(2n).
```

Equality in each group gives $(M-uI)^2=gI$ there. The two upper blocks of the residual are quadratic and linear because $u$ is linear and $g$ quadratic. Their vanishing on the six rays forces vanishing identically by polarization. The lower right is the transpose of the upper left. The residual commutes with $M-uI$, and its only remaining block is killed by the invertible $A$. Hence the characteristic cone is shared in all directions, allowing tilt $u$ and a spatial form determined by $g$.

The inference does not presuppose that all spatial lengths are Euclidean. It does presuppose a translation structure, a specified Hamiltonian class, resolution of every relevant polarization, a launch protocol and the sustained success guarantee. A finite number of experiments in a single band cannot justify extension to all backgrounds and wave numbers.

## 3. Why the earlier counterexample survives

A comparison when two packets cross can succeed without meeting the long-flight condition. The [autonomous collision](Collision/README.md) realizes exactly this possibility. It hurts a claim that any successful bounded observer must see all signals travel together. It leaves a sharper question. Which experimental tasks or conditions of survival would actually require sustained, above-baseline recovery for a full set of independent free probes? The clock error law helps price such a demand. It does not require nature to impose it.
