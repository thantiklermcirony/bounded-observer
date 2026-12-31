# Can the rest of a reservoir make up for a slow contact?

**Daniel John Murray · Bounded Observer R454 · 30 December 2026 · Written proof for review**

[Main](Main.md) · [Local detector](Line.md) · [Scan calculations](contact.py) · [Results](contact.txt)

A reservoir could store energy far away. We ask whether it can use that energy through a slow boundary to imitate a fixed noise law over many detector settings. A simple energy current estimate is not strong enough at the optimal scale of the coupling. The proof below uses complex detuning to bound the response around a whole band of real settings.

## 1 · A block inequality

Let $P$ be a ready subspace, $Q=I-P$ the departure subspace and

```math
 H(z)=\begin{pmatrix} A&B^\dagger\\B&D+zI\end{pmatrix},
 \qquad A=A^\dagger,\quad D=D^\dagger .
```

Launch a unit vector $\psi$ in $P$. All matrices are finite. Write $`p(a)=\|Qe^{-iH(a)}\psi\|^2`$ for real $a$. Suppose

```math
 \|B\|\le g,\qquad \|DB-BA\|\le h.
```

Only this commutator across the two blocks enters the estimate. For $z=x-iy$, $y>0$, let $u(t),v(t)$ be the two components at time $t$. Define

```math
 d_y=2g+h/y+g^3/y^2,\qquad
 \mathcal P_y p(x)=\frac1\pi\int_{\mathbb R}\frac{y\,p(a)}{(a-x)^2+y^2}\,da .
```

Then at unit time
$$
 \boxed{\mathcal P_y p(x)\le
 \frac{(1+2y)d_y^2}{x^2+y^2}.} \tag{1}
$$
The same bound holds for a mixture supported on $P$.

**Proof.** The norm squared of the evolved vector has derivative $`-2y\|v(t)\|^2`$, hence it never exceeds one. The lower-half-plane evolution is a bounded analytic matrix function. Apply the subharmonic mean inequality to the squared norm of its ready component at time one. More explicitly map the disk by $w\mapsto x-iy(1+w)/(1-w)$, take the circular mean on radii tending to one and use dominated convergence. On the real boundary the squared norm is $1-p(a)$. Therefore

```math
 \mathcal P_y p(x)\le 1-\|u(1)\|^2=\|v(1)\|^2+2y\int_0^1\|v(t)\|^2dt.
```

The lower diagonal evolution damps at rate $y$, so $`\|v(t)\|\le g/y`$ by variation of constants. Now remove the leading detuned response. For $w(t)=v(t)+Bu(t)/z$,
$$
 i\dot w=(D+zI)w+\big[(BA-DB)u+B B^\dagger v\big]/z .
$$
The initial norm is at most $g/|z|$. Integrating the damped equation again gives

```math
 \|w(t)\|\le \frac{g+h/y+g^3/y^2}{|z|},\qquad
 \|v(t)\|\le d_y/|z|.
```

Substitution proves (1). No bound on the norm of either diagonal block separately was used.

## 2 · A direct consequence for a real scan

If $p(a)\ge\eta>0$ on $[x-y,x+y]$ then the left side of (1) is at least $\eta/2$. Suppose $g>0$ and put $y_0=\max(1,g,h/g)$. Then $d_{y_0}\le4g$. If this window fits within the scan, one obtains
$$
 \boxed{\eta x^2\le96 g^2 y_0.} \tag{2}
$$
For a practical finite grid, $p$ is $1/2$-Lipschitz by the comparison in [R452](../Draft-R452/Band.md). A certified lower value $p_i$ at each midpoint of an interval of width $w_i$ therefore yields the common lower bound $\eta=\min_i(p_i-w_i/4)$ over their union, when positive. Hold the source, coupling and preparation fixed. Only the calibrated offset changes. The result is conditional on those controls and on any simultaneous uncertainty guarantees used for the $p_i$.

## 3 · Apply the scan to a local detector

Let $R$ be the [operational rate](../Draft-R453/Rate.md) of the target and $\epsilon<1-e^{-R}$. In [Line](Line.md) choose **fixed** $J,M$ and the reserve. For $n=1,\ldots,J$, departure contains the $n$-letter sector with the port cell back at its ready state. Summing only these contributions and applying [Read](Read.md) gives a reference departure probability at least
$$
 \Pr(1\le N\le J)-\Delta_M-(R+R^2/2)/M,\qquad N\sim\mathrm{Pois}(R).
