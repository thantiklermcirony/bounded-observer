# Where two freely moving waves first make a record

**Daniel John Murray · The Bounded Observer · R263 · 27 December 2026 UTC**

*Dependency from the R268 edition. Source references outside this selection are named in plain text. See the [verification guide](Checks.md).*

[Guide](README.md) · Weak splitting (R268, Beat.md) · [Detector width](Contact.md) · Calculations (R268, meet.py) · Results (R268, meet.txt)

## Question and result

A moving boundary in R262 followed a timetable. Give both participants their own wave dynamics instead. On which occasions can they leave a joint record? Here a record consumes both incoming excitations and leaves a stationary, distinguishable tag. The question concerns first contact. There is no assumption that either excitation carries a mind or a clock.

For launch sites $-L,+L$ and a record at tick $t$ and site $m$, let $\tau=t/L$ and $X=m/L$. The following is a paper theorem about a specified lattice model. This is the R263 proof reprinted with updated navigation. The spectral argument remains on paper.

**Large separation theorem.** Draw group velocities $u,v$ from the joint free velocity law for the launch. For $u>v$, keep weight

```math
K(u,v)=\frac{2(u-v)}{(1+u)(1-v)}
       =1-\exp[-2(\mathrm{atanh}\,u-\mathrm{atanh}\,v)]
```

at the scaled event

$$
(\tau,X)=\left(\frac{2}{u-v},\frac{u+v}{u-v}\right).
$$

Give all other pairs zero weight. As $L\to\infty$, this weighted distribution is the weak limit of the unconditional measure of first records, including convergence of its total mass. The missing probability is the probability of no record. This is an integral representation of a quantum measurement. It does not assign trajectories to individual quanta.

The result allows unequal dispersions and arbitrary joint coin states. A single link per tick fixes the unit of velocity. No Lorentz transformations, continuous spacetime, common group speed or relativistic energy law are postulated. A homogeneous line, synchronous ticks, quantum amplitudes, a tensor product between the free walkers and a particular first-contact rule are postulated.

## 1 · Model and free velocity law

For each distinguishable species use the coin and free Fourier step

```math
C_c=\begin{pmatrix}c&s\\s&-c\end{pmatrix},\quad s=\sqrt{1-c^2},\quad
U_c(k)=\mathrm{diag}(e^{ik},e^{-ik})C_c,\qquad 0<c<1.
```

The first output goes right and the second goes left. Use parameters $a,b$ for the two species. After each shift transfer every coincidence into a distinct output indexed by tick and site. Orthogonal records never come back. For a finite deadline [a reversible realization](Archive.md) suffices. The lifetime calculation is on the line with fresh outputs throughout.

Write $C=C_a\otimes C_b$ in order $RR,RL,LR,LL$. The integer coordinates $m=(x_1+x_2)/2$ and $d=(x_2-x_1)/2$ start at $(0,L)$. The four moves change only one coordinate, respectively $m+1,d-1,d+1,m-1$. The surviving space has $d\ge1$. Only $RL$ can reach zero. For odd initial separation there are no vertex coincidences. Detecting crossings would change the problem.

The two free eigenvalues and their phase derivatives are

$$
\lambda_\pm(k)=\pm\sqrt{1-c^2\sin^2k}+ic\sin k,\qquad
v_\pm(k)=\frac{\pm c\cos k}{\sqrt{1-c^2\sin^2 k}}.
$$

Let $P_\pm(k)$ be the corresponding orthogonal projectors. For a normalized joint polarization $\xi$, the joint free law $\nu_\xi$ averages the values $(u,v)=(v_i(k_1),v_j(k_2))$ with weights

```math
\langle\xi,(P_i(k_1)\otimes P_j(k_2))\xi\rangle
\,\frac{dk_1\,dk_2}{(2\pi)^2},\qquad i,j\in\{+,-\}.
```

The parameters of the projectors and velocities are those of their species. Incoherent mixtures follow by linearity. Entangled inputs need these joint weights. A product of marginal probabilities need not agree. This law also gives the freely evolved large-time distribution of displacements divided by time. To see it, Fourier transform that distribution. In the inner product of the evolved amplitude at $k$ and $k+h/t$, distinct projectors become orthogonal and equal-band phases tend to $e^{ihv}$. Apply bounded convergence in both variables.

For a unit eigenvector $\psi$ of one step, differentiation gives $v=\langle\psi,\mathrm{diag}(1,-1)\psi\rangle$ since $U'=i\mathrm{diag}(1,-1)U$. The squared weight in the incoming channel of a product eigenvector is therefore

$$
W=|\psi_{RL}|^2=\frac{1+u}{2}\frac{1-v}{2}>0.
$$

## 2 · Why the transfer reduces to one scalar

Let $H_L(t,m)$ be the first-record row acting on the four input components. Use the transform

