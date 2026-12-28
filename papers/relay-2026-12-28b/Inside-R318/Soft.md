# A static correction that takes a growing time to appear

**Daniel John Murray · Bounded Observer · R318 · Mathematical models for review**

[Guide](README.md) · [Finite deadlines](Deadline.md) · [Replay](soft.py) · [Results](soft.txt)

Two fixed local couplings to hopping qubits give the same static trace correction $-2g$ and a mixed vacuum cost of order $g^2$, where $g=\sin^2(\pi/L)$. The first corrects the trace while making one individual magnetic stiffness worse. The second corrects every static stiffness through quadratic order. **Both need times of order $L^2$ for the normalized response to become appreciable.** These are weak-source statements about a prescribed flux comparison. Wave propagation in the coupled system is a separate question.

## 1. The spin vacuum and its pin

Use a periodic cube of $V=L^3$ sites, $L>2$, with forward differences $D_i$. Write $k=2\pi/L$, $j=x_1$, $f_x=\sqrt2\cos(kj)$, $N_x=1+Pf_x$, $\lambda=4g$ and $h_0=\sum_i D_i^\top D_i$. Thus $\sum f=0$, $`\|f\|^2=V`$ and $h_0 f=\lambda f$. We take Taylor coefficients at $P=0$ **before** increasing $L$.

One spin copy has a qubit at each vertex, lowering operator $a_x=|0\rangle\langle1|$, flip $s_x=a_x+a_x^\dagger$, and Hamiltonian

$$
 K=\sum_{x,i}(a_{x+e_i}-a_x)^\dagger(a_{x+e_i}-a_x)+a_0^\dagger a_0 .
$$

Every term is positive. In any zero-energy vector all $a_x$ give the same vector and $a_0$ gives zero. This forces the unique all-empty product vacuum. For calibration at variable lapse multiply each bond term by its arithmetic mean lapse and the pin by $N_0$. This leaves the spin vacuum at zero and rescales $K$ under a uniform clock change.

In the one-flip sector $h=h_0+|0_{\rm site}\rangle\langle0_{\rm site}|$ is positive definite. The pin is a **single marked vertex** of fixed strength one in every box. It breaks translation symmetry at density $1/V$. Without it the periodic zero-momentum flip costs exactly zero. More generally a fixed translation-invariant finite-range hopping band continuous down to zero at momentum zero necessarily contains that zero on every periodic box. No size-dependent gap is inserted here. The smallest eigenvalue is at most $1/V$ by the constant trial vector. The pin has operator rank one and all unpinned momentum eigenvectors vanishing there retain their energies.

For $w=\sqrt\lambda f$,

$$
 h^{-1} w=\frac{w-w_0{\bf1}}{\lambda},\qquad
 \chi_{\rm stat}=\frac{2}{V}w^\top h^{-1}w=2.
$$

The subtraction fixes the pinned component at zero and drops out of the quadratic form. More generally the pin does not change the inverse quadratic form for any mean-zero source, compared with the unpinned pseudoinverse. This calculation handles the zero mode without projecting it out of the local dynamics.

## 2. Two static probes

Keep the free link field with the arithmetic lapse on each cell's vertices. Use a forward curl for the face field $F$, so $\sum_iD_i F_i=0$. Add a constant background $b_i$ to each $F_i$ when testing flux. The Maxwell oscillators omit gradients and harmonic modes. Static stiffness means the multiplier of $b_i^2/2$ in the ground energy per vertex at fixed flux. Compare the coefficient of $P^2$ with the continuum value.

For the arithmetic rule the electric excesses all vanish. The magnetic excesses are $(0,g,g)$. Indeed the longitudinal flux is fixed across layers and sees the arithmetic mean. Each transverse flux can vary by layer and sees a harmonic mean. For a weight $1+P u$ of mean one its harmonic mean has quadratic coefficient $-\overline{u^2}$. A transverse magnetic face spans two layers, giving $\overline{u^2}=1-g$ instead of one. The transverse electric links lie within a layer.

### Gradient coupling

Set $`t_x=(D_1 f)_x/(2\sqrt g)`$, a normalized layer sine with a minus sign and a half-step shift. Use a single copy, with

