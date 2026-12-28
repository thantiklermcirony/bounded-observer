# Can the field be its own source?

**R356 · A calibrated Hamiltonian that counts its own field energy and fails the response test**

[Internal rate rule](Order.md) · [Restricted controls](Sector.md) · [Original field](../Inside-R355/Field.md) · [Calculation](self.py) · [Report](self.txt)

Take a star with $n\ge3$ sites. Make the field respond to **all** the energy that the clock fit assigns, including the field itself and its interaction. Apply this requirement at every step of building the Hamiltonian. Then let that Hamiltonian act with no further choices. Does the resulting mean reading match the inverse Laplacian of the assigned energy?

**It fails, even when the geometry is calibrated using the entire interacting generator.** On a four-site star the free field's assigned energy is the same everywhere in the full trace convention. The field nevertheless responds as if the hub had less energy. There is a second failure even after subtracting a common background. Two preparations of the same apparatus have equal assigned energies through first order in the coupling. Their inferred sources differ at that very order. The inferred source divides the raw response by the coupling parameter $z$. The corresponding difference in the raw field reading is second order.

These are tests of a specified law. They leave room for a field whose source depends on correlations, a different clock rule or a different physical response.

## 1. A self-coupled Hamiltonian

Use the minimal positive extension of [Order](Order.md) on an $n$-site star. Write

$$
m=n-1,\quad r=\sqrt n,\quad p=1/r,\quad q=(1-p)/m,\quad d=q/p=1/(r+1).
$$

On each of two copies use the unscaled free field

```math
F=\sum_{\ell=1}^m (b_\ell-\sqrt d\, b_0)^\dagger(b_\ell-\sqrt d\, b_0)
```

with a two-state lowering operator $b_i$ and occupation $N_i=b_i^\dagger b_i$. Work dynamically with one occupation in each copy, starting in $\Omega=\omega\otimes\omega$ where $\omega$ has positive amplitudes $\sqrt p$ at the hub and $\sqrt q$ at each leaf. Let $p_0=p$, $p_\ell=q$. The unscaled readings are

```math
X_i=\alpha(N_i^{(1)}-p_i I)+\beta c_i(N_i^{(2)}-p_i I),\qquad
\alpha^2=\frac1{2nq},\quad\alpha>0,\quad
\beta=\sqrt m\,\alpha,\quad c_0=-1/m,\quad c_\ell=1.
```

Use commuting matter signs $Z_0$ at the hub and $`Z_\ell,Z'_\ell`$ on separate qubits at each leaf. Take $h>0$ and

```math
H_M=h\sum_{\ell=1}^m\left(Z_0Z_\ell-(Z_0+Z'_\ell)/2\right).
```

Fix every $Z_\ell=+1$ and set $Z_0$ and all $`Z'_\ell`$ to a common $\sigma=\pm1$. These are two invariant blocks of one Hamiltonian. The [clock fit](../Inside-R355/Pace.md) assigns half each bond and the entirety of each on-site term to its site. In **both** blocks every bare matter share is zero. The signs can affect the later coupling because the bond and the on-site terms have different supports.

Let $W_iH$ be the fitted share at site $i$ on the full grouped factors. Remove the scalar from the generator by $P$. Use the alternative [sector fit](Sector.md) as a second test, retaining its invisible part of the bare dynamics but assigning that part to no site. For fixed positive frequency scale $s$, build

```math
H(0;s)=H_M+s(F^{(1)}+F^{(2)}),\qquad
\partial_z H=P\sum_i\{X_i,W_iH\}/2,\qquad z=g/\sqrt s .
```

Here $`\{A,B\}=AB+BA`$. One scalar at the start is immaterial. The physical reading is $X_i/\sqrt s$. Differentiation at fixed $s$ with respect to $g$ therefore couples that reading to the **current** energy shares. The rule includes the interaction's own shares as it grows. At the chosen $z,s$ use the ordinary unitary evolution $e^{-itH(z;s)}$. The construction parameter $z$ is not physical time.

The complete solution of this finite linear flow has simple parts.

* On a spoke set $R=X_0+X_\ell$. Each original bond $B$ becomes $e^{zR/4} B e^{zR/4}$. The field hops retain both endpoints by their off-diagonals, the matter retains both by its signs. No interaction loses a site. This works for both fits.
* Matter on-site terms multiply by $e^{zX_i}$. For the full trace the centered field on-site term is $sD_i(N_i^{(1)}+N_i^{(2)}-I)$, where $D_0=md=r-1$, $D_\ell=1$. On its four diagonal values the flow is the exponential of $zP_4\mathrm{diag}(X_i)P_4$, with $P_4$ subtracting the four-entry mean. In the sector fit this diagonal field term stays fixed and is invisible to allocation.