$$
Choose $J$ and then $M$ large enough that this exceeds $\epsilon+\eta$ for some fixed $\eta>0$. The estimate is uniform in the detuning $a$, since each comparison trajectory in the matching nonempty sector acquires a scalar phase. It is a lower bound. Other components can depend on detuning. The test reads one cell and its finite reserve, both at the boundary. The entire detector except its offset is now independent of the growing contact budget $W$. If $C_0=G-H_0$ and $b_P(C_0)\le c_0$, every offset with $|a|\le 2(W-c_0)$ is admissible because subtracting $aI/2$ leaves a perturbation of norm $|a|/2$. Here $b_P$ denotes the port contact cost of Speed, distinct from the ready projection $P$ in the block proof.

Consider any closed simulator of this target using free source $H_B$, interaction $V$ and coupling norm $`g=\|V\|`$. Its total Hamiltonian is $H_B+C_0+V+aQ$ on the invariant detector sector. Initial source state and interaction cannot change during the scan. At all allowed offsets the simulator must have $p(a)\ge\eta$. Define its **source contact cost**

```math
 b=\inf\{\|H_B-F\|: F=F^\dagger\text{ on the source},\ [I_{\rm port}\otimes F,V]=0\}.
```

This is no larger than the sum of the norms of the source terms sharing a site with $V$, after scalar shifts. Adding arbitrary source terms commuting with $V$ does not change $b$. They can still affect later motion.

In the block splitting by the vacuum and its complement, $G$ annihilates the vacuum. Write $`h_0=\|H_0\|`$, $`g_*=g+h_0`$ and $`L_0=\|G\|`$ in the invariant sector. The off-diagonal block comes from $V-H_0$ and has norm at most $`g_*`$. The lifted $F$ commutes with that block across the splitting because it commutes with the whole perturbation and the ready projector. Its contribution cancels in $DB-BA$. Consequently, taking $`h=\|DB-BA\|`$,

```math
 h\le(2b+L_0+2g_*)g_* .
```

This holds without stationarity of the source and with a passive purification. The operator $H_B-F$ is bounded by $b$ at a minimizer in finite dimension. No total-volume factor occurs.

Apply (2) with $`g_*`$, center $x=W-c_0$ and $`y_0=\max(1,g_*,2b+L_0+2g_*)`$. Either $y_0>x$ or

```math
 y_0\ge \frac{\eta(W-c_0)^2}{96g_*^2}.
```

In particular,

```math
 \boxed{\|V\|=O(\sqrt W)\quad\Longrightarrow\quad b=\Omega(W).}
```

The finite source in [SiteSource](SiteSource.md) attains $b=O(W)$ because its interaction touches only a fixed number of chain heads, together with registers of fixed size. Its full free bandwidth can be larger. This is a restriction on how fast the source contact itself must be able to evolve when the coupling is in its optimal growth class. If much stronger coupling is allowed, (2) yields a different tradeoff. Infinite reservoirs and offset-dependent interventions are outside this finite theorem.

## 4 · Other costs witnessed by the same local bit

The fixed detector yields $g=\Omega(\sqrt W)$ directly from [the integrated response inequality](../Draft-R452/Supply.md). Indeed $`4(W-c_0)[-\log(1-\eta)]\le2\pi g_*^2`$. For positive $a=2(W-c_0)$, the spectrum of $G+aQ$ on departure is at least $a$, whereas the launch has eigenvalue zero. Conservation of the generator, as in [R453](../Draft-R453/Reset.md), gives $p(a)\le4(K+h_0)^2/a^2$ with $K$ the spectral half-width of $H_B+V$. Thus $K=\Omega(W)$. None of these three lower bounds requires the global final support test used to bound private memory.

The response inequality describes a family of calibrated binary measurements. The complex argument is a proof device. There is no requirement to realize an imaginary energy. The conclusion is about access to the reservoir in the model. It cannot tell which microscopic interaction, if any, nature supplies.

## 5 · The actual commutator must be large

At $g=O(\sqrt W)$ the integrated estimate also gives $`g_*=\Theta(\sqrt W)`$. Now repeat (2) with $`y_1=\max(1,g_*,h/g_*)`$ for the actual $`h=\|DB-BA\|`$. Either the window exceeds $x=W-c_0$ or $`y_1\ge\eta x^2/(96g_*^2)`$. Thus $h=\Omega(W^{3/2})$. Expanding the two diagonal blocks gives

```math
 h\le\|Q[H_B,V]P\|+(L_0+2g_*)g_* .
```

Indeed $H_B$ respects the splitting and commutes with $H_0$. The cross block of its commutator is exactly the contribution of $H_B$ to $DB-BA$. The second term is only $O(W)$, since the detector is fixed. Therefore

```math
 \boxed{\|Q[H_B,V]P\|=\Omega(W^{3/2}).}
```

Conversely $`\|[H_B,V]\|\le 2b\,g`$ by subtracting any commuting $F$. The matching constructions have $b=O(W)$ and $g=O(\sqrt W)$. The initial subspace in this result includes **all** source vectors. This is an operator norm statement. It does not assert that the initial state achieves the norm or dissipates a specified amount of energy.
