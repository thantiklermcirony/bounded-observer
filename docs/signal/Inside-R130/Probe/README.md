[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R130/Probe/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# One local adjustment calibrates its own scale

**Daniel John Murray · Bounded Observer R130 · 25 December 2026 · Conditional theorem**

[Error proof](Errors.md) · [Example](Example.md) · [Arithmetic](../../../../papers/signal-2026-12-25/Inside-R130/Probe/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R130/Probe/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R130/Probe/Turn-log.txt)

Vary a positive load near one wall. Watch the energy of a bright line rise. **When the original energy next lights up, a different line has arrived there.** That second sighting tells the observer how strong the control is. Between these sightings the motion of the original line measures one scalar boundary response of everything beyond the probe. This gives a local spectral gap in the relevant boundary problem even when nothing is known about distant energies.

## Contract

Use the homogeneous cell of R129. The scale coordinate is $a$, the distance from the unloaded wall is $r=L-a$, and $L=9W,\ W\ge2^{20},\ P=W^4,\ c=1/(4P)$. The assumed constraint after rescaling is $q+H=0$, with clock reading $q=-E$, and
$$
 H=c\partial_r^2+2P g(r).
$$
Take Dirichlet walls, a finite internal space of dimension $d$ and real bounded symmetric matrix potential. The unloaded interval $[0,1]$ has $g=I$. Outside it, any fixed bounded profile, including the gates and loading ramp of R129, is permitted. The operator, scale law, clock and walls remain assumptions.

At $0\le r\le b=1/2$ add to **H** the potential
$$
 t f(r)vv^T,\quad f(r)=140(r/b)^3(1-r/b)^3/b,\quad t=\gamma s,
$$
zero outside. The direction $v$ is one fixed real unit vector. The actuator reads $s$ with unknown common $\gamma>0$. The profile is nonnegative, twice continuously differentiable across the join, with integral one and maximum $35/8$. The operator has infinite spatial rank. Only one internal direction is loaded. In the original density law the increment to $g$ is $t f vv^T/(2P)$.

Assume bright spectral access, continuity of the tracked branch, an identified first return and a knob range covering it. Select a bright $E_0$ with $|E_0|\le980$. First work on a band without dark eigenfunctions. Energy resolution, detection of arbitrarily weak peaks and a clock capable of following the levels as the load changes are serious extra requirements. The four-bit histogram in R129 does not supply these. The two experiments share a cell law, with different preparation and readout assumptions.

## Cutting just one channel

On the probe side keep only the scalar component along $v$. Write $`y(0)=0,\ y'(0)=k_*=2P\sqrt{2}`$ and
$$
 y''+k^2y=0,\qquad k=2P\sqrt{2+(t f-E)/P}.
$$
The rest consists of the full interval $[b,L]$ together with the other $d-1$ components on $[0,b]$. Keep the two exterior walls and continuity of both value and derivative in the other components at $b$. On each side take the scalar trace $D$ along $v$ at $b$, and its flux $`B=c\,\partial_r D`$ in the **same** coordinate direction. Use angles

```math
 (D,B)=A(\sin\theta,\beta\cos\theta),\qquad \beta=c k_*=1/\sqrt2.
```

The scalar solution gives the left angle $\theta_L(E,t)$ and the rest gives $\theta_R(E)$. A common line means equality modulo $\pi$.

Here is why the right trace is a line. The $d$ far-wall solutions give a Lagrangian subspace $M$ of the $2d$ traces at $b$ by the Wronskian identity. On the spectators, the near wall supplies one line per component. Their sum $N$ with zero active pair has dimension $d-1$. Matching imposes the condition of symplectic orthogonality to $N$. If $k_0=\dim(M\cap N)$, the pairing between $M$ and $N$ has rank $d-1-k_0$ since $M$ equals its own symplectic orthogonal. This leaves $1+k_0$ solutions and exactly $k_0$ with zero active trace. Those extend by zero in the active segment and survive at every setting. They are **dark**. Removing their traces leaves one dimension. Away from dark energies the linear matching system has constant rank and supplies local smooth representatives, including at a zero of $D$. Our theorem uses this regular case.

## Counting turns

Lift both angles continuously from equality at $(E_0,0)$. For two real right solutions Green's identity gives
$$
 (E_2-E_1)\langle u_1,u_2\rangle=B_1D_2-D_1B_2
 =\beta A_1 A_2\sin(\theta_2-\theta_1).
$$
On the left the boundary sign reverses and the load difference contributes $(t_2-t_1)\int f y_1y_2$ to the energy difference times the overlap. Taking limits gives

```math
 \theta_R'=\frac{\|u\|^2}{\beta A_R^2}>0,\quad
 \partial_E\theta_L=-\frac{\int y^2}{\beta A_L^2}<0,\quad
 \partial_t\theta_L=\frac{\int f y^2}{\beta A_L^2}>0.
```

Thus a tracked bright root $E(t)$ is simple, increasing, and has slope at most $\max f$. This also keeps it inside $|E|\le1024$ through $t=8$ since $8\max f=35$. The matching equation extends along the branch by the implicit function theorem and the band margin.

At fixed $E_0$, the next bright crossing occurs at the unique $`t_*`$ satisfying

```math
 \theta_L(E_0,t_*)-\theta_L(E_0,0)=\pi.
```

The [error estimate](Errors.md) puts it below 8. The left equation alone determines $`t_*`$ given $E_0$ and the probe parameters. An observed return setting $`s_*`$ then gives $`\gamma=t_*/s_*`$. The branch that started at $E_0$ is already higher. For $`0<t\le t_*`$,
$$
 0<\delta(E(t))=\theta_R(E(t))-\theta_R(E_0)
 =\theta_L(E(t),t)-\theta_L(E_0,0)<\pi.
$$
The upper inequality uses the strict decrease with energy on the left. It even holds at the return setting. Assigning a single turn to a two-turn scan underestimates the phase change. A missed line invalidates the argument.

## What is revealed

Rotate the right trace by $\theta_0=\theta_R(E_0)$ using
$$
 D'=D\cos\theta_0-(B/\beta)\sin\theta_0,\qquad
 B'=B\cos\theta_0+\beta D\sin\theta_0 .
$$
This preserves the boundary form. The regular self-adjoint problem $A$ on the rest with $D'=0$ has compact resolvent. Indeed the wall, join and rotated conditions form a maximal subspace annihilating the endpoint form, and the piecewise second derivative domain embeds compactly on finite intervals. It has a coupled eigenvalue at $E_0$ and **none from just above it through the last tracked energy**. This is a gap of this auxiliary problem only. The measured quantity is $m(E)=B'/D'=\beta\cot\delta(E)$.

Take the highest tracked energy $h$ as anchor. Normalize $D'=1$ there and throughout the open gap. Subtracting the two solutions yields a vector in the domain of $A$, so
$$
 u_E=u_h+(E-h)(A-E)^{-1}u_h.
$$
Using Green's identity again and the spectral projections $P_\lambda$ of $A$ gives

```math
 m(E)-m(h)=-(E-h)\langle u_h,u_E\rangle
 =\sum_\lambda (h-\lambda)^2\|P_\lambda u_h\|^2
 \left(\frac{1}{E-\lambda}-\frac{1}{h-\lambda}\right).
```

This is the usual Weyl function calculation with our flux convention. See [boundary triplets and Weyl functions, §4](https://arxiv.org/pdf/math/0612173#page=10). The summands are paired differences. The separate sums can diverge. At the starting pole the residue is $\beta/\theta_R'(E_0)>0$.

**The regular remainder has infinitely many coupled levels.** Otherwise $u_h$ would be a finite sum of eigenfunctions of $A$ and would belong to its operator domain. Every such sum has $D'=0$, whereas $u_h$ has $D'=1$. Equality in the Hilbert space implies equality of these traces for piecewise second-order Sobolev representatives. This also proves $`\sum_\lambda (h-\lambda)^2\|P_\lambda u_h\|^2=\infty`$ by the spectral domain criterion. The finite replacements in the [counting proof](Example.md) have a different kind of boundary realizing the same finite transcript.

With $z(x)=1/(h-x)$, the same difference is exactly

```math
 \sum_\lambda\frac{\|P_\lambda u_h\|^2}{z(E)-z(\lambda)} .
```

All transformed locations are at most $z(E_0)$, strictly below every transformed sample $z(E)$ for $`E_0<E<h`$. The total transformed mass is $`\|u_h\|^2`$ even for an infinite tail. Thus a finite-width actuator supplies the positive transform used in the R129 gap argument. The [interior test](../Interior/README.md) and [finite precision example](Example.md) address what finite observations can still force. Finite support must never be inferred from a small numerical residual.

The inputs include a local second-order law and an apparatus able to resolve energies across different stationary problems. This is an inverse result within that law. Neither the law, the possibility of building the readout from the same cell nor the uniqueness of a spatial realization follows from it.