All terms conserve the number in each copy. Once the blocks are selected the entire matter contribution to the physical generator equals

```math
\sigma h\sum_\ell\left[e^{z(X_0+X_\ell)/2}
-\frac{e^{zX_0}+e^{zX_\ell}}2\right]
=-\frac{\sigma h z^2}{8}\,Q+O(z^3),\qquad
Q=\sum_\ell(X_0-X_\ell)^2 .
```

The two blocks have exactly the same field perturbation through first order.

## 2. Return the same graph from the interacting system

As in [Star](../Inside-R355/Star.md), require the fitted spoke conductance to equal $s^2$. Let $M(z)$ be the trace mean of $e^{zR}$. For a hop of copy $a$ write $\overline R_a$ for the midpoint of the two values of $R$ before and after that hop. It depends on the spectator copy. Average over its endpoint occupations, with uniform trace in the chosen space. Put

```math
C(z)=\kappa\sum_{a=1}^2\mathbb E\exp(z\overline R_a),
\qquad
\kappa=\begin{cases}
d/4&\text{full trace},\\
d/n&\text{sector trace}.
\end{cases}
```

For each hop its matrix element is multiplied by $\exp(z\overline R_a/2)$. In the full trace two of four endpoint configurations permit the hop, in the one-occupation trace two of $n$ do. The weight is half the mean square. The two copies and matter term are mutually trace orthogonal. The unused extra matter qubit supplies identity on the spoke. Consequently the whole calibration is

$$
s(z)^2=\frac{h^2 M(z)}{2(1-C(z))}.
$$

This gives a positive analytic branch near zero since $C(0)<1$ for both fits. Also $g=z\sqrt{s(z)}$ is locally invertible. Both preparations use the same graph. No claim about global uniqueness at prescribed large $g$ is needed.

## 3. What the field actually reads

Compare the hub with leaf one. Write $\Delta x=x_0-x_1$ for spatial contrast. Let a bar denote the infinite-time Cesàro mean under the fixed Hamiltonian. Define

$$
y_i=-\frac{\overline{\langle X_i\rangle}}{s z},\qquad
O=n s^2\Delta y,\qquad
A=\Delta\overline{\langle W_iH\rangle} .
$$

Here $A$ abbreviates the hub share minus leaf share, allocated **after** dressing and including the interaction. Since the preparations are symmetric on the leaves, the projected inverse-Laplacian law on the calibrated graph predicts $O=A$. The factor $n$ is the nonzero radial eigenvalue of the unit star. The uniform component plays no role.

**First result.** As $z\to0$, for either preparation,

```math
\frac O s\longrightarrow -\frac{n-2}{2(r+1)},\qquad
\frac A s\longrightarrow
\begin{cases}
2-r &\text{full trace},\\
-2(n-2)/(r(r+1)) &\text{sector trace}.
\end{cases}
```

The full prediction never agrees for integer $n\ge3$. Equality would require $r=1+\sqrt3$. The sector prediction agrees only at $n=16$. At $n=4$ the normalized reading tends to $-1/3$ while the two allocations predict zero and $-2/3$. At large $n$ the full prediction grows in magnitude twice as fast as the reading to leading order, and the sector prediction tends to $-2$. These limits take weak coupling first at each size.

### Proof by the transitions out of the field ground state

On one occupied copy the free matrix $F$ kills $\omega$. The leaf contrasts have frequency one. The unit radial excitation

```math
\eta=\sqrt{1-p}\,|0\rangle-\sqrt{p/m}\sum_{\ell=1}^m|\ell\rangle
```

has frequency $r$, with $|0\rangle$ now meaning occupation at the hub. For one copy the full free share divided by $s$ is $`\{N_i,F\}/2-D_i I/2`$, by matching diagonal and hopping entries. Its expectation is $-D_i/2$. The sector share is $`\{N_i,F\}/2-D_iN_i`$, with expectation $-D_i p_i$. Summing two copies gives the asserted allocation limits.

The perturbation matrix elements also involve the fluctuations about those means. Set $u_i=N_i\omega$ and let $\xi_i$ be the coefficient of the reading in one copy, either $\alpha$ or $\beta c_i$. Apply the first derivative of the generator at fixed $s$ to $\Omega$, divide by $s$, and project to an excitation of frequency $\nu>0$ in that copy only. Denote the corresponding one-copy projection by $P_\nu$. The contribution of site $i$ in **both** fits is

$$
\xi_i P_\nu u_i\left[-D_i/2+(1-2p_i)\nu/4\right].
$$