$$
 X_i(x)=s_{x+e_1}-s_{x+e_1-e_i},\qquad
 H_{\rm int}=P\sqrt g\sum_{x,i}t_x(F_i(x)+b_i)X_i(x).
$$

The prefactor $`P\sqrt g\,t_x=(N_{x+e_1}-N_x)/2`$ is a local lapse difference. The fixed offset in $X$ places the spin source on layer $j$. Summing by parts kills the constant-$`t`$ term by the divergence identity. The coefficient of $s_x$ in the sum is $(t_{x-e_1}-t_x)(F_1(x)+b_1)$, and $t_{x-e_1}-t_x=2\sqrt g f_x$. Exactly,

$$
 H_{\rm int}=2Pg\sum_x f_x s_x(F_1(x)+b_1).
$$

The background part creates a single spin flip with vector $`P\sqrt g\, b_1w`$. Second-order perturbation theory gives $-P^2g b_1^2\chi_{\rm stat}/2$ per vertex. The magnetic excesses become $(-2g,g,g)$. This resolves only the trace.

### Tangential differences at the corners

For each normal $i$ let $r$ range over the four offsets from a face base $x$ to its corners $v=x+r$. Use independent copies labelled by $(i,r)$, twelve qubits per vertex, with each pin at the physical vertex $v=0$. Couple

```math
 \sum_{x,i,r}(F_i(x)+b_i)s^{i,r}_{v}\,
 \frac{\sum_{j\ne i}(2N_v-N_{v+e_j}-N_{v-e_j})}{4\sqrt2}.
```

This uses fixed nearest-neighbour lapse differences along face directions. For the axial profile it vanishes on normal 1 and equals a coupling $Pg f_v/\sqrt2$ for each copy on normals 2 and 3. In units of $P\sqrt g$ its profile is bounded and it is a difference of two first differences. Each copy contributes $-2(g^2/2)/\lambda=-g/4$ to its magnetic stiffness coefficient. Four copies on each transverse family give $-g$ each. Keeping the copies distinct prevents cross terms between the four corners.

| Static $P^2$ excess divided by $g$ | Magnetic 1 | Magnetic 2 | Magnetic 3 | Trace including electric |
|---|---:|---:|---:|---:|
| Arithmetic field | 0 | 1 | 1 | 2 |
| Gradient | −2 | 1 | 1 | 0 |
| Tangential corners | 0 | 0 | 0 | 0 |

The spin terms leave all three electric tests unchanged at this order. At $P=0$ the harmonic background does not mix with the mean-zero fields. In the first variation the arithmetic Maxwell terms preserve the spin vacuum. The two new channels create one flip either alone or together with a photon. These three output sectors are mutually orthogonal. Hence their second-order contributions add, with no interference term. The spin bond variation annihilates the vacuum. The interactions vanish for a uniform lapse. For each finite box the unperturbed ground state is isolated, the spin operators are bounded and the field couplings are linear in oscillator coordinates. The small-source expansion uses no uniform lower bound on the gap.

## 3. Cost in the zero-flux vacuum

Let $J_L$ be the positive amount by which the coupling lowers the quadratic vacuum energy density. For either model write the coupling at zero flux as a sum of terms

$$
 Pg c_a\sum_v f_v s_v^a F_{i_a}(v-r_a).
$$

For the gradient case $(c,i,r)=(2,1,0)$. For the eight active corner copies $c=1/\sqrt2$. In both cases $\sum_a c_a^2=4$. Let $U_{i,x;m}$ be the normalized left singular vectors of the curl, of positive singular values $\omega_m$. The vacuum-to-photon matrix element of $F_i(x)$ is $`\sqrt{\omega_m/2}\,U_{i,x;m}`$. With $\phi_{am}(v)=f_v U_{i_a,v-r_a;m}$ the direct sum over spin excitations gives

$$
 \frac{J_L}{g^2}=\frac1{2V}\sum_{a,m}c_a^2
 \langle\phi_{am},\omega_m(\omega_m+h)^{-1}\phi_{am}\rangle
 \ \le\ \frac43(1-1/V).