$$
Y_L(p,q)=\sum_{t,m}H_L(t,m)e^{ipm}q^t,\qquad |q|<1.
$$

At fixed $p$ the centre translation becomes a phase. Probability conservation in this half-line evolution bounds the sum over $t$ of squared row norms by four. Consequently $Y_L$ is bounded by $2/\sqrt{1-|q|^2}$, uniformly in $L,p$. It has square-integrable boundary values in $(p,\theta)$ at $q=e^{i\theta}$ by Parseval, with radial convergence in mean square.

A path from level $L$ first reaches the next lower level in channel $RL$. Split paths at that first descent. Up to the split they are the same as those from level one to zero, by translation. Multiplication of transforms performs the time and centre convolution, including the phases. Thus

```math
z=(Y_1)_{RL},\qquad Y_L=z^{L-1}Y_1 .
```

The uniform bound in $L$ forces $|z|\le1$. At a zero of $Y_1$ the assertion holds directly. Since $z(0)=0$ in the time disk, $|z|\le|q|$. In particular the lifetime probability matrices decrease in positive-semidefinite order as $L$ increases, by boundary Parseval. This order concerns the complete collection time.

Set $D=\mathrm{diag}(e^{ip},z^{-1},z,e^{-ip})$. Wherever $z\ne0$, the first-step recurrence is

$$
Y_1=qY_1 D C.
$$

In fact the four entries of $Y_1D$ are the two phase-shifted same-level continuations, the scalar one at the incoming output and the outward continuation $`(Y_2)_{LR}`$. This expression makes sense also at zero by replacing $`(Y_1)_{RL}/z`$ by one. The recurrence holds at almost every boundary point by passing to a common radially convergent subsequence. In any region with $|z|<1$ on the boundary the term $Y_L$ tends to zero in mean square by domination by $Y_1$. There is no large-distance residue from these decaying modes.

## 3 · Which modes survive?

On $|z|=1$ write $z=e^{i\kappa}$. Then

$$
DC=U_a(k_1)\otimes U_b(k_2),\qquad
p=k_1+k_2,\qquad \kappa=k_2-k_1.
$$

The dispersion condition is $\theta=-\arg(\lambda_i(k_1)\lambda_j(k_2))$ modulo $2\pi$. For fixed bands,

$$
\theta_\kappa=(u-v)/2,\qquad \theta_p=-(u+v)/2.
$$

We can omit product degeneracies and zero derivatives $\theta_\kappa$. Each exceptional equality is a nonidentical real analytic equality on momentum charts. Indeed changing only one momentum varies a ratio of its two distinct eigenvalues and also varies its velocity. The exceptional sets have area zero, and so do their images under the smooth map to $(p,\theta)$ on compact subcharts. This also handles equal coins. Work locally away from these sets.

A simple unit-circle mode with $\theta_\kappa\ne0$ has an analytic continuation to $q$ just inside the time disk. By the logarithmic derivative of the dispersion equation,

```math
\left.\frac{\partial\log|z|}{\partial\log|q|}\right|_{p}
=\frac{1}{\theta_\kappa}
```

at the boundary, with the argument of $q$ fixed. This follows by differentiating the local holomorphic logarithms or by the Cauchy–Riemann equations. A positive derivative puts the continued root inside the disk, a negative one outside. A unit boundary value of the actual transfer must therefore have $u>v$. An outward simple root contradicts $|z|\le |q|$ along the convergent radial subsequence.

Conversely for any such inward mode, continue its left eigenrow $h=q h DC$, normalized by $h_{RL}=1$, which is possible by $W>0$. The rows $z^d h$ solve the half-line backward recurrence including the boundary value. They are square summable in $d$ just inside the disk. Uniqueness follows because the surviving one-step operator is a contraction and the time multiplier has modulus less than one. The actual transfer is square summable in $d$ by the first-descent formula. Hence the continued solution is that transfer. This proves that there is at most one inward root for a given regular $(p,\theta)$, with the same root counted only once for equivalent momentum labels. It also gives smooth boundary values there.

At the boundary $h=\psi^\dagger/\overline{\psi_{RL}}$ for the unit product eigenvector $\psi$, so $h^\dagger h=(P_i\otimes P_j)/W$. Changing variables from $\theta$ to $\kappa$ contributes the inward Jacobian $(u-v)/2$. The weight is consequently

$$
\frac{(u-v)/2}{W}=K(u,v).
$$

The torus map from $(k_1,k_2)$ to $(p,\kappa)$ has degree two and absolute determinant two. Its two lifts differ by $(\pi,\pi)$, which negates each free step and permutes the band labels. After summing the bands the integrand is the same on the two lifts. Normalized Haar measures match. This proves the total-mass formula.

## 4 · Why the time and place come out together

For any real $r,s$, the characteristic function of the first-record measure on $(t/L,m/L)$ is the normalized torus integral of