Indeed the double anticommutator $`\{N_i-p_i I,\{N_i,F\}\}/4`$ acting on $\omega$ gives $D_i u_i/2+(1-2p_i)F u_i/4$. In the full assignment subtract $D_i$ times the centered reading for the two copies together. In the sector assignment the two subtractions instead contribute $-D_i(1-p_i)$ on the active copy and $-D_i p_i$ from the other. A removed scalar has no transition. The equality concerns this projection only. Double excitations do occur but are orthogonal to $X_j\Omega$.

For radial contrast only $\nu=r$ contributes by symmetry. The overlap of $`\Delta X\,\Omega`$ with the second copy's radial excitation vanishes since $c_0+c_1/m=0$. Put $b=\sqrt{p(1-p)}$. In the first copy the contrast overlap is $\alpha b n/m$. The overlap of the perturbation with that excitation divided by $s$ is $\alpha b(f_0-f_1)$, with

$$
f_i=-D_i/2+(1-2p_i)r/4.
$$

The time-mean first derivative of $\langle\Delta X\rangle$ is minus twice the product of the overlaps divided by $r$ in these units. Since $2\alpha^2 n p q=p=1/r$, one gets $O/s\to f_0-f_1$, the value in the theorem. At fixed physical time $t$, using the instantaneous reading instead gives that value times $1-\cos(s(0)r t)$. This follows by integrating the transition phase. An observation at the first half period sees twice the leading mean contrast.

**Why the time-mean limit is legitimate.** In each fixed sign block and fixed occupation sector, the initial field ground state is simple with gap $s(0)$. Its eigenprojection varies analytically for small $z$, for example by integrating the resolvent on a fixed circle inside the gap. Differentiating the eigenvector equation gives the first excited component as minus the perturbation matrix element divided by its gap. A derivative coming only from $s(z)$ multiplies the bare field and makes no transition. The original state has weight $1-O(z^2)$ on the new ground vector. Infinite-time averaging removes its cross terms with the other energies. The remaining excited contribution to a bounded observable is $O(z^2)$, sufficient for the first limit even after dividing by $z$. No assumption of relaxation or generic excited-state splittings is required.

## 4. A failure that survives background subtraction

One might subtract a fixed field-only offset, or choose the sector convention at the apparently successful size 16. Compare the two preparations at the same $z$ instead. Put $R_\sigma=O_\sigma-A_\sigma$. Then

$$
R_+-R_-=-\frac{h\alpha}4
\left(n-2-\frac{2n}{r+1}\right)z+O(z^2).
$$

The coefficient never vanishes at integer $n\ge3$. If zero, $r=(n+2)/(n-2)$ is rational and therefore an integer. At $r=2$ the equation fails, and for $r\ge3$ the right side is less than two. A common offset in the prediction cancels. The result uses the same Hamiltonian for both experiments.

**Proof.** The state perturbations agree to first order. The first derivative of the signed matter allocation at site $i$ is $\sigma h\sum_{j\sim i}(X_j-X_i)/4$, whose expectation in the initial field is zero. Thus $A_+-A_-=O(z^2)$. For the observed contrast the division by $z$ makes the second-order state difference significant.

Let $G=F^{(1)}+F^{(2)}$ on the prepared occupation sector and $C=\Delta X$. The difference of the two Hamiltonians in these blocks starts with $-h z^2 Q/4$. Perturbing their ground states gives

```math
\overline{\langle C\rangle}_+ -\overline{\langle C\rangle}_-
=\frac{h z^2}{2s(0)}\langle\Omega|C G^+Q|\Omega\rangle+O(z^3).
```

For the time mean one must check that the excited populations do not contribute at order two. In the permutation-symmetric subspace used by the launch, the ground couples at first order to the single radial excitations and to double excitations. The two blocks have identical first derivatives. These populations may contribute at order two individually. The splitting check below proves that their difference is only order three.

Only the first copy's radial component of $Q\Omega$ enters the matrix element. Products between copies have zero single-excitation projection because each reading is ground centered. In the first copy the difference of the values of its part of $Q$ at the hub and a leaf is

$$
\alpha^2\left[m(1-p+q)^2-(1+p-q)^2-(m-1)(p-q)^2\right]
=\alpha^2(n-2-2nd).
$$

Multiply this by $b$ for the radial excitation overlap, by $\alpha b n/m$ for the readout and by $1/r$ for the inverse frequency. Using $O=-ns\overline{\langle C\rangle}/z$ gives the claimed difference.

### Splitting check for infinite observation time

The states invariant under simultaneous leaf permutations form a five-dimensional space. The five orbits are both copies at the hub, either one at the hub, both at one leaf or at distinct leaves. In an eigenbasis for $G$ the vectors are