$$

The resolvent factor is at most one. The diagonal of the transverse projector is $2(V-1)/(3V)$ by translation and cubic symmetry of the **free curl**. The pin need not have those symmetries. Thus the added loss is $O(k^4)$ even though the static correction is of order $k^2$. With the arithmetic field's own $O(k^4\log L)$ loss from the R316 two-photon estimate, the total remains $o(k^2)$.

The scaling is sharp. To evaluate the leading constant replace $h$ by $h_0$ in the positive-frequency resolvent only. Put $d_i=2\sin(p_i/2)$, $\omega(p)=|d|$ and $\Pi_i=1-d_i^2/\omega^2$. A normalized cosine sends each plane wave to its two neighbours. The resulting expression for $J_L/g^2$ is

$$
 \frac1{2V}\sum_{a,p\ne0}c_a^2\Pi_{i_a}(p)
 \frac12\sum_{\pm}\frac{\omega(p)}{\omega(p)+\omega(p\pm k e_1)^2}.
$$

The rank-one resolvent identity shows that the pin can only lower it. For a normalized plane wave the magnitude at the pin after multiplying by $f$ and applying $(\omega+h_0)^{-1}$ is at most $\sqrt{2/V}/\omega$ times the absolute polarization component. Thus each averaged fraction above changes by at most $2/(V\omega)$, after factoring out $\Pi_i$. This tends uniformly to zero since the least nonzero $\omega$ is $2\sin(\pi/L)$. The remaining summands are bounded and converge uniformly away from the origin. Cubic averaging gives the same limit for both models,

```math
 \lim_{L\to\infty}J_L/g^2=
 \frac43\int_{[-\pi,\pi]^3}\frac{1}{1+\omega(p)}\,\frac{d^3p}{(2\pi)^3}
 \simeq 0.40646 .
```

## 4. What a finite waiting time changes

Use the linear response of $W=\sum_v w_v s_v$ per vertex to a drive $-aW$ switched on at time zero, starting in the empty spin vacuum. For a positive background coupling the induced expectation has the opposite sign. If $h u_m=\epsilon_m u_m$, set

$$
 \mu_m=\frac{|\langle u_m,w\rangle|^2}{V\epsilon_m},\qquad
 \chi(T)=2\sum_m\mu_m(1-\cos(\epsilon_m T)).
$$

This follows by integrating the one-flip response kernel $2w^\top\sin(ht)w/V$. A switched background probe therefore gets the fraction $\chi(T)/2$ of the **spin part** of the static restoring-force correction in either model. The weights sum to one, have mean $\lambda$ and variance $\lambda f_0^2/V$, directly from $w^\top h w$. In particular

$$
 0\le\chi(T)\le(\lambda^2+\lambda f_0^2/V)T^2,\qquad
 \left|\chi(\tau/\lambda)-2(1-\cos\tau)\right|
 \le\frac{2|\tau f_0|}{\sqrt{V\lambda}}.
$$

The first absolute bound also holds for any drive envelope bounded by one on the time interval, by $|\sin(\epsilon t)|\le\epsilon t$. At fixed $T$ the normalized response vanishes. Even $T=o(L^2)$ is too short. At $T=\pi/(8g)$ the step response tends to the static value 2. This is one crossing in a coherent oscillation, without equilibration. A step at twice that time approaches 4.

The main test uses the cosine at the fixed pin, $f_0=\sqrt2$. The optional node test changes the source phase everywhere to $f_v=\sqrt2\sin(kv_1)$. Then $f_0=0$ and the time law is exact at every size. For a shifted corner copy the face base at its pin is $x=-r$, so the source there is $f_{x+r}=f_0$ in every copy. No pin moves.

The [replay](soft.py) constructs the full finite curl and the one-flip matrix on cubes of sides 3 through 6, then separately checks the momentum sums and pin bounds. The larger-size columns give the unpinned comparison and an upper bound on its change. The calculations concern the specified linear response. They do not exclude inferring static coefficients from prior knowledge of the Hamiltonian, establish a propagation law, or identify any such degree of freedom in nature.