```math
\overline{Y_L(p,e^{i\theta})\xi}\,
Y_L(p+s/L,e^{i(\theta+r/L)})\xi .
```

On an inward patch $Y_L=e^{iL\kappa}h$. The phase difference tends to $r\kappa_\theta+s\kappa_p$ with the derivatives now in the inverse chart. They are $2/(u-v)$ and $(u+v)/(u-v)$ respectively. The row factor tends to $|h\xi|^2$.

For rigor, multiply the first factor by a continuous cutoff supported on a compact subset of the regular inward region, then take $L$ large. A finite chart cover suffices and convergence of the local phase differences is uniform. Outside such compacts the first factor can be made arbitrarily small in mean square in the limit. The decaying part vanishes as in §2 and $|Y_1|^2$ is integrable on the omitted inward part. The second factor has bounded mean square even after translation. Cauchy–Schwarz removes the cutoff. Continuity of the limiting transform at the origin and the continuity theorem for finite measures now give the claimed weak convergence. One can normalize by the convergent total mass when it is positive. Zero limiting mass gives the conclusion directly.

For a fixed finite superposition of initial offsets $(m_j,L+d_j)$ with polarization columns $\xi_j$, replace $\xi$ on a propagating patch by $\sum_j e^{i(pm_j+\kappa d_j)}\xi_j$. This is the ordinary free Fourier preparation. For decay estimates factor out the smallest initial level first. The same proof works. Taking wider, velocity-concentrated preparations **after** the large-separation limit isolates the kernel. On the same-parity sublattice the repeated momentum lifts have identical velocities. No uniform bound for simultaneously growing packet widths is used here.

## 5 · Every input and every fixed scaled deadline

For a point launch the one-body velocity measure simplifies to

```math
F_c(du)=(I+u C_c/c)\,\frac{\sqrt{1-c^2}\,du}
{\pi(1-u^2)\sqrt{c^2-u^2}},\qquad -c<u<c .
```

Indeed the diagonal of each projector is $(1+u,1-u)/2$, its real off-diagonal is $su/(2c)$ and the imaginary part cancels between opposite momenta at the same velocity. The scalar density follows by changing variables from the uniform angle in $v_+(k)$. Its two branches and the other band give the normalization shown. The limit matrix is the integral of $K$ against $F_a\otimes F_b$.

For a deadline $T/L\to D>0$ retain just $u-v\ge 2/D$. Equality has zero area in the free law. The matrix is zero for $D\le 2/(a+b)$. For every strictly later scaled deadline it is positive definite. An open incoming region is then available and both matrix densities are positive definite in the interior. Hence **every** unknown polarization has a positive limiting chance of making a record, uniformly over the unit sphere. The lattice permits an earliest hit at $t=L$ while a nonzero limiting fraction needs the longer group-speed scale. The two bounds are distinct for $a,b<1$.

The effect is diagonal in the two local coin eigenbases. The largest entry uses signs $(+,-)$ and the smallest $(-,+)$. To see this, fix one velocity and integrate the other against the symmetric scalar density. Changing its coin sign changes the answer by the integral of twice the scaled velocity times the weight. Pair opposite velocities and use monotonicity of the deadline-restricted weight in each argument. Entanglement cannot improve either optimum. For $a=b=1/2$ the lifetime eigenvalues are approximately $0.026543,0.187445,0.187445,0.614680$ from two numerical quadratures (R268, meet.txt).

## 6 · Relation to earlier work

* [Bach, Coppersmith, Goldschen, Joynt and Watrous, §§4.3 and 5.3](https://arxiv.org/pdf/quant-ph/0207008#page=14) analyze a fixed absorbing wall and discuss higher-dimensional walls. Their single-wall reflection factor in speed variables is $(1-|v|)/(1+|v|)$. At $v=0$ for the second participant the present inward weight reduces to the associated one-wall absorption formula. The rapidity rewrite of this ratio is elementary.
* [Štefaňák, Kiss, Jex and Mohring](https://arxiv.org/pdf/0705.1985#page=7) study the coincidence distribution of two freely evolved walks. Removing earlier arrivals changes the subsequent amplitudes. [Bourgain, Grünbaum, Velázquez and Wilkening](https://arxiv.org/pdf/1302.7286#page=4) give the framework for monitored returns to a subspace. [Ahlbrecht and colleagues](https://arxiv.org/pdf/1105.1051#page=2) illustrate how a different unitary contact rule changes two-body dynamics.
* [Kuklinski and Kon](https://arxiv.org/abs/1905.04239) develop absorption methods for several coins and walls. [Sunada and Tate](https://arxiv.org/abs/1108.1878) analyze one-dimensional free-walk asymptotics including the limiting density and wave fronts.

The result to check here is the joint first-contact limit for the monitored tensor product, including unequal coins, finite scaled deadlines and both event coordinates. We make no priority claim. No part of this calculation establishes that a physical vacuum, matter or measuring device implements the model.