$$
\Omega,\quad u=\eta\otimes\omega,\quad v=\omega\otimes\eta,\quad
\eta\otimes\eta,\quad
w=\frac1{\sqrt{n-2}}\sum_a t_a\otimes t_a ,
$$

where the $t_a$ form a real orthonormal basis of leaf contrasts. The frequencies are $0,r,r,2r,2$. The operator used to resolve each degenerate subspace is the first field derivative at fixed $s$, divided by $s$, compressed to that subspace. Changing $s$ adds a scalar on each such space. Call the derivative matrix $V$.

For $r\ne2$ the sole degeneracy is $u,v$. The off-diagonal entry from the terms acting on both copies is

$$
V_{uv}=\sum_i(\alpha+\beta c_i)(r/2-\epsilon D_i)(\eta_i\omega_i)^2,
$$

where $\epsilon=0$ for the full fit and $1$ for the sector fit. This follows from the matrix element of $`\{N_i,F\}/2`$ between two eigenvectors, which multiplies the occupancy element by their mean frequency. The full value is $r\alpha b^2n/(2m)>0$. The sector value is $b^2(1-r/2)(\alpha(1-1/m)-2\beta/m)$, nonzero since $\sqrt m=1+\sqrt2$ is impossible for integer $m$.

For $n=4$ include $w$ in the same block. Substituting $\eta_\ell\omega_\ell=-1/6$ and $`\sum_a\sum_\ell(t_a)_\ell^2=2`$ gives

$$
V_{uw}=-\frac{\alpha(1/2-\epsilon)+\beta(3/2-\epsilon)}{3\sqrt2},\qquad
V_{vw}=-\frac{\alpha(3/2-\epsilon)+\beta(1/2-\epsilon)}{3\sqrt2}.
$$

In the sector case $V_{uv}=0$, while both displayed entries are nonzero. Ordering the basis $u,w,v$ gives an irreducible symmetric tridiagonal matrix with simple eigenvalues by the row recurrence. For the full case, $\eta_i^2=\omega_i^2=p_i$, so cross-copy diagonal products vanish. The difference in the single-copy diagonal expectations between $\eta$ and $\omega$ at site $i$ per unit reading coefficient is $r p_i(1/2-p_i)$. Thus $V_{uu}-V_{vv}=(\alpha-\beta)/3<0$. A repeated eigenvalue of this real symmetric three by three matrix would make it a scalar plus a rank-one matrix. This would require

$$
V_{uu}-V_{vv}=V_{uv}\left(V_{uw}/V_{vw}-V_{vw}/V_{uw}\right)>0
$$

since $\beta>\alpha>0$. This is impossible.

Consequently each compressed first derivative has simple eigenvalues. To see why this suffices, use the analytic spectral projection for each separated cluster of $G$, project its original basis and orthonormalize analytically near zero. In that basis subtract the cluster's scalar unperturbed energy and divide by $z$. The resulting matrix is the compressed derivative plus $O(z)$ and has simple spectrum near zero. Each excited eigenprojection $P_j(z)$ therefore has a common limit for the two signs. Moreover $P_j(z)\Omega=-P_j(z)(P_{\rm ground}(z)-P_{\rm ground}(0))\Omega$. The first-order coefficient of this vector is the same in both preparations. Each quadratic contribution $\langle P_j(z)\Omega,C P_j(z)\Omega\rangle$ therefore differs only by $O(z^3)$. The ground populations also agree through order two. This completes the time-mean argument without assuming interchange of the small-coupling and long-time limits.

## 5. What to measure

Run `python self.py` with NumPy. The [replay](self.txt) calculates 40 dressed full-space spoke matrices directly, including their partial traces and inferred weights. It builds the two occupation-sector Hamiltonians and their allocated energy contrasts before compressing the motion to the five invariant orbits. It checks the half-period contrast, the infinite-time averages and the difference between the signs. At $n=16$ in the sector fit and $z=0.0001$, the two mean contrasts normalized by $s$ agree to six decimal places after averaging over signs. Yet the difference of their residuals divided by $z$ is about $-1.5020$ for $h=1$. The predicted limit is about $-1.5021$. The numbers are floating-point checks. The formulas above supply the proof.

The crucial distinction is local. An independent field initially samples a material energy expectation. A field coupled to **its own** share samples a product of operators in a correlated state. That product has transition amplitudes left out by replacing its energy factor with a number. The flow considered here consistently includes the field and conserves the final total Hamiltonian. It does not give the proposed universal relation between two means. This conclusion is specific to the two fits, the continuous Jordan rule and the specified preparation and reading. The star diameter is two. The example tests consistency of the source at finite size. It leaves spatial decay at long distances untested.
